package contract_test

import (
	"encoding/json"
	"errors"
	"fmt"
	"io"
	"net/http"
	"net/http/httptest"
	"os"
	"path/filepath"
	"reflect"
	"regexp"
	"slices"
	"strings"
	"sync/atomic"
	"testing"

	iiko "github.com/igorpooh1978/goIikoCloudApi"
)

func readOperationNames(t *testing.T) map[string]string {
	t.Helper()
	data, err := os.ReadFile("../../docs/contract.json")
	if err != nil {
		t.Fatal(err)
	}
	var contract struct {
		Operations map[string]struct {
			Connection string
		}
	}
	if err := json.Unmarshal(data, &contract); err != nil {
		t.Fatal(err)
	}
	names := make(map[string]string, len(contract.Operations))
	for route, operation := range contract.Operations {
		if operation.Connection == "" {
			t.Fatalf("no Connection method for %s", route)
		}
		names[route] = operation.Connection
	}
	if len(names) == 0 {
		t.Fatal("empty operation catalog")
	}
	return names
}

func TestAllConnectionMethodsDispatchDocumentedRoutes(t *testing.T) {
	operations := readOperationNames(t)
	var calls atomic.Int32
	server := httptest.NewTLSServer(http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
		if calls.Add(1) == 1 {
			if r.Method != http.MethodPost || r.URL.Path != "/api/v2/access_token" {
				t.Errorf("first call was %s %s", r.Method, r.URL.Path)
			}
			sendToken(w, "test-token")
			return
		}
		wantAuthorization := "Bearer test-token"
		if r.URL.Path == "/api/v2/access_token" {
			wantAuthorization = ""
		}
		if r.Header.Get("Authorization") != wantAuthorization {
			t.Errorf("unexpected Authorization for %s", r.URL.Path)
		}
		sendJSON(w, http.StatusBadRequest, `{"error":"TEST_ROUTE"}`)
	}))
	defer server.Close()
	conn, err := iiko.Connect(t.Context(), testConfig(server, "key"))
	if err != nil {
		t.Fatal(err)
	}
	routes := make([]string, 0, len(operations))
	for route := range operations {
		routes = append(routes, route)
	}
	slices.Sort(routes)
	for _, route := range routes {
		name := operations[route]
		t.Run(name, func(t *testing.T) {
			method := reflect.ValueOf(conn).MethodByName(name)
			if !method.IsValid() {
				t.Fatal("Connection method is missing")
			}
			args := []reflect.Value{reflect.ValueOf(t.Context())}
			for index := 1; index < method.Type().NumIn(); index++ {
				args = append(args, reflect.Zero(method.Type().In(index)))
			}
			out := method.Call(args)
			err, _ := out[len(out)-1].Interface().(error)
			var apiErr *iiko.APIError
			if !errors.As(err, &apiErr) || apiErr.StatusCode != 400 ||
				apiErr.Method+" "+apiErr.Path != route || apiErr.Code != "TEST_ROUTE" {
				t.Fatalf("expected typed HTTP 400 from %s, got %v", route, err)
			}
		})
	}
	if calls.Load() != int32(len(operations)+1) {
		t.Fatalf("got %d calls for %d operations plus initial authentication", calls.Load(), len(operations))
	}
}

