---
tags: [Linux, 伺服器架設, Podman, 容器網路, WordPress, Volume]
source: https://hackmd.io/@ntub-class/B12EXeiufx
date: 2026-12-14
---

# Podman 網路、WordPress 與資料持久化

> [!abstract] 這份筆記在講什麼
> 整理 2026-12-14 課程內容：容器網路建立與連接埠對應、Podman 網路查詢與建立、容器部署 WordPress、資料持久化與外部 Volume 掛載。
>
> 回到總目錄：[[伺服器架設與規劃]]。

原始頁面：[容器網路建立與連接埠對應](https://hackmd.io/@ntub-class/B12EXeiufx/%2FoUFygeF9RNW7FEL7A8yZ2A)、[NTUB: 查看 Podman 網路](https://hackmd.io/@ntub-class/B12EXeiufx/%2FHSMKzHVLR0m8VT_Mhpao6w)、[NTUB: 建用 Podman 網路](https://hackmd.io/@ntub-class/B12EXeiufx/%2Ft3kHkI56Rt2MqeNcSV9VFA)、[使用 Container 建立 WordPress 網站 Linux](https://hackmd.io/@ntub-class/B12EXeiufx/%2Fz3dBdd6wQDOfsJl4zijohA)、[資料持久化與外部 Volume 掛載](https://hackmd.io/@ntub-class/B12EXeiufx/%2Fhy8AcpjpSJyOSaFdEXSh3g)、[NTUB: Container 資料持久化](https://hackmd.io/@ntub-class/B12EXeiufx/%2FlmI4JWLgRa2r2wRFWtvDow)

---

## 容器網路建立與連接埠對應

容器有自己獨立的網路 namespace 與內部 IP，預設與外界隔離。要讓外界連得到容器裡的服務，必須做**連接埠對應（port mapping）**；要讓多個容器彼此用名稱溝通，則需建立 **使用者自訂網路**。本節在 server1上說明這兩件事。

### 預設 bridge 網路

podman 安裝後會建立一個預設的 `bridge` 網路。每個未指定網路的容器都接在這張橋上，並取得一個內部 IP（常見為 `172.17.0.0/16` 區段）：

```
student$ podman network ls
NETWORK ID     NAME      DRIVER    SCOPE
<id>           bridge    bridge    local
<id>           host      host      local
<id>           none      null      local
```

```
student$ podman run -itd --name web nginx
student$ podman inspect web | grep -i ipaddress     # 看到容器的內部 IP，如 172.17.0.2
```

這個內部 IP 只在主機內部可達，外界無法直接連線——這正是容器隔離的預期行為。

### 連接埠對應：-p

要把容器內的服務發布到外界，啟動時以 `-p 主機埠:容器埠` 建立對應：

```
student$ podman rm -f web
student$ podman run -itd --name web -p 8080:80 nginx
student$ podman ps                                  # PORTS 欄會顯示 0.0.0.0:8080->80/tcp
```

意義是：外界連 Server1 的 `8080`，被導向容器內的 `80`。先在主機本地驗證：

@Windows

- http://{server1_IP}


### 使用者自訂網路與容器間 DNS

預設 `bridge` 網路有一個限制：容器之間只能用 IP 互連，**無法用容器名稱解析**。建立**使用者自訂網路**則可獲得 podman 內建的 DNS，容器之間能直接以名稱溝通。

建立一個自訂橋接網路：

```
student$ podman network create labnet
student$ podman network ls | grep labnet
```

在此網路中啟動兩個容器：

```
student$ podman run -itd --name app1 --network labnet nginx
student$ podman run -itd --name app2 --network labnet nginx
```

驗證可用「容器名稱」互通（自訂網路才有的內建 DNS）：

```
student$ podman exec app1 ping -c 3 app2     # 直接用名稱 app2，可解析並連通
```

對照之下，若把兩個容器接在預設 `bridge` 上，`ping app2` 會無法解析名稱——這正是實務上「多容器服務一律建一個自訂網路」的原因。

### 自訂網段（選用）

需要指定網段時，建立網路時帶入 `--subnet` 與 `--gateway`：

```
student$ podman network create --subnet 192.168.33.0/24 --gateway 192.168.33.1 net33
student$ podman run -itd --name lab3 --network net33 nginx
student$ podman inspect lab3 | grep -i ipaddress     # 落在 192.168.33.0/24
```

---

## NTUB: 查看 Podman 網路

@Server1

查看 myweb8080 詳細組態

```
root# podman inspect myweb8080
```

查看 Podman 網路

```
root# podman network ls
root# podman network inspect podman
```

> ![image](https://hackmd.io/_uploads/HyC25-aeQl.png)


```
root# ip addr
```

> Podman network 之閘道, 實際位置為本機的虛擬 IP (Host 內部)
> ![image](https://hackmd.io/_uploads/rylgsZ6xQl.png)


透過 `iptable` 查看 Container DNAT 設定

```
root# iptables -nvL
root# iptables -nvL -t nat
root# iptables -nvL -t nat | grep 8080
root# iptables -nvL -t nat | grep 8081
```

> ![image](https://hackmd.io/_uploads/BJht5Z6lmx.png)

---

## NTUB: 建用 Podman 網路

> [!info]
> 在 Server2 中, 瞭解 Podman network 網路操作

> [!info]
> 建立網路 `net88`, `net66`
>
> - 在 `net66` 中建立 Container lab1, lab2, 使用 `net66` 網路
> - 在 `net88` 中建立 Container lab3, lab4, 使用 `net88` 網路
>
> 確認:
>
> - lab1, lab2 能否互 ping
> - lab3, lab4 能否互 ping
> - lab2, lab4 能否互 ping

```
root# podman network ls
root# podman images
```

建立 `lab1`, `lab2` 並將之建立在 `net88` 網路上

```
root# podman run --name lab1 -itd --network net88 rockylinux:9
root# podman ps
root# podman run --name lab2 -itd --network net88 rockylinux:9
root# podman ps
```

> ![image](https://hackmd.io/_uploads/r129-f6xmg.png)


在 `lab1` ping `lab2` 能通, 在 `lab2` ping `lab1` 能通

```
root# podman exec lab1 ping lab2
root# podman exec lab2 ping lab1
```

> ![image](https://hackmd.io/_uploads/B1v4bzTgXl.png)


建立 `lab3`, `lab4` 並將之建立在 `net66` 網路上

```
root# podman run --name lab3 -itd --network net66 rockylinux:9
root# podman run --name lab4 -itd --network net66 rockylinux:9

root# podman ps
```

> ![image](https://hackmd.io/_uploads/r15nZfagXg.png)

在 `lab3` ping `lab4` 能通, 在 `lab4` ping `lab3` 能通

```
root# podman exec lab3 ping lab4
root# podman exec lab4 ping lab3
```

> ![image](https://hackmd.io/_uploads/Bypw-MaeQg.png)


在 `lab4` ping `lab1` **不能通** (在不同網路不解悉名稱)

```
root# podman exec lab4 ping lab1
```

---

## 使用 Container 建立 WordPress 網站 Linux

> [!tip]
> 這個練習在 server2 中實做。

> [!info]
> 清除原有的 Container
>
> ```
> root# podman stop -a
> root# podman rm -a
> ```

使用 2 個 Image，`wordpress` 與 `mysql`。將該服務啟動。

* 使用 docker.io 上的 wordpress:php8.2-apache
* 使用 docker.io 上的 mysql:8.0.33-debian

### 1. 安裝 Wordpress

安裝結果

http://{server2_ip}:8080

![](https://i.imgur.com/8bcnWAr.png)


資料庫內容:

```
mysql> show tables;
+-----------------------+
| Tables_in_wordpress   |
+-----------------------+
| wp_commentmeta        |
| wp_comments           |
| wp_links              |
| wp_options            |
| wp_postmeta           |
| wp_posts              |
| wp_term_relationships |
| wp_term_taxonomy      |
| wp_termmeta           |
| wp_terms              |
| wp_usermeta           |
| wp_users              |
+-----------------------+
12 rows in set (0.00 sec)
```

### Solution

> [!note] 偷看參考流程
> @Server2
>
> 下載 Image
>
> ```
> root# podman pull wordpress:php8.2-apache
> root# podman pull mysql:8.0.33-debian
>
> root# podman images
> ```
>
> 建立網路 `net88`
>
> ```
> root# podman network create --subnet=192.168.88.0/24 --gateway=192.168.88.254 net88
> root# podman network ls
> ```
>
> 啟動 Container (db)
>
> ```
> root# podman run --name db -itd -e MYSQL_ROOT_PASSWORD=P@ssw0rd -e MYSQL_DATABASE=wordpress -e MYSQL_USER=wordpress -e MYSQL_PASSWORD=P@ssw0rd -e MYSQL_ALLOW_EMPTY_PASSWORD=no --network net88 mysql:8.0.33-debian
> root# podman ps
> ```
>
> 檢查資料庫內容
>
> ```
> root# podman exec -it db mysql -u root -p -h localhost
> MySQL> use wordpress;
> MySQL> show tables;
> MySQL> exit;
> ```
>
> > 資料庫內應無任何資料表
>
> 啟動 Container (web)
>
> ```
> root# podman run --name web -itd -p 8080:80 --network net88 wordpress:php8.2-apache
> ```
>
> @Windows
>
> Firefox: http://{server2_ip}:8080
>
> * 依畫面指引完成設定
>
>     > ![image](https://hackmd.io/_uploads/r1xt8TXDT.png)
>     > ![image](https://hackmd.io/_uploads/ByamH6Qvp.png)
>
> 檢查資料庫內容
>
> ```
> root# podman exec -it db mysql -u root -p -h localhost
> MySQL> use wordpress;
> MySQL> show tables;
> MySQL> exit;
> ```

---

## 資料持久化與外部 Volume 掛載

容器的可寫層隨容器刪除而消失，這對「需要保留資料」的服務是致命的。本節先示範這個問題，再以兩種方式解決：**bind mount**（掛主機目錄）與 **named volume**（由 podman 託管的儲存區），並說明兩者的取捨。

### 問題：容器刪除即失去資料

先實際看見資料消失。啟動容器、在裡面建檔，刪掉容器再重建，檔案就不見了：

```
student$ podman run -itd --name lab1 nginx
student$ podman exec lab1 touch /tmp/file1
student$ podman exec lab1 ls /tmp/file1          # 檔案存在

student$ podman rm -f lab1                        # 刪掉容器（連同它的可寫層）
student$ podman run -itd --name lab1 nginx
student$ podman exec lab1 ls /tmp/file1
ls: cannot access '/tmp/file1': No such file or directory
```

原因回到映像的分層結構：`touch` 出來的檔案寫在容器的「可寫層」，而 `podman rm` 把這層一併丟棄。要讓資料活得比容器久，就得把資料放到容器之外。

### 方法一：bind mount——掛載主機目錄

bind mount 直接把主機上的一個目錄掛進容器。資料實際存在主機，容器只是「看到」它：

```
student$ sudo mkdir -p /srv/web
student$ echo "<h1>hello from host</h1>" | sudo tee /srv/web/index.html
student$ podman run -itd --name web -p 8080:80 \
         -v /srv/web:/usr/share/nginx/html nginx
```

驗證內容來自主機目錄：

```
student$ curl http://localhost:8080
<h1>hello from host</h1>
```

bind mount 的最大特色是**主機端可直接編輯**。在主機改檔，容器內即時生效：

```
student$ echo "<h1>updated on host</h1>" | sudo tee /srv/web/index.html
student$ curl http://localhost:8080
<h1>updated on host</h1>
```

即使刪掉容器重建，只要掛回同一個主機目錄，資料依舊還在——資料的生命週期已與容器脫鉤。

### 方法二：named volume——由 podman 託管

named volume 是由 podman 建立與管理的儲存區，存放在 `/var/lib/podman/volumes/` 之下，使用時以名稱引用而非主機路徑：

```
student$ podman volume create webdata
student$ podman volume ls
student$ podman volume inspect webdata           # 可看到實際 Mountpoint
```

掛載 volume 啟動容器：

```
student$ podman rm -f web
student$ podman run -itd --name web -p 8080:80 \
         -v webdata:/usr/share/nginx/html nginx
```

第一次把 volume 掛到 nginx 的網頁根目錄時，podman 會把映像內該路徑的既有內容（nginx 預設首頁）複製進 volume，因此服務立即可用。之後對該目錄的寫入都保存在 volume 中。

多個容器可共掛同一個 volume 以共享資料：

```
student$ podman run -itd --name web2 -p 8081:80 -v webdata:/usr/share/nginx/html nginx
```

volume 在仍有容器使用時無法刪除，須先移除相關容器：

```
student$ podman rm -f web web2
student$ podman volume rm webdata
```

### bind mount 與 named volume 的取捨

| 面向 | bind mount | named volume |
|------|------------|--------------|
| 來源 | 主機上指定的絕對路徑 | podman 管理的儲存區（`/var/lib/podman/volumes/`） |
| 主機端存取 | 直觀，可直接編輯檔案 | 需經 `podman volume inspect` 找路徑，較不直接 |
| 可攜性 | 綁死主機路徑，移機需自行對應 | 可由 podman 備份、`save`／搬移，較可攜 |
| 適用情境 | 開發時改檔即生效、掛設定檔 | 資料庫等正式資料、交給 podman 託管 |

一句話總結：**開發圖直觀用 bind mount，正式資料圖可攜用 volume**。下午的 podman Compose 部署 WordPress＋MariaDB 時，資料庫資料就會以 named volume 託管，正是這個原則的應用。

### 實作練習

1. 重現「容器刪除即失去資料」：啟動容器、`exec touch` 建檔、`rm -f` 後重建，確認檔案消失。
2. 以 bind mount 掛載 `/srv/web` 為 nginx 網頁根目錄，於主機改 `index.html` 後 `curl` 驗證即時生效，再刪除容器重建、掛回同一目錄，確認資料仍在。
3. 建立 named volume `webdata`，分別掛到 `web`（8080）與 `web2`（8081）兩個容器，驗證兩者共享同一份內容；試著在容器未移除時 `podman volume rm webdata`，觀察被拒絕的訊息，再正確清理。

---

## NTUB: Container 資料持久化

@Server1

### Container 臨時資料

清空所有 Container

```
root# podman ps -a
root# podman stop -a
root# podman rm -a
```

啟動臨時 Container

```
root# podman run --name lab1 -itd ubuntu:24.04
root# podman ps

root# podman exec -it lab1 bash

root@ContainerID# touch /tmp/file1.txt
root@ContainerID# exit
```

查看 Container 檔案

```
root# podman exec -it lab1 ls -lh /tmp
```

重新啟動 Container `lab1`

```
root# podman stop lab1
root# podman start lab1
root# podman exec -it lab1 ls -lh /tmp
```

> 可看到原本檔案

刪除 Container, 並重新建立同名 Container

```
root# podman stop lab1; podman rm lab1
root# podman ps -a

root# podman run --name lab1 -itd ubuntu:24.04
```

查看 Container `/tmp` 內容

```
root# podman exec -it lab1 ls -lh /tmp
```

> 無任何資料

清空 Container

```
root# podman stop lab1
root# podman rm lab1
```

### 資料持久化

#### 手動設定目錄對應

```
root# mkdir /container/file
root# mkdir -p /container/file
root# ls -lh /container/file/
```

將 `/container/file` 掛入 `lab1` 中, 並建立檔案

```
root# podman run --name lab1 -itd -v /container/file:/mydata:z ubuntu:24.04
root# podman exec -it lab1 ls -lh /mydata
root# podman exec -it lab1 bash

root@ContainerID# touche /mydata/file1.txt
root@ContainerID# exit
```

Container 檔案可以在主機目錄看到

```
root# ls -lh /container/file/
```

在主機目錄建立檔案

```
root# touch /container/file/file2.txt
```

在 Container 中查看是否有新檔案

```
root# podman exec -it lab1 ls -lh /mydata
```

重新建立 Container 並且查看檔案是否存在

```
root# podman stop lab1; podman rm lab1
root# podman ps -a

root# podman run --name lab1 -itd -v /container/file:/mydata:z ubuntu:24.04
root# podman exec -it lab1 ls -lh /mydata
```

> 可看到先建立之檔案

```
root# podman stop lab1; podman rm lab1
```

#### 使用 Podman 管理 Volume

建立 Volume 並查看資訊

```
root# podman volume ls
root# podman volume create lab1
root# podman volume ls
root# podman volume inspect lab1
```

> ![image](https://hackmd.io/_uploads/BkenFMmpe7e.png)

> ![image](https://hackmd.io/_uploads/Bko3f7px7x.png)


建立 Container 並將 Volume 掛入 Container

```
root# podman ps -a
root# podman run --name lab1 -itd -v lab1:/mydata ubuntu:24.04
root# podman exec -it lab1 ls -lh /mydata
root# podman exec -it lab1 bash

root@ContainerID# touch /mydata/file1.txt
root@ContainerID# touch /mydata/file2.txt
root@ContainerID# exit
```

新增檔案可以在 Volume 目錄看到

```
root# ls -lh /var/lib/containers/storage/volumes/lab1/_data
```

重新建立 Container, 並將原 Volume 掛入新容器, 查看檔案是否存在

```
root# podman stop lab1; podman rm lab1
root# podman volume ls
root# podman run --name lab1 -itd -v lab1:/mydata ubuntu:24.04
root# podman exec -it lab1 ls -lh /mydata
```

> 可看到先建立之檔案
