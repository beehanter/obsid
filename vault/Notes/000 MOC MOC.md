---
type: MOC
status: active
priority: 2
---

# 000 MOC MOC ✅

**Назначение:** Система знаний по системе **Map of content (MOC)**.

## 🔗 Родительские MOC

- (parent:: [[00 Obsidian MOC]])
## 🔗 Дочерние MOC

- (children:: [[000 xxx MOC]])
## 🔗 Связанные MOC

- (related:: [[000 Graph MOC]])
- (related:: [[000 Plugins MOC]])

## 📊 Статистика

```dataviewjs
const stats = {
  relatedNotes: dv.pages('[[000 MOC MOC]]').length,
  lastUpdated: dv.current().file.mtime
};

dv.list([
  `Связанных заметок: ${stats.relatedNotes}`,
  `Последнее обновление: ${stats.lastUpdated.toFormat("dd.MM.yyyy")}`
]);