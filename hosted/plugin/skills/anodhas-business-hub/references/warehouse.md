# Склад

[Все разделы](tools.md) · [Маршруты](workflows.md) · [Схемы](catalog.json)

При выборе из нескольких проектов или разрешённом создании добавляй `project_context`, если его требует схема. Контекст не передаётся в команды списка, выбора и создания проектов.

## register_purchase_receipt

**Принять товар со сверкой оригинала** · изменение учёта или состояния · изменяет состояние

Провести приёмку и сверку вместе. Только по прямому подтверждению факта и сверки оператором (confirmed=true). Оригинал должен содержать details.order, details.number и details.items с sku и quantity. При расхождении используйте отдельную crm_stock_receive по факту без отметки о сверке.

Нужны права на `crm_link_receipt_file`, `crm_purchase_documents`, `crm_stock_receive`.

- `number` · string · обязательно — Номер заказа, как в CRM.
- `document` · string · обязательно — Номер накладной, по которой получена эта партия.
- `items` · array · обязательно — Только фактические позиции этой партии. Один артикул встречается один раз.
- `version` · integer · обязательно — Актуальная версия заказа перед действием. Для приёмки доступна в pending команды crm_stock_read.
- `file_id` · string · обязательно
- `confirmed` · boolean · обязательно — true только при прямом подтверждении оператором факта приёмки и сверки с оригиналом.
- `request_id` · string · обязательно — Уникальный ключ команды. При повторе не менять.

<details><summary>Схема параметров без выбора проекта</summary>

```json
{
  "additionalProperties": false,
  "properties": {
    "confirmed": {
      "description": "true только при прямом подтверждении оператором факта приёмки и сверки с оригиналом.",
      "type": "boolean"
    },
    "document": {
      "description": "Номер накладной, по которой получена эта партия.",
      "examples": [
        "ТН-1"
      ],
      "type": "string"
    },
    "file_id": {
      "examples": [
        "00000000-0000-4000-8000-000000000001"
      ],
      "type": "string"
    },
    "items": {
      "description": "Только фактические позиции этой партии. Один артикул встречается один раз.",
      "items": {
        "additionalProperties": false,
        "properties": {
          "quantity": {
            "description": "Полученное количество в единицах заказа. Положительное число строкой, до трёх знаков после запятой.",
            "examples": [
              "10"
            ],
            "type": "string"
          },
          "sku": {
            "description": "Артикул из выбранного заказа.",
            "examples": [
              "LED"
            ],
            "minLength": 1,
            "type": "string"
          }
        },
        "required": [
          "sku",
          "quantity"
        ],
        "type": "object"
      },
      "maxItems": 200,
      "minItems": 1,
      "type": "array"
    },
    "number": {
      "description": "Номер заказа, как в CRM.",
      "examples": [
        "PO-001"
      ],
      "type": "string"
    },
    "request_id": {
      "description": "Уникальный ключ команды. При повторе не менять.",
      "maxLength": 100,
      "minLength": 8,
      "pattern": "^[a-zA-Z0-9._:-]{8,100}$",
      "type": "string"
    },
    "version": {
      "description": "Актуальная версия заказа перед действием. Для приёмки доступна в pending команды crm_stock_read.",
      "examples": [
        2
      ],
      "minimum": 1,
      "type": "integer"
    }
  },
  "required": [
    "number",
    "document",
    "items",
    "version",
    "file_id",
    "confirmed",
    "request_id"
  ],
  "type": "object"
}
```

</details>

## crm_stock_read

**Смотреть остатки и поставки без цен** · просмотр или расчёт · без записи

Текущий склад и незавершённые поставки без цен. В pending для ожидаемых позиций возвращаются номер заказа number, актуальная version, артикул sku и остаток к получению pending.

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

## crm_draft_stock_receipt

**Проверять ожидаемое количество** · просмотр или расчёт · без записи

Ожидаемые позиции по заказу без движения склада.

- `number` · string · обязательно

<details><summary>Схема параметров без выбора проекта</summary>

```json
{
  "additionalProperties": false,
  "properties": {
    "number": {
      "examples": [
        "PO-001"
      ],
      "type": "string"
    }
  },
  "required": [
    "number"
  ],
  "type": "object"
}
```

</details>

## crm_stock_receive

**Принимать товар** · изменение учёта или состояния · изменяет состояние

Только по прямому сообщению о фактической приёмке. Номер накладной и полученные количества.

- `number` · string · обязательно — Номер заказа, как в CRM.
- `document` · string · обязательно — Номер накладной, по которой получена эта партия.
- `items` · array · обязательно — Только фактические позиции этой партии. Один артикул встречается один раз.
- `version` · integer · обязательно — Актуальная версия заказа перед действием. Для приёмки доступна в pending команды crm_stock_read.
- `request_id` · string · обязательно — Уникальный ключ команды. При повторе не менять.

<details><summary>Схема параметров без выбора проекта</summary>

