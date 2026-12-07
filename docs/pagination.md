# Пагинация и лимиты запросов

## Получение списка товаров

Для [`ListNomenclatureProductsV2`](reference/nomenclature-nomenclatureproduct.md#listnomenclatureproductsv2) передавайте `limit` от 1 до 1000 и `offset` от 0. `items` содержит записи одной страницы, а `totalCount` — число записей по текущим фильтрам. Ограничения других методов смотрите в таблице их запроса. Для некоторых маршрутов значение `0` имеет особый смысл. [OpenAPI iikoCloud](https://api-ru.iiko.services/api-docs/docs) · [Руководство по выгрузке](https://api.iiko.help/docs/en/guides/erp-crm-integration/)

Пример читает по 100 записей. Начните с `offset = 0`. Если вызов завершился ошибкой, он вернёт позицию для возобновления. Между страницами сохраняйте одни и те же фильтры. Передвигайте `offset` на фактическое количество прочитанных элементов. Если `totalCount` отсутствует, обход закончится на пустой странице. Импортируйте `context` и `github.com/igorpooh1978/goIikoCloudApi`.

~~~go
func readProducts(
    ctx context.Context,
    conn *iikocloud.Connection,
    request iikocloud.NomenclatureV2ProductListRequest,
    offset int,
    consume func([]iikocloud.NomenclatureProductResponse) error,
) (int, error) {
    request.Limit = new(100)
    for {
        request.Offset = &offset
        page, err := conn.ListNomenclatureProductsV2(ctx, request, nil)
        if err != nil {
            return offset, err
        }
        if page.Items == nil || len(*page.Items) == 0 {
            return offset, nil
        }
        if err := consume(*page.Items); err != nil {
            return offset, err
        }
        offset += len(*page.Items)
        if page.TotalCount != nil && offset >= *page.TotalCount {
            return offset, nil
        }
    }
}
~~~

## HTTP 429

Даже запрос с допустимым `limit` может получить `429`. iikoCloud считает частоту по API-ключу и группе методов. Числовые квоты для большинства групп сервис не публикует. При `429` SDK возвращает [`*APIError`](errors.md#http-429) с `RetryAfter`, если сервер передал этот заголовок. Приложение может возобновить чтение с того же `offset` после указанного ожидания. [Лимиты iikoCloud](https://api.iiko.help/docs/en/concepts/rate-limits/)
