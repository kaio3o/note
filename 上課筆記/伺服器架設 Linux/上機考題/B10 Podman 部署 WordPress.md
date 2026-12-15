---
tags: [Linux, 上機考, Podman, WordPress, MySQL]
source: https://hackmd.io/@ntub-class/B12EXeiufx/%2Fz3dBdd6wQDOfsJl4zijohA
---
# B10 Podman 部署 WordPress

> [!abstract] 成果
> 在 server2 用兩個容器（`wordpress:php8.2-apache` + `mysql:8.0.33-debian`）放在同一個自訂網路，外部用 `http://server2_IP:8080` 完成 WordPress 安裝，資料表寫進 MySQL 容器。
> 上一層：[[上機考題總覽]]｜前置：[[B9 Podman 容器 Web 服務與資料持久化]]｜對照傳統安裝：[[C1 單機 LAMP 顯示考生代號]]

## 需要替換的值

| 寫法 | 意思 | 範例 |
|---|---|---|
| `<DBPASS>` | MySQL 密碼 | `P@ssw0rd` |
| `<NET>` | 自訂網路 | `net88` |
| `<S2_IP>` | server2 IP | `172.16.X.32` |

## 步驟（@server2）

### 1. 清空舊容器、拉映像

```bash
podman stop -a; podman rm -a
podman pull docker.io/library/wordpress:php8.2-apache
podman pull docker.io/library/mysql:8.0.33-debian
podman images
```

### 2. 建自訂網路

```bash
podman network create --subnet=192.168.88.0/24 --gateway=192.168.88.254 <NET>
```

- **作用**：讓 web 容器能用名稱 `db` 找到資料庫容器（自訂網路才有容器 DNS）。

### 3. 啟動資料庫容器

```bash
podman run --name db -itd --network <NET> \
  -e MYSQL_ROOT_PASSWORD=<DBPASS> \
  -e MYSQL_DATABASE=wordpress \
  -e MYSQL_USER=wordpress \
  -e MYSQL_PASSWORD=<DBPASS> \
  -v wp-db:/var/lib/mysql \
  mysql:8.0.33-debian
podman logs db | tail -3
```

- **作用**：`-e` 環境變數讓映像第一次啟動時自動建 root 密碼、`wordpress` 資料庫與帳號；`-v wp-db:/var/lib/mysql` 讓資料存在 volume（刪容器不會掉資料，原站沒加，屬加分）。
- **結果**：log 最後出現 `ready for connections`。

```bash
podman exec -it db mysql -u root -p'<DBPASS>' -e 'SHOW TABLES FROM wordpress;'
```

- 此時應為空（還沒安裝 WordPress）。

### 4. 啟動 WordPress 容器

```bash
podman run --name web -itd --network <NET> -p 8080:80 \
  -e WORDPRESS_DB_HOST=db \
  -e WORDPRESS_DB_USER=wordpress \
  -e WORDPRESS_DB_PASSWORD=<DBPASS> \
  -e WORDPRESS_DB_NAME=wordpress \
  wordpress:php8.2-apache
podman ps
```

- **作用**：`WORDPRESS_DB_HOST=db` 用容器名稱連資料庫。不帶這些 `-e` 也行，安裝畫面會要你手動填（Database Host 填 `db`）。
- 外部連不到時：`firewall-cmd --permanent --add-port=8080/tcp; firewall-cmd --reload`。

### 5. 完成安裝並驗證

1. 瀏覽器開 `http://<S2_IP>:8080` → 選語言 → 填網站標題、管理員帳密 → 安裝。
2. 檢查資料表：

```bash
podman exec -it db mysql -u root -p'<DBPASS>' -e 'SHOW TABLES FROM wordpress;'
```

- **預期**：12 張表（`wp_commentmeta` … `wp_users`）。

## 常見錯誤

| 症狀 | 原因 / 解法 |
|---|---|
| `Error establishing a database connection` | 兩個容器不在同網路、DB_HOST 不是 `db`、或 db 還沒 ready |
| 8080 被佔用 | 先刪掉 B9 練習的容器 |
| 重建容器後要重新安裝 | DB 沒掛 volume，資料隨容器刪除 |
