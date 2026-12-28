---
tags: [Linux, 伺服器架設, 期末考, Podman, Docker, ShellScript, 變化題]
source: https://hackmd.io/@ntub-class/B12EXeiufx
date: 2026-12-28
---

# 期末考加考預測｜Podman / Docker 與 Shell Script 變化題

> [!abstract] 這份筆記在幹嘛？
> 根據老師 12 月講義（[[16 容器基礎與 Podman 操作]]、[[17 Podman 網路、WordPress 與資料持久化]]、[[18 WordPress 持久化、Dockerfile 與映像匯出匯入]]、[[19 Shell Script 入門與流程控制]]）與 [[20 114 期末考實機考古題與評分]] 的出題風格，整理出**考試最可能加考的題型**。
> - **考題就算改名字、改 Port、改網段、改條件**，你只要對照 `<標記>` 換掉就好。
> - 指令以講義為主；講義沒教、但考試可能用到的，會標 **【補充】**。
> - 網路、帳號、NFS、網站這些題目的變化，看 [[23 期末考變化題_零基礎對照手冊]]。

---

## ⚠️ 考試可能會變的項目（統一標記）

| 標記 | 代表什麼 | 範例 |
|---|---|---|
| `<X>` | 你的考試 ID（數字） | `5`、`12` |
| `<容器名>` | 題目指定的容器名稱 | `myweb`、`web`、`db`、`web100` |
| `<映像名>` | 題目指定的映像檔（Image） | `nginx:latest`、`nginx:alpine`、`wordpress:php8.2-apache` |
| `<主機埠>` | 外面（實體機／另一台 Server）連進來的 Port | `8080`、`8100`、`8084` |
| `<容器埠>` | 容器裡面服務原本的 Port | `80`（網頁）、`3306`（MySQL） |
| `<網路名>` | Podman 自訂網路名稱 | `labnet`、`net100` |
| `<網段>` | 自訂網路的網段與閘道 | `192.168.100.0/24` / `192.168.100.254` |
| `<Volume名>` | Podman Named Volume 名稱 | `webdata`、`db100`、`web100` |
| `<主機目錄>` | 實體機要掛進容器的資料夾 | `/exam_web`、`~/site` |
| `<腳本路徑>` | Shell Script 檔案位置 | `/usr/local/bin/exam_check_disk` |

> [!tip] Docker 和 Podman 怎麼切換？
> **講義上的指令幾乎 100% 一樣！**
> 考試如果改成考 Docker，**只要把下面的 `podman` 換成 `docker`** 就好了（例如 `podman ps` → `docker ps`、`podman run` → `docker run`）。
> 差別：Rocky Linux 9 內建的是 **Podman**，不用啟動服務；Docker 要先 `systemctl enable --now docker`。

---

# Part A：Podman / Docker 加考預測

## 先看懂：容器是什麼？

| 名詞 | 白話 |
|---|---|
| **映像（Image）** | 安裝光碟。只是範本，不會自己執行 |
| **容器（Container）** | 用光碟裝好、正在跑的小電腦。同一片光碟可以裝很多台 |
| **Port 對應** `-p` | 從主機開一道門通到容器裡 |
| **Volume** `-v` | 外接硬碟。容器刪掉，裡面的資料還在 |
| **網路** `--network` | 同一條網路線上的容器才能互相用名稱找到對方 |

**考試幾乎都在考這一行，會拆就會改：**

```bash
podman run -itd --name myweb -p 8080:80 -v /srv/web:/usr/share/nginx/html:Z --network labnet nginx:alpine
```

| 片段 | 意思 | 題目怎麼說 |
|---|---|---|
| `-itd` | 在背景一直跑 | 「啟動容器」 |
| `--name myweb` | 取名字 | 「容器名稱為 myweb」 |
| `-p 8080:80` | **主機** 8080 → **容器** 80 | 「使用 8080 連入」 |
| `-v 主機目錄:容器目錄` | 把主機資料夾接進去 | 「將 … 掛載到 …」「資料需保留」 |
| `--network labnet` | 接到哪個網路 | 「使用 labnet 網路」 |
| `-e 名稱=值` | 設定密碼、資料庫名等 | 「環境變數」「root 密碼為 …」 |
| `nginx:alpine` | 用哪個映像，**一定放最後** | 「使用 nginx:alpine」 |

