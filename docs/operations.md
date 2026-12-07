# Операции iikoCloud SDK

Операций: 475. Схем: 1131. Типов событий вебхуков: 8.

Вызывайте эти методы на результате `Connect`. `Timeout` — необязательный заголовок iiko в секундах.
Ниже — наличие тела, обязательные и необязательные поля верхнего уровня по OpenAPI, а также статусы успеха. Вложенные поля, ограничения и варианты смотрите в Go-типах и OpenAPI.

## Addresses

| HTTP | Go | Тело | Обязательные поля | Необязательные поля | Успех |
| --- | --- | --- | --- | --- | --- |
| `POST /api/1/cities` | `V1CitiesWithResponse` | необязательно | `organizationIds` | `includeDeleted` | 200 |
| `POST /api/1/regions` | `V1RegionsWithResponse` | необязательно | `organizationIds` | — | 200 |
| `POST /api/1/streets/by_city` | `V1StreetsByCityWithResponse` | необязательно | `cityId`, `organizationId` | `includeDeleted` | 200 |
| `POST /api/1/streets/by_id` | `V1StreetsByIdWithResponse` | необязательно | `organizationId` | `classifierIds`, `ids` | 200 |

## Authorization

| HTTP | Go | Тело | Обязательные поля | Необязательные поля | Успех |
| --- | --- | --- | --- | --- | --- |
| `POST /api/v2/access_token` | `V2AccessTokenWithResponse` | необязательно | `apiKey`, `appId`, `clientSecret` | — | 200 |

## Banquets/reserves

| HTTP | Go | Тело | Обязательные поля | Необязательные поля | Успех |
| --- | --- | --- | --- | --- | --- |
| `POST /api/1/reserve/add_items` | `V1ReserveAddItemsWithResponse` | необязательно | `items`, `organizationId`, `reserveId` | `combos` | 200 |
| `POST /api/1/reserve/add_payments` | `V1ReserveAddPaymentsWithResponse` | необязательно | `organizationId`, `payments`, `reserveId` | — | 200 |
| `POST /api/1/reserve/available_organizations` | `V1ReserveAvailableOrganizationsWithResponse` | необязательно | — | `includeDisabled`, `organizationIds`, `returnAdditionalInfo`, `returnExternalData` | 200 |
| `POST /api/1/reserve/available_restaurant_sections` | `V1ReserveAvailableRestaurantSectionsWithResponse` | необязательно | `terminalGroupIds` | `returnSchema`, `revision` | 200 |
| `POST /api/1/reserve/available_terminal_groups` | `V1ReserveAvailableTerminalGroupsWithResponse` | необязательно | `organizationIds` | — | 200 |
| `POST /api/1/reserve/cancel` | `V1ReserveCancelWithResponse` | необязательно | `cancelReason`, `organizationId`, `reserveId` | — | 200 |
| `POST /api/1/reserve/change_estimated_start_time` | `V1ReserveChangeEstimatedStartTimeWithResponse` | необязательно | `newEstimatedStartTime`, `organizationId`, `reserveId` | — | 200 |
| `POST /api/1/reserve/change_items` | `V1ReserveChangeItemsWithResponse` | необязательно | `organizationId`, `reserveId` | `combos`, `items` | 200 |
| `POST /api/1/reserve/change_tables` | `V1ReserveChangeTablesWithResponse` | необязательно | `organizationId`, `reserveId`, `tableIds` | — | 200 |
| `POST /api/1/reserve/create` | `V1ReserveCreateWithResponse` | необязательно | `customer`, `durationInMinutes`, `estimatedStartTime`, `organizationId`, `phone`, `shouldRemind`, `tableIds` | `comment`, `createReserveSettings`, `eventType`, `externalNumber`, `guests`, `guestsCount`, `id`, `order`, `terminalGroupId`, `transportToFrontTimeout` | 200 |
| `POST /api/1/reserve/restaurant_sections_workload` | `V1ReserveRestaurantSectionsWorkloadWithResponse` | необязательно | `dateFrom`, `restaurantSectionIds` | `dateTo` | 200 |
| `POST /api/1/reserve/status_by_id` | `V1ReserveStatusByIdWithResponse` | необязательно | `organizationId`, `reserveIds` | `sourceKeys` | 200 |

## Couriers

| HTTP | Go | Тело | Обязательные поля | Необязательные поля | Успех |
| --- | --- | --- | --- | --- | --- |
| `POST /api/1/employees/couriers` | `V1EmployeesCouriersWithResponse` | необязательно | `organizationIds` | — | 200 |
| `POST /api/1/employees/couriers/active_location` | `V1EmployeesCouriersActiveLocationWithResponse` | необязательно | `organizationIds` | — | 200 |
| `POST /api/1/employees/couriers/active_location/by_terminal` | `V1EmployeesCouriersActiveLocationByTerminalWithResponse` | необязательно | `organizationId`, `terminalGroupId` | — | 200 |
| `POST /api/1/employees/couriers/by_role` | `V1EmployeesCouriersByRoleWithResponse` | необязательно | `organizationIds`, `rolesToCheck` | — | 200 |
| `POST /api/1/employees/couriers/locations/by_time_offset` | `V1EmployeesCouriersLocationsByTimeOffsetWithResponse` | необязательно | `organizationIds` | `offsetInSeconds` | 200 |
| `POST /api/1/employees/info` | `V1EmployeesInfoWithResponse` | необязательно | `id`, `organizationId` | — | 200 |
| `POST /api/1/employees/shift/clockin` | `V1EmployeesShiftClockinWithResponse` | необязательно | `employeeId`, `organizationId`, `terminalGroupId` | `roleId` | 200 |
| `POST /api/1/employees/shift/clockout` | `V1EmployeesShiftClockoutWithResponse` | необязательно | `employeeId`, `organizationId`, `terminalGroupId` | — | 200 |
| `POST /api/1/employees/shift/is_open` | `V1EmployeesShiftIsOpenWithResponse` | необязательно | `employeeId`, `organizationId`, `terminalGroupId` | — | 200 |
| `POST /api/1/employees/shifts/by_courier` | `V1EmployeesShiftsByCourierWithResponse` | необязательно | `employeeId` | — | 200 |

## Customer categories

| HTTP | Go | Тело | Обязательные поля | Необязательные поля | Успех |
| --- | --- | --- | --- | --- | --- |
| `POST /api/1/loyalty/iiko/customer_category` | `V1LoyaltyIikoCustomerCategoryWithResponse` | необязательно | `organizationId` | — | 200 |
| `POST /api/1/loyalty/iiko/customer_category/add` | `V1LoyaltyIikoCustomerCategoryAddWithResponse` | необязательно | `categoryId`, `customerId`, `organizationId` | — | 200 |
| `POST /api/1/loyalty/iiko/customer_category/remove` | `V1LoyaltyIikoCustomerCategoryRemoveWithResponse` | необязательно | `categoryId`, `customerId`, `organizationId` | — | 200 |

## Customers

| HTTP | Go | Тело | Обязательные поля | Необязательные поля | Успех |
| --- | --- | --- | --- | --- | --- |
| `POST /api/1/loyalty/iiko/customer/card/add` | `V1LoyaltyIikoCustomerCardAddWithResponse` | необязательно | `cardNumber`, `cardTrack`, `customerId`, `organizationId` | — | 200 |
| `POST /api/1/loyalty/iiko/customer/card/remove` | `V1LoyaltyIikoCustomerCardRemoveWithResponse` | необязательно | `cardTrack`, `customerId`, `organizationId` | — | 200 |
| `POST /api/1/loyalty/iiko/customer/create_or_update` | `V1LoyaltyIikoCustomerCreateOrUpdateWithResponse` | необязательно | `organizationId` | `birthday`, `cardNumber`, `cardTrack`, `comment`, `consentStatus`, `email`, `employeeId`, `id`, `isDeleted`, `middleName`, `name`, `nullifyEmptyFields`, `phone`, `referrerId`, `sex`, `shouldReceiveLoyaltyInfo`, `shouldReceivePromoActionsInfo`, `surName`, `userData` | 200 |
| `POST /api/1/loyalty/iiko/customer/info` | `V1LoyaltyIikoCustomerInfoWithResponse` | необязательно | `type` | `organizationId` | 200 |
| `POST /api/1/loyalty/iiko/customer/program/add` | `V1LoyaltyIikoCustomerProgramAddWithResponse` | необязательно | `organizationId` | `customerId`, `programId` | 200 |
| `POST /api/1/loyalty/iiko/customer/wallet/cancel_hold` | `V1LoyaltyIikoCustomerWalletCancelHoldWithResponse` | необязательно | `organizationId`, `transactionId` | — | 200 |
| `POST /api/1/loyalty/iiko/customer/wallet/chargeoff` | `V1LoyaltyIikoCustomerWalletChargeoffWithResponse` | необязательно | `organizationId` | `comment`, `customerId`, `sum`, `walletId` | 200 |
| `POST /api/1/loyalty/iiko/customer/wallet/hold` | `V1LoyaltyIikoCustomerWalletHoldWithResponse` | необязательно | `customerId`, `organizationId`, `sum`, `walletId` | `comment`, `transactionId` | 200 |
| `POST /api/1/loyalty/iiko/customer/wallet/topup` | `V1LoyaltyIikoCustomerWalletTopupWithResponse` | необязательно | `organizationId` | `comment`, `customerId`, `sum`, `walletId` | 200 |
| `POST /api/1/loyalty/iiko/delete_customers` | `V1LoyaltyIikoDeleteCustomersWithResponse` | необязательно | `customerIds`, `organizationId` | — | 200 |
| `POST /api/1/loyalty/iiko/get_counters` | `V1LoyaltyIikoGetCountersWithResponse` | необязательно | `organizationId` | `guestIds`, `metrics`, `periods` | 200 |
| `POST /api/1/loyalty/iiko/restore_customers` | `V1LoyaltyIikoRestoreCustomersWithResponse` | необязательно | `customerIds`, `organizationId` | — | 200 |

## Deliveries: Create and update

| HTTP | Go | Тело | Обязательные поля | Необязательные поля | Успех |
| --- | --- | --- | --- | --- | --- |
| `POST /api/1/deliveries/add_items` | `V1DeliveriesAddItemsWithResponse` | необязательно | `items`, `orderId`, `organizationId` | `combos` | 200 |
| `POST /api/1/deliveries/add_payments` | `V1DeliveriesAddPaymentsWithResponse` | необязательно | `orderId`, `organizationId`, `payments` | `tips` | 200 |
| `POST /api/1/deliveries/cancel` | `V1DeliveriesCancelWithResponse` | необязательно | `orderId`, `organizationId` | `cancelCauseId`, `cancelComment`, `movedOrderId`, `removalComment`, `removalTypeId`, `userIdForWriteoff` | 200 |
| `POST /api/1/deliveries/cancel_confirmation` | `V1DeliveriesCancelConfirmationWithResponse` | необязательно | `orderId`, `organizationId` | — | 200 |
| `POST /api/1/deliveries/change_comment` | `V1DeliveriesChangeCommentWithResponse` | необязательно | `comment`, `orderId`, `organizationId` | — | 200 |
| `POST /api/1/deliveries/change_complete_before` | `V1DeliveriesChangeCompleteBeforeWithResponse` | необязательно | `newCompleteBefore`, `orderId`, `organizationId` | — | 200 |
| `POST /api/1/deliveries/change_delivery_point` | `V1DeliveriesChangeDeliveryPointWithResponse` | необязательно | `newDeliveryPoint`, `orderId`, `organizationId` | — | 200 |
| `POST /api/1/deliveries/change_driver_info` | `V1DeliveriesChangeDriverInfoWithResponse` | необязательно | `orderId`, `organizationId` | `driverId`, `estimatedTime` | 200 |
| `POST /api/1/deliveries/change_external_data` | `V1DeliveriesChangeExternalDataWithResponse` | необязательно | `externalData`, `orderId`, `organizationId` | — | 200 |
| `POST /api/1/deliveries/change_operator` | `V1DeliveriesChangeOperatorWithResponse` | необязательно | `operatorId`, `orderId`, `organizationId` | — | 200 |
| `POST /api/1/deliveries/change_payments` | `V1DeliveriesChangePaymentsWithResponse` | необязательно | `orderId`, `organizationId`, `payments` | `tips` | 200 |
| `POST /api/1/deliveries/change_service_type` | `V1DeliveriesChangeServiceTypeWithResponse` | необязательно | `newServiceType`, `orderId`, `organizationId` | — | 200 |
| `POST /api/1/deliveries/close` | `V1DeliveriesCloseWithResponse` | необязательно | `orderId`, `organizationId` | `deliveryDate` | 200 |
| `POST /api/1/deliveries/confirm` | `V1DeliveriesConfirmWithResponse` | необязательно | `orderId`, `organizationId` | — | 200 |
| `POST /api/1/deliveries/create` | `V1DeliveriesCreateWithResponse` | необязательно | `order`, `organizationId` | `createOrderSettings`, `terminalGroupId` | 200 |
| `POST /api/1/deliveries/print_delivery_bill` | `V1DeliveriesPrintDeliveryBillWithResponse` | необязательно | `orderId`, `organizationId` | — | 200 |
| `POST /api/1/deliveries/update_order_courier` | `V1DeliveriesUpdateOrderCourierWithResponse` | необязательно · deprecated | `employeeId`, `orderId`, `organizationId` | — | 200 |
| `POST /api/1/deliveries/update_order_delivery_status` | `V1DeliveriesUpdateOrderDeliveryStatusWithResponse` | необязательно | `deliveryStatus`, `orderId`, `organizationId` | `deliveryDate` | 200 |
| `POST /api/1/deliveries/update_order_payments` | `V1DeliveriesUpdateOrderPaymentsWithResponse` | необязательно · deprecated | `orderId`, `organizationId` | `paymentItems` | 200 |
| `POST /api/1/deliveries/update_order_problem` | `V1DeliveriesUpdateOrderProblemWithResponse` | необязательно | `hasProblem`, `orderId`, `organizationId`, `problem` | — | 200 |
| `POST /api/1/deliveries/update_tracking_link` | `V1DeliveriesUpdateTrackingLinkWithResponse` | необязательно | `orderId`, `organizationId` | `trackingLink` | 200 |
| `POST /api/1/order/print_bill` | `V1OrderPrintBillWithResponse` | необязательно | `orderId`, `organizationId` | — | 200 |

## Deliveries: Retrieve

| HTTP | Go | Тело | Обязательные поля | Необязательные поля | Успех |
| --- | --- | --- | --- | --- | --- |
| `POST /api/1/deliveries/by_delivery_date_and_phone` | `V1DeliveriesByDeliveryDateAndPhoneWithResponse` | необязательно | `organizationIds`, `phone` | `deliveryDateFrom`, `deliveryDateTo`, `rowsCount`, `sourceKeys`, `startRevision` | 200 |
| `POST /api/1/deliveries/by_delivery_date_and_source_key_and_filter` | `V1DeliveriesByDeliveryDateAndSourceKeyAndFilterWithResponse` | необязательно | `organizationIds` | `cookingTimeout`, `deliveryDateFrom`, `deliveryDateTo`, `hasProblem`, `orderIds`, `orderServiceType`, `posOrderIds`, `rowsCount`, `searchText`, `sortDirection`, `sortProperty`, `sourceKeys`, `statuses`, `terminalGroupIds`, `timeToCookingErrorTimeout` | 200 |
| `POST /api/1/deliveries/by_delivery_date_and_status` | `V1DeliveriesByDeliveryDateAndStatusWithResponse` | необязательно | `deliveryDateFrom`, `organizationIds` | `courierIds`, `deliveryDateTo`, `sourceKeys`, `statuses` | 200 |
| `POST /api/1/deliveries/by_id` | `V1DeliveriesByIdWithResponse` | необязательно | `organizationId` | `orderIds`, `posOrderIds`, `returnExternalDataKeys`, `returnLockedByUser`, `sourceKeys` | 200 |
| `POST /api/1/deliveries/by_revision` | `V1DeliveriesByRevisionWithResponse` | необязательно | `organizationIds`, `startRevision` | `sourceKeys` | 200 |
| `POST /api/1/deliveries/history/by_delivery_date_and_phone` | `V1DeliveriesHistoryByDeliveryDateAndPhoneWithResponse` | необязательно | `organizationIds`, `phone`, `rowsCount` | `deliveryDateFrom`, `deliveryDateTo`, `sourceKeys`, `startRevision` | 200 |

