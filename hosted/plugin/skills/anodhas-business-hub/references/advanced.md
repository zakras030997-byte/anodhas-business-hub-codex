# Анализ скидок

[Все разделы](tools.md) · [Маршруты](workflows.md) · [Схемы](catalog.json)

При выборе из нескольких проектов или разрешённом создании добавляй `project_context`, если его требует схема. Контекст не передаётся в команды списка, выбора и создания проектов.

## compare_discount_scenarios

**Сравнить скидки** · просмотр или расчёт · без записи

Сравнить до трёх вариантов одной продажи в рублях.

- `scenarios` · array · обязательно

<details><summary>Схема параметров без выбора проекта</summary>

```json
{
  "additionalProperties": false,
  "properties": {
    "scenarios": {
      "items": {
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
        "type": "object"
      },
      "type": "array"
    }
  },
  "required": [
    "scenarios"
  ],
  "type": "object"
}
```

</details>

## discount_limit

**Рассчитать предел скидки** · просмотр или расчёт · без записи

Максимальная скидка в процентах при заданной марже от выручки.

- `deal` · object · обязательно
- `target_margin` · string · обязательно

<details><summary>Схема параметров без выбора проекта</summary>

```json
{
  "additionalProperties": false,
  "properties": {
    "deal": {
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
      "type": "object"
    },
    "target_margin": {
      "examples": [
        "20"
      ],
      "type": "string"
    }
  },
  "required": [
    "deal",
    "target_margin"
  ],
  "type": "object"
}
```

</details>

## discount_required_volume

**Рассчитать объём продаж** · просмотр или расчёт · без записи

Минимальный объём продажи для сохранения результата после скидки. Сравнение двух вариантов discount.

- `baseline` · object · обязательно
- `proposal` · object · обязательно

<details><summary>Схема параметров без выбора проекта</summary>

```json
{
  "additionalProperties": false,
  "properties": {
    "baseline": {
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
      "type": "object"
    },
    "proposal": {
      "properties": {
        "commission_percent": {
          "examples": [
            "3"
          ],
          "type": "string"
        },
        "discount_percent": {
          "examples": [
            "10"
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
      "type": "object"
    }
  },
  "required": [
    "baseline",
    "proposal"
  ],
  "type": "object"
}
```

</details>

## discount_import

**Разобрать таблицу скидок** · просмотр или расчёт · без записи

Проверить и разобрать до 100 строк discount из JSON или CSV с разделителем ;. Без записи.

- `format` · string · обязательно
- `content` · string · обязательно

<details><summary>Схема параметров без выбора проекта</summary>

```json
{
  "additionalProperties": false,
  "properties": {
    "content": {
      "examples": [
        "unit_price;unit_cost;quantity;discount_percent;commission_percent;fixed_expenses;quantity_step\n100;50;10;5;3;10;1"
      ],
      "type": "string"
    },
    "format": {
      "examples": [
        "csv"
      ],
      "type": "string"
    }
  },
  "required": [
    "format",
    "content"
  ],
  "type": "object"
}
```

</details>

## discount_export

**Выгружать расчёт с себестоимостью** · выгрузка данных · без записи

Выгрузить проверенные входы discount как JSON или CSV. Включает внутреннюю себестоимость.

- `format` · string · обязательно
- `scenarios` · array · обязательно

<details><summary>Схема параметров без выбора проекта</summary>

```json
{
  "additionalProperties": false,
  "properties": {
    "format": {
      "examples": [
        "csv"
      ],
      "type": "string"
    },
    "scenarios": {
      "items": {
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
        "type": "object"
      },
      "type": "array"
    }
  },
  "required": [
    "format",
    "scenarios"
  ],
  "type": "object"
}
```

</details>