> [!warning] 打錯了怎麼辦？
> 容器建立後不能改 `-p`、`-v`、`-e`。直接刪掉重建：`podman rm -f <容器名>`，再重打一次 `podman run`。

## 題型 A1：安裝 Podman 與拉取映像

> **📍 執行主機：題目指定的主機（通常 Server1 或 Server2）｜身分：`root`**

```bash
dnf install -y podman
podman --version
podman pull <映像名>
podman images
```

**預期畫面：**
- `podman images` 列表裡看得到剛剛拉下來的 `<映像名>`。

> [!tip] `pull` 時跳出選單，或拉不下來
> - 跳出 `Please select an image` → 用方向鍵選 **`docker.io/...`** 那行，按 Enter。也可以直接寫完整名稱：`podman pull docker.io/library/nginx:alpine`。
> - 出現 `toomanyrequests` → Docker Hub 限制下載次數，等一下再試。
> - 題目給的是 `.tar` 檔 → 不用 `pull`，執行 `podman load -i <檔名>.tar`。

**💡 如果題目改考這些：**
| 題目要求 | 你要改用的指令 |
|---|---|
| 搜尋映像 | `podman search <關鍵字>` |
| 替映像改標籤（tag） | `podman tag <舊映像名>:<舊標籤> <新映像名>:<新標籤>` |
| 刪除某個映像 | `podman rmi <映像名>` |
| 查看映像分層歷史 | `podman history <映像名>` |
| 查看映像／容器詳細設定 | `podman inspect <映像或容器名>` |

---

## 題型 A2：啟動常駐 Web 容器 + Port 對應（最常考！）

> **📍 執行主機：題目指定的主機｜身分：`root`**

**① 先開防火牆（讓另一台主機連得進來）：**

```bash
firewall-cmd --permanent --add-port=<主機埠>/tcp
firewall-cmd --reload
```

**② 再啟動容器：**

```bash
podman run -itd --name <容器名> -p <主機埠>:<容器埠> <映像名>
podman ps
```

> [!warning] 為什麼先開防火牆？
> `firewall-cmd --reload` 可能會清掉容器的 Port 轉送規則，變成「剛剛還能連，reload 後就連不到」。如果容器已經在跑才 reload，補這行就好【補充】：
> ```bash
> podman network reload --all
> ```

**③ 驗證（先在本機，再到另一台 Server 用 `http://<這台的IP>:<主機埠>` 試一次）：**

```bash
curl -s http://localhost:<主機埠>
```

**預期畫面：**
- `podman ps` 的 `STATUS` 顯示 **`Up ...`**，`PORTS` 顯示 `0.0.0.0:<主機埠>-><容器埠>/tcp`。
- `curl` 會印出網頁 HTML（例如 Nginx 歡迎頁或指定文字）。

**💡 常見變化：**
| 題目要求 | 改哪裡 |
|---|---|
| 「用 8080 對應容器 80」 | `-p 8080:80`（**永遠是 外面:裡面**） |
| 「改容器裡的網頁首頁」 | `podman exec <容器名> sh -c 'echo "Hello <X>" > /usr/share/nginx/html/index.html'` |
| 「進入容器操作」 | `podman exec -it <容器名> bash`；出現 `bash: not found`（alpine 映像）就改成 `sh` |
| 「複製檔案進容器」【補充】 | `podman cp <主機檔案> <容器名>:<容器路徑>` |
| 「停止並刪除容器」 | `podman rm -f <容器名>`（或先 `podman stop <容器名>` 再 `podman rm <容器名>`） |
| 「看容器執行日誌（排錯）」 | `podman logs <容器名>` |
| 「看容器裡跑什麼行程」 | `podman top <容器名>` |

---

## 題型 A2-2：重開機後容器要自動啟動【補充】

> **為什麼要會：** 期末考驗收前會**重開機，而且不能再登入**。容器預設**不會**自己啟動，這題就可能整題沒分。

