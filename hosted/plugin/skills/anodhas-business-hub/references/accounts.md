# Счета

[Все разделы](tools.md) · [Маршруты](workflows.md) · [Схемы](catalog.json)

При выборе из нескольких проектов или разрешённом создании добавляй `project_context`, если его требует схема. Контекст не передаётся в команды списка, выбора и создания проектов.

## crm_accounts_read

**Смотреть остатки, операции и долги** · просмотр или расчёт · без записи

Счета, последние 100 операций и остатки к оплате. Если в ответе есть next_after, передайте его в after для продолжения списка. По счетам продолжается только история платежей.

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

## crm_account_create

**Создавать счета** · изменение учёта или состояния · изменяет состояние

Создать рублёвый счёт с начальным остатком.

- `account` · string · обязательно
- `opening_kopecks` · integer · обязательно
- `request_id` · string · обязательно — Уникальный ключ команды. При повторе не менять.

<details><summary>Схема параметров без выбора проекта</summary>

```json
{
  "additionalProperties": false,
  "properties": {
    "account": {
      "examples": [
        "Касса"
      ],
      "type": "string"
    },
    "opening_kopecks": {
      "examples": [
        1000000
      ],
      "type": "integer"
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
    "account",
    "opening_kopecks",
    "request_id"
  ],
  "type": "object"
}
```

</details>

## reconcile_purchase_payment

**Учитывать оплату закупки** · изменение учёта или состояния · изменяет состояние

Учесть состоявшуюся оплату поставщику по заказу и номеру платежа без банковского перевода.

- `number` · string · обязательно
- `version` · integer · обязательно
- `account` · string · обязательно
- `amount_kopecks` · integer · обязательно
- `reference` · string · обязательно
- `request_id` · string · обязательно — Уникальный ключ команды. При повторе не менять.

<details><summary>Схема параметров без выбора проекта</summary>

```json
{
  "additionalProperties": false,
  "properties": {
    "account": {
      "examples": [
        "Касса"
      ],
      "type": "string"
    },
    "amount_kopecks": {
      "examples": [
        666000
      ],
      "type": "integer"
    },
    "number": {
      "examples": [
        "PO-001"
      ],
      "type": "string"
    },
    "reference": {
      "examples": [
        "П-1"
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
        5
      ],
      "type": "integer"
    }
  },
  "required": [
    "number",
    "version",
    "account",
    "amount_kopecks",
    "reference",
    "request_id"
  ],
  "type": "object"
}
```

</details>

## crm_account_movement

**Вносить приход и расход** · изменение учёта или состояния · изменяет состояние

Учесть состоявшийся приход или расход вне закупок.

- `account` · string · обязательно
- `amount_kopecks` · integer · обязательно
- `kind` · string · обязательно
- `reference` · string · обязательно
- `request_id` · string · обязательно — Уникальный ключ команды. При повторе не менять.

<details><summary>Схема параметров без выбора проекта</summary>

```json
{
  "additionalProperties": false,
  "properties": {
    "account": {
      "examples": [
        "Касса"
      ],
      "type": "string"
    },
    "amount_kopecks": {
      "examples": [
        10000
      ],
      "type": "integer"
    },
    "kind": {
      "examples": [
        "income"
      ],
      "type": "string"
    },
    "reference": {
      "examples": [
        "ПР-1"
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
    "account",
    "amount_kopecks",
    "kind",
    "reference",
    "request_id"
  ],
  "type": "object"
}
```

</details>
