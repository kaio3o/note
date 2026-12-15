---
tags: [Linux, 上機考, Nginx, VirtualHost, php-fpm]
source: https://hackmd.io/@ntub-class/B12EXeiufx/%2FEq28Asp8QBGe5P75pdu4rA
---
# B7 Nginx 與 VirtualHost

> [!abstract] 成果
> 用 Nginx 取代 Apache 提供網站，設定多個 `server {}` 站台，並讓指定站台支援 PHP。
> 上一層：[[上機考題總覽]]｜對照 Apache 版：[[B1 Apache Web 與 VirtualHost]]｜PHP：[[B2 PHP 與資料庫模組]]

> [!warning] Nginx 與 httpd 不能同時聽 80
> 先 `systemctl disable --now httpd`（課堂甚至 `dnf remove httpd`），否則 nginx 啟動失敗：`bind() to 0.0.0.0:80 failed (98: Address already in use)`。

## 需要替換的值

| 寫法 | 意思 | 範例 |
|---|---|---|
| `<SITE>` | 站台名稱 | `serverX`、`web1.domainX.linux.class` |
| `<ROOT>` | 網站目錄 | `/var/www/html/<SITE>` |

## 步驟

### 1. 安裝、啟動、防火牆

```bash
systemctl disable --now httpd 2>/dev/null
dnf install -y nginx
systemctl enable --now nginx
firewall-cmd --permanent --add-service=http
firewall-cmd --reload
ss -ntulp | grep nginx
```

- **預設首頁位置**：`/usr/share/nginx/html/index.html`。
- **驗證**：`curl http://localhost/` 看到 nginx 預設頁。

### 2. 建站台設定

```bash
vi /etc/nginx/conf.d/<SITE>.conf
```

```nginx
server {
    listen 80;
    server_name <SITE>;
    root <ROOT>;
    index index.html index.php;
}
```

- **作用**：`server_name` 對應 Apache 的 `ServerName`；`root` 對應 `DocumentRoot`；`index` = 首頁檔名的搜尋順序（課堂範例故意寫 `home.html`，所以只有 `index.html` 的站會 403）。

```bash
mkdir -p <ROOT>
echo "Hello <SITE>" > <ROOT>/index.html
nginx -t
systemctl reload nginx
```

- **結果**：`nginx -t` → `syntax is ok`、`test is successful`。
- **驗證**：`curl -H "Host: <SITE>" http://localhost/`。

### 3. 讓站台支援 PHP

```bash
dnf install -y php-fpm
systemctl enable --now php-fpm
```

在該 `server {}` 內加入：

```nginx
    location ~ \.php$ {
        include        fastcgi_params;
        fastcgi_index  index.php;
        fastcgi_param  SCRIPT_FILENAME $document_root$fastcgi_script_name;
        fastcgi_pass   php-fpm;
    }
```

- **作用**：`.php` 請求交給 php-fpm。`php-fpm` 這個名稱是 EL9 在 `/etc/nginx/conf.d/php-fpm.conf` 預先定義好的 upstream（指向 `/run/php-fpm/www.sock`）。

```bash
nginx -t && systemctl reload nginx
echo '<?php phpinfo(); ?>' > <ROOT>/phpinfo.php
curl -s -H "Host: <SITE>" http://localhost/phpinfo.php | grep -i 'php version'
```

## 常見錯誤

| 症狀 | 原因 / 解法 |
|---|---|
| 啟動失敗 Address already in use | httpd 還在跑 |
| `403 Forbidden` | `index` 指定的首頁不存在，或 SELinux 標籤（`restorecon -Rv <ROOT>`） |
| `502 Bad Gateway` | php-fpm 沒啟動 |
| 改了設定沒效果 | 沒 `systemctl reload nginx` |