啟動容器時多加 `--restart=always`，再打開負責開機啟動的服務（以 `root` 執行）：

```bash
systemctl enable podman-restart
podman run -itd --name <容器名> --restart=always -p <主機埠>:<容器埠> <映像名>
```

已經建好的容器沒加這個參數 → `podman rm -f <容器名>` 刪掉重建（資料要先放在 Volume 或主機目錄，見題型 A4）。

**驗證：** `reboot` 之後登入，直接執行 `podman ps`，`STATUS` 應該是 `Up`。

> 下面 A3～A6 的 `podman run` 也一樣，題目要求重開機後還能用，就都加上 `--restart=always`。

---

## 題型 A3：建立自訂網路與容器互通

> **📍 執行主機：題目指定的主機｜身分：`root`**

**① 建立自訂網路（有指定網段才加 `--subnet` / `--gateway`）：**

```bash
podman network create --subnet=<網段> --gateway=<閘道> <網路名>
podman network ls
```

（若題目**沒指定**網段，只要：`podman network create <網路名>`）

**② 啟動容器時加上 `--network <網路名>`：**

```bash
podman run -itd --name <容器1> --network <網路名> <映像名>
podman run -itd --name <容器2> --network <網路名> <映像名>
```

> [!warning] 要用 `ping` 測試，就別選 `nginx:latest`
> `nginx:latest` 裡面**沒有 `ping`**，會出現 `executable file not found`，這不代表網路壞掉。
> 題目沒指定映像時用講義的 `rockylinux:9`。題目指定 `nginx:latest` 時，改用這行測試：
> `podman exec <容器1> curl -s http://<容器2>`

**③ 驗證（在同一個自訂網路裡，可以直接 ping 容器名稱）：**

```bash
podman exec <容器1> ping -c 3 <容器2>
podman inspect <容器1> | grep -i ipaddress
```

**💡 常見變化：**

| 題目要求 | 怎麼做 |
|---|---|
| 「兩組容器**不能**互通」 | 建兩個網路，各接各的。跨網路 `ping` 名稱失敗就是**正確結果** |
| 「容器要有固定 IP」【補充】 | `podman run` 加 `--ip <IP>`，IP 要在該網路的網段內 |
| 「查網路的網段」 | `podman network inspect <網路名>` |
| 「刪除網路」 | 先刪掉使用它的容器，再 `podman network rm <網路名>` |

---

## 題型 A4：資料持久化（綁定主機目錄 vs Named Volume）

> **📍 考試最愛考的驗證方式：「把容器刪掉重建，檔案或資料還在不在！」**

### 做法 1：Bind Mount（掛載主機上的指定資料夾）

題目說「把主機的 `/xxx/yyy` 掛載到容器的 `/usr/share/nginx/html`」：

```bash
mkdir -p <主機目錄>
echo "<h1>Hello <X></h1>" > <主機目錄>/index.html

podman run -itd --name <容器名> -p <主機埠>:80 -v <主機目錄>:/usr/share/nginx/html:Z <映像名>
```

> [!warning] `:Z` 不要漏！
> 在 Rocky Linux 9 上有開 SELinux，掛載主機目錄到容器時，後面加 **`:Z`**，不然網頁常常會出現 **403 Forbidden**！

### 做法 2：Named Volume（由 Podman 託管的 Volume）

題目說「建立一個名為 `webdata` 的 volume，掛載到容器的 `/var/www/html`」：

```bash
podman volume create <Volume名>
podman volume ls

podman run -itd --name <容器名> -p <主機埠>:80 -v <Volume名>:/var/www/html <映像名>
```

**驗證「刪掉容器資料還在」：**

```bash
podman rm -f <容器名>
podman volume ls
podman run -itd --name <容器名> -p <主機埠>:80 -v <Volume名>:/var/www/html <映像名>
```

---

### 容器裡的目錄要填什麼？

| 映像 | 網頁／資料放在容器的哪裡 | 容器埠 |
|---|---|---|
| `nginx` | `/usr/share/nginx/html` | `80` |
| `wordpress:php8.2-apache` | `/var/www/html` | `80` |
| `mysql`、`mariadb` | `/var/lib/mysql` | `3306` |
| `httpd`【補充】 | `/usr/local/apache2/htdocs` | `80` |

