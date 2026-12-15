---
tags: [Linux, 上機考, PATH]
source: https://hackmd.io/@ntub-class/B12EXeiufx/%2FyP0dCsisQja_6_tZ7fd4BQ
---
# A7 程式放到 PATH 目錄

> [!abstract] 成果
> 一支放錯位置的腳本（`/opt/exam_check_disk`），移到 PATH 內的合適目錄，使用者直接打指令名稱就能執行。
> 上一層：[[上機考題總覽]]｜觀念：[[02 檔案與目錄操作]]（which / PATH）

## 觀念

輸入指令時，bash 依 `$PATH` 裡的目錄**由左到右**找同名執行檔。`/opt` 不在 PATH 裡，所以只能打完整路徑。
本機自行安裝的程式，慣例放 `/usr/local/bin/`（所有使用者的 PATH 都有）。

> [!note] 原站筆記的 `sudo export PATH=...` 無效
> `export` 是 shell 內建指令，`sudo` 跑不了；而且改 PATH 只對當下 shell 有效，重開就沒了。所以考試用「搬檔案」而不是改 PATH。

## 需要替換的值

| 寫法 | 意思 | 範例 |
|---|---|---|
| `<SRC>` | 目前腳本位置 | `/opt/exam_check_disk` |
| `<NAME>` | 指令名稱（檔名） | `exam_check_disk` |

## 步驟（練習 1 在 server-2）

### 1. 看 PATH 與檔案

```bash
echo $PATH
ls -l <SRC>
```

- **結果**：PATH 例 `/usr/local/bin:/usr/bin:/usr/local/sbin:/usr/sbin`；確認檔案存在、看有沒有 `x`。

### 2. 移動並確保可執行

```bash
mv <SRC> /usr/local/bin/
chmod +x /usr/local/bin/<NAME>
restorecon -v /usr/local/bin/<NAME>
```

- **作用**：
  - `mv`：題目說「移置」，原位置不留。
  - `chmod +x`：沒執行權限一樣不能跑。
  - `restorecon`：`mv` 會保留舊位置的 SELinux 標籤，把它改回 `/usr/local/bin` 該有的標籤（避免奇怪的拒絕）。

### 3. 驗證

```bash
hash -r                       # 清掉 bash 對指令位置的快取
which <NAME>                  # /usr/local/bin/exam_check_disk
<NAME>                        # 直接執行，輸出應與題目參考畫面相同
su - student -c '<NAME>'      # 一般使用者也能跑
```

## 常見錯誤

| 症狀 | 原因 / 解法 |
|---|---|
| `command not found` | 沒放進 PATH 目錄、檔名打錯、或 bash 快取 → `hash -r` |
| `Permission denied` | 少了 `chmod +x` |
| 用 `sudo <NAME>` 找不到 | sudo 用的 `secure_path` 不含 `/usr/local/bin`；若題目要 sudo 執行，改放 `/usr/bin/` |
