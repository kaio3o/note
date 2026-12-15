---
tags: [Linux, 上機考, DNS, bind, named]
source: https://hackmd.io/@ntub-class/B12EXeiufx/%2FvFzX8F1WR7SCQcZ1IKB7hQ
---
# B8 DNS Server（bind）

> [!abstract] 成果
> 在 Server2 用 `bind-chroot` 架一個正解區域 `domainX.linux.class`，加入 A / TXT / CNAME / Round-Robin 記錄，Server1 查得到。
> 上一層：[[上機考題總覽]]｜觀念與較完整說明：[[期末練習與DNS補充]]｜可取代 `/etc/hosts`：[[C2 雙機 Web 與 NFS 整合]]

## 需要替換的值

| 寫法 | 意思 | 範例 |
|---|---|---|
| `<ZONE>` | 網域 | `domainX.linux.class` |
| `<DNS_IP>` | DNS 主機（Server2）IP | `172.16.X.32` |
| `<ZONEFILE>` | 區域檔名 | `db.domainX.linux.class` |

## 步驟（@Server2）

### 1. 安裝

```bash
dnf install -y bind-chroot bind-utils
cp -a /etc/named.conf /etc/named.conf_backup
```

- **作用**：`bind-chroot` 提供 DNS 服務（服務名 `named-chroot`）；`bind-utils` 提供 `host`/`dig`。主設定 `/etc/named.conf`，區域檔在 `/var/named/`。

### 2. 改主設定檔

```bash
vi /etc/named.conf
```

```conf
options {
    listen-on port 53 { 127.0.0.1; <DNS_IP>; };   // 加上對外 IP
    ...
    recursion no;                                 // 只當權威 DNS
    dnssec-validation no;
    ...
};

// 在 zone "." { ... }; 後面新增
zone "<ZONE>" IN {
    type master;
    file "<ZONEFILE>";
    allow-query { any; };
};
```

- **作用**：`listen-on` 決定聽哪些 IP（預設只有 127.0.0.1，別台查不到）；`allow-query { any; }` 讓這個區域可被任何人查（全域預設只有 localhost）。
- 原站寫的 `dnssec-enable no;` 在 EL9 的 bind 已過時（會警告或報錯），不要加。

```bash
named-checkconf          # 沒輸出 = 語法正確
```

### 3. 建區域檔

```bash
cd /var/named
cp -a named.empty <ZONEFILE>
vi <ZONEFILE>
```

```dns
$TTL 3H
@   IN SOA  @ nsadmin.<ZONE>. (
                1   ; serial   ← 每次修改記得 +1
                1D  ; refresh
                1H  ; retry
                1W  ; expire
                3H ); minimum
@       NS      ns
ns      IN  A   <DNS_IP>

myweb   IN  A     192.168.1.20
www     IN  TXT   "WEB HOSTING to here"
www     IN  A     192.168.20.1        ; 同名多筆 A = Round-Robin
www     IN  A     192.168.20.2
web     IN  CNAME www
web1    IN  CNAME www
```

- **作用**：`cp -a` 保留 `root:named` 擁有者與權限（named 才讀得到）；`@` 代表區域本身；名稱結尾沒加點會自動補上 `.<ZONE>`。

```bash
named-checkzone <ZONE> /var/named/<ZONEFILE>     # 應顯示 OK
```

### 4. 啟動、防火牆

```bash
systemctl enable --now named-chroot
firewall-cmd --permanent --add-service=dns
firewall-cmd --reload
ss -ntulp | grep :53
```

- **結果**：`<DNS_IP>:53` 與 `127.0.0.1:53` 的 TCP/UDP 都在聆聽。
- 之後改區域檔：serial +1 後 `rndc reload`（或 `systemctl reload named-chroot`）。

### 5. 驗證

```bash
# @Server2 本機
host -t ns <ZONE> 127.0.0.1
host ns.<ZONE> 127.0.0.1

# @Server1（指定 DNS 主機查詢）
host -t a myweb.<ZONE> <DNS_IP>
host -t txt www.<ZONE> <DNS_IP>
host -t cname web1.<ZONE> <DNS_IP>
host www.<ZONE> <DNS_IP>          # Round-Robin：兩個 IP，順序會輪替
```

- 若要 Server1 預設就用這台 DNS：`nmcli connection modify <CON> ipv4.dns <DNS_IP>` → `nmcli connection up <CON>`，之後 `host myweb.<ZONE>` 不用帶 IP。

## 常見錯誤

| 症狀 | 原因 / 解法 |
|---|---|
| 本機查得到、別台 `connection timed out` | `listen-on` 沒加對外 IP、防火牆沒開 dns |
| `REFUSED` | 區域內沒寫 `allow-query { any; }` |
| `SERVFAIL` / 服務起不來 | 區域檔語法錯（`named-checkzone`）、或檔案權限不是 named 可讀 |
| 改了記錄查不到新值 | serial 沒加、沒 `rndc reload` |