## Delivery restrictions

| HTTP | Go | Тело | Обязательные поля | Необязательные поля | Успех |
| --- | --- | --- | --- | --- | --- |
| `POST /api/1/delivery_restrictions` | `V1DeliveryRestrictionsWithResponse` | необязательно | `organizationIds` | — | 200 |
| `POST /api/1/delivery_restrictions/allowed` | `V1DeliveryRestrictionsAllowedWithResponse` | необязательно | `isCourierDelivery` | `deliveryAddress`, `deliveryDate`, `deliverySum`, `discountSum`, `orderItems`, `orderLocation`, `organizationId`, `organizationIds` | 200 |
| `POST /api/business_hours_and_mapping/v2/allowed` | `BusinessHoursAndMappingV2AllowedWithResponse` | необязательно | `orderServiceType` | `deliveryPoint`, `organizationIds` | 200 |
| `POST /api/business_hours_and_mapping/v2/list` | `BusinessHoursAndMappingV2ListWithResponse` | необязательно | — | `organizationIds` | 200 |

## Deprecated

| HTTP | Go | Тело | Обязательные поля | Необязательные поля | Успех |
| --- | --- | --- | --- | --- | --- |
| `GET /api/1/organizations` | `V1OrganizationsGetWithResponse` | — · deprecated | — | — | 200 |

## Dictionaries

| HTTP | Go | Тело | Обязательные поля | Необязательные поля | Успех |
| --- | --- | --- | --- | --- | --- |
| `POST /api/1/cancel_causes` | `V1CancelCausesWithResponse` | необязательно | `organizationIds` | — | 200 |
| `POST /api/1/deliveries/order_types` | `V1DeliveriesOrderTypesWithResponse` | необязательно | `organizationIds` | — | 200 |
| `POST /api/1/discounts` | `V1DiscountsWithResponse` | необязательно | `organizationIds` | — | 200 |
| `POST /api/1/payment_types` | `V1PaymentTypesWithResponse` | необязательно | `organizationIds` | — | 200 |
| `POST /api/1/removal_types` | `V1RemovalTypesWithResponse` | необязательно | `organizationIds` | — | 200 |
| `POST /api/1/tips_types` | `V1TipsTypesWithResponse` | — | — | — | 200 |

## Discounts and promotions

| HTTP | Go | Тело | Обязательные поля | Необязательные поля | Успех |
| --- | --- | --- | --- | --- | --- |
| `POST /api/1/loyalty/iiko/calculate` | `V1LoyaltyIikoCalculateWithResponse` | необязательно | `order`, `organizationId` | `applicableManualConditions`, `availablePaymentMarketingCampaignIds`, `coupon`, `dynamicDiscounts`, `isLoyaltyTraceEnabled`, `referrerId`, `terminalGroupId` | 200 |
| `POST /api/1/loyalty/iiko/coupons/by_series` | `V1LoyaltyIikoCouponsBySeriesWithResponse` | необязательно | `organizationId`, `series` | `page`, `pageSize` | 200 |
| `POST /api/1/loyalty/iiko/coupons/info` | `V1LoyaltyIikoCouponsInfoWithResponse` | необязательно | `number`, `organizationId` | `series` | 200 |
| `POST /api/1/loyalty/iiko/coupons/series` | `V1LoyaltyIikoCouponsSeriesWithResponse` | необязательно | `organizationId` | — | 200 |
| `POST /api/1/loyalty/iiko/manual_condition` | `V1LoyaltyIikoManualConditionWithResponse` | необязательно | — | `organizationId` | 200 |
| `POST /api/1/loyalty/iiko/program` | `V1LoyaltyIikoProgramWithResponse` | необязательно | `organizationId` | `withoutMarketingCampaigns` | 200 |

## Drafts

| HTTP | Go | Тело | Обязательные поля | Необязательные поля | Успех |
| --- | --- | --- | --- | --- | --- |
| `POST /api/1/deliveries/drafts/by_filter` | `V1DeliveriesDraftsByFilterWithResponse` | необязательно | `organizationIds` | `dateFrom`, `dateTo`, `limit`, `offset`, `operatorIds`, `orderTypeIds`, `phone`, `searchText`, `sortDirection`, `sortProperty`, `sourceKeys`, `terminalGroupIds` | 200 |
| `POST /api/1/deliveries/drafts/by_id` | `V1DeliveriesDraftsByIdWithResponse` | необязательно | `orderId`, `organizationId` | — | 200 |
| `POST /api/1/deliveries/drafts/commit` | `V1DeliveriesDraftsCommitWithResponse` | необязательно | `orderId`, `organizationId` | `createOrderSettings`, `terminalGroupId` | 200 |
| `POST /api/1/deliveries/drafts/create` | `V1DeliveriesDraftsCreateWithResponse` | необязательно | `order`, `organizationId` | `terminalGroupId` | 200 |
| `POST /api/1/deliveries/drafts/delete` | `V1DeliveriesDraftsDeleteWithResponse` | необязательно | `orderId`, `organizationId` | — | 200 |
| `POST /api/1/deliveries/drafts/lock` | `V1DeliveriesDraftsLockWithResponse` | необязательно | `employeeId`, `orderId`, `organizationId` | — | 200 |
| `POST /api/1/deliveries/drafts/save` | `V1DeliveriesDraftsSaveWithResponse` | необязательно | `employeeId`, `order`, `organizationId` | `terminalGroupId` | 200 |
| `POST /api/1/deliveries/drafts/unlock` | `V1DeliveriesDraftsUnlockWithResponse` | необязательно | `employeeId`, `orderId`, `organizationId` | — | 200 |

## Employees.Attendance

| HTTP | Go | Тело | Обязательные поля | Необязательные поля | Успех |
| --- | --- | --- | --- | --- | --- |
| `POST /api/employees/v1/attendance-type/list` | `EmployeesV1AttendanceTypeListWithResponse` | обязательно | — | `isDeleted`, `limit`, `offset` | 200 |
| `POST /api/employees/v1/attendance/availability/list` | `EmployeesV1AttendanceAvailabilityListWithResponse` | обязательно | `dateFrom`, `dateTo`, `organizationId` | `departmentIds`, `employeeIds`, `roleIds` | 200 |
| `POST /api/employees/v1/attendance/create` | `EmployeesV1AttendanceCreateWithResponse` | обязательно | `employeeId`, `endAt`, `organizationId`, `roleId`, `startAt` | `attendanceTypeId`, `comment`, `isConfirmedManually`, `personalEndAt`, `personalStartAt` | 201 |
| `POST /api/employees/v1/attendance/delete` | `EmployeesV1AttendanceDeleteWithResponse` | обязательно | `id`, `organizationId` | — | 200 |
| `POST /api/employees/v1/attendance/list` | `EmployeesV1AttendanceListWithResponse` | обязательно | `endAt`, `organizationId`, `startAt` | `attendanceTypeIds`, `employeeIds`, `isClosed`, `limit`, `offset`, `shouldIncludePaymentDetails` | 200 |
| `POST /api/employees/v1/attendance/update` | `EmployeesV1AttendanceUpdateWithResponse` | обязательно | `attendanceTypeId`, `employeeId`, `endAt`, `id`, `isConfirmedManually`, `organizationId`, `roleId`, `startAt` | `comment`, `personalEndAt`, `personalStartAt` | 200 |

## Employees.Employees

| HTTP | Go | Тело | Обязательные поля | Необязательные поля | Успех |
| --- | --- | --- | --- | --- | --- |
| `POST /api/employees/v1/employee/create` | `EmployeesV1EmployeeCreateWithResponse` | обязательно | `code`, `mainOrganizationId`, `name` | `cardNumber`, `email`, `firstName`, `hireDate`, `lastName`, `mainRoleId`, `middleName`, `note`, `organizationIds`, `phone`, `responsibleForOrganizationIds` | 201 |
| `POST /api/employees/v1/employee/fire` | `EmployeesV1EmployeeFireWithResponse` | обязательно | `ids` | — | 200 |
| `POST /api/employees/v1/employee/get` | `EmployeesV1EmployeeGetWithResponse` | обязательно | `id` | — | 200 |
| `POST /api/employees/v1/employee/list` | `EmployeesV1EmployeeListWithResponse` | обязательно | `filters` | `fields`, `limit`, `offset` | 200 |
| `POST /api/employees/v1/employee/restore` | `EmployeesV1EmployeeRestoreWithResponse` | обязательно | `id` | — | 200 |
| `POST /api/employees/v1/employee/update` | `EmployeesV1EmployeeUpdateWithResponse` | обязательно | `id` | `cardNumber`, `code`, `email`, `firstName`, `hireDate`, `lastName`, `mainOrganizationId`, `mainRoleId`, `middleName`, `name`, `note`, `organizationIds`, `phone`, `responsibleForOrganizationIds` | 200 |

## Employees.Positions

| HTTP | Go | Тело | Обязательные поля | Необязательные поля | Успех |
| --- | --- | --- | --- | --- | --- |
| `POST /api/employees/v1/positions/get` | `EmployeesV1PositionsGetWithResponse` | обязательно | — | `id`, `revisionFrom` | 200 |
| `POST /api/employees/v1/positions/list` | `EmployeesV1PositionsListWithResponse` | обязательно | — | `filters`, `limit`, `offset`, `revisionFrom` | 200 |

## Employees.Reports

| HTTP | Go | Тело | Обязательные поля | Необязательные поля | Успех |
| --- | --- | --- | --- | --- | --- |
| `POST /api/employees/v1/reports/personal` | `EmployeesV1ReportsPersonalWithResponse` | обязательно | `dateFrom`, `dateTo`, `employeeId`, `organizationId` | `includeTransactions` | 200 |
| `POST /api/employees/v1/reports/transaction_totals` | `EmployeesV1ReportsTransactionTotalsWithResponse` | обязательно | `date`, `employeeId`, `organizationId` | — | 200 |

## Employees.Salary

| HTTP | Go | Тело | Обязательные поля | Необязательные поля | Успех |
| --- | --- | --- | --- | --- | --- |
| `POST /api/employees/v1/salary/get` | `EmployeesV1SalaryGetWithResponse` | обязательно | `employeeId`, `organizationId` | `date` | 200 |
| `POST /api/employees/v1/salary/list` | `EmployeesV1SalaryListWithResponse` | обязательно | — | `dateFrom`, `dateTo`, `employeeIds`, `limit`, `offset`, `organizationIds` | 200 |
| `POST /api/employees/v1/salary/set` | `EmployeesV1SalarySetWithResponse` | обязательно | `dateFrom`, `employeeId`, `organizationId`, `payment` | `comment` | 200 |

## Employees.Schedule

| HTTP | Go | Тело | Обязательные поля | Необязательные поля | Успех |
| --- | --- | --- | --- | --- | --- |
| `POST /api/employees/v1/schedule/create` | `EmployeesV1ScheduleCreateWithResponse` | обязательно | `dateFrom`, `dateTo`, `employeeId`, `organizationId`, `scheduleTypeId` | `nonPaidMinutes`, `roleId` | 200 |
| `POST /api/employees/v1/schedule/delete` | `EmployeesV1ScheduleDeleteWithResponse` | обязательно | `id`, `organizationId` | — | 200 |
| `POST /api/employees/v1/schedule/list` | `EmployeesV1ScheduleListWithResponse` | обязательно | `dateFrom`, `dateTo` | `employeeIds`, `limit`, `offset`, `organizationIds`, `withPaymentDetails` | 200 |
| `POST /api/employees/v1/schedule/schedule_types/list` | `EmployeesV1ScheduleScheduleTypesListWithResponse` | обязательно | — | `limit`, `offset`, `organizationIds` | 200 |
| `POST /api/employees/v1/schedule/update` | `EmployeesV1ScheduleUpdateWithResponse` | обязательно | `id`, `organizationId` | `dateFrom`, `dateTo`, `nonPaidMinutes`, `roleId`, `scheduleTypeId` | 200 |

## Finance.Account

| HTTP | Go | Тело | Обязательные поля | Необязательные поля | Успех |
| --- | --- | --- | --- | --- | --- |
| `POST /api/finance/v1/account/create` | `FinanceV1AccountCreateWithResponse` | обязательно | `description`, `name`, `startBalanceDate`, `startBalanceSum`, `type` | `code`, `isCustomTransactionsAllowed`, `parentId` | 201 |
| `POST /api/finance/v1/account/delete` | `FinanceV1AccountDeleteWithResponse` | обязательно | `id` | — | 200 |
| `POST /api/finance/v1/account/get` | `FinanceV1AccountGetWithResponse` | обязательно | `id` | — | 200 |
| `POST /api/finance/v1/account/list` | `FinanceV1AccountListWithResponse` | обязательно | `filters`, `limit`, `offset` | — | 200 |
| `POST /api/finance/v1/account/restore` | `FinanceV1AccountRestoreWithResponse` | обязательно | `id`, `restoreDescendants` | — | 200 |
| `POST /api/finance/v1/account/update` | `FinanceV1AccountUpdateWithResponse` | обязательно | `description`, `id`, `name`, `startBalanceDate`, `startBalanceSum`, `type` | `code`, `parentId` | 200 |

## Finance.AccountPosting

| HTTP | Go | Тело | Обязательные поля | Необязательные поля | Успех |
| --- | --- | --- | --- | --- | --- |
| `POST /api/finance/v1/account-posting/list` | `FinanceV1AccountPostingListWithResponse` | обязательно | — | `accountId`, `counteragentId`, `from`, `organizationIds`, `to` | 200 |

## Finance.AccountTransactions

| HTTP | Go | Тело | Обязательные поля | Необязательные поля | Успех |
| --- | --- | --- | --- | --- | --- |
| `POST /api/finance/v1/account_transactions/list` | `FinanceV1AccountTransactionsListWithResponse` | обязательно | `accountId`, `from`, `organizationId`, `to` | — | 200 |

## Finance.AccountType

| HTTP | Go | Тело | Обязательные поля | Необязательные поля | Успех |
| --- | --- | --- | --- | --- | --- |
| `POST /api/finance/v1/account-type/list` | `FinanceV1AccountTypeListWithResponse` | обязательно | — | — | 200 |

## Finance.BalanceSheet

| HTTP | Go | Тело | Обязательные поля | Необязательные поля | Успех |
| --- | --- | --- | --- | --- | --- |
| `POST /api/finance/v1/balance-sheet/list` | `FinanceV1BalanceSheetListWithResponse` | обязательно | — | `balanceAt`, `organizationIds` | 200 |

## Finance.CashFlowCategory

| HTTP | Go | Тело | Обязательные поля | Необязательные поля | Успех |
| --- | --- | --- | --- | --- | --- |
| `POST /api/finance/v1/cash-flow-category/create` | `FinanceV1CashFlowCategoryCreateWithResponse` | обязательно | `code`, `name`, `type` | `parentId` | 201 |
| `POST /api/finance/v1/cash-flow-category/delete` | `FinanceV1CashFlowCategoryDeleteWithResponse` | обязательно | `id` | — | 200 |
| `POST /api/finance/v1/cash-flow-category/get` | `FinanceV1CashFlowCategoryGetWithResponse` | обязательно | `id` | — | 200 |
| `POST /api/finance/v1/cash-flow-category/list` | `FinanceV1CashFlowCategoryListWithResponse` | обязательно | `filters`, `limit`, `offset` | — | 200 |
| `POST /api/finance/v1/cash-flow-category/restore` | `FinanceV1CashFlowCategoryRestoreWithResponse` | обязательно | `id`, `restoreDescendants` | — | 200 |
| `POST /api/finance/v1/cash-flow-category/update` | `FinanceV1CashFlowCategoryUpdateWithResponse` | обязательно | `code`, `id`, `name`, `type` | `parentId` | 200 |

## Finance.ChartOfAccounts

| HTTP | Go | Тело | Обязательные поля | Необязательные поля | Успех |
| --- | --- | --- | --- | --- | --- |
| `POST /api/finance/v1/chart-of-accounts/list` | `FinanceV1ChartOfAccountsListWithResponse` | обязательно | — | `accountType`, `isDeleted` | 200 |

## Finance.Directories

