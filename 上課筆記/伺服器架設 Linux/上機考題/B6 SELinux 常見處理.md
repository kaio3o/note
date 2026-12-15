---
tags: [Linux, 上機考, SELinux, semanage, setsebool]
source: https://hackmd.io/@ntub-class/B12EXeiufx/%2F1fdFgowZRx-IiuEwbgExsQ
---
# B6 SELinux 常見處理

> [!abstract] 成果
> 服務設定都對、卻「啟動失敗 / 403 / 連不到」時，能判斷是不是 SELinux 擋的，並用**正確方式**放行（不是關掉 SELinux）。三類：**功能開關（boolean）**、**連接埠（port）**、**檔案標籤（context）**。
> 上一層：[[上機考題總覽]]｜會遇到的地方：[[B1 Apache Web 與 VirtualHost]]、[[B4 NFS 分享與用戶端掛載]]、[[B5 Samba 網路磁碟機]]、[[C1 單機 LAMP 顯示考生代號]]、[[C2 雙機 Web 與 NFS 整合]]、[[C3 單機雙服務共用資料夾]]

> [!danger] 不要用 `setenforce 0` 或關掉 SELinux 當解法
> 評分腳本可能檢查 `getenforce` 是否為 `Enforcing`。

## 0. 先判斷是不是 SELinux

```bash
getenforce                              # Enforcing = 有在擋
ausearch -m avc -ts recent              # 最近被拒絕的紀錄
journalctl -t setroubleshoot --no-pager | tail   # 若有裝 setroubleshoot，會附建議指令
```

- **看懂 AVC**：`avc: denied { getattr } ... comm="httpd" path="/var/www/html/index.html" scontext=...httpd_t tcontext=...nfs_t`
  → httpd（`httpd_t`）想讀標籤為 `nfs_t` 的檔案被拒。
- 工具 `semanage` 在 `policycoreutils-python-utils` 套件：`dnf install -y policycoreutils-python-utils`。

## 一、Boolean（功能開關）

```bash
getsebool -a | grep httpd              # 列出所有 httpd 相關開關
setsebool -P <BOOL> on                 # -P = 永久（重開機仍有效）
getsebool <BOOL>                       # 驗證：<BOOL> --> on
```

考試常用：

| 情境 | Boolean |
|---|---|
| httpd 讀 NFS 掛載的網頁 | `httpd_use_nfs` |
| httpd 讀 Samba/CIFS 掛載的網頁 | `httpd_use_cifs` |
| PHP 透過**網路**連資料庫（DB 在另一台，或用 `127.0.0.1`） | `httpd_can_network_connect_db` |
| PHP 連外部網路服務（API） | `httpd_can_network_connect` |
| Samba 分享任意目錄（不改標籤） | `samba_export_all_ro` / `samba_export_all_rw` |
| Samba 寫入 `public_content_rw_t` | `smbd_anon_write` |
| 家目錄透過 Samba 分享 | `samba_enable_home_dirs` |

- 忘了加 `-P`：當下好了，重開機又壞 → 評分 0 分。

## 二、Port（服務改用非標準連接埠）

範例：httpd 改聽 8888（課堂 LAB）

```bash
vi /etc/httpd/conf/httpd.conf           # Listen 80 → Listen 8888
systemctl restart httpd                 # 失敗！
ausearch -m avc -ts recent              # name_bind ... 8888 denied
semanage port -l | grep ^http_port_t    # 允許的 port：80, 81, 443, 488, 8008, 8009, 8443, 9000
semanage port -a -t http_port_t -p tcp 8888
systemctl restart httpd                 # 成功
ss -ntlp | grep 8888
firewall-cmd --permanent --add-port=8888/tcp
firewall-cmd --reload
curl http://localhost:8888/
```

- **作用**：`semanage port -a`（add）把 8888 加入 `http_port_t`；刪除用 `-d`。
- 同理 SSH 改 port：`semanage port -a -t ssh_port_t -p tcp 8866`，改 `/etc/ssh/sshd_config` 的 `Port`，`systemctl restart sshd`，防火牆開 `8866/tcp`。
- 已存在於其它類型時 `-a` 會報錯，改用 `-m`（modify）。

## 三、Context（檔案標籤）

```bash
ls -Z <路徑>                                   # 看標籤
semanage fcontext -a -t <TYPE> '<目錄>(/.*)?'    # 寫入永久規則
restorecon -Rv <目錄>                          # 依規則套用
```

| 用途 | TYPE |
|---|---|
| httpd 可讀的網頁 | `httpd_sys_content_t` |
| httpd 可寫（上傳目錄） | `httpd_sys_rw_content_t` |
| Samba 分享 | `samba_share_t` |
| 多個服務共用（唯讀） | `public_content_t` |
| 多個服務共用（可寫） | `public_content_rw_t` |

範例：網站放在非預設目錄 `/srv/site`

```bash
semanage fcontext -a -t httpd_sys_content_t '/srv/site(/.*)?'
restorecon -Rv /srv/site
```

- **常見坑**：`mv` 會把檔案**原本的標籤帶過來**（例如從 `/root` 或 `/tmp` 搬到 `/var/www/html` 仍是 `admin_home_t` / `user_tmp_t`）→ 403。用 `cp` 或搬完 `restorecon -Rv /var/www/html`。
- `chcon -t TYPE -R 目錄` 是臨時改法（系統重新標籤時會被還原），考試可用但 `semanage fcontext` 更穩。
- NFS 掛載的目錄無法改標籤（都是 `nfs_t`）→ 只能用 boolean（`httpd_use_nfs`）。

## 驗收清單

```bash
getenforce                     # Enforcing
getsebool -a | grep -E 'httpd_use_nfs|httpd_can_network_connect_db'
semanage port -l | grep http_port_t
ls -Z /var/www/html
```
