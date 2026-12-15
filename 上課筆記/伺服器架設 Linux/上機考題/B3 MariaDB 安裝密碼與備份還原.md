---
tags: [Linux, 上機考, MariaDB, mysql, mysqldump, 備份還原]
source: https://hackmd.io/@ntub-class/B12EXeiufx/%2FEyz4nCViTz-u73LWNuxY7w
---
# B3 MariaDB 安裝、密碼與備份還原

> [!abstract] 成果
> MariaDB 開機自動啟動，root 密碼為題目指定值，建立指定資料庫並用 `.sql` 備份檔還原；也會用 `mysqldump` 備份。
> 上一層：[[上機考題總覽]]｜搭配：[[B2 PHP 與資料庫模組]]｜組合題：[[C1 單機 LAMP 顯示考生代號]]、[[C2 雙機 Web 與 NFS 整合]]｜容器版：[[B10 Podman 部署 WordPress]]

## 題目長相

- 練習 1（server-2）：root 密碼 `P@ssw0rd`，建 `exam` 資料庫，還原 `/exam_resource/db_backup/*.sql`。
- 練習 2（Server1）：開機自動啟動，root 密碼 `exam`，建 `exam` 資料庫，還原 `/db-backup/db.sql`。

## 需要替換的值

| 寫法 | 意思 | 範例 |
|---|---|---|
| `<DBPASS>` | MariaDB root 密碼 | `P@ssw0rd`、`exam` |
| `<DB>` | 資料庫名稱 | `exam` |
| `<SQL>` | 備份檔路徑 | `/db-backup/db.sql`；練習 1 要先 `ls /exam_resource/db_backup/` 看檔名 |

> [!note] MariaDB 的 root ≠ 作業系統的 root
> 題目「不可改 root 密碼」指的是**作業系統** root；資料庫 root 密碼是題目要你設定的。

## 步驟

### 1. 安裝並開機啟動

```bash
dnf install -y mariadb-server
systemctl enable --now mariadb
systemctl status mariadb --no-pager
```

- **作用**：第一次啟動會在 `/var/lib/mysql/` 建立初始資料。
- **結果**：`active (running)`、`enabled`；`ss -ntlp | grep 3306` 看到 mariadbd。

### 2. 設定 root 密碼（擇一）

**方法 A：互動式（課堂教的）**

```bash
mysql_secure_installation
```

| 問題 | 回答 |
|---|---|
| Enter current password for root | 直接 Enter |
| Switch to unix_socket authentication | `n` |
| Change the root password? | `Y` → 輸入兩次 `<DBPASS>` |
| Remove anonymous users? | `Y` |
| Disallow root login remotely? | `Y` |
| Remove test database? | `Y` |
| Reload privilege tables now? | `Y` |

**方法 B：一行指令**

```bash
mysql -u root -e "ALTER USER 'root'@'localhost' IDENTIFIED BY '<DBPASS>'; FLUSH PRIVILEGES;"
```

**驗證**

```bash
mysql -u root -p'<DBPASS>' -e 'SELECT @@version;'
```

- **作用**：`-p` 與密碼之間**不能有空白**；密碼有 `@`、`!` 等符號時用單引號包起來。
- **結果**：印出版本號（例 `10.5.x-MariaDB`）；密碼錯會出現 `Access denied`。

### 3. 建資料庫並還原

```bash
grep -inE '^(create database|use )' <SQL>      # 先看備份檔有沒有自己指定資料庫
mysql -u root -p'<DBPASS>' -e 'CREATE DATABASE <DB>;'
mysql -u root -p'<DBPASS>' <DB> < <SQL>
```

- **作用**：
  - `grep`：若 `.sql` 裡有 `USE 其它庫;`，資料會被還原到別的庫，要注意。
  - `mysql ... <DB> < 檔案`：把 `.sql` 當標準輸入，在 `<DB>` 中逐行執行（= 還原）。
- **結果**：沒有輸出就是成功。

### 4. 驗證資料

```bash
mysql -u root -p'<DBPASS>' -e 'SHOW DATABASES;'
mysql -u root -p'<DBPASS>' <DB> -e 'SHOW TABLES;'
mysql -u root -p'<DBPASS>' <DB> -e 'SELECT * FROM <表名> LIMIT 5;'
```

- **預期**：`SHOW TABLES` 列出備份檔裡的資料表，`SELECT` 有資料。**記下表名與欄位**，寫 PHP 時要用（見 [[C1 單機 LAMP 顯示考生代號]]）。

## 備份（mysqldump）

```bash
mysqldump -u root -p'<DBPASS>' <DB> > /root/<DB>_$(date +%F).sql
ls -lh /root/*.sql
```

- **作用**：把整個資料庫匯出成 SQL 指令檔（建表 + 插入資料）。
- 還原到新庫：`CREATE DATABASE db2;` → `mysql -u root -p'<DBPASS>' db2 < 檔案.sql`。
- 可搭配 cron 每日自動備份（見 [[07 時間與系統排程]]）。

## 常用 SQL

```sql
SHOW DATABASES;
USE exam;
SHOW TABLES;
DESCRIBE 表名;                 -- 看欄位
SELECT user,host FROM mysql.user;
CREATE DATABASE classdb;  DROP DATABASE classdb;
```

## 常見錯誤

| 症狀 | 原因 / 解法 |
|---|---|
| `ERROR 1045 Access denied` | 密碼錯或 `-p` 後多了空白 |
| `ERROR 1049 Unknown database 'exam'` | 還原前沒先 `CREATE DATABASE` |
| `ERROR 2002 Can't connect ... socket` | mariadb 沒啟動 |
| 重開機後 DB 連不上 | 沒有 `enable` |