| HTTP | Go | Тело | Обязательные поля | Необязательные поля | Успех |
| --- | --- | --- | --- | --- | --- |
| `POST /api/finance/v1/item-category/list` | `FinanceV1ItemCategoryListWithResponse` | обязательно | — | `filters`, `limit`, `offset` | 200 |
| `POST /api/finance/v1/tax-category/list` | `FinanceV1TaxCategoryListWithResponse` | обязательно | — | `filters`, `limit`, `offset` | 200 |

## Finance.DocumentTransactions

| HTTP | Go | Тело | Обязательные поля | Необязательные поля | Успех |
| --- | --- | --- | --- | --- | --- |
| `POST /api/finance/v1/document_transactions/list` | `FinanceV1DocumentTransactionsListWithResponse` | обязательно | `documentId`, `organizationId` | — | 200 |

## Finance.IncomingService

| HTTP | Go | Тело | Обязательные поля | Необязательные поля | Успех |
| --- | --- | --- | --- | --- | --- |
| `POST /api/finance/v1/incoming_service/cancel` | `FinanceV1IncomingServiceCancelWithResponse` | обязательно | `documentId`, `organizationId` | `includeIngredients` | 200 |
| `POST /api/finance/v1/incoming_service/create` | `FinanceV1IncomingServiceCreateWithResponse` | обязательно | `counteragent`, `date`, `items`, `organizationId` | `comment`, `conception`, `contractDate`, `contractNumber`, `documentId`, `dueDate`, `employeePassToAccount`, `incomingDate`, `incomingDocumentNumber`, `invoice`, `isAutomatic`, `isEditable`, `number`, `revenueAccount` | 201 |
| `POST /api/finance/v1/incoming_service/get` | `FinanceV1IncomingServiceGetWithResponse` | обязательно | `documentId`, `organizationId` | `includeIngredients` | 200 |
| `POST /api/finance/v1/incoming_service/list` | `FinanceV1IncomingServiceListWithResponse` | обязательно | `from`, `organizationId`, `to` | `includeIngredients`, `returnFullDetails`, `revision`, `storeIds` | 200 |
| `POST /api/finance/v1/incoming_service/post` | `FinanceV1IncomingServicePostWithResponse` | обязательно | `documentId`, `organizationId` | `includeIngredients` | 200 |
| `POST /api/finance/v1/incoming_service/unpost` | `FinanceV1IncomingServiceUnpostWithResponse` | обязательно | `documentId`, `organizationId` | `includeIngredients` | 200 |
| `POST /api/finance/v1/incoming_service/update` | `FinanceV1IncomingServiceUpdateWithResponse` | обязательно | `counteragent`, `date`, `documentId`, `items`, `number`, `organizationId` | `comment`, `conception`, `contractDate`, `contractNumber`, `dueDate`, `employeePassToAccount`, `incomingDate`, `incomingDocumentNumber`, `invoice`, `isAutomatic`, `isEditable`, `revenueAccount` | 200 |

## Finance.OutgoingService

| HTTP | Go | Тело | Обязательные поля | Необязательные поля | Успех |
| --- | --- | --- | --- | --- | --- |
| `POST /api/finance/v1/outgoing_service/cancel` | `FinanceV1OutgoingServiceCancelWithResponse` | обязательно | `documentId`, `organizationId` | `includeIngredients` | 200 |
| `POST /api/finance/v1/outgoing_service/create` | `FinanceV1OutgoingServiceCreateWithResponse` | обязательно | `counteragent`, `date`, `items`, `organizationId` | `comment`, `conception`, `contractDate`, `contractNumber`, `documentId`, `dueDate`, `isAutomatic`, `isEditable`, `number`, `revenueAccount` | 201 |
| `POST /api/finance/v1/outgoing_service/get` | `FinanceV1OutgoingServiceGetWithResponse` | обязательно | `documentId`, `organizationId` | `includeIngredients` | 200 |
| `POST /api/finance/v1/outgoing_service/list` | `FinanceV1OutgoingServiceListWithResponse` | обязательно | `from`, `organizationId`, `to` | `includeIngredients`, `returnFullDetails`, `revision`, `storeIds` | 200 |
| `POST /api/finance/v1/outgoing_service/post` | `FinanceV1OutgoingServicePostWithResponse` | обязательно | `documentId`, `organizationId` | `includeIngredients` | 200 |
| `POST /api/finance/v1/outgoing_service/unpost` | `FinanceV1OutgoingServiceUnpostWithResponse` | обязательно | `documentId`, `organizationId` | `includeIngredients` | 200 |
| `POST /api/finance/v1/outgoing_service/update` | `FinanceV1OutgoingServiceUpdateWithResponse` | обязательно | `counteragent`, `date`, `documentId`, `items`, `number`, `organizationId` | `comment`, `conception`, `contractDate`, `contractNumber`, `dueDate`, `isAutomatic`, `isEditable`, `revenueAccount` | 200 |

## Inventory.Catalogs

| HTTP | Go | Тело | Обязательные поля | Необязательные поля | Успех |
| --- | --- | --- | --- | --- | --- |
| `POST /api/inventory/v1/accounting_categories/get` | `InventoryV1AccountingCategoriesGetWithResponse` | обязательно | — | `id` | 200 |
| `POST /api/inventory/v1/accounting_categories/list` | `InventoryV1AccountingCategoriesListWithResponse` | обязательно | — | `isDeleted`, `limit`, `offset`, `revision` | 200 |
| `POST /api/inventory/v1/conceptions/get` | `InventoryV1ConceptionsGetWithResponse` | обязательно | — | `id` | 200 |
| `POST /api/inventory/v1/conceptions/list` | `InventoryV1ConceptionsListWithResponse` | обязательно | — | `isDeleted`, `limit`, `offset`, `revision` | 200 |
| `POST /api/inventory/v1/measure_units/get` | `InventoryV1MeasureUnitsGetWithResponse` | обязательно | — | `id` | 200 |
| `POST /api/inventory/v1/measure_units/list` | `InventoryV1MeasureUnitsListWithResponse` | обязательно | — | `isDeleted`, `limit`, `offset`, `revision` | 200 |
| `POST /api/inventory/v1/payment_types/get` | `InventoryV1PaymentTypesGetWithResponse` | обязательно | — | `id` | 200 |
| `POST /api/inventory/v1/payment_types/list` | `InventoryV1PaymentTypesListWithResponse` | обязательно | — | `isDeleted`, `limit`, `offset`, `revision` | 200 |

## Inventory.CostPrices

| HTTP | Go | Тело | Обязательные поля | Необязательные поля | Успех |
| --- | --- | --- | --- | --- | --- |
| `POST /api/inventory/v1/costings/calculate` | `InventoryV1CostingsCalculateWithResponse` | обязательно · deprecated | `dateIncoming`, `items`, `organizationId` | — | 200 |
| `POST /api/inventory/v2/costings/calculate` | `InventoryV2CostingsCalculateWithResponse` | обязательно | `date`, `items`, `organizationId` | — | 200 |

## Inventory.Counteragents

| HTTP | Go | Тело | Обязательные поля | Необязательные поля | Успех |
| --- | --- | --- | --- | --- | --- |
| `POST /api/inventory/v1/counteragents/create` | `InventoryV1CounteragentsCreateWithResponse` | обязательно | `code`, `name`, `organizationId` | `actualAddress`, `address`, `bank`, `bankCity`, `bik`, `cellPhone`, `client`, `company`, `correspondentAccount`, `departmentCodes`, `email`, `employee`, `firstName`, `gln`, `iban`, `inn`, `kpp`, `lastName`, `legalAddress`, `middleName`, `note`, `okdp`, `okpo`, `phone`, `preferredDepartmentCode`, `registrationNumber`, `responsibleForDepartmentCodes`, `settlementAccount`, `snils`, `supplier`, `supplierType`, `swiftBic`, `taxpayerIdNumber` | 201 |
| `POST /api/inventory/v1/counteragents/get` | `InventoryV1CounteragentsGetWithResponse` | обязательно | `counteragentId`, `organizationId` | — | 200 |
| `POST /api/inventory/v1/counteragents/list` | `InventoryV1CounteragentsListWithResponse` | обязательно | — | `isDeleted`, `limit`, `offset`, `revision`, `type` | 200 |
| `POST /api/inventory/v1/counteragents/pricelist/create` | `InventoryV1CounteragentsPricelistCreateWithResponse` | обязательно | — | `counteragentId`, `dateFrom`, `dateTo`, `deleteWithSameDate`, `items`, `organizationId`, `saveWithErrors` | 200 |
| `POST /api/inventory/v1/counteragents/pricelist/delete` | `InventoryV1CounteragentsPricelistDeleteWithResponse` | обязательно | — | `organizationId`, `priceListId` | 200 |
| `POST /api/inventory/v1/counteragents/pricelist/list` | `InventoryV1CounteragentsPricelistListWithResponse` | обязательно | `counteragentId` | — | 200 |
| `POST /api/inventory/v1/counteragents/pricelist/update` | `InventoryV1CounteragentsPricelistUpdateWithResponse` | обязательно | — | `counteragentId`, `dateFrom`, `dateTo`, `items`, `organizationId`, `priceListId`, `saveWithErrors` | 200 |
| `POST /api/inventory/v1/counteragents/update` | `InventoryV1CounteragentsUpdateWithResponse` | обязательно | `code`, `counteragentId`, `name`, `organizationId` | `actualAddress`, `address`, `bank`, `bankCity`, `bik`, `cellPhone`, `client`, `company`, `correspondentAccount`, `departmentCodes`, `email`, `employee`, `firstName`, `gln`, `iban`, `inn`, `kpp`, `lastName`, `legalAddress`, `middleName`, `note`, `okdp`, `okpo`, `phone`, `preferredDepartmentCode`, `registrationNumber`, `responsibleForDepartmentCodes`, `settlementAccount`, `snils`, `supplier`, `supplierType`, `swiftBic`, `taxpayerIdNumber` | 200 |

## Inventory.DisassembleDocument

| HTTP | Go | Тело | Обязательные поля | Необязательные поля | Успех |
| --- | --- | --- | --- | --- | --- |
| `POST /api/inventory/v1/disassemble_document/cancel` | `InventoryV1DisassembleDocumentCancelWithResponse` | обязательно · deprecated | `documentId`, `organizationId` | `includeIngredients` | 200 |
| `POST /api/inventory/v1/disassemble_document/create` | `InventoryV1DisassembleDocumentCreateWithResponse` | обязательно · deprecated | `amount`, `date`, `items`, `organizationId`, `product`, `storeFrom`, `storeTo` | `amountUnit`, `comment`, `conception`, `documentId`, `number` | 201 |
| `POST /api/inventory/v1/disassemble_document/get` | `InventoryV1DisassembleDocumentGetWithResponse` | обязательно · deprecated | `documentId`, `organizationId` | `includeIngredients` | 200 |
| `POST /api/inventory/v1/disassemble_document/list` | `InventoryV1DisassembleDocumentListWithResponse` | обязательно · deprecated | `from`, `organizationId`, `to` | `includeIngredients`, `returnFullDetails`, `revision`, `storeIds` | 200 |
| `POST /api/inventory/v1/disassemble_document/post` | `InventoryV1DisassembleDocumentPostWithResponse` | обязательно | `documentId`, `organizationId` | `includeIngredients` | 200 |
| `POST /api/inventory/v1/disassemble_document/unpost` | `InventoryV1DisassembleDocumentUnpostWithResponse` | обязательно | `documentId`, `organizationId` | `includeIngredients` | 200 |
| `POST /api/inventory/v1/disassemble_document/update` | `InventoryV1DisassembleDocumentUpdateWithResponse` | обязательно · deprecated | `amount`, `date`, `documentId`, `items`, `number`, `organizationId`, `product`, `storeFrom`, `storeTo` | `amountUnit`, `comment`, `conception` | 200 |
| `POST /api/inventory/v2/disassemble_document/create` | `InventoryV2DisassembleDocumentCreateWithResponse` | обязательно | `amount`, `date`, `items`, `organizationId`, `product`, `storageFrom`, `storageTo` | `amountUnit`, `comment`, `conception`, `documentId`, `number` | 201 |
| `POST /api/inventory/v2/disassemble_document/delete` | `InventoryV2DisassembleDocumentDeleteWithResponse` | обязательно | `documentId`, `organizationId` | `includeIngredients` | 200 |
| `POST /api/inventory/v2/disassemble_document/get` | `InventoryV2DisassembleDocumentGetWithResponse` | обязательно | `documentId`, `organizationId` | `includeIngredients` | 200 |
| `POST /api/inventory/v2/disassemble_document/list` | `InventoryV2DisassembleDocumentListWithResponse` | обязательно | `from`, `organizationId`, `to` | `includeIngredients`, `returnFullDetails`, `revision`, `storeIds` | 200 |
| `POST /api/inventory/v2/disassemble_document/restore` | `InventoryV2DisassembleDocumentRestoreWithResponse` | обязательно | `documentId`, `organizationId` | `includeIngredients` | 200 |
| `POST /api/inventory/v2/disassemble_document/update` | `InventoryV2DisassembleDocumentUpdateWithResponse` | обязательно | `amount`, `date`, `documentId`, `items`, `number`, `organizationId`, `product`, `storageFrom`, `storageTo` | `amountUnit`, `comment`, `conception` | 200 |

## Inventory.IncomingInventory

| HTTP | Go | Тело | Обязательные поля | Необязательные поля | Успех |
| --- | --- | --- | --- | --- | --- |
| `POST /api/inventory/v1/incoming_inventory/cancel` | `InventoryV1IncomingInventoryCancelWithResponse` | обязательно · deprecated | `documentId`, `organizationId` | `includeIngredients` | 200 |
| `POST /api/inventory/v1/incoming_inventory/create` | `InventoryV1IncomingInventoryCreateWithResponse` | обязательно | `date`, `items`, `itemsFirstStep`, `organizationId`, `store` | `accountShortage`, `accountSurplus`, `comment`, `conception`, `documentId`, `isAutomatic`, `isEditable`, `number` | 201 |
| `POST /api/inventory/v1/incoming_inventory/get` | `InventoryV1IncomingInventoryGetWithResponse` | обязательно | `documentId`, `organizationId` | `includeIngredients` | 200 |
| `POST /api/inventory/v1/incoming_inventory/list` | `InventoryV1IncomingInventoryListWithResponse` | обязательно · deprecated | `from`, `organizationId`, `to` | `includeIngredients`, `returnFullDetails`, `revision`, `storeIds` | 200 |
| `POST /api/inventory/v1/incoming_inventory/post` | `InventoryV1IncomingInventoryPostWithResponse` | обязательно | `documentId`, `organizationId` | `includeIngredients` | 200 |
| `POST /api/inventory/v1/incoming_inventory/unpost` | `InventoryV1IncomingInventoryUnpostWithResponse` | обязательно | `documentId`, `organizationId` | `includeIngredients` | 200 |
| `POST /api/inventory/v1/incoming_inventory/update` | `InventoryV1IncomingInventoryUpdateWithResponse` | обязательно | `date`, `documentId`, `items`, `itemsFirstStep`, `number`, `organizationId`, `store` | `accountShortage`, `accountSurplus`, `comment`, `conception`, `isAutomatic`, `isEditable` | 200 |
| `POST /api/inventory/v2/incoming_inventory/create` | `InventoryV2IncomingInventoryCreateWithResponse` | обязательно | `date`, `items`, `itemsFirstStep`, `organizationId`, `store` | `accountShortage`, `accountSurplus`, `comment`, `conception`, `documentId`, `isAutomatic`, `isEditable`, `number` | 201 |
| `POST /api/inventory/v2/incoming_inventory/delete` | `InventoryV2IncomingInventoryDeleteWithResponse` | обязательно | `documentId`, `organizationId` | `includeIngredients` | 200 |
| `POST /api/inventory/v2/incoming_inventory/get` | `InventoryV2IncomingInventoryGetWithResponse` | обязательно | `documentId`, `organizationId` | `includeIngredients` | 200 |
| `POST /api/inventory/v2/incoming_inventory/list` | `InventoryV2IncomingInventoryListWithResponse` | обязательно | `from`, `organizationId`, `to` | `includeIngredients`, `returnFullDetails`, `revision`, `storeIds` | 200 |
| `POST /api/inventory/v2/incoming_inventory/post` | `InventoryV2IncomingInventoryPostWithResponse` | обязательно | `documentId`, `organizationId` | `includeIngredients` | 200 |
| `POST /api/inventory/v2/incoming_inventory/restore` | `InventoryV2IncomingInventoryRestoreWithResponse` | обязательно | `documentId`, `organizationId` | `includeIngredients` | 200 |
| `POST /api/inventory/v2/incoming_inventory/unpost` | `InventoryV2IncomingInventoryUnpostWithResponse` | обязательно | `documentId`, `organizationId` | `includeIngredients` | 200 |
| `POST /api/inventory/v2/incoming_inventory/update` | `InventoryV2IncomingInventoryUpdateWithResponse` | обязательно | `date`, `documentId`, `items`, `itemsFirstStep`, `number`, `organizationId`, `store` | `accountShortage`, `accountSurplus`, `comment`, `conception`, `isAutomatic`, `isEditable` | 200 |

