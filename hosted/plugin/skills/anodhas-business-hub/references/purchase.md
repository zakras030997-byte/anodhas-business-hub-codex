# Закупки

[Все разделы](tools.md) · [Маршруты](workflows.md) · [Схемы](catalog.json)

При выборе из нескольких проектов или разрешённом создании добавляй `project_context`, если его требует схема. Контекст не передаётся в команды списка, выбора и создания проектов.

## compare_supplier_purchase

**Сравнивать предложения** · просмотр или расчёт · без записи

Сопоставить предложения с одинаковыми артикулами и количествами с учётом доставки в копейках.

- `numbers` · array · обязательно

<details><summary>Схема параметров без выбора проекта</summary>

```json
{
  "additionalProperties": false,
  "properties": {
    "numbers": {
      "items": {
        "examples": [
          "PO-001"
        ],
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "numbers"
  ],
  "type": "object"
}
```

</details>

## compare_purchase_split

**Сравнивать разделение заказа** · просмотр или расчёт · без записи

Распределить позиции между поставщиками. Цены в рублях после скидок с налогами. Нулевой порог отключает бесплатную доставку. Один поставщик на артикул. Для автоподбора оставьте choices пустым списком.

- `comparison_date` · string · обязательно
- `deadline` · string · обязательно
- `max_advance_percent` · string · обязательно
- `items` · array · обязательно
- `offers` · array · обязательно
- `choices` · array · обязательно

<details><summary>Схема параметров без выбора проекта</summary>

```json
{
  "additionalProperties": false,
  "properties": {
    "choices": {
      "items": {
        "properties": {
          "sku": {
            "examples": [
              "CAB"
            ],
            "type": "string"
          },
          "supplier": {
            "examples": [
              "А"
            ],
            "type": "string"
          }
        },
        "type": "object"
      },
      "type": "array"
    },
    "comparison_date": {
      "examples": [
        "2026-12-12"
      ],
      "type": "string"
    },
    "deadline": {
      "examples": [
        "2026-12-19"
      ],
      "type": "string"
    },
    "items": {
      "items": {
        "properties": {
          "quantity": {
            "examples": [
              "100"
            ],
            "type": "string"
          },
          "sku": {
            "examples": [
              "CAB"
            ],
            "type": "string"
          },
          "unit": {
            "examples": [
              "м"
            ],
            "type": "string"
          }
        },
        "type": "object"
      },
      "type": "array"
    },
    "max_advance_percent": {
      "examples": [
        "50"
      ],
      "type": "string"
    },
    "offers": {
      "items": {
        "properties": {
          "advance_percent": {
            "examples": [
              "50"
            ],
            "type": "string"
          },
          "delivery_date": {
            "examples": [
              "2026-12-15"
            ],
            "type": "string"
          },
          "fees_rub": {
            "examples": [
              "0"
            ],
            "type": "string"
          },
          "free_shipping_above_rub": {
            "examples": [
              "0"
            ],
            "type": "string"
          },
          "freight_rub": {
            "examples": [
              "3000"
            ],
            "type": "string"
          },
          "lines": {
            "items": {
              "properties": {
                "available": {
                  "examples": [
                    "100"
                  ],
                  "type": "string"
                },
                "sku": {
                  "examples": [
                    "CAB"
                  ],
                  "type": "string"
                },
                "unit": {
                  "examples": [
                    "м"
                  ],
                  "type": "string"
                },
                "unit_price_rub": {
                  "examples": [
                    "500"
                  ],
                  "type": "string"
                }
              },
              "type": "object"
            },
            "type": "array"
          },
          "supplier": {
            "examples": [
              "А"
            ],
            "type": "string"
          },
          "valid_until": {
            "examples": [
              "2027-01-11"
            ],
            "type": "string"
          }
        },
        "type": "object"
      },
      "type": "array"
    }
  },
  "required": [
    "comparison_date",
    "deadline",
    "max_advance_percent",
    "items",
    "offers",
    "choices"
  ],
  "type": "object"
}
```

</details>

## crm_purchase_offer

**Готовить предложение** · подготовка · изменяет состояние

Предложение поставщика в копейках, количество до тысячных.

- `number` · string · обязательно
- `supplier` · string · обязательно
- `items` · array · обязательно
- `freight_kopecks` · integer · обязательно
- `request_id` · string · обязательно — Уникальный ключ команды. При повторе не менять.

<details><summary>Схема параметров без выбора проекта</summary>

```json
{
  "additionalProperties": false,
  "properties": {
    "freight_kopecks": {
      "examples": [
        1000
      ],
      "type": "integer"
    },
    "items": {
      "items": {
        "properties": {
          "name": {
            "examples": [
              "Светильник"
            ],
            "type": "string"
          },
          "quantity": {
            "examples": [
              "10"
            ],
            "type": "string"
          },
          "sku": {
            "examples": [
              "LED"
            ],
            "type": "string"
          },
          "unit": {
            "examples": [
              "шт"
            ],
            "type": "string"
          },
          "unit_price_kopecks": {
            "examples": [
              65000
            ],
            "type": "integer"
          }
        },
        "type": "object"
      },
      "type": "array"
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
    "supplier": {
      "examples": [
        "S1"
      ],
      "type": "string"
    }
  },
  "required": [
    "number",
    "supplier",
    "items",
    "freight_kopecks",
    "request_id"
  ],
  "type": "object"
}
```

</details>

## crm_stock_reorder

**Повторять закупку как предложение** · подготовка · изменяет состояние

Повторить позиции прежней закупки как новое предложение по прежним ценам. Сверьте цену и доставку до оформления.

- `source` · string · обязательно
- `number` · string · обязательно
- `items` · array · обязательно
- `freight_kopecks` · integer · обязательно
- `request_id` · string · обязательно — Уникальный ключ команды. При повторе не менять.

<details><summary>Схема параметров без выбора проекта</summary>

```json
{
  "additionalProperties": false,
  "properties": {
    "freight_kopecks": {
      "examples": [
        0
      ],
      "type": "integer"
    },
    "items": {
      "items": {
        "properties": {
          "quantity": {
            "examples": [
              "5"
            ],
            "type": "string"
          },
          "sku": {
            "examples": [
              "LED"
            ],
            "type": "string"
          }
        },
        "type": "object"
      },
      "type": "array"
    },
    "number": {
      "examples": [
        "PO-002"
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
    "source": {
      "examples": [
        "PO-001"
      ],
      "type": "string"
    }
  },
  "required": [
    "source",
    "number",
    "items",
    "freight_kopecks",
    "request_id"
  ],
  "type": "object"
}
```

</details>
