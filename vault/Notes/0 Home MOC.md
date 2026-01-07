---
type: MOC
status: active
priority: 1
---

# 0 Home MOC ✅

**Назначение:** Центральная навигация по системе знаний.

## 🔗 Дочерние MOC

- (children:: [[00 Obsidian MOC]])
## 📊 Статистика
```dataviewjs
const stats = {
  totalMocs: dv.pages('[[0 Home MOC]]').length,
  activeNotes: dv.pages().where(p => p.status === "active").length,
  lastUpdated: dv.current().file.mtime
};

dv.list([
  `Связанных заметок: ${stats.relatedNotes}`,
  `Последнее обновление: ${stats.lastUpdated.toFormat("dd.MM.yyyy")}`
]);