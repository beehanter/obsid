---
title: "Многие свойства можно вычислять через Dataview вместо ручного ввода"
author:
created: "2026-01-05"
modified: 2026-01-06
tags:
  - Dataview
  - MOC
  - Obsidian
source:
aliases:
related: "[[000 Plugins MOC]]"
description: "Примеры автоматизации свойств MOC через Dataview с готовыми кодами для копирования"
type: note
---
Отличный вопрос! Вот подробные примеры автоматизации свойств MOC через Dataview с готовыми кодами для копирования:

## **1. Автоматический подсчет связанных заметок**

**Вместо ручного ввода `notes_count` используйте этот запрос:**

```dataview
TABLE 
  length(file.inlinks) AS "Всего связей",
  length(filter(file.inlinks, (link) => !contains(link, "MOC"))) AS "Заметок (не MOC)",
  length(filter(file.inlinks, (link) => contains(link, "MOC"))) AS "Других MOC"
FROM #MOC
SORT "Всего связей" DESC
```

**Как это работает:**
- Считает все входящие ссылки на MOC
- Разделяет на обычные заметки и другие MOC
- Автоматически обновляется при добавлении новых ссылок

## **2. Автоматическое отслеживание активности**

**Вместо ручного обновления `last_accessed` и `usage_frequency`:**

```dataview
TABLE
  file.mtime AS "Последнее изменение",
  dateformat(file.ctime, "yyyy-MM-dd") AS "Создан",
  round((date(now) - date(file.mtime)).days / 30, 1) AS "Месяцев без изменений",
  length(file.outlinks) AS "Исходящих ссылок"
FROM #MOC
WHERE file.mtime < date(now) - dur(90 days)
SORT "Месяцев без изменений" DESC
```

**Этот запрос:**
- Находит MOC, не обновлявшиеся более 90 дней
- Показывает, сколько месяцев прошло с последнего изменения
- Помогает выявить устаревшие/заброшенные MOC

## **3. Автоматическое определение приоритета на основе использования**

**Вместо ручной установки `priority`:**

```dataviewjs
const today = dv.current().file.day;
const mocFiles = dv.current().file.inlinks
  .where(link => link.path.includes("MOC"))
  .map(link => dv.page(link.path));

let priorityScores = {};

for (let moc of mocFiles) {
  let score = 0;
  
  // +10 баллов за каждую исходящую ссылку (активность)
  score += moc.file.outlinks.length * 10;
  
  // +5 баллов за каждую входящую ссылку (популярность)
  score += moc.file.inlinks.length * 5;
  
  // +20 баллов, если обновлялось в последние 30 дней
  if (moc.file.mtime > today - dv.duration('30 days')) {
    score += 20;
  }
  
  // -15 баллов за каждый месяц без изменений
  const monthsInactive = Math.floor((today - moc.file.mtime).days / 30);
  score -= monthsInactive * 15;
  
  priorityScores[moc.file.name] = score;
}

// Определяем приоритет на основе баллов
dv.table(["MOC", "Баллы", "Приоритет"], 
  Object.entries(priorityScores).map(([name, score]) => [
    name,
    score,
    score > 50 ? "high" : score > 20 ? "medium" : "low"
  ])
);
```

**Как это работает:**
- Анализирует активность MOC по нескольким параметрам
- Вычисляет динамический приоритет на основе реального использования
- Автоматически адаптируется под изменения в системе

## **4. Автоматическая иерархия MOC**

**Вместо ручного указания `parent_moc` и `child_mocs`:**

```dataview
TABLE
  this AS "Текущий MOC",
  filter(file.inlinks, (link) => 
    contains(link, "MOC") AND 
    length(dv.page(link).file.inlinks) < length(this.file.inlinks)
  ) AS "Дочерние MOC",
  filter(file.outlinks, (link) => 
    contains(link, "MOC") AND 
    length(dv.page(link).file.inlinks) > length(this.file.inlinks)
  ) AS "Родительские MOC"
FROM #MOC
WHERE length(filter(file.inlinks, (link) => contains(link, "MOC"))) > 0
```

**Этот запрос:**
- Автоматически определяет иерархию на основе количества связей
- Считает MOC с меньшим количеством связей "дочерними"
- Считает MOC с большим количеством связей "родительскими"

## **5. Автоматическая проверка качества MOC**

**Вместо ручной оценки `connection_density` и `quality_score`:**

