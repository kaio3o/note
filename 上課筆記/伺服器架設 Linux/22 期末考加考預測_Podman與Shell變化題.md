---
tags: [Linux, 伺服器架設, 期末考, Podman, Docker, ShellScript, 變化題]
source: https://hackmd.io/@ntub-class/B12EXeiufx
date: 2026-12-28
---

# 期末考加考預測｜Podman / Docker 與 Shell Script 變化題

> [!abstract] 這份筆記在幹嘛？
> 根據老師 12 月講義（[[16 容器基礎與 Podman 操作]]、[[17 Podman 網路、WordPress 與資料持久化]]、[[18 WordPress 持久化、Dockerfile 與映像匯出匯入]]、[[19 Shell Script 入門與流程控制]]）與 [[20 114 期末考實機考古題與評分]] 的出題風格，整理出**考試最可能加考的題型**。
> - **考題就算改名字、改 Port、改網段、改條件**，你只要對照 `<標記>` 換掉就好。
> - 全部只用講義教過的指令，**直接複製就能用**。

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
> 唯一小差別：Podman 裝的是 `podman`；Rocky Linux 9 預設是用 **Podman**。

---

# Part A：Podman / Docker 加考預測

## 題型 A1：安裝 Podman 與拉取映像

> **📍 執行主機：題目指定的主機（通常 Server1 或 Server2）｜身分：`root`**

```bash
dnf install -y podman podman-plugins
podman --version
podman pull <映像名>
podman images
```

**預期畫面：**
- `podman images` 列表裡看得到剛剛拉下來的 `<映像名>`。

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

```bash
podman run -itd --name <容器名> -p <主機埠>:<容器埠> <映像名>
podman ps
```

**如果另一台主機（或老師評分機）要能連到 `<主機埠>`，記得開防火牆：**

```bash
firewall-cmd --permanent --add-port=<主機埠>/tcp
firewall-cmd --reload
```

**驗證：**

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
| 「改容器裡的網頁首頁」 | `podman exec -it <容器名> bash` 進去改，或用題型 A4 掛載進去 |
| 「停止並刪除容器」 | `podman rm -f <容器名>`（或先 `podman stop <容器名>` 再 `podman rm <容器名>`） |
| 「看容器執行日誌（排錯）」 | `podman logs <容器名>` |
| 「看容器裡跑什麼行程」 | `podman top <容器名>` |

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

**③ 驗證（在同一個自訂網路裡，可以直接 ping 容器名稱）：**

```bash
podman exec <容器1> ping -c 3 <容器2>
podman inspect <容器1> | grep -i ipaddress
```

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

# Part B：Shell Script 變化題與除錯速查

老師第 19 章教過的東西就這些，考題**幾乎不會超出這個範圍**。

## 1. 遇到「除錯題」時的 6 步檢查表（照順序看，100% 抓得到！）

先跑一次腳本，看它報錯在第幾行：

```bash
bash <腳本路徑>
```

| 順序 | 常見 Bug | 錯誤寫法 | 正確寫法 |
|---|---|---|---|
| 1 | 忘記加執行權限 | 直接跑出現 `Permission denied` | `chmod +x <腳本路徑>` |
| 2 | `for` / `if` 同一行少分號 `;` | `for d in ${dir} do` | `for d in ${dir}; do` |
| 3 | `if` 同一行少分號 `;` | `if [ ${x} -eq 1 ] then` | `if [ ${x} -eq 1 ]; then` |
| 4 | `[ ]` 裡面少空白 | `[${x} -eq 1]` 或 `[ ${x} -eq 1]` | `[ ${x} -eq 1 ]`（前後都要空白！） |
| 5 | 結尾沒關起來 | `if` 沒寫 `fi` / `for` 沒寫 `done` / `case` 沒寫 `esac` | 補上 `fi` / `done` / `esac` |
| 6 | 變數名稱大小寫打錯 | 上面寫 `g`，下面寫 `$G` | 統一小寫 `$g` |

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
