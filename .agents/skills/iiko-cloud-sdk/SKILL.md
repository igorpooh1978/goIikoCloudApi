---
name: iiko-cloud-sdk
description: Find and call documented iikoCloud HTTP operations with the Go SDK, troubleshoot authentication and API errors, or update the generated contract.
---

# iikoCloud Go SDK

1. Find the route in [the operation index](../../../docs/operations.md). Follow its link to the operation page. Use its Connection method and check the meaning of request and response fields, required and nullable values, example bodies and documented responses. Follow the links for nested models. Use the generated wire client only when you need the HTTP response envelope.
2. Use [the connection guide](../../../docs/client.md) and [the organizations example](../../../examples/organizations/main.go) for authentication and token isolation. Use one connection per API key. Keep credentials and token values out of logs and examples.
3. Check the returned error before using a success result. For HTTP failures, consult the method-specific status and [the error guide](../../../docs/errors.md), then inspect `APIError.StatusCode`, `Code`, `CorrelationID` and `RetryAfter`. Read the route's behavior before retrying a business mutation.
4. For missing or changed operations, run `python tools/openapi.py check`, consult the official OpenAPI, and follow [the maintenance guide](../../../docs/maintenance.md) to regenerate and verify.
