package main

import (
	"context"
	"fmt"
	"log"
	"os"
	"time"

	"github.com/igorpooh1978/goIikoCloudApi"
	"github.com/oapi-codegen/nullable"
)

func main() {
	ctx, cancel := context.WithTimeout(context.Background(), time.Minute)
	defer cancel()
	if err := run(ctx); err != nil {
		log.Print(err)
		os.Exit(1)
	}
}

func run(ctx context.Context) error {
	conn, err := iikocloud.Connect(ctx, iikocloud.Config{
		AppID:        os.Getenv("IIKO_APP_ID"),
		ClientSecret: os.Getenv("IIKO_CLIENT_SECRET"),
		APIKey:       os.Getenv("IIKO_API_KEY"),
		BaseURL:      os.Getenv("IIKO_BASE_URL"),
	})
	if err != nil {
		return err
	}
	list, err := conn.GetOrganizations(ctx, nil, nil)
	if err != nil {
		return err
	}
	if len(list.Organizations) == 0 {
		fmt.Println("No organizations are accessible with this API key.")
		return nil
	}
	orgID := list.Organizations[0].Id
	settings, err := conn.GetOrganizationsSettings(ctx, &iikocloud.OrganizationsSettingsRequest{
		OrganizationIds: nullable.NewNullableWithValue([]iikocloud.UUID{orgID}),
	}, nil)
	if err != nil {
		return err
	}
	fmt.Printf("Organizations: %d. Settings for %s: %d. Correlation ID: %s\n",
		len(list.Organizations), orgID, len(settings.Organizations), settings.CorrelationId)
	return nil
}
