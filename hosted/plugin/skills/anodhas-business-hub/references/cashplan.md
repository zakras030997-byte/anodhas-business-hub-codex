# План по счетам

[Все разделы](tools.md) · [Маршруты](workflows.md) · [Схемы](catalog.json)

При выборе из нескольких проектов или разрешённом создании добавляй `project_context`, если его требует схема. Контекст не передаётся в команды списка, выбора и создания проектов.

## cash_plan_forecast

**Рассчитать план по счетам** · просмотр или расчёт · без записи

Прогноз на 49 дней после asOf. До 10 счетов одной валюты, разовые планы и факты. Без записи.

- `asOf` · string · обязательно
- `seed` · object · обязательно
- `facts` · array · обязательно

<details><summary>Схема параметров без выбора проекта</summary>

```json
{
  "additionalProperties": false,
  "properties": {
    "asOf": {
      "examples": [
        "2026-12-14"
      ],
      "type": "string"
    },
    "facts": {
      "items": {
        "properties": {
          "accountID": {
            "examples": [
              "bank"
            ],
            "type": "string"
          },
          "amount": {
            "examples": [
              "500"
            ],
            "type": "string"
          },
          "date": {
            "examples": [
              "2026-12-10"
            ],
            "type": "string"
          },
          "entryID": {
            "examples": [
              "order"
            ],
            "type": "string"
          },
          "externalID": {
            "examples": [
              "p1"
            ],
            "type": "string"
          },
          "kind": {
            "examples": [
              "expense"
            ],
            "type": "string"
          },
          "name": {
            "examples": [
              "Аванс"
            ],
            "type": "string"
          }
        },
        "type": "object"
      },
      "type": "array"
    },
    "seed": {
      "properties": {
        "accounts": {
          "items": {
            "properties": {
              "id": {
                "examples": [
                  "bank"
                ],
                "type": "string"
              },
              "name": {
                "examples": [
                  "Банк"
                ],
                "type": "string"
              },
              "opening": {
                "examples": [
                  "8000"
                ],
                "type": "string"
              }
            },
            "type": "object"
          },
          "type": "array"
        },
        "baselineDate": {
          "examples": [
            "2026-12-01"
          ],
          "type": "string"
        },
        "currency": {
          "examples": [
            "RUB"
          ],
          "type": "string"
        },
        "entries": {
          "items": {
            "properties": {
              "accountID": {
                "examples": [
                  "bank"
                ],
                "type": "string"
              },
              "amount": {
                "examples": [
                  "4000"
                ],
                "type": "string"
              },
              "date": {
                "examples": [
                  "2026-12-18"
                ],
                "type": "string"
              },
              "id": {
                "examples": [
                  "order"
                ],
                "type": "string"
              },
              "kind": {
                "examples": [
                  "expense"
                ],
                "type": "string"
              },
              "name": {
                "examples": [
                  "Материалы"
                ],
                "type": "string"
              },
              "targetAccountID": {
                "examples": [
                  "cash"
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
            "План"
          ],
          "type": "string"
        }
      },
      "type": "object"
    }
  },
  "required": [
    "asOf",
    "seed",
    "facts"
  ],
  "type": "object"
}
```

</details>
