---
tags: [Linux, 上機考, Apache, httpd, VirtualHost, firewalld]
source: https://hackmd.io/@ntub-class/B12EXeiufx/%2F4wLHTFTDSWCqQsDVlnWTWA
---
# B1 Apache Web 與 VirtualHost

> [!abstract] 成果
> 安裝並開機啟動 `httpd`，防火牆放行 80/tcp，能顯示自訂首頁；再用 **Name-based VirtualHost** 讓同一台主機依網址（`web1.xxx`、`web2.xxx`）顯示不同網站。
> 上一層：[[上機考題總覽]]｜下一步：[[B2 PHP 與資料庫模組]]｜SELinux 問題：[[B6 SELinux 常見處理]]｜組合題：[[C1 單機 LAMP 顯示考生代號]]、[[C2 雙機 Web 與 NFS 整合]]、[[C3 單機雙服務共用資料夾]]｜同類：[[B7 Nginx 與 VirtualHost]]

## 需要替換的值

| 寫法 | 意思 | 範例 |
|---|---|---|
| `<WEB_IP>` | 網站主機的 IP | 課堂 `172.16.X.32`；練習 2 `10.6.X.11` |
| `<SITE>` | 站台名稱（FQDN） | `web1.domainX.linux.class`、`web1.exam.class` |
| `<DOCROOT>` | 站台檔案目錄 | `/var/www/html/<SITE>` |
| `<TEXT>` | 首頁要顯示的字 | `web1`、`Hello web1` |

## 一、基本網站

### 1. 安裝、開機啟動

```bash
dnf install -y httpd
systemctl enable --now httpd
systemctl status httpd --no-pager
```

- **作用**：`enable` = 開機自動啟動，`--now` = 順便現在啟動。
- **結果**：`Active: active (running)`，`Loaded: ... enabled`。

### 2. 確認在聽 80 port、開防火牆

```bash
ss -ntulp | grep :80
firewall-cmd --permanent --add-service=http
firewall-cmd --reload
firewall-cmd --list-all | grep services
```

- **作用**：`ss -ntulp` 列出 TCP/UDP 聆聽中的 port 與程式；`--permanent` 寫入永久設定，`--reload` 讓它生效（兩個都要）。
- **結果**：`*:80 ... users:(("httpd",...))`；services 欄含 `http`。

### 3. 預設首頁

```bash
echo "Hello ServerX" > /var/www/html/index.html
curl http://localhost/
```

- **作用**：httpd 預設根目錄是 `/var/www/html/`，首頁檔是 `index.html`。
- **結果**：印出 `Hello ServerX`。從另一台驗證：`curl http://<WEB_IP>/`。

## 二、VirtualHost（多站台，同一個 IP）

原理：瀏覽器送出的 HTTP 標頭 `Host:` 帶著網址名稱，httpd 依 `ServerName` 決定給哪個站。

### 4. 寫站台設定檔

```bash
vi /etc/httpd/conf.d/<SITE>.conf
```

```apache
<VirtualHost *:80>
    ServerName   <SITE>
    DocumentRoot "/var/www/html/<SITE>"
    ErrorLog     "/var/log/httpd/<SITE>-error_log"
    CustomLog    "/var/log/httpd/<SITE>-access_log" common
</VirtualHost>
```

- **作用**：`/etc/httpd/conf.d/*.conf` 會被自動載入，一站一檔好除錯。`ServerName` = 網址名；`DocumentRoot` = 網站檔案位置。
- 也可以複製官方範例再改：`cp /usr/share/doc/httpd-core/httpd-vhosts.conf /etc/httpd/conf.d/<SITE>.conf`（範例有兩段，刪掉一段）。

### 5. 建目錄與首頁

```bash
mkdir -p /var/www/html/<SITE>
echo "<TEXT>" > /var/www/html/<SITE>/index.html
```

> [!tip] 第二個站：複製後取代字串
> ```bash
> cd /etc/httpd/conf.d/
> cp web1.exam.class.conf web2.exam.class.conf
> sed -i 's/web1/web2/g' web2.exam.class.conf
> mkdir -p /var/www/html/web2.exam.class
> echo web2 > /var/www/html/web2.exam.class/index.html
> ```

### 6. 檢查語法、重新啟動

```bash
httpd -t
systemctl restart httpd
```

- **結果**：`Syntax OK`。語法錯誤會指出哪個檔案第幾行。

### 7. 驗證

```bash
# 方法 A：不改 hosts，直接帶 Host 標頭（最快）
curl -H "Host: <SITE>" http://<WEB_IP>/

# 方法 B：用戶端寫 /etc/hosts 後用名稱連（題目要求的驗證方式通常是這個）
echo "<WEB_IP> <SITE>" >> /etc/hosts
curl http://<SITE>/
```

- **預期**：印出 `<TEXT>`。

## 常見錯誤

| 症狀 | 原因 / 解法 |
|---|---|
| 別台 `curl` 連不到（No route / timeout） | 防火牆沒開 http 或沒 `--reload` |
| 名稱連到的都是同一個站 | `/etc/hosts` 沒加、`ServerName` 打錯；名稱對不上時 httpd 會給**第一個** VirtualHost |
| 加了 VirtualHost 後 `curl http://IP/` 變成某站內容 | 正常：沒對到名稱就用第一個 VirtualHost |
| `403 Forbidden` | 目錄沒有首頁檔，或檔案權限 / SELinux 標籤不對 → `ls -lZ`、`restorecon -Rv /var/www/html`，見 [[B6 SELinux 常見處理]] |
| `systemctl restart httpd` 失敗 | `httpd -t` 看語法；`journalctl -xeu httpd` 看原因 |
