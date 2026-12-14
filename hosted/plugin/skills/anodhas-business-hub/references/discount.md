# Калькулятор скидок

[Все разделы](tools.md) · [Маршруты](workflows.md) · [Схемы](catalog.json)

При выборе из нескольких проектов или разрешённом создании добавляй `project_context`, если его требует схема. Контекст не передаётся в команды списка, выбора и создания проектов.

## discount

**Рассчитать скидку** · просмотр или расчёт · без записи

Скидка, себестоимость, комиссия и финансовый результат в рублях. Шаг количества quantity_step по умолчанию 1.

- `quantity_step` · string · по условию
- `unit_price` · string · обязательно
- `unit_cost` · string · обязательно
- `quantity` · string · обязательно
- `discount_percent` · string · обязательно
- `commission_percent` · string · по условию
- `fixed_expenses` · string · по условию

<details><summary>Схема параметров без выбора проекта</summary>

```json
{
  "additionalProperties": false,
  "properties": {
    "commission_percent": {
      "examples": [
        "3"
      ],
      "type": "string"
    },
    "discount_percent": {
      "examples": [
        "5"
      ],
      "type": "string"
    },
    "fixed_expenses": {
      "examples": [
        "10"
      ],
      "type": "string"
    },
    "quantity": {
      "examples": [
        "10"
      ],
      "type": "string"
    },
    "quantity_step": {
      "examples": [
        "1"
      ],
      "type": "string"
    },
    "unit_cost": {
      "examples": [
        "50"
      ],
      "type": "string"
    },
    "unit_price": {
      "examples": [
        "100"
      ],
      "type": "string"
    }
  },
  "required": [
    "quantity",
    "unit_price",
    "unit_cost",
    "discount_percent"
  ],
  "type": "object"
}
```

</details>

## read_discount_draft

**Открывать расчёты** · просмотр или расчёт · без записи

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

## save_discount_draft

**Сохранять расчёты** · подготовка · изменяет состояние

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
