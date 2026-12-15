---
tags: [Linux, 上機考, NFS, exports, fstab]
source: https://hackmd.io/@ntub-class/B12EXeiufx/%2FvlSNRI5MTKKqwNMVB7MGig
---
# B4 NFS 分享與用戶端掛載

> [!abstract] 成果
> 伺服器端用 NFS 分享一個目錄給指定 IP / 網段（唯讀或讀寫），開機自動啟動；用戶端掛載它，並寫入 fstab 開機自動掛載。
> 上一層：[[上機考題總覽]]｜前置：[[A1 網路 IP 設定與互通]]、[[A6 磁碟掛載與開機自動掛載]]｜組合題：[[C2 雙機 Web 與 NFS 整合]]｜變化題：[[C3 單機雙服務共用資料夾]]

## 觀念

- 伺服器、用戶端都用 `nfs-utils` 套件；伺服器服務叫 `nfs-server`，設定檔 `/etc/exports`。
- NFSv4 只需開防火牆 `nfs`（TCP 2049）；若要用 `showmount -e 遠端IP` 查詢，還要開 `mountd`、`rpc-bind`。
- **root_squash**（預設）：用戶端 root 寫入時會被轉成 `nobody`，所以讀寫分享目錄通常要 `chown nobody:nobody`。

## 需要替換的值

| 寫法 | 意思 | 範例 |
|---|---|---|
| `<EXPORT_DIR>` | 伺服器分享的目錄 | `/web-roots`、`/web`、`/nfsshare` |
| `<CLIENT>` | 允許的用戶端 | 單一 IP `172.16.X.31` 或網段 `10.6.X.0/24` |
| `<OPT>` | 權限 | `ro`（唯讀）、`rw`（讀寫） |
| `<NFS_SERVER>` | 伺服器 IP | `10.6.X.12`、`172.16.X.32` |
| `<MNT>` | 用戶端掛載點 | `/var/www/html`、`/nfs-mount` |

## 伺服器端（例：Server2）

### 1. 安裝、準備目錄

```bash
dnf install -y nfs-utils
mkdir -p <EXPORT_DIR>
ls -ld <EXPORT_DIR>
```

- 若題目要用獨立磁碟（如 `/dev/sdb` → `/web-roots`），先做 [[A6 磁碟掛載與開機自動掛載]]。
- 題目若要求「實體目錄不可為 `rwxrwxrwx`」→ 唯讀分享用 `755` 就夠：`chmod 755 <EXPORT_DIR>`。

### 2. 設定分享

```bash
vi /etc/exports
```

```exports
<EXPORT_DIR>  <CLIENT>(<OPT>)
```

- 例：`/web-roots 10.6.X.0/24(ro)`、`/nfsshare 172.16.X.31(rw)`。
- **注意**：`<CLIENT>` 與 `(` 之間**不能有空白**。`/web 10.6.X.0/24 (ro)` 會變成「該網段預設權限 + 全世界 ro」。

### 3. 啟動、套用、開防火牆

```bash
systemctl enable --now nfs-server
exportfs -rav
firewall-cmd --permanent --add-service=nfs
firewall-cmd --permanent --add-service=mountd --add-service=rpc-bind
firewall-cmd --reload
```

- **作用**：`exportfs -rav` 重新讀 `/etc/exports` 並列出結果（改 exports 後不用重啟服務）。
- **結果**：`exporting 10.6.X.0/24:/web-roots`。

### 4. 驗證

```bash
exportfs -v
showmount -e localhost
```

- **預期**：`/web-roots  10.6.X.0/24(sync,wdelay,hide,no_subtree_check,sec=sys,ro,secure,root_squash,...)`。

### 5.（讀寫分享才需要）讓用戶端 root 可寫

```bash
chown -R nobody:nobody <EXPORT_DIR>
```

- 原因：root_squash 把用戶端 root 轉成 nobody，目錄擁有者是 root 時 nobody 寫不進去。這比 `chmod 777` 安全。

## 用戶端（例：Server1）

### 6. 安裝並手動掛載測試

```bash
dnf install -y nfs-utils
showmount -e <NFS_SERVER>            # 需伺服器開 mountd/rpc-bind
mkdir -p <MNT>
mount -t nfs -o <OPT> <NFS_SERVER>:<EXPORT_DIR> <MNT>
df -h <MNT>
```

- **結果**：`df` 的 Filesystem 欄是 `<NFS_SERVER>:<EXPORT_DIR>`。
- 唯讀測試：`touch <MNT>/x` → `Read-only file system`（ro 時這是正確結果）。

### 7. 開機自動掛載

```bash
cp -a /etc/fstab /etc/fstab_backup
echo "<NFS_SERVER>:<EXPORT_DIR>  <MNT>  nfs  <OPT>,_netdev  0 0" >> /etc/fstab
systemctl daemon-reload
umount <MNT>
mount -a
df -h <MNT>
```

- **作用**：`_netdev` 告訴系統「這是網路磁碟，等網路起來再掛」，避免開機時太早掛載失敗。
- **預期**：`mount -a` 無輸出，`df` 又看到 NFS。

### 8. 重開機驗收

```bash
reboot
df -h <MNT>
```

- 用戶端重開時，伺服器必須已經開機，否則會掛不上。

## 清除（換下一個練習前）

```bash
# 用戶端
umount <MNT>; vi /etc/fstab        # 刪掉 NFS 那行
# 伺服器端
> /etc/exports; exportfs -rav
systemctl disable --now nfs-server
```

## 常見錯誤

| 症狀 | 原因 / 解法 |
|---|---|
| `mount.nfs: Connection timed out` / `No route to host` | 伺服器防火牆沒開 nfs、IP 不通（回 [[A1 網路 IP 設定與互通]]） |
| `access denied by server` | `/etc/exports` 的 IP/網段不含用戶端，或改完沒 `exportfs -rav` |
| `touch: Permission denied`（rw 分享） | 目錄擁有者不是 nobody → 步驟 5 |
| httpd 讀不到 NFS 上的網頁（403） | SELinux → `setsebool -P httpd_use_nfs on`，見 [[B6 SELinux 常見處理]] |
| `showmount -e 遠端` 卡住 | 伺服器沒開 mountd/rpc-bind（不影響 NFSv4 掛載） |
