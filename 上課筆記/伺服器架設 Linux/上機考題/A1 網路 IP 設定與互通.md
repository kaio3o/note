---
tags: [Linux, 上機考, 網路, nmcli]
source: https://hackmd.io/@ntub-class/B12EXeiufx/%2FytZBgGgUT7KqVMBgJ9jtyA
---
# A1 網路 IP 設定與互通

> [!abstract] 成果
> 兩台主機各有一張「沒設 IP」的網卡，設成固定 IP，兩台能用內網互 ping，**重開機後 IP 仍在**。
> 上一層：[[上機考題總覽]]｜觀念：[[09 網路工具與組態]]｜後續會用到：[[B4 NFS 分享與用戶端掛載]]、[[C2 雙機 Web 與 NFS 整合]]

## 題目長相

- 練習 1：server-1 `192.168.X.11/24`、server-2 `192.168.X.12/24`，要 ping 得到**回應**。
- 練習 2：網卡 1 DHCP；網卡 2 `10.6.X.11` / `10.6.X.12`，遮罩 `255.255.255.0`（= `/24`）。
- 練習 2 還要求在 **VMware 先新增 2 張網卡（NAT + Bridge）**，這是 VM 設定，不是 Linux 指令。

## 需要替換的值

| 寫法 | 意思 | 怎麼查 |
|---|---|---|
| `<IF2>` | 沒 IP 的網卡 | `ip -br addr`：沒有 IPv4 的那張，例 `ens224` |
| `<CON>` | 該網卡的連線設定名稱 | `nmcli connection show`；可能跟網卡同名、也可能叫 `Wired connection 1`，或**根本沒有** |
| `<MY_IP>` | 本機要設的 IP/CIDR | 例 `192.168.X.11/24` |
| `<PEER_IP>` | 另一台 IP | 例 `192.168.X.12` |

## 步驟（兩台都做，只差 IP）

### 1. 找出沒有 IP 的網卡

```bash
ip -br addr
nmcli device status
```

- **作用**：`ip -br addr` 一行一張網卡列出 IP；`nmcli device status` 看每張網卡被哪個連線（CONNECTION）管理。
- **結果**：例如
  ```
  ens160  UP  192.168.233.130/24 ...
  ens224  UP                          ← 沒有 IPv4，就是它
  ```
  `nmcli device status` 中 `ens224` 的 CONNECTION 可能是名稱，也可能是 `--`（沒有設定檔）。

### 2a. 已有連線設定檔 → 修改它

```bash
nmcli connection modify <CON> \
  ipv4.addresses <MY_IP> \
  ipv4.method manual \
  connection.autoconnect yes
nmcli connection up <CON>
```

- **作用**：把連線改成手動 IP；`autoconnect yes` = 開機自動啟用（重開機後仍有效的關鍵）；`up` 立即套用。
- **結果**：`Connection successfully activated`。
- 不用設 gateway / DNS：這張是內網互通用，預設閘道留在 NAT 那張，**不要**在第二張設 gateway，否則可能搶走對外路由。

### 2b. 沒有連線設定檔（CONNECTION 是 `--`）→ 新建

```bash
nmcli connection add type ethernet ifname <IF2> con-name <IF2> \
  ipv4.addresses <MY_IP> ipv4.method manual connection.autoconnect yes
nmcli connection up <IF2>
```

- **作用**：幫網卡建立新的連線設定檔並套用。
- 也可以用 `nmtui` → Edit a connection（圖形化，步驟見 [[09 網路工具與組態]]）。

### 3. 驗證

```bash
ip -br addr show <IF2>          # 應看到 <MY_IP>
nmcli -g connection.autoconnect connection show <CON>   # 應為 yes
ping -c 4 <PEER_IP>
```

- **預期**：`4 packets transmitted, 4 received, 0% packet loss`。
- 兩台都設好才 ping 得通；只設一台時 ping 失敗是正常的。

### 4.（建議）加入主機名稱對應

後面的題目常用名稱連線（`curl http://serverX/...`、`web1.exam.class`）。若名稱查不到，寫進 `/etc/hosts`：

```bash
echo "<PEER_IP> <對方主機名>" >> /etc/hosts
getent hosts <對方主機名>        # 驗證：應回傳 <PEER_IP>
```

- 例：`echo "192.168.X.12 serverX" >> /etc/hosts`。
- 詳見 [[C1 單機 LAMP 顯示考生代號]]、[[C2 雙機 Web 與 NFS 整合]] 的驗證段落。

## 重開機驗收

```bash
reboot
ip -br addr show <IF2>
ping -c 3 <PEER_IP>
```

## 常見錯誤

| 症狀 | 原因 / 解法 |
|---|---|
| `nmcli connection modify` 說找不到連線 | 名稱打錯或沒有設定檔 → 用 2b 新建 |
| 設好但 `ip addr` 沒變 | 忘了 `nmcli connection up` |
| 重開機 IP 不見 | `connection.autoconnect` 沒設 yes |
| ping 不通 | 另一台還沒設、兩台不同網段、或 VMware 網卡類型不同（一台 NAT 一台 Bridge）|
| 設了第二張後上不了網 | 第二張多設了 gateway → `nmcli con mod <CON> ipv4.gateway ""` 後 `up` |
