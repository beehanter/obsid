---
type: MOC
status: active
priority: 2
---

# 000 Plugins MOC ✅

**Назначение:** Система знаний по IT-технологиям и инструментам.

## 🔗 Родительские MOC

- (parent:: [[0 x MOC]])
## 🔗 Дочерние MOC

- (children:: [[000 xxx MOC]])
## 🔗 Связанные MOC

- (related:: [[000 xx MOC]])

## 📊 Статистика

```dataviewjs
const stats = {
  relatedNotes: dv.pages('[[000 Plugins MOC]]').length,
  lastUpdated: dv.current().file.mtime
};

dv.list([
  `Связанных заметок: ${stats.relatedNotes}`,
  `Последнее обновление: ${stats.lastUpdated.toFormat("dd.MM.yyyy")}`
]);