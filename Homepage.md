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
| **技術知識庫** | [[技術/git_commands\|Git 指令]] · [[技術/tamagui\|Tamagui]] · [[技術/語法\|語法速查]] | 開發工具、框架與實作筆記 |
| **演算法與刷題** | [[openclaw/程式題目/演算法學習地圖/README\|演算法學習地圖]] · [[openclaw/程式題目/筆記\|刷題筆記]] | DP、二元樹、圖論與題單 |
| **課程與專題** | [[上課筆記/伺服器架設 Linux/伺服器架設與規劃\|Linux 伺服器架設]] · [[上課筆記/機器學習/機器學習\|機器學習]] · [[二技畢業專題簡報 114.10.15\|畢業專題]] | 課堂筆記與上機考題 |
| **英文與日常** | [[多益高頻單字/2026-12-21\|今日多益單字]] · [[openclaw/BBC Learning English/2026-05-14 How reading shapes your brain\|BBC 精讀]] | 每日單字與英文閱讀 |

---

## ✅ 待辦事項（Tasks）

> [!tip] 快速操作
> 使用 `QuickAdd: 快速新增待辦` 可直接將任務寫入今日筆記；點擊右側欄 **Calendar** 日期即可開啟當日 Daily Note。

```dataview
TASK
FROM -"多益高頻單字"
WHERE !completed
SORT file.mtime DESC
LIMIT 15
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

---

## 🛠️ 技術棧與專案知識地圖（MOC 預留區）

| 技術領域 | 核心技術棧 | 對應專案／筆記方向 |
| :--- | :--- | :--- |
| **Web 全端與資料庫** | `Flask` · `Django` · `React` · `Node.js` · `PostgreSQL/PostGIS` · `Redis` | 智慧旅遊 ERP、地理圖資即時協作、REST API 架構 |
| **AI / NLP 與爬蟲** | `PyTorch` · `BERT` · `BERTopic` · `Playwright` · `Selenium` · `Google Vision AI` | 多平台輿情分析、Steam 評論口碑分析、OCR 辨識 |
| **物聯網與自動化** | `ESP32` · `MicroPython` · `ESP-NOW` · `MQTT` · `Node-RED` · `LINE Bot` | 邊緣端智慧門鈴監控、旅遊導覽 LINE Bot 排程 |
| **Unity / AR 視覺** | `Unity` · `C#` · `Vuforia` · `URP` · `VFX Graph` · `lilToon` | AR 互動音樂系統、Shader 與 GPU 粒子管線 |