## Inventory.IncomingInvoices

| HTTP | Go | Тело | Обязательные поля | Необязательные поля | Успех |
| --- | --- | --- | --- | --- | --- |
| `POST /api/inventory/v1/incoming_invoice/cancel` | `InventoryV1IncomingInvoiceCancelWithResponse` | обязательно · deprecated | `documentId`, `organizationId` | `includeIngredients` | 200 |
| `POST /api/inventory/v1/incoming_invoice/create` | `InventoryV1IncomingInvoiceCreateWithResponse` | обязательно | `counteragent`, `date`, `items`, `organizationId` | `comment`, `conception`, `defaultStore`, `deliveryOnTime`, `documentId`, `dueDate`, `employeePassToAccount`, `incomingDate`, `incomingDocumentNumber`, `internalOutgoingInvoiceId`, `invoice`, `isAutomatic`, `isEditable`, `number`, `transportInvoiceNumber` | 201 |
| `POST /api/inventory/v1/incoming_invoice/get` | `InventoryV1IncomingInvoiceGetWithResponse` | обязательно | `documentId`, `organizationId` | `includeIngredients` | 200 |
| `POST /api/inventory/v1/incoming_invoice/list` | `InventoryV1IncomingInvoiceListWithResponse` | обязательно | `from`, `organizationId`, `to` | `includeIngredients`, `returnFullDetails`, `revision`, `storeIds` | 200 |
| `POST /api/inventory/v1/incoming_invoice/modify/add_payment` | `InventoryV1IncomingInvoiceModifyAddPaymentWithResponse` | обязательно | `accountId`, `amount`, `documentId`, `organizationId`, `paymentDate` | `cfoItemId` | 201 |
| `POST /api/inventory/v1/incoming_invoice/patch/set_payment_date` | `InventoryV1IncomingInvoicePatchSetPaymentDateWithResponse` | обязательно | `documentId`, `organizationId`, `paymentDate` | — | 200 |
| `POST /api/inventory/v1/incoming_invoice/post` | `InventoryV1IncomingInvoicePostWithResponse` | обязательно | `documentId`, `organizationId` | `includeIngredients` | 200 |
| `POST /api/inventory/v1/incoming_invoice/unpost` | `InventoryV1IncomingInvoiceUnpostWithResponse` | обязательно | `documentId`, `organizationId` | `includeIngredients` | 200 |
| `POST /api/inventory/v1/incoming_invoice/update` | `InventoryV1IncomingInvoiceUpdateWithResponse` | обязательно | `counteragent`, `date`, `items`, `organizationId` | `comment`, `conception`, `defaultStore`, `deliveryOnTime`, `documentId`, `dueDate`, `employeePassToAccount`, `incomingDate`, `incomingDocumentNumber`, `internalOutgoingInvoiceId`, `invoice`, `isAutomatic`, `isEditable`, `number`, `transportInvoiceNumber` | 200 |
| `POST /api/inventory/v2/incoming_invoice/create` | `InventoryV2IncomingInvoiceCreateWithResponse` | обязательно | `counteragent`, `date`, `items`, `organizationId` | `comment`, `conception`, `defaultStore`, `deliveryOnTime`, `documentId`, `dueDate`, `employeePassToAccount`, `incomingDate`, `incomingDocumentNumber`, `internalOutgoingInvoiceId`, `invoice`, `isAutomatic`, `isEditable`, `number`, `transportInvoiceNumber` | 201 |
| `POST /api/inventory/v2/incoming_invoice/delete` | `InventoryV2IncomingInvoiceDeleteWithResponse` | обязательно | `documentId`, `organizationId` | `includeIngredients` | 200 |
| `POST /api/inventory/v2/incoming_invoice/get` | `InventoryV2IncomingInvoiceGetWithResponse` | обязательно | `documentId`, `organizationId` | `includeIngredients` | 200 |
| `POST /api/inventory/v2/incoming_invoice/list` | `InventoryV2IncomingInvoiceListWithResponse` | обязательно | `from`, `organizationId`, `to` | `includeIngredients`, `returnFullDetails`, `revision`, `storeIds` | 200 |
| `POST /api/inventory/v2/incoming_invoice/modify/add_payment` | `InventoryV2IncomingInvoiceModifyAddPaymentWithResponse` | обязательно | `accountId`, `amount`, `documentId`, `organizationId`, `paymentDate` | `cfoItemId` | 201 |
| `POST /api/inventory/v2/incoming_invoice/patch/set_payment_date` | `InventoryV2IncomingInvoicePatchSetPaymentDateWithResponse` | обязательно | `documentId`, `organizationId`, `paymentDate` | — | 200 |
| `POST /api/inventory/v2/incoming_invoice/post` | `InventoryV2IncomingInvoicePostWithResponse` | обязательно | `documentId`, `organizationId` | `includeIngredients` | 200 |
| `POST /api/inventory/v2/incoming_invoice/restore` | `InventoryV2IncomingInvoiceRestoreWithResponse` | обязательно | `documentId`, `organizationId` | `includeIngredients` | 200 |
| `POST /api/inventory/v2/incoming_invoice/unpost` | `InventoryV2IncomingInvoiceUnpostWithResponse` | обязательно | `documentId`, `organizationId` | `includeIngredients` | 200 |
| `POST /api/inventory/v2/incoming_invoice/update` | `InventoryV2IncomingInvoiceUpdateWithResponse` | обязательно | `counteragent`, `date`, `items`, `organizationId` | `comment`, `conception`, `defaultStore`, `deliveryOnTime`, `documentId`, `dueDate`, `employeePassToAccount`, `incomingDate`, `incomingDocumentNumber`, `internalOutgoingInvoiceId`, `invoice`, `isAutomatic`, `isEditable`, `number`, `transportInvoiceNumber` | 200 |

## Inventory.IncomingReturnedInvoice

| HTTP | Go | Тело | Обязательные поля | Необязательные поля | Успех |
| --- | --- | --- | --- | --- | --- |
| `POST /api/inventory/v1/incoming_returned_invoice/cancel` | `InventoryV1IncomingReturnedInvoiceCancelWithResponse` | обязательно · deprecated | `documentId`, `organizationId` | `includeIngredients` | 200 |
| `POST /api/inventory/v1/incoming_returned_invoice/create` | `InventoryV1IncomingReturnedInvoiceCreateWithResponse` | обязательно | `counteragent`, `date`, `items`, `organizationId`, `processingMode` | `comment`, `conception`, `defaultStore`, `documentId`, `expenseAccount`, `isAutomatic`, `isEditable`, `number`, `outgoingInvoiceId`, `revenueAccount` | 201 |
| `POST /api/inventory/v1/incoming_returned_invoice/get` | `InventoryV1IncomingReturnedInvoiceGetWithResponse` | обязательно | `documentId`, `organizationId` | `includeIngredients` | 200 |
| `POST /api/inventory/v1/incoming_returned_invoice/list` | `InventoryV1IncomingReturnedInvoiceListWithResponse` | обязательно | `from`, `organizationId`, `to` | `includeIngredients`, `returnFullDetails`, `revision`, `storeIds` | 200 |
| `POST /api/inventory/v1/incoming_returned_invoice/post` | `InventoryV1IncomingReturnedInvoicePostWithResponse` | обязательно | `documentId`, `organizationId` | `includeIngredients` | 200 |
| `POST /api/inventory/v1/incoming_returned_invoice/unpost` | `InventoryV1IncomingReturnedInvoiceUnpostWithResponse` | обязательно | `documentId`, `organizationId` | `includeIngredients` | 200 |
| `POST /api/inventory/v1/incoming_returned_invoice/update` | `InventoryV1IncomingReturnedInvoiceUpdateWithResponse` | обязательно | `counteragent`, `date`, `documentId`, `items`, `number`, `organizationId`, `processingMode` | `comment`, `conception`, `defaultStore`, `expenseAccount`, `isAutomatic`, `isEditable`, `outgoingInvoiceId`, `revenueAccount` | 200 |
| `POST /api/inventory/v2/incoming_returned_invoice/create` | `InventoryV2IncomingReturnedInvoiceCreateWithResponse` | обязательно | `counteragent`, `date`, `items`, `organizationId`, `processingMode` | `comment`, `conception`, `defaultStore`, `documentId`, `expenseAccount`, `isAutomatic`, `isEditable`, `number`, `outgoingInvoiceId`, `revenueAccount` | 201 |
| `POST /api/inventory/v2/incoming_returned_invoice/delete` | `InventoryV2IncomingReturnedInvoiceDeleteWithResponse` | обязательно | `documentId`, `organizationId` | `includeIngredients` | 200 |
| `POST /api/inventory/v2/incoming_returned_invoice/get` | `InventoryV2IncomingReturnedInvoiceGetWithResponse` | обязательно | `documentId`, `organizationId` | `includeIngredients` | 200 |
| `POST /api/inventory/v2/incoming_returned_invoice/list` | `InventoryV2IncomingReturnedInvoiceListWithResponse` | обязательно | `from`, `organizationId`, `to` | `includeIngredients`, `returnFullDetails`, `revision`, `storeIds` | 200 |
| `POST /api/inventory/v2/incoming_returned_invoice/post` | `InventoryV2IncomingReturnedInvoicePostWithResponse` | обязательно | `documentId`, `organizationId` | `includeIngredients` | 200 |
| `POST /api/inventory/v2/incoming_returned_invoice/restore` | `InventoryV2IncomingReturnedInvoiceRestoreWithResponse` | обязательно | `documentId`, `organizationId` | `includeIngredients` | 200 |
| `POST /api/inventory/v2/incoming_returned_invoice/unpost` | `InventoryV2IncomingReturnedInvoiceUnpostWithResponse` | обязательно | `documentId`, `organizationId` | `includeIngredients` | 200 |
| `POST /api/inventory/v2/incoming_returned_invoice/update` | `InventoryV2IncomingReturnedInvoiceUpdateWithResponse` | обязательно | `counteragent`, `date`, `documentId`, `items`, `number`, `organizationId`, `processingMode` | `comment`, `conception`, `defaultStore`, `expenseAccount`, `isAutomatic`, `isEditable`, `outgoingInvoiceId`, `revenueAccount` | 200 |

## Inventory.IndependentPriceList

| HTTP | Go | Тело | Обязательные поля | Необязательные поля | Успех |
| --- | --- | --- | --- | --- | --- |
| `POST /api/inventory/v1/independent-price-list/create` | `InventoryV1IndependentPriceListCreateWithResponse` | обязательно | — | `dateFrom`, `dateTo`, `defaultDeviationAction`, `deleteWithSameDate`, `items`, `organizationId`, `saveWithErrors` | 200 |
| `POST /api/inventory/v1/independent-price-list/delete` | `InventoryV1IndependentPriceListDeleteWithResponse` | обязательно | — | `organizationId`, `priceListId` | 200 |
| `POST /api/inventory/v1/independent-price-list/list` | `InventoryV1IndependentPriceListListWithResponse` | обязательно | — | `date`, `limit`, `offset`, `organizationId` | 200 |
| `POST /api/inventory/v1/independent-price-list/update` | `InventoryV1IndependentPriceListUpdateWithResponse` | обязательно | — | `dateFrom`, `dateTo`, `defaultDeviationAction`, `items`, `organizationId`, `priceListId`, `saveWithErrors` | 200 |

## Inventory.InternalTransfer

| HTTP | Go | Тело | Обязательные поля | Необязательные поля | Успех |
| --- | --- | --- | --- | --- | --- |
| `POST /api/inventory/v1/internal_transfer/cancel` | `InventoryV1InternalTransferCancelWithResponse` | обязательно · deprecated | `documentId`, `organizationId` | `includeIngredients` | 200 |
| `POST /api/inventory/v1/internal_transfer/create` | `InventoryV1InternalTransferCreateWithResponse` | обязательно · deprecated | `date`, `items`, `organizationId`, `storeFrom`, `storeTo` | `comment`, `conception`, `documentId`, `isAutomatic`, `isEditable`, `number` | 201 |
| `POST /api/inventory/v1/internal_transfer/get` | `InventoryV1InternalTransferGetWithResponse` | обязательно · deprecated | `documentId`, `organizationId` | `includeIngredients` | 200 |
| `POST /api/inventory/v1/internal_transfer/list` | `InventoryV1InternalTransferListWithResponse` | обязательно · deprecated | `from`, `organizationId`, `to` | `includeIngredients`, `returnFullDetails`, `revision`, `storeIds` | 200 |
| `POST /api/inventory/v1/internal_transfer/post` | `InventoryV1InternalTransferPostWithResponse` | обязательно | `documentId`, `organizationId` | `includeIngredients` | 200 |
| `POST /api/inventory/v1/internal_transfer/unpost` | `InventoryV1InternalTransferUnpostWithResponse` | обязательно | `documentId`, `organizationId` | `includeIngredients` | 200 |
| `POST /api/inventory/v1/internal_transfer/update` | `InventoryV1InternalTransferUpdateWithResponse` | обязательно · deprecated | `date`, `documentId`, `items`, `number`, `organizationId`, `storeFrom`, `storeTo` | `comment`, `conception`, `isAutomatic`, `isEditable` | 200 |
| `POST /api/inventory/v2/internal_transfer/create` | `InventoryV2InternalTransferCreateWithResponse` | обязательно | `date`, `items`, `organizationId`, `storageFrom`, `storageTo` | `comment`, `conception`, `documentId`, `isAutomatic`, `isEditable`, `number` | 201 |
| `POST /api/inventory/v2/internal_transfer/delete` | `InventoryV2InternalTransferDeleteWithResponse` | обязательно | `documentId`, `organizationId` | `includeIngredients` | 200 |
| `POST /api/inventory/v2/internal_transfer/get` | `InventoryV2InternalTransferGetWithResponse` | обязательно | `documentId`, `organizationId` | `includeIngredients` | 200 |
| `POST /api/inventory/v2/internal_transfer/list` | `InventoryV2InternalTransferListWithResponse` | обязательно | `from`, `organizationId`, `to` | `includeIngredients`, `returnFullDetails`, `revision`, `storeIds` | 200 |
| `POST /api/inventory/v2/internal_transfer/restore` | `InventoryV2InternalTransferRestoreWithResponse` | обязательно | `documentId`, `organizationId` | `includeIngredients` | 200 |
| `POST /api/inventory/v2/internal_transfer/update` | `InventoryV2InternalTransferUpdateWithResponse` | обязательно | `date`, `documentId`, `items`, `number`, `organizationId`, `storageFrom`, `storageTo` | `comment`, `conception`, `isAutomatic`, `isEditable` | 200 |

## Inventory.Organizations

| HTTP | Go | Тело | Обязательные поля | Необязательные поля | Успех |
| --- | --- | --- | --- | --- | --- |
| `POST /api/inventory/v1/organizations/settings/list` | `InventoryV1OrganizationsSettingsListWithResponse` | обязательно | — | — | 200 |
| `POST /api/inventory/v1/organizations/tree` | `InventoryV1OrganizationsTreeWithResponse` | обязательно · deprecated | — | — | 200 |
| `POST /api/inventory/v1/stores/list` | `InventoryV1StoresListWithResponse` | обязательно · deprecated | — | `filters`, `limit`, `offset` | 200 |
| `POST /api/inventory/v2/organizations/tree` | `InventoryV2OrganizationsTreeWithResponse` | обязательно | — | — | 200 |

## Inventory.OutgoingInvoices

