# Пагинация и лимиты запросов

## Получение списка товаров

`ListAllNomenclatureProductsV2` получает весь каталог по переданному фильтру. SDK последовательно читает страницы и собирает товары в срез.

~~~go
products, err := conn.ListAllNomenclatureProductsV2(
    ctx, iikocloud.NomenclatureV2ProductListRequest{}, nil,
)
if err != nil {
    return err
}
fmt.Println(len(products))
~~~

Для больших каталогов используйте `IterNomenclatureProductsV2`. Он читает по одной странице и возвращает товары по одному. `break` завершает чтение без загрузки следующей страницы.

~~~go
request := iikocloud.NomenclatureV2ProductListRequest{Limit: new(250)}
for product, err := range conn.IterNomenclatureProductsV2(ctx, request, nil) {
    if err != nil {
        return err
    }
    if err := process(product); err != nil {
        return err
    }
}
~~~

В примере `process` — функция приложения, которая принимает `iikocloud.NomenclatureProductResponse` и возвращает `error`.

| Параметр | Поведение |
| --- | --- |
| `request.Limit` | Размер страницы от 1 до 1000. При `nil` используется 100 |
| `request.Offset` | Начальная позиция. При `nil` чтение начинается с 0 |
| `request.Filters` | Один и тот же фильтр используется на всех страницах |
| `timeoutSeconds` | Таймаут обработки одного запроса на стороне API. При `nil` используется 15 секунд |
| `ctx` | Ограничивает весь обход, включая ожидание перед повтором |

Позиция увеличивается на число фактически полученных товаров. Обход заканчивается при достижении `totalCount` или на пустой странице. При ошибке итератор отдаёт её после уже прочитанных товаров, а `ListAllNomenclatureProductsV2` возвращает `nil` и ошибку. Для одной страницы вызовите [`ListNomenclatureProductsV2`](reference/nomenclature-nomenclatureproduct.md#listnomenclatureproductsv2). Ограничения других методов смотрите в справочнике. [OpenAPI iikoCloud](https://api-ru.iiko.services/api-docs/docs)

## HTTP 429

На `429` итератор повторяет запрос с тем же `offset` до трёх раз на страницу. `Retry-After` принимается как число секунд или HTTP-дата. Если заголовок отсутствует или некорректен, задержки составляют 1, 2 и 4 секунды. По окончании попыток SDK возвращает последнюю [`APIError`](errors.md#http-429). Отмена или дедлайн контекста прерывают ожидание.

iikoCloud считает частоту по API-ключу и группе методов. Планируйте нагрузку между параллельными выгрузками, использующими один ключ. [Лимиты iikoCloud](https://api.iiko.help/docs/en/concepts/rate-limits/)
