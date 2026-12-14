# Логистика

[Все разделы](tools.md) · [Маршруты](workflows.md) · [Схемы](catalog.json)

При выборе из нескольких проектов или разрешённом создании добавляй `project_context`, если его требует схема. Контекст не передаётся в команды списка, выбора и создания проектов.

## route

**Рассчитать маршрут** · просмотр или расчёт · без записи

Метры и время заданного маршрута по четырём учебным точкам Sites. Только демонстрация.

- `stop_ids` · array · обязательно

<details><summary>Схема параметров без выбора проекта</summary>

```json
{
  "additionalProperties": false,
  "properties": {
    "stop_ids": {
      "items": {
        "examples": [
          "depot"
        ],
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "stop_ids"
  ],
  "type": "object"
}
```

</details>

## optimize_delivery_plan

**Оптимизировать план доставки** · просмотр или расчёт · без записи

Одна машина, замкнутый маршрут. До 10 точек, направленные дорожные метры от пользователя. Первая точка — база.

- `points` · array · обязательно
- `meters` · array · обязательно
- `kopecks_per_km` · integer · обязательно

<details><summary>Схема параметров без выбора проекта</summary>

```json
{
  "additionalProperties": false,
  "properties": {
    "kopecks_per_km": {
      "examples": [
        3000
      ],
      "type": "integer"
    },
    "meters": {
      "items": {
        "items": {
          "examples": [
            0
          ],
          "type": "integer"
        },
        "type": "array"
      },
      "type": "array"
    },
    "points": {
      "items": {
        "examples": [
          "База"
        ],
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "points",
    "meters",
    "kopecks_per_km"
  ],
  "type": "object"
}
```

</details>
