---
tags: [Linux, 上機考, 組合題, NFS, Apache, VirtualHost, PHP, MariaDB, SELinux]
source: https://hackmd.io/@ntub-class/B12EXeiufx/%2F2BEJMxlrRS-iHtzC9KmJFQ
---
# C2 雙機 Web 與 NFS 整合（練習 2 第 6～9 題、課堂 LAB）

> [!abstract] 成果
> **Server2 = 檔案主機**：`/dev/sdb` 掛 `/web-roots`，用 NFS **唯讀**分享給 `10.6.X.0/24`，網站檔案都放這裡。
> **Server1 = Web 主機**：開機自動把 NFS 掛到 `/var/www/html`，httpd + PHP（pdo、mysqli）+ MariaDB，三個 VirtualHost。
> 在 Server2 連 `web1.exam.class` → `web1`、`web2.exam.class` → `web2`、`hello.exam.class/myid.php` → `MYIDX`，**兩台重開機後不登入也正常**。
> 上一層：[[上機考題總覽]]
> 組成：[[A1 網路 IP 設定與互通]] → [[A6 磁碟掛載與開機自動掛載]] → [[B4 NFS 分享與用戶端掛載]] → [[B3 MariaDB 安裝密碼與備份還原]] → [[B1 Apache Web 與 VirtualHost]] → [[B2 PHP 與資料庫模組]] → [[B6 SELinux 常見處理]]
> 單機版：[[C1 單機 LAMP 顯示考生代號]]

## 架構

```
          10.6.X.0/24（第二張網卡）
Server2 10.6.X.12                         Server1 10.6.X.11
┌──────────────────────────┐   NFS ro   ┌───────────────────────────────┐
│ /dev/sdb → /web-roots    │──────────▶│ /var/www/html (NFS 掛載, fstab) │
│  ├ web1.exam.class/      │            │ httpd + php-fpm (80/tcp)       │
│  ├ web2.exam.class/      │            │  VirtualHost web1/web2/hello   │
│  └ hello.exam.class/     │            │ MariaDB: root=exam, DB exam    │
│ nfs-server               │            │ SELinux: httpd_use_nfs=on      │
│ /etc/hosts → 驗證用       │──HTTP────▶│                                │
└──────────────────────────┘            └───────────────────────────────┘
```

## 需要替換的值

| 寫法 | 意思 | 練習 2 | 課堂版 |
|---|---|---|---|
| `<S1>` | Web 主機 IP | `10.6.X.11` | `172.16.X.31` |
| `<S2>` | NFS 主機 IP | `10.6.X.12` | `172.16.X.32` |
| `<NET>` | 允許的網段 / 主機 | `10.6.X.0/24` | `172.16.X.31` |
| `<EXPORT>` | 分享目錄 | `/web-roots` | `/web` |
| `<DBPASS>` | DB root 密碼 | `exam` | — |
| `X` | 代號 | `MYIDX` 的 X 也要換 | 首頁 `helloX` |

## 第一部分：Server2（檔案 + NFS）

### 1. 網路

兩台第二張網卡設好並互 ping → [[A1 網路 IP 設定與互通]]。

### 2. 磁碟掛載到 `<EXPORT>`

```bash
lsblk /dev/sdb; blkid /dev/sdb          # 有 TYPE 就不要 mkfs
mkfs.xfs /dev/sdb                       # 只有空磁碟才做
mkdir -p <EXPORT>
echo "UUID=$(blkid -s UUID -o value /dev/sdb) <EXPORT> xfs defaults 0 0" >> /etc/fstab
systemctl daemon-reload
mount -a
df -h <EXPORT>
```

- **結果**：`df` 顯示 `/dev/sdb ... <EXPORT>`。詳解見 [[A6 磁碟掛載與開機自動掛載]]。

### 3. 放網站內容（因為是唯讀分享，內容一定要在 Server2 建）

