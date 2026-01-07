---
type: MOC
status: active
priority: 2
---

# 000 Graph MOC ✅

**Назначение:** Система знаний по IT-технологиям и инструментам.

## 🔗 Родительские MOC

- (parent:: [[00 Obsidian MOC]])
## 🔗 Дочерние MOC

- (children:: [[000 xxx MOC]])
## 🔗 Связанные MOC

- (related:: [[000 Plugins MOC]])
- (related:: [[000 MOC MOC]])
## 📊 Статистика

```dataviewjs
const stats = {
  relatedNotes: dv.pages('[[000 Graph MOC]]').length,
  lastUpdated: dv.current().file.mtime
};

dv.list([
  `Связанных заметок: ${stats.relatedNotes}`,
  `Последнее обновление: ${stats.lastUpdated.toFormat("dd.MM.yyyy")}`
]);
