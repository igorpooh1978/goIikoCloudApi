---
name: iiko-cloud-sdk
description: Find and call documented iikoCloud HTTP operations with the Go SDK, troubleshoot authentication and API errors, or update the generated contract.
---

# iikoCloud Go SDK

1. Find the route in [the operation index](../../../docs/operations.md). Read the request type and the Go method signature in [api.gen.go](../../../api.gen.go). Check required fields, optional headers, nullable values and documented success status.
2. Use [the connection guide](../../../docs/client.md) and [the organizations example](../../../examples/organizations/main.go) for authentication and token isolation. Use one connection per API key. Keep credentials and token values out of logs and examples.
3. For HTTP failures, inspect `APIError.StatusCode`, `Code`, `CorrelationID` and `RetryAfter`. Read the route's behavior before retrying a business mutation.
4. For missing or changed operations, run `python tools/openapi.py check`, consult the official OpenAPI, and follow [the maintenance guide](../../../docs/maintenance.md) to regenerate and verify.
5. For fiscal data in Uzbekistan, read [the uzFiscalCode contract](../../../docs/uz-fiscal-code.md). Keep the confirmed iiko field separate from application-level encoding and tariff permissions when explaining behavior.
