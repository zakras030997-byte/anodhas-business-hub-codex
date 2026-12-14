# Напоминания

[Все разделы](tools.md) · [Маршруты](workflows.md) · [Схемы](catalog.json)

При выборе из нескольких проектов или разрешённом создании добавляй `project_context`, если его требует схема. Контекст не передаётся в команды списка, выбора и создания проектов.

## reminder_list

**Смотреть личные напоминания** · просмотр или расчёт · без записи

Личные напоминания, время local_now, зона zone и тихие часы Telegram. quiet_start включительно, quiet_end исключительно, равные часы отключают тишину. quiet_enabled — настройка, quiet_now — тишина сейчас, due_in_quiet_hours — срок в период тишины. В тишину обычная отправка откладывается. Если в ответе есть next_after, передайте его в after для продолжения списка.

- `after` · string · по условию — Для следующей страницы передайте next_after из предыдущего ответа этой команды в том же проекте.

<details><summary>Схема параметров без выбора проекта</summary>

```json
{
  "additionalProperties": false,
  "properties": {
    "after": {
      "description": "Для следующей страницы передайте next_after из предыдущего ответа этой команды в том же проекте.",
      "maxLength": 120,
      "minLength": 1,
      "type": "string"
    }
  },
  "required": [],
  "type": "object"
}
```

</details>

## reminder_create

**Создавать личные напоминания** · подготовка · изменяет состояние

Перед созданием проверьте местное время и тихие часы через reminder_list. Если срок попадает в тишину, предупредите о задержке. Не сдвигайте срок без поручения. Личное напоминание. Для payment передайте ровно одно поле — total_kopecks для личного платежа или order для остатка по закупке. Для task и delivery пропускайте оба. Деньги не списываются.

- `kind` · string · обязательно
- `title` · string · обязательно
- `due` · string · обязательно — Местное время в часовом поясе Telegram в CRM, ГГГГ-ММ-ДДTчч:мм.
- `days` · integer · обязательно — Повтор через N дней. 0 — один раз.
- `request_id` · string · обязательно — Уникальный ключ команды. При повторе не менять.
- `total_kopecks` · integer · по условию — Сумма в копейках, например 125050 для 1 250,50 ₽.
- `order` · string · по условию — Точный номер закупки.

<details><summary>Схема параметров без выбора проекта</summary>

```json
{
  "additionalProperties": false,
  "properties": {
    "days": {
      "description": "Повтор через N дней. 0 — один раз.",
      "maximum": 366,
      "minimum": 0,
      "type": "integer"
    },
    "due": {
      "description": "Местное время в часовом поясе Telegram в CRM, ГГГГ-ММ-ДДTчч:мм.",
      "type": "string"
    },
    "kind": {
      "enum": [
        "task",
        "delivery",
        "payment"
      ],
      "type": "string"
    },
    "order": {
      "description": "Точный номер закупки.",
      "maxLength": 120,
      "minLength": 1,
      "type": "string"
    },
    "request_id": {
      "description": "Уникальный ключ команды. При повторе не менять.",
      "maxLength": 100,
      "minLength": 8,
      "pattern": "^[a-zA-Z0-9._:-]{8,100}$",
      "type": "string"
    },
    "title": {
      "maxLength": 140,
      "minLength": 1,
      "type": "string"
    },
    "total_kopecks": {
      "description": "Сумма в копейках, например 125050 для 1 250,50 ₽.",
      "maximum": 100000000000000,
      "minimum": 1,
      "type": "integer"
    }
  },
  "required": [
    "kind",
    "title",
    "due",
    "days",
    "request_id"
  ],
  "type": "object"
}
```

</details>

## reminder_quiet_hours

**Настраивать свои тихие часы и часовой пояс** · подготовка · изменяет состояние

Настроить тихие часы только своего Telegram в текущем проекте по прямому поручению. Сначала reminder_list. Целые часы 0–23, начало включительно, конец исключительно. Равные часы отключают тишину и могут запустить отложенные отправки. Не меняйте часовой пояс без просьбы.

- `quiet_start` · integer · обязательно — Целый час в местном времени. Равные часы отключают тишину.
- `quiet_end` · integer · обязательно — Целый час в местном времени. Равные часы отключают тишину.
- `request_id` · string · обязательно — Уникальный ключ команды. При повторе не менять.
- `zone` · string · по условию — Зона IANA. Пропустите, чтобы сохранить текущую зону.

