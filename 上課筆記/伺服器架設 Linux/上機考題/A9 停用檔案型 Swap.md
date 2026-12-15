---
tags: [Linux, 上機考, swap, fstab]
source: https://hackmd.io/@ntub-class/B12EXeiufx/%2F9foYGe8ISCmRJlWnued3PQ
---
# A9 停用檔案型 Swap

> [!abstract] 成果
> 系統中有一個「以檔案提供」的 swap，立即停用它，並確保**重開機後不會再被啟用**。分割區／LVM 型的 swap 不要動。
> 上一層：[[上機考題總覽]]｜觀念：[[06 系統資源與行程]]（free / swap）、[[08 磁碟與檔案系統]]（fstab）

## 需要替換的值

| 寫法 | 意思 | 怎麼查 |
|---|---|---|
| `<SWAPFILE>` | 檔案型 swap 的路徑 | `swapon --show` 中 TYPE 為 `file` 的那一列 |

## 步驟（練習 1）

### 1. 找出檔案型 swap

```bash
swapon --show
```

- **結果**：
  ```
  NAME            TYPE       SIZE USED PRIO
  /dev/dm-1       partition  3.9G   0B   -2
  /swap.img       file       512M   0B   -3    ← 這個
  ```
  `partition` 是 LVM / 分割區（保留），`file` 才是要停用的。

### 2. 立即停用

```bash
swapoff <SWAPFILE>
swapon --show
free -h
```

- **作用**：`swapoff` 把該 swap 卸下（裡面若有資料會搬回記憶體）。
- **結果**：`swapon --show` 不再出現該檔；`free -h` 的 Swap total 變少。

### 3. 取消開機自動啟用

```bash
cp -a /etc/fstab /etc/fstab_backup
grep -n swap /etc/fstab
vi /etc/fstab
```

把該檔案那一行註解掉：

```fstab
#/swap.img   none   swap   defaults   0 0
```

- **作用**：開機時 systemd 依 fstab 啟用 swap；註解後就不會再啟用。**不要**動 `/dev/mapper/rl-swap` 那行。
- 保險起見再確認沒有其它地方啟用它：
  ```bash
  systemctl daemon-reload
  systemctl list-units --type swap --all
  grep -rn "<SWAPFILE>" /etc/systemd/system/ /etc/rc.d/rc.local 2>/dev/null
  ```

### 4. 重開機驗收

```bash
reboot
swapon --show          # 只剩 partition 型
```

- 題目只說「停用」，原檔可以留著；若要一併刪：`rm -f <SWAPFILE>`。

## 常見錯誤

| 症狀 | 原因 |
|---|---|
| 重開後又出現 | fstab 沒註解，或有自訂 `.swap` unit／rc.local 在啟用 |
| 把系統 swap 也關了 | 註解錯行；評分可能檢查原本的 swap 仍在 |
