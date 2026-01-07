---
type: MOC
status: active
priority: 1
---
# 00 Obsidian MOC ✅

**Назначение:** Система знаний по программе **Obsidian**.

## 🔗 Родительские MOC

- (parent:: [[0 Home MOC]])
## 🔗 Дочерние MOC

- (children:: [[000 Graph MOC]])
- (children:: [[000 Plugins MOC]])
- (children:: [[000 MOC MOC]])
- 
## 🔗 Связанные MOC

- (related:: [[00 xx MOC]])
## 📊 Статистика

```dataviewjs
const stats = {
  relatedNotes: dv.pages('[[00 Obsidian MOC]]').length,
  lastUpdated: dv.current().file.mtime
};

dv.list([
  `Связанных заметок: ${stats.relatedNotes}`,
  `Последнее обновление: ${stats.lastUpdated.toFormat("dd.MM.yyyy")}`
]);