func TestOperationReferenceCoversContract(t *testing.T) {
	operations := readOperationNames(t)
	index, err := os.ReadFile("../../docs/operations.md")
	if err != nil {
		t.Fatal(err)
	}
	rowPattern := regexp.MustCompile("\\| `([^\n`]+)` \\| \\[`([A-Za-z0-9]+)`\\]\\(reference/([a-z0-9-]+\\.md)#([a-z0-9]+)\\)")
	matches := rowPattern.FindAllStringSubmatch(string(index), -1)
	if len(matches) != len(operations) {
		t.Fatalf("got %d documented paths, want %d", len(matches), len(operations))
	}
	pages := make(map[string]string)
	for _, match := range matches {
		route, name, filename, anchor := match[1], match[2], match[3], match[4]
		if want := operations[route]; want != name {
			t.Errorf("%s documents method %s, want %s", route, name, want)
			continue
		}
		delete(operations, route)
		page, ok := pages[filename]
		if !ok {
			data, err := os.ReadFile(filepath.Join("../../docs/reference", filename))
			if err != nil {
				t.Fatal(err)
			}
			page = string(data)
			pages[filename] = page
		}
		heading := "## " + name + "\n\n`" + route + "`\n"
		_, section, ok := strings.Cut(page, heading)
		section, _, _ = strings.Cut(section, "\n## ")
		if !ok || anchor != strings.ToLower(name) ||
			!strings.Contains(section, "conn."+name+"(") || !strings.Contains(section, "### Ответы") {
			t.Errorf("%s has no linked reference section with a call and responses", route)
			continue
		}
		if !strings.Contains(section, "var request iikocloud.") {
			continue
		}
		method, ok := reflect.TypeFor[*iiko.Connection]().MethodByName(name)
		if !ok || method.Type.NumIn() < 3 {
			t.Errorf("%s has no matching Connection method with a request", name)
			continue
		}
		arg := method.Type.In(2)
		if arg.Kind() == reflect.Pointer {
			arg = arg.Elem()
		}
		_, example, hasJSON := strings.Cut(section, "```json\n")
		example, _, isClosed := strings.Cut(example, "\n```")
		if !hasJSON || !isClosed {
			t.Errorf("%s request documentation has no JSON example", route)
			continue
		}
		if err := json.Unmarshal([]byte(example), reflect.New(arg).Interface()); err != nil {
			t.Errorf("%s request example does not decode as %s: %v", route, arg, err)
		}
	}
}

func TestTypedMethodsReturnCreatedAndEmptyResponses(t *testing.T) {
	server := httptest.NewTLSServer(http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
		switch r.URL.Path {
		case "/api/v2/access_token":
			sendToken(w, "test-token")
		case "/api/nomenclature/v2/product/create":
			if r.Header.Get("Timeout") != "19" {
				t.Error("did not send the requested timeout")
			}
			var req struct {
				Name string
				Code string
			}
			if err := json.NewDecoder(r.Body).Decode(&req); err != nil ||
				req.Name != "Example" || req.Code != "sample-001" {
				t.Errorf("unexpected product request: %+v, %v", req, err)
			}
			sendJSON(w, http.StatusCreated, fmt.Sprintf(`{"productId":%q}`, orgID))
		case "/api/1/deliveries/update_tracking_link":
			if r.Header.Get("Timeout") != "15" {
				t.Error("did not set default timeout")
			}
			body, err := io.ReadAll(r.Body)
			if err != nil || len(body) != 0 {
				t.Errorf("nil optional body was not omitted: %q, %v", body, err)
			}
			w.WriteHeader(http.StatusOK)
		default:
			t.Errorf("unexpected path %s", r.URL.Path)
			w.WriteHeader(http.StatusNotFound)
		}
	}))
	defer server.Close()
	conn, err := iiko.Connect(t.Context(), testConfig(server, "key"))
	if err != nil {
		t.Fatal(err)
	}
	product, err := conn.CreateNomenclatureProductV2(t.Context(), iiko.NomenclatureV2ProductCreateJSONRequestBody{
		AmountUnitId: iiko.UUID{15: 1}, Name: "Example", Code: "sample-001", Type: "DISH",
	}, new(19))
	if err != nil || product == nil || product.ProductId == nil || product.ProductId.String() != orgID {
		t.Fatalf("unexpected result %+v, %v", product, err)
	}
	if err := conn.UpdateDeliveryTrackingLinkV1(t.Context(), nil, nil); err != nil {
		t.Fatal(err)
	}
}

func TestRefreshAccessTokenUpdatesConnection(t *testing.T) {
	var exchanges atomic.Int32
	server := httptest.NewTLSServer(http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
		if r.URL.Path != "/api/v2/access_token" {
			w.WriteHeader(http.StatusNotFound)
			return
		}
		number := exchanges.Add(1)
		if number == 2 && r.Header.Get("Timeout") != "17" {
			t.Error("explicit token exchange lost its timeout")
		}
		sendToken(w, fmt.Sprintf("token-%d", number))
	}))
	defer server.Close()
	conn, err := iiko.Connect(t.Context(), testConfig(server, "key"))
	if err != nil {
		t.Fatal(err)
	}
	token, err := conn.RefreshAccessToken(t.Context(), new(17))
	if err != nil || token.Value != "token-2" {
		t.Fatalf("refresh returned the wrong token, %v", err)
	}
	cached, err := conn.AccessToken(t.Context())
	if err != nil || cached != token || exchanges.Load() != 2 {
		t.Fatalf("refreshed token is unavailable from the connection, %v", err)
	}
}