| HTTP | Go | Тело | Обязательные поля | Необязательные поля | Успех |
| --- | --- | --- | --- | --- | --- |
| `POST /api/inventory/v1/outgoing_invoice/cancel` | `InventoryV1OutgoingInvoiceCancelWithResponse` | обязательно · deprecated | `documentId`, `organizationId` | `includeIngredients` | 200 |
| `POST /api/inventory/v1/outgoing_invoice/create` | `InventoryV1OutgoingInvoiceCreateWithResponse` | обязательно | `counteragent`, `date`, `items`, `organizationId` | `comment`, `conception`, `defaultStore`, `documentId`, `dueDate`, `expenseAccount`, `internalIncomingInvoiceId`, `isAutomatic`, `isEditable`, `number`, `revenueAccount` | 201 |
| `POST /api/inventory/v1/outgoing_invoice/get` | `InventoryV1OutgoingInvoiceGetWithResponse` | обязательно | `documentId`, `organizationId` | `includeIngredients` | 200 |
| `POST /api/inventory/v1/outgoing_invoice/list` | `InventoryV1OutgoingInvoiceListWithResponse` | обязательно | `from`, `organizationId`, `to` | `includeIngredients`, `returnFullDetails`, `revision`, `storeIds` | 200 |
| `POST /api/inventory/v1/outgoing_invoice/modify/add_payment` | `InventoryV1OutgoingInvoiceModifyAddPaymentWithResponse` | обязательно | `accountId`, `amount`, `documentId`, `organizationId`, `paymentDate` | `cfoItemId` | 201 |
| `POST /api/inventory/v1/outgoing_invoice/patch/set_payment_date` | `InventoryV1OutgoingInvoicePatchSetPaymentDateWithResponse` | обязательно | `documentId`, `organizationId`, `paymentDate` | — | 200 |
| `POST /api/inventory/v1/outgoing_invoice/post` | `InventoryV1OutgoingInvoicePostWithResponse` | обязательно | `documentId`, `organizationId` | `includeIngredients` | 200 |
| `POST /api/inventory/v1/outgoing_invoice/unpost` | `InventoryV1OutgoingInvoiceUnpostWithResponse` | обязательно | `documentId`, `organizationId` | `includeIngredients` | 200 |
| `POST /api/inventory/v1/outgoing_invoice/update` | `InventoryV1OutgoingInvoiceUpdateWithResponse` | обязательно | `counteragent`, `date`, `items`, `organizationId` | `comment`, `conception`, `defaultStore`, `documentId`, `dueDate`, `expenseAccount`, `internalIncomingInvoiceId`, `isAutomatic`, `isEditable`, `number`, `revenueAccount` | 200 |
| `POST /api/inventory/v2/outgoing_invoice/create` | `InventoryV2OutgoingInvoiceCreateWithResponse` | обязательно | `counteragent`, `date`, `items`, `organizationId` | `comment`, `conception`, `defaultStore`, `documentId`, `dueDate`, `expenseAccount`, `internalIncomingInvoiceId`, `isAutomatic`, `isEditable`, `number`, `revenueAccount` | 201 |
| `POST /api/inventory/v2/outgoing_invoice/delete` | `InventoryV2OutgoingInvoiceDeleteWithResponse` | обязательно | `documentId`, `organizationId` | `includeIngredients` | 200 |
| `POST /api/inventory/v2/outgoing_invoice/get` | `InventoryV2OutgoingInvoiceGetWithResponse` | обязательно | `documentId`, `organizationId` | `includeIngredients` | 200 |
| `POST /api/inventory/v2/outgoing_invoice/list` | `InventoryV2OutgoingInvoiceListWithResponse` | обязательно | `from`, `organizationId`, `to` | `includeIngredients`, `returnFullDetails`, `revision`, `storeIds` | 200 |
| `POST /api/inventory/v2/outgoing_invoice/modify/add_payment` | `InventoryV2OutgoingInvoiceModifyAddPaymentWithResponse` | обязательно | `accountId`, `amount`, `documentId`, `organizationId`, `paymentDate` | `cfoItemId` | 201 |
| `POST /api/inventory/v2/outgoing_invoice/patch/set_payment_date` | `InventoryV2OutgoingInvoicePatchSetPaymentDateWithResponse` | обязательно | `documentId`, `organizationId`, `paymentDate` | — | 200 |
| `POST /api/inventory/v2/outgoing_invoice/post` | `InventoryV2OutgoingInvoicePostWithResponse` | обязательно | `documentId`, `organizationId` | `includeIngredients` | 200 |
| `POST /api/inventory/v2/outgoing_invoice/restore` | `InventoryV2OutgoingInvoiceRestoreWithResponse` | обязательно | `documentId`, `organizationId` | `includeIngredients` | 200 |
| `POST /api/inventory/v2/outgoing_invoice/unpost` | `InventoryV2OutgoingInvoiceUnpostWithResponse` | обязательно | `documentId`, `organizationId` | `includeIngredients` | 200 |
| `POST /api/inventory/v2/outgoing_invoice/update` | `InventoryV2OutgoingInvoiceUpdateWithResponse` | обязательно | `counteragent`, `date`, `items`, `organizationId` | `comment`, `conception`, `defaultStore`, `documentId`, `dueDate`, `expenseAccount`, `internalIncomingInvoiceId`, `isAutomatic`, `isEditable`, `number`, `revenueAccount` | 200 |

## Inventory.PriceList

| HTTP | Go | Тело | Обязательные поля | Необязательные поля | Успех |
| --- | --- | --- | --- | --- | --- |
| `POST /api/inventory/v1/price-list/list` | `InventoryV1PriceListListWithResponse` | обязательно | — | `includeNextPrices`, `knownDate`, `knownRevision`, `organizationId`, `productIds`, `returnFullDetails`, `scheduleIds`, `storeIds`, `targetDate` | 200 |

## Inventory.ProductionDocument

| HTTP | Go | Тело | Обязательные поля | Необязательные поля | Успех |
| --- | --- | --- | --- | --- | --- |
| `POST /api/inventory/v1/production_document/cancel` | `InventoryV1ProductionDocumentCancelWithResponse` | обязательно · deprecated | `documentId`, `organizationId` | `includeIngredients` | 200 |
| `POST /api/inventory/v1/production_document/create` | `InventoryV1ProductionDocumentCreateWithResponse` | обязательно · deprecated | `date`, `items`, `organizationId`, `storeFrom`, `storeTo` | `comment`, `conception`, `documentId`, `isAutomatic`, `isEditable`, `number` | 201 |
| `POST /api/inventory/v1/production_document/get` | `InventoryV1ProductionDocumentGetWithResponse` | обязательно · deprecated | `documentId`, `organizationId` | `includeIngredients` | 200 |
| `POST /api/inventory/v1/production_document/list` | `InventoryV1ProductionDocumentListWithResponse` | обязательно · deprecated | `from`, `organizationId`, `to` | `includeIngredients`, `returnFullDetails`, `revision`, `storeIds` | 200 |
| `POST /api/inventory/v1/production_document/post` | `InventoryV1ProductionDocumentPostWithResponse` | обязательно | `documentId`, `organizationId` | `includeIngredients` | 200 |
| `POST /api/inventory/v1/production_document/unpost` | `InventoryV1ProductionDocumentUnpostWithResponse` | обязательно | `documentId`, `organizationId` | `includeIngredients` | 200 |
| `POST /api/inventory/v1/production_document/update` | `InventoryV1ProductionDocumentUpdateWithResponse` | обязательно · deprecated | `date`, `documentId`, `items`, `number`, `organizationId`, `storeFrom`, `storeTo` | `comment`, `conception`, `isAutomatic`, `isEditable` | 200 |
| `POST /api/inventory/v2/production_document/create` | `InventoryV2ProductionDocumentCreateWithResponse` | обязательно | `date`, `items`, `organizationId`, `storageFrom`, `storageTo` | `comment`, `conception`, `documentId`, `isAutomatic`, `isEditable`, `number` | 201 |
| `POST /api/inventory/v2/production_document/delete` | `InventoryV2ProductionDocumentDeleteWithResponse` | обязательно | `documentId`, `organizationId` | `includeIngredients` | 200 |
| `POST /api/inventory/v2/production_document/get` | `InventoryV2ProductionDocumentGetWithResponse` | обязательно | `documentId`, `organizationId` | `includeIngredients` | 200 |
| `POST /api/inventory/v2/production_document/list` | `InventoryV2ProductionDocumentListWithResponse` | обязательно | `from`, `organizationId`, `to` | `includeIngredients`, `returnFullDetails`, `revision`, `storeIds` | 200 |
| `POST /api/inventory/v2/production_document/restore` | `InventoryV2ProductionDocumentRestoreWithResponse` | обязательно | `documentId`, `organizationId` | `includeIngredients` | 200 |
| `POST /api/inventory/v2/production_document/update` | `InventoryV2ProductionDocumentUpdateWithResponse` | обязательно | `date`, `documentId`, `items`, `number`, `organizationId`, `storageFrom`, `storageTo` | `comment`, `conception`, `isAutomatic`, `isEditable` | 200 |

## Inventory.ReturnedInvoice

| HTTP | Go | Тело | Обязательные поля | Необязательные поля | Успех |
| --- | --- | --- | --- | --- | --- |
| `POST /api/inventory/v1/returned_invoice/cancel` | `InventoryV1ReturnedInvoiceCancelWithResponse` | обязательно · deprecated | `documentId`, `organizationId` | `includeIngredients` | 200 |
| `POST /api/inventory/v1/returned_invoice/create` | `InventoryV1ReturnedInvoiceCreateWithResponse` | обязательно | `counteragent`, `date`, `items`, `organizationId` | `comment`, `conception`, `defaultStore`, `documentId`, `expenseAccount`, `incomingInvoiceId`, `number` | 201 |
| `POST /api/inventory/v1/returned_invoice/get` | `InventoryV1ReturnedInvoiceGetWithResponse` | обязательно | `documentId`, `organizationId` | `includeIngredients` | 200 |
| `POST /api/inventory/v1/returned_invoice/list` | `InventoryV1ReturnedInvoiceListWithResponse` | обязательно | `from`, `organizationId`, `to` | `includeIngredients`, `returnFullDetails`, `revision`, `storeIds` | 200 |
| `POST /api/inventory/v1/returned_invoice/post` | `InventoryV1ReturnedInvoicePostWithResponse` | обязательно | `documentId`, `organizationId` | `includeIngredients` | 200 |
| `POST /api/inventory/v1/returned_invoice/unpost` | `InventoryV1ReturnedInvoiceUnpostWithResponse` | обязательно | `documentId`, `organizationId` | `includeIngredients` | 200 |
| `POST /api/inventory/v1/returned_invoice/update` | `InventoryV1ReturnedInvoiceUpdateWithResponse` | обязательно | `counteragent`, `date`, `documentId`, `items`, `number`, `organizationId` | `comment`, `conception`, `defaultStore`, `expenseAccount`, `incomingInvoiceId` | 200 |
| `POST /api/inventory/v2/returned_invoice/create` | `InventoryV2ReturnedInvoiceCreateWithResponse` | обязательно | `counteragent`, `date`, `items`, `organizationId` | `comment`, `conception`, `defaultStore`, `documentId`, `expenseAccount`, `incomingInvoiceId`, `number` | 201 |
| `POST /api/inventory/v2/returned_invoice/delete` | `InventoryV2ReturnedInvoiceDeleteWithResponse` | обязательно | `documentId`, `organizationId` | `includeIngredients` | 200 |
| `POST /api/inventory/v2/returned_invoice/get` | `InventoryV2ReturnedInvoiceGetWithResponse` | обязательно | `documentId`, `organizationId` | `includeIngredients` | 200 |
| `POST /api/inventory/v2/returned_invoice/list` | `InventoryV2ReturnedInvoiceListWithResponse` | обязательно | `from`, `organizationId`, `to` | `includeIngredients`, `returnFullDetails`, `revision`, `storeIds` | 200 |
| `POST /api/inventory/v2/returned_invoice/post` | `InventoryV2ReturnedInvoicePostWithResponse` | обязательно | `documentId`, `organizationId` | `includeIngredients` | 200 |
| `POST /api/inventory/v2/returned_invoice/restore` | `InventoryV2ReturnedInvoiceRestoreWithResponse` | обязательно | `documentId`, `organizationId` | `includeIngredients` | 200 |
| `POST /api/inventory/v2/returned_invoice/unpost` | `InventoryV2ReturnedInvoiceUnpostWithResponse` | обязательно | `documentId`, `organizationId` | `includeIngredients` | 200 |
| `POST /api/inventory/v2/returned_invoice/update` | `InventoryV2ReturnedInvoiceUpdateWithResponse` | обязательно | `counteragent`, `date`, `documentId`, `items`, `number`, `organizationId` | `comment`, `conception`, `defaultStore`, `expenseAccount`, `incomingInvoiceId` | 200 |

## Inventory.SalesDocument

| HTTP | Go | Тело | Обязательные поля | Необязательные поля | Успех |
| --- | --- | --- | --- | --- | --- |
| `POST /api/inventory/v1/sales_document/cancel` | `InventoryV1SalesDocumentCancelWithResponse` | обязательно · deprecated | `documentId`, `organizationId` | `includeIngredients` | 200 |
| `POST /api/inventory/v1/sales_document/create` | `InventoryV1SalesDocumentCreateWithResponse` | обязательно | `date`, `items`, `organizationId` | `banquet`, `comment`, `conception`, `defaultStore`, `documentId`, `expenseAccount`, `isAutomatic`, `isEditable`, `number`, `revenueAccount` | 201 |
| `POST /api/inventory/v1/sales_document/get` | `InventoryV1SalesDocumentGetWithResponse` | обязательно | `documentId`, `organizationId` | `includeIngredients` | 200 |
| `POST /api/inventory/v1/sales_document/list` | `InventoryV1SalesDocumentListWithResponse` | обязательно | `from`, `organizationId`, `to` | `includeIngredients`, `returnFullDetails`, `revision`, `storeIds` | 200 |
| `POST /api/inventory/v1/sales_document/post` | `InventoryV1SalesDocumentPostWithResponse` | обязательно | `documentId`, `organizationId` | `includeIngredients` | 200 |
| `POST /api/inventory/v1/sales_document/unpost` | `InventoryV1SalesDocumentUnpostWithResponse` | обязательно | `documentId`, `organizationId` | `includeIngredients` | 200 |
| `POST /api/inventory/v1/sales_document/update` | `InventoryV1SalesDocumentUpdateWithResponse` | обязательно | `date`, `documentId`, `items`, `number`, `organizationId` | `banquet`, `comment`, `conception`, `defaultStore`, `expenseAccount`, `isAutomatic`, `isEditable`, `revenueAccount` | 200 |
| `POST /api/inventory/v2/sales_document/create` | `InventoryV2SalesDocumentCreateWithResponse` | обязательно | `date`, `items`, `organizationId` | `banquet`, `comment`, `conception`, `defaultStore`, `documentId`, `expenseAccount`, `isAutomatic`, `isEditable`, `number`, `revenueAccount` | 201 |
| `POST /api/inventory/v2/sales_document/delete` | `InventoryV2SalesDocumentDeleteWithResponse` | обязательно | `documentId`, `organizationId` | `includeIngredients` | 200 |
| `POST /api/inventory/v2/sales_document/get` | `InventoryV2SalesDocumentGetWithResponse` | обязательно | `documentId`, `organizationId` | `includeIngredients` | 200 |
| `POST /api/inventory/v2/sales_document/list` | `InventoryV2SalesDocumentListWithResponse` | обязательно | `from`, `organizationId`, `to` | `includeIngredients`, `returnFullDetails`, `revision`, `storeIds` | 200 |
| `POST /api/inventory/v2/sales_document/post` | `InventoryV2SalesDocumentPostWithResponse` | обязательно | `documentId`, `organizationId` | `includeIngredients` | 200 |
| `POST /api/inventory/v2/sales_document/restore` | `InventoryV2SalesDocumentRestoreWithResponse` | обязательно | `documentId`, `organizationId` | `includeIngredients` | 200 |
| `POST /api/inventory/v2/sales_document/unpost` | `InventoryV2SalesDocumentUnpostWithResponse` | обязательно | `documentId`, `organizationId` | `includeIngredients` | 200 |
| `POST /api/inventory/v2/sales_document/update` | `InventoryV2SalesDocumentUpdateWithResponse` | обязательно | `date`, `documentId`, `items`, `number`, `organizationId` | `banquet`, `comment`, `conception`, `defaultStore`, `expenseAccount`, `isAutomatic`, `isEditable`, `revenueAccount` | 200 |

