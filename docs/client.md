# Подключение и HTTP-запросы

## Цепочка вызовов

```mermaid
sequenceDiagram
    participant App as Бэкенд Go
    participant SDK as Connection клиента A
    participant API as iikoCloud
    App->>SDK: Connect(ctx, AppID, ClientSecret, APIKey A)
    SDK->>API: POST /api/v2/access_token
    API-->>SDK: token A + correlationId
    App->>SDK: GetOrganizations(ctx, nil, nil)
    SDK->>API: POST /api/1/organizations · Bearer token A · Timeout 15
    API-->>SDK: organizations[] + correlationId
    App->>SDK: GetOrganizationsSettings(ctx, organizationIds, nil)
    SDK->>API: POST /api/1/organizations/settings · Bearer token A · Timeout 15
    API-->>SDK: organizations[] с настройками + correlationId
```

| Вызов SDK | Обязательные параметры | Необязательные параметры | Результат |
| --- | --- | --- | --- |
| `Connect(ctx, cfg)` | `ctx`, `cfg.AppID` (UUID), `cfg.ClientSecret`, `cfg.APIKey` | `BaseURL`, `HTTPTimeout`, `Transport`, `TokenStore` | `*Connection` с действующим токеном |
| `GetOrganizations(ctx, request, timeoutSeconds)` | `ctx`. SDK подставляет Bearer-токен | `request` (`nil` отправляет `{}`), `timeoutSeconds` (`nil` использует 15). Поля тела `organizationIds`, `returnAdditionalInfo`, `includeDisabled`, `returnExternalData` | `*OrganizationsResponse` с `Organizations` и `CorrelationId` |
| `GetOrganizationsSettings(ctx, request, timeoutSeconds)` | `ctx`. SDK подставляет Bearer-токен | `request` (`nil` отправляет `{}`), `timeoutSeconds` (`nil` использует 15). Поля тела `organizationIds`, `includeDisabled`, `parameters`, `returnExternalData` | `*OrganizationsSettingsResponse` с `Organizations` и `CorrelationId` |

`Timeout` — время обработки запроса iiko в секундах. `Config.HTTPTimeout` — клиентский лимит одного HTTP-обмена, по умолчанию 30 секунд. Дедлайн `ctx` ограничивает всю цепочку вызова, включая обновление токена и повтор. [Организации и терминалы в iikoCloud](https://api.iiko.help/docs/en/guides/organizations-and-terminals/)

Для вызова настроек выбранной организации передайте её `Id` из предыдущего ответа.

```go
settings, err := conn.GetOrganizationsSettings(ctx, &iikocloud.OrganizationsSettingsRequest{
    OrganizationIds: nullable.NewNullableWithValue([]iikocloud.UUID{orgID}),
}, new(20))
```

`nullable` — пакет `github.com/oapi-codegen/nullable`. В моделях указатели обозначают необязательные поля. Например, `nil` пропускает поле, а `new(false)` отправляет `false`. `nullable.Nullable[T]` различает отсутствующее поле (нулевое Go-значение), JSON `null` (`nullable.NewNullNullable[T]()`) и заданное значение (`nullable.NewNullableWithValue(value)`). Обязательность вложенных и составных полей проверяйте по соответствующим Go-типам и OpenAPI.

## Ключи и токены клиентов

У одного приложения общие `AppID` и `ClientSecret`. Для десяти клиентов передайте их в десять вызовов `Connect` с десятью разными `APIKey`. Сохраните подключения в бэкенде по ID клиента. Одно подключение можно использовать параллельно. Список организаций в ответе определяется правами переданного API-ключа.

```go
connections := make(map[string]*iikocloud.Connection, len(apiKeysByCustomer))
for customerID, apiKey := range apiKeysByCustomer {
    connection, err := iikocloud.Connect(ctx, iikocloud.Config{
        AppID: appID, ClientSecret: clientSecret, APIKey: apiKey,
        TokenStore: store, // nil оставляет кэш в памяти
    })
    if err != nil {
        return fmt.Errorf("customer %s: %w", customerID, err)
    }
    connections[customerID] = connection
}
```

В памяти хранится текущий токен. Для хранения между перезапусками передайте собственный `TokenStore`. Он получает `TokenScope` с HTTPS-адресом, `AppID` и SHA-256 от `APIKey`. Используйте весь scope как ключ, сохраняйте `Token.Value` в защищённом хранилище с TTL до `Token.ExpiresAt` и возвращайте нулевой `Token` при промахе. SDK вызывает `Load` при подключении и `Save` после обмена учётных данных. Ошибки хранилища возвращаются вызывающему коду. Несколько экземпляров приложения могут использовать общий store, но координация обновления выполняется внутри каждого подключения.

Если внешнему потребителю нужен сам токен, вызовите `conn.AccessToken(ctx)`. Метод возвращает копию с датой истечения. Для запросов через SDK эту копию передавать не требуется. После `401` сохранённая копия может устареть раньше `ExpiresAt`. [Срок действия токена iiko](https://api.iiko.help/docs/concepts/authorization/)

## Остальные методы

Откройте [справочник операций](operations.md) и найдите HTTP-путь, нужную группу или имя метода. Методы `…WithResponse` вызываются на том же `Connection` и возвращают типизированный HTTP-ответ. Поля `JSON200`, `JSON201` и другие соответствуют документированным статусам. Для метода с необязательным телом передайте нулевое значение его Go-типа, если сервер принимает пустой объект. `nil` в параметрах заголовков пропускает необязательный `Timeout`. Когда OpenAPI описывает тело, есть вариант `…WithBodyWithResponse` для готового JSON.

```go
result, err := conn.NomenclatureV2ProductListWithResponse(ctx, nil,
    iikocloud.NomenclatureV2ProductListJSONRequestBody{Limit: new(100)},
)
if err != nil {
    return err
}
if result.JSON200 == nil {
    return fmt.Errorf("unexpected product list response: HTTP %d", result.StatusCode())
}
```

## Ошибки и повторы

При HTTP `401` клиент получает токен заново с теми же учётными данными и один раз повторяет исходный запрос. Параллельные вызовы одного подключения используют одно обновление. SDK также обновляет токен при обращении менее чем за пять минут до расчётного истечения. Для потокового тела без `GetBody` повтор недоступен. Остальные HTTP-ошибки и сетевые ошибки возвращаются сразу.

```go
var apiErr *iikocloud.APIError
if errors.As(err, &apiErr) {
    log.Printf("iiko HTTP %d, code=%s, correlationId=%s",
        apiErr.StatusCode, apiErr.Code, apiErr.CorrelationID)
}
```

`APIError` содержит HTTP-статус, коды `Code` и `ErrorCode`, диагностические `Message` и `Details`, `CorrelationID`, исходный заголовок `RetryAfter`. При ответе шлюза без JSON остаются HTTP-статус и доступные заголовки. Сетевые ошибки и отмена контекста доступны через `errors.As` и `errors.Is`. [Форматы ошибок iiko](https://api.iiko.help/docs/concepts/api-errors/)
