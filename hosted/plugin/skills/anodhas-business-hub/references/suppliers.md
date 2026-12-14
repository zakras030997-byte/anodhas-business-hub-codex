# Поставщики

[Все разделы](tools.md) · [Маршруты](workflows.md) · [Схемы](catalog.json)

При выборе из нескольких проектов или разрешённом создании добавляй `project_context`, если его требует схема. Контекст не передаётся в команды списка, выбора и создания проектов.

## crm_list_suppliers

**Смотреть всех поставщиков** · просмотр или расчёт · без записи

Список поставщиков проекта.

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

## supplier

**Сравнивать поставщиков** · просмотр или расчёт · без записи

Сравнить два предложения по цене и сроку с учётом доставки в рублях.

- `arguments` · object · обязательно

<details><summary>Схема параметров без выбора проекта</summary>

```json
{
  "additionalProperties": false,
  "properties": {
    "arguments": {
      "properties": {
        "comparison_date": {
          "examples": [
            "2026-12-14"
          ],
          "type": "string"
        },
        "offers": {
          "items": {
            "properties": {
              "delivery_date": {
                "examples": [
                  "2026-12-20"
                ],
                "type": "string"
              },
              "delivery_rub": {
                "examples": [
                  "50"
                ],
                "type": "string"
              },
              "supplier": {
                "examples": [
                  "Поставщик А"
                ],
                "type": "string"
              },
              "unit_price_rub": {
                "examples": [
                  "100"
                ],
                "type": "string"
              }
            },
            "type": "object"
          },
          "type": "array"
        },
        "product": {
          "examples": [
            "Лампа"
          ],
          "type": "string"
        },
        "quantity": {
          "examples": [
            "2"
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

## crm_add_supplier

**Добавлять поставщиков** · изменение учёта или состояния · изменяет состояние

Добавить поставщика. Если контакт неизвестен, пропустите поле contact.

- `code` · string · обязательно
- `name` · string · обязательно
- `contact` · string · по условию
- `request_id` · string · обязательно — Уникальный ключ команды. При повторе не менять.

<details><summary>Схема параметров без выбора проекта</summary>

```json
{
  "additionalProperties": false,
  "properties": {
    "code": {
      "examples": [
        "S1"
      ],
      "type": "string"
    },
    "contact": {
      "examples": [
        "Отдел продаж"
      ],
      "type": "string"
    },
    "name": {
      "examples": [
        "Поставщик"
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
    "code",
    "name",
    "request_id"
  ],
  "type": "object"
}
```

</details>
