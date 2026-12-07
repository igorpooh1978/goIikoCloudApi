# goIikoCloudApi

Типизированный Go SDK для iikoCloud API. Клиент отправляет HTTP-запросы, управляет токеном конкретного API-ключа и разбирает ошибки iiko. Go 1.27.4.

```bash
go get github.com/igorpooh1978/goIikoCloudApi@v0.4.1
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

Тем же подключением можно читать меню и номенклатуру, создавать заказы и запрашивать финансы. Все операции доступны как именованные методы `Connection`.

```go
products, err := conn.ListNomenclatureProductsV2(ctx,
    iikocloud.NomenclatureV2ProductListRequest{Limit: new(100)}, nil)
```

[Номенклатура](docs/reference/nomenclature-nomenclatureproduct.md#listnomenclatureproductsv2) · [Меню](docs/reference/menu.md) · [Заказы](docs/reference/orders.md#createorderv1) · [Финансы](docs/reference/finance-account.md#listfinanceaccountsv1)

## Документация

| Задача | Где смотреть |
| --- | --- |
| Подключение → организации → настройки организаций | [Цепочка HTTP-запросов и параметры](docs/client.md) · [исполняемый пример](examples/organizations/main.go) |
| 10 клиентов с одним приложением и 10 разными ключами | [Подключения, обновление и хранение токенов](docs/client.md#ключи-и-токены-клиентов) |
| Итераторы, полная выгрузка и лимиты методов | [Все методы с пагинацией](docs/pagination-methods.md) · [Примеры](docs/pagination.md) |
| Ошибки, таймауты и повтор после HTTP 401 | [Условия, тела ошибок и разбор APIError](docs/errors.md) |
| Восстановление токена после перезапуска и обновление по `401` | [Примеры Redis и Memcached](docs/token-store.md) |
| Подключение логгера приложения, уровни и безопасные поля | [Логирование SDK](docs/logging.md) |
| Меню, заказы, номенклатура, склад, финансы и остальные API | [475 методов по группам](docs/operations.md) · [Поля вложенных моделей](docs/reference/models.md) |
| Обновление SDK по OpenAPI и проверка изменений | [Генерация и сверка](docs/maintenance.md) |
| Работа из Codex и других агентов | [AGENTS.md](AGENTS.md) · [навык iiko-cloud-sdk](.agents/skills/iiko-cloud-sdk/SKILL.md) |

[История версий](CHANGELOG.md)

## Задачи SDK

[В работе](https://github.com/igorpooh1978/goIikoCloudApi/issues?q=is%3Aissue+is%3Aopen+label%3A%22status%3Aactive%22) · [Запланировано](https://github.com/igorpooh1978/goIikoCloudApi/issues?q=is%3Aissue+is%3Aopen+label%3A%22status%3Aplanned%22+sort%3Acreated-asc) · [Завершено](https://github.com/igorpooh1978/goIikoCloudApi/issues?q=is%3Aissue+is%3Aclosed+reason%3Acompleted)

Тесты поднимают локальный HTTPS-сервер. Для запуска примера с iiko задайте `IIKO_APP_ID`, `IIKO_CLIENT_SECRET`, `IIKO_API_KEY` и выполните `go run ./examples/organizations`. Для другого доверенного регионального адреса задайте `IIKO_BASE_URL`.

## Лицензия

[MIT](LICENSE)