> 題目要求容器「只能讀」主機目錄：把 `:Z` 改成 `:ro,Z`。
> 兩個容器共用同一個主機目錄：用小寫 `:z`。大寫 `:Z` 只給一個容器用。

---

## 題型 A5：WordPress + MySQL 雙容器（含網路 + 資料持久化）

> **📍 完整對齊講義 `NTUB: Wordpress + 資料持久化`**

```bash
# 1. 建自訂網路
podman network create --subnet=192.168.100.0/24 --gateway=192.168.100.254 net100

# 2. 建兩個 Volume（資料庫一個、網頁一個）
podman volume create db100
podman volume create web100

# 3. 啟動 MySQL 容器（注意名稱 db100 要跟下面 WORDPRESS_DB_HOST 一樣！）
podman run --name db100 -itd \
  -v db100:/var/lib/mysql \
  -e MYSQL_ROOT_PASSWORD=<root密碼> \
  -e MYSQL_DATABASE=<資料庫名> \
  --network net100 \
  mysql:8.0.33-debian

# 4. 啟動 WordPress 容器
podman run --name web100 -itd \
  -p <主機埠>:80 \
  --network net100 \
  -v web100:/var/www/html \
  -e WORDPRESS_DB_HOST=db100 \
  -e WORDPRESS_DB_USER=root \
  -e WORDPRESS_DB_PASSWORD=<root密碼> \
  -e WORDPRESS_DB_NAME=<資料庫名> \
  wordpress:php8.2-apache

# 5. 確認兩個容器都是 Up
podman ps
```

**驗證：**

```bash
curl -sIL http://localhost:<主機埠> | grep HTTP
podman exec -it db100 mysql -u root -p -h localhost -e "show databases;"
```

- 第 1 行最後應該看到 `200`。剛啟動時資料庫還沒準備好，會看到 `500`，**等 30 秒再試**。
- 第 2 行輸入 `<root密碼>`，要看得到 `<資料庫名>`。
- 用瀏覽器開 `http://<主機IP>:<主機埠>`，會看到 WordPress 安裝畫面。

> 講義啟動 WordPress 時沒有加 `WORDPRESS_DB_...`，所以要在網頁上手動填資料庫主機、帳號、密碼。這裡先用 `-e` 填好，結果一樣。

> **💡 考題變化只會改這些：**
> - 網路名 `net100` / 網段 `192.168.100.0/24`
> - 容器名 `db100`、`web100`（記得 `WORDPRESS_DB_HOST` 要跟資料庫容器名**完全一樣**）
> - 外部 Port `<主機埠>`（別忘了開防火牆！）
> - 資料庫密碼、資料庫名稱、Volume 名稱

---

## 題型 A6：Dockerfile 建映像 + 匯出／匯入

### 建置 Dockerfile

> **📍 執行主機：題目指定的主機｜身分：`root`**

```bash
mkdir -p ~/myimage/site
cd ~/myimage
echo "<h1>My Site <X></h1>" > site/index.html
vi Dockerfile
```

👉 按 `i`，依題目需求貼上（以下是講義最常用的 Nginx 靜態網站範例）：

```dockerfile
FROM nginx:alpine
COPY ./site /usr/share/nginx/html
EXPOSE 80
```

存檔離開（`Esc` → `:wq` → Enter），開始建置並啟動（**注意最後有一個點 `.`**）：

```bash
podman build -t <新映像名>:<標籤> .
podman images | grep <新映像名>
podman run -itd --name <容器名> -p <主機埠>:80 <新映像名>:<標籤>
```

> [!tip] 記得 `CMD` 與 `ENTRYPOINT` 的差別（講義有特別強調！）
> - **`CMD ["nginx", "-g", "daemon off;"]`**：預設啟動指令，若 `podman run ... <映像名> bash` 後面接其他指令，`CMD` **會被覆蓋**。
> - **`ENTRYPOINT`**：固定進入點，不容易被覆蓋。

### 匯出／匯入映像（`save` / `load`）

```bash
# 匯出成 tar 檔
podman save <映像名>:<標籤> -o <檔名>.tar

# 在另一台（或刪除原本映像後）匯入
podman load -i <檔名>.tar
podman images
```

---

**💡 題目改考這些：**

| 題目要求 | 怎麼做 |
|---|---|
| 「映像檔要壓縮」 | `gzip <檔名>.tar`；匯入前先 `gunzip <檔名>.tar.gz` |
| 「傳到另一台 Server」 | `scp <檔名>.tar root@10.8.<X>.12:/root/` |
| 「匯出**容器**」（不是映像） | `podman export <容器名> -o <檔名>.tar`，匯入用 `podman import <檔名>.tar <新映像名>:<標籤>` |
| 「把改過的容器存成映像」 | `podman commit <容器名> <新映像名>:<標籤>` |
| 「用 `ubuntu:24.04` 自己裝 nginx」 | 照抄 [[18 WordPress 持久化、Dockerfile 與映像匯出匯入]] 的範例二 |

**Dockerfile 每行的意思：** `FROM` 從哪個映像開始、`RUN` 建置時執行指令、`COPY` 把檔案放進去、`WORKDIR` 切換目錄、`ENV` 設環境變數、`EXPOSE` 註明用哪個埠、`CMD` 啟動時跑什麼。

---

## 容器題卡住時先看這裡

第一步永遠是 `podman ps -a` 看狀態，第二步是 `podman logs <容器名>` 看原因。

| 看到什麼 | 原因 | 怎麼辦 |
|---|---|---|
| `name "xxx" is already in use` | 同名容器還在（可能是停止的） | `podman rm -f <容器名>` 再重建 |
| `address already in use` | 主機的 Port 被佔用 | `ss -ntlp \| grep :<主機埠>` 看是誰，例如 `httpd` 佔了 80 |
| 狀態是 `Exited` | 主程式結束了，或 `-e` 沒給 | 看 `podman logs`；MySQL 常是漏了 `MYSQL_ROOT_PASSWORD` |
| 本機連得到，別台連不到 | 防火牆 | 開 Port，再 `podman network reload --all` |
| 網頁 403 | SELinux 或目錄是空的 | 掛載加 `:Z`；確認有 `index.html` |
| `image is in use by a container` | 還有容器用這個映像 | 先刪容器，再 `podman rmi` |
| 改了 MySQL 密碼卻沒用 | 舊 Volume 裡已有舊密碼 | **確定資料不要了**才 `podman volume rm <Volume名>` 重建 |

---

# Part B：Shell Script 變化題與除錯速查

老師第 19 章教過的東西就這些，考題**應該不會離這個範圍太遠**。

## 0. 先看懂：腳本怎麼做出來、怎麼跑

腳本就是「把一堆指令寫在檔案裡，一次跑完」。每次都是這 4 步：

```bash
vi <腳本路徑>          # 1. 寫內容（按 i 輸入，Esc 後 :wq 存檔）
bash -n <腳本路徑>     # 2. 檢查語法，沒有輸出就是沒錯
chmod +x <腳本路徑>    # 3. 加上執行權限
<腳本路徑>             # 4. 執行
```

| 寫法 | 意思 |
|---|---|
| `x=5` | 把 5 存進 `x`。**`=` 左右不能有空白** |
| `${x}` | 拿出 `x` 的內容 |
| `"${x}"` | 內容可能有空白時，要用雙引號包起來 |
| `$(指令)` | 拿指令的輸出結果 |
| `$((1 + 2))` | 算數學，只能算整數 |
| `$1`、`$2` | 執行時後面接的第 1、2 個字，例如 `./a.sh tony` 的 `$1` 是 `tony` |
| `$?` | 上一個指令的結果，`0` 是成功 |
| `# 文字` | 註解，不會執行 |

> 腳本放在 `/usr/local/bin/`，就可以直接打檔名執行，不用打完整路徑。

## 1. 遇到「除錯題」時的檢查表（照順序看）

先檢查語法，再跑一次並顯示每一步【補充】：

```bash
bash -n <腳本路徑>
bash -x <腳本路徑>
```

