# Операции iikoCloud SDK

Операций: 475. Схем: 1131. Типов событий вебхуков: 8.

Вызывайте методы на результате `Connect`. Ссылка в каждой строке ведёт к сигнатуре, полям запроса, примерам и всем документированным ответам.

[Вложенные модели](reference/models.md) · [Как обработать ошибку](errors.md)

## Addresses

| HTTP | Метод Connection | Успех | Ошибки по OpenAPI |
| --- | --- | --- | --- |
| `POST /api/1/cities` | [`GetCitiesV1`](reference/addresses.md#getcitiesv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [408](errors.md#http-408), [500](errors.md#http-500) |
| `POST /api/1/regions` | [`GetRegionsV1`](reference/addresses.md#getregionsv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [408](errors.md#http-408), [500](errors.md#http-500) |
| `POST /api/1/streets/by_city` | [`GetStreetsByCityV1`](reference/addresses.md#getstreetsbycityv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [408](errors.md#http-408), [500](errors.md#http-500) |
| `POST /api/1/streets/by_id` | [`GetStreetsByIDV1`](reference/addresses.md#getstreetsbyidv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [408](errors.md#http-408), [500](errors.md#http-500) |

## Authorization

| HTTP | Метод Connection | Успех | Ошибки по OpenAPI |
| --- | --- | --- | --- |
| `POST /api/v2/access_token` | [`RefreshAccessToken`](reference/authorization.md#refreshaccesstoken) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [408](errors.md#http-408), [500](errors.md#http-500) |

## Banquets/reserves

| HTTP | Метод Connection | Успех | Ошибки по OpenAPI |
| --- | --- | --- | --- |
| `POST /api/1/reserve/add_items` | [`AddReserveItemsV1`](reference/banquets-reserves.md#addreserveitemsv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [408](errors.md#http-408), [500](errors.md#http-500) |
| `POST /api/1/reserve/add_payments` | [`AddReservePaymentsV1`](reference/banquets-reserves.md#addreservepaymentsv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [408](errors.md#http-408), [500](errors.md#http-500) |
| `POST /api/1/reserve/available_organizations` | [`GetReserveAvailableOrganizationsV1`](reference/banquets-reserves.md#getreserveavailableorganizationsv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [408](errors.md#http-408), [500](errors.md#http-500) |
| `POST /api/1/reserve/available_restaurant_sections` | [`GetReserveAvailableRestaurantSectionsV1`](reference/banquets-reserves.md#getreserveavailablerestaurantsectionsv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [408](errors.md#http-408), [500](errors.md#http-500) |
| `POST /api/1/reserve/available_terminal_groups` | [`GetReserveAvailableTerminalGroupsV1`](reference/banquets-reserves.md#getreserveavailableterminalgroupsv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [408](errors.md#http-408), [500](errors.md#http-500) |
| `POST /api/1/reserve/cancel` | [`CancelReserveV1`](reference/banquets-reserves.md#cancelreservev1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [408](errors.md#http-408), [500](errors.md#http-500) |
| `POST /api/1/reserve/change_estimated_start_time` | [`ChangeReserveEstimatedStartTimeV1`](reference/banquets-reserves.md#changereserveestimatedstarttimev1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [408](errors.md#http-408), [500](errors.md#http-500) |
| `POST /api/1/reserve/change_items` | [`ChangeReserveItemsV1`](reference/banquets-reserves.md#changereserveitemsv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [408](errors.md#http-408), [500](errors.md#http-500) |
| `POST /api/1/reserve/change_tables` | [`ChangeReserveTablesV1`](reference/banquets-reserves.md#changereservetablesv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [408](errors.md#http-408), [500](errors.md#http-500) |
| `POST /api/1/reserve/create` | [`CreateReserveV1`](reference/banquets-reserves.md#createreservev1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [408](errors.md#http-408), [500](errors.md#http-500) |
| `POST /api/1/reserve/restaurant_sections_workload` | [`GetReserveRestaurantSectionsWorkloadV1`](reference/banquets-reserves.md#getreserverestaurantsectionsworkloadv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [408](errors.md#http-408), [500](errors.md#http-500) |
| `POST /api/1/reserve/status_by_id` | [`GetReserveStatusByIDV1`](reference/banquets-reserves.md#getreservestatusbyidv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [408](errors.md#http-408), [500](errors.md#http-500) |

## Couriers

| HTTP | Метод Connection | Успех | Ошибки по OpenAPI |
| --- | --- | --- | --- |
| `POST /api/1/employees/couriers` | [`GetEmployeesCouriersV1`](reference/couriers.md#getemployeescouriersv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [408](errors.md#http-408), [500](errors.md#http-500) |
| `POST /api/1/employees/couriers/active_location` | [`GetEmployeesCouriersActiveLocationV1`](reference/couriers.md#getemployeescouriersactivelocationv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [408](errors.md#http-408), [500](errors.md#http-500) |
| `POST /api/1/employees/couriers/active_location/by_terminal` | [`GetEmployeesCouriersActiveLocationByTerminalV1`](reference/couriers.md#getemployeescouriersactivelocationbyterminalv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [408](errors.md#http-408), [500](errors.md#http-500) |
| `POST /api/1/employees/couriers/by_role` | [`GetEmployeesCouriersByRoleV1`](reference/couriers.md#getemployeescouriersbyrolev1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [408](errors.md#http-408), [500](errors.md#http-500) |
| `POST /api/1/employees/couriers/locations/by_time_offset` | [`GetEmployeesCouriersLocationsByTimeOffsetV1`](reference/couriers.md#getemployeescourierslocationsbytimeoffsetv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [408](errors.md#http-408), [500](errors.md#http-500) |
| `POST /api/1/employees/info` | [`GetEmployeesInfoV1`](reference/couriers.md#getemployeesinfov1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [408](errors.md#http-408), [500](errors.md#http-500) |
| `POST /api/1/employees/shift/clockin` | [`GetEmployeesShiftClockinV1`](reference/couriers.md#getemployeesshiftclockinv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [408](errors.md#http-408), [500](errors.md#http-500) |
| `POST /api/1/employees/shift/clockout` | [`GetEmployeesShiftClockoutV1`](reference/couriers.md#getemployeesshiftclockoutv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [408](errors.md#http-408), [500](errors.md#http-500) |
| `POST /api/1/employees/shift/is_open` | [`GetEmployeesShiftIsOpenV1`](reference/couriers.md#getemployeesshiftisopenv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [408](errors.md#http-408), [500](errors.md#http-500) |
| `POST /api/1/employees/shifts/by_courier` | [`GetEmployeesShiftsByCourierV1`](reference/couriers.md#getemployeesshiftsbycourierv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [408](errors.md#http-408), [500](errors.md#http-500) |

## Customer categories

| HTTP | Метод Connection | Успех | Ошибки по OpenAPI |
| --- | --- | --- | --- |
| `POST /api/1/loyalty/iiko/customer_category` | [`GetLoyaltyIikoCustomerCategoryV1`](reference/customer-categories.md#getloyaltyiikocustomercategoryv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [408](errors.md#http-408), [500](errors.md#http-500) |
| `POST /api/1/loyalty/iiko/customer_category/add` | [`AddLoyaltyIikoCustomerCategoryV1`](reference/customer-categories.md#addloyaltyiikocustomercategoryv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [408](errors.md#http-408), [500](errors.md#http-500) |
| `POST /api/1/loyalty/iiko/customer_category/remove` | [`RemoveLoyaltyIikoCustomerCategoryV1`](reference/customer-categories.md#removeloyaltyiikocustomercategoryv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [408](errors.md#http-408), [500](errors.md#http-500) |

## Customers

| HTTP | Метод Connection | Успех | Ошибки по OpenAPI |
| --- | --- | --- | --- |
| `POST /api/1/loyalty/iiko/customer/card/add` | [`AddLoyaltyIikoCustomerCardV1`](reference/customers.md#addloyaltyiikocustomercardv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [408](errors.md#http-408), [500](errors.md#http-500) |
| `POST /api/1/loyalty/iiko/customer/card/remove` | [`RemoveLoyaltyIikoCustomerCardV1`](reference/customers.md#removeloyaltyiikocustomercardv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [408](errors.md#http-408), [500](errors.md#http-500) |
| `POST /api/1/loyalty/iiko/customer/create_or_update` | [`CreateLoyaltyIikoCustomerOrUpdateV1`](reference/customers.md#createloyaltyiikocustomerorupdatev1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [408](errors.md#http-408), [500](errors.md#http-500) |
| `POST /api/1/loyalty/iiko/customer/info` | [`GetLoyaltyIikoCustomerInfoV1`](reference/customers.md#getloyaltyiikocustomerinfov1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [408](errors.md#http-408), [500](errors.md#http-500) |
| `POST /api/1/loyalty/iiko/customer/program/add` | [`AddLoyaltyIikoCustomerProgramV1`](reference/customers.md#addloyaltyiikocustomerprogramv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [408](errors.md#http-408), [500](errors.md#http-500) |
| `POST /api/1/loyalty/iiko/customer/wallet/cancel_hold` | [`CancelLoyaltyIikoCustomerWalletHoldV1`](reference/customers.md#cancelloyaltyiikocustomerwalletholdv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [408](errors.md#http-408), [500](errors.md#http-500) |
| `POST /api/1/loyalty/iiko/customer/wallet/chargeoff` | [`GetLoyaltyIikoCustomerWalletChargeoffV1`](reference/customers.md#getloyaltyiikocustomerwalletchargeoffv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [408](errors.md#http-408), [500](errors.md#http-500) |
| `POST /api/1/loyalty/iiko/customer/wallet/hold` | [`GetLoyaltyIikoCustomerWalletHoldV1`](reference/customers.md#getloyaltyiikocustomerwalletholdv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [408](errors.md#http-408), [500](errors.md#http-500) |
| `POST /api/1/loyalty/iiko/customer/wallet/topup` | [`GetLoyaltyIikoCustomerWalletTopupV1`](reference/customers.md#getloyaltyiikocustomerwallettopupv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [408](errors.md#http-408), [500](errors.md#http-500) |
| `POST /api/1/loyalty/iiko/delete_customers` | [`DeleteLoyaltyIikoCustomersV1`](reference/customers.md#deleteloyaltyiikocustomersv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [408](errors.md#http-408), [500](errors.md#http-500) |
| `POST /api/1/loyalty/iiko/get_counters` | [`GetLoyaltyIikoCountersV1`](reference/customers.md#getloyaltyiikocountersv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [408](errors.md#http-408), [500](errors.md#http-500) |
| `POST /api/1/loyalty/iiko/restore_customers` | [`RestoreLoyaltyIikoCustomersV1`](reference/customers.md#restoreloyaltyiikocustomersv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [408](errors.md#http-408), [500](errors.md#http-500) |

## Deliveries: Create and update

| HTTP | Метод Connection | Успех | Ошибки по OpenAPI |
| --- | --- | --- | --- |
| `POST /api/1/deliveries/add_items` | [`AddDeliveriesItemsV1`](reference/deliveries-create-and-update.md#adddeliveriesitemsv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [408](errors.md#http-408), [500](errors.md#http-500) |
| `POST /api/1/deliveries/add_payments` | [`AddDeliveriesPaymentsV1`](reference/deliveries-create-and-update.md#adddeliveriespaymentsv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [408](errors.md#http-408), [500](errors.md#http-500) |
| `POST /api/1/deliveries/cancel` | [`CancelDeliveriesV1`](reference/deliveries-create-and-update.md#canceldeliveriesv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [408](errors.md#http-408), [500](errors.md#http-500) |
| `POST /api/1/deliveries/cancel_confirmation` | [`CancelDeliveriesConfirmationV1`](reference/deliveries-create-and-update.md#canceldeliveriesconfirmationv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [408](errors.md#http-408), [500](errors.md#http-500) |
| `POST /api/1/deliveries/change_comment` | [`ChangeDeliveriesCommentV1`](reference/deliveries-create-and-update.md#changedeliveriescommentv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [408](errors.md#http-408), [500](errors.md#http-500) |
| `POST /api/1/deliveries/change_complete_before` | [`ChangeDeliveriesCompleteBeforeV1`](reference/deliveries-create-and-update.md#changedeliveriescompletebeforev1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [408](errors.md#http-408), [500](errors.md#http-500) |
| `POST /api/1/deliveries/change_delivery_point` | [`ChangeDeliveriesDeliveryPointV1`](reference/deliveries-create-and-update.md#changedeliveriesdeliverypointv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [408](errors.md#http-408), [500](errors.md#http-500) |
| `POST /api/1/deliveries/change_driver_info` | [`ChangeDeliveriesDriverInfoV1`](reference/deliveries-create-and-update.md#changedeliveriesdriverinfov1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [408](errors.md#http-408), [500](errors.md#http-500) |
| `POST /api/1/deliveries/change_external_data` | [`ChangeDeliveriesExternalDataV1`](reference/deliveries-create-and-update.md#changedeliveriesexternaldatav1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [408](errors.md#http-408), [500](errors.md#http-500) |
| `POST /api/1/deliveries/change_operator` | [`ChangeDeliveriesOperatorV1`](reference/deliveries-create-and-update.md#changedeliveriesoperatorv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [408](errors.md#http-408), [500](errors.md#http-500) |
| `POST /api/1/deliveries/change_payments` | [`ChangeDeliveriesPaymentsV1`](reference/deliveries-create-and-update.md#changedeliveriespaymentsv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [408](errors.md#http-408), [500](errors.md#http-500) |
| `POST /api/1/deliveries/change_service_type` | [`ChangeDeliveriesServiceTypeV1`](reference/deliveries-create-and-update.md#changedeliveriesservicetypev1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [408](errors.md#http-408), [500](errors.md#http-500) |
| `POST /api/1/deliveries/close` | [`CloseDeliveriesV1`](reference/deliveries-create-and-update.md#closedeliveriesv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [408](errors.md#http-408), [500](errors.md#http-500) |
| `POST /api/1/deliveries/confirm` | [`ConfirmDeliveriesV1`](reference/deliveries-create-and-update.md#confirmdeliveriesv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [408](errors.md#http-408), [500](errors.md#http-500) |
| `POST /api/1/deliveries/create` | [`CreateDeliveryV1`](reference/deliveries-create-and-update.md#createdeliveryv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [408](errors.md#http-408), [500](errors.md#http-500) |
| `POST /api/1/deliveries/print_delivery_bill` | [`PrintDeliveriesDeliveryBillV1`](reference/deliveries-create-and-update.md#printdeliveriesdeliverybillv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [408](errors.md#http-408), [500](errors.md#http-500) |
| `POST /api/1/deliveries/update_order_courier` | [`UpdateDeliveriesOrderCourierV1`](reference/deliveries-create-and-update.md#updatedeliveriesordercourierv1) · deprecated | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [408](errors.md#http-408), [500](errors.md#http-500) |
| `POST /api/1/deliveries/update_order_delivery_status` | [`UpdateDeliveriesOrderDeliveryStatusV1`](reference/deliveries-create-and-update.md#updatedeliveriesorderdeliverystatusv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [408](errors.md#http-408), [500](errors.md#http-500) |
| `POST /api/1/deliveries/update_order_payments` | [`UpdateDeliveriesOrderPaymentsV1`](reference/deliveries-create-and-update.md#updatedeliveriesorderpaymentsv1) · deprecated | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [408](errors.md#http-408), [500](errors.md#http-500) |
| `POST /api/1/deliveries/update_order_problem` | [`UpdateDeliveriesOrderProblemV1`](reference/deliveries-create-and-update.md#updatedeliveriesorderproblemv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [408](errors.md#http-408), [500](errors.md#http-500) |
| `POST /api/1/deliveries/update_tracking_link` | [`UpdateDeliveryTrackingLinkV1`](reference/deliveries-create-and-update.md#updatedeliverytrackinglinkv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [408](errors.md#http-408), [500](errors.md#http-500) |
| `POST /api/1/order/print_bill` | [`PrintOrderBillV1`](reference/deliveries-create-and-update.md#printorderbillv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [408](errors.md#http-408), [500](errors.md#http-500) |

## Deliveries: Retrieve

| HTTP | Метод Connection | Успех | Ошибки по OpenAPI |
| --- | --- | --- | --- |
| `POST /api/1/deliveries/by_delivery_date_and_phone` | [`GetDeliveriesByDeliveryDateAndPhoneV1`](reference/deliveries-retrieve.md#getdeliveriesbydeliverydateandphonev1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [408](errors.md#http-408), [500](errors.md#http-500) |
| `POST /api/1/deliveries/by_delivery_date_and_source_key_and_filter` | [`GetDeliveriesByDeliveryDateAndSourceKeyAndFilterV1`](reference/deliveries-retrieve.md#getdeliveriesbydeliverydateandsourcekeyandfilterv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [408](errors.md#http-408), [500](errors.md#http-500) |
| `POST /api/1/deliveries/by_delivery_date_and_status` | [`GetDeliveriesByDeliveryDateAndStatusV1`](reference/deliveries-retrieve.md#getdeliveriesbydeliverydateandstatusv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [408](errors.md#http-408), [500](errors.md#http-500) |
| `POST /api/1/deliveries/by_id` | [`GetDeliveriesByIDV1`](reference/deliveries-retrieve.md#getdeliveriesbyidv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [408](errors.md#http-408), [500](errors.md#http-500) |
| `POST /api/1/deliveries/by_revision` | [`GetDeliveriesByRevisionV1`](reference/deliveries-retrieve.md#getdeliveriesbyrevisionv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [408](errors.md#http-408), [500](errors.md#http-500) |
| `POST /api/1/deliveries/history/by_delivery_date_and_phone` | [`GetDeliveriesHistoryByDeliveryDateAndPhoneV1`](reference/deliveries-retrieve.md#getdeliverieshistorybydeliverydateandphonev1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [408](errors.md#http-408), [500](errors.md#http-500) |

## Delivery restrictions

| HTTP | Метод Connection | Успех | Ошибки по OpenAPI |
| --- | --- | --- | --- |
| `POST /api/1/delivery_restrictions` | [`GetDeliveryRestrictionsV1`](reference/delivery-restrictions.md#getdeliveryrestrictionsv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [408](errors.md#http-408), [500](errors.md#http-500) |
| `POST /api/1/delivery_restrictions/allowed` | [`AllowedDeliveryRestrictionsV1`](reference/delivery-restrictions.md#alloweddeliveryrestrictionsv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [408](errors.md#http-408), [500](errors.md#http-500) |
| `POST /api/business_hours_and_mapping/v2/allowed` | [`AllowedBusinessHoursAndMappingV2`](reference/delivery-restrictions.md#allowedbusinesshoursandmappingv2) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [408](errors.md#http-408), [500](errors.md#http-500) |
| `POST /api/business_hours_and_mapping/v2/list` | [`ListBusinessHoursAndMappingsV2`](reference/delivery-restrictions.md#listbusinesshoursandmappingsv2) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [408](errors.md#http-408), [500](errors.md#http-500) |

## Deprecated

| HTTP | Метод Connection | Успех | Ошибки по OpenAPI |
| --- | --- | --- | --- |
| `GET /api/1/organizations` | [`GetOrganizationsLegacyV1`](reference/deprecated.md#getorganizationslegacyv1) · deprecated | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [408](errors.md#http-408), [500](errors.md#http-500) |

## Dictionaries

| HTTP | Метод Connection | Успех | Ошибки по OpenAPI |
| --- | --- | --- | --- |
| `POST /api/1/cancel_causes` | [`GetCancelCausesV1`](reference/dictionaries.md#getcancelcausesv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [408](errors.md#http-408), [500](errors.md#http-500) |
| `POST /api/1/deliveries/order_types` | [`GetDeliveriesOrderTypesV1`](reference/dictionaries.md#getdeliveriesordertypesv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [408](errors.md#http-408), [500](errors.md#http-500) |
| `POST /api/1/discounts` | [`GetDiscountsV1`](reference/dictionaries.md#getdiscountsv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [408](errors.md#http-408), [500](errors.md#http-500) |
| `POST /api/1/payment_types` | [`GetPaymentTypesV1`](reference/dictionaries.md#getpaymenttypesv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [408](errors.md#http-408), [500](errors.md#http-500) |
| `POST /api/1/removal_types` | [`GetRemovalTypesV1`](reference/dictionaries.md#getremovaltypesv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [408](errors.md#http-408), [500](errors.md#http-500) |
| `POST /api/1/tips_types` | [`GetTipsTypesV1`](reference/dictionaries.md#gettipstypesv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [408](errors.md#http-408), [500](errors.md#http-500) |

## Discounts and promotions

| HTTP | Метод Connection | Успех | Ошибки по OpenAPI |
| --- | --- | --- | --- |
| `POST /api/1/loyalty/iiko/calculate` | [`CalculateLoyaltyIikoV1`](reference/discounts-and-promotions.md#calculateloyaltyiikov1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [408](errors.md#http-408), [500](errors.md#http-500) |
| `POST /api/1/loyalty/iiko/coupons/by_series` | [`GetLoyaltyIikoCouponsBySeriesV1`](reference/discounts-and-promotions.md#getloyaltyiikocouponsbyseriesv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [408](errors.md#http-408), [500](errors.md#http-500) |
| `POST /api/1/loyalty/iiko/coupons/info` | [`GetLoyaltyIikoCouponsInfoV1`](reference/discounts-and-promotions.md#getloyaltyiikocouponsinfov1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [408](errors.md#http-408), [500](errors.md#http-500) |
| `POST /api/1/loyalty/iiko/coupons/series` | [`GetLoyaltyIikoCouponsSeriesV1`](reference/discounts-and-promotions.md#getloyaltyiikocouponsseriesv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [408](errors.md#http-408), [500](errors.md#http-500) |
| `POST /api/1/loyalty/iiko/manual_condition` | [`GetLoyaltyIikoManualConditionV1`](reference/discounts-and-promotions.md#getloyaltyiikomanualconditionv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [408](errors.md#http-408), [500](errors.md#http-500) |
| `POST /api/1/loyalty/iiko/program` | [`GetLoyaltyIikoProgramV1`](reference/discounts-and-promotions.md#getloyaltyiikoprogramv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [408](errors.md#http-408), [500](errors.md#http-500) |

## Drafts

| HTTP | Метод Connection | Успех | Ошибки по OpenAPI |
| --- | --- | --- | --- |
| `POST /api/1/deliveries/drafts/by_filter` | [`GetDeliveriesDraftsByFilterV1`](reference/drafts.md#getdeliveriesdraftsbyfilterv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [408](errors.md#http-408), [500](errors.md#http-500) |
| `POST /api/1/deliveries/drafts/by_id` | [`GetDeliveriesDraftsByIDV1`](reference/drafts.md#getdeliveriesdraftsbyidv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [408](errors.md#http-408), [500](errors.md#http-500) |
| `POST /api/1/deliveries/drafts/commit` | [`GetDeliveriesDraftsCommitV1`](reference/drafts.md#getdeliveriesdraftscommitv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [408](errors.md#http-408), [500](errors.md#http-500) |
| `POST /api/1/deliveries/drafts/create` | [`CreateDeliveriesDraftsV1`](reference/drafts.md#createdeliveriesdraftsv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [408](errors.md#http-408), [500](errors.md#http-500) |
| `POST /api/1/deliveries/drafts/delete` | [`DeleteDeliveriesDraftsV1`](reference/drafts.md#deletedeliveriesdraftsv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [408](errors.md#http-408), [500](errors.md#http-500) |
| `POST /api/1/deliveries/drafts/lock` | [`GetDeliveriesDraftsLockV1`](reference/drafts.md#getdeliveriesdraftslockv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [408](errors.md#http-408), [500](errors.md#http-500) |
| `POST /api/1/deliveries/drafts/save` | [`GetDeliveriesDraftsSaveV1`](reference/drafts.md#getdeliveriesdraftssavev1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [408](errors.md#http-408), [500](errors.md#http-500) |
| `POST /api/1/deliveries/drafts/unlock` | [`GetDeliveriesDraftsUnlockV1`](reference/drafts.md#getdeliveriesdraftsunlockv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [408](errors.md#http-408), [500](errors.md#http-500) |

## Employees.Attendance

| HTTP | Метод Connection | Успех | Ошибки по OpenAPI |
| --- | --- | --- | --- |
| `POST /api/employees/v1/attendance-type/list` | [`ListEmployeesAttendanceTypesV1`](reference/employees-attendance.md#listemployeesattendancetypesv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [404](errors.md#http-404), [429](errors.md#http-429), [500](errors.md#http-500), [502](errors.md#http-502) |
| `POST /api/employees/v1/attendance/availability/list` | [`ListEmployeesAttendanceAvailabilitiesV1`](reference/employees-attendance.md#listemployeesattendanceavailabilitiesv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [404](errors.md#http-404), [429](errors.md#http-429), [500](errors.md#http-500), [502](errors.md#http-502) |
| `POST /api/employees/v1/attendance/create` | [`CreateEmployeesAttendanceV1`](reference/employees-attendance.md#createemployeesattendancev1) | 201 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [404](errors.md#http-404), [409](errors.md#http-409), [422](errors.md#http-422), [429](errors.md#http-429), [500](errors.md#http-500), [502](errors.md#http-502) |
| `POST /api/employees/v1/attendance/delete` | [`DeleteEmployeesAttendanceV1`](reference/employees-attendance.md#deleteemployeesattendancev1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [404](errors.md#http-404), [409](errors.md#http-409), [422](errors.md#http-422), [429](errors.md#http-429), [500](errors.md#http-500), [502](errors.md#http-502) |
| `POST /api/employees/v1/attendance/list` | [`ListEmployeesAttendancesV1`](reference/employees-attendance.md#listemployeesattendancesv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [404](errors.md#http-404), [429](errors.md#http-429), [500](errors.md#http-500), [502](errors.md#http-502) |
| `POST /api/employees/v1/attendance/update` | [`UpdateEmployeesAttendanceV1`](reference/employees-attendance.md#updateemployeesattendancev1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [404](errors.md#http-404), [409](errors.md#http-409), [422](errors.md#http-422), [429](errors.md#http-429), [500](errors.md#http-500), [502](errors.md#http-502) |

## Employees.Employees

| HTTP | Метод Connection | Успех | Ошибки по OpenAPI |
| --- | --- | --- | --- |
| `POST /api/employees/v1/employee/create` | [`CreateEmployeesEmployeeV1`](reference/employees-employees.md#createemployeesemployeev1) | 201 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [404](errors.md#http-404), [409](errors.md#http-409), [422](errors.md#http-422), [429](errors.md#http-429), [500](errors.md#http-500), [502](errors.md#http-502) |
| `POST /api/employees/v1/employee/fire` | [`FireEmployeesEmployeeV1`](reference/employees-employees.md#fireemployeesemployeev1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [404](errors.md#http-404), [429](errors.md#http-429), [500](errors.md#http-500), [502](errors.md#http-502) |
| `POST /api/employees/v1/employee/get` | [`GetEmployeesEmployeeV1`](reference/employees-employees.md#getemployeesemployeev1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [404](errors.md#http-404), [429](errors.md#http-429), [500](errors.md#http-500), [502](errors.md#http-502) |
| `POST /api/employees/v1/employee/list` | [`ListEmployeesEmployeesV1`](reference/employees-employees.md#listemployeesemployeesv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [429](errors.md#http-429), [500](errors.md#http-500), [502](errors.md#http-502) |
| `POST /api/employees/v1/employee/restore` | [`RestoreEmployeesEmployeeV1`](reference/employees-employees.md#restoreemployeesemployeev1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [404](errors.md#http-404), [429](errors.md#http-429), [500](errors.md#http-500), [502](errors.md#http-502) |
| `POST /api/employees/v1/employee/update` | [`UpdateEmployeesEmployeeV1`](reference/employees-employees.md#updateemployeesemployeev1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [404](errors.md#http-404), [409](errors.md#http-409), [422](errors.md#http-422), [429](errors.md#http-429), [500](errors.md#http-500), [502](errors.md#http-502) |

## Employees.Positions

| HTTP | Метод Connection | Успех | Ошибки по OpenAPI |
| --- | --- | --- | --- |
| `POST /api/employees/v1/positions/get` | [`GetEmployeesPositionsV1`](reference/employees-positions.md#getemployeespositionsv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [404](errors.md#http-404), [405](errors.md#http-405), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/employees/v1/positions/list` | [`ListEmployeesPositionsV1`](reference/employees-positions.md#listemployeespositionsv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [405](errors.md#http-405), [429](errors.md#http-429), [500](errors.md#http-500) |

## Employees.Reports

| HTTP | Метод Connection | Успех | Ошибки по OpenAPI |
| --- | --- | --- | --- |
| `POST /api/employees/v1/reports/personal` | [`GetEmployeesReportsPersonalV1`](reference/employees-reports.md#getemployeesreportspersonalv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [404](errors.md#http-404), [429](errors.md#http-429), [500](errors.md#http-500), [502](errors.md#http-502) |
| `POST /api/employees/v1/reports/transaction_totals` | [`GetEmployeesReportsTransactionTotalsV1`](reference/employees-reports.md#getemployeesreportstransactiontotalsv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [404](errors.md#http-404), [429](errors.md#http-429), [500](errors.md#http-500), [502](errors.md#http-502) |

## Employees.Salary

| HTTP | Метод Connection | Успех | Ошибки по OpenAPI |
| --- | --- | --- | --- |
| `POST /api/employees/v1/salary/get` | [`GetEmployeesSalaryV1`](reference/employees-salary.md#getemployeessalaryv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [404](errors.md#http-404), [429](errors.md#http-429), [500](errors.md#http-500), [502](errors.md#http-502) |
| `POST /api/employees/v1/salary/list` | [`ListEmployeesSalariesV1`](reference/employees-salary.md#listemployeessalariesv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [404](errors.md#http-404), [429](errors.md#http-429), [500](errors.md#http-500), [502](errors.md#http-502) |
| `POST /api/employees/v1/salary/set` | [`SetEmployeesSalaryV1`](reference/employees-salary.md#setemployeessalaryv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [404](errors.md#http-404), [409](errors.md#http-409), [422](errors.md#http-422), [429](errors.md#http-429), [500](errors.md#http-500), [502](errors.md#http-502) |

## Employees.Schedule

| HTTP | Метод Connection | Успех | Ошибки по OpenAPI |
| --- | --- | --- | --- |
| `POST /api/employees/v1/schedule/create` | [`CreateEmployeesScheduleV1`](reference/employees-schedule.md#createemployeesschedulev1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [404](errors.md#http-404), [409](errors.md#http-409), [422](errors.md#http-422), [429](errors.md#http-429), [500](errors.md#http-500), [502](errors.md#http-502) |
| `POST /api/employees/v1/schedule/delete` | [`DeleteEmployeesScheduleV1`](reference/employees-schedule.md#deleteemployeesschedulev1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [404](errors.md#http-404), [409](errors.md#http-409), [422](errors.md#http-422), [429](errors.md#http-429), [500](errors.md#http-500), [502](errors.md#http-502) |
| `POST /api/employees/v1/schedule/list` | [`ListEmployeesSchedulesV1`](reference/employees-schedule.md#listemployeesschedulesv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [404](errors.md#http-404), [409](errors.md#http-409), [429](errors.md#http-429), [500](errors.md#http-500), [502](errors.md#http-502) |
| `POST /api/employees/v1/schedule/schedule_types/list` | [`ListEmployeesScheduleScheduleTypesV1`](reference/employees-schedule.md#listemployeesschedulescheduletypesv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [404](errors.md#http-404), [429](errors.md#http-429), [500](errors.md#http-500), [502](errors.md#http-502) |
| `POST /api/employees/v1/schedule/update` | [`UpdateEmployeesScheduleV1`](reference/employees-schedule.md#updateemployeesschedulev1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [404](errors.md#http-404), [409](errors.md#http-409), [422](errors.md#http-422), [429](errors.md#http-429), [500](errors.md#http-500), [502](errors.md#http-502) |

## Finance.Account

| HTTP | Метод Connection | Успех | Ошибки по OpenAPI |
| --- | --- | --- | --- |
| `POST /api/finance/v1/account/create` | [`CreateFinanceAccountV1`](reference/finance-account.md#createfinanceaccountv1) | 201 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [404](errors.md#http-404), [409](errors.md#http-409), [422](errors.md#http-422), [429](errors.md#http-429), [500](errors.md#http-500), [502](errors.md#http-502) |
| `POST /api/finance/v1/account/delete` | [`DeleteFinanceAccountV1`](reference/finance-account.md#deletefinanceaccountv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [404](errors.md#http-404), [409](errors.md#http-409), [422](errors.md#http-422), [429](errors.md#http-429), [500](errors.md#http-500), [502](errors.md#http-502) |
| `POST /api/finance/v1/account/get` | [`GetFinanceAccountV1`](reference/finance-account.md#getfinanceaccountv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [404](errors.md#http-404), [429](errors.md#http-429), [500](errors.md#http-500), [502](errors.md#http-502) |
| `POST /api/finance/v1/account/list` | [`ListFinanceAccountsV1`](reference/finance-account.md#listfinanceaccountsv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [429](errors.md#http-429), [500](errors.md#http-500), [502](errors.md#http-502) |
| `POST /api/finance/v1/account/restore` | [`RestoreFinanceAccountV1`](reference/finance-account.md#restorefinanceaccountv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [404](errors.md#http-404), [409](errors.md#http-409), [422](errors.md#http-422), [429](errors.md#http-429), [500](errors.md#http-500), [502](errors.md#http-502) |
| `POST /api/finance/v1/account/update` | [`UpdateFinanceAccountV1`](reference/finance-account.md#updatefinanceaccountv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [404](errors.md#http-404), [409](errors.md#http-409), [422](errors.md#http-422), [429](errors.md#http-429), [500](errors.md#http-500), [502](errors.md#http-502) |

## Finance.AccountPosting

| HTTP | Метод Connection | Успех | Ошибки по OpenAPI |
| --- | --- | --- | --- |
| `POST /api/finance/v1/account-posting/list` | [`ListFinanceAccountPostingsV1`](reference/finance-accountposting.md#listfinanceaccountpostingsv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [404](errors.md#http-404), [429](errors.md#http-429), [500](errors.md#http-500), [502](errors.md#http-502) |

## Finance.AccountTransactions

| HTTP | Метод Connection | Успех | Ошибки по OpenAPI |
| --- | --- | --- | --- |
| `POST /api/finance/v1/account_transactions/list` | [`ListFinanceAccountTransactionsV1`](reference/finance-accounttransactions.md#listfinanceaccounttransactionsv1) | 200 | — |

## Finance.AccountType

| HTTP | Метод Connection | Успех | Ошибки по OpenAPI |
| --- | --- | --- | --- |
| `POST /api/finance/v1/account-type/list` | [`ListFinanceAccountTypesV1`](reference/finance-accounttype.md#listfinanceaccounttypesv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [429](errors.md#http-429), [500](errors.md#http-500) |

## Finance.BalanceSheet

| HTTP | Метод Connection | Успех | Ошибки по OpenAPI |
| --- | --- | --- | --- |
| `POST /api/finance/v1/balance-sheet/list` | [`ListFinanceBalanceSheetsV1`](reference/finance-balancesheet.md#listfinancebalancesheetsv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [404](errors.md#http-404), [429](errors.md#http-429), [500](errors.md#http-500), [502](errors.md#http-502) |

## Finance.CashFlowCategory

| HTTP | Метод Connection | Успех | Ошибки по OpenAPI |
| --- | --- | --- | --- |
| `POST /api/finance/v1/cash-flow-category/create` | [`CreateFinanceCashFlowCategoryV1`](reference/finance-cashflowcategory.md#createfinancecashflowcategoryv1) | 201 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [404](errors.md#http-404), [409](errors.md#http-409), [422](errors.md#http-422), [429](errors.md#http-429), [500](errors.md#http-500), [502](errors.md#http-502) |
| `POST /api/finance/v1/cash-flow-category/delete` | [`DeleteFinanceCashFlowCategoryV1`](reference/finance-cashflowcategory.md#deletefinancecashflowcategoryv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [404](errors.md#http-404), [409](errors.md#http-409), [422](errors.md#http-422), [429](errors.md#http-429), [500](errors.md#http-500), [502](errors.md#http-502) |
| `POST /api/finance/v1/cash-flow-category/get` | [`GetFinanceCashFlowCategoryV1`](reference/finance-cashflowcategory.md#getfinancecashflowcategoryv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [404](errors.md#http-404), [429](errors.md#http-429), [500](errors.md#http-500), [502](errors.md#http-502) |
| `POST /api/finance/v1/cash-flow-category/list` | [`ListFinanceCashFlowCategoriesV1`](reference/finance-cashflowcategory.md#listfinancecashflowcategoriesv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [429](errors.md#http-429), [500](errors.md#http-500), [502](errors.md#http-502) |
| `POST /api/finance/v1/cash-flow-category/restore` | [`RestoreFinanceCashFlowCategoryV1`](reference/finance-cashflowcategory.md#restorefinancecashflowcategoryv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [404](errors.md#http-404), [409](errors.md#http-409), [422](errors.md#http-422), [429](errors.md#http-429), [500](errors.md#http-500), [502](errors.md#http-502) |
| `POST /api/finance/v1/cash-flow-category/update` | [`UpdateFinanceCashFlowCategoryV1`](reference/finance-cashflowcategory.md#updatefinancecashflowcategoryv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [404](errors.md#http-404), [409](errors.md#http-409), [422](errors.md#http-422), [429](errors.md#http-429), [500](errors.md#http-500), [502](errors.md#http-502) |

## Finance.ChartOfAccounts

| HTTP | Метод Connection | Успех | Ошибки по OpenAPI |
| --- | --- | --- | --- |
| `POST /api/finance/v1/chart-of-accounts/list` | [`ListFinanceChartOfAccountsV1`](reference/finance-chartofaccounts.md#listfinancechartofaccountsv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [429](errors.md#http-429), [500](errors.md#http-500), [502](errors.md#http-502) |

## Finance.Directories

| HTTP | Метод Connection | Успех | Ошибки по OpenAPI |
| --- | --- | --- | --- |
| `POST /api/finance/v1/item-category/list` | [`ListFinanceItemCategoriesV1`](reference/finance-directories.md#listfinanceitemcategoriesv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/finance/v1/tax-category/list` | [`ListFinanceTaxCategoriesV1`](reference/finance-directories.md#listfinancetaxcategoriesv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [429](errors.md#http-429), [500](errors.md#http-500) |

## Finance.DocumentTransactions

| HTTP | Метод Connection | Успех | Ошибки по OpenAPI |
| --- | --- | --- | --- |
| `POST /api/finance/v1/document_transactions/list` | [`ListFinanceDocumentTransactionsV1`](reference/finance-documenttransactions.md#listfinancedocumenttransactionsv1) | 200 | — |

## Finance.IncomingService

| HTTP | Метод Connection | Успех | Ошибки по OpenAPI |
| --- | --- | --- | --- |
| `POST /api/finance/v1/incoming_service/cancel` | [`CancelFinanceIncomingServiceV1`](reference/finance-incomingservice.md#cancelfinanceincomingservicev1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [405](errors.md#http-405), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/finance/v1/incoming_service/create` | [`CreateFinanceIncomingServiceV1`](reference/finance-incomingservice.md#createfinanceincomingservicev1) | 201 | [400](errors.md#http-400), [401](errors.md#http-401), [405](errors.md#http-405), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/finance/v1/incoming_service/get` | [`GetFinanceIncomingServiceV1`](reference/finance-incomingservice.md#getfinanceincomingservicev1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [405](errors.md#http-405), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/finance/v1/incoming_service/list` | [`ListFinanceIncomingServicesV1`](reference/finance-incomingservice.md#listfinanceincomingservicesv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [405](errors.md#http-405), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/finance/v1/incoming_service/post` | [`PostFinanceIncomingServiceV1`](reference/finance-incomingservice.md#postfinanceincomingservicev1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [405](errors.md#http-405), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/finance/v1/incoming_service/unpost` | [`UnpostFinanceIncomingServiceV1`](reference/finance-incomingservice.md#unpostfinanceincomingservicev1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [405](errors.md#http-405), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/finance/v1/incoming_service/update` | [`UpdateFinanceIncomingServiceV1`](reference/finance-incomingservice.md#updatefinanceincomingservicev1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [405](errors.md#http-405), [429](errors.md#http-429), [500](errors.md#http-500) |

## Finance.OutgoingService

| HTTP | Метод Connection | Успех | Ошибки по OpenAPI |
| --- | --- | --- | --- |
| `POST /api/finance/v1/outgoing_service/cancel` | [`CancelFinanceOutgoingServiceV1`](reference/finance-outgoingservice.md#cancelfinanceoutgoingservicev1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [405](errors.md#http-405), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/finance/v1/outgoing_service/create` | [`CreateFinanceOutgoingServiceV1`](reference/finance-outgoingservice.md#createfinanceoutgoingservicev1) | 201 | [400](errors.md#http-400), [401](errors.md#http-401), [405](errors.md#http-405), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/finance/v1/outgoing_service/get` | [`GetFinanceOutgoingServiceV1`](reference/finance-outgoingservice.md#getfinanceoutgoingservicev1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [405](errors.md#http-405), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/finance/v1/outgoing_service/list` | [`ListFinanceOutgoingServicesV1`](reference/finance-outgoingservice.md#listfinanceoutgoingservicesv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [405](errors.md#http-405), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/finance/v1/outgoing_service/post` | [`PostFinanceOutgoingServiceV1`](reference/finance-outgoingservice.md#postfinanceoutgoingservicev1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [405](errors.md#http-405), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/finance/v1/outgoing_service/unpost` | [`UnpostFinanceOutgoingServiceV1`](reference/finance-outgoingservice.md#unpostfinanceoutgoingservicev1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [405](errors.md#http-405), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/finance/v1/outgoing_service/update` | [`UpdateFinanceOutgoingServiceV1`](reference/finance-outgoingservice.md#updatefinanceoutgoingservicev1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [405](errors.md#http-405), [429](errors.md#http-429), [500](errors.md#http-500) |

## Inventory.Catalogs

| HTTP | Метод Connection | Успех | Ошибки по OpenAPI |
| --- | --- | --- | --- |
| `POST /api/inventory/v1/accounting_categories/get` | [`GetInventoryAccountingCategoriesV1`](reference/inventory-catalogs.md#getinventoryaccountingcategoriesv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [404](errors.md#http-404), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v1/accounting_categories/list` | [`ListInventoryAccountingCategoriesV1`](reference/inventory-catalogs.md#listinventoryaccountingcategoriesv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v1/conceptions/get` | [`GetInventoryConceptionsV1`](reference/inventory-catalogs.md#getinventoryconceptionsv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [404](errors.md#http-404), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v1/conceptions/list` | [`ListInventoryConceptionsV1`](reference/inventory-catalogs.md#listinventoryconceptionsv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v1/measure_units/get` | [`GetInventoryMeasureUnitsV1`](reference/inventory-catalogs.md#getinventorymeasureunitsv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [404](errors.md#http-404), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v1/measure_units/list` | [`ListInventoryMeasureUnitsV1`](reference/inventory-catalogs.md#listinventorymeasureunitsv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v1/payment_types/get` | [`GetInventoryPaymentTypesV1`](reference/inventory-catalogs.md#getinventorypaymenttypesv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [404](errors.md#http-404), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v1/payment_types/list` | [`ListInventoryPaymentTypesV1`](reference/inventory-catalogs.md#listinventorypaymenttypesv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [429](errors.md#http-429), [500](errors.md#http-500) |

## Inventory.CostPrices

| HTTP | Метод Connection | Успех | Ошибки по OpenAPI |
| --- | --- | --- | --- |
| `POST /api/inventory/v1/costings/calculate` | [`CalculateInventoryCostingsV1`](reference/inventory-costprices.md#calculateinventorycostingsv1) · deprecated | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [405](errors.md#http-405), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v2/costings/calculate` | [`CalculateInventoryCostingsV2`](reference/inventory-costprices.md#calculateinventorycostingsv2) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [405](errors.md#http-405), [429](errors.md#http-429), [500](errors.md#http-500) |

## Inventory.Counteragents

| HTTP | Метод Connection | Успех | Ошибки по OpenAPI |
| --- | --- | --- | --- |
| `POST /api/inventory/v1/counteragents/create` | [`CreateInventoryCounteragentsV1`](reference/inventory-counteragents.md#createinventorycounteragentsv1) | 201 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [405](errors.md#http-405), [409](errors.md#http-409), [429](errors.md#http-429), [500](errors.md#http-500), [502](errors.md#http-502) |
| `POST /api/inventory/v1/counteragents/get` | [`GetInventoryCounteragentsV1`](reference/inventory-counteragents.md#getinventorycounteragentsv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [404](errors.md#http-404), [405](errors.md#http-405), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v1/counteragents/list` | [`ListInventoryCounteragentsV1`](reference/inventory-counteragents.md#listinventorycounteragentsv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [405](errors.md#http-405), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v1/counteragents/pricelist/create` | [`CreateInventoryCounteragentsPricelistV1`](reference/inventory-counteragents.md#createinventorycounteragentspricelistv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [404](errors.md#http-404), [405](errors.md#http-405), [429](errors.md#http-429), [500](errors.md#http-500), [502](errors.md#http-502), [504](errors.md#http-504) |
| `POST /api/inventory/v1/counteragents/pricelist/delete` | [`DeleteInventoryCounteragentsPricelistV1`](reference/inventory-counteragents.md#deleteinventorycounteragentspricelistv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [404](errors.md#http-404), [405](errors.md#http-405), [429](errors.md#http-429), [500](errors.md#http-500), [502](errors.md#http-502), [504](errors.md#http-504) |
| `POST /api/inventory/v1/counteragents/pricelist/list` | [`ListInventoryCounteragentsPricelistsV1`](reference/inventory-counteragents.md#listinventorycounteragentspricelistsv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [404](errors.md#http-404), [405](errors.md#http-405), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v1/counteragents/pricelist/update` | [`UpdateInventoryCounteragentsPricelistV1`](reference/inventory-counteragents.md#updateinventorycounteragentspricelistv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [404](errors.md#http-404), [405](errors.md#http-405), [429](errors.md#http-429), [500](errors.md#http-500), [502](errors.md#http-502), [504](errors.md#http-504) |
| `POST /api/inventory/v1/counteragents/update` | [`UpdateInventoryCounteragentsV1`](reference/inventory-counteragents.md#updateinventorycounteragentsv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [404](errors.md#http-404), [405](errors.md#http-405), [409](errors.md#http-409), [429](errors.md#http-429), [500](errors.md#http-500), [502](errors.md#http-502) |

## Inventory.DisassembleDocument

| HTTP | Метод Connection | Успех | Ошибки по OpenAPI |
| --- | --- | --- | --- |
| `POST /api/inventory/v1/disassemble_document/cancel` | [`CancelInventoryDisassembleDocumentV1`](reference/inventory-disassembledocument.md#cancelinventorydisassembledocumentv1) · deprecated | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [405](errors.md#http-405), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v1/disassemble_document/create` | [`CreateInventoryDisassembleDocumentV1`](reference/inventory-disassembledocument.md#createinventorydisassembledocumentv1) · deprecated | 201 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [429](errors.md#http-429), [500](errors.md#http-500), [502](errors.md#http-502) |
| `POST /api/inventory/v1/disassemble_document/get` | [`GetInventoryDisassembleDocumentV1`](reference/inventory-disassembledocument.md#getinventorydisassembledocumentv1) · deprecated | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [404](errors.md#http-404), [429](errors.md#http-429), [500](errors.md#http-500), [502](errors.md#http-502) |
| `POST /api/inventory/v1/disassemble_document/list` | [`ListInventoryDisassembleDocumentsV1`](reference/inventory-disassembledocument.md#listinventorydisassembledocumentsv1) · deprecated | 200 | [400](errors.md#http-400) |
| `POST /api/inventory/v1/disassemble_document/post` | [`PostInventoryDisassembleDocumentV1`](reference/inventory-disassembledocument.md#postinventorydisassembledocumentv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [405](errors.md#http-405), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v1/disassemble_document/unpost` | [`UnpostInventoryDisassembleDocumentV1`](reference/inventory-disassembledocument.md#unpostinventorydisassembledocumentv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [405](errors.md#http-405), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v1/disassemble_document/update` | [`UpdateInventoryDisassembleDocumentV1`](reference/inventory-disassembledocument.md#updateinventorydisassembledocumentv1) · deprecated | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [409](errors.md#http-409), [429](errors.md#http-429), [500](errors.md#http-500), [502](errors.md#http-502) |
| `POST /api/inventory/v2/disassemble_document/create` | [`CreateInventoryDisassembleDocumentV2`](reference/inventory-disassembledocument.md#createinventorydisassembledocumentv2) | 201 | [400](errors.md#http-400), [401](errors.md#http-401), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v2/disassemble_document/delete` | [`DeleteInventoryDisassembleDocumentV2`](reference/inventory-disassembledocument.md#deleteinventorydisassembledocumentv2) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [405](errors.md#http-405), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v2/disassemble_document/get` | [`GetInventoryDisassembleDocumentV2`](reference/inventory-disassembledocument.md#getinventorydisassembledocumentv2) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [404](errors.md#http-404), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v2/disassemble_document/list` | [`ListInventoryDisassembleDocumentsV2`](reference/inventory-disassembledocument.md#listinventorydisassembledocumentsv2) | 200 | [400](errors.md#http-400), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v2/disassemble_document/restore` | [`RestoreInventoryDisassembleDocumentV2`](reference/inventory-disassembledocument.md#restoreinventorydisassembledocumentv2) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [405](errors.md#http-405), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v2/disassemble_document/update` | [`UpdateInventoryDisassembleDocumentV2`](reference/inventory-disassembledocument.md#updateinventorydisassembledocumentv2) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [409](errors.md#http-409), [429](errors.md#http-429), [500](errors.md#http-500) |

## Inventory.IncomingInventory

| HTTP | Метод Connection | Успех | Ошибки по OpenAPI |
| --- | --- | --- | --- |
| `POST /api/inventory/v1/incoming_inventory/cancel` | [`CancelInventoryIncomingInventoryV1`](reference/inventory-incominginventory.md#cancelinventoryincominginventoryv1) · deprecated | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [405](errors.md#http-405), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v1/incoming_inventory/create` | [`CreateInventoryIncomingInventoryV1`](reference/inventory-incominginventory.md#createinventoryincominginventoryv1) | 201 | [400](errors.md#http-400), [401](errors.md#http-401), [405](errors.md#http-405), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v1/incoming_inventory/get` | [`GetInventoryIncomingInventoryV1`](reference/inventory-incominginventory.md#getinventoryincominginventoryv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [405](errors.md#http-405), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v1/incoming_inventory/list` | [`ListInventoryIncomingInventoriesV1`](reference/inventory-incominginventory.md#listinventoryincominginventoriesv1) · deprecated | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [405](errors.md#http-405), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v1/incoming_inventory/post` | [`PostInventoryIncomingInventoryV1`](reference/inventory-incominginventory.md#postinventoryincominginventoryv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [405](errors.md#http-405), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v1/incoming_inventory/unpost` | [`UnpostInventoryIncomingInventoryV1`](reference/inventory-incominginventory.md#unpostinventoryincominginventoryv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [405](errors.md#http-405), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v1/incoming_inventory/update` | [`UpdateInventoryIncomingInventoryV1`](reference/inventory-incominginventory.md#updateinventoryincominginventoryv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [405](errors.md#http-405), [409](errors.md#http-409), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v2/incoming_inventory/create` | [`CreateInventoryIncomingInventoryV2`](reference/inventory-incominginventory.md#createinventoryincominginventoryv2) | 201 | [400](errors.md#http-400), [401](errors.md#http-401), [405](errors.md#http-405), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v2/incoming_inventory/delete` | [`DeleteInventoryIncomingInventoryV2`](reference/inventory-incominginventory.md#deleteinventoryincominginventoryv2) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [405](errors.md#http-405), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v2/incoming_inventory/get` | [`GetInventoryIncomingInventoryV2`](reference/inventory-incominginventory.md#getinventoryincominginventoryv2) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [405](errors.md#http-405), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v2/incoming_inventory/list` | [`ListInventoryIncomingInventoriesV2`](reference/inventory-incominginventory.md#listinventoryincominginventoriesv2) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v2/incoming_inventory/post` | [`PostInventoryIncomingInventoryV2`](reference/inventory-incominginventory.md#postinventoryincominginventoryv2) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [405](errors.md#http-405), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v2/incoming_inventory/restore` | [`RestoreInventoryIncomingInventoryV2`](reference/inventory-incominginventory.md#restoreinventoryincominginventoryv2) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [405](errors.md#http-405), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v2/incoming_inventory/unpost` | [`UnpostInventoryIncomingInventoryV2`](reference/inventory-incominginventory.md#unpostinventoryincominginventoryv2) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [405](errors.md#http-405), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v2/incoming_inventory/update` | [`UpdateInventoryIncomingInventoryV2`](reference/inventory-incominginventory.md#updateinventoryincominginventoryv2) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [405](errors.md#http-405), [409](errors.md#http-409), [429](errors.md#http-429), [500](errors.md#http-500) |

## Inventory.IncomingInvoices

| HTTP | Метод Connection | Успех | Ошибки по OpenAPI |
| --- | --- | --- | --- |
| `POST /api/inventory/v1/incoming_invoice/cancel` | [`CancelInventoryIncomingInvoiceV1`](reference/inventory-incominginvoices.md#cancelinventoryincominginvoicev1) · deprecated | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [405](errors.md#http-405), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v1/incoming_invoice/create` | [`CreateInventoryIncomingInvoiceV1`](reference/inventory-incominginvoices.md#createinventoryincominginvoicev1) | 201 | [400](errors.md#http-400), [401](errors.md#http-401), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v1/incoming_invoice/get` | [`GetInventoryIncomingInvoiceV1`](reference/inventory-incominginvoices.md#getinventoryincominginvoicev1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [404](errors.md#http-404), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v1/incoming_invoice/list` | [`ListInventoryIncomingInvoicesV1`](reference/inventory-incominginvoices.md#listinventoryincominginvoicesv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v1/incoming_invoice/modify/add_payment` | [`AddInventoryIncomingInvoiceModifyPaymentV1`](reference/inventory-incominginvoices.md#addinventoryincominginvoicemodifypaymentv1) | 201 | [400](errors.md#http-400), [401](errors.md#http-401), [405](errors.md#http-405), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v1/incoming_invoice/patch/set_payment_date` | [`SetInventoryIncomingInvoicePatchPaymentDateV1`](reference/inventory-incominginvoices.md#setinventoryincominginvoicepatchpaymentdatev1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [405](errors.md#http-405), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v1/incoming_invoice/post` | [`PostInventoryIncomingInvoiceV1`](reference/inventory-incominginvoices.md#postinventoryincominginvoicev1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [405](errors.md#http-405), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v1/incoming_invoice/unpost` | [`UnpostInventoryIncomingInvoiceV1`](reference/inventory-incominginvoices.md#unpostinventoryincominginvoicev1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [405](errors.md#http-405), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v1/incoming_invoice/update` | [`UpdateInventoryIncomingInvoiceV1`](reference/inventory-incominginvoices.md#updateinventoryincominginvoicev1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [409](errors.md#http-409), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v2/incoming_invoice/create` | [`CreateInventoryIncomingInvoiceV2`](reference/inventory-incominginvoices.md#createinventoryincominginvoicev2) | 201 | [400](errors.md#http-400), [401](errors.md#http-401), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v2/incoming_invoice/delete` | [`DeleteInventoryIncomingInvoiceV2`](reference/inventory-incominginvoices.md#deleteinventoryincominginvoicev2) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [405](errors.md#http-405), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v2/incoming_invoice/get` | [`GetInventoryIncomingInvoiceV2`](reference/inventory-incominginvoices.md#getinventoryincominginvoicev2) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [404](errors.md#http-404), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v2/incoming_invoice/list` | [`ListInventoryIncomingInvoicesV2`](reference/inventory-incominginvoices.md#listinventoryincominginvoicesv2) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v2/incoming_invoice/modify/add_payment` | [`AddInventoryIncomingInvoiceModifyPaymentV2`](reference/inventory-incominginvoices.md#addinventoryincominginvoicemodifypaymentv2) | 201 | [400](errors.md#http-400), [401](errors.md#http-401), [405](errors.md#http-405), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v2/incoming_invoice/patch/set_payment_date` | [`SetInventoryIncomingInvoicePatchPaymentDateV2`](reference/inventory-incominginvoices.md#setinventoryincominginvoicepatchpaymentdatev2) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [405](errors.md#http-405), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v2/incoming_invoice/post` | [`PostInventoryIncomingInvoiceV2`](reference/inventory-incominginvoices.md#postinventoryincominginvoicev2) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [405](errors.md#http-405), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v2/incoming_invoice/restore` | [`RestoreInventoryIncomingInvoiceV2`](reference/inventory-incominginvoices.md#restoreinventoryincominginvoicev2) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [405](errors.md#http-405), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v2/incoming_invoice/unpost` | [`UnpostInventoryIncomingInvoiceV2`](reference/inventory-incominginvoices.md#unpostinventoryincominginvoicev2) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [405](errors.md#http-405), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v2/incoming_invoice/update` | [`UpdateInventoryIncomingInvoiceV2`](reference/inventory-incominginvoices.md#updateinventoryincominginvoicev2) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [409](errors.md#http-409), [429](errors.md#http-429), [500](errors.md#http-500) |

## Inventory.IncomingReturnedInvoice

| HTTP | Метод Connection | Успех | Ошибки по OpenAPI |
| --- | --- | --- | --- |
| `POST /api/inventory/v1/incoming_returned_invoice/cancel` | [`CancelInventoryIncomingReturnedInvoiceV1`](reference/inventory-incomingreturnedinvoice.md#cancelinventoryincomingreturnedinvoicev1) · deprecated | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [405](errors.md#http-405), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v1/incoming_returned_invoice/create` | [`CreateInventoryIncomingReturnedInvoiceV1`](reference/inventory-incomingreturnedinvoice.md#createinventoryincomingreturnedinvoicev1) | 201 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [429](errors.md#http-429), [500](errors.md#http-500), [502](errors.md#http-502) |
| `POST /api/inventory/v1/incoming_returned_invoice/get` | [`GetInventoryIncomingReturnedInvoiceV1`](reference/inventory-incomingreturnedinvoice.md#getinventoryincomingreturnedinvoicev1) | 200 | [400](errors.md#http-400), [404](errors.md#http-404) |
| `POST /api/inventory/v1/incoming_returned_invoice/list` | [`ListInventoryIncomingReturnedInvoicesV1`](reference/inventory-incomingreturnedinvoice.md#listinventoryincomingreturnedinvoicesv1) | 200 | [400](errors.md#http-400) |
| `POST /api/inventory/v1/incoming_returned_invoice/post` | [`PostInventoryIncomingReturnedInvoiceV1`](reference/inventory-incomingreturnedinvoice.md#postinventoryincomingreturnedinvoicev1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [405](errors.md#http-405), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v1/incoming_returned_invoice/unpost` | [`UnpostInventoryIncomingReturnedInvoiceV1`](reference/inventory-incomingreturnedinvoice.md#unpostinventoryincomingreturnedinvoicev1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [405](errors.md#http-405), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v1/incoming_returned_invoice/update` | [`UpdateInventoryIncomingReturnedInvoiceV1`](reference/inventory-incomingreturnedinvoice.md#updateinventoryincomingreturnedinvoicev1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [409](errors.md#http-409), [429](errors.md#http-429), [500](errors.md#http-500), [502](errors.md#http-502) |
| `POST /api/inventory/v2/incoming_returned_invoice/create` | [`CreateInventoryIncomingReturnedInvoiceV2`](reference/inventory-incomingreturnedinvoice.md#createinventoryincomingreturnedinvoicev2) | 201 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [429](errors.md#http-429), [500](errors.md#http-500), [502](errors.md#http-502) |
| `POST /api/inventory/v2/incoming_returned_invoice/delete` | [`DeleteInventoryIncomingReturnedInvoiceV2`](reference/inventory-incomingreturnedinvoice.md#deleteinventoryincomingreturnedinvoicev2) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [405](errors.md#http-405), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v2/incoming_returned_invoice/get` | [`GetInventoryIncomingReturnedInvoiceV2`](reference/inventory-incomingreturnedinvoice.md#getinventoryincomingreturnedinvoicev2) | 200 | [400](errors.md#http-400), [404](errors.md#http-404) |
| `POST /api/inventory/v2/incoming_returned_invoice/list` | [`ListInventoryIncomingReturnedInvoicesV2`](reference/inventory-incomingreturnedinvoice.md#listinventoryincomingreturnedinvoicesv2) | 200 | [400](errors.md#http-400) |
| `POST /api/inventory/v2/incoming_returned_invoice/post` | [`PostInventoryIncomingReturnedInvoiceV2`](reference/inventory-incomingreturnedinvoice.md#postinventoryincomingreturnedinvoicev2) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [405](errors.md#http-405), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v2/incoming_returned_invoice/restore` | [`RestoreInventoryIncomingReturnedInvoiceV2`](reference/inventory-incomingreturnedinvoice.md#restoreinventoryincomingreturnedinvoicev2) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [405](errors.md#http-405), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v2/incoming_returned_invoice/unpost` | [`UnpostInventoryIncomingReturnedInvoiceV2`](reference/inventory-incomingreturnedinvoice.md#unpostinventoryincomingreturnedinvoicev2) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [405](errors.md#http-405), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v2/incoming_returned_invoice/update` | [`UpdateInventoryIncomingReturnedInvoiceV2`](reference/inventory-incomingreturnedinvoice.md#updateinventoryincomingreturnedinvoicev2) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [409](errors.md#http-409), [429](errors.md#http-429), [500](errors.md#http-500), [502](errors.md#http-502) |

## Inventory.IndependentPriceList

| HTTP | Метод Connection | Успех | Ошибки по OpenAPI |
| --- | --- | --- | --- |
| `POST /api/inventory/v1/independent-price-list/create` | [`CreateInventoryIndependentPriceListV1`](reference/inventory-independentpricelist.md#createinventoryindependentpricelistv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [405](errors.md#http-405), [429](errors.md#http-429), [500](errors.md#http-500), [502](errors.md#http-502), [504](errors.md#http-504) |
| `POST /api/inventory/v1/independent-price-list/delete` | [`DeleteInventoryIndependentPriceListV1`](reference/inventory-independentpricelist.md#deleteinventoryindependentpricelistv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [404](errors.md#http-404), [405](errors.md#http-405), [429](errors.md#http-429), [500](errors.md#http-500), [502](errors.md#http-502), [504](errors.md#http-504) |
| `POST /api/inventory/v1/independent-price-list/list` | [`ListInventoryIndependentPriceListsV1`](reference/inventory-independentpricelist.md#listinventoryindependentpricelistsv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [405](errors.md#http-405), [429](errors.md#http-429), [500](errors.md#http-500), [502](errors.md#http-502), [504](errors.md#http-504) |
| `POST /api/inventory/v1/independent-price-list/update` | [`UpdateInventoryIndependentPriceListV1`](reference/inventory-independentpricelist.md#updateinventoryindependentpricelistv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [404](errors.md#http-404), [405](errors.md#http-405), [429](errors.md#http-429), [500](errors.md#http-500), [502](errors.md#http-502), [504](errors.md#http-504) |

## Inventory.InternalTransfer

| HTTP | Метод Connection | Успех | Ошибки по OpenAPI |
| --- | --- | --- | --- |
| `POST /api/inventory/v1/internal_transfer/cancel` | [`CancelInventoryInternalTransferV1`](reference/inventory-internaltransfer.md#cancelinventoryinternaltransferv1) · deprecated | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [405](errors.md#http-405), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v1/internal_transfer/create` | [`CreateInventoryInternalTransferV1`](reference/inventory-internaltransfer.md#createinventoryinternaltransferv1) · deprecated | 201 | [400](errors.md#http-400), [401](errors.md#http-401), [405](errors.md#http-405), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v1/internal_transfer/get` | [`GetInventoryInternalTransferV1`](reference/inventory-internaltransfer.md#getinventoryinternaltransferv1) · deprecated | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [405](errors.md#http-405), [429](errors.md#http-429), [500](errors.md#http-500), [502](errors.md#http-502) |
| `POST /api/inventory/v1/internal_transfer/list` | [`ListInventoryInternalTransfersV1`](reference/inventory-internaltransfer.md#listinventoryinternaltransfersv1) · deprecated | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [405](errors.md#http-405), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v1/internal_transfer/post` | [`PostInventoryInternalTransferV1`](reference/inventory-internaltransfer.md#postinventoryinternaltransferv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [405](errors.md#http-405), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v1/internal_transfer/unpost` | [`UnpostInventoryInternalTransferV1`](reference/inventory-internaltransfer.md#unpostinventoryinternaltransferv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [405](errors.md#http-405), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v1/internal_transfer/update` | [`UpdateInventoryInternalTransferV1`](reference/inventory-internaltransfer.md#updateinventoryinternaltransferv1) · deprecated | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [405](errors.md#http-405), [409](errors.md#http-409), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v2/internal_transfer/create` | [`CreateInventoryInternalTransferV2`](reference/inventory-internaltransfer.md#createinventoryinternaltransferv2) | 201 | [400](errors.md#http-400), [401](errors.md#http-401), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v2/internal_transfer/delete` | [`DeleteInventoryInternalTransferV2`](reference/inventory-internaltransfer.md#deleteinventoryinternaltransferv2) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [405](errors.md#http-405), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v2/internal_transfer/get` | [`GetInventoryInternalTransferV2`](reference/inventory-internaltransfer.md#getinventoryinternaltransferv2) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [404](errors.md#http-404), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v2/internal_transfer/list` | [`ListInventoryInternalTransfersV2`](reference/inventory-internaltransfer.md#listinventoryinternaltransfersv2) | 200 | [400](errors.md#http-400), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v2/internal_transfer/restore` | [`RestoreInventoryInternalTransferV2`](reference/inventory-internaltransfer.md#restoreinventoryinternaltransferv2) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [405](errors.md#http-405), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v2/internal_transfer/update` | [`UpdateInventoryInternalTransferV2`](reference/inventory-internaltransfer.md#updateinventoryinternaltransferv2) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [409](errors.md#http-409), [429](errors.md#http-429), [500](errors.md#http-500) |

## Inventory.Organizations

| HTTP | Метод Connection | Успех | Ошибки по OpenAPI |
| --- | --- | --- | --- |
| `POST /api/inventory/v1/organizations/settings/list` | [`ListInventoryOrganizationsSettingsV1`](reference/inventory-organizations.md#listinventoryorganizationssettingsv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v1/organizations/tree` | [`GetInventoryOrganizationsTreeV1`](reference/inventory-organizations.md#getinventoryorganizationstreev1) · deprecated | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v1/stores/list` | [`ListInventoryStoresV1`](reference/inventory-organizations.md#listinventorystoresv1) · deprecated | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v2/organizations/tree` | [`GetInventoryOrganizationsTreeV2`](reference/inventory-organizations.md#getinventoryorganizationstreev2) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [429](errors.md#http-429), [500](errors.md#http-500) |

## Inventory.OutgoingInvoices

| HTTP | Метод Connection | Успех | Ошибки по OpenAPI |
| --- | --- | --- | --- |
| `POST /api/inventory/v1/outgoing_invoice/cancel` | [`CancelInventoryOutgoingInvoiceV1`](reference/inventory-outgoinginvoices.md#cancelinventoryoutgoinginvoicev1) · deprecated | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [405](errors.md#http-405), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v1/outgoing_invoice/create` | [`CreateInventoryOutgoingInvoiceV1`](reference/inventory-outgoinginvoices.md#createinventoryoutgoinginvoicev1) | 201 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v1/outgoing_invoice/get` | [`GetInventoryOutgoingInvoiceV1`](reference/inventory-outgoinginvoices.md#getinventoryoutgoinginvoicev1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [404](errors.md#http-404), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v1/outgoing_invoice/list` | [`ListInventoryOutgoingInvoicesV1`](reference/inventory-outgoinginvoices.md#listinventoryoutgoinginvoicesv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v1/outgoing_invoice/modify/add_payment` | [`AddInventoryOutgoingInvoiceModifyPaymentV1`](reference/inventory-outgoinginvoices.md#addinventoryoutgoinginvoicemodifypaymentv1) | 201 | [400](errors.md#http-400), [401](errors.md#http-401), [405](errors.md#http-405), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v1/outgoing_invoice/patch/set_payment_date` | [`SetInventoryOutgoingInvoicePatchPaymentDateV1`](reference/inventory-outgoinginvoices.md#setinventoryoutgoinginvoicepatchpaymentdatev1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [405](errors.md#http-405), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v1/outgoing_invoice/post` | [`PostInventoryOutgoingInvoiceV1`](reference/inventory-outgoinginvoices.md#postinventoryoutgoinginvoicev1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [405](errors.md#http-405), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v1/outgoing_invoice/unpost` | [`UnpostInventoryOutgoingInvoiceV1`](reference/inventory-outgoinginvoices.md#unpostinventoryoutgoinginvoicev1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [405](errors.md#http-405), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v1/outgoing_invoice/update` | [`UpdateInventoryOutgoingInvoiceV1`](reference/inventory-outgoinginvoices.md#updateinventoryoutgoinginvoicev1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [409](errors.md#http-409), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v2/outgoing_invoice/create` | [`CreateInventoryOutgoingInvoiceV2`](reference/inventory-outgoinginvoices.md#createinventoryoutgoinginvoicev2) | 201 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v2/outgoing_invoice/delete` | [`DeleteInventoryOutgoingInvoiceV2`](reference/inventory-outgoinginvoices.md#deleteinventoryoutgoinginvoicev2) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [405](errors.md#http-405), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v2/outgoing_invoice/get` | [`GetInventoryOutgoingInvoiceV2`](reference/inventory-outgoinginvoices.md#getinventoryoutgoinginvoicev2) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [404](errors.md#http-404), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v2/outgoing_invoice/list` | [`ListInventoryOutgoingInvoicesV2`](reference/inventory-outgoinginvoices.md#listinventoryoutgoinginvoicesv2) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v2/outgoing_invoice/modify/add_payment` | [`AddInventoryOutgoingInvoiceModifyPaymentV2`](reference/inventory-outgoinginvoices.md#addinventoryoutgoinginvoicemodifypaymentv2) | 201 | [400](errors.md#http-400), [401](errors.md#http-401), [405](errors.md#http-405), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v2/outgoing_invoice/patch/set_payment_date` | [`SetInventoryOutgoingInvoicePatchPaymentDateV2`](reference/inventory-outgoinginvoices.md#setinventoryoutgoinginvoicepatchpaymentdatev2) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [405](errors.md#http-405), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v2/outgoing_invoice/post` | [`PostInventoryOutgoingInvoiceV2`](reference/inventory-outgoinginvoices.md#postinventoryoutgoinginvoicev2) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [405](errors.md#http-405), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v2/outgoing_invoice/restore` | [`RestoreInventoryOutgoingInvoiceV2`](reference/inventory-outgoinginvoices.md#restoreinventoryoutgoinginvoicev2) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [405](errors.md#http-405), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v2/outgoing_invoice/unpost` | [`UnpostInventoryOutgoingInvoiceV2`](reference/inventory-outgoinginvoices.md#unpostinventoryoutgoinginvoicev2) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [405](errors.md#http-405), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v2/outgoing_invoice/update` | [`UpdateInventoryOutgoingInvoiceV2`](reference/inventory-outgoinginvoices.md#updateinventoryoutgoinginvoicev2) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [409](errors.md#http-409), [429](errors.md#http-429), [500](errors.md#http-500) |

## Inventory.PriceList

| HTTP | Метод Connection | Успех | Ошибки по OpenAPI |
| --- | --- | --- | --- |
| `POST /api/inventory/v1/price-list/list` | [`ListInventoryPriceListsV1`](reference/inventory-pricelist.md#listinventorypricelistsv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [405](errors.md#http-405), [429](errors.md#http-429), [500](errors.md#http-500), [502](errors.md#http-502), [504](errors.md#http-504) |

## Inventory.ProductionDocument

| HTTP | Метод Connection | Успех | Ошибки по OpenAPI |
| --- | --- | --- | --- |
| `POST /api/inventory/v1/production_document/cancel` | [`CancelInventoryProductionDocumentV1`](reference/inventory-productiondocument.md#cancelinventoryproductiondocumentv1) · deprecated | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [405](errors.md#http-405), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v1/production_document/create` | [`CreateInventoryProductionDocumentV1`](reference/inventory-productiondocument.md#createinventoryproductiondocumentv1) · deprecated | 201 | [400](errors.md#http-400), [401](errors.md#http-401), [405](errors.md#http-405), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v1/production_document/get` | [`GetInventoryProductionDocumentV1`](reference/inventory-productiondocument.md#getinventoryproductiondocumentv1) · deprecated | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [405](errors.md#http-405), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v1/production_document/list` | [`ListInventoryProductionDocumentsV1`](reference/inventory-productiondocument.md#listinventoryproductiondocumentsv1) · deprecated | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [405](errors.md#http-405), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v1/production_document/post` | [`PostInventoryProductionDocumentV1`](reference/inventory-productiondocument.md#postinventoryproductiondocumentv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [405](errors.md#http-405), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v1/production_document/unpost` | [`UnpostInventoryProductionDocumentV1`](reference/inventory-productiondocument.md#unpostinventoryproductiondocumentv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [405](errors.md#http-405), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v1/production_document/update` | [`UpdateInventoryProductionDocumentV1`](reference/inventory-productiondocument.md#updateinventoryproductiondocumentv1) · deprecated | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [405](errors.md#http-405), [409](errors.md#http-409), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v2/production_document/create` | [`CreateInventoryProductionDocumentV2`](reference/inventory-productiondocument.md#createinventoryproductiondocumentv2) | 201 | [400](errors.md#http-400), [401](errors.md#http-401), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v2/production_document/delete` | [`DeleteInventoryProductionDocumentV2`](reference/inventory-productiondocument.md#deleteinventoryproductiondocumentv2) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [405](errors.md#http-405), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v2/production_document/get` | [`GetInventoryProductionDocumentV2`](reference/inventory-productiondocument.md#getinventoryproductiondocumentv2) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [404](errors.md#http-404), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v2/production_document/list` | [`ListInventoryProductionDocumentsV2`](reference/inventory-productiondocument.md#listinventoryproductiondocumentsv2) | 200 | [400](errors.md#http-400), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v2/production_document/restore` | [`RestoreInventoryProductionDocumentV2`](reference/inventory-productiondocument.md#restoreinventoryproductiondocumentv2) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [405](errors.md#http-405), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v2/production_document/update` | [`UpdateInventoryProductionDocumentV2`](reference/inventory-productiondocument.md#updateinventoryproductiondocumentv2) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [409](errors.md#http-409), [429](errors.md#http-429), [500](errors.md#http-500) |

## Inventory.ReturnedInvoice

| HTTP | Метод Connection | Успех | Ошибки по OpenAPI |
| --- | --- | --- | --- |
| `POST /api/inventory/v1/returned_invoice/cancel` | [`CancelInventoryReturnedInvoiceV1`](reference/inventory-returnedinvoice.md#cancelinventoryreturnedinvoicev1) · deprecated | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [405](errors.md#http-405), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v1/returned_invoice/create` | [`CreateInventoryReturnedInvoiceV1`](reference/inventory-returnedinvoice.md#createinventoryreturnedinvoicev1) | 201 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [429](errors.md#http-429), [500](errors.md#http-500), [502](errors.md#http-502) |
| `POST /api/inventory/v1/returned_invoice/get` | [`GetInventoryReturnedInvoiceV1`](reference/inventory-returnedinvoice.md#getinventoryreturnedinvoicev1) | 200 | [400](errors.md#http-400), [404](errors.md#http-404) |
| `POST /api/inventory/v1/returned_invoice/list` | [`ListInventoryReturnedInvoicesV1`](reference/inventory-returnedinvoice.md#listinventoryreturnedinvoicesv1) | 200 | [400](errors.md#http-400) |
| `POST /api/inventory/v1/returned_invoice/post` | [`PostInventoryReturnedInvoiceV1`](reference/inventory-returnedinvoice.md#postinventoryreturnedinvoicev1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [405](errors.md#http-405), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v1/returned_invoice/unpost` | [`UnpostInventoryReturnedInvoiceV1`](reference/inventory-returnedinvoice.md#unpostinventoryreturnedinvoicev1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [405](errors.md#http-405), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v1/returned_invoice/update` | [`UpdateInventoryReturnedInvoiceV1`](reference/inventory-returnedinvoice.md#updateinventoryreturnedinvoicev1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [409](errors.md#http-409), [429](errors.md#http-429), [500](errors.md#http-500), [502](errors.md#http-502) |
| `POST /api/inventory/v2/returned_invoice/create` | [`CreateInventoryReturnedInvoiceV2`](reference/inventory-returnedinvoice.md#createinventoryreturnedinvoicev2) | 201 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [429](errors.md#http-429), [500](errors.md#http-500), [502](errors.md#http-502) |
| `POST /api/inventory/v2/returned_invoice/delete` | [`DeleteInventoryReturnedInvoiceV2`](reference/inventory-returnedinvoice.md#deleteinventoryreturnedinvoicev2) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [405](errors.md#http-405), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v2/returned_invoice/get` | [`GetInventoryReturnedInvoiceV2`](reference/inventory-returnedinvoice.md#getinventoryreturnedinvoicev2) | 200 | [400](errors.md#http-400), [404](errors.md#http-404) |
| `POST /api/inventory/v2/returned_invoice/list` | [`ListInventoryReturnedInvoicesV2`](reference/inventory-returnedinvoice.md#listinventoryreturnedinvoicesv2) | 200 | [400](errors.md#http-400) |
| `POST /api/inventory/v2/returned_invoice/post` | [`PostInventoryReturnedInvoiceV2`](reference/inventory-returnedinvoice.md#postinventoryreturnedinvoicev2) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [405](errors.md#http-405), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v2/returned_invoice/restore` | [`RestoreInventoryReturnedInvoiceV2`](reference/inventory-returnedinvoice.md#restoreinventoryreturnedinvoicev2) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [405](errors.md#http-405), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v2/returned_invoice/unpost` | [`UnpostInventoryReturnedInvoiceV2`](reference/inventory-returnedinvoice.md#unpostinventoryreturnedinvoicev2) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [405](errors.md#http-405), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v2/returned_invoice/update` | [`UpdateInventoryReturnedInvoiceV2`](reference/inventory-returnedinvoice.md#updateinventoryreturnedinvoicev2) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [409](errors.md#http-409), [429](errors.md#http-429), [500](errors.md#http-500), [502](errors.md#http-502) |

## Inventory.SalesDocument

| HTTP | Метод Connection | Успех | Ошибки по OpenAPI |
| --- | --- | --- | --- |
| `POST /api/inventory/v1/sales_document/cancel` | [`CancelInventorySalesDocumentV1`](reference/inventory-salesdocument.md#cancelinventorysalesdocumentv1) · deprecated | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [405](errors.md#http-405), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v1/sales_document/create` | [`CreateInventorySalesDocumentV1`](reference/inventory-salesdocument.md#createinventorysalesdocumentv1) | 201 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [429](errors.md#http-429), [500](errors.md#http-500), [502](errors.md#http-502) |
| `POST /api/inventory/v1/sales_document/get` | [`GetInventorySalesDocumentV1`](reference/inventory-salesdocument.md#getinventorysalesdocumentv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [404](errors.md#http-404), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v1/sales_document/list` | [`ListInventorySalesDocumentsV1`](reference/inventory-salesdocument.md#listinventorysalesdocumentsv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v1/sales_document/post` | [`PostInventorySalesDocumentV1`](reference/inventory-salesdocument.md#postinventorysalesdocumentv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [405](errors.md#http-405), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v1/sales_document/unpost` | [`UnpostInventorySalesDocumentV1`](reference/inventory-salesdocument.md#unpostinventorysalesdocumentv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [405](errors.md#http-405), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v1/sales_document/update` | [`UpdateInventorySalesDocumentV1`](reference/inventory-salesdocument.md#updateinventorysalesdocumentv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [405](errors.md#http-405), [409](errors.md#http-409), [429](errors.md#http-429), [500](errors.md#http-500), [502](errors.md#http-502) |
| `POST /api/inventory/v2/sales_document/create` | [`CreateInventorySalesDocumentV2`](reference/inventory-salesdocument.md#createinventorysalesdocumentv2) | 201 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [429](errors.md#http-429), [500](errors.md#http-500), [502](errors.md#http-502) |
| `POST /api/inventory/v2/sales_document/delete` | [`DeleteInventorySalesDocumentV2`](reference/inventory-salesdocument.md#deleteinventorysalesdocumentv2) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [405](errors.md#http-405), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v2/sales_document/get` | [`GetInventorySalesDocumentV2`](reference/inventory-salesdocument.md#getinventorysalesdocumentv2) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [404](errors.md#http-404), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v2/sales_document/list` | [`ListInventorySalesDocumentsV2`](reference/inventory-salesdocument.md#listinventorysalesdocumentsv2) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v2/sales_document/post` | [`PostInventorySalesDocumentV2`](reference/inventory-salesdocument.md#postinventorysalesdocumentv2) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [405](errors.md#http-405), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v2/sales_document/restore` | [`RestoreInventorySalesDocumentV2`](reference/inventory-salesdocument.md#restoreinventorysalesdocumentv2) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [405](errors.md#http-405), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v2/sales_document/unpost` | [`UnpostInventorySalesDocumentV2`](reference/inventory-salesdocument.md#unpostinventorysalesdocumentv2) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [405](errors.md#http-405), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v2/sales_document/update` | [`UpdateInventorySalesDocumentV2`](reference/inventory-salesdocument.md#updateinventorysalesdocumentv2) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [405](errors.md#http-405), [409](errors.md#http-409), [429](errors.md#http-429), [500](errors.md#http-500), [502](errors.md#http-502) |

## Inventory.StockBalance

| HTTP | Метод Connection | Успех | Ошибки по OpenAPI |
| --- | --- | --- | --- |
| `POST /api/inventory/v1/stock_balance/list` | [`ListInventoryStockBalancesV1`](reference/inventory-stockbalance.md#listinventorystockbalancesv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [429](errors.md#http-429), [500](errors.md#http-500), [502](errors.md#http-502), [504](errors.md#http-504) |

## Inventory.StockOperations

| HTTP | Метод Connection | Успех | Ошибки по OpenAPI |
| --- | --- | --- | --- |
| `POST /api/inventory/v1/stock-operations/calculate` | [`CalculateInventoryStockOperationsV1`](reference/inventory-stockoperations.md#calculateinventorystockoperationsv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [429](errors.md#http-429), [500](errors.md#http-500), [502](errors.md#http-502), [504](errors.md#http-504) |

## Inventory.Storages

| HTTP | Метод Connection | Успех | Ошибки по OpenAPI |
| --- | --- | --- | --- |
| `POST /api/inventory/v2/storages/list` | [`ListInventoryStoragesV2`](reference/inventory-storages.md#listinventorystoragesv2) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [429](errors.md#http-429), [500](errors.md#http-500) |

## Inventory.TransformationDocument

| HTTP | Метод Connection | Успех | Ошибки по OpenAPI |
| --- | --- | --- | --- |
| `POST /api/inventory/v1/transformation_document/cancel` | [`CancelInventoryTransformationDocumentV1`](reference/inventory-transformationdocument.md#cancelinventorytransformationdocumentv1) · deprecated | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [405](errors.md#http-405), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v1/transformation_document/create` | [`CreateInventoryTransformationDocumentV1`](reference/inventory-transformationdocument.md#createinventorytransformationdocumentv1) · deprecated | 201 | [400](errors.md#http-400), [401](errors.md#http-401), [405](errors.md#http-405), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v1/transformation_document/get` | [`GetInventoryTransformationDocumentV1`](reference/inventory-transformationdocument.md#getinventorytransformationdocumentv1) · deprecated | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [405](errors.md#http-405), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v1/transformation_document/list` | [`ListInventoryTransformationDocumentsV1`](reference/inventory-transformationdocument.md#listinventorytransformationdocumentsv1) · deprecated | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [405](errors.md#http-405), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v1/transformation_document/post` | [`PostInventoryTransformationDocumentV1`](reference/inventory-transformationdocument.md#postinventorytransformationdocumentv1) · deprecated | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [405](errors.md#http-405), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v1/transformation_document/unpost` | [`UnpostInventoryTransformationDocumentV1`](reference/inventory-transformationdocument.md#unpostinventorytransformationdocumentv1) · deprecated | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [405](errors.md#http-405), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v1/transformation_document/update` | [`UpdateInventoryTransformationDocumentV1`](reference/inventory-transformationdocument.md#updateinventorytransformationdocumentv1) · deprecated | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [405](errors.md#http-405), [409](errors.md#http-409), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v2/transformation_document/create` | [`CreateInventoryTransformationDocumentV2`](reference/inventory-transformationdocument.md#createinventorytransformationdocumentv2) | 201 | [400](errors.md#http-400), [401](errors.md#http-401), [405](errors.md#http-405), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v2/transformation_document/delete` | [`DeleteInventoryTransformationDocumentV2`](reference/inventory-transformationdocument.md#deleteinventorytransformationdocumentv2) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [405](errors.md#http-405), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v2/transformation_document/get` | [`GetInventoryTransformationDocumentV2`](reference/inventory-transformationdocument.md#getinventorytransformationdocumentv2) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [405](errors.md#http-405), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v2/transformation_document/list` | [`ListInventoryTransformationDocumentsV2`](reference/inventory-transformationdocument.md#listinventorytransformationdocumentsv2) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [405](errors.md#http-405), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v2/transformation_document/post` | [`PostInventoryTransformationDocumentV2`](reference/inventory-transformationdocument.md#postinventorytransformationdocumentv2) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [405](errors.md#http-405), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v2/transformation_document/restore` | [`RestoreInventoryTransformationDocumentV2`](reference/inventory-transformationdocument.md#restoreinventorytransformationdocumentv2) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [405](errors.md#http-405), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v2/transformation_document/unpost` | [`UnpostInventoryTransformationDocumentV2`](reference/inventory-transformationdocument.md#unpostinventorytransformationdocumentv2) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [405](errors.md#http-405), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v2/transformation_document/update` | [`UpdateInventoryTransformationDocumentV2`](reference/inventory-transformationdocument.md#updateinventorytransformationdocumentv2) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [405](errors.md#http-405), [409](errors.md#http-409), [429](errors.md#http-429), [500](errors.md#http-500) |

## Inventory.WriteoffDocument

| HTTP | Метод Connection | Успех | Ошибки по OpenAPI |
| --- | --- | --- | --- |
| `POST /api/inventory/v1/writeoff_document/cancel` | [`CancelInventoryWriteoffDocumentV1`](reference/inventory-writeoffdocument.md#cancelinventorywriteoffdocumentv1) · deprecated | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [405](errors.md#http-405), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v1/writeoff_document/create` | [`CreateInventoryWriteoffDocumentV1`](reference/inventory-writeoffdocument.md#createinventorywriteoffdocumentv1) · deprecated | 201 | [400](errors.md#http-400), [401](errors.md#http-401), [405](errors.md#http-405), [429](errors.md#http-429), [500](errors.md#http-500), [502](errors.md#http-502) |
| `POST /api/inventory/v1/writeoff_document/get` | [`GetInventoryWriteoffDocumentV1`](reference/inventory-writeoffdocument.md#getinventorywriteoffdocumentv1) · deprecated | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [404](errors.md#http-404), [405](errors.md#http-405), [429](errors.md#http-429), [500](errors.md#http-500), [502](errors.md#http-502) |
| `POST /api/inventory/v1/writeoff_document/list` | [`ListInventoryWriteoffDocumentsV1`](reference/inventory-writeoffdocument.md#listinventorywriteoffdocumentsv1) · deprecated | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [405](errors.md#http-405), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v1/writeoff_document/post` | [`PostInventoryWriteoffDocumentV1`](reference/inventory-writeoffdocument.md#postinventorywriteoffdocumentv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [405](errors.md#http-405), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v1/writeoff_document/unpost` | [`UnpostInventoryWriteoffDocumentV1`](reference/inventory-writeoffdocument.md#unpostinventorywriteoffdocumentv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [405](errors.md#http-405), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v1/writeoff_document/update` | [`UpdateInventoryWriteoffDocumentV1`](reference/inventory-writeoffdocument.md#updateinventorywriteoffdocumentv1) · deprecated | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [405](errors.md#http-405), [409](errors.md#http-409), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v2/writeoff_document/create` | [`CreateInventoryWriteoffDocumentV2`](reference/inventory-writeoffdocument.md#createinventorywriteoffdocumentv2) | 201 | [400](errors.md#http-400), [401](errors.md#http-401), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v2/writeoff_document/delete` | [`DeleteInventoryWriteoffDocumentV2`](reference/inventory-writeoffdocument.md#deleteinventorywriteoffdocumentv2) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [405](errors.md#http-405), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v2/writeoff_document/get` | [`GetInventoryWriteoffDocumentV2`](reference/inventory-writeoffdocument.md#getinventorywriteoffdocumentv2) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [404](errors.md#http-404), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v2/writeoff_document/list` | [`ListInventoryWriteoffDocumentsV2`](reference/inventory-writeoffdocument.md#listinventorywriteoffdocumentsv2) | 200 | [400](errors.md#http-400), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v2/writeoff_document/restore` | [`RestoreInventoryWriteoffDocumentV2`](reference/inventory-writeoffdocument.md#restoreinventorywriteoffdocumentv2) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [405](errors.md#http-405), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/inventory/v2/writeoff_document/update` | [`UpdateInventoryWriteoffDocumentV2`](reference/inventory-writeoffdocument.md#updateinventorywriteoffdocumentv2) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [409](errors.md#http-409), [429](errors.md#http-429), [500](errors.md#http-500) |

## Licenses

| HTTP | Метод Connection | Успех | Ошибки по OpenAPI |
| --- | --- | --- | --- |
| `POST /api/licenses/v2/list` | [`ListLicensesV2`](reference/licenses.md#listlicensesv2) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [408](errors.md#http-408), [500](errors.md#http-500) |

## Marketing sources

| HTTP | Метод Connection | Успех | Ошибки по OpenAPI |
| --- | --- | --- | --- |
| `POST /api/1/marketing_sources` | [`GetMarketingSourcesV1`](reference/marketing-sources.md#getmarketingsourcesv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [408](errors.md#http-408), [500](errors.md#http-500) |

## Menu

| HTTP | Метод Connection | Успех | Ошибки по OpenAPI |
| --- | --- | --- | --- |
| `POST /api/1/combo` | [`GetComboV1`](reference/menu.md#getcombov1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [408](errors.md#http-408), [500](errors.md#http-500) |
| `POST /api/1/combo/calculate` | [`CalculateComboV1`](reference/menu.md#calculatecombov1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [408](errors.md#http-408), [500](errors.md#http-500) |
| `POST /api/1/stop_lists` | [`GetStopListsV1`](reference/menu.md#getstoplistsv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [408](errors.md#http-408), [500](errors.md#http-500) |
| `POST /api/1/stop_lists/add` | [`AddStopListsV1`](reference/menu.md#addstoplistsv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [408](errors.md#http-408), [500](errors.md#http-500) |
| `POST /api/1/stop_lists/check` | [`CheckStopListsV1`](reference/menu.md#checkstoplistsv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [408](errors.md#http-408), [500](errors.md#http-500) |
| `POST /api/1/stop_lists/clear` | [`GetStopListsClearV1`](reference/menu.md#getstoplistsclearv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [408](errors.md#http-408), [500](errors.md#http-500) |
| `POST /api/1/stop_lists/remove` | [`RemoveStopListsV1`](reference/menu.md#removestoplistsv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [408](errors.md#http-408), [500](errors.md#http-500) |
| `POST /api/2/menu` | [`ListExternalMenusV2`](reference/menu.md#listexternalmenusv2) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [408](errors.md#http-408), [500](errors.md#http-500) |
| `POST /api/2/menu/by_id` | [`GetExternalMenuByIDV2`](reference/menu.md#getexternalmenubyidv2) · deprecated | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [402](errors.md#http-402), [408](errors.md#http-408), [500](errors.md#http-500) |
| `POST /api/menu/v3/by_id` | [`GetMenuByIDV3`](reference/menu.md#getmenubyidv3) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [408](errors.md#http-408), [500](errors.md#http-500) |

## Messages

| HTTP | Метод Connection | Успех | Ошибки по OpenAPI |
| --- | --- | --- | --- |
| `POST /api/1/loyalty/iiko/check_sms_sending_possibility` | [`CheckLoyaltyIikoSmsSendingPossibilityV1`](reference/messages.md#checkloyaltyiikosmssendingpossibilityv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [408](errors.md#http-408), [500](errors.md#http-500) |
| `POST /api/1/loyalty/iiko/check_sms_status` | [`CheckLoyaltyIikoSmsStatusV1`](reference/messages.md#checkloyaltyiikosmsstatusv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [408](errors.md#http-408), [500](errors.md#http-500) |
| `POST /api/1/loyalty/iiko/message/send_email` | [`SendLoyaltyIikoMessageEmailV1`](reference/messages.md#sendloyaltyiikomessageemailv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [408](errors.md#http-408), [500](errors.md#http-500) |
| `POST /api/1/loyalty/iiko/message/send_sms` | [`SendLoyaltyIikoMessageSmsV1`](reference/messages.md#sendloyaltyiikomessagesmsv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [408](errors.md#http-408), [500](errors.md#http-500) |

## Nomenclature.AssemblyChart

| HTTP | Метод Connection | Успех | Ошибки по OpenAPI |
| --- | --- | --- | --- |
| `POST /api/nomenclature/v1/assembly-chart/create` | [`CreateNomenclatureAssemblyChartV1`](reference/nomenclature-assemblychart.md#createnomenclatureassemblychartv1) · deprecated | 201 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [429](errors.md#http-429), [500](errors.md#http-500), [502](errors.md#http-502) |
| `POST /api/nomenclature/v1/assembly-chart/delete` | [`DeleteNomenclatureAssemblyChartV1`](reference/nomenclature-assemblychart.md#deletenomenclatureassemblychartv1) · deprecated | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [429](errors.md#http-429), [500](errors.md#http-500), [502](errors.md#http-502) |
| `POST /api/nomenclature/v1/assembly-chart/get` | [`GetNomenclatureAssemblyChartV1`](reference/nomenclature-assemblychart.md#getnomenclatureassemblychartv1) · deprecated | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [429](errors.md#http-429), [500](errors.md#http-500), [502](errors.md#http-502) |
| `POST /api/nomenclature/v1/assembly-chart/list` | [`ListNomenclatureAssemblyChartsV1`](reference/nomenclature-assemblychart.md#listnomenclatureassemblychartsv1) · deprecated | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [429](errors.md#http-429), [500](errors.md#http-500), [502](errors.md#http-502) |
| `POST /api/nomenclature/v1/assembly-chart/update` | [`UpdateNomenclatureAssemblyChartV1`](reference/nomenclature-assemblychart.md#updatenomenclatureassemblychartv1) · deprecated | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [429](errors.md#http-429), [500](errors.md#http-500), [502](errors.md#http-502) |
| `POST /api/nomenclature/v2/assembly-chart/assembled` | [`GetNomenclatureAssemblyChartAssembledV2`](reference/nomenclature-assemblychart.md#getnomenclatureassemblychartassembledv2) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [429](errors.md#http-429), [500](errors.md#http-500), [502](errors.md#http-502) |
| `POST /api/nomenclature/v2/assembly-chart/create` | [`CreateNomenclatureAssemblyChartV2`](reference/nomenclature-assemblychart.md#createnomenclatureassemblychartv2) | 201 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [429](errors.md#http-429), [500](errors.md#http-500), [502](errors.md#http-502) |
| `POST /api/nomenclature/v2/assembly-chart/delete` | [`DeleteNomenclatureAssemblyChartV2`](reference/nomenclature-assemblychart.md#deletenomenclatureassemblychartv2) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [429](errors.md#http-429), [500](errors.md#http-500), [502](errors.md#http-502) |
| `POST /api/nomenclature/v2/assembly-chart/get` | [`GetNomenclatureAssemblyChartV2`](reference/nomenclature-assemblychart.md#getnomenclatureassemblychartv2) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [429](errors.md#http-429), [500](errors.md#http-500), [502](errors.md#http-502) |
| `POST /api/nomenclature/v2/assembly-chart/list` | [`ListNomenclatureAssemblyChartsV2`](reference/nomenclature-assemblychart.md#listnomenclatureassemblychartsv2) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [429](errors.md#http-429), [500](errors.md#http-500), [502](errors.md#http-502) |
| `POST /api/nomenclature/v2/assembly-chart/prepared` | [`GetNomenclatureAssemblyChartPreparedV2`](reference/nomenclature-assemblychart.md#getnomenclatureassemblychartpreparedv2) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [429](errors.md#http-429), [500](errors.md#http-500), [502](errors.md#http-502) |
| `POST /api/nomenclature/v2/assembly-chart/tree` | [`GetNomenclatureAssemblyChartTreeV2`](reference/nomenclature-assemblychart.md#getnomenclatureassemblycharttreev2) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [429](errors.md#http-429), [500](errors.md#http-500), [502](errors.md#http-502) |
| `POST /api/nomenclature/v2/assembly-chart/update` | [`UpdateNomenclatureAssemblyChartV2`](reference/nomenclature-assemblychart.md#updatenomenclatureassemblychartv2) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [429](errors.md#http-429), [500](errors.md#http-500), [502](errors.md#http-502) |
| `POST /api/nomenclature/v3/assembly-chart/create` | [`CreateNomenclatureAssemblyChartV3`](reference/nomenclature-assemblychart.md#createnomenclatureassemblychartv3) | 201 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [429](errors.md#http-429), [500](errors.md#http-500), [502](errors.md#http-502) |
| `POST /api/nomenclature/v3/assembly-chart/delete` | [`DeleteNomenclatureAssemblyChartV3`](reference/nomenclature-assemblychart.md#deletenomenclatureassemblychartv3) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [429](errors.md#http-429), [500](errors.md#http-500), [502](errors.md#http-502) |
| `POST /api/nomenclature/v3/assembly-chart/get` | [`GetNomenclatureAssemblyChartV3`](reference/nomenclature-assemblychart.md#getnomenclatureassemblychartv3) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [429](errors.md#http-429), [500](errors.md#http-500), [502](errors.md#http-502) |
| `POST /api/nomenclature/v3/assembly-chart/list` | [`ListNomenclatureAssemblyChartsV3`](reference/nomenclature-assemblychart.md#listnomenclatureassemblychartsv3) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [429](errors.md#http-429), [500](errors.md#http-500), [502](errors.md#http-502) |
| `POST /api/nomenclature/v3/assembly-chart/resolve` | [`GetNomenclatureAssemblyChartResolveV3`](reference/nomenclature-assemblychart.md#getnomenclatureassemblychartresolvev3) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [404](errors.md#http-404), [429](errors.md#http-429), [500](errors.md#http-500), [502](errors.md#http-502) |
| `POST /api/nomenclature/v3/assembly-chart/update` | [`UpdateNomenclatureAssemblyChartV3`](reference/nomenclature-assemblychart.md#updatenomenclatureassemblychartv3) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [429](errors.md#http-429), [500](errors.md#http-500), [502](errors.md#http-502) |

## Nomenclature.Directories

| HTTP | Метод Connection | Успех | Ошибки по OpenAPI |
| --- | --- | --- | --- |
| `POST /api/nomenclature/v1/alcohol-class/list` | [`ListNomenclatureAlcoholClassesV1`](reference/nomenclature-directories.md#listnomenclaturealcoholclassesv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/nomenclature/v1/allergen-group/list` | [`ListNomenclatureAllergenGroupsV1`](reference/nomenclature-directories.md#listnomenclatureallergengroupsv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/nomenclature/v1/amount-unit/list` | [`ListNomenclatureAmountUnitsV1`](reference/nomenclature-directories.md#listnomenclatureamountunitsv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/nomenclature/v1/container/list` | [`ListNomenclatureContainersV1`](reference/nomenclature-directories.md#listnomenclaturecontainersv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/nomenclature/v1/custom-category/list` | [`ListNomenclatureCustomCategoriesV1`](reference/nomenclature-directories.md#listnomenclaturecustomcategoriesv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/nomenclature/v1/discount-type/list` | [`ListNomenclatureDiscountTypesV1`](reference/nomenclature-directories.md#listnomenclaturediscounttypesv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/nomenclature/v1/menu/list` | [`ListNomenclatureMenusV1`](reference/nomenclature-directories.md#listnomenclaturemenusv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/nomenclature/v1/modifier-schema/list` | [`ListNomenclatureModifierSchemasV1`](reference/nomenclature-directories.md#listnomenclaturemodifierschemasv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/nomenclature/v1/nutrition-component/list` | [`ListNomenclatureNutritionComponentsV1`](reference/nomenclature-directories.md#listnomenclaturenutritioncomponentsv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/nomenclature/v1/outer_economic_activity_nomenclature_codes/get` | [`GetNomenclatureOuterEconomicActivityNomenclatureCodesV1`](reference/nomenclature-directories.md#getnomenclatureoutereconomicactivitynomenclaturecodesv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [404](errors.md#http-404), [429](errors.md#http-429), [500](errors.md#http-500), [502](errors.md#http-502) |
| `POST /api/nomenclature/v1/outer_economic_activity_nomenclature_codes/list` | [`ListNomenclatureOuterEconomicActivityNomenclatureCodesV1`](reference/nomenclature-directories.md#listnomenclatureoutereconomicactivitynomenclaturecodesv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [429](errors.md#http-429), [500](errors.md#http-500), [502](errors.md#http-502) |
| `POST /api/nomenclature/v1/pay-in-out-type/list` | [`ListNomenclaturePayInOutTypesV1`](reference/nomenclature-directories.md#listnomenclaturepayinouttypesv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/nomenclature/v1/place-type/list` | [`ListNomenclaturePlaceTypesV1`](reference/nomenclature-directories.md#listnomenclatureplacetypesv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/nomenclature/v1/producer/list` | [`ListNomenclatureProducersV1`](reference/nomenclature-directories.md#listnomenclatureproducersv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/nomenclature/v1/product-size/list` | [`ListNomenclatureProductSizesV1`](reference/nomenclature-directories.md#listnomenclatureproductsizesv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/nomenclature/v1/product-tag/list` | [`ListNomenclatureProductTagsV1`](reference/nomenclature-directories.md#listnomenclatureproducttagsv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/nomenclature/v1/schedule-type/list` | [`ListNomenclatureScheduleTypesV1`](reference/nomenclature-directories.md#listnomenclaturescheduletypesv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [429](errors.md#http-429), [500](errors.md#http-500) |

## Nomenclature.NomenclatureCategory

| HTTP | Метод Connection | Успех | Ошибки по OpenAPI |
| --- | --- | --- | --- |
| `POST /api/nomenclature/v1/category/create` | [`CreateNomenclatureCategoryV1`](reference/nomenclature-nomenclaturecategory.md#createnomenclaturecategoryv1) | 201 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [429](errors.md#http-429), [500](errors.md#http-500), [502](errors.md#http-502) |
| `POST /api/nomenclature/v1/category/delete` | [`DeleteNomenclatureCategoryV1`](reference/nomenclature-nomenclaturecategory.md#deletenomenclaturecategoryv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [429](errors.md#http-429), [500](errors.md#http-500), [502](errors.md#http-502) |
| `POST /api/nomenclature/v1/category/list` | [`ListNomenclatureCategoriesV1`](reference/nomenclature-nomenclaturecategory.md#listnomenclaturecategoriesv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [429](errors.md#http-429), [500](errors.md#http-500), [502](errors.md#http-502) |
| `POST /api/nomenclature/v1/category/restore` | [`RestoreNomenclatureCategoryV1`](reference/nomenclature-nomenclaturecategory.md#restorenomenclaturecategoryv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [429](errors.md#http-429), [500](errors.md#http-500), [502](errors.md#http-502) |
| `POST /api/nomenclature/v1/category/update` | [`UpdateNomenclatureCategoryV1`](reference/nomenclature-nomenclaturecategory.md#updatenomenclaturecategoryv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [429](errors.md#http-429), [500](errors.md#http-500), [502](errors.md#http-502) |

## Nomenclature.NomenclatureGroup

| HTTP | Метод Connection | Успех | Ошибки по OpenAPI |
| --- | --- | --- | --- |
| `POST /api/nomenclature/v1/group/create` | [`CreateNomenclatureGroupV1`](reference/nomenclature-nomenclaturegroup.md#createnomenclaturegroupv1) · deprecated | 201 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [429](errors.md#http-429), [500](errors.md#http-500), [502](errors.md#http-502) |
| `POST /api/nomenclature/v1/group/delete` | [`DeleteNomenclatureGroupV1`](reference/nomenclature-nomenclaturegroup.md#deletenomenclaturegroupv1) · deprecated | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [429](errors.md#http-429), [500](errors.md#http-500), [502](errors.md#http-502) |
| `POST /api/nomenclature/v1/group/list` | [`ListNomenclatureGroupsV1`](reference/nomenclature-nomenclaturegroup.md#listnomenclaturegroupsv1) · deprecated | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/nomenclature/v1/group/restore` | [`RestoreNomenclatureGroupV1`](reference/nomenclature-nomenclaturegroup.md#restorenomenclaturegroupv1) · deprecated | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [429](errors.md#http-429), [500](errors.md#http-500), [502](errors.md#http-502) |
| `POST /api/nomenclature/v1/group/update` | [`UpdateNomenclatureGroupV1`](reference/nomenclature-nomenclaturegroup.md#updatenomenclaturegroupv1) · deprecated | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [429](errors.md#http-429), [500](errors.md#http-500), [502](errors.md#http-502) |
| `POST /api/nomenclature/v2/group/create` | [`CreateNomenclatureGroupV2`](reference/nomenclature-nomenclaturegroup.md#createnomenclaturegroupv2) | 201 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [429](errors.md#http-429), [500](errors.md#http-500), [502](errors.md#http-502) |
| `POST /api/nomenclature/v2/group/delete` | [`DeleteNomenclatureGroupV2`](reference/nomenclature-nomenclaturegroup.md#deletenomenclaturegroupv2) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [429](errors.md#http-429), [500](errors.md#http-500), [502](errors.md#http-502) |
| `POST /api/nomenclature/v2/group/list` | [`ListNomenclatureGroupsV2`](reference/nomenclature-nomenclaturegroup.md#listnomenclaturegroupsv2) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/nomenclature/v2/group/restore` | [`RestoreNomenclatureGroupV2`](reference/nomenclature-nomenclaturegroup.md#restorenomenclaturegroupv2) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [429](errors.md#http-429), [500](errors.md#http-500), [502](errors.md#http-502) |
| `POST /api/nomenclature/v2/group/update` | [`UpdateNomenclatureGroupV2`](reference/nomenclature-nomenclaturegroup.md#updatenomenclaturegroupv2) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [429](errors.md#http-429), [500](errors.md#http-500), [502](errors.md#http-502) |

## Nomenclature.NomenclatureProduct

| HTTP | Метод Connection | Успех | Ошибки по OpenAPI |
| --- | --- | --- | --- |
| `POST /api/nomenclature/v1/product/create` | [`CreateNomenclatureProductV1`](reference/nomenclature-nomenclatureproduct.md#createnomenclatureproductv1) · deprecated | 201 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [429](errors.md#http-429), [500](errors.md#http-500), [502](errors.md#http-502) |
| `POST /api/nomenclature/v1/product/delete` | [`DeleteNomenclatureProductV1`](reference/nomenclature-nomenclatureproduct.md#deletenomenclatureproductv1) · deprecated | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [429](errors.md#http-429), [500](errors.md#http-500), [502](errors.md#http-502) |
| `POST /api/nomenclature/v1/product/list` | [`ListNomenclatureProductsV1`](reference/nomenclature-nomenclatureproduct.md#listnomenclatureproductsv1) · deprecated | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/nomenclature/v1/product/restore` | [`RestoreNomenclatureProductV1`](reference/nomenclature-nomenclatureproduct.md#restorenomenclatureproductv1) · deprecated | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [429](errors.md#http-429), [500](errors.md#http-500), [502](errors.md#http-502) |
| `POST /api/nomenclature/v1/product/update` | [`UpdateNomenclatureProductV1`](reference/nomenclature-nomenclatureproduct.md#updatenomenclatureproductv1) · deprecated | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [429](errors.md#http-429), [500](errors.md#http-500), [502](errors.md#http-502) |
| `POST /api/nomenclature/v1/product/update_barcodes` | [`UpdateNomenclatureProductBarcodesV1`](reference/nomenclature-nomenclatureproduct.md#updatenomenclatureproductbarcodesv1) · deprecated | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [404](errors.md#http-404), [405](errors.md#http-405), [409](errors.md#http-409), [429](errors.md#http-429), [500](errors.md#http-500), [502](errors.md#http-502) |
| `POST /api/nomenclature/v2/product/create` | [`CreateNomenclatureProductV2`](reference/nomenclature-nomenclatureproduct.md#createnomenclatureproductv2) | 201 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [429](errors.md#http-429), [500](errors.md#http-500), [502](errors.md#http-502) |
| `POST /api/nomenclature/v2/product/delete` | [`DeleteNomenclatureProductV2`](reference/nomenclature-nomenclatureproduct.md#deletenomenclatureproductv2) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [429](errors.md#http-429), [500](errors.md#http-500), [502](errors.md#http-502) |
| `POST /api/nomenclature/v2/product/list` | [`ListNomenclatureProductsV2`](reference/nomenclature-nomenclatureproduct.md#listnomenclatureproductsv2) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/nomenclature/v2/product/restore` | [`RestoreNomenclatureProductV2`](reference/nomenclature-nomenclatureproduct.md#restorenomenclatureproductv2) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [429](errors.md#http-429), [500](errors.md#http-500), [502](errors.md#http-502) |
| `POST /api/nomenclature/v2/product/update` | [`UpdateNomenclatureProductV2`](reference/nomenclature-nomenclatureproduct.md#updatenomenclatureproductv2) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [429](errors.md#http-429), [500](errors.md#http-500), [502](errors.md#http-502) |
| `POST /api/nomenclature/v2/product/update_barcodes` | [`UpdateNomenclatureProductBarcodesV2`](reference/nomenclature-nomenclatureproduct.md#updatenomenclatureproductbarcodesv2) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [404](errors.md#http-404), [405](errors.md#http-405), [409](errors.md#http-409), [429](errors.md#http-429), [500](errors.md#http-500), [502](errors.md#http-502) |

## Nomenclature.NomenclatureProductScale

| HTTP | Метод Connection | Успех | Ошибки по OpenAPI |
| --- | --- | --- | --- |
| `POST /api/nomenclature/v1/product-scale/create` | [`CreateNomenclatureProductScaleV1`](reference/nomenclature-nomenclatureproductscale.md#createnomenclatureproductscalev1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [429](errors.md#http-429), [500](errors.md#http-500), [502](errors.md#http-502) |
| `POST /api/nomenclature/v1/product-scale/delete` | [`DeleteNomenclatureProductScaleV1`](reference/nomenclature-nomenclatureproductscale.md#deletenomenclatureproductscalev1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [404](errors.md#http-404), [429](errors.md#http-429), [500](errors.md#http-500), [502](errors.md#http-502) |
| `POST /api/nomenclature/v1/product-scale/get` | [`GetNomenclatureProductScaleV1`](reference/nomenclature-nomenclatureproductscale.md#getnomenclatureproductscalev1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [404](errors.md#http-404), [429](errors.md#http-429), [500](errors.md#http-500), [502](errors.md#http-502) |
| `POST /api/nomenclature/v1/product-scale/list` | [`ListNomenclatureProductScalesV1`](reference/nomenclature-nomenclatureproductscale.md#listnomenclatureproductscalesv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [429](errors.md#http-429), [500](errors.md#http-500), [502](errors.md#http-502) |
| `POST /api/nomenclature/v1/product-scale/update` | [`UpdateNomenclatureProductScaleV1`](reference/nomenclature-nomenclatureproductscale.md#updatenomenclatureproductscalev1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [404](errors.md#http-404), [429](errors.md#http-429), [500](errors.md#http-500), [502](errors.md#http-502) |

## Notifications

| HTTP | Метод Connection | Успех | Ошибки по OpenAPI |
| --- | --- | --- | --- |
| `POST /api/1/notifications/send` | [`SendNotificationsV1`](reference/notifications.md#sendnotificationsv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [408](errors.md#http-408), [500](errors.md#http-500) |

## Operations

| HTTP | Метод Connection | Успех | Ошибки по OpenAPI |
| --- | --- | --- | --- |
| `POST /api/1/commands/status` | [`GetCommandStatusV1`](reference/operations.md#getcommandstatusv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [408](errors.md#http-408), [410](errors.md#http-410), [500](errors.md#http-500) |

## Orders

| HTTP | Метод Connection | Успех | Ошибки по OpenAPI |
| --- | --- | --- | --- |
| `POST /api/1/order/add_customer` | [`AddOrderCustomerV1`](reference/orders.md#addordercustomerv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [408](errors.md#http-408), [500](errors.md#http-500) |
| `POST /api/1/order/add_items` | [`AddOrderItemsV1`](reference/orders.md#addorderitemsv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [408](errors.md#http-408), [500](errors.md#http-500) |
| `POST /api/1/order/add_payments` | [`AddOrderPaymentsV1`](reference/orders.md#addorderpaymentsv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [408](errors.md#http-408), [500](errors.md#http-500) |
| `POST /api/1/order/by_id` | [`GetOrderByIDV1`](reference/orders.md#getorderbyidv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [408](errors.md#http-408), [500](errors.md#http-500) |
| `POST /api/1/order/by_table` | [`GetOrderByTableV1`](reference/orders.md#getorderbytablev1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [408](errors.md#http-408), [500](errors.md#http-500) |
| `POST /api/1/order/cancel` | [`CancelOrderV1`](reference/orders.md#cancelorderv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [408](errors.md#http-408), [500](errors.md#http-500) |
| `POST /api/1/order/change_external_data` | [`ChangeOrderExternalDataV1`](reference/orders.md#changeorderexternaldatav1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [408](errors.md#http-408), [500](errors.md#http-500) |
| `POST /api/1/order/change_payments` | [`ChangeOrderPaymentsV1`](reference/orders.md#changeorderpaymentsv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [408](errors.md#http-408), [500](errors.md#http-500) |
| `POST /api/1/order/close` | [`CloseOrderV1`](reference/orders.md#closeorderv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [408](errors.md#http-408), [500](errors.md#http-500) |
| `POST /api/1/order/create` | [`CreateOrderV1`](reference/orders.md#createorderv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [408](errors.md#http-408), [500](errors.md#http-500) |
| `POST /api/1/order/init_by_posOrder` | [`InitOrderByPosorderV1`](reference/orders.md#initorderbyposorderv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [408](errors.md#http-408), [500](errors.md#http-500) |
| `POST /api/1/order/init_by_table` | [`InitOrderByTableV1`](reference/orders.md#initorderbytablev1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [408](errors.md#http-408), [500](errors.md#http-500) |

## Organizations

| HTTP | Метод Connection | Успех | Ошибки по OpenAPI |
| --- | --- | --- | --- |
| `POST /api/1/organizations` | [`GetOrganizations`](reference/organizations.md#getorganizations) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [408](errors.md#http-408), [500](errors.md#http-500) |
| `POST /api/1/organizations/settings` | [`GetOrganizationsSettings`](reference/organizations.md#getorganizationssettings) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [408](errors.md#http-408), [500](errors.md#http-500) |

## Platform.Events

| HTTP | Метод Connection | Успех | Ошибки по OpenAPI |
| --- | --- | --- | --- |
| `POST /api/platform/v1/events/list` | [`ListPlatformEventsV1`](reference/platform-events.md#listplatformeventsv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [429](errors.md#http-429), [500](errors.md#http-500), [502](errors.md#http-502) |
| `POST /api/platform/v1/events/metadata/list` | [`ListPlatformEventsMetadatasV1`](reference/platform-events.md#listplatformeventsmetadatasv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [429](errors.md#http-429), [500](errors.md#http-500), [502](errors.md#http-502) |

## PublicApiPurchasing.Order

| HTTP | Метод Connection | Успех | Ошибки по OpenAPI |
| --- | --- | --- | --- |
| `POST /api/purchasing/v1/orders/create` | [`CreatePurchasingOrdersV1`](reference/publicapipurchasing-order.md#createpurchasingordersv1) | 200 | [400](errors.md#http-400), [403](errors.md#http-403), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/purchasing/v1/orders/get` | [`GetPurchasingOrdersV1`](reference/publicapipurchasing-order.md#getpurchasingordersv1) | 200 | [400](errors.md#http-400), [403](errors.md#http-403), [404](errors.md#http-404), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/purchasing/v1/orders/list` | [`ListPurchasingOrdersV1`](reference/publicapipurchasing-order.md#listpurchasingordersv1) | 200 | [400](errors.md#http-400), [403](errors.md#http-403), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/purchasing/v1/orders/products/add` | [`AddPurchasingOrdersProductsV1`](reference/publicapipurchasing-order.md#addpurchasingordersproductsv1) | 200 | [400](errors.md#http-400), [403](errors.md#http-403), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/purchasing/v1/orders/supplier/select` | [`SelectPurchasingOrdersSupplierV1`](reference/publicapipurchasing-order.md#selectpurchasingorderssupplierv1) | 200 | [400](errors.md#http-400), [403](errors.md#http-403), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/purchasing/v1/orders/task_status` | [`GetPurchasingOrdersTaskStatusV1`](reference/publicapipurchasing-order.md#getpurchasingorderstaskstatusv1) | 200 | [400](errors.md#http-400), [403](errors.md#http-403), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/purchasing/v1/orders/units/select` | [`SelectPurchasingOrdersUnitsV1`](reference/publicapipurchasing-order.md#selectpurchasingordersunitsv1) | 200 | [400](errors.md#http-400), [403](errors.md#http-403), [429](errors.md#http-429), [500](errors.md#http-500) |

## PublicApiPurchasing.Workflow

| HTTP | Метод Connection | Успех | Ошибки по OpenAPI |
| --- | --- | --- | --- |
| `POST /api/purchasing/v1/workflows/activate` | [`ActivatePurchasingWorkflowsV1`](reference/publicapipurchasing-workflow.md#activatepurchasingworkflowsv1) | 200 | [400](errors.md#http-400), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/purchasing/v1/workflows/deactivate` | [`DeactivatePurchasingWorkflowsV1`](reference/publicapipurchasing-workflow.md#deactivatepurchasingworkflowsv1) | 200 | [400](errors.md#http-400), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/purchasing/v1/workflows/get` | [`GetPurchasingWorkflowsV1`](reference/publicapipurchasing-workflow.md#getpurchasingworkflowsv1) | 200 | [400](errors.md#http-400), [404](errors.md#http-404), [429](errors.md#http-429), [500](errors.md#http-500) |
| `POST /api/purchasing/v1/workflows/list` | [`ListPurchasingWorkflowsV1`](reference/publicapipurchasing-workflow.md#listpurchasingworkflowsv1) | 200 | [400](errors.md#http-400), [429](errors.md#http-429), [500](errors.md#http-500) |

## Report

| HTTP | Метод Connection | Успех | Ошибки по OpenAPI |
| --- | --- | --- | --- |
| `POST /api/1/loyalty/iiko/customer/transactions/by_date` | [`GetLoyaltyIikoCustomerTransactionsByDateV1`](reference/report.md#getloyaltyiikocustomertransactionsbydatev1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [408](errors.md#http-408), [500](errors.md#http-500) |
| `POST /api/1/loyalty/iiko/customer/transactions/by_revision` | [`GetLoyaltyIikoCustomerTransactionsByRevisionV1`](reference/report.md#getloyaltyiikocustomertransactionsbyrevisionv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [408](errors.md#http-408), [500](errors.md#http-500) |

## Reporting.IncomePlan

| HTTP | Метод Connection | Успех | Ошибки по OpenAPI |
| --- | --- | --- | --- |
| `POST /api/reporting/v1/income-plan/list` | [`ListReportingIncomePlansV1`](reference/reporting-incomeplan.md#listreportingincomeplansv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [429](errors.md#http-429), [500](errors.md#http-500), [502](errors.md#http-502), [504](errors.md#http-504) |

## Reporting.Olap

| HTTP | Метод Connection | Успех | Ошибки по OpenAPI |
| --- | --- | --- | --- |
| `POST /api/reporting/v1/olap/columns/get` | [`GetReportingOLAPColumnsV1`](reference/reporting-olap.md#getreportingolapcolumnsv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [429](errors.md#http-429), [500](errors.md#http-500), [502](errors.md#http-502), [504](errors.md#http-504) |
| `POST /api/reporting/v1/olap/get` | [`GetReportingOLAPV1`](reference/reporting-olap.md#getreportingolapv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [429](errors.md#http-429), [500](errors.md#http-500), [502](errors.md#http-502), [504](errors.md#http-504) |
| `POST /api/reporting/v1/olap/presets/get` | [`GetReportingOLAPPresetsV1`](reference/reporting-olap.md#getreportingolappresetsv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [404](errors.md#http-404), [429](errors.md#http-429), [500](errors.md#http-500), [502](errors.md#http-502), [504](errors.md#http-504) |
| `POST /api/reporting/v1/olap/presets/list` | [`ListReportingOLAPPresetsV1`](reference/reporting-olap.md#listreportingolappresetsv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [429](errors.md#http-429), [500](errors.md#http-500), [502](errors.md#http-502), [504](errors.md#http-504) |

## Terminal groups

| HTTP | Метод Connection | Успех | Ошибки по OpenAPI |
| --- | --- | --- | --- |
| `POST /api/1/terminal_groups` | [`GetTerminalGroupsV1`](reference/terminal-groups.md#getterminalgroupsv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [408](errors.md#http-408), [500](errors.md#http-500) |
| `POST /api/1/terminal_groups/awake` | [`AwakeTerminalGroupsV1`](reference/terminal-groups.md#awaketerminalgroupsv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [408](errors.md#http-408), [500](errors.md#http-500) |
| `POST /api/1/terminal_groups/is_alive` | [`GetTerminalGroupsIsAliveV1`](reference/terminal-groups.md#getterminalgroupsisalivev1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [408](errors.md#http-408), [500](errors.md#http-500) |

## Terminals.CashRegisters

| HTTP | Метод Connection | Успех | Ошибки по OpenAPI |
| --- | --- | --- | --- |
| `POST /api/terminals/v1/cash-registers/list` | [`ListTerminalsCashRegistersV1`](reference/terminals-cashregisters.md#listterminalscashregistersv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [429](errors.md#http-429), [500](errors.md#http-500), [502](errors.md#http-502) |

## Terminals.Terminals

| HTTP | Метод Connection | Успех | Ошибки по OpenAPI |
| --- | --- | --- | --- |
| `POST /api/terminals/v1/terminals/list` | [`ListTerminalsTerminalsV1`](reference/terminals-terminals.md#listterminalsterminalsv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [403](errors.md#http-403), [429](errors.md#http-429), [500](errors.md#http-500), [502](errors.md#http-502) |

## Webhooks

| HTTP | Метод Connection | Успех | Ошибки по OpenAPI |
| --- | --- | --- | --- |
| `POST /api/1/webhooks/settings` | [`GetWebhooksSettingsV1`](reference/webhooks.md#getwebhookssettingsv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [408](errors.md#http-408), [500](errors.md#http-500) |
| `POST /api/1/webhooks/update_settings` | [`UpdateWebhooksSettingsV1`](reference/webhooks.md#updatewebhookssettingsv1) | 200 | [400](errors.md#http-400), [401](errors.md#http-401), [408](errors.md#http-408), [500](errors.md#http-500) |
