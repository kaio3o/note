---
tags: [Linux, 上機考, PHP, php-fpm, pdo, mysqli]
source: https://hackmd.io/@ntub-class/B12EXeiufx/%2F_3N8j-icSoCubeJN0to8sw
---
# B2 PHP 與資料庫模組

> [!abstract] 成果
> 讓 Apache 能執行 `.php`（透過 **php-fpm**），並裝好 PHP 連資料庫的 **PDO** 與 **mysqli** 模組。
> 上一層：[[上機考題總覽]]｜前置：[[B1 Apache Web 與 VirtualHost]]｜搭配：[[B3 MariaDB 安裝密碼與備份還原]]｜組合題：[[C1 單機 LAMP 顯示考生代號]]、[[C2 雙機 Web 與 NFS 整合]]

## 觀念

- EL8/9 不再用 `mod_php`，而是 **php-fpm**（一個獨立服務）；httpd 收到 `.php` 請求就轉給 php-fpm 執行。
- 題目常見要求「PHP 連接資料庫 `pdo` 與 `mysqli` 模組」→ 兩個都由 `php-mysqlnd` 提供（它會帶入 `php-pdo`）。

## 需要替換的值

| 寫法 | 意思 |
|---|---|
| `<DOCROOT>` | 網站目錄，例 `/var/www/html` 或某個 VirtualHost 的目錄 |

## 步驟

### 1. 安裝 PHP 與模組

```bash
dnf install -y php php-fpm php-mysqlnd php-pdo
```

- **作用**：`php` 基本套件（含 httpd 用的設定）、`php-fpm` 執行引擎、`php-mysqlnd` 提供 `mysqli` 與 `pdo_mysql`、`php-pdo` PDO 核心。
- phpMyAdmin 另外需要：`php-mbstring php-json php-xml`。

### 2. 啟動並設定開機啟動

```bash
systemctl enable --now php-fpm
systemctl restart httpd
```

- **作用**：裝完 PHP 要重啟 httpd 才會載入 `/etc/httpd/conf.d/php.conf`（把 `.php` 交給 php-fpm）。
- 之後**每加裝 PHP 模組**，都要 `systemctl restart php-fpm`。

### 3. 驗證模組

```bash
php -m | grep -iE 'pdo|mysqli'
```

- **結果**：
  ```
  mysqli
  PDO
  pdo_mysql
  pdo_sqlite
  ```

### 4. 用網頁驗證 PHP 有被執行

```bash
echo '<?php phpinfo(); ?>' > <DOCROOT>/phpinfo.php
curl -s http://localhost/phpinfo.php | grep -iE 'pdo_mysql|mysqli' | head
```

- **預期**：有 HTML 輸出且找得到 `pdo_mysql`、`mysqli`。
- 若 `curl` 印出的是原始碼 `<?php phpinfo(); ?>` → PHP 沒被執行（httpd 沒重啟或 php-fpm 沒起來）。
- 驗證完建議刪掉：`rm -f <DOCROOT>/phpinfo.php`（phpinfo 會洩漏系統資訊）。

### 5.（課堂練習）JSON 測試頁

```php
<?php
$j = array(1, 2, 3, 4);
echo json_encode($j);
?>
```

`curl http://<站台>/jsontest.php` → `[1,2,3,4]`。

## 常見錯誤

| 症狀 | 原因 / 解法 |
|---|---|
| 瀏覽器下載 .php 檔或顯示原始碼 | 裝 PHP 後沒 `restart httpd` |
| `503 Service Unavailable` | php-fpm 沒啟動 → `systemctl enable --now php-fpm` |
| `Call to undefined function mysqli_connect()` / `could not find driver` | 沒裝 `php-mysqlnd`，或裝完沒 `restart php-fpm` |
| 重開機後 PHP 失效 | php-fpm 沒 `enable` |
