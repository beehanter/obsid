---
title: Какие свойства бывают у файлов MOC
author:
created: 2026-01-05
modified: 2026-01-06
tags:
  - MOC
  - Obsidian
  - AI
source:
aliases:
related: "[[000 MOC MOC]]"
description:
type: note
---
#MOC #Obsidian #AI
Для файлов MOC (Maps of Content) в Obsidian обычно используются следующие категории свойств в YAML frontmatter. Вот подробная классификация:

## **1. Идентифицирующие свойства**
```yaml
type: MOC
category: MOC  # альтернативный вариант
moc_type: core  # или project, topic, resource
```
- **`type: MOC`** — обязательное свойство для фильтрации через Dataview
- **`category`** — помогает группировать разные типы MOC
- **`moc_type`** — классификация по назначению (core, project, topic, resource)

## **2. Статусные свойства**
```yaml
status: active  # active, draft, archived, deprecated
priority: 2     # 1-высокий, 2-средний, 3-низкий
importance: high  # high, medium, low (альтернатива priority)
active: true    # булево значение для быстрой фильтрации
```

## **3. Временные свойства**
```yaml
created: 2026-01-05
updated: 2026-01-05
review_date: 2026-04-05  # дата следующего пересмотра
last_accessed: 2026-01-04  # когда последний раз использовался
```

## **4. Организационные свойства**
```yaml
parent_moc: "[[Home MOC]]"  # родительская MOC
child_mocs:  # дочерние MOC
  - "[[Work Projects MOC]]"
  - "[[Personal Development MOC]]"
related_mocs:  # связанные MOC
  - "[[Learning MOC]]"
notes_count: 24  # количество связанных заметок (можно автоматизировать)
```

## **5. Контекстные свойства**
```yaml
scope: personal  # personal, work, project-specific
audience: private  # private, shared, public
context: professional  # professional, academic, hobby
```

## **6. Метаданные для обработки**
```yaml
tags: [moc, knowledge-management, system]
aliases:  # альтернативные названия
  - "Main Knowledge Map"
  - "Система знаний"
dataview_ignore: false  # игнорировать в запросах Dataview
```

## **7. Специфичные для MOC свойства**
```yaml
structure_type: flat  # flat, hierarchical, hybrid
connection_density: high  # low, medium, high (сколько связей)
navigation_type: hub  # hub, index, directory
primary_purpose: navigation  # navigation, overview, context
```

## **Полный пример для продакшена:**
```yaml
---
type: MOC
status: active
priority: 1
created: 2026-01-05
updated: 2026-01-05
review_date: 2026-04-05
parent_moc: "[[Home MOC]]"
scope: personal
structure_type: flat
notes_count: 37
tags: [moc, core, system]
aliases: ["Основная карта знаний"]
---
```

## **Рекомендации по использованию:**

### **Обязательные свойства для всех MOC:**
- `type: MOC` — для фильтрации
- `status` — для управления жизненным циклом
- `priority` или `importance` — для приоритизации

### **Свойства для автоматизации (через Dataview):**
```javascript
// Автоматический подсчет связанных заметок
```dataview
TABLE length(file.inlinks) AS notes_count
FROM #MOC
```

### **Свойства для визуальной организации:**
- `priority` — можно использовать для цветовой маркировки через CSS
- `status` — для иконок статуса в списках
- `structure_type` — для группировки в дашбордах

### **Свойства для обслуживания системы:**
- `review_date` — напоминание о необходимости обновления
- `last_accessed` — для выявления неиспользуемых MOC
- `notes_count` — для оценки нагрузки на MOC

## **Как выбрать свойства для вашей системы:**

1. **Начните с минимума**: `type`, `status`, `priority`
2. **Добавляйте по мере необходимости**: если вам нужна автоматизация — добавляйте `notes_count`, если важен контекст — `scope`
3. **Будьте последовательны**: используйте одинаковые названия свойств во всех MOC
4. **Автоматизируйте где возможно**: многие свойства можно вычислять через Dataview вместо ручного ввода

Свойства для MOC должны отражать **их роль в вашей системе знаний**, а не просто быть заполненными. Лучше иметь 3-4 осмысленных свойства, чем 10 бесполезных!

---
***создан***: 2026-01-05