- `bash -n` 會印出 `line 8: syntax error ...`。**真正的錯常在那一行或上一行**；如果說 `unexpected end of file`，就是少了 `fi`、`done`、`esac` 或引號。
- 語法沒錯但結果不對，看 `bash -x`：每行 `+` 後面就是實際執行的內容，可以看出變數是不是空的。

| 順序 | 常見 Bug | 錯誤寫法 | 正確寫法 |
|---|---|---|---|
| 1 | 忘記加執行權限 | 直接跑出現 `Permission denied` | `chmod +x <腳本路徑>` |
| 2 | `for` / `if` 同一行少分號 `;` | `for d in ${dir} do` | `for d in ${dir}; do` |
| 3 | `if` 同一行少分號 `;` | `if [ ${x} -eq 1 ] then` | `if [ ${x} -eq 1 ]; then` |
| 4 | `[ ]` 裡面少空白 | `[${x} -eq 1]` 或 `[ ${x} -eq 1]` | `[ ${x} -eq 1 ]`（前後都要空白！） |
| 5 | 結尾沒關起來 | `if` 沒寫 `fi` / `for` 沒寫 `done` / `case` 沒寫 `esac` | 補上 `fi` / `done` / `esac` |
| 6 | 變數名稱大小寫打錯 | 上面寫 `g`，下面寫 `$G` | 統一小寫 `$g` |
| 7 | `=` 左右有空白 | `x = 1` | `x=1` |
| 8 | 取變數忘記 `$` | `echo x` | `echo ${x}` |
| 9 | 引號沒有成對 | `echo "hello` | `echo "hello"` |
| 10 | 用單引號包變數 | `echo '${x}'` 會原樣印出 | `echo "${x}"` |
| 11 | `case` 每段少了 `;;` | `1) echo a` | `1) echo a ;;` |
| 12 | `while` 忘記加 1，停不下來 | 沒有 `((c++))` | 補上 `((c++))`；先按 `Ctrl + C` 中斷 |
| 13 | 比較方式用錯 | `[ "${x}" -eq "abc" ]` | 文字用 `==`，數字用 `-eq` |

> [!note] 檢查開頭有沒有 `#!/bin/bash`
> 第 1 行一定要寫 `#!/bin/bash`，前面不能有空行或空白。

---

## 2. 數字比較 vs 字串比較（超容易搞混！）

| 意思 | 整數比較（用英文縮寫） | 字串比較（用符號） |
|---|---|---|
| 等於 | `-eq` | `==`（或 `=`） |
| 不等於 | `-ne` | `!=` |
| 大於 | `-gt` | — |
| 大於等於 | `-ge` | — |
| 小於 | `-lt` | — |
| 小於等於 | `-le` | — |

**整數 `if` 範本：**

```bash
#!/bin/bash
x=1
if [ ${x} -eq 1 ]; then
    echo "yes"
else
    echo "no"
fi
```

**字串 `if` 範本（記得加雙引號 `"..."`）：**

```bash
#!/bin/bash
x="a"
if [ "${x}" == "a" ]; then
    echo "hello a"
elif [ "${x}" == "b" ]; then
    echo "hello b"
else
    echo "other"
fi
```

---

## 3. 迴圈變化範本（`for` / `while`）

**① `for` 迴圈 + `continue` / `break`：**

```bash
#!/bin/bash
for d in 1 2 3 4 5; do
    if [ ${d} -eq 3 ]; then
        continue      # 跳過這次（不印 3）
    elif [ ${d} -eq 4 ]; then
        break         # 直接結束整個迴圈（4 和 5 都不印）
    else
        echo ${d}
    fi
done
```

**② `while` 迴圈（記得 `((c++))` 不然會無限迴圈）：**

```bash
#!/bin/bash
c=1
while [ ${c} -le 10 ]; do
    echo ${c}
    ((c++))
done
```

**③ 算式與把指令結果存進變數：**

```bash
#!/bin/bash
mydate=$(date)
echo ${mydate}

a=3
b=5
echo $((a + b))       # 印出 8（Bash 只能算整數）
```

---

## 4. `case` + `function` 範本（對齊講義）

