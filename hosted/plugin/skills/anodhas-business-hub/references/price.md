# Цена и прибыль

[Все разделы](tools.md) · [Маршруты](workflows.md) · [Схемы](catalog.json)

При выборе из нескольких проектов или разрешённом создании добавляй `project_context`, если его требует схема. Контекст не передаётся в команды списка, выбора и создания проектов.

## price

**Рассчитать прибыль** · просмотр или расчёт · без записи

Месячный финансовый результат и точка безубыточности. Суммы в рублях.

- `arguments` · object · обязательно

<details><summary>Схема параметров без выбора проекта</summary>

```json
{
  "additionalProperties": false,
  "properties": {
    "arguments": {
      "properties": {
        "commission_percent": {
          "examples": [
            "3"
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
    "arguments"
  ],
  "type": "object"
}
```

</details>

## compare_price_scenarios

**Сравнивать цены** · просмотр или расчёт · без записи

Месячные варианты цены, затраты на единицу и за месяц в рублях.

- `scenarios` · array · обязательно

<details><summary>Схема параметров без выбора проекта</summary>

```json
{
  "additionalProperties": false,
  "properties": {
    "scenarios": {
      "items": {
        "properties": {
          "fee": {
            "examples": [
              "3"
            ],
            "type": "string"
          },
          "fixed_expenses": {
            "items": {
              "properties": {
                "amount": {
                  "examples": [
                    "1000"
                  ],
                  "type": "string"
                },
                "name": {
                  "examples": [
                    "Аренда"
                  ],
                  "type": "string"
                }
              },
              "type": "object"
            },
            "type": "array"
          },
          "name": {
            "examples": [
              "База"
            ],
            "type": "string"
          },
          "price": {
            "examples": [
              "500"
            ],
            "type": "string"
          },
          "quantity": {
            "examples": [
              "12"
            ],
            "type": "string"
          },
          "variable_expenses": {
            "items": {
              "properties": {
                "amount": {
                  "examples": [
                    "200"
                  ],
                  "type": "string"
                },
                "name": {
                  "examples": [
                    "Материал"
                  ],
                  "type": "string"
                }
              },
              "type": "object"
            },
            "type": "array"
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

## read_price_scenario

**Читать сценарии цен** · просмотр или расчёт · без записи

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

## save_price_scenario

**Сохранять сценарии цен** · подготовка · изменяет состояние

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
