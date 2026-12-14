# Реестр закупок

[Все разделы](tools.md) · [Маршруты](workflows.md) · [Схемы](catalog.json)

При выборе из нескольких проектов или разрешённом создании добавляй `project_context`, если его требует схема. Контекст не передаётся в команды списка, выбора и создания проектов.

## refresh_purchase_card

**Обновить сводку закупки** · просмотр или расчёт · без записи

Собрать свежую карточку закупки и текст для копирования. Без записи в Obsidian.

Нужны права на `crm_business_read`.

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

## crm_business_read

**Видеть заказы, стоимость и оплату** · просмотр или расчёт · без записи

Заказы проекта, статусы и версии.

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

## crm_check_purchase_close

**Проверять цены, оплату и готовность к закрытию** · просмотр или расчёт · без записи

Карточка, сверка и препятствия к закрытию.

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

## crm_request_correction

**Запрашивать исправление** · подготовка · изменяет состояние

Запросить отдельную поправку закрытой закупки. Плюс увеличивает остаток товара и сумму обязательства. Деньги не проводятся.

- `number` · string · обязательно
- `version` · integer · обязательно
- `reference` · string · обязательно
- `sku` · string · обязательно
- `stock_delta` · string · обязательно
- `amount_delta_kopecks` · integer · обязательно
- `reason` · string · обязательно
- `evidence` · string · обязательно
- `request_id` · string · обязательно — Уникальный ключ команды. При повторе не менять.

<details><summary>Схема параметров без выбора проекта</summary>

```json
{
  "additionalProperties": false,
  "properties": {
    "amount_delta_kopecks": {
      "examples": [
        -65000
      ],
      "type": "integer"
    },
    "evidence": {
      "examples": [
        "Акт 1"
      ],
      "type": "string"
    },
    "number": {
      "examples": [
        "PO-001"
      ],
      "type": "string"
    },
    "reason": {
      "examples": [
        "Выявлена недостача"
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
    },
    "sku": {
      "examples": [
        "LED"
      ],
      "type": "string"
    },
    "stock_delta": {
      "examples": [
        "-1"
      ],
      "type": "string"
    },
    "version": {
      "examples": [
        7
      ],
      "type": "integer"
    }
  },
  "required": [
    "number",
    "version",
    "reference",
    "sku",
    "stock_delta",
    "amount_delta_kopecks",
    "reason",
    "evidence",
    "request_id"
  ],
  "type": "object"
}
```

</details>

## crm_stock_order_stage

**Оформлять заказ** · изменение учёта или состояния · изменяет состояние

Перевести согласованное предложение в заказ.

- `number` · string · обязательно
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
    "request_id": {
      "description": "Уникальный ключ команды. При повторе не менять.",
      "maxLength": 100,
      "minLength": 8,
      "pattern": "^[a-zA-Z0-9._:-]{8,100}$",
      "type": "string"
    },
    "version": {
      "examples": [
        1
      ],
      "type": "integer"
    }
  },
  "required": [
    "number",
    "version",
    "request_id"
  ],
  "type": "object"
}
```

</details>

## crm_link_receipt_file

**Подтверждать сверку накладной** · изменение учёта или состояния · изменяет состояние

Зафиксировать ручную сверку накладной с партией по номеру и позициям. Возьмите file_id из crm_purchase_documents.

Дополнительно нужны разделы — На проверку.

- `number` · string · обязательно — Номер заказа, как в CRM.
- `document` · string · обязательно — Номер накладной, по которой получена эта партия.
- `items` · array · обязательно — Только фактические позиции этой партии. Один артикул встречается один раз.
- `version` · integer · обязательно — Актуальная версия заказа перед действием. Для приёмки доступна в pending команды crm_stock_read.
- `file_id` · string · обязательно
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
        3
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
    "request_id"
  ],
  "type": "object"
}
```

</details>

## crm_verify_invoice

**Подтверждать сверку счёта** · изменение учёта или состояния · изменяет состояние

Зафиксировать ручную сверку счёта с согласованным итогом заказа. Возьмите file_id из crm_purchase_documents.

Дополнительно нужны разделы — На проверку.

- `number` · string · обязательно
- `version` · integer · обязательно
- `document` · string · обязательно
- `amount_kopecks` · integer · обязательно
- `file_id` · string · обязательно
- `request_id` · string · обязательно — Уникальный ключ команды. При повторе не менять.

<details><summary>Схема параметров без выбора проекта</summary>

```json
{
  "additionalProperties": false,
  "properties": {
    "amount_kopecks": {
      "examples": [
        666000
      ],
      "type": "integer"
    },
    "document": {
      "examples": [
        "СЧ-1"
      ],
      "type": "string"
    },
    "file_id": {
      "examples": [
        "00000000-0000-4000-8000-000000000002"
      ],
      "type": "string"
    },
    "number": {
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
      "examples": [
        4
      ],
      "type": "integer"
    }
  },
  "required": [
    "number",
    "version",
    "document",
    "amount_kopecks",
    "file_id",
    "request_id"
  ],
  "type": "object"
}
```

</details>

## crm_close_purchase

**Закрывать закупки** · изменение учёта или состояния · изменяет состояние

Закрыть заказ после всех сверок.

- `number` · string · обязательно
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
    "request_id": {
      "description": "Уникальный ключ команды. При повторе не менять.",
      "maxLength": 100,
      "minLength": 8,
      "pattern": "^[a-zA-Z0-9._:-]{8,100}$",
      "type": "string"
    },
    "version": {
      "examples": [
        6
      ],
      "type": "integer"
    }
  },
  "required": [
    "number",
    "version",
    "request_id"
  ],
  "type": "object"
}
```

</details>
