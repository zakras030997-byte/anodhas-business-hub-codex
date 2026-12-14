# Сценарии

[Все разделы](tools.md) · [Маршруты](workflows.md) · [Схемы](catalog.json)

При выборе из нескольких проектов или разрешённом создании добавляй `project_context`, если его требует схема. Контекст не передаётся в команды списка, выбора и создания проектов.

## scenario_list

**Смотреть список сценариев** · просмотр или расчёт · без записи

Список сохранённых сценариев.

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

## scenario_read

**Открывать сценарии** · просмотр или расчёт · без записи

Открыть сохранённый расчёт.

- `id` · string · обязательно

<details><summary>Схема параметров без выбора проекта</summary>

```json
{
  "additionalProperties": false,
  "properties": {
    "id": {
      "examples": [
        ""
      ],
      "type": "string"
    }
  },
  "required": [
    "id"
  ],
  "type": "object"
}
```

</details>

## scenario_save

**Сохранять сценарии** · подготовка · изменяет состояние

Сохранить расчёт отдельной записью.

- `body` · object · обязательно
- `request_id` · string · обязательно — Уникальный ключ команды. При повторе не менять.

<details><summary>Схема параметров без выбора проекта</summary>

```json
{
  "additionalProperties": false,
  "properties": {
    "body": {
      "properties": {
        "name": {
          "examples": [
            "Расчёт"
          ],
          "type": "string"
        }
      },
      "type": "object"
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
    "body",
    "request_id"
  ],
  "type": "object"
}
```

</details>