## Inventory.StockBalance

| HTTP | Go | Тело | Обязательные поля | Необязательные поля | Успех |
| --- | --- | --- | --- | --- | --- |
| `POST /api/inventory/v1/stock_balance/list` | `InventoryV1StockBalanceListWithResponse` | обязательно | `balanceAt` | `limit`, `offset`, `organizationId`, `productGroupIds`, `productIds`, `shouldIncludeDetails`, `storeIds` | 200 |

## Inventory.StockOperations

| HTTP | Go | Тело | Обязательные поля | Необязательные поля | Успех |
| --- | --- | --- | --- | --- | --- |
| `POST /api/inventory/v1/stock-operations/calculate` | `InventoryV1StockOperationsCalculateWithResponse` | обязательно | `dateFrom`, `dateTo` | `limit`, `offset`, `operationTypes`, `organizationIds`, `productGroupIds`, `productIds`, `returnFullDetails`, `storeIds` | 200 |

## Inventory.Storages

| HTTP | Go | Тело | Обязательные поля | Необязательные поля | Успех |
| --- | --- | --- | --- | --- | --- |
| `POST /api/inventory/v2/storages/list` | `InventoryV2StoragesListWithResponse` | обязательно | — | `filters`, `limit`, `offset` | 200 |

## Inventory.TransformationDocument

| HTTP | Go | Тело | Обязательные поля | Необязательные поля | Успех |
| --- | --- | --- | --- | --- | --- |
| `POST /api/inventory/v1/transformation_document/cancel` | `InventoryV1TransformationDocumentCancelWithResponse` | обязательно · deprecated | `documentId`, `organizationId` | `includeIngredients` | 200 |
| `POST /api/inventory/v1/transformation_document/create` | `InventoryV1TransformationDocumentCreateWithResponse` | обязательно · deprecated | `amount`, `amountUnit`, `date`, `items`, `organizationId`, `product`, `storeFrom`, `storeTo` | `assemblyChartWriteoff`, `comment`, `conception`, `documentId`, `isAutomatic`, `isEditable`, `number` | 201 |
| `POST /api/inventory/v1/transformation_document/get` | `InventoryV1TransformationDocumentGetWithResponse` | обязательно · deprecated | `documentId`, `organizationId` | `includeIngredients` | 200 |
| `POST /api/inventory/v1/transformation_document/list` | `InventoryV1TransformationDocumentListWithResponse` | обязательно · deprecated | `from`, `organizationId`, `to` | `includeIngredients`, `returnFullDetails`, `revision`, `storeIds` | 200 |
| `POST /api/inventory/v1/transformation_document/post` | `InventoryV1TransformationDocumentPostWithResponse` | обязательно · deprecated | `documentId`, `organizationId` | `includeIngredients` | 200 |
| `POST /api/inventory/v1/transformation_document/unpost` | `InventoryV1TransformationDocumentUnpostWithResponse` | обязательно · deprecated | `documentId`, `organizationId` | `includeIngredients` | 200 |
| `POST /api/inventory/v1/transformation_document/update` | `InventoryV1TransformationDocumentUpdateWithResponse` | обязательно · deprecated | `amount`, `amountUnit`, `date`, `documentId`, `items`, `number`, `organizationId`, `product`, `storeFrom`, `storeTo` | `assemblyChartWriteoff`, `comment`, `conception`, `isAutomatic`, `isEditable` | 200 |
| `POST /api/inventory/v2/transformation_document/create` | `InventoryV2TransformationDocumentCreateWithResponse` | обязательно | `amount`, `amountUnit`, `date`, `items`, `organizationId`, `product`, `storageFrom`, `storageTo` | `assemblyChartWriteoff`, `comment`, `conception`, `documentId`, `isAutomatic`, `isEditable`, `number` | 201 |
| `POST /api/inventory/v2/transformation_document/delete` | `InventoryV2TransformationDocumentDeleteWithResponse` | обязательно | `documentId`, `organizationId` | `includeIngredients` | 200 |
| `POST /api/inventory/v2/transformation_document/get` | `InventoryV2TransformationDocumentGetWithResponse` | обязательно | `documentId`, `organizationId` | `includeIngredients` | 200 |
| `POST /api/inventory/v2/transformation_document/list` | `InventoryV2TransformationDocumentListWithResponse` | обязательно | `from`, `organizationId`, `to` | `includeIngredients`, `returnFullDetails`, `revision`, `storeIds` | 200 |
| `POST /api/inventory/v2/transformation_document/post` | `InventoryV2TransformationDocumentPostWithResponse` | обязательно | `documentId`, `organizationId` | `includeIngredients` | 200 |
| `POST /api/inventory/v2/transformation_document/restore` | `InventoryV2TransformationDocumentRestoreWithResponse` | обязательно | `documentId`, `organizationId` | `includeIngredients` | 200 |
| `POST /api/inventory/v2/transformation_document/unpost` | `InventoryV2TransformationDocumentUnpostWithResponse` | обязательно | `documentId`, `organizationId` | `includeIngredients` | 200 |
| `POST /api/inventory/v2/transformation_document/update` | `InventoryV2TransformationDocumentUpdateWithResponse` | обязательно | `amount`, `amountUnit`, `date`, `documentId`, `items`, `number`, `organizationId`, `product`, `storageFrom`, `storageTo` | `assemblyChartWriteoff`, `comment`, `conception`, `isAutomatic`, `isEditable` | 200 |

## Inventory.WriteoffDocument

| HTTP | Go | Тело | Обязательные поля | Необязательные поля | Успех |
| --- | --- | --- | --- | --- | --- |
| `POST /api/inventory/v1/writeoff_document/cancel` | `InventoryV1WriteoffDocumentCancelWithResponse` | обязательно · deprecated | `documentId`, `organizationId` | `includeIngredients` | 200 |
| `POST /api/inventory/v1/writeoff_document/create` | `InventoryV1WriteoffDocumentCreateWithResponse` | обязательно · deprecated | `date`, `expenseAccount`, `items`, `organizationId`, `storeFrom` | `comment`, `conception`, `documentId`, `isAutomatic`, `isEditable`, `number` | 201 |
| `POST /api/inventory/v1/writeoff_document/get` | `InventoryV1WriteoffDocumentGetWithResponse` | обязательно · deprecated | `documentId`, `organizationId` | `includeIngredients` | 200 |
| `POST /api/inventory/v1/writeoff_document/list` | `InventoryV1WriteoffDocumentListWithResponse` | обязательно · deprecated | `from`, `organizationId`, `to` | `includeIngredients`, `returnFullDetails`, `revision`, `storeIds` | 200 |
| `POST /api/inventory/v1/writeoff_document/post` | `InventoryV1WriteoffDocumentPostWithResponse` | обязательно | `documentId`, `organizationId` | `includeIngredients` | 200 |
| `POST /api/inventory/v1/writeoff_document/unpost` | `InventoryV1WriteoffDocumentUnpostWithResponse` | обязательно | `documentId`, `organizationId` | `includeIngredients` | 200 |
| `POST /api/inventory/v1/writeoff_document/update` | `InventoryV1WriteoffDocumentUpdateWithResponse` | обязательно · deprecated | `date`, `documentId`, `expenseAccount`, `items`, `number`, `organizationId`, `storeFrom` | `comment`, `conception`, `isAutomatic`, `isEditable` | 200 |
| `POST /api/inventory/v2/writeoff_document/create` | `InventoryV2WriteoffDocumentCreateWithResponse` | обязательно | `date`, `expenseAccount`, `items`, `organizationId`, `storageFrom` | `comment`, `conception`, `documentId`, `isAutomatic`, `isEditable`, `number` | 201 |
| `POST /api/inventory/v2/writeoff_document/delete` | `InventoryV2WriteoffDocumentDeleteWithResponse` | обязательно | `documentId`, `organizationId` | `includeIngredients` | 200 |
| `POST /api/inventory/v2/writeoff_document/get` | `InventoryV2WriteoffDocumentGetWithResponse` | обязательно | `documentId`, `organizationId` | `includeIngredients` | 200 |
| `POST /api/inventory/v2/writeoff_document/list` | `InventoryV2WriteoffDocumentListWithResponse` | обязательно | `from`, `organizationId`, `to` | `includeIngredients`, `returnFullDetails`, `revision`, `storeIds` | 200 |
| `POST /api/inventory/v2/writeoff_document/restore` | `InventoryV2WriteoffDocumentRestoreWithResponse` | обязательно | `documentId`, `organizationId` | `includeIngredients` | 200 |
| `POST /api/inventory/v2/writeoff_document/update` | `InventoryV2WriteoffDocumentUpdateWithResponse` | обязательно | `date`, `documentId`, `expenseAccount`, `items`, `number`, `organizationId`, `storageFrom` | `comment`, `conception`, `isAutomatic`, `isEditable` | 200 |

## Licenses

| HTTP | Go | Тело | Обязательные поля | Необязательные поля | Успех |
| --- | --- | --- | --- | --- | --- |
| `POST /api/licenses/v2/list` | `LicensesV2ListWithResponse` | необязательно | — | `organizationIds` | 200 |

## Marketing sources

| HTTP | Go | Тело | Обязательные поля | Необязательные поля | Успех |
| --- | --- | --- | --- | --- | --- |
| `POST /api/1/marketing_sources` | `V1MarketingSourcesWithResponse` | необязательно | `organizationIds` | — | 200 |

## Menu

| HTTP | Go | Тело | Обязательные поля | Необязательные поля | Успех |
| --- | --- | --- | --- | --- | --- |
| `POST /api/1/combo` | `V1ComboWithResponse` | необязательно | `organizationId` | `extraData` | 200 |
| `POST /api/1/combo/calculate` | `V1ComboCalculateWithResponse` | необязательно | `items`, `organizationId` | — | 200 |
| `POST /api/1/stop_lists` | `V1StopListsWithResponse` | необязательно | `organizationIds` | `returnSize`, `terminalGroupsIds` | 200 |
| `POST /api/1/stop_lists/add` | `V1StopListsAddWithResponse` | необязательно | `items`, `organizationId`, `terminalGroupId` | — | 200 |
| `POST /api/1/stop_lists/check` | `V1StopListsCheckWithResponse` | необязательно | `items`, `organizationId`, `terminalGroupId` | — | 200 |
| `POST /api/1/stop_lists/clear` | `V1StopListsClearWithResponse` | необязательно | `organizationId`, `terminalGroupId` | — | 200 |
| `POST /api/1/stop_lists/remove` | `V1StopListsRemoveWithResponse` | необязательно | `items`, `organizationId`, `terminalGroupId` | — | 200 |
| `POST /api/2/menu` | `V2MenuWithResponse` | — | — | — | 200 |
| `POST /api/2/menu/by_id` | `V2MenuByIdWithResponse` | необязательно · deprecated | `externalMenuId`, `organizationIds` | `asyncMode`, `language`, `priceCategoryId`, `startRevision`, `version` | 200 |
| `POST /api/menu/v3/by_id` | `MenuV3ByIdWithResponse` | необязательно | `externalMenuId`, `organizationId` | `priceCategoryId` | 200 |

## Messages

| HTTP | Go | Тело | Обязательные поля | Необязательные поля | Успех |
| --- | --- | --- | --- | --- | --- |
| `POST /api/1/loyalty/iiko/check_sms_sending_possibility` | `V1LoyaltyIikoCheckSmsSendingPossibilityWithResponse` | необязательно | `organizationId` | — | 200 |
| `POST /api/1/loyalty/iiko/check_sms_status` | `V1LoyaltyIikoCheckSmsStatusWithResponse` | необязательно | `organizationId`, `smsIds` | — | 200 |
| `POST /api/1/loyalty/iiko/message/send_email` | `V1LoyaltyIikoMessageSendEmailWithResponse` | необязательно | `body`, `organizationId`, `receiver`, `subject` | — | 200 |
| `POST /api/1/loyalty/iiko/message/send_sms` | `V1LoyaltyIikoMessageSendSmsWithResponse` | необязательно | `organizationId`, `phone`, `text` | — | 200 |

## Nomenclature.AssemblyChart

| HTTP | Go | Тело | Обязательные поля | Необязательные поля | Успех |
| --- | --- | --- | --- | --- | --- |
| `POST /api/nomenclature/v1/assembly-chart/create` | `NomenclatureV1AssemblyChartCreateWithResponse` | обязательно · deprecated | `dateTo` | `appearance`, `assembledQuantity`, `dateFrom`, `description`, `directWriteoffStoreSpecification`, `franchiseMasterId`, `franchiseOriginalId`, `franchiseUniqueId`, `id`, `items`, `organoleptic`, `outputComment`, `picture`, `productId`, `productSizeAssemblyStrategy`, `technologyDescription`, `versionCompatibility`, `writeoffStrategy` | 201 |
| `POST /api/nomenclature/v1/assembly-chart/delete` | `NomenclatureV1AssemblyChartDeleteWithResponse` | обязательно · deprecated | — | `id` | 200 |
| `POST /api/nomenclature/v1/assembly-chart/get` | `NomenclatureV1AssemblyChartGetWithResponse` | обязательно · deprecated | — | `id` | 200 |
| `POST /api/nomenclature/v1/assembly-chart/list` | `NomenclatureV1AssemblyChartListWithResponse` | обязательно · deprecated | `from`, `organizationId`, `to` | `includeIngredients`, `returnFullDetails`, `revision`, `storeIds` | 200 |
| `POST /api/nomenclature/v1/assembly-chart/update` | `NomenclatureV1AssemblyChartUpdateWithResponse` | обязательно · deprecated | `dateTo` | `appearance`, `assembledAmount`, `dateFrom`, `description`, `directWriteoffStoreSpecification`, `franchiseMasterId`, `franchiseOriginalId`, `franchiseUniqueId`, `id`, `items`, `organoleptic`, `outputComment`, `picture`, `product`, `productSizeAssemblyStrategy`, `technologyDescription`, `versionCompatibility`, `writeoffStrategy` | 200 |
| `POST /api/nomenclature/v2/assembly-chart/assembled` | `NomenclatureV2AssemblyChartAssembledWithResponse` | обязательно | — | `dateFrom`, `organizationId`, `productId` | 200 |
| `POST /api/nomenclature/v2/assembly-chart/create` | `NomenclatureV2AssemblyChartCreateWithResponse` | обязательно | `dateTo` | `appearance`, `assembledQuantity`, `dateFrom`, `description`, `directWriteoffStoreSpecification`, `franchiseMasterId`, `franchiseOriginalId`, `franchiseUniqueId`, `id`, `items`, `organoleptic`, `outputComment`, `picture`, `productId`, `productSizeAssemblyStrategy`, `technologyDescription`, `versionCompatibility`, `writeoffStrategy` | 201 |
| `POST /api/nomenclature/v2/assembly-chart/delete` | `NomenclatureV2AssemblyChartDeleteWithResponse` | обязательно | — | `id` | 200 |
| `POST /api/nomenclature/v2/assembly-chart/get` | `NomenclatureV2AssemblyChartGetWithResponse` | обязательно | — | `id` | 200 |
| `POST /api/nomenclature/v2/assembly-chart/list` | `NomenclatureV2AssemblyChartListWithResponse` | обязательно | — | `dateFrom`, `dateTo`, `includeDeletedProducts`, `includePreparedCharts`, `knownRevision`, `productId` | 200 |
| `POST /api/nomenclature/v2/assembly-chart/prepared` | `NomenclatureV2AssemblyChartPreparedWithResponse` | обязательно | — | `dateFrom`, `organizationId`, `productId` | 200 |
| `POST /api/nomenclature/v2/assembly-chart/tree` | `NomenclatureV2AssemblyChartTreeWithResponse` | обязательно | — | `dateFrom`, `organizationId`, `productId` | 200 |
| `POST /api/nomenclature/v2/assembly-chart/update` | `NomenclatureV2AssemblyChartUpdateWithResponse` | обязательно | `dateTo` | `appearance`, `assembledQuantity`, `dateFrom`, `description`, `directWriteoffStoreSpecification`, `franchiseMasterId`, `franchiseOriginalId`, `franchiseUniqueId`, `id`, `items`, `organoleptic`, `outputComment`, `picture`, `productId`, `productSizeAssemblyStrategy`, `technologyDescription`, `versionCompatibility`, `writeoffStrategy` | 200 |
| `POST /api/nomenclature/v3/assembly-chart/create` | `NomenclatureV3AssemblyChartCreateWithResponse` | обязательно | `dateTo` | `appearance`, `assembledQuantity`, `dateFrom`, `description`, `directWriteoffStoreSpecification`, `franchiseMasterId`, `franchiseOriginalId`, `franchiseUniqueId`, `id`, `items`, `organoleptic`, `outputComment`, `picture`, `productId`, `productSizeAssemblyStrategy`, `technologyDescription`, `versionCompatibility`, `writeoffStrategy` | 201 |
| `POST /api/nomenclature/v3/assembly-chart/delete` | `NomenclatureV3AssemblyChartDeleteWithResponse` | обязательно | — | `id` | 200 |
| `POST /api/nomenclature/v3/assembly-chart/get` | `NomenclatureV3AssemblyChartGetWithResponse` | обязательно | — | `id` | 200 |
| `POST /api/nomenclature/v3/assembly-chart/list` | `NomenclatureV3AssemblyChartListWithResponse` | обязательно | — | `dateFrom`, `dateTo`, `filters`, `includeDeletedProducts`, `includePreparedCharts`, `knownRevision`, `limit`, `offset` | 200 |
| `POST /api/nomenclature/v3/assembly-chart/resolve` | `NomenclatureV3AssemblyChartResolveWithResponse` | обязательно | — | `date`, `organizationId`, `productId`, `view` | 200 |
| `POST /api/nomenclature/v3/assembly-chart/update` | `NomenclatureV3AssemblyChartUpdateWithResponse` | обязательно | `dateTo` | `appearance`, `assembledQuantity`, `dateFrom`, `description`, `directWriteoffStoreSpecification`, `franchiseMasterId`, `franchiseOriginalId`, `franchiseUniqueId`, `id`, `items`, `organoleptic`, `outputComment`, `picture`, `productId`, `productSizeAssemblyStrategy`, `technologyDescription`, `versionCompatibility`, `writeoffStrategy` | 200 |