```bash
ls -R <EXPORT>                                   # 先看題目是否已預放檔案
mkdir -p <EXPORT>/{web1.exam.class,web2.exam.class,hello.exam.class}
echo web1 > <EXPORT>/web1.exam.class/index.html
echo web2 > <EXPORT>/web2.exam.class/index.html
chmod 755 <EXPORT> <EXPORT>/*                    # 題目：實體目錄不可 rwxrwxrwx
ls -l <EXPORT>
```

- **作用**：Server1 的 apache 使用者透過 NFS 讀取時屬於「其他人」，所以目錄要 `r-x`、檔案要 `r--`（預設 umask 建出的 755/644 剛好）。
- `myid.php` 見步驟 10（要先知道資料庫內容）。

### 4. NFS 唯讀分享

```bash
dnf install -y nfs-utils
echo "<EXPORT> <NET>(ro)" >> /etc/exports
systemctl enable --now nfs-server
exportfs -rav
firewall-cmd --permanent --add-service=nfs --add-service=mountd --add-service=rpc-bind
firewall-cmd --reload
showmount -e localhost
```

- **結果**：`exportfs -rav` → `exporting 10.6.X.0/24:/web-roots`；`showmount` 列出該分享。詳解見 [[B4 NFS 分享與用戶端掛載]]。

## 第二部分：Server1（Web + DB）

### 5. 安裝全部套件、設定開機啟動

```bash
dnf install -y httpd php php-fpm php-mysqlnd php-pdo mariadb-server nfs-utils
systemctl enable --now mariadb php-fpm httpd
firewall-cmd --permanent --add-service=http
firewall-cmd --reload
```

- **作用**：`php-mysqlnd` 提供題目要求的 `mysqli` 與 `pdo_mysql`。驗證：`php -m | grep -iE 'pdo|mysqli'`。

### 6. 資料庫（練習 2 第 8 題）

```bash
mysql_secure_installation                         # root 密碼設 <DBPASS>
mysql -u root -p'<DBPASS>' -e 'CREATE DATABASE exam;'
mysql -u root -p'<DBPASS>' exam < /db-backup/db.sql
mysql -u root -p'<DBPASS>' exam -e 'SHOW TABLES;'
```

- 記下 `MYIDX` 存在哪張表哪個欄位（`SELECT * FROM 表名;`），步驟 10 會用。詳解見 [[B3 MariaDB 安裝密碼與備份還原]]。

### 7. 掛載 NFS 到網站根目錄 + 開機自動掛載

```bash
showmount -e <S2>
echo "<S2>:<EXPORT>  /var/www/html  nfs  ro,_netdev  0 0" >> /etc/fstab
systemctl daemon-reload
mount -a
df -h /var/www/html
ls /var/www/html
```

- **作用**：`_netdev` = 等網路好了才掛；`ro` 與伺服器一致。
- **結果**：`df` 顯示 `10.6.X.12:/web-roots ... /var/www/html`，`ls` 看到三個站台目錄。
- 原本 `/var/www/html` 底下的東西會被「蓋住」看不到，這是正常的。

### 8. SELinux：允許 httpd 讀 NFS

```bash
setsebool -P httpd_use_nfs on
getsebool httpd_use_nfs                 # httpd_use_nfs --> on
```

- **作用**：NFS 上的檔案標籤都是 `nfs_t`，httpd 預設不能讀 → 403。課堂 LAB 就是用 `ausearch -m avc` 抓到 `tcontext=...nfs_t` 才發現。`-P` 一定要加。

### 9. 三個 VirtualHost

```bash
for s in web1 web2 hello; do
cat > /etc/httpd/conf.d/$s.exam.class.conf <<EOF
<VirtualHost *:80>
    ServerName   $s.exam.class
    DocumentRoot "/var/www/html/$s.exam.class"
    ErrorLog     "/var/log/httpd/$s.exam.class-error_log"
    CustomLog    "/var/log/httpd/$s.exam.class-access_log" common
</VirtualHost>
EOF
done
httpd -t
systemctl restart httpd
```

