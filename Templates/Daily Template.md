---
date: {{date:YYYY-MM-DD}}
tags:
  - daily
---

# 📅 {{date:YYYY-MM-DD}}

## ✅ 今日事（行程與待辦）

> [!note] 今日 Google 行程與任務（需搭配同步外掛）
> 若已啟用 **Google Calendar and Tasks Sync**，此區會自動顯示同步進來的今日行程與任務。

```dataview
TASK
FROM "tasks" OR "events"
WHERE !completed AND (!due OR due <= date("{{date:YYYY-MM-DD}}"))
```

- [ ] 檢查今日行程與優先任務

---

## 📌 自訂待辦與項目

- [ ] 

---

## 💡 隨手記 / 靈感

- 