## Nomenclature.Directories

| HTTP | Go | Тело | Обязательные поля | Необязательные поля | Успех |
| --- | --- | --- | --- | --- | --- |
| `POST /api/nomenclature/v1/alcohol-class/list` | `NomenclatureV1AlcoholClassListWithResponse` | обязательно | — | `filters`, `limit`, `offset` | 200 |
| `POST /api/nomenclature/v1/allergen-group/list` | `NomenclatureV1AllergenGroupListWithResponse` | обязательно | — | `filters`, `limit`, `offset` | 200 |
| `POST /api/nomenclature/v1/amount-unit/list` | `NomenclatureV1AmountUnitListWithResponse` | обязательно | — | `filters`, `limit`, `offset` | 200 |
| `POST /api/nomenclature/v1/container/list` | `NomenclatureV1ContainerListWithResponse` | обязательно | — | `filters`, `limit`, `offset` | 200 |
| `POST /api/nomenclature/v1/custom-category/list` | `NomenclatureV1CustomCategoryListWithResponse` | обязательно | — | `filters`, `limit`, `offset` | 200 |
| `POST /api/nomenclature/v1/discount-type/list` | `NomenclatureV1DiscountTypeListWithResponse` | обязательно | — | `filters`, `limit`, `offset` | 200 |
| `POST /api/nomenclature/v1/menu/list` | `NomenclatureV1MenuListWithResponse` | обязательно | — | `filters`, `limit`, `offset` | 200 |
| `POST /api/nomenclature/v1/modifier-schema/list` | `NomenclatureV1ModifierSchemaListWithResponse` | обязательно | — | `filters`, `limit`, `offset` | 200 |
| `POST /api/nomenclature/v1/nutrition-component/list` | `NomenclatureV1NutritionComponentListWithResponse` | обязательно | — | `filters`, `limit`, `offset` | 200 |
| `POST /api/nomenclature/v1/outer_economic_activity_nomenclature_codes/get` | `NomenclatureV1OuterEconomicActivityNomenclatureCodesGetWithResponse` | обязательно | — | `id` | 200 |
| `POST /api/nomenclature/v1/outer_economic_activity_nomenclature_codes/list` | `NomenclatureV1OuterEconomicActivityNomenclatureCodesListWithResponse` | обязательно | — | `includeDeleted` | 200 |
| `POST /api/nomenclature/v1/pay-in-out-type/list` | `NomenclatureV1PayInOutTypeListWithResponse` | обязательно | — | `filters`, `limit`, `offset` | 200 |
| `POST /api/nomenclature/v1/place-type/list` | `NomenclatureV1PlaceTypeListWithResponse` | обязательно | — | `filters`, `limit`, `offset` | 200 |
| `POST /api/nomenclature/v1/producer/list` | `NomenclatureV1ProducerListWithResponse` | обязательно | — | `filters`, `limit`, `offset` | 200 |
| `POST /api/nomenclature/v1/product-size/list` | `NomenclatureV1ProductSizeListWithResponse` | обязательно | — | `filters`, `limit`, `offset` | 200 |
| `POST /api/nomenclature/v1/product-tag/list` | `NomenclatureV1ProductTagListWithResponse` | обязательно | — | `filters`, `limit`, `offset` | 200 |
| `POST /api/nomenclature/v1/schedule-type/list` | `NomenclatureV1ScheduleTypeListWithResponse` | обязательно | — | `filters`, `limit`, `offset` | 200 |

## Nomenclature.NomenclatureCategory

| HTTP | Go | Тело | Обязательные поля | Необязательные поля | Успех |
| --- | --- | --- | --- | --- | --- |
| `POST /api/nomenclature/v1/category/create` | `NomenclatureV1CategoryCreateWithResponse` | обязательно | — | `name` | 201 |
| `POST /api/nomenclature/v1/category/delete` | `NomenclatureV1CategoryDeleteWithResponse` | обязательно | — | `id` | 200 |
| `POST /api/nomenclature/v1/category/list` | `NomenclatureV1CategoryListWithResponse` | обязательно | — | `ids`, `includeDeleted`, `limit`, `offset` | 200 |
| `POST /api/nomenclature/v1/category/restore` | `NomenclatureV1CategoryRestoreWithResponse` | обязательно | — | `id` | 200 |
| `POST /api/nomenclature/v1/category/update` | `NomenclatureV1CategoryUpdateWithResponse` | обязательно | — | `id`, `name` | 200 |

## Nomenclature.NomenclatureGroup

| HTTP | Go | Тело | Обязательные поля | Необязательные поля | Успех |
| --- | --- | --- | --- | --- | --- |
| `POST /api/nomenclature/v1/group/create` | `NomenclatureV1GroupCreateWithResponse` | обязательно · deprecated | `code`, `name` | `accountingCategoryId`, `categoryId`, `color`, `customCategories`, `defaultCourse`, `defaultMaximumStoreBalanceLevel`, `defaultMinimumStoreBalanceLevel`, `description`, `fontColor`, `frontImageId`, `groupArticle`, `groupId`, `includeInReport`, `isFixedPrice`, `markupSettings`, `maximumStoreBalanceLevels`, `minimumStoreBalanceLevels`, `parentId`, `position`, `priceMarkupPercent`, `taxCategoryId`, `visibilityFilter` | 201 |
| `POST /api/nomenclature/v1/group/delete` | `NomenclatureV1GroupDeleteWithResponse` | обязательно · deprecated | `groupIds` | — | 200 |
| `POST /api/nomenclature/v1/group/list` | `NomenclatureV1GroupListWithResponse` | обязательно · deprecated | `filters`, `limit`, `offset` | — | 200 |
| `POST /api/nomenclature/v1/group/restore` | `NomenclatureV1GroupRestoreWithResponse` | обязательно · deprecated | `groupIds` | `recursively` | 200 |
| `POST /api/nomenclature/v1/group/update` | `NomenclatureV1GroupUpdateWithResponse` | обязательно · deprecated | `code`, `groupId`, `name` | `accountingCategoryId`, `categoryId`, `color`, `customCategories`, `defaultCourse`, `defaultMaximumStoreBalanceLevel`, `defaultMinimumStoreBalanceLevel`, `description`, `fontColor`, `frontImageId`, `groupArticle`, `includeInReport`, `isFixedPrice`, `markupSettings`, `maximumStoreBalanceLevels`, `minimumStoreBalanceLevels`, `parentId`, `priceMarkupPercent`, `taxCategoryId`, `visibilityFilter` | 200 |
| `POST /api/nomenclature/v2/group/create` | `NomenclatureV2GroupCreateWithResponse` | обязательно | `code`, `name` | `accountingCategoryId`, `categoryId`, `color`, `customCategories`, `defaultCourse`, `defaultMaximumStoreBalanceLevel`, `defaultMinimumStoreBalanceLevel`, `description`, `fontColor`, `frontImageId`, `groupArticle`, `groupId`, `includeInReport`, `isFixedPrice`, `markupSettings`, `maximumStoreBalanceLevels`, `minimumStoreBalanceLevels`, `parentId`, `position`, `priceMarkupPercent`, `taxCategoryId`, `visibilityFilter` | 201 |
| `POST /api/nomenclature/v2/group/delete` | `NomenclatureV2GroupDeleteWithResponse` | обязательно | `groupIds` | — | 200 |
| `POST /api/nomenclature/v2/group/list` | `NomenclatureV2GroupListWithResponse` | обязательно | `filters`, `limit`, `offset` | — | 200 |
| `POST /api/nomenclature/v2/group/restore` | `NomenclatureV2GroupRestoreWithResponse` | обязательно | `groupIds` | `recursively` | 200 |
| `POST /api/nomenclature/v2/group/update` | `NomenclatureV2GroupUpdateWithResponse` | обязательно | `code`, `groupId`, `name` | `accountingCategoryId`, `categoryId`, `color`, `customCategories`, `defaultCourse`, `defaultMaximumStoreBalanceLevel`, `defaultMinimumStoreBalanceLevel`, `description`, `fontColor`, `frontImageId`, `groupArticle`, `includeInReport`, `isFixedPrice`, `markupSettings`, `maximumStoreBalanceLevels`, `minimumStoreBalanceLevels`, `parentId`, `priceMarkupPercent`, `taxCategoryId`, `visibilityFilter` | 200 |

## Nomenclature.NomenclatureProduct

| HTTP | Go | Тело | Обязательные поля | Необязательные поля | Успех |
| --- | --- | --- | --- | --- | --- |
| `POST /api/nomenclature/v1/product/create` | `NomenclatureV1ProductCreateWithResponse` | обязательно · deprecated | `amountUnitId`, `code`, `name`, `type` | `accountingCategoryId`, `alcoholClass`, `allergenGroupIds`, `amountIndependentOfParentAmount`, `barcodes`, `canBuyFromCashdesk`, `canChangeAmountCookedDish`, `canSetOpenPrice`, `categoryId`, `chequePrintable`, `coldLossPercent`, `color`, `containers`, `cookWithMainDish`, `cookingTimeNormal`, `cookingTimePeak`, `cookingType`, `customCategories`, `defaultContainerId`, `defaultCourse`, `defaultIncludedInMenu`, `defaultMaximumStoreBalanceLevel`, `defaultMinimumStoreBalanceLevel`, `defaultSalePrice`, `description`, `descriptionEnglish`, `disabledProductSizeIds`, `egaisAlcCode`, `estimatedPurchasePrice`, `excludedSectionIds`, `expirationDate`, `fontColor`, `frontImageId`, `fullName`, `fullNameEnglish`, `gtin`, `hotLossPercent`, `images`, `invoiceSupplierId`, `isCalculateUnitWeight`, `isDishOfDay`, `isFixedPrice`, `isFlyerProgram`, `isNotInStoreMovement`, `isNutritionValueAutoCalculated`, `isPercentageOfAlcoholApplicable`, `isTimePayProduct`, `itemCategoryId`, `markupSettings`, `maximumStoreBalanceLevels`, `minimumStoreBalanceLevels`, `minimumTimePayProductDurationMinutes`, `modifierSchemaId`, `modifierSchemaRedefinitions`, `modifiers`, `nameEnglish`, `nameKitchen`, `nutritionValues`, `outerEconomicActivityNomenclatureCode`, `parentGroupId`, `percentageOfAlcohol`, `placeTypeId`, `position`, `prechequePrintable`, `priceMarkupPercent`, `printOnAdd`, `producerIds`, `productArticle`, `productId`, `productScaleId`, `productSizeFactors`, `productTagIds`, `productTypeForCooking`, `rateSchedule`, `relativeRateSchedule`, `sourceNature`, `taxCategoryId`, `timePayProductDurationStepMinutes`, `transferType`, `unitCapacity`, `unitWeight`, `useBalanceForInventory`, `useBalanceForSell`, `useDefaultCookingTime`, `useRangeForInvoices`, `uzFiscalCode` | 201 |
| `POST /api/nomenclature/v1/product/delete` | `NomenclatureV1ProductDeleteWithResponse` | обязательно · deprecated | `productIds` | — | 200 |
| `POST /api/nomenclature/v1/product/list` | `NomenclatureV1ProductListWithResponse` | обязательно · deprecated | — | `filters`, `limit`, `offset` | 200 |
| `POST /api/nomenclature/v1/product/restore` | `NomenclatureV1ProductRestoreWithResponse` | обязательно · deprecated | `productIds` | — | 200 |
| `POST /api/nomenclature/v1/product/update` | `NomenclatureV1ProductUpdateWithResponse` | обязательно · deprecated | `amountUnitId`, `code`, `name`, `productId`, `type` | `accountingCategoryId`, `alcoholClass`, `allergenGroupIds`, `amountIndependentOfParentAmount`, `barcodes`, `canBuyFromCashdesk`, `canChangeAmountCookedDish`, `canSetOpenPrice`, `categoryId`, `chequePrintable`, `coldLossPercent`, `color`, `containers`, `cookWithMainDish`, `cookingTimeNormal`, `cookingTimePeak`, `cookingType`, `customCategories`, `defaultContainerId`, `defaultCourse`, `defaultIncludedInMenu`, `defaultMaximumStoreBalanceLevel`, `defaultMinimumStoreBalanceLevel`, `defaultSalePrice`, `description`, `descriptionEnglish`, `disabledProductSizeIds`, `egaisAlcCode`, `estimatedPurchasePrice`, `excludedSectionIds`, `expirationDate`, `fontColor`, `frontImageId`, `fullName`, `fullNameEnglish`, `gtin`, `hotLossPercent`, `images`, `invoiceSupplierId`, `isCalculateUnitWeight`, `isDishOfDay`, `isFixedPrice`, `isFlyerProgram`, `isNotInStoreMovement`, `isNutritionValueAutoCalculated`, `isPercentageOfAlcoholApplicable`, `isTimePayProduct`, `itemCategoryId`, `markupSettings`, `maximumStoreBalanceLevels`, `minimumStoreBalanceLevels`, `minimumTimePayProductDurationMinutes`, `modifierSchemaId`, `modifierSchemaRedefinitions`, `modifiers`, `nameEnglish`, `nameKitchen`, `nutritionValues`, `outerEconomicActivityNomenclatureCode`, `parentGroupId`, `percentageOfAlcohol`, `placeTypeId`, `position`, `prechequePrintable`, `priceMarkupPercent`, `printOnAdd`, `producerIds`, `productArticle`, `productScaleId`, `productSizeFactors`, `productTagIds`, `productTypeForCooking`, `rateSchedule`, `relativeRateSchedule`, `sourceNature`, `taxCategoryId`, `timePayProductDurationStepMinutes`, `transferType`, `unitCapacity`, `unitWeight`, `useBalanceForInventory`, `useBalanceForSell`, `useDefaultCookingTime`, `useRangeForInvoices`, `uzFiscalCode` | 200 |
| `POST /api/nomenclature/v1/product/update_barcodes` | `NomenclatureV1ProductUpdateBarcodesWithResponse` | обязательно · deprecated | `barcodes`, `productId` | — | 200 |
| `POST /api/nomenclature/v2/product/create` | `NomenclatureV2ProductCreateWithResponse` | обязательно | `amountUnitId`, `code`, `name`, `type` | `accountingCategoryId`, `alcoholClass`, `allergenGroupIds`, `amountIndependentOfParentAmount`, `barcodes`, `canBuyFromCashdesk`, `canChangeAmountCookedDish`, `canSetOpenPrice`, `categoryId`, `chequePrintable`, `coldLossPercent`, `color`, `containers`, `cookWithMainDish`, `cookingTimeNormal`, `cookingTimePeak`, `cookingType`, `customCategories`, `defaultContainerId`, `defaultCourse`, `defaultIncludedInMenu`, `defaultMaximumStoreBalanceLevel`, `defaultMinimumStoreBalanceLevel`, `defaultSalePrice`, `description`, `descriptionEnglish`, `disabledProductSizeIds`, `egaisAlcCode`, `estimatedPurchasePrice`, `excludedSectionIds`, `expirationDate`, `fontColor`, `frontImageId`, `fullName`, `fullNameEnglish`, `gtin`, `hotLossPercent`, `images`, `invoiceSupplierId`, `isCalculateUnitWeight`, `isDishOfDay`, `isFixedPrice`, `isFlyerProgram`, `isNotInStoreMovement`, `isNutritionValueAutoCalculated`, `isPercentageOfAlcoholApplicable`, `isTimePayProduct`, `itemCategoryId`, `markupSettings`, `maximumStoreBalanceLevels`, `minimumStoreBalanceLevels`, `minimumTimePayProductDurationMinutes`, `modifierSchemaId`, `modifierSchemaRedefinitions`, `modifiers`, `nameEnglish`, `nameKitchen`, `nutritionValues`, `outerEconomicActivityNomenclatureCode`, `parentGroupId`, `percentageOfAlcohol`, `placeTypeId`, `position`, `prechequePrintable`, `priceMarkupPercent`, `printOnAdd`, `producerIds`, `productArticle`, `productId`, `productScaleId`, `productSizeFactors`, `productTagIds`, `productTypeForCooking`, `rateSchedule`, `relativeRateSchedule`, `sourceNature`, `taxCategoryId`, `timePayProductDurationStepMinutes`, `transferType`, `unitCapacity`, `unitWeight`, `useBalanceForInventory`, `useBalanceForSell`, `useDefaultCookingTime`, `useRangeForInvoices`, `uzFiscalCode` | 201 |
| `POST /api/nomenclature/v2/product/delete` | `NomenclatureV2ProductDeleteWithResponse` | обязательно | `productIds` | — | 200 |
| `POST /api/nomenclature/v2/product/list` | `NomenclatureV2ProductListWithResponse` | обязательно | — | `filters`, `limit`, `offset` | 200 |
| `POST /api/nomenclature/v2/product/restore` | `NomenclatureV2ProductRestoreWithResponse` | обязательно | `productIds` | — | 200 |
| `POST /api/nomenclature/v2/product/update` | `NomenclatureV2ProductUpdateWithResponse` | обязательно | `amountUnitId`, `code`, `name`, `productId`, `type` | `accountingCategoryId`, `alcoholClass`, `allergenGroupIds`, `amountIndependentOfParentAmount`, `barcodes`, `canBuyFromCashdesk`, `canChangeAmountCookedDish`, `canSetOpenPrice`, `categoryId`, `chequePrintable`, `coldLossPercent`, `color`, `containers`, `cookWithMainDish`, `cookingTimeNormal`, `cookingTimePeak`, `cookingType`, `customCategories`, `defaultContainerId`, `defaultCourse`, `defaultIncludedInMenu`, `defaultMaximumStoreBalanceLevel`, `defaultMinimumStoreBalanceLevel`, `defaultSalePrice`, `description`, `descriptionEnglish`, `disabledProductSizeIds`, `egaisAlcCode`, `estimatedPurchasePrice`, `excludedSectionIds`, `expirationDate`, `fontColor`, `frontImageId`, `fullName`, `fullNameEnglish`, `gtin`, `hotLossPercent`, `images`, `invoiceSupplierId`, `isCalculateUnitWeight`, `isDishOfDay`, `isFixedPrice`, `isFlyerProgram`, `isNotInStoreMovement`, `isNutritionValueAutoCalculated`, `isPercentageOfAlcoholApplicable`, `isTimePayProduct`, `itemCategoryId`, `markupSettings`, `maximumStoreBalanceLevels`, `minimumStoreBalanceLevels`, `minimumTimePayProductDurationMinutes`, `modifierSchemaId`, `modifierSchemaRedefinitions`, `modifiers`, `nameEnglish`, `nameKitchen`, `nutritionValues`, `outerEconomicActivityNomenclatureCode`, `parentGroupId`, `percentageOfAlcohol`, `placeTypeId`, `position`, `prechequePrintable`, `priceMarkupPercent`, `printOnAdd`, `producerIds`, `productArticle`, `productScaleId`, `productSizeFactors`, `productTagIds`, `productTypeForCooking`, `rateSchedule`, `relativeRateSchedule`, `sourceNature`, `taxCategoryId`, `timePayProductDurationStepMinutes`, `transferType`, `unitCapacity`, `unitWeight`, `useBalanceForInventory`, `useBalanceForSell`, `useDefaultCookingTime`, `useRangeForInvoices`, `uzFiscalCode` | 200 |
| `POST /api/nomenclature/v2/product/update_barcodes` | `NomenclatureV2ProductUpdateBarcodesWithResponse` | обязательно | `barcodes`, `productId` | — | 200 |

