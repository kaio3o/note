---
tags: [Linux, 上機考, Podman, Container, volume]
source: https://hackmd.io/@ntub-class/B12EXeiufx/%2FoUFygeF9RNW7FEL7A8yZ2A
---
# B9 Podman 容器 Web 服務與資料持久化

> [!abstract] 成果
> 用 Podman 跑 nginx 容器並把主機 port 對應進去、建立自訂網路讓容器用名稱互通、用 bind mount / volume 讓資料在刪除容器後仍保留；另含 Dockerfile 建映像與 save/load 搬移。
> 上一層：[[上機考題總覽]]｜進階：[[B10 Podman 部署 WordPress]]｜SELinux `:z`：[[B6 SELinux 常見處理]]

## 需要替換的值

| 寫法 | 意思 | 範例 |
|---|---|---|
| `<NAME>` | 容器名稱 | `myweb8080`、`web` |
| `<HPORT>` | 主機 port | `8080` |
| `<NET>` | 自訂網路名 | `net88` |
| `<HOSTDIR>` | 主機上要掛進去的目錄 | `/container/file`、`/srv/web` |

## 一、安裝與基本操作

```bash
dnf install -y podman
podman --version
podman pull nginx:latest
podman images
```

- **結果**：`podman images` 列出 `docker.io/library/nginx latest ...`。
- 名稱短寫（`nginx`）若跳出選單問要從哪個 registry 拉，選 `docker.io`。

| 指令 | 效果 |
|---|---|
| `podman run -it ubuntu:24.04 bash` | 互動執行，`exit` 後容器停止（bash 是 PID 1） |
| `podman run -itd --name lab1 rockylinux:9` | 背景執行 |
| `podman ps` / `podman ps -a` | 執行中 / 全部容器 |
| `podman exec -it lab1 bash` | 在容器內**另開**一個 bash，離開不影響容器 |
| `podman attach lab1` | 接回 PID 1，`exit` 會讓容器停止 |
| `podman logs -f web` | 看容器輸出 |
| `podman stop / start / rm / rm -f` | 停止 / 啟動 / 刪除 / 強制刪除 |
| `podman stop -a; podman rm -a` | 清空全部容器 |

## 二、Port 對應（讓外面連得到容器的網站）

```bash
podman run -itd --name <NAME> -p <HPORT>:80 nginx:latest
podman ps
curl http://localhost:<HPORT>/
```

- **作用**：`-p 主機:容器` 把主機 8080 轉到容器 80（podman 自動加 DNAT 規則，可用 `iptables -nvL -t nat | grep 8080` 或 `nft list ruleset | grep 8080` 看到）。
- **結果**：`PORTS` 欄 `0.0.0.0:8080->80/tcp`；`curl` 看到 Welcome to nginx。
- 外部連不到時再開防火牆：`firewall-cmd --permanent --add-port=<HPORT>/tcp; firewall-cmd --reload`。
- 第二個站：`podman run -itd --name myweb8081 -p 8081:80 nginx:latest`（同一個映像跑兩個容器）。

## 三、自訂網路（容器用名稱互通）

```bash
podman network create --subnet 192.168.88.0/24 --gateway 192.168.88.254 <NET>
podman network ls
podman run -itd --name lab1 --network <NET> rockylinux:9
podman run -itd --name lab2 --network <NET> rockylinux:9
podman exec lab1 ping -c 3 lab2          # 通：自訂網路有內建 DNS
podman inspect lab1 | grep -i ipaddress  # 192.168.88.x
```

- **結果**：同網路可用名稱 ping；不同網路的容器（例 `net66` 的 lab3）`ping lab1` → 名稱解析失敗。
- 預設網路 `podman` 沒有容器名稱 DNS，所以多容器服務一律建自訂網路（見 [[B10 Podman 部署 WordPress]]）。

## 四、資料持久化

刪除容器 = 容器可寫層一起刪除，裡面的檔案消失。解法：

### Bind mount（掛主機目錄）

```bash
mkdir -p <HOSTDIR>
echo "<h1>hello from host</h1>" > <HOSTDIR>/index.html
podman run -itd --name web -p 8080:80 -v <HOSTDIR>:/usr/share/nginx/html:Z nginx
curl http://localhost:8080/
```

- **作用**：`-v 主機目錄:容器目錄`；`:Z`/`:z` 讓 Podman 自動改 SELinux 標籤（`Z` 該容器專用、`z` 多容器共用），**沒加會 403 / Permission denied**。
- **驗證持久化**：主機改 `index.html` 立即生效；`podman rm -f web` 後用同參數重建，內容還在。

### Named volume（Podman 管理）

```bash
podman volume create webdata
podman volume inspect webdata         # Mountpoint: /var/lib/containers/storage/volumes/webdata/_data
podman run -itd --name web2 -p 8081:80 -v webdata:/usr/share/nginx/html nginx
ls /var/lib/containers/storage/volumes/webdata/_data
```

- 第一次掛入時會把映像內原本的內容（nginx 預設首頁）複製進 volume。
- 有容器使用中時 `podman volume rm` 會被拒，要先刪容器。

## 五、（補充）重開機後容器自動啟動

課程筆記沒教，但若題目要求「重開機後服務仍在」：

```bash
podman run -d --restart=always --name <NAME> -p <HPORT>:80 nginx
systemctl enable podman-restart.service
```

- **作用**：`podman-restart.service` 開機時會啟動所有 `--restart=always` 的容器。

## 六、Dockerfile 建映像、save/load 搬移

```bash
mkdir -p ~/mysite/site && cd ~/mysite
echo "<h1>my site built by Dockerfile</h1>" > site/index.html
cat > Dockerfile <<'EOF'
FROM nginx:alpine
COPY ./site /usr/share/nginx/html
EXPOSE 80
EOF
podman build -t mysite:v1 .
podman run -itd --name mysite -p 8082:80 mysite:v1
curl http://localhost:8082/
```

- `FROM` 基底、`COPY` 放檔案、`EXPOSE` 宣告 port、`CMD`/`ENTRYPOINT` 啟動指令（`CMD` 會被 `podman run ... 指令` 覆蓋）。

```bash
podman save mysite:v1 -o mysite-v1.tar      # 匯出映像（保留層與 tag）
podman rmi mysite:v1
podman load -i mysite-v1.tar                # 匯入
podman images | grep mysite
```

## 常見錯誤

| 症狀 | 原因 / 解法 |
|---|---|
| `toomanyrequests` | Docker Hub 拉取次數限制，稍後再試 |
| `address already in use` | 主機 port 被別的容器或 httpd 佔用 |
| 掛載目錄 Permission denied | 沒加 `:Z` / `:z` |
| 容器一啟動就 Exited | 前景沒有行程（例如 `podman run ubuntu` 沒加 `-it`） |
