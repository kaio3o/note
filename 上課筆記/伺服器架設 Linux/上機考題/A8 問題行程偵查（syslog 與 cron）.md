---
tags: [Linux, 上機考, 行程, journalctl, cron, kill]
source: https://hackmd.io/@ntub-class/B12EXeiufx/%2FhodwRm7BSkuT2H3s8BH-Gg
---
# A8 問題行程偵查（syslog 與 cron）

> [!abstract] 成果
> 從系統日誌找出一直寫 log 的可疑程式（log 中有 PID），保留一份「不可執行」的副本，取消觸發它的設定行，再刪掉原程式。
> 上一層：[[上機考題總覽]]｜觀念：[[06 系統資源與行程]]、[[07 時間與系統排程]]、[[11 systemd 與日誌]]｜副本要放的地方來自：[[A6 磁碟掛載與開機自動掛載]]

## 題目長相（練習 1，server-2）

1. 把找到的程式**複製**到 `/exam_resource/`，保留原檔名，並**取消執行權限**。
2. 找出觸發它執行的設定檔，把那一行**取消**（註解）。
3. 刪除原本的程式。

## 需要替換的值

| 寫法 | 意思 | 怎麼查 |
|---|---|---|
| `<TAG>` | log 中的程式標籤 | 日誌每行 `主機名 標籤[PID]: 訊息` 的「標籤」 |
| `<PID>` | 行程編號 | 日誌中括號裡的數字 |
| `<PROG>` | 程式完整路徑 | 由 PID 或 cron 設定查出 |

## 步驟

### 1. 找出可疑 log

```bash
journalctl -n 50 --no-pager          # 最新 50 筆
tail -n 50 /var/log/messages         # 傳統 syslog 檔
journalctl -f                        # 持續觀察，Ctrl+C 離開
```

- **結果**：會看到重複出現、沒看過的訊息，例：
  `Dec 28 10:01:01 server2 examtest[2345]: something ...`
  → `<TAG>` = `examtest`，`<PID>` = `2345`。

### 2. 由 PID 找出程式

```bash
ps -fp <PID>
ls -l /proc/<PID>/exe
cat /proc/<PID>/cmdline | tr '\0' ' '; echo
```

- **作用**：`ps -fp` 看完整指令列；`/proc/<PID>/exe` 指向執行檔；`cmdline` 顯示完整參數。若是 shell 腳本，`exe` 會是 `/usr/bin/bash`，真正的腳本路徑在 `cmdline` 裡。
- **若 PID 已消失**（每分鐘被排程執行一次的短命程式）：用 cron 記錄找。
  ```bash
  grep -i <TAG> /var/log/cron | tail
  ps aux | grep -i <TAG>
  ```

### 3. 找出觸發來源（通常是 cron）

```bash
grep -rn <PROG或TAG> /etc/crontab /etc/cron.d/ /var/spool/cron/ /etc/cron.*/ 2>/dev/null
crontab -l -u root
systemctl list-timers --all            # 也可能是 systemd timer
```

- **結果**：例 `/etc/cron.d/examjob:1:* * * * * root /usr/local/sbin/examtest.sh`。
- 系統排程檔（`/etc/crontab`、`/etc/cron.d/*`）有「執行身份」欄；使用者排程（`/var/spool/cron/帳號`）沒有。

### 4. 依題目順序處理

```bash
# 4-1 複製副本並取消執行權限（保留原檔名）
cp <PROG> /exam_resource/
chmod a-x /exam_resource/$(basename <PROG>)

# 4-2 註解觸發行（在行首加 #）
vi <觸發的設定檔>

# 4-3 停掉還在跑的行程，再刪除原程式
kill <PID>                 # 沒停再用 kill -9 <PID>
rm -f <PROG>
```

- **作用**：
  - `chmod a-x`：所有人（a）移除執行（x）權限。
  - 註解而非刪除整個檔案：題目要的是「把觸發行取消」。若是使用者排程，用 `crontab -e -u 帳號` 編輯。
  - cron 會自動重讀設定，不需重啟；若是 systemd timer：`systemctl disable --now 名稱.timer`。

### 5. 驗證

```bash
ls -l /exam_resource/$(basename <PROG>)   # 權限沒有 x，例 -rw-r--r--
ls -l <PROG>                              # No such file or directory
grep -n <TAG> <觸發的設定檔>               # 該行開頭是 #
ps aux | grep -v grep | grep -i <TAG>     # 沒有輸出
journalctl -f                             # 等 1～2 分鐘，不再出現新訊息
```

## 常見錯誤

| 症狀 | 原因 / 解法 |
|---|---|
| 刪了程式但 log 還在出現 | 行程還活著（沒 kill）或還有第二個觸發來源 |
| 副本檔名不對 | `cp` 時目的地寫成檔名；目的地寫目錄 `/exam_resource/` 就會保留原名 |
| 先刪了程式才想複製 | 順序要先 cp 再 rm |
