---
tags: [Linux, 上機考, Samba, SMB, cifs]
source: https://hackmd.io/@ntub-class/B12EXeiufx/%2F1QUxFTzARna-5rXJlmBmjA
---
# B5 Samba 網路磁碟機

> [!abstract] 成果
> 在 server2 以 Samba 分享 `/mydata`（分享名 `class-share`），不同群組依目錄權限存取；Windows 用 `\\IP` 連入、server1 用 `mount -t cifs` 掛載。
> 上一層：[[上機考題總覽]]｜前置：[[A5 帳號群組與目錄權限]]、[[A6 磁碟掛載與開機自動掛載]]｜SELinux：[[B6 SELinux 常見處理]]｜組合題：[[C3 單機雙服務共用資料夾]]

## 觀念

- Samba 帳號 = Linux 帳號，但**密碼另外設定**（`smbpasswd -a`），不跟系統密碼共用。
- 實際能不能讀寫 = Samba 設定 **且** Linux 目錄權限（UGO）**且** SELinux 標籤。
- 防火牆只要開 `samba`（TCP 445）。

## 課堂題目

- 群組 `grp1`（user11、user12）、`grp2`（user21、user22），Samba 密碼 `student`。
- `/mydata/prj1`：grp1 可讀寫、其它人無權限；`/mydata/public`：所有人可讀寫。
- 用戶端登入後看到分享 `class-share`。

## 需要替換的值

| 寫法 | 意思 | 範例 |
|---|---|---|
| `<SHARE_DIR>` | 分享的實體目錄 | `/mydata` |
| `<SHARE_NAME>` | 分享名稱（用戶端看到的） | `class-share` |
| `<SMB_SERVER>` | 伺服器 IP 或名稱 | `172.16.X.32`、`serverX` |
| `<USER>`/`<PW>` | 登入帳密 | `user11` / `student` |

## 伺服器端（server2）

### 1. 磁碟、帳號、目錄權限

```bash
# 磁碟掛到 /mydata（流程見 A6）
groupadd grp1; groupadd grp2
useradd -g grp1 user11; useradd -g grp1 user12
useradd -g grp2 user21; useradd -g grp2 user22
mkdir -p /mydata/{prj1,public}
chgrp grp1 /mydata/prj1
chmod 770 /mydata/prj1
chmod 777 /mydata/public
ls -l /mydata
```

- **結果**：`drwxrwx--- root grp1 prj1`、`drwxrwxrwx root root public`。
- 先在本機測權限：`su - user21 -c 'touch /mydata/prj1/x'` → Permission denied（正確）。

### 2. 安裝、設定 Samba 密碼

```bash
dnf install -y samba samba-client
for u in user11 user12 user21 user22; do
  (echo student; echo student) | smbpasswd -s -a $u
done
pdbedit -L
```

- **作用**：`smbpasswd -a` 新增 Samba 使用者；`-s` 從標準輸入讀密碼（批次用）。互動版：`smbpasswd -a user11` 輸入兩次。
- **結果**：`pdbedit -L` 列出四個帳號。

### 3. 設定分享

```bash
cp -a /etc/samba/smb.conf /etc/samba/smb.conf_backup
vi /etc/samba/smb.conf
```

最後加入：

```ini
[class-share]
    comment = Class Share
    path = /mydata
    public = no
    writable = yes
    printable = no
    create mask = 0660
    directory mask = 0770
```

- **作用**：`[名稱]` = 用戶端看到的分享名；`public = no` 要登入；`writable = yes` 允許寫（實際仍受 Linux 權限限制）；`create mask` / `directory mask` = 經 Samba 新建檔案/目錄的最大權限。
- 檢查語法：`testparm -s`（沒有錯誤並印出你的分享段落）。

### 4. SELinux 標籤

```bash
semanage fcontext -a -t samba_share_t '/mydata(/.*)?'
restorecon -Rv /mydata
ls -dZ /mydata
```

- **作用**：Samba 只能存取 `samba_share_t` 標籤的檔案。`semanage fcontext` 寫入永久規則、`restorecon` 套用。
- 課堂寫法 `chcon -t samba_share_t -R /mydata` 也可以（但系統全面重新標籤時會被還原）。
- **結果**：`system_u:object_r:samba_share_t:s0 /mydata`。

### 5. 啟動、防火牆

```bash
systemctl enable --now smb
firewall-cmd --permanent --add-service=samba
firewall-cmd --reload
```

### 6. 本機驗證

```bash
smbclient -L //localhost -U user11%student
smbclient //localhost/class-share -U user11%student -c 'ls; cd prj1; put /etc/hosts h.txt'
```

- **結果**：`-L` 列出 `class-share`；第二行能進 `prj1` 上傳。換 `user21` 上傳到 `prj1` → `NT_STATUS_ACCESS_DENIED`（正確）。

## 用戶端

### Windows

檔案總管網址列輸入 `\\<SMB_SERVER>` → 輸入帳密 → 開 `class-share`。
換帳號測試前要清掉快取的登入：`net use * /delete`（或重啟 Workstation 服務）。

### Linux（server1）

```bash
dnf install -y cifs-utils
mkdir -p /smb-mount
mount -t cifs -o username=<USER>,password=<PW> //<SMB_SERVER>/<SHARE_NAME> /smb-mount
touch /smb-mount/prj1/test-file && ls -l /smb-mount/prj1
umount /smb-mount
```

改用帳密檔（較安全，也可用於 fstab）：

```bash
printf 'username=<USER>\npassword=<PW>\n' > /root/smbpass.txt
chmod 600 /root/smbpass.txt
mount -t cifs -o credentials=/root/smbpass.txt //<SMB_SERVER>/<SHARE_NAME> /smb-mount
```

開機自動掛載（題目要求時）：

```fstab
//<SMB_SERVER>/<SHARE_NAME>  /smb-mount  cifs  credentials=/root/smbpass.txt,_netdev  0 0
```

## 常見錯誤

| 症狀 | 原因 / 解法 |
|---|---|
| 帳密正確仍登入失敗 | 沒做 `smbpasswd -a`（系統密碼不算） |
| 看得到分享但進去是空的 / 拒絕 | SELinux 標籤不是 `samba_share_t`；`ausearch -m avc -ts recent` |
| user21 卻能寫 prj1 | Linux 權限設錯（prj1 不是 770 或群組不是 grp1） |
| Windows 一直用舊帳號 | 清除連線快取（`net use * /delete`） |
| `mount error(13): Permission denied` | 帳密錯、或分享名打錯 |
