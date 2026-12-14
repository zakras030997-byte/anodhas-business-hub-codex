# Начало работы

[Все разделы](tools.md) · [Маршруты](workflows.md) · [Схемы](catalog.json)

При выборе из нескольких проектов или разрешённом создании добавляй `project_context`, если его требует схема. Контекст не передаётся в команды списка, выбора и создания проектов.

## crm_agent_context

**Инструкции и доступ** · просмотр или расчёт · без записи

Быстрая навигация по разрешённым действиям и подсказки для выбранного проекта. Без task покажет все доступные маршруты. Для тихих часов используйте task=reminders.

- `task` · string · по условию — Ключ из routes, например reminders, finance или receiving. Без него — все доступные маршруты.
- `purchase_number` · string · по условию — Точный номер для чтения карточки, если разрешено.

<details><summary>Схема параметров без выбора проекта</summary>

```json
{
  "additionalProperties": false,
  "properties": {
    "purchase_number": {
      "description": "Точный номер для чтения карточки, если разрешено.",
      "maxLength": 120,
      "type": "string"
    },
    "task": {
      "description": "Ключ из routes, например reminders, finance или receiving. Без него — все доступные маршруты.",
      "type": "string"
    }
  },
  "required": [],
  "type": "object"
}
```

</details>

## crm_workspaces

**Текущий проект** · просмотр или расчёт · без записи

Разрешённые проекты подключения и их режимы.

Без параметров в режиме одного проекта.


<details><summary>Схема параметров без выбора проекта</summary>

```json
{
  "additionalProperties": false,
  "properties": {},
  "required": [],
  "type": "object"
}
```

</details>

## system_status

**Состояние подключения** · просмотр или расчёт · без записи

Состояние подключения к базе проекта.

Без параметров в режиме одного проекта.


<details><summary>Схема параметров без выбора проекта</summary>

```json
{
  "additionalProperties": false,
  "properties": {},
  "required": [],
  "type": "object"
}
```

</details>

## system_architecture

**Сведения о системе** · просмотр или расчёт · без записи

Сведения о серверной версии.

Без параметров в режиме одного проекта.


<details><summary>Схема параметров без выбора проекта</summary>

```json
{
  "additionalProperties": false,
  "properties": {},
  "required": [],
  "type": "object"
}
```

</details>

## crm_select_project

**Выбрать проект** · просмотр или расчёт · без записи

Выбрать проект для текущего диалога по id из crm_workspaces. Передавайте полученный project_context только в проектных вызовах этого чата, где его требует схема.

Только если crm_workspaces вернул selection_required.

- `project_id` · string · обязательно

<details><summary>Схема параметров без выбора проекта</summary>

```json
{
  "additionalProperties": false,
  "properties": {
    "project_id": {
      "examples": [
        ""
      ],
      "type": "string"
    }
  },
  "required": [
    "project_id"
  ],
  "type": "object"
}
```

</details>
