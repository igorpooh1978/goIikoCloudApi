# goIikoCloudApi

Типизированный Go SDK для iikoCloud API. Клиент отправляет HTTP-запросы, управляет токеном конкретного API-ключа и разбирает ошибки iiko. Go 1.27.4.

```bash
go get github.com/igorpooh1978/goIikoCloudApi@v0.1.0
```

```go
conn, err := iikocloud.Connect(ctx, iikocloud.Config{
    AppID: appID, ClientSecret: clientSecret, APIKey: customerAPIKey,
})
if err != nil {
    return err
}
orgs, err := conn.GetOrganizations(ctx, nil, nil)
if err != nil {
    return err
}
```

`Connect` получает токен через `POST /api/v2/access_token`. `GetOrganizations` вызывает `POST /api/1/organizations`, добавляет `Authorization: Bearer …` и использует `Timeout: 15` по умолчанию. [Официальная авторизация](https://api.iiko.help/docs/concepts/authorization/)

## Документация

| Задача | Где смотреть |
| --- | --- |
| Подключение → организации → настройки организаций | [Цепочка HTTP-запросов и параметры](docs/client.md) · [исполняемый пример](examples/organizations/main.go) |
| 10 клиентов с одним приложением и 10 разными ключами | [Подключения, обновление и хранение токенов](docs/client.md#ключи-и-токены-клиентов) |
| Ошибки, таймауты и повтор после HTTP 401 | [Поведение клиента](docs/client.md#ошибки-и-повторы) |
| Меню, заказы, номенклатура, склад, финансы и остальные API | [475 HTTP-операций по группам](docs/operations.md) · [публичные Go-типы и методы](api.gen.go) |
| Чтение и запись `uzFiscalCode` | [Контракт номенклатуры и формат для Узбекистана](docs/uz-fiscal-code.md) |
| Обновление SDK по OpenAPI и проверка изменений | [Генерация и сверка](docs/maintenance.md) |
| Работа из Codex и других агентов | [AGENTS.md](AGENTS.md) · [навык iiko-cloud-sdk](.agents/skills/iiko-cloud-sdk/SKILL.md) |

Тесты поднимают локальный HTTPS-сервер. Для запуска примера с iiko задайте `IIKO_APP_ID`, `IIKO_CLIENT_SECRET`, `IIKO_API_KEY` и выполните `go run ./examples/organizations`. Для другого доверенного регионального адреса задайте `IIKO_BASE_URL`.
