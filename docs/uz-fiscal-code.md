# Фискальный код товара для Узбекистана

OpenAPI iiko описывает `uzFiscalCode` как необязательную строку в `NomenclatureProductCreateRequest`, `NomenclatureProductUpdateRequest` и `NomenclatureProductResponse`. В SDK поле называется `UzFiscalCode` и имеет тип `*string`. [Справочник iikoCloud API](https://api.iiko.help/docs/api-reference/)

| Операция | HTTP | Метод SDK |
| --- | --- | --- |
| Чтение товаров | `POST /api/nomenclature/v2/product/list` | `NomenclatureV2ProductListWithResponse` |
| Создание товара | `POST /api/nomenclature/v2/product/create` | `NomenclatureV2ProductCreateWithResponse` |
| Обновление товара | `POST /api/nomenclature/v2/product/update` | `NomenclatureV2ProductUpdateWithResponse` |

Обновление требует `productId`, `amountUnitId`, `code`, `name` и `type`. Значения для обновления берите из текущей карточки товара. По контракту операция принимает поля товара вместе с фискальным кодом. Чтение после записи нужно проверить на тестовой организации и тарифе клиента.

`ИКПУ//код упаковки` — предлагаемое соглашение будущей интеграции. Формат и разделитель следует проверить на реальном тарифе и при прохождении данных через iikoFront до фискализации. SDK передаёт поле в HTTP как обычную строку. Наличие поля в OpenAPI само по себе не подтверждает права записи на конкретном тарифе.