```dataview
TABLE
  length(file.inlinks) AS "Входящие связи",
  length(file.outlinks) AS "Исходящие связи",
  round(length(file.outlinks) / length(file.inlinks), 2) AS "Плотность связей",
  (length(file.outlinks) > 5 AND length(file.inlinks) > 10) AS "Хороший охват",
  (length(file.outlinks) < 2 OR length(file.inlinks) < 3) AS "Требует внимания"
FROM #MOC
WHERE length(file.inlinks) > 0
SORT "Плотность связей" DESC
```

**Критерии автоматической оценки:**
- ✅ **Хороший охват**: >5 исходящих и >10 входящих связей
- ⚠️ **Требует внимания**: <2 исходящих или <3 входящих связей
- 📊 **Плотность связей**: отношение исходящих к входящим (оптимально 0.3-0.7)

## **6. Автоматическое напоминание о пересмотре**

**Вместо ручной установки `review_date`:**

```dataview
TABLE
  file.mtime AS "Последнее обновление",
  dateformat(file.mtime + dur(90 days), "yyyy-MM-dd") AS "След. пересмотр",
  (date(now) - file.mtime).days AS "Дней без обновлений",
  (date(now) > file.mtime + dur(90 days)) AS "Просрочен"
FROM #MOC
WHERE (date(now) > file.mtime + dur(60 days))
SORT "Дней без обновлений" DESC
```

**Логика автоматического пересмотра:**
- MOC должен пересматриваться каждые 90 дней
- Напоминание появляется за 30 дней до срока
- Красная метка для просроченных MOC

## **7. Автоматическая классификация по типу**

**Вместо ручного указания `moc_type`:**

```dataviewjs
const mocTypes = {
  "core": ["Home", "Main", "Central", "Core"],
  "project": ["Project", "Work", "Client"],
  "topic": ["Topic", "Subject", "Theme"],
  "resource": ["Resource", "Reference", "Archive"]
};

dv.table(["MOC", "Автоматический тип", "Совпадения"], 
  dv.pages("#MOC").map(page => {
    let detectedType = "unknown";
    let bestMatch = 0;
    let matches = [];
    
    for (let [type, keywords] of Object.entries(mocTypes)) {
      let matchCount = keywords.filter(keyword => 
        page.file.name.toLowerCase().includes(keyword.toLowerCase())
      ).length;
      
      if (matchCount > bestMatch) {
        bestMatch = matchCount;
        detectedType = type;
      }
      
      if (matchCount > 0) {
        matches.push(`${type}: ${matchCount}`);
      }
    }
    
    return [page.file.name, detectedType, matches.join(", ")];
  })
);
```

**Как это работает:**
- Анализирует название MOC на наличие ключевых слов
- Автоматически определяет тип (core, project, topic, resource)
- Показывает, какие ключевые слова сработали

## **Практические советы по внедрению:**

### **Шаг 1: Создайте дашборд автоматизации**
```markdown
# Дашборд автоматизации MOC

```dataview
TABLE 
  length(file.inlinks) AS "Связанных заметок",
  dateformat(file.mtime, "yyyy-MM-dd") AS "Обновлен"
FROM #MOC
SORT file.mtime DESC
```

### **Шаг 2: Настройте автоматические теги через Dataview**
```dataviewjs
// Автоматически добавляет теги на основе количества связей
const mocFiles = dv.pages("#MOC");
for (let moc of mocFiles) {
  let tags = [];
  
  if (moc.file.inlinks.length > 20) tags.push("moc/high-traffic");
  if (moc.file.inlinks.length < 5) tags.push("moc/low-traffic");
  if ((date(now) - moc.file.mtime).days > 60) tags.push("moc/needs-review");
  
  // Эти теги можно использовать для автоматической фильтрации
  dv.span(`- [[${moc.file.name}]]: ${tags.join(", ")}`);
}
```

### **Шаг 3: Создайте автоматический отчет о состоянии системы**
```dataview
TABLE
  count() AS "Количество",
  round(average(length(file.inlinks)), 1) AS "Сред. связей",
  round(average((date(now) - date(file.mtime)).days), 0) AS "Сред. дней без изменений"
FROM #MOC
GROUP BY (length(file.inlinks) > 15) AS "Активные MOC (>15 связей)"
```

**Главное преимущество автоматизации:** вы получаете объективные метрики вместо субъективных оценок, система сама подсказывает, какие MOC требуют внимания, а какие работают хорошо. Это экономит часы ручного обслуживания и помогает поддерживать систему в актуальном состоянии!

---
***создан***: 2026-01-05