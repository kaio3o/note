---
tags: [Linux, 上機考, 組合題, LAMP, Apache, PHP, MariaDB]
source: https://hackmd.io/@ntub-class/B12EXeiufx/%2FH5iKE2tkQm6V2jvg-4QtLg
---
# C1 單機 LAMP 顯示考生代號（練習 1 第 10 題）

> [!abstract] 成果
> **一台主機（server-2）同時跑 Apache + PHP + MariaDB**：用題目給的 `.sql` 還原資料庫，部署題目給的 `myid.php`（改第 11 行密碼），`curl http://serverX/myid.php` 輸出**自己的代號 X**，重開機後仍正常。
> 上一層：[[上機考題總覽]]
> 組成：[[A6 磁碟掛載與開機自動掛載]] → [[B3 MariaDB 安裝密碼與備份還原]] → [[B1 Apache Web 與 VirtualHost]] → [[B2 PHP 與資料庫模組]] →（出錯時）[[B6 SELinux 常見處理]]
> 兩台版本：[[C2 雙機 Web 與 NFS 整合]]

## 架構

```
server-2
 ├─ /dev/sdb → /exam_resource/        (A6，內含 db_backup/、ap_backup/)
 ├─ MariaDB  : root 密碼 P@ssw0rd、資料庫 exam ← 還原 .sql
 ├─ httpd    : 80/tcp，DocumentRoot /var/www/html
 └─ php-fpm  : php-mysqlnd(pdo, mysqli)
       └─ /var/www/html/myid.php ──查詢──▶ MariaDB exam
```

## 需要替換的值

| 寫法 | 意思 | 練習 1 的值 |
|---|---|---|
| `<DBPASS>` | MariaDB root 密碼 | `P@ssw0rd` |
| `<DB>` | 資料庫 | `exam` |
| `<SQL>` | 備份檔 | `/exam_resource/db_backup/` 底下的 `.sql`（`ls` 看檔名） |
| `<PHP_SRC>` | 題目給的程式 | `/exam_resource/ap_backup/myid.php` |
| `<HOSTNAME>` | 驗證用網址名 | `serverX`（X=代號） |
| `<MY_IP>` | server-2 IP | `192.168.X.12` |

## 步驟（全部在 server-2，root）

### 0. 前置：確認資料磁碟已掛好

```bash
df -h /exam_resource
ls -R /exam_resource | head
```

- 沒掛好先做 [[A6 磁碟掛載與開機自動掛載]]（**不要 mkfs**，裡面有題目檔案）。

### 1. 一次裝好所有套件

```bash
dnf install -y httpd php php-fpm php-mysqlnd php-pdo mariadb-server
```

- **作用**：Web（httpd）、PHP 執行（php、php-fpm）、PHP 連 DB 模組（php-mysqlnd 提供 mysqli + pdo_mysql）、資料庫（mariadb-server）。

### 2. 三個服務都設開機啟動並啟動

```bash
systemctl enable --now mariadb httpd php-fpm
systemctl is-enabled mariadb httpd php-fpm     # 三個 enabled
systemctl is-active  mariadb httpd php-fpm     # 三個 active
```

### 3. 防火牆放行 80/tcp

```bash
firewall-cmd --permanent --add-service=http
firewall-cmd --reload
firewall-cmd --list-services            # 含 http
```

### 4. 資料庫：設密碼、建庫、還原

```bash
mysql_secure_installation                         # 依 B3 表格回答，root 密碼設 <DBPASS>
ls /exam_resource/db_backup/
mysql -u root -p'<DBPASS>' -e 'CREATE DATABASE <DB>;'
mysql -u root -p'<DBPASS>' <DB> < <SQL>
mysql -u root -p'<DBPASS>' <DB> -e 'SHOW TABLES;'
```

- **預期**：`SHOW TABLES` 列出資料表。順便 `SELECT * FROM 表名;` 看一下是否有你的代號相關資料。
- 細節與錯誤排除見 [[B3 MariaDB 安裝密碼與備份還原]]。

### 5. 先讀懂題目給的 PHP

```bash
cat -n <PHP_SRC>
```

- **看什麼**：連線用的 `$host`（`localhost` 還是 `127.0.0.1`）、`$user`、`$db`（應該是 `exam`）、第 11 行 `$pass`、查詢哪張表。若 `$db` 或 `$user` 跟你建的不同，以題目程式為準調整資料庫。

### 6. 部署到網站目錄並改第 11 行

```bash
cp <PHP_SRC> /var/www/html/myid.php
sed -i "11s/.*/\$pass = '<DBPASS>';/" /var/www/html/myid.php
sed -n '11p' /var/www/html/myid.php
```

- **作用**：
  - 用 `cp`（不是 `mv`）：新檔會自動拿到 `/var/www/html` 的 SELinux 標籤 `httpd_sys_content_t`；`mv` 會帶著舊標籤 → 403。
  - `sed -i "11s/.*/新內容/"`：把第 11 行整行換掉；`\$` 是讓 shell 不要把 `$pass` 當變數。
- **結果**：`sed -n '11p'` 印出 `$pass = 'P@ssw0rd';`。
- 不想用 sed：`vi /var/www/html/myid.php` → 輸入 `:11` 跳到第 11 行修改。

```bash
ls -lZ /var/www/html/myid.php      # 應為 httpd_sys_content_t、權限 644
```

### 7. 分段驗證（由內而外，哪段壞一看就知道）

```bash
php /var/www/html/myid.php                 # ① 不經 web，直接跑 PHP：應輸出 X
curl http://localhost/myid.php             # ② 經過 httpd + php-fpm：應輸出 X
getent hosts <HOSTNAME> || echo "<MY_IP> <HOSTNAME>" >> /etc/hosts
curl http://<HOSTNAME>/myid.php            # ③ 題目指定的驗證方式：應輸出 X
```

- ① 失敗 → 問題在 DB 或 PHP 程式（密碼、資料庫名、模組）。
- ① 成功、② 失敗 → 問題在 httpd / php-fpm / SELinux。
- ③ 失敗但 ② 成功 → 名稱解析問題（`/etc/hosts`）。

### 8. 重開機驗收

```bash
reboot
curl http://<HOSTNAME>/myid.php
```

## 錯誤排除

| 畫面 / 訊息 | 原因 | 解法 |
|---|---|---|
| 顯示 PHP 原始碼 | PHP 沒被執行 | 裝 php 後 `systemctl restart httpd`，確認 php-fpm active |
| 空白頁 / 500 | PHP 執行錯誤 | `tail /var/log/php-fpm/www-error.log`、`tail /var/log/httpd/error_log` |
| `could not find driver` | 沒有 pdo_mysql | `dnf install -y php-mysqlnd && systemctl restart php-fpm` |
| `Access denied for user 'root'@'localhost'` | 第 11 行密碼與 DB 密碼不同 | 對照 `<DBPASS>` |
| `Unknown database 'exam'` | 沒建庫或還原到別的庫 | B3 步驟 3 |
| `SQLSTATE[HY000] [2002] Permission denied` | PHP 用 TCP（`127.0.0.1`）連 DB 被 SELinux 擋 | `setsebool -P httpd_can_network_connect_db on` |
| `403 Forbidden` | 檔案標籤 / 權限 | `restorecon -v /var/www/html/myid.php`、`chmod 644` |
| 重開機後失效 | 服務沒 enable / 磁碟沒寫 fstab | 步驟 2、A6 |
