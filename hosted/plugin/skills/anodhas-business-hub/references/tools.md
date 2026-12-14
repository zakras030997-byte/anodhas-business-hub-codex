# Каталог команд

Сначала получи права в `crm_agent_context`. Схемы без выбора и с выбором проекта доступны в [JSON](catalog.json) в полях `inputSchema` и `routedInputSchema`. Для текущего подключения используй `tools/list`. Условные поля и единицы уточняй в описании команды.

## [Начало работы](core.md)

- [`crm_agent_context`](core.md#crm_agent_context) — Инструкции и доступ
- [`crm_workspaces`](core.md#crm_workspaces) — Текущий проект
- [`system_status`](core.md#system_status) — Состояние подключения
- [`system_architecture`](core.md#system_architecture) — Сведения о системе
- [`crm_select_project`](core.md#crm_select_project) — Выбрать проект

## [Пульс кассы](cash.md)

- [`cash`](cash.md#cash) — Прогноз денег на 49 дней

## [План по счетам](cashplan.md)

- [`cash_plan_forecast`](cashplan.md#cash_plan_forecast) — Рассчитать план по счетам

## [Счета](accounts.md)

- [`crm_accounts_read`](accounts.md#crm_accounts_read) — Смотреть остатки, операции и долги
- [`crm_account_create`](accounts.md#crm_account_create) — Создавать счета
- [`reconcile_purchase_payment`](accounts.md#reconcile_purchase_payment) — Учитывать оплату закупки
- [`crm_account_movement`](accounts.md#crm_account_movement) — Вносить приход и расход

## [Калькулятор скидок](discount.md)

- [`discount`](discount.md#discount) — Рассчитать скидку
- [`read_discount_draft`](discount.md#read_discount_draft) — Открывать расчёты
- [`save_discount_draft`](discount.md#save_discount_draft) — Сохранять расчёты

## [Анализ скидок](advanced.md)

- [`compare_discount_scenarios`](advanced.md#compare_discount_scenarios) — Сравнить скидки
- [`discount_limit`](advanced.md#discount_limit) — Рассчитать предел скидки
- [`discount_required_volume`](advanced.md#discount_required_volume) — Рассчитать объём продаж
- [`discount_import`](advanced.md#discount_import) — Разобрать таблицу скидок
- [`discount_export`](advanced.md#discount_export) — Выгружать расчёт с себестоимостью

## [Цена и прибыль](price.md)

- [`price`](price.md#price) — Рассчитать прибыль
- [`compare_price_scenarios`](price.md#compare_price_scenarios) — Сравнивать цены
- [`read_price_scenario`](price.md#read_price_scenario) — Читать сценарии цен
- [`save_price_scenario`](price.md#save_price_scenario) — Сохранять сценарии цен

## [Поставщики](suppliers.md)

- [`crm_list_suppliers`](suppliers.md#crm_list_suppliers) — Смотреть всех поставщиков
- [`supplier`](suppliers.md#supplier) — Сравнивать поставщиков
- [`crm_add_supplier`](suppliers.md#crm_add_supplier) — Добавлять поставщиков

## [Закупки](purchase.md)

- [`compare_supplier_purchase`](purchase.md#compare_supplier_purchase) — Сравнивать предложения
- [`compare_purchase_split`](purchase.md#compare_purchase_split) — Сравнивать разделение заказа
- [`crm_purchase_offer`](purchase.md#crm_purchase_offer) — Готовить предложение
- [`crm_stock_reorder`](purchase.md#crm_stock_reorder) — Повторять закупку как предложение

## [Реестр закупок](catalog.md)

- [`refresh_purchase_card`](catalog.md#refresh_purchase_card) — Обновить сводку закупки
- [`crm_business_read`](catalog.md#crm_business_read) — Видеть заказы, стоимость и оплату
- [`crm_check_purchase_close`](catalog.md#crm_check_purchase_close) — Проверять цены, оплату и готовность к закрытию
- [`crm_request_correction`](catalog.md#crm_request_correction) — Запрашивать исправление
- [`crm_stock_order_stage`](catalog.md#crm_stock_order_stage) — Оформлять заказ
- [`crm_link_receipt_file`](catalog.md#crm_link_receipt_file) — Подтверждать сверку накладной
- [`crm_verify_invoice`](catalog.md#crm_verify_invoice) — Подтверждать сверку счёта
- [`crm_close_purchase`](catalog.md#crm_close_purchase) — Закрывать закупки

## [На проверку](documents.md)

- [`crm_document_drafts`](documents.md#crm_document_drafts) — Смотреть черновики с суммами
- [`storage_status`](documents.md#storage_status) — Проверять объём файлов
- [`crm_prepare_document`](documents.md#crm_prepare_document) — Прикреплять файлы к черновикам
- [`crm_purchase_documents`](documents.md#crm_purchase_documents) — Открывать и скачивать оригиналы

## [Заявки](orders.md)

- [`telegram_send_clarification`](orders.md#telegram_send_clarification) — Показать текст уточнения без отправки
- [`telegram`](orders.md#telegram) — Разобрать текст заявки
- [`telegram_order_workflow`](orders.md#telegram_order_workflow) — Подготовить заявку без отправки

## [Склад](warehouse.md)

- [`register_purchase_receipt`](warehouse.md#register_purchase_receipt) — Принять товар со сверкой оригинала
- [`crm_stock_read`](warehouse.md#crm_stock_read) — Смотреть остатки и поставки без цен
- [`crm_draft_stock_receipt`](warehouse.md#crm_draft_stock_receipt) — Проверять ожидаемое количество
- [`crm_stock_receive`](warehouse.md#crm_stock_receive) — Принимать товар
- [`crm_stock_issue`](warehouse.md#crm_stock_issue) — Выдавать товар
- [`crm_stock_return`](warehouse.md#crm_stock_return) — Возвращать товар
- [`pilot_read`](warehouse.md#pilot_read) — Смотреть учебную поставку
- [`pilot_receive`](warehouse.md#pilot_receive) — Проводить учебную приёмку

## [Логистика](logistics.md)

- [`route`](logistics.md#route) — Рассчитать маршрут
- [`optimize_delivery_plan`](logistics.md#optimize_delivery_plan) — Оптимизировать план доставки

## [Напоминания](reminders.md)

- [`reminder_list`](reminders.md#reminder_list) — Смотреть личные напоминания
- [`reminder_create`](reminders.md#reminder_create) — Создавать личные напоминания
- [`reminder_quiet_hours`](reminders.md#reminder_quiet_hours) — Настраивать свои тихие часы и часовой пояс
- [`reminder_reschedule`](reminders.md#reminder_reschedule) — Переносить личные напоминания
- [`reminder_cancel`](reminders.md#reminder_cancel) — Отменять личные напоминания
- [`reminder_pay`](reminders.md#reminder_pay) — Отмечать оплату в личном напоминании

## [Сценарии](scenarios.md)

- [`scenario_list`](scenarios.md#scenario_list) — Смотреть список сценариев
- [`scenario_read`](scenarios.md#scenario_read) — Открывать сценарии
- [`scenario_save`](scenarios.md#scenario_save) — Сохранять сценарии

## [Выгрузка](exports.md)

- [`export_visible`](exports.md#export_visible) — Выгружать доступные сводки

## [Владелец](owner.md)

- [`project_audit`](owner.md#project_audit) — Журнал операций
- [`crm_corrections`](owner.md#crm_corrections) — Просматривать запросы на исправление
- [`crm_decide_correction`](owner.md#crm_decide_correction) — Согласовывать исправления
- [`crm_create_training_project`](owner.md#crm_create_training_project) — Создать учебный проект