## Nomenclature.NomenclatureProductScale

| HTTP | Go | Тело | Обязательные поля | Необязательные поля | Успех |
| --- | --- | --- | --- | --- | --- |
| `POST /api/nomenclature/v1/product-scale/create` | `NomenclatureV1ProductScaleCreateWithResponse` | обязательно | — | `name`, `productSizes` | 200 |
| `POST /api/nomenclature/v1/product-scale/delete` | `NomenclatureV1ProductScaleDeleteWithResponse` | обязательно | — | `id` | 200 |
| `POST /api/nomenclature/v1/product-scale/get` | `NomenclatureV1ProductScaleGetWithResponse` | обязательно | — | `id` | 200 |
| `POST /api/nomenclature/v1/product-scale/list` | `NomenclatureV1ProductScaleListWithResponse` | обязательно | — | `filters`, `limit`, `offset` | 200 |
| `POST /api/nomenclature/v1/product-scale/update` | `NomenclatureV1ProductScaleUpdateWithResponse` | обязательно | — | `id`, `name`, `productSizes` | 200 |

## Notifications

| HTTP | Go | Тело | Обязательные поля | Необязательные поля | Успех |
| --- | --- | --- | --- | --- | --- |
| `POST /api/1/notifications/send` | `V1NotificationsSendWithResponse` | необязательно | `messageType`, `organizationId` | — | 200 |

## Operations

| HTTP | Go | Тело | Обязательные поля | Необязательные поля | Успех |
| --- | --- | --- | --- | --- | --- |
| `POST /api/1/commands/status` | `V1CommandsStatusWithResponse` | необязательно | `correlationId`, `organizationId` | — | 200 |

## Orders

| HTTP | Go | Тело | Обязательные поля | Необязательные поля | Успех |
| --- | --- | --- | --- | --- | --- |
| `POST /api/1/order/add_customer` | `V1OrderAddCustomerWithResponse` | необязательно | `customer`, `orderId`, `organizationId` | — | 200 |
| `POST /api/1/order/add_items` | `V1OrderAddItemsWithResponse` | необязательно | `items`, `orderId`, `organizationId` | `addOrderItemsSettings`, `combos` | 200 |
| `POST /api/1/order/add_payments` | `V1OrderAddPaymentsWithResponse` | необязательно | `orderId`, `organizationId`, `payments` | `tips` | 200 |
| `POST /api/1/order/by_id` | `V1OrderByIdWithResponse` | необязательно | `organizationIds` | `orderIds`, `posOrderIds`, `returnExternalDataKeys`, `sourceKeys` | 200 |
| `POST /api/1/order/by_table` | `V1OrderByTableWithResponse` | необязательно | `organizationIds`, `tableIds` | `dateFrom`, `dateTo`, `sourceKeys`, `statuses` | 200 |
| `POST /api/1/order/cancel` | `V1OrderCancelWithResponse` | необязательно | `orderId`, `organizationId` | `removalComment`, `removalTypeId`, `userIdForWriteoff` | 200 |
| `POST /api/1/order/change_external_data` | `V1OrderChangeExternalDataWithResponse` | необязательно | `externalData`, `orderId`, `organizationId` | — | 200 |
| `POST /api/1/order/change_payments` | `V1OrderChangePaymentsWithResponse` | необязательно | `orderId`, `organizationId`, `payments` | `tips` | 200 |
| `POST /api/1/order/close` | `V1OrderCloseWithResponse` | необязательно | `orderId`, `organizationId` | `chequeAdditionalInfo` | 200 |
| `POST /api/1/order/create` | `V1OrderCreateWithResponse` | необязательно | `organizationId`, `terminalGroupId` | `createOrderSettings`, `order` | 200 |
| `POST /api/1/order/init_by_posOrder` | `V1OrderInitByPosOrderWithResponse` | необязательно | `organizationId`, `posOrderIds`, `terminalGroupId` | — | 200 |
| `POST /api/1/order/init_by_table` | `V1OrderInitByTableWithResponse` | необязательно | `organizationId`, `tableIds`, `terminalGroupId` | — | 200 |

## Organizations

| HTTP | Go | Тело | Обязательные поля | Необязательные поля | Успех |
| --- | --- | --- | --- | --- | --- |
| `POST /api/1/organizations` | `V1OrganizationsWithResponse` | необязательно | — | `includeDisabled`, `organizationIds`, `returnAdditionalInfo`, `returnExternalData` | 200 |
| `POST /api/1/organizations/settings` | `V1OrganizationsSettingsWithResponse` | необязательно | — | `includeDisabled`, `organizationIds`, `parameters`, `returnExternalData` | 200 |

## Platform.Events

| HTTP | Go | Тело | Обязательные поля | Необязательные поля | Успех |
| --- | --- | --- | --- | --- | --- |
| `POST /api/platform/v1/events/list` | `PlatformV1EventsListWithResponse` | обязательно | — | `eventTypes`, `fromRevision`, `fromTime`, `organizationId`, `toTime` | 200 |
| `POST /api/platform/v1/events/metadata/list` | `PlatformV1EventsMetadataListWithResponse` | обязательно | — | — | 200 |

## PublicApiPurchasing.Order

| HTTP | Go | Тело | Обязательные поля | Необязательные поля | Успех |
| --- | --- | --- | --- | --- | --- |
| `POST /api/purchasing/v1/orders/create` | `PurchasingV1OrdersCreateWithResponse` | обязательно | — | `dueDate`, `plannedDeliveryDate`, `storeId`, `workflowId` | 200 |
| `POST /api/purchasing/v1/orders/get` | `PurchasingV1OrdersGetWithResponse` | обязательно | — | `id`, `store` | 200 |
| `POST /api/purchasing/v1/orders/list` | `PurchasingV1OrdersListWithResponse` | обязательно | — | `filters`, `limit`, `offset`, `store` | 200 |
| `POST /api/purchasing/v1/orders/products/add` | `PurchasingV1OrdersProductsAddWithResponse` | обязательно | — | `orderId`, `productIds` | 200 |
| `POST /api/purchasing/v1/orders/supplier/select` | `PurchasingV1OrdersSupplierSelectWithResponse` | обязательно | — | `orderId`, `supplierId` | 200 |
| `POST /api/purchasing/v1/orders/task_status` | `PurchasingV1OrdersTaskStatusWithResponse` | обязательно | — | `task_id` | 200 |
| `POST /api/purchasing/v1/orders/units/select` | `PurchasingV1OrdersUnitsSelectWithResponse` | обязательно | — | `orderId`, `units` | 200 |

## PublicApiPurchasing.Workflow

| HTTP | Go | Тело | Обязательные поля | Необязательные поля | Успех |
| --- | --- | --- | --- | --- | --- |
| `POST /api/purchasing/v1/workflows/activate` | `PurchasingV1WorkflowsActivateWithResponse` | обязательно | — | `id` | 200 |
| `POST /api/purchasing/v1/workflows/deactivate` | `PurchasingV1WorkflowsDeactivateWithResponse` | обязательно | — | `id` | 200 |
| `POST /api/purchasing/v1/workflows/get` | `PurchasingV1WorkflowsGetWithResponse` | обязательно | — | `id` | 200 |
| `POST /api/purchasing/v1/workflows/list` | `PurchasingV1WorkflowsListWithResponse` | обязательно | — | `limit`, `offset` | 200 |

## Report

| HTTP | Go | Тело | Обязательные поля | Необязательные поля | Успех |
| --- | --- | --- | --- | --- | --- |
| `POST /api/1/loyalty/iiko/customer/transactions/by_date` | `V1LoyaltyIikoCustomerTransactionsByDateWithResponse` | необязательно | `customerId`, `dateFrom`, `dateTo`, `organizationId`, `pageNumber`, `pageSize` | — | 200 |
| `POST /api/1/loyalty/iiko/customer/transactions/by_revision` | `V1LoyaltyIikoCustomerTransactionsByRevisionWithResponse` | необязательно | `customerId`, `organizationId`, `pageSize` | `lastTransactionId`, `revision` | 200 |

## Reporting.IncomePlan

| HTTP | Go | Тело | Обязательные поля | Необязательные поля | Успех |
| --- | --- | --- | --- | --- | --- |
| `POST /api/reporting/v1/income-plan/list` | `ReportingV1IncomePlanListWithResponse` | обязательно | `dateFrom`, `dateTo`, `organizationId` | — | 200 |

## Reporting.Olap

| HTTP | Go | Тело | Обязательные поля | Необязательные поля | Успех |
| --- | --- | --- | --- | --- | --- |
| `POST /api/reporting/v1/olap/columns/get` | `ReportingV1OlapColumnsGetWithResponse` | обязательно | `reportType` | — | 200 |
| `POST /api/reporting/v1/olap/get` | `ReportingV1OlapGetWithResponse` | обязательно | `aggregateFields`, `filters`, `reportType` | `buildSummary`, `groupByColFields`, `groupByRowFields` | 200 |
| `POST /api/reporting/v1/olap/presets/get` | `ReportingV1OlapPresetsGetWithResponse` | обязательно | `dateFrom`, `dateTo`, `presetId` | — | 200 |
| `POST /api/reporting/v1/olap/presets/list` | `ReportingV1OlapPresetsListWithResponse` | обязательно | — | — | 200 |

## Terminal groups

| HTTP | Go | Тело | Обязательные поля | Необязательные поля | Успех |
| --- | --- | --- | --- | --- | --- |
| `POST /api/1/terminal_groups` | `V1TerminalGroupsWithResponse` | необязательно | `organizationIds` | `includeDisabled`, `returnExternalData` | 200 |
| `POST /api/1/terminal_groups/awake` | `V1TerminalGroupsAwakeWithResponse` | необязательно | `organizationIds`, `terminalGroupIds` | — | 200 |
| `POST /api/1/terminal_groups/is_alive` | `V1TerminalGroupsIsAliveWithResponse` | необязательно | `terminalGroupIds` | `organizationId`, `organizationIds` | 200 |

## Terminals.CashRegisters

| HTTP | Go | Тело | Обязательные поля | Необязательные поля | Успех |
| --- | --- | --- | --- | --- | --- |
| `POST /api/terminals/v1/cash-registers/list` | `TerminalsV1CashRegistersListWithResponse` | обязательно | `organizationId` | `limit`, `offset`, `search`, `terminalGroupIds` | 200 |

## Terminals.Terminals

| HTTP | Go | Тело | Обязательные поля | Необязательные поля | Успех |
| --- | --- | --- | --- | --- | --- |
| `POST /api/terminals/v1/terminals/list` | `TerminalsV1TerminalsListWithResponse` | обязательно | `organizationId` | `includeAnonymous`, `search` | 200 |

## Webhooks

| HTTP | Go | Тело | Обязательные поля | Необязательные поля | Успех |
| --- | --- | --- | --- | --- | --- |
| `POST /api/1/webhooks/settings` | `V1WebhooksSettingsWithResponse` | необязательно | `organizationId` | — | 200 |
| `POST /api/1/webhooks/update_settings` | `V1WebhooksUpdateSettingsWithResponse` | необязательно | `organizationId`, `webHooksUri` | `authToken`, `webHooksFilter` | 200 |
