# Заявки

[Все разделы](tools.md) · [Маршруты](workflows.md) · [Схемы](catalog.json)

При выборе из нескольких проектов или разрешённом создании добавляй `project_context`, если его требует схема. Контекст не передаётся в команды списка, выбора и создания проектов.

## telegram_send_clarification

**Показать текст уточнения без отправки** · просмотр или расчёт · без записи

Симуляция. Показать текст уточнения к заявке по snapshot и orderId. Никому не отправляет сообщение.

Нужны права на `telegram_order_workflow`.

- `snapshot` · string · обязательно
- `orderId` · string · обязательно

<details><summary>Схема параметров без выбора проекта</summary>

```json
{
  "additionalProperties": false,
  "properties": {
    "orderId": {
      "examples": [
        "D-1"
      ],
      "type": "string"
    },
    "snapshot": {
      "examples": [
        "{\"version\":1,\"orders\":[{\"id\":\"D-1\",\"key\":\"m1\",\"text\":\"Кабель\",\"confirmed\":false}]}"
      ],
      "type": "string"
    }
  },
  "required": [
    "snapshot",
    "orderId"
  ],
  "type": "object"
}
```

</details>

## telegram

**Разобрать текст заявки** · просмотр или расчёт · без записи

Разобрать заявку построчно. Товар — количество и единица, дата YYYY-MM-DD, «Самовывоз» либо «Адрес: ...». Без отправки.

- `arguments` · object · обязательно

<details><summary>Схема параметров без выбора проекта</summary>

```json
{
  "additionalProperties": false,
  "properties": {
    "arguments": {
      "properties": {
        "text": {
          "examples": [
            "Светильник — 8 шт\nКабель — 1.5 м\n2026-12-19\nСамовывоз"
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

## telegram_order_workflow

**Подготовить заявку без отправки** · подготовка · без записи

Локальная заявка. receive, edit, confirm, preview_clarification или summary. Передавайте snapshot из ответа. Без отправки и изменения CRM.

- `action` · string · обязательно
- `snapshot` · string · обязательно
- `text` · string · обязательно
- `messageKey` · string · обязательно
- `orderId` · string · обязательно

<details><summary>Схема параметров без выбора проекта</summary>

```json
{
  "additionalProperties": false,
  "properties": {
    "action": {
      "examples": [
        "receive"
      ],
      "type": "string"
    },
    "messageKey": {
      "examples": [
        "m1"
      ],
      "type": "string"
    },
    "orderId": {
      "examples": [
        ""
      ],
      "type": "string"
    },
    "snapshot": {
      "examples": [
        ""
      ],
      "type": "string"
    },
    "text": {
      "examples": [
        "Светильник — 8 шт\nКабель — 1.5 м\n2026-12-19\nСамовывоз"
      ],
      "type": "string"
    }
  },
  "required": [
    "action",
    "snapshot",
    "text",
    "messageKey",
    "orderId"
  ],
  "type": "object"
}
```

</details>