<details><summary>Схема параметров без выбора проекта</summary>

```json
{
  "additionalProperties": false,
  "properties": {
    "quiet_end": {
      "description": "Целый час в местном времени. Равные часы отключают тишину.",
      "maximum": 23,
      "minimum": 0,
      "type": "integer"
    },
    "quiet_start": {
      "description": "Целый час в местном времени. Равные часы отключают тишину.",
      "maximum": 23,
      "minimum": 0,
      "type": "integer"
    },
    "request_id": {
      "description": "Уникальный ключ команды. При повторе не менять.",
      "maxLength": 100,
      "minLength": 8,
      "pattern": "^[a-zA-Z0-9._:-]{8,100}$",
      "type": "string"
    },
    "zone": {
      "description": "Зона IANA. Пропустите, чтобы сохранить текущую зону.",
      "maxLength": 80,
      "minLength": 1,
      "type": "string"
    }
  },
  "required": [
    "quiet_start",
    "quiet_end",
    "request_id"
  ],
  "type": "object"
}
```

</details>

## reminder_reschedule

**Переносить личные напоминания** · подготовка · изменяет состояние

Перенести активное напоминание. Возьмите id, version, зону и тихие часы из reminder_list. Укажите местное время.

- `id` · string · обязательно — Идентификатор личного напоминания из reminder_list.
- `version` · integer · обязательно — Актуальная версия из reminder_list.
- `due` · string · обязательно
- `request_id` · string · обязательно — Уникальный ключ команды. При повторе не менять.

<details><summary>Схема параметров без выбора проекта</summary>

```json
{
  "additionalProperties": false,
  "properties": {
    "due": {
      "examples": [
        "2027-01-02T12:00"
      ],
      "type": "string"
    },
    "id": {
      "description": "Идентификатор личного напоминания из reminder_list.",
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
      "description": "Актуальная версия из reminder_list.",
      "minimum": 1,
      "type": "integer"
    }
  },
  "required": [
    "id",
    "version",
    "due",
    "request_id"
  ],
  "type": "object"
}
```

</details>

## reminder_cancel

**Отменять личные напоминания** · изменение учёта или состояния · изменяет состояние

Отменить активное личное напоминание по id и version из reminder_list. Для серии останавливает все будущие повторы.

- `id` · string · обязательно — Идентификатор личного напоминания из reminder_list.
- `version` · integer · обязательно — Актуальная версия из reminder_list.
- `request_id` · string · обязательно — Уникальный ключ команды. При повторе не менять.

<details><summary>Схема параметров без выбора проекта</summary>

```json
{
  "additionalProperties": false,
  "properties": {
    "id": {
      "description": "Идентификатор личного напоминания из reminder_list.",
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
      "description": "Актуальная версия из reminder_list.",
      "minimum": 1,
      "type": "integer"
    }
  },
  "required": [
    "id",
    "version",
    "request_id"
  ],
  "type": "object"
}
```

</details>

## reminder_pay

**Отмечать оплату в личном напоминании** · изменение учёта или состояния · изменяет состояние

Отметить уже оплаченную сумму по личному напоминанию. Укажите суммарно оплаченное за период в копейках, id и version из reminder_list. Не меняет счета или закупки, не переводит деньги.

- `id` · string · обязательно — Идентификатор личного напоминания из reminder_list.
- `version` · integer · обязательно — Актуальная версия из reminder_list.
- `paid_kopecks` · integer · обязательно — Сколько всего оплачено в копейках за период.
- `request_id` · string · обязательно — Уникальный ключ команды. При повторе не менять.

<details><summary>Схема параметров без выбора проекта</summary>

```json
{
  "additionalProperties": false,
  "properties": {
    "id": {
      "description": "Идентификатор личного напоминания из reminder_list.",
      "type": "string"
    },
    "paid_kopecks": {
      "description": "Сколько всего оплачено в копейках за период.",
      "minimum": 0,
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
      "description": "Актуальная версия из reminder_list.",
      "minimum": 1,
      "type": "integer"
    }
  },
  "required": [
    "id",
    "version",
    "paid_kopecks",
    "request_id"
  ],
  "type": "object"
}
```

</details>
