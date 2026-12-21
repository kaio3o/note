---
banner: "[[assets/banners/homepage-banner.svg]]"
banner_y: 0.5
banner_icon: ⚡
cssclasses:
  - dashboard
---

# ⚡ kaio3o 工作台

> [!info] Full-Stack & AI/NLP Developer · 個人知識庫與學習儀表板
> `Python` · `JavaScript` · `C#` · `ESP32` · `Unity` · [GitHub (@kaio3o)](https://github.com/kaio3o)

---

## 🧭 快速導航

| 領域 | 常用入口 | 說明 |
| :--- | :--- | :--- |
| **技術知識庫** | [[技術/Web與資料庫/README\|Web/DB]] · [[技術/AI與爬蟲/README\|AI/NLP]] · [[技術/IoT與自動化/README\|IoT]] · [[技術/Unity與AR/README\|Unity/AR]] | 技術領域 MOC 與工具速查（[[技術/git_commands\|Git]] · [[技術/tamagui\|Tamagui]] · [[技術/語法\|語法]]） |
| **專案總覽** | [[專案/README\|專案 MOC]] · [[專案/二技畢業專題簡報 114.10.15\|畢業專題簡報]] | 個人專案架構與專題紀錄 |
| **演算法與刷題** | [[技術/演算法/演算法學習地圖/README\|演算法學習地圖]] · [[技術/演算法/筆記\|刷題筆記]] | DP、二元樹、圖論與題單 |
| **課程筆記** | [[上課筆記/伺服器架設 Linux/伺服器架設與規劃\|Linux 伺服器]] · [[上課筆記/機器學習/機器學習\|機器學習]] · [[上課筆記/陸上載具\|陸上載具]] | 課堂筆記與上機考題 |
| **英文學習** | [[多益高頻單字/2026-12-21\|今日多益單字]] · [[英文學習/BBC Learning English/2026-05-14 How reading shapes your brain\|BBC 精讀]] | 每日單字與英文閱讀 |

---

## ✅ 待辦事項（Tasks）

> [!tip] 快速操作
> 使用 `QuickAdd: 快速新增待辦` 會自動寫入 `每日筆記/YYYY-MM-DD.md`；點擊右側欄 **日曆** 日期即可開啟當日筆記。

### 📌 今日與逾期待辦
```tasks
not done
(due on or before today) OR (scheduled on or before today)
hide toolbar
hide task count
hide edit button
hide postpone button
hide backlink
sort by due
```

### 🗓️ 之後的待辦
```tasks
not done
(due after today) OR (no due date)
hide toolbar
hide task count
hide edit button
hide postpone button
hide backlink
sort by due
limit 15
```

---

## 🕒 最近修改的筆記

> 已自動過濾每日生成的 `多益高頻單字/`，僅顯示實質更新的筆記。

```dataview
TABLE WITHOUT ID
  file.link AS "筆記名稱",
  file.folder AS "所屬資料夾",
  dateformat(file.mtime, "yyyy-MM-dd HH:mm") AS "最後更新"
FROM -"多益高頻單字" AND -"assets"
WHERE file.name != this.file.name
SORT file.mtime DESC
LIMIT 10
```

---

## 🆕 本週新增筆記

```dataview
LIST file.folder
FROM -"多益高頻單字" AND -"assets"
WHERE file.ctime >= date(today) - dur(7 days) AND file.name != this.file.name
SORT file.ctime DESC
LIMIT 10
```