```json
{
  "additionalProperties": false,
  "properties": {
    "document": {
      "description": "Номер накладной, по которой получена эта партия.",
      "examples": [
        "ТН-1"
      ],
      "type": "string"
    },
    "items": {
      "description": "Только фактические позиции этой партии. Один артикул встречается один раз.",
      "items": {
        "additionalProperties": false,
        "properties": {
          "quantity": {
            "description": "Полученное количество в единицах заказа. Положительное число строкой, до трёх знаков после запятой.",
            "examples": [
              "10"
            ],
            "type": "string"
          },
          "sku": {
            "description": "Артикул из выбранного заказа.",
            "examples": [
              "LED"
            ],
            "minLength": 1,
            "type": "string"
          }
        },
        "required": [
          "sku",
          "quantity"
        ],
        "type": "object"
      },
      "maxItems": 200,
      "minItems": 1,
      "type": "array"
    },
    "number": {
      "description": "Номер заказа, как в CRM.",
      "examples": [
        "PO-001"
      ],
      "type": "string"
    },
    "request_id": {
      "description": "Уникальный ключ команды. При повторе не менять.",
      "maxLength": 100,
      "minLength": 8,
      "pattern": "^[a-zA-Z0-9._:-]{8,100}$",
      "type": "string"
    },
    "version": {
      "description": "Актуальная версия заказа перед действием. Для приёмки доступна в pending команды crm_stock_read.",
      "examples": [
        2
      ],
      "minimum": 1,
      "type": "integer"
    }
  },
  "required": [
    "number",
    "document",
    "items",
    "version",
    "request_id"
  ],
  "type": "object"
}
```

</details>

## crm_stock_issue

**Выдавать товар** · изменение учёта или состояния · изменяет состояние

Выдать со склада по уникальному номеру.

- `sku` · string · обязательно
- `quantity` · string · обязательно
- `reference` · string · обязательно
- `request_id` · string · обязательно — Уникальный ключ команды. При повторе не менять.

<details><summary>Схема параметров без выбора проекта</summary>

```json
{
  "additionalProperties": false,
  "properties": {
    "quantity": {
      "examples": [
        "3"
      ],
      "type": "string"
    },
    "reference": {
      "examples": [
        "В-1"
      ],
      "type": "string"
    },
    "request_id": {
      "description": "Уникальный ключ команды. При повторе не менять.",
      "maxLength": 100,
      "minLength": 8,
      "pattern": "^[a-zA-Z0-9._:-]{8,100}$",
      "type": "string"
    },
    "sku": {
      "examples": [
        "LED"
      ],
      "type": "string"
    }
  },
  "required": [
    "sku",
    "quantity",
    "reference",
    "request_id"
  ],
  "type": "object"
}
```

</details>

## crm_stock_return

**Возвращать товар** · изменение учёта или состояния · изменяет состояние

Вернуть на склад ранее выданное.

- `sku` · string · обязательно
- `quantity` · string · обязательно
- `reference` · string · обязательно
- `issue` · string · обязательно
- `request_id` · string · обязательно — Уникальный ключ команды. При повторе не менять.

<details><summary>Схема параметров без выбора проекта</summary>

```json
{
  "additionalProperties": false,
  "properties": {
    "issue": {
      "examples": [
        "В-1"
      ],
      "type": "string"
    },
    "quantity": {
      "examples": [
        "1"
      ],
      "type": "string"
    },
    "reference": {
      "examples": [
        "ВЗ-1"
      ],
      "type": "string"
    },
    "request_id": {
      "description": "Уникальный ключ команды. При повторе не менять.",
      "maxLength": 100,
      "minLength": 8,
      "pattern": "^[a-zA-Z0-9._:-]{8,100}$",
      "type": "string"
    },
    "sku": {
      "examples": [
        "LED"
      ],
      "type": "string"
    }
  },
  "required": [
    "sku",
    "quantity",
    "reference",
    "issue",
    "request_id"
  ],
  "type": "object"
}
```

</details>

## pilot_read

**Смотреть учебную поставку** · просмотр или расчёт · без записи

Контроль учебной поставки

Только учебный проект с контрольной поставкой.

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

## pilot_receive

**Проводить учебную приёмку** · изменение учёта или состояния · изменяет состояние

Провести фактическую учебную приёмку по прямому поручению сотрудника.

Только учебный проект с контрольной поставкой.

- `number` · string · обязательно
- `quantity` · integer · обязательно
- `version` · integer · обязательно
- `request_id` · string · обязательно — Уникальный ключ команды. При повторе не менять.

<details><summary>Схема параметров без выбора проекта</summary>

```json
{
  "additionalProperties": false,
  "properties": {
    "number": {
      "examples": [
        "PO-001"
      ],
      "type": "string"
    },
    "quantity": {
      "examples": [
        8
      ],
      "type": "integer"
    },
    "request_id": {
      "description": "Уникальный ключ команды. При повторе не менять.",
      "maxLength": 100,
      "minLength": 8,
      "pattern": "^[a-zA-Z0-9._:-]{8,100}$",
      "type": "string"
    },
    "version": {
      "examples": [
        3
      ],
      "type": "integer"
    }
  },
  "required": [
    "number",
    "quantity",
    "version",
    "request_id"
  ],
  "type": "object"
}
```

</details>