```bash
#!/bin/bash

say () {
    words="${1}"
    echo "Hello ${words}"
}

c="${1}"
case "${c}" in
    1)
        say "1"
        ;;
    2)
        say "2"
        ;;
    *)
        echo "Not match"
        ;;
esac
```

> 呼叫時可以帶參數：`./test.sh 1` → 就會印出 `Hello 1`。

---

## 5. 上一指令狀態碼 `$?` 與自己的 PID `$$`

```bash
ls -l /etc/passwd &> /dev/null
echo $?     # 印出 0 代表上一行成功；非 0 代表失敗
echo $$     # 印出這個腳本自己的 PID
```

---

## 6. 老師的 99 乘法表與變化

```bash
#!/bin/bash
for ((i=1; i<=9; i++)); do
    for ((j=1; j<=9; j++)); do
        echo "${i} x ${j} = $((i * j))"
    done
    echo
done
```

`((i=1; i<=9; i++))` 的意思是：從 1 開始、到 9 為止、每次加 1。

| 題目改成 | 改哪裡 |
|---|---|
| 只印 2～5 的乘法 | 外層改 `((i=2; i<=5; i++))` |
| 只印被乘數是**奇數**的 | 外層 `do` 下一行加 `[ $((i % 2)) -eq 0 ] && continue` |
| 只印被乘數是**偶數**的 | 同上，`-eq` 改成 `-ne` |
| 印 1 加到 100 的總和 | 見下方 |

```bash
#!/bin/bash
sum=0
for ((i=1; i<=100; i++)); do
    sum=$((sum + i))
done
echo ${sum}
```

**預期畫面：** `5050`

---

## 7. 結合前面章節的題目（最像「換個花樣」的考法）

**① 檢查帳號存不存在，帳號由執行時輸入：**

```bash
#!/bin/bash
if [ "${1}" == "" ]; then
    echo "Usage: ${0} username"
    exit 1
fi

id "${1}" &> /dev/null
if [ $? -eq 0 ]; then
    echo "${1} exists"
else
    echo "${1} not found"
    exit 1
fi
```

執行 `<腳本路徑> root` 會印出 `root exists`。

**② 批次建立帳號 user1～user5，群組 `class`，密碼 `exam`：**

```bash
#!/bin/bash
groupadd class
for ((i=1; i<=5; i++)); do
    useradd -g class user${i}
    echo "user${i}:exam" | chpasswd
done
```

**③ 檢查服務有沒有在跑，沒有就啟動：**

```bash
#!/bin/bash
for s in httpd mariadb; do
    if [ "$(systemctl is-active ${s})" == "active" ]; then
        echo "${s} OK"
    else
        echo "${s} is down, starting"
        systemctl start ${s}
    fi
done
```

**④ 根目錄使用率超過 80% 就警告：**

```bash
#!/bin/bash
use=$(df / | tail -n 1 | awk '{print $5}' | tr -d '%')
if [ ${use} -gt 80 ]; then
    echo "WARNING: ${use}%"
else
    echo "OK: ${use}%"
fi
```

`tr -d '%'`【補充】是把 `%` 拿掉，不然 `35%` 不能跟數字比大小。

**題目要求「每天自動執行」** → 搭配排程，寫法見 [[23 期末考變化題_零基礎對照手冊#N2：排程（cron）]]。

---

## 8. 除錯練習（先自己找，再看答案）

這支腳本應該印出 `1`、`2`、`4`、`5`，裡面有 **4 個錯**：

```bash
#!/bin/bash
max = 5
c=1
while [ ${c} -le ${max}]; do
    if [ ${c} -eq 3 ] then
        ((c++))
        continue
    fi
    echo ${c}
    ((c++))
```

> [!note]- 點我看答案
> 1. `max = 5` → `max=5`（等號左右不能有空白）
> 2. `${max}]` → `${max} ]`（`]` 前面要空白）
> 3. `-eq 3 ] then` → `-eq 3 ]; then`（少分號）
> 4. 最後少了 `done`
>
> ```bash
> #!/bin/bash
> max=5
> c=1
> while [ ${c} -le ${max} ]; do
>     if [ ${c} -eq 3 ]; then
>         ((c++))
>         continue
>     fi
>     echo ${c}
>     ((c++))
> done
> ```
