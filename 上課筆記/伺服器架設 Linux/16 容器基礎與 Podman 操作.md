---
tags: [Linux, 伺服器架設, Container, Podman]
source: https://hackmd.io/@ntub-class/B12EXeiufx
date: 2026-12-07
---

# 容器基礎與 Podman 操作

> [!abstract] 這份筆記在講什麼
> 整理 2026-12-07 課程內容：Linux 核心與容器運作方式、安裝 Podman、Image Pull、啟動 Container 與操作練習。
>
> 回到總目錄：[[伺服器架設與規劃]]。

原始頁面：[瞭解 Linux 核心與容器運作方式](https://hackmd.io/@ntub-class/B12EXeiufx/%2Fh6RBLQ4rSZyUXjGcLynyaQ)、[安裝 Podman](https://hackmd.io/@ntub-class/B12EXeiufx/%2Ft1vClLMRTNaP0ngVBiS_pA)、[Image Pull](https://hackmd.io/@ntub-class/B12EXeiufx/%2FClclXQdLSoq6XQCtPagpGA)、[啟動 Container](https://hackmd.io/@ntub-class/B12EXeiufx/%2Fjf_Mq8iFR9qshcjJGyuN2A)、[NTUB 練習: 操作 Container](https://hackmd.io/@ntub-class/B12EXeiufx/%2FRpeKF9SyQYufz5ITMTA5Xg)、[NTUB 練習: 啟動 Web 服務](https://hackmd.io/@ntub-class/B12EXeiufx/%2FIkQT42HkSbqzZZiOPF_H0g)

---

## 瞭解 Linux 核心與容器運作方式

容器是近十年伺服器與雲端架構的核心技術，但它常被誤解為「很輕的虛擬機」。事實上容器與虛擬機是兩種完全不同層級的隔離：虛擬機在硬體層模擬出整台機器，容器則是在作業系統層、由 Linux 核心把一群普通行程隔離開來。看懂這個差異，是理解容器一切行為的鑰匙。本節從虛擬化的兩種路線講起，深入 Namespace 與 cgroup 兩大核心機制，最後說明 Docker 與 Podman 在這套機制上的定位。

### 虛擬機與容器：兩種層級的隔離

**硬體虛擬化（虛擬機 VM）**：在 Hypervisor 之上模擬出完整的虛擬硬體，每台 VM 跑一套自己的作業系統核心。隔離強（連核心都各自獨立），但每台 VM 都要為整套 OS 付出記憶體與磁碟開銷，開機要走完整流程，啟動以分鐘計。

**作業系統層虛擬化（容器）**：所有容器**共用主機的同一個 Linux 核心**，不另跑 OS，只把行程的「視野」與「資源」隔離開來。因此容器體積小（只含應用與其相依，不含核心）、密度高（一台主機可跑數十上百個）、啟動以秒甚至毫秒計（不需開機流程）。

```
       虛擬機 (VM)                          容器 (Container)
 ┌─────┐ ┌─────┐ ┌─────┐         ┌─────┐ ┌─────┐ ┌─────┐
 │ App │ │ App │ │ App │         │ App │ │ App │ │ App │
 ├─────┤ ├─────┤ ├─────┤         └─────┘ └─────┘ └─────┘
 │ OS  │ │ OS  │ │ OS  │  ←每台    ←共用主機核心，靠 Namespace 隔離、cgroup 限額→
 │Kernel│ │Kernel│ │Kernel│  各一套  ┌───────────────────────────┐
 ├─────┴─┴─────┴─┴─────┤  核心     │      主機 Linux Kernel       │
 │    Hypervisor       │          ├───────────────────────────┤
 ├─────────────────────┤          │          硬體               │
 │        硬體          │          └───────────────────────────┘
 └─────────────────────┘
```

代價是隔離強度：容器共用核心，核心層的漏洞可能成為跨容器或逃逸到主機的途徑，這也是後面強調「容器內的 root 仍是主機風險」的根源。VM 與容器並非互斥，雲端常見的做法是在 VM 中再跑容器，兼顧強隔離與輕量部署。

### Namespace：讓行程「看到自己的世界」

容器的「隔離」由 Linux 核心的 **Namespace（命名空間）** 提供。它的作用是讓一群行程對某類系統資源擁有獨立的視野——在容器內 `ps` 看到的行程、`ip a` 看到的網卡、主機名稱，都是屬於這個容器自己的，看不到主機與其他容器的。常見的六種：

| Namespace | 隔離對象 |
|-----------|----------|
| `mnt` | 檔案系統掛載點（容器有自己的根目錄與掛載） |
| `net` | 網路卡、IP、路由、連接埠 |
| `pid` | 行程編號（容器內第一支行程是 PID 1） |
| `user` | 使用者與群組對應（容器內 root 可對應到主機的非特權使用者） |
| `uts` | 主機名稱與網域名稱 |
| `ipc` | 行程間通訊（共享記憶體、訊號量） |

可用 Linux 既有工具直接觀察與建立 Namespace：

```
student$ lsns                       # 列出系統上所有 namespace 及其所屬行程
student$ sudo unshare --pid --fork --mount-proc bash   # 手動開一個獨立 pid namespace 的 shell
```

在 `unshare` 開出的新 shell 裡執行 `ps aux`，會發現行程編號從 1 重新起算——這正是容器「PID 1」的由來。容器引擎所做的，本質就是把這幾個 unshare 動作組合起來、自動化而已。

### cgroup：限制與計量資源

Namespace 解決「看到什麼」，**cgroup（control group）** 解決「能用多少」。它讓核心對一群行程的 CPU、記憶體、磁碟 I/O、可建立的行程數（PIDs）等資源加以限制與計量。沒有 cgroup，單一失控的容器就能吃光主機資源、拖垮其他容器。

Ubuntu 24.04 採用 **cgroup v2**（統一階層，較 v1 一致而清晰）。容器引擎啟動容器時，會把資源上限轉換成 cgroup 設定。以 Docker 為例：

```
student$ docker run --memory 256m --cpus 0.5 nginx   # 限制此容器最多用 256MB 記憶體、半顆 CPU
```

這背後就是 Docker 為該容器在 cgroup v2 階層中寫入對應的限額。可在主機 `/sys/fs/cgroup/` 下找到對應的設定檔，印證限制確實由核心執行。

**Namespace ＋ cgroup 合起來，就是容器的本質**：前者隔離視野、後者限制資源，兩者皆為 Linux 核心多年既有的功能，容器引擎只是把它們包裝成好用的工具。

### 容器的特點與好處

從上述機制可推導出容器在開發與維運上的價值：

- **啟動快、密度高**：免開機流程，啟動以秒計；共用核心，一台主機可承載大量容器。
- **映像不可變、可重現**：應用與其相依被打包進唯讀映像，「在我機器上能跑」的環境問題不再發生——同一個映像在開發、測試、正式環境跑出一致結果。
- **以服務為單位、不污染主機**：每個服務裝在自己的容器裡，相依彼此隔離，移除容器即乾淨還原，不會在主機上留下殘渣。

對開發者，容器讓環境一致、相依打包；對維運者，容器讓部署、回滾、擴充都以映像為單位，是企業上雲與微服務架構的基礎。

### Docker 與 Podman 的定位

容器引擎是操作上述核心機制的工具，最終都落在 Namespace／cgroup／Kernel 之上，差別在架構：

```
   docker CLI                podman CLI
       │                         │
       ▼                         │（無常駐 daemon）
   dockerd (常駐 daemon)          │
       │                         │
       └──────────┬──────────────┘
                  ▼
        Namespace / cgroup / Kernel
```

- **Docker**：採用主從架構，`docker` 指令是前端，背後有常駐的 `dockerd` 服務真正幹活，因此使用前需先啟動 docker 服務。功能成熟、生態最大。
- **Podman**：無常駐 daemon，指令直接拉起容器；且支援 **rootless**——一般使用者不需 root 即可跑容器，安全性更佳。指令大多與 docker 相容（多數情況把 `docker` 換成 `podman` 即可）。

本課程的安排正好對照兩者：**Docker 裝在 Server（Ubuntu 24.04）**，**Podman 裝在 Desktop（Rocky Linux 9）**，後續兩堂的容器實作以 Docker 為主。

### 容器即行程：親手驗證

容器並非黑盒，它就是主機上的普通行程。下面這個觀察貫穿「容器即行程」的核心觀念（指令以 Podman 示範，Docker 同理）：

啟動一個常駐容器後，從主機角度看它：

```
student$ podman run -itd --name lab1 rockylinux:8.7    # 背景啟動一個容器
student$ podman top lab1                               # 看容器內的行程
```

容器內 `/bin/bash` 顯示為 PID 1。接著在主機上找這支行程的「真身」：

```
student$ ps aux | grep /bin/bash             # 在主機找到對應行程，記下其主機 PID
student$ grep NSpid /proc/<主機PID>/status   # 觀察 NSpid 欄位
NSpid:  4699  1
```

`NSpid: 4699 1` 的意思是：這支行程在主機上的 PID 是 4699，但在它自己的 pid namespace 裡是 1。**同一支行程、兩個編號**——這就是 Namespace 隔離的鐵證：容器裡的「PID 1」並非什麼特殊行程，只是主機某支普通行程在隔離視野下的別名。

這個觀察也揭示一個重要的安全事實：容器內的 root，透過 user namespace 對應，理想上應對到主機的非特權使用者；但若設定不當（如 Docker 預設未啟用 user namespace 重對應），容器內的 root 仍可能等同主機 root，這是 Podman rootless 模式更受安全青睞的原因。

### 實作練習

1. 以 `lsns` 列出系統現有的 namespace，再用 `sudo unshare --pid --fork --mount-proc bash` 開一個獨立 pid namespace 的 shell，在其中 `ps aux` 觀察 PID 從 1 起算。
2. （需先完成 Docker／Podman 安裝）啟動一個常駐容器，用 `docker top`／`podman top` 看容器內 PID，再於主機 `ps aux` 找到對應行程。
3. 以 `grep NSpid /proc/<主機PID>/status` 觀察該行程的雙重 PID，說明它如何印證 pid namespace 的隔離。

---

## 安裝 Podman

> [!info]
> 這個練習在 Desktop 實做

本節在**操作端 Desktop（Rocky Linux 9）** 安裝 Podman。如此安排有兩個用意：一是讓學員親身對照 Docker 與 Podman 的差異，二是體驗 Podman 的兩大特色——無常駐 daemon 與 rootless。Podman 由 Red Hat 主導，在 RHEL 系（Rocky、AlmaLinux、Fedora）為內建容器方案，因此安裝極為簡單，不需外部倉庫。

### 步驟一：安裝 Podman

Rocky Linux 9 的內建套件庫即收錄 Podman，直接以 dnf 安裝（注意此處在 Desktop，套件工具為 dnf 而非 apt）：

```
student$ sudo dnf install -y podman podman-plugins crun
```

確認安裝版本：

```
student$ podman --version
```

### 步驟二：驗證與檢視環境

`podman info` 顯示引擎的完整環境資訊，是確認安裝成功與了解運行條件的第一步：

```
student$ podman info
```

輸出中幾個值得留意的欄位：`rootless: true` 表示目前以 rootless 模式運行、`cgroupVersion: v2` 表示底層 cgroup 版本、`graphDriver` 為儲存驅動。對照 Docker 的 `docker info`，可發現兩者最終都建立在相同的核心機制（Namespace／cgroup）之上，差別在引擎架構。

### 步驟三：以 hello-world 驗證

執行官方測試映像，驗證從拉取到執行的完整流程：

```
student$ podman run --rm hello-world
```

> ![image](https://hackmd.io/_uploads/rJX__RQl7g.png)


留意這個動作的兩個關鍵差異：

- **免 daemon**：執行前不需要、也沒有任何 `podman` 常駐服務在背景——`podman` 指令直接拉起容器。對照 Docker 必須先有 `dockerd` 運行，這是架構上的根本不同。
- **rootless**：上面的指令是以一般使用者 `student` 身份執行，全程未用 `sudo`。Podman 透過 user namespace 把容器內的 root 對應到主機上的非特權使用者，因此即使容器內是 root，對主機而言仍只是一個普通使用者的權限。這大幅降低了「容器逃逸即取得主機 root」的風險，是 Podman 在安全上的主要訴求。

### 基本操作：與 Docker 高度相容

Podman 刻意設計成與 Docker 指令相容，多數情況把 `docker` 換成 `podman` 即可。基本操作演練（可用 `rockylinux:9` 作為練習映像）：

```
student$ podman pull rockylinux:9                 # 拉取映像
student$ podman images                            # 列出本機映像
student$ podman run -itd --name lab1 rockylinux:9 # 背景啟動常駐容器
student$ podman ps                                # 列出執行中的容器
student$ podman ps -a                             # 列出所有容器（含已停止）
student$ podman exec -it lab1 bash                # 從外部進入容器內操作
student$ podman stop lab1                          # 停止容器
student$ podman rm lab1                            # 刪除容器（需先停止）
```

這種相容性讓既有的 Docker 知識幾乎可無痛轉移到 Podman；許多團隊也用 `alias docker=podman` 讓既有腳本沿用。

### 觀察容器即行程（呼應核心機制）

延續前一節「容器即行程」的觀念，可在 Desktop 上實際驗證 Podman 容器的行程隔離。開兩個終端機操作：

終端機一，啟動常駐容器：

```
student$ podman run -itd --name lab1 rockylinux:9
```

終端機二，從容器與主機兩個角度看同一支行程：

```
student$ podman top lab1                     # 看容器內行程，bash 為 PID 1
student$ ps aux | grep bash                  # 在主機找到對應行程的主機 PID
student$ grep NSpid /proc/<主機PID>/status   # NSpid 同時顯示主機 PID 與容器內 PID
```

`NSpid` 欄位出現兩個數字，正是 pid namespace 隔離的證據——同一支行程，在主機與容器內各有一個編號。

### Docker 與 Podman 對照小結

| 面向 | Docker（Server / Ubuntu） | Podman（Desktop / Rocky 9） |
|------|---------------------------|------------------------------|
| 架構 | 主從式，需 `dockerd` daemon | 無 daemon，指令直接拉起容器 |
| 權限 | 預設需 root 或加入 docker 群組 | 原生支援 rootless，一般使用者即可 |
| 安裝 | 加官方 repo 裝 `docker-ce` | 內建套件庫 `dnf install podman` |
| 指令 | `docker ...` | `podman ...`（高度相容） |
| 安全 | 容器 root 預設等同主機風險較高 | user namespace 重對應，風險較低 |

兩者並非取代關係，而是同一套核心機制上的不同工具。理解其共通基礎（Namespace／cgroup）後，選用哪一個多取決於環境慣例與安全需求。

### 實作練習

1. 在 Desktop（Rocky 9）以 `sudo dnf install -y podman` 安裝 Podman，執行 `podman info` 確認 `rootless` 與 `cgroupVersion` 欄位。
2. 以一般使用者身份（不加 sudo）執行 `podman run --rm hello-world`，驗證 rootless 與免 daemon 特性。
3. 啟動常駐容器 `lab1`，以 `podman top` 與主機 `ps`、`/proc/<PID>/status` 的 NSpid 觀察行程隔離，並與在 Server 上 Docker 的觀察結果相互對照。

---

## Image Pull

在啟動任何容器之前，必須先有一份**映像（Image）**。映像是容器的「範本」，本節說明映像與容器、倉庫之間的關係，並完成映像的取得、檢視、標記與清理。所有操作均在 server1 上以 `podman` 進行。

### Image、Container、Registry 三者關係

- **Image（映像）**：唯讀的分層檔案，把作業系統環境、函式庫、應用程式與其相依打包在一起。映像本身不會「執行」，它只是範本。
- **Container（容器）**：在映像之上疊加一層「可寫層」並執行起來的實例。同一份映像可同時啟動多個容器，各自的變動只寫在自己的可寫層，互不影響。
- **Registry（倉庫）**：存放映像的服務。最常見的公開倉庫是 podman Hub（`podman.io`）；企業內部也常自建私有 Registry。

映像的命名格式為 `repository:tag`，例如 `nginx:latest`、`ubuntu:24.04`。`tag` 用來區分版本，省略時預設為 `latest`。完整名稱其實還含倉庫位址，如 `podman.io/library/nginx:latest`，平時可省略前綴。

### 映像的分層（layer）結構

映像由多個唯讀層堆疊而成，每一層記錄「相對於前一層的變動」。這個設計帶來兩個重要特性：

- **層可被共用**：若多份映像都以 `ubuntu:24.04` 為基底，這個基底層在主機上只存一份，被各映像共用，節省空間與下載量。
- **容器只在最上層讀寫**：啟動容器時，podman 在唯讀層之上加一層薄薄的可寫層。容器內的所有修改都寫在這一層，刪除容器時這層也一併消失——這正是下一節「資料持久化」要解決的問題的根源。

理解分層，也就理解了為何「第二次 `pull` 同系列映像會快很多」（共用層已在本機）、以及為何「寫 podmanfile 要合併指令」（每道指令多產生一層）。

### 取得映像：podman pull

從 podman Hub 拉取官方 nginx 映像：

```
student$ podman pull nginx:latest
```

再拉一份 Ubuntu 基底映像，供後續互動練習使用：

```
student$ podman pull ubuntu:24.04
```

`pull` 的過程會逐層下載，已存在於本機的層會直接略過（顯示 `Already exists`）。

### 檢視映像：images、inspect、history

列出本機所有映像：

```
student$ podman images
REPOSITORY   TAG       IMAGE ID       CREATED        SIZE
nginx        latest    <id>           2 weeks ago    188MB
ubuntu       24.04     <id>           3 weeks ago    78.1MB
```

`podman inspect` 顯示映像的完整中繼資料（環境變數、預設指令、暴露的埠、各層摘要等），適合搭配 `grep` 取用：

```
student$ podman inspect nginx:latest | grep -i -E "Cmd|ExposedPorts" -A2
```

`podman history` 則逐層列出映像是「怎麼疊出來的」，每一層對應建置時的一道指令——這在排查映像體積或來源時很有用：

```
student$ podman history nginx:latest
```

### 搜尋映像

可在指令列搜尋 podman Hub 上的映像：

```
student$ podman search nginx
```

實務上更常直接到 podman Hub 網站（hub.podman.com）查看官方映像的標籤與說明文件，確認該用哪一個 `tag`。選用映像時優先考慮**官方（Official）或已驗證發布者**的映像，這是供應鏈安全的第一道把關——映像來源不明，等於把不明來歷的軟體直接搬進生產環境。

### 標記與刪除：tag、rmi

`podman tag` 為既有映像取一個新名稱（常用於發布前替映像掛上自家倉庫位址或版本號）。它不會複製資料，只是多一個指向同一映像的標籤：

```
student$ podman tag nginx:latest myreg.local/nginx:v1
student$ podman images | grep nginx
```

`podman rmi` 刪除本機映像；若仍有容器（即使是已停止的）以它為基底，會被拒絕，需先移除相關容器：

```
student$ podman rmi myreg.local/nginx:v1     # 只移除這個標籤
student$ podman rmi ubuntu:24.04             # 真正釋放映像（無標籤再指向時）
```

定期以 `podman image prune` 清掉沒有標籤的懸空（dangling）映像，是維持主機磁碟健康的日常維運動作。

### 遇到 Docker Hub 速率限制時

Docker Hub 對匿名拉取設有速率上限，課堂多人同時 `pull` 容易觸發（出現 `toomanyrequests` 訊息）。屆時可稍候重試、登入帳號提高額度，或改用其他公開倉庫（如 `quay.io`）。這一點在前一日安裝 podman 時已提及，操作映像時會更頻繁遇到，值得先有心理準備。

### 實作練習

1. 拉取 `nginx:latest` 與 `ubuntu:24.04`，以 `podman images` 確認兩者並存，並比較兩者體積差異。
2. 以 `podman history nginx:latest` 觀察該映像由幾層構成，並用 `podman inspect` 找出它預設暴露的連接埠（`ExposedPorts`）。
3. 為 `nginx:latest` 加上 `myreg.local/nginx:v1` 標籤，確認兩個名稱指向同一個 `IMAGE ID`，再用 `podman rmi` 只移除新標籤而保留原映像。

---

## 啟動 Container

有了映像，本節把它「跑起來」成容器，並完整走過容器的生命週期：啟動、觀察、進入、停止、刪除。理解每一步背後「容器其實是主機上一支以 PID 1 為首的行程」，是掌握容器行為的關鍵。

### 兩種啟動模式

#### 互動模式（-it）

以 `-i`（保留標準輸入）`-t`（配置一個終端）啟動，並指定要執行的程式，即可直接進入容器內操作：

```
student$ podman run -it ubuntu:24.04 bash
root@容器:/# cat /etc/os-release      # 容器內是 Ubuntu 映像本身的環境
root@容器:/# exit
```

關鍵行為：上面指定容器啟動就執行 `bash`，`bash` 成為容器內的 **PID 1**（首要行程）。一旦 `exit` 離開 `bash`，PID 1 結束，**容器也隨之停止**。這是初學最常見的疑惑——「容器怎麼一退出就不見了」，原因就在於此。

#### 背景模式（-itd）

服務型容器（如 nginx）要長期在背景執行，加上 `-d` 讓它啟動後不佔用目前終端：

```
student$ podman run -itd --name web nginx
student$ podman ps                     # 確認 web 為 Up 狀態
```

nginx 映像的預設啟動程式是 nginx 主行程（前景執行），它成為 PID 1 並持續運行，因此容器保持存活。

### 常用參數整理

| 參數 | 作用 |
|------|------|
| `--name 名稱` | 為容器命名，省去每次查 ID |
| `-d` | 背景（detached）執行 |
| `-i` `-t` | 保留輸入、配置終端（互動時用，常合寫 `-it`） |
| `-p 主機埠:容器埠` | 連接埠對應（見下一節） |
| `-v 來源:容器路徑` | 掛載目錄或 volume（見資料持久化一節） |
| `--rm` | 容器結束後自動刪除，適合一次性任務 |
| `-e KEY=值` | 設定容器內環境變數 |

一次性任務常用 `--rm` 避免留下一堆已停止的容器，例如前一日驗證安裝用的 `podman run --rm hello-world`。

### 容器生命週期管理

#### 觀察

```
student$ podman ps                     # 只列執行中的容器
student$ podman ps -a                  # 列出所有容器，含已停止的
student$ podman logs web               # 看容器標準輸出（即該服務的輸出/日誌）
student$ podman logs -f web            # 持續追蹤（如同 tail -f）
student$ podman top web                # 看容器內的行程
student$ podman inspect web            # 完整中繼資料（IP、掛載、環境變數等）
```

#### 進入正在執行的容器：exec

要在不影響服務的前提下進入容器查看，使用 `exec` 而非 `attach`：

```
student$ podman exec -it web bash
root@容器:/# ls /usr/share/nginx/html/
root@容器:/# exit                      # 離開後容器仍在執行
```

**exec 與 attach 的差別**很重要：

- `attach` 是「接回」容器的 PID 1。若 PID 1 是互動式 shell，`exit` 會結束 PID 1，容器隨之停止。
- `exec` 是在容器內「另外」起一支新行程（上例的 `bash`）。離開這支新 `bash` 時，原本的 PID 1（nginx）毫髮無傷，容器繼續運行。

可進入容器後 `ls /proc/` 印證：會同時看到代表 PID 1 的 `1` 目錄與 `exec` 新起的 `bash` 行程——這也再次呼應「容器即一組行程」的本質。

#### 控制與刪除

```
student$ podman stop web               # 送出停止訊號，優雅關閉
student$ podman start web              # 重新啟動已停止的容器
student$ podman restart web            # 重啟
student$ podman rm web                 # 刪除容器（須先 stop，或用 -f 強制）
```

刪除執行中的容器會被拒絕，須先 `stop` 或改用 `podman rm -f web` 強制移除。要一次清掉所有已停止的容器，可用：

```
student$ podman container prune
```

### 實作練習

1. 以 `podman run -it ubuntu:24.04 bash` 進入容器，在 `/tmp` 建立一個檔案後 `exit`，再用 `podman ps -a` 確認該容器已停止，思考為何一退出就停止。
2. 以 `podman run -itd --name web nginx` 背景啟動 nginx，用 `podman exec -it web bash` 進入後 `exit`，確認 `podman ps` 中 web 仍在執行，並說明 `exec` 與 `attach` 的差異。
3. 用 `podman logs`、`podman top`、`podman inspect` 三個指令觀察 web 容器，分別找出：它的標準輸出、容器內行程、以及它的內部 IP 位址。

---

## NTUB 練習: 操作 Container

啟動 Conatiner 後退出

```
root# podman run ubuntu:24.04
```

```
root@ContainerID# exit
```

查看 Container 狀態後移除

```
root# podman ps
root# podman ps -a

root# podman rm busy_kirch
CONTAINER ID  IMAGE                           COMMAND     CREATED         STATUS                     PORTS       NAMES
8188e5412042  docker.io/library/ubuntu:24.04  /bin/bash   11 seconds ago  Exited (0) 11 seconds ago              busy_kirch
```

> `busy_kirch` 為 Container 名稱

啟動 Container 並進入操作

```
root# podman run -it ubuntu:24.04
```

```
root@ContainerID# exit
```

```
root# podman ps -a
root# podman start nice_matsumoto
root# podman ps
```

進入 Container (Attach 附加)

```
root# podman attach nice_matsumoto
root# podman ps
root# podman ps -a
```

啟動 Container, 並在 Container 執行一新行程 (`bash`)

```
root# podman start nice_matsumoto
root# podman ps -a
root# podman exec -it nice_matsumoto bash
root# podman ps
```

啟動 Container 並在背景執行, 然後在 Container 執行一新行程 (`bash`)

```
root# podman run --name lab1 -itd ubuntu:24.04
```

在 Container 執行 `top` 試觀察其項目

```
root@ContainerID# top
top - 07:43:23 up  1:24,  0 user,  load average: 0.00, 0.00, 0.00
Tasks:   3 total,   1 running,   2 sleeping,   0 stopped,   0 zombie
%Cpu(s):  0.2 us,  0.2 sy,  0.0 ni, 99.4 id,  0.0 wa,  0.2 hi,  0.2 si,  0.0 st
MiB Mem :   3627.6 total,   2588.9 free,    578.3 used,    714.1 buff/cache
MiB Swap:   2048.0 total,   2048.0 free,      0.0 used.   3049.4 avail Mem

    PID USER      PR  NI    VIRT    RES    SHR S  %CPU  %MEM     TIME+ COMMAND
      1 root      20   0    4592   3584   3200 S   0.0   0.1   0:00.00 bash
      4 root      20   0    4592   3840   3328 S   0.0   0.1   0:00.00 bash
      7 root      20   0    8868   5248   3200 R   0.0   0.1   0:00.00 top
      
 root@ContainerID# exit     
```

```
root# podman ps
root# podman exec -it lab1 bash
```

```
root@ContainerID# exit
```

```
root# podman ps
```

> ![image](https://hackmd.io/_uploads/HyAHSk4g7e.png)

---

## NTUB 練習: 啟動 Web 服務

```
root# podman images
root# podman run -itd --name myweb8080 -p 8080:80 nginx:latest
root# podman ps
```

在 Windows 啟動 Browser: `http://{server1_ip}:8080`

![image](https://hackmd.io/_uploads/SyOgFJEg7g.png)


```
root# podman run -itd --name myweb8081 -p 8081:80 nginx:latest
root# podman ps
```

> ![image](https://hackmd.io/_uploads/Syy2K1Vl7e.png)


在 Windows 啟動 Browser: `http://{server1_ip}:8081`

![image](https://hackmd.io/_uploads/S18HK1VgQl.png)
