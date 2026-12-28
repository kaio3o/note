---
tags: [Linux, 伺服器架設, Podman, WordPress, Dockerfile, Image]
source: https://hackmd.io/@ntub-class/B12EXeiufx
date: 2026-12-21
---

# WordPress 持久化、Dockerfile 與映像匯出匯入

> [!abstract] 這份筆記在講什麼
> 整理 2026-12-21 容器相關課程內容：WordPress 資料持久化實作、使用 Dockerfile 建立容器映像檔、映像匯出與匯入。
>
> 回到總目錄：[[伺服器架設與規劃]]。

原始頁面：[NTUB: Wordpress + 資料持久化](https://hackmd.io/@ntub-class/B12EXeiufx/%2FeRHCvf7rToGCKfk1OzbU_A)、[使用 Dockerfile 建立容器影象檔案](https://hackmd.io/@ntub-class/B12EXeiufx/%2FboRbPiaHRd2l9xK55ku1PA)、[映像匯出與匯入](https://hackmd.io/@ntub-class/B12EXeiufx/%2FHa6I57AJRs6YDuUV7cfn1w)

---

## NTUB: Wordpress + 資料持久化

> [!info]
> 這個練習在 server2 中實做, 在 Windows 驗證

建立 network 與 volume

```
root# podman network create --subnet=192.168.100.0/24 --gateway=192.168.100.254 net100
root# podman network ls
root# podman images
root# podman volume create db100
root# podman volume create web100
root# podman volume ls
```

啟動 db100 容器

```
root# podman run --name db100 -itd -v db100:/var/lib/mysql -e MYSQL_ROOT_PASSWORD=P@ssw0rd -e MYSQL_DATABASE=wordpress -e MYSQL_USER=wordpress -e MYSQL_PASSWORD=P@ssw0rd -e MYSQL_ALLOW_EMPTY_PASSWORD=no --network net100 mysql:8.0.33-debian
root# podman ps
```

確認資料庫狀態

```
root# podman exec -it db100 mysql -u root -p -h localhost
```

啟動 Container

```
root# podman run --name web100 -itd -p 8100:80 --network net100 -v web100:/var/www/html wordpress:php8.2-apache
root# podman ps

```

查看 Volume 內容

```
root# podman volume ls

root# ls -lh /var/lib/containers/storage/volumes/web100/_data/

root# ls -lh /var/lib/containers/storage/volumes/db100/_data/
```

> [!info]
> 在 Windows 確認初始化流程

@Windows

Firefox: http://{server2_ip}:8100

> 初次建立, 需執行初始化流程

@Server2

> [!info]
> 重建 Container

刪除所有 Container

```
root# podman ps
root# podman stop -a
root# podman rm -a
root# podman ps -a
```

確認 Volume 檔案存在

```
root# podman volume ls
root# ls -lh /var/lib/containers/storage/volumes/web100/_data/
root# ls -lh /var/lib/containers/storage/volumes/db100/_data/
```

啟動新 Container, 並使用原 Volume

```
root# podman run --name db100 -itd -v db100:/var/lib/mysql -e MYSQL_ROOT_PASSWORD=P@ssw0rd -e MYSQL_DATABASE=wordpress -e MYSQL_USER=wordpress -e MYSQL_PASSWORD=P@ssw0rd -e MYSQL_ALLOW_EMPTY_PASSWORD=no --network net100 mysql:8.0.33-debian
root# podman run --name web100 -itd -p 8100:80 --network net100 -v web100:/var/www/html wordpress:php8.2-apache
root# podman ps
```

> 在 Windows 中確認資料仍存在
> ![image](https://hackmd.io/_uploads/HyupbrLZ7e.png)

---

## 使用 Dockerfile 建立容器影象檔案

當官方映像不敷使用、或要把自寫程式與相依一起打包時，就需要自建映像。雖然「進容器手動裝好、再 `docker commit`」也能產出映像，但那是一次性的、無從追溯的做法。**Dockerfile** 把建置流程寫成一份可閱讀、可版控的腳本，這是業界標準做法。本節在 Server2 上說明。

### 為何用 Dockerfile，而非 commit

`podman commit` 能把一個容器目前的狀態存成映像，但有兩個致命缺點：

- **無從追溯**：別人（或三個月後的自己）拿到這個映像，看不出裡面到底裝了什麼、改了什麼。
- **難以重現與版控**：環境要微調時只能再開容器手動改一輪，無法像程式碼一樣 diff、review、回溯。

Dockerfile 用純文字描述「從哪個基底開始、裝什麼、複製什麼、啟動時跑什麼」，因此可以納入 Git 版控、可被 review、可在任何機器一致重建。**這是 commit 換不來的工程價值。**

### Dockerfile 常用指令

| 指令 | 作用 |
|------|------|
| `FROM` | 指定基底映像，Dockerfile 的第一道指令 |
| `RUN` | 建置時執行指令（如安裝套件），每個 `RUN` 多疊一層 |
| `COPY` | 把建置情境中的檔案／目錄複製進映像 |
| `ADD` | 類似 `COPY`，但能自動解壓 tar、可帶 URL（一般情境優先用 `COPY`） |
| `WORKDIR` | 設定後續指令與容器的預設工作目錄 |
| `ENV` | 設定環境變數 |
| `EXPOSE` | 宣告容器對外服務的埠（文件性質，仍需 `-p` 才真正發布） |
| `CMD` | 容器啟動時的預設指令，可被 `docker run` 後接的指令覆蓋 |
| `ENTRYPOINT` | 固定的進入點，不會被 `docker run` 後接指令覆蓋 |
| `VOLUME` | 宣告一個由容器外保存的掛載點 |

### 範例一：nginx 靜態網站映像

> [!info]
> 這個練習在 server2 執行

建立工作目錄與要放進映像的網站內容：

```
student$ mkdir -p ~/mysite/site && cd ~/mysite
student$ echo "<h1>my site built by Dockerfile</h1>" > site/index.html
```

編輯 Dockerfile（檔名固定為 `Dockerfile`）：

```
student$ vi Dockerfile
```

```dockerfile
FROM nginx:alpine

COPY ./site /usr/share/nginx/html

EXPOSE 80
```

`nginx:alpine` 以輕量的 Alpine Linux 為基底，體積遠小於一般映像；`COPY` 把網站內容放進 nginx 預設網頁根目錄；`EXPOSE 80` 宣告服務埠。建置映像（`-t` 指定名稱與標籤，結尾 `.` 是建置情境的路徑）：

```
student$ podman build -t mysite:v1 .
student$ podman images | grep mysite
```

啟動並驗證：

```
student$ podman run -itd --name web -p 8080:80 mysite:v1
student$ curl http://localhost:8080
<h1>my site built by Dockerfile</h1>
```

> Windows
> ![image](https://hackmd.io/_uploads/r1XZ6rI-Xx.png)


檢視映像的建置歷程與資訊：

```
student$ podman history mysite:v1        # 逐層對應 Dockerfile 的每道指令
student$ podman inspect mysite:v1 | grep -i -E "Cmd|Entrypoint|ExposedPorts" -A2
```

### 範例二：以 Ubuntu 基底安裝服務，體會 CMD 與 ENTRYPOINT

第二個範例從 `ubuntu:24.04` 出發，自行安裝 nginx，藉此示範 `RUN` 的合併與清理，以及 `CMD`／`ENTRYPOINT` 的差異：

```
student$ mkdir -p ~/webimg && cd ~/webimg
student$ mkdir site; echo '<h1>Hello Index</h1>' > site/index.html
```

```
student$ vi Dockerfile
```

```dockerfile
FROM ubuntu:24.04

# 合併成一個 RUN，並在同層清掉 apt 快取，避免快取殘留撐大映像
RUN apt-get update && \
    apt-get install -y nginx && \
    apt-get clean && \
    rm -rf /var/lib/apt/lists/*

ENV APP_NAME="myweb version 1"

COPY ./site /var/www/html

EXPOSE 80

CMD ["nginx", "-g", "daemon off;"]
```

```
student$ podman build -t myweb:1 .
student$ podman run -itd --name myweb -p 8084:80 myweb:1
student$ curl http://localhost:8084       # 看到 nginx 預設首頁
```

> @Windows
> ![image](https://hackmd.io/_uploads/rkg3y6BL-mg.png)


`nginx -g "daemon off;"` 讓 nginx 以前景執行，成為容器的 PID 1——呼應上午所學：**服務必須前景執行，容器才不會因為「前景沒有行程」而立刻結束**。

**CMD 與 ENTRYPOINT 的差異**，用一個對照就清楚：

```
student$ podman run -itd --name t1 myweb:1 bash    # CMD 被 bash 覆蓋
student$ podman ps -a | grep t1                     # 容器很快結束（bash 無互動即退出）
```

因為 `CMD` 只是「預設」指令，`podman run` 後接的 `bash` 會把它整個取代，於是 nginx 根本沒啟動。若希望某個程式是**固定進入點、不被覆蓋**，改用 `ENTRYPOINT`：把 Dockerfile 末行改成 `ENTRYPOINT ["nginx", "-g", "daemon off;"]` 後重建，`podman run ... myweb:1 bash` 時 `bash` 會被當成參數傳給 nginx，而非取代它。實務取捨：**固定不變的主程式用 `ENTRYPOINT`，可被覆蓋的預設參數用 `CMD`**，兩者也常搭配使用。


### 建置最佳實務

- **合併 RUN、同層清快取**：多道 `apt-get` 拆成多個 `RUN` 會多疊好幾層，且快取殘留在前層、後層刪不掉；合併成一個 `RUN` 並在結尾 `apt-get clean && rm -rf /var/lib/apt/lists/*`，能顯著縮小映像。
- **選精簡基底**：能用 `alpine`／`slim` 就別用完整版，映像愈小，拉取愈快、攻擊面愈小。
- **善用 `.dockerignore`**：在情境目錄放一個 `.dockerignore`，排除 `.git`、暫存檔等不該進映像的內容，避免把無關檔案（甚至機密）打包進去。
- **固定版本標籤**：`FROM nginx:alpine` 雖可用，正式環境建議釘到明確版本（如 `nginx:1.27-alpine`），確保重建結果一致。

### 實作練習

1. 依範例一撰寫 Dockerfile，建出 `mysite:v1` 靜態網站映像，啟動容器並 `curl` 驗證看到自訂首頁。
2. 依範例二建出 `myweb:1`，用 `podman run ... myweb:1 bash` 驗證 `CMD` 會被覆蓋導致服務未啟動；再把 `CMD` 改成 `ENTRYPOINT` 重建，比較行為差異。
3. 用 `podman history` 比較範例一（`nginx:alpine` 基底）與範例二（`ubuntu:24.04` 基底）兩個映像的層數與體積，說明為何精簡基底與合併 `RUN` 有助於縮小映像。

---

## 映像匯出與匯入

並非每台主機都能連上 Docker Hub。在封閉（離線）的網路環境中，映像必須能「打包成檔案、搬到另一台、再還原」。Docker 提供兩組搬移機制：針對**映像**的 `save`／`load`，與針對**容器檔案系統**的 `export`／`import`。

### save／load：搬移映像（保留分層與中繼資料）

> [!info]
> 這個練習在 server2 執行

`podman save` 把一份映像（含其所有層與中繼資料）匯出成 tar 檔，`podman load` 在另一台還原。這是搬移映像的標準做法。

以前一節建好的 `mysite:v1` 為例，匯出並壓縮：

```
student$ mkdir -p ~/images && cd ~/images
student$ podman save mysite:v1 -o mysite-v1.tar
student$ gzip mysite-v1.tar                       # 壓縮以利傳輸
student$ ls -lh mysite-v1.tar.gz
```

把檔案傳到另一台主機（此處示範傳給 Desktop，實務上是任何離線主機）：

```
student$ scp mysite-v1.tar.gz student@172.16.X.31:~/
```

> [!info]
> 這個練習在 server1 執行

在目的端還原（`podman load` 可直接吃壓縮檔）：

```
student$ gunzip mysite-v1.tar.gz
student$ podman load -i mysite-v1.tar
student$ podman images | grep mysite              # 映像連同原本的名稱與標籤一併還原
```

`load` 還原後，映像的 `repository:tag`、分層、`CMD`／`ENTRYPOINT` 等中繼資料都完整保留，可立即 `podman run`。

### export／import：搬移容器檔案系統（攤平、丟失中繼資料）

`podman export` 匯出的是「**某個容器當下的檔案系統**」，會把所有層攤平成單一層，且**不保留** `CMD`／`ENTRYPOINT`／`EXPOSE` 等中繼資料。`podman import` 還原時因此通常需要重新指定啟動指令。

`export`／`import` 的用途較特殊——例如想把一個容器當下狀態壓成乾淨的單層映像、或只想搬檔案系統。搬「映像」時，幾乎一律該用 `save`／`load`。

### 兩者取捨對照

| 面向 | save／load | export／import |
|------|-----------|----------------|
| 對象 | 映像（image） | 容器的檔案系統（container filesystem） |
| 分層 | 完整保留各層 | 攤平成單一層 |
| 中繼資料 | 保留 `CMD`／`ENTRYPOINT`／`EXPOSE` 等 | 丟失，需重設 |
| 標籤 | 連同 `repository:tag` 還原 | 需在 `import` 時自行命名 |
| 典型用途 | 離線搬移、備份映像 | 攤平容器狀態、只搬檔案系統 |

> [!info]
> **要搬映像就用 `save`／`load`；`export`／`import` 是特殊需求才動用。**

### 實作練習

1. 將 `mysite:v1` 以 `podman save` 匯出並 `gzip` 壓縮，記下檔案大小。
2. 刪除本機 `mysite:v1` 映像後，以 `podman load` 從 tar 還原，驗證映像的名稱、標籤都復原，且可直接 `podman run` 起來。
