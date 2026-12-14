# На проверку

[Все разделы](tools.md) · [Маршруты](workflows.md) · [Схемы](catalog.json)

При выборе из нескольких проектов или разрешённом создании добавляй `project_context`, если его требует схема. Контекст не передаётся в команды списка, выбора и создания проектов.

## crm_document_drafts

**Смотреть черновики с суммами** · просмотр или расчёт · без записи

Черновики загруженных документов.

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

## storage_status

**Проверять объём файлов** · просмотр или расчёт · без записи

Объём оригиналов. Владельцу при capacity=true покажет объём PostgreSQL, оценку размера ZIP, лимиты и состояние очереди. Не подтверждает наличие резервной копии.

- `capacity` · boolean · по условию — Оценить вместимость архива. Только для владельца.

<details><summary>Схема параметров без выбора проекта</summary>

```json
{
  "additionalProperties": false,
  "properties": {
    "capacity": {
      "description": "Оценить вместимость архива. Только для владельца.",
      "type": "boolean"
    }
  },
  "required": [],
  "type": "object"
}
```

</details>

## crm_prepare_document

**Прикреплять файлы к черновикам** · подготовка · изменяет состояние

Сохранить фото или PDF, details.order, details.number и при наличии позиции details.items (sku и quantity). Передайте файл через file или base64. Без оригинала остаётся черновик. Проверяйте file_status. Склад и касса не изменяются.

- `name` · string · по условию
- `base64` · string · по условию
- `details` · object · обязательно
- `request_id` · string · обязательно — Уникальный ключ команды. При повторе не менять.
- `file` · object · по условию

<details><summary>Схема параметров без выбора проекта</summary>

```json
{
  "additionalProperties": false,
  "properties": {
    "base64": {
      "examples": [
        ""
      ],
      "type": "string"
    },
    "details": {
      "properties": {
        "items": {
          "items": {
            "additionalProperties": false,
            "properties": {
              "quantity": {
                "type": "string"
              },
              "sku": {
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
          "examples": [
            "ТН-1"
          ],
          "type": "string"
        },
        "order": {
          "examples": [
            "PO-001"
          ],
          "type": "string"
        }
      },
      "type": "object"
    },
    "file": {
      "properties": {
        "download_url": {
          "type": "string"
        },
        "file_id": {
          "type": "string"
        },
        "file_name": {
          "type": "string"
        },
        "mime_type": {
          "type": "string"
        }
      },
      "required": [
        "download_url",
        "file_id"
      ],
      "type": "object"
    },
    "name": {
      "examples": [
        "invoice.jpg"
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
    "request_id",
    "details"
  ],
  "type": "object"
}
```

</details>

## crm_purchase_documents

**Открывать и скачивать оригиналы** · выгрузка данных · без записи

Оригиналы и реквизиты черновиков.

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