- **作用**：用迴圈一次產生三個設定檔（`<<EOF` 是 here-document，`$s` 會被代換）。手寫三個檔案也完全一樣，格式見 [[B1 Apache Web 與 VirtualHost]]。
- **結果**：`Syntax OK`。

### 10. `myid.php`（放在 Server2 的 `<EXPORT>/hello.exam.class/`）

先在 **Server2** 看題目有沒有預放；沒有就自己寫。依步驟 6 查到的表名 / 欄位填入：

```php
<?php
$pdo = new PDO('mysql:host=localhost;dbname=exam;charset=utf8', 'root', '<DBPASS>');
$row = $pdo->query('SELECT <欄位> FROM <表名> LIMIT 1')->fetch(PDO::FETCH_NUM);
echo $row[0];
?>
```

```bash
# @Server2
vi <EXPORT>/hello.exam.class/myid.php
chmod 644 <EXPORT>/hello.exam.class/myid.php
```

- **作用**：PHP 在 **Server1** 執行，所以 `host=localhost` 指的是 Server1 上的 MariaDB（正確）；檔案本身放在 Server2、經 NFS 讀取。
- 若資料庫裡沒有這個值（題目只要求顯示 `MYIDX`），最小版本：`<?php echo "MYIDX"; ?>`（X 換成代號）。

```bash
# @Server1 先測
php /var/www/html/hello.exam.class/myid.php        # MYIDX
curl -H 'Host: hello.exam.class' http://localhost/myid.php
```

## 第三部分：驗證（在 Server2）

### 11. 名稱對應

```bash
echo "<S1> web1.exam.class web2.exam.class hello.exam.class" >> /etc/hosts
getent hosts web1.exam.class
```

- **作用**：題目要求在 Server2 用網址連；沒有 DNS，所以用 `/etc/hosts`（想用 DNS 可參考 [[B8 DNS Server（bind）]]）。

### 12. 測試

```bash
curl http://web1.exam.class            # web1
curl http://web2.exam.class            # web2
curl http://hello.exam.class/myid.php  # MYIDX
```

### 13. 兩台重開機後再測一次

```bash
# 先重開 Server2（NFS 主機），再重開 Server1
reboot
# Server2 上：
curl http://web1.exam.class; curl http://web2.exam.class; curl http://hello.exam.class/myid.php
```

- 題目：「驗收前重開機後，請勿再登入系統」→ 所有東西必須開機自動恢復。

## 錯誤排除

| 症狀 | 檢查 |
|---|---|
| 全部 403 | Server1 `getsebool httpd_use_nfs` 是否 on；Server2 目錄/檔案是否 755/644 |
| 三個網址都顯示同一頁 | Server1 VirtualHost `ServerName` 打錯，或 Server2 `/etc/hosts` 沒寫 |
| `/var/www/html` 是空的 | NFS 沒掛上：`df -h /var/www/html`；Server2 防火牆 / exports |
| 重開機後 Server1 網站空白 | fstab 沒寫、沒加 `_netdev`，或 Server1 比 Server2 早開機 → Server1 上 `mount -a` |
| `myid.php` 顯示原始碼 | Server1 PHP 沒裝好 / httpd 沒重啟（[[B2 PHP 與資料庫模組]]） |
| `Access denied` / `Unknown database` | Server1 的 DB 密碼或資料庫名（[[B3 MariaDB 安裝密碼與備份還原]]） |

## 課堂版差異（Web 服務與 NFS 整合）

- 分享 `/web` 給單一主機：`/web 172.16.X.31(ro)`；首頁 `echo helloX > /web/index.html`。
- Server1 直接把 `/web` 掛到 `/var/www/html`，**不用 VirtualHost**，`curl http://localhost` → `helloX`。
- 其餘（fstab、`httpd_use_nfs`、防火牆）完全相同。
