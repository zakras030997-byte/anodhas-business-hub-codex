# Пульс кассы

[Все разделы](tools.md) · [Маршруты](workflows.md) · [Схемы](catalog.json)

При выборе из нескольких проектов или разрешённом создании добавляй `project_context`, если его требует схема. Контекст не передаётся в команды списка, выбора и создания проектов.

## cash

**Прогноз денег на 49 дней** · просмотр или расчёт · без записи

Прогноз рублёвого остатка на конец каждого из 49 дней. Суммы в рублях.

- `startDate` · string · обязательно
- `openingBalance` · string · обязательно
- `operations` · array · обязательно

<details><summary>Схема параметров без выбора проекта</summary>

```json
{
  "additionalProperties": false,
  "properties": {
    "openingBalance": {
      "examples": [
        "1000"
      ],
      "type": "string"
    },
    "operations": {
      "items": {
        "properties": {
          "amount": {
            "examples": [
              "200"
            ],
            "type": "string"
          },
          "date": {
            "examples": [
              "2026-12-15"
            ],
            "type": "string"
          },
          "kind": {
            "examples": [
              "expense"
            ],
            "type": "string"
          }
        },
        "type": "object"
      },
      "type": "array"
    },
    "startDate": {
      "examples": [
        "2026-12-14"
      ],
      "type": "string"
    }
  },
  "required": [
    "startDate",
    "openingBalance",
    "operations"
  ],
  "type": "object"
}
```

</details>
