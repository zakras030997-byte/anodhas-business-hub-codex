# Владелец

[Все разделы](tools.md) · [Маршруты](workflows.md) · [Схемы](catalog.json)

При выборе из нескольких проектов или разрешённом создании добавляй `project_context`, если его требует схема. Контекст не передаётся в команды списка, выбора и создания проектов.

## project_audit

**Журнал операций** · просмотр или расчёт · без записи

Журнал действий владельца и участников. Если в ответе есть next_after, передайте его в after для продолжения списка. С month возвращает сводку без удаления истории. Суммы движений без начального остатка в копейках, количества по артикулам в тысячных долях единицы.

- `after` · string · по условию — Для следующей страницы передайте next_after из предыдущего ответа этой команды в том же проекте.
- `month` · string · по условию — Месяц ГГГГ-ММ для сводки по Москве, без after.

<details><summary>Схема параметров без выбора проекта</summary>

```json
{
  "additionalProperties": false,
  "properties": {
    "after": {
      "description": "Для следующей страницы передайте next_after из предыдущего ответа этой команды в том же проекте.",
      "maxLength": 120,
      "minLength": 1,
      "type": "string"
    },
    "month": {
      "description": "Месяц ГГГГ-ММ для сводки по Москве, без after.",
      "pattern": "^[0-9]{4}-[0-9]{2}$",
      "type": "string"
    }
  },
  "required": [],
  "type": "object"
}
```

</details>

## crm_corrections

**Просматривать запросы на исправление** · просмотр или расчёт · без записи

Запросы корректировки и последствия для склада и обязательств.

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

## crm_decide_correction

**Согласовывать исправления** · изменение учёта или состояния · изменяет состояние

Одобрить, отклонить или вернуть на уточнение. При устаревании направить новую заявку.

- `reference` · string · обязательно
- `decision` · string · обязательно
- `request_id` · string · обязательно — Уникальный ключ команды. При повторе не менять.

<details><summary>Схема параметров без выбора проекта</summary>

```json
{
  "additionalProperties": false,
  "properties": {
    "decision": {
      "examples": [
        "approve"
      ],
      "type": "string"
    },
    "reference": {
      "examples": [
        "К-1"
      ],
      "type": "string"
    },
    "request_id": {
      "description": "Уникальный ключ команды. При повторе не менять.",
      "maxLength": 100,
      "minLength": 8,
      "pattern": "^[a-zA-Z0-9._:-]{8,100}$",
      "type": "string"
    }
  },
  "required": [
    "reference",
    "decision",
    "request_id"
  ],
  "type": "object"
}
```

</details>

## crm_create_training_project

**Создать учебный проект** · изменение учёта или состояния · изменяет состояние

Только по прямому поручению владельца создать пустой изолированный учебный проект. Затем выберите его через crm_select_project.

Только при явном разрешении владельца и can_create_training.

- `name` · string · обязательно
- `request_id` · string · обязательно — Уникальный ключ команды. При повторе не менять.

<details><summary>Схема параметров без выбора проекта</summary>

```json
{
  "additionalProperties": false,
  "properties": {
    "name": {
      "examples": [
        ""
      ],
      "type": "string"
    },
    "request_id": {
      "description": "Уникальный ключ команды. При повторе не менять.",
      "maxLength": 100,
      "minLength": 8,
      "pattern": "^[a-zA-Z0-9._:-]{8,100}$",
      "type": "string"
    }
  },
  "required": [
    "name",
    "request_id"
  ],
  "type": "object"
}
```

</details>
