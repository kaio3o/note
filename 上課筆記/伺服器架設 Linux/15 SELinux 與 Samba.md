---
tags: [Linux, 伺服器架設, SELinux, httpd, Samba]
source: https://hackmd.io/@ntub-class/B12EXeiufx
date: 2026-11-30
---

# SELinux 與 Samba

> [!abstract] 這份筆記在講什麼
> 整理 2026-11-30 課程內容：SELinux 基礎觀念與模式、修改 Port 管制、`httpd` 改 Port 練習，以及 Samba 網路磁碟機設定。
>
> 回到總目錄：[[伺服器架設與規劃]]。

原始頁面：[SELinux 簡易說明](https://hackmd.io/@ntub-class/B12EXeiufx/%2F1fdFgowZRx-IiuEwbgExsQ)、[SELinux 修改 Port 管制](https://hackmd.io/@ntub-class/B12EXeiufx/%2F3THcvfc7QW6zPIrCHtW62g)、[NTUB LAB: httpd 改 Port](https://hackmd.io/@ntub-class/B12EXeiufx/%2F4qyFL7LnTuSF5LKA0gNJAw)、[Samba 網路磁碟機](https://hackmd.io/@ntub-class/B12EXeiufx/%2F1QUxFTzARna-5rXJlmBmjA)

---

## SELinux 簡易說明

### SELinux

自從 SELinux 被設為系統安全防禦的預設值後，這讓很多管理人員必須花更多的時間處理網頁無法開啟的問題，因為在一開始導入時多數管理人員更傾向於關閉 SELinux （一直到現今雖然較有改善，但仍是如此）以讓服務可以正常運作。

有關於 SELinux 對 Apache 運作的影響，大致有如下問題：

* 目錄權限無法存取
* 程式把檔案寫入指定的目錄位置
* 程式無法經由網路和別的系統服務交換資料
* Apache 無法在標準的連埠服提供服務

要處理 SELinux 對 Apache 的運作影響，必須先區分幾個類別： 

1. 檔案與目錄權限

    檔案或目錄只有在正確的 SELinux 安全標籤才可以操作。

2. 網路連接埠

    程式只有在 SELinux 允許的連接埠才能提供服務。

3. Apache 功能

    針對服務所提供的特別功能，必須要在 SELinux 中設定開關才能使用。

Apache 在 SELinux 中的關鍵字，多以 `http_` 字眼出現，在操作 SELinux 條入之前，大部份使用 `semanage` 與 `setsebool` 進行設定。`semenage` 為查修條件的工具，另一個則是用來開關 `httpd` 可用功能的開關。

`semanage` 預設並不會安裝，主要是期望管理者能夠依標準原則來處理系統服務，比如檔案應放在預先設好的路徑而非另行指定。話雖如此仍可以另行設定 SELinux 條件來新增或修改其條件，讓系統管理更有彈性。

若要安裝 `semanage` 指令工具可以進行如下操作：

```bash
centos$ sudo yum -y install policycoreutils-python-utils
```

除了 `semanage` 之外，我們還需要 `sesearch` 工具來找出作業行程能夠存取目錄與檔案的相關資訊，`sesearch` 被收錄在 `setools-console` 套件中，使用下列方式可以將它安裝好：

```bash
centos$ yum install -y setools-console
```

由於 SELinux 對於行程的規範非常多，在此小節上，僅針對檔案與目錄權限、網路連接埠與 Apaache 功能做示範。

#### 檔案與目錄權限

檔案與目錄權限是受 SELinux 規範最多的部份，在設定 SELinux 政策之前，必須以行程為首往下找出可以用的標籤規則，再從這些規則中找出有哪些目錄是符合的。

使用下列方式找出有關 `httpd` 的 SELinux 標籤：

```bash
centos$ sudo ps -uxZ | grep -w httpd
system_u:system_r:httpd_t:s0    root     19053  0.0  0.5 230556  5352 ?        Ss    3月03   0:38 /usr/sbin/httpd -DFOREGROUND
```

上述結果中找到有關 `httpd` 行程所被設定的行程標籤為 `httpd_t`，接著再利用找出來的標籤找出所符合的行程可以存取哪些目錄檔案標籤，使用 `sesearch` 工具可以找出這些項目：

```bash
centos$ sudo sesearch -s httpd_t --allow
~~ 以上略 ~~
allow httpd_t httpd_sys_content_t : lnk_file { read getattr } ; 
allow httpd_t httpd_sys_content_t : dir { ioctl read getattr lock search open } ; 
allow httpd_t httpd_sys_content_t : file { ioctl read getattr lock map open } ;
~~ 以下略 ~~
```

因為找出的項目有成千上萬，但經由確認後可以發現有關 `httpd_sys_content_t` 可以針對目錄與檔案進行開啟的行為（`open`）。接下來我們可以使用 `httpd_sys_content_t` 為關鍵，找出符合該檔案標籤有哪些路徑。

使用 `semanage` 再指定的標簽可以找出相關資訊，如下範例所示：

```bash
cenots$ sudo semanage fcontext -l | grep httpd_sys_content_t
/srv/([^/]*/)?www(/.*)?                            all files          system_u:object_r:httpd_sys_content_t:s0 
/var/www(/.*)?                                     all files          system_u:object_r:httpd_sys_content_t:s0 
/etc/htdig(/.*)?                                   all files          system_u:object_r:httpd_sys_content_t:s0 
/srv/gallery2(/.*)?                                all files          system_u:object_r:httpd_sys_content_t:s0 
/var/lib/trac(/.*)?                                all files          system_u:object_r:httpd_sys_content_t:s0 
/var/lib/htdig(/.*)?                               all files          system_u:object_r:httpd_sys_content_t:s0 
/var/www/icons(/.*)?                               all files          system_u:object_r:httpd_sys_content_t:s0 
/usr/share/glpi(/.*)?                              all files          system_u:object_r:httpd_sys_content_t:s0 
/usr/share/htdig(/.*)?                             all files          system_u:object_r:httpd_sys_content_t:s0 
/usr/share/drupal.*                                all files          system_u:object_r:httpd_sys_content_t:s0 
/usr/share/z-push(/.*)?                            all files          system_u:object_r:httpd_sys_content_t:s0 
/var/www/svn/conf(/.*)?                            all files          system_u:object_r:httpd_sys_content_t:s0 
/usr/share/icecast(/.*)?                           all files          system_u:object_r:httpd_sys_content_t:s0 
/var/lib/cacti/rra(/.*)?                           all files          system_u:object_r:httpd_sys_content_t:s0 
/usr/share/ntop/html(/.*)?                         all files          system_u:object_r:httpd_sys_content_t:s0 
/usr/share/nginx/html(/.*)?                        all files          system_u:object_r:httpd_sys_content_t:s0 
/usr/share/doc/ghc/html(/.*)?                      all files          system_u:object_r:httpd_sys_content_t:s0 
/usr/share/openca/htdocs(/.*)?                     all files          system_u:object_r:httpd_sys_content_t:s0 
/usr/share/selinux-policy[^/]*/html(/.*)?          all files          system_u:object_r:httpd_sys_content_t:s0
```
以上找到的結果，就是預設可以放置網頁檔案的位置（如: `/var/www(/.*)?` 項目），這些位置可以讓 Apache 行程讀取目錄與檔案的內容。

#### 網路連接埠

`httpd` 所能佔用的網路連接埠被 SELinux 的 `http_port_t` 所規範，必須在項目所允許的列表中才能夠啟用該連接埠，否則在 `httpd` 啟動的時候就會發生錯誤。

要檢查目前 `httpd` 被允許使用哪些連接埠，可以使用下列方式：

```bash
centos$ sudo semanage port -l | grep http_port_t
http_port_t                    tcp      80, 81, 443, 488, 8008, 8009, 8443, 9000
```

從上列所顯示的連接埠中，除了眾所皆知的 80、443 之外，還包含了如 81、488⋯⋯等項目可以使用。

如果要增加可用連接埠，一樣必須使用 `semanage` 工具進行設定，為 `http_port_t` 標籤新增一個連接埠讓 `httpd` 可以使用。

假設預計要為 `http_port_t` 新增一個 tcp 8888 的連接埠，可以使用下列方式達成：

```
centos$ sudo semanage port -a -p tcp 8888 -t http_port_t
```

完成後再重新列表一次，確認 tcp 8888 已經被加入到 `http_port_t` 標籤中：

```bash
centos$ sudo semanage port -l | grep http_port_t
http_port_t                    tcp      8888, 80, 81, 443, 488, 8008, 8009, 8443, 9000
```

完成之後，您可以在 `httpd` 的設定檔（如 `/etc/httpd/conf/httpd.conf`）中，將 Listen 8888 加入讓 `httpd` 可以使用 TCP/8888 的連接埠。

> 若要刪除先前所指定的可用連接埠，將 `-a` 參數改為 `-d` 就可以將該項目刪除。

#### Apache 功能

Apache 提供了多個功能，某些功能會被 SELinux 所規範，SELinux 將 Apache 的功能設成多個開關，若有必要時再開啟讓 Apache 能夠正常提供。

這些功能開啟與關閉的關鍵字為 `on` 與 `off`，使用 `boolean` 的型態所指示。

若要顯示 SELinux 規範的 Apache 功能有哪些，可以使用 `semanager` 來檢視：

```bash
centos$ sudo semanage boolean -l | grep -w httpd
httpd_can_network_relay        (off  ,  off)  Allow httpd to can network relay
httpd_can_connect_mythtv       (off  ,  off)  Allow httpd to can connect mythtv
httpd_can_network_connect_db   (off  ,  off)  Allow httpd to can network connect db
httpd_use_gpg                  (off  ,  off)  Allow httpd to use gpg
httpd_dbus_sssd                (off  ,  off)  Allow httpd to dbus sssd
httpd_enable_cgi               (on   ,   on)  Allow httpd to enable cgi
httpd_verify_dns               (off  ,  off)  Allow httpd to verify dns
httpd_dontaudit_search_dirs    (off  ,  off)  Allow httpd to dontaudit search dirs
httpd_use_cifs                 (off  ,  off)  Allow httpd to use cifs
httpd_manage_ipa               (off  ,  off)  Allow httpd to manage ipa
~~ 以下略 ~~
```

以上所列的訊息中，在第 2 欄位使用括弧所包起來的項目，分別為 **現行狀態** 與 **預設值**。假設要讓 `httpd` 可以使用 cifs 協定進行檔案存取，那麼就必須把 `httpd_use_cifs` 設定為 `on`。

設定 SELinux boolean 可以使用 `setsebool` 工具進行設定：

```bash
centos$ sudo setsebool httpd_use_cifs on
```

完成後再次檢查 `httpd_use_cifs` 是否被正確設定：

```bash
centos$ sudo  semanage boolean -l | grep -w httpd | grep -w httpd_use_cifs
httpd_use_cifs                 (on   ,  off)  Allow httpd to use cifs
```

請注意所輸出之項目，第二欄位由括弧所包起來的項目中，現行狀態若為 `on` 代表已啟用功能，若是預設狀值仍為 `off` 的話代表在下次系統重開機時會關閉該功能，必須再次執行啟用的設定。

如果經過測試後確定要讓指定的功能永久啟用（重開機時也會啟用）那麼就可以使用 `-P` 參數讓該設定永久生效，使用的方式如下：

```bash
centos$ sudo setsebool -P httpd_use_cifs on
```

> 針對 SELinux 對 Apache 各功能的項目，可以參考 httpd_selinux(8) 有完整的說明。

---

## SELinux 修改 Port 管制

### 設定 SELinux

SSH 改 Port

> [!tip]
> 這個 LAB 用來演練修改服務的使用 Port 與 SELinux 需要調配的項目。

@Server1

```
root# cp /etc/ssh/sshd_config{,_backup}
```

設定將 Port 改成 `8866`

```
root# vi /etc/ssh/sshd_config
```

```
修改 Port

...

Port 8866
```

```
root# systemctl restart sshd
FAIL
```

```
root# ausearch -m avc
```

列出 sshd 能夠使用的 Port

```
root# semanage port -l | grep ssh_port_t
```

新增 sshd 能夠使用的 Port

```
root# semanage port -a -p tcp 8866 -t ssh_port_t
```

重新啟動服務

```
root# systemctl restart sshd
OK
```

設定防火牆允許 tcp/8866 連入

```
root# ss -ntulp | grep 8866
root# firewall-cmd --permanent --add-port=8866/tcp
root# firewall-cmd --reload
```

@Windows

從 Windows 測試連線

```
student$ ssh -p 8866 {server1_IP}
student@server1_IP's password: 

student$ ssh server1_IP
ssh: connect to host server1_IP port 22: Connection refused
```

> ![CleanShot 2024-03-25 at 12.31.45@2x](https://hackmd.io/_uploads/HJ9LRu0Ra.png)

### 還原設定


將 Port 改為原本的 22

@Server1

```
root# vi /etc/ssh/sshd_config
```

```
修改 Port

...

Port 22
```

```
root# systemctl restart sshd
```

移除防火牆可連入 tcp/8866

```
root# firewall-cmd --permanent --remove-port=8866/tcp
root# firewall-cmd --reload
```

移除 sshd 可使用 Port 8866 的設定

```
root# semanage port -l | grep ssh_port_t

root# semanage port -d -p tcp 8866 -t ssh_port_t

root# semanage port -l | grep ssh_port_t
```

---

## NTUB LAB: httpd 改 Port

> [!tip]
> 透過 SELinux 的相關設定, 讓服務可以 Listen 在自定 Port

@Server1

```
root# ss -ntulp | grep :8888
```

> 輸出為空

修改設定檔案

```
root# cd /etc/httpd/conf
```

```
root# vi httpd.conf
```

```
Listen 8888
```

> ![image](https://hackmd.io/_uploads/Bydep9qkQe.png)


```
root# systemctl restart httpd
```

> 啟動失敗

查看原因

```
root# journalctl -xe
root# ausearch -m avc
```

> ![image](https://hackmd.io/_uploads/S1f4pcc17x.png)


檢查 httpd 可連的 Port 並加入 `8888`

```
root# semanage port -l | grep http_

root# semanage port -a -p tcp 8888 -t http_port_t
```

```
root# semanage port -l | grep http_
```

> ![image](https://hackmd.io/_uploads/Sy8Lpq51Qx.png)


重新啟動 `httpd`

```
root# systemctl restart httpd
root# ss -ntulp | grep :8888
root# firewall-cmd --permanent --add-port=8888/tcp
root# firewall-cmd --reload
root# firewall-cmd --list-all
```

@Windows

驗證網站可連:

![image](https://hackmd.io/_uploads/r1OAhq9yXe.png)

---

## Samba 網路磁碟機

Samba (https://zh.wikipedia.org/zh-tw/Samba) 實做了 Microsoft 的 SMB/CIFS 通訊協定，在大部份的企業中通常都是混合環境，也就是 Linux/macOS/Windows 等不同作業系統同時運作，其中又以 Microsoft Windows 的環境為大數，所以在不同電腦之間的檔案傳送，使用網路磁碟機的方式來做連線的效益較大。

SMB 版本至今已到第 3 版，其版本也支援了加密傳輸，因此在資料傳送時也能有加密機制以確保傳輸時的安全。在 Enterprise Linux 8 中，使用了 `samba` 套件實作 SMB 服務，也支援 SMBv3 版本。

在 Linux 中使用 samba 來完成網路磁碟機服務，需要留意幾個事項：

* 使用作業系統的權限政策 (User/Group/Other, UGO)。
* 帳號與群組與作業系統相同。
* 密碼不和作業系統密碼機制共用，必須使用 `smbpasswd` 另外處理。

由於使用者在傳送檔案時不需要 NetBIOS 等廣播功能，所以在防火牆設定只要開啟 `samba` 或 `TCP/445` 就可以了，這樣可以把網路連線的存取權縮到最小。

在資訊安全議題方面，2017 年的 WannaCry 蠕蟲病毒 (參考 https://zh.wikipedia.org/zh-tw/WannaCry) 使用了 SMBv1 來進行自動傳播造成有啟用 SMBv1 的 Windows 被感染，無數的檔案被加密並產生一定程度損害。因此建議在 Samba 設定時的最小相容版本不要設定在 SMBv1（Enterprise Linux 8 預設為 SMBv2）。

在 Linux 中可以使用視窗界面來連入，也可以使用指令的方式進行掛載，在 `cifs-utils` 中可以讓管理者使用 `mount` 指令進行 `cifs` 協定的傳輸進行目錄掛載，就像是 NFS 一樣方便使用。

### 目標

* 能夠使用 Samba 方式分享檔案。
* 能夠在 server1 中使用 server2 Samba 出來的目錄進行檔案操作。
* 能夠使用指令方式掛載 samba 分享的檔案。

> [!info]
> 本範例在 `server2` 中實作分享，在 `server1` 中掛載使用

### Samba 概述

### 實作項目

#### 1. 在 server2 伺服器中，設定如下條件：

1. 使用者與群組
    * 新增 `grp1`, `grp2`
    * 新增使用者，並加到群組
        * grp1:
            * user11
            * user12
        * grp2:
            * user21
            * user22
2. 目錄權限
    * /mydata/ 目錄權限
        * `/mydata/prj1`: `grp1` 群組能讀寫, 其它人無權限
        * `/mydata/public`: 所有人能讀寫

3. 分享目錄資訊
    * 從用戶端登入後，可以看到 `class-share` 分享目錄。
    * 能依設定權限存取目錄。
4. 登入密碼
    * 統一為 `student`

#### 2. 在 server1 中，可以使用 server2 分享進行檔案操作。

### 1. 設定磁碟掛載

> [!warning]
> 本流程提供手動清空方式.
>
> 亦可使用重新 VM 方式將 VM 還原為初始狀態 (留意要設定主機名稱與 IP).

> [!info]
> 在 server1 清空先前資訊

@server1

卸載原掛載目錄

```
root# umount /var/www/html
```

取消開機自動掛載 `/var/www/html`

```
root# vi /etc/fstab
```


> 清空原 /var/www/html 的 NFS 掛載

重新開機生效

```
root# reboot
```

> [!info]
> 在 server2 清空先前資訊

@server2

清除 nfs 設定

```
root# &> /etc/exports
root# systemctl disable nfs-server
root# systemctl stop nfs-server
```

將 /dev/sdb 掛載 /web/ 的設定清除

```
root# vi /etc/fstab
```

> 清空原 /dev/sdb 對 /web/ 目錄的掛載

```
root# reboot
```

清空 `/dev/sdb` 內容

```
root# umount /nfs

root# dd if=/dev/zero of=/dev/sdb bs=1M count=100
```

> [!info]
> 以下為開始新的 SMB 建立流程

建立 `/mydata/` 目錄

```
root# mkdir /mydata/
```

```
root# lsblk /dev/sdb
root# blkid /dev/sdb
```

> blkid 必須為空

格式化 /dev/sdb

```
root# mkfs.xfs /dev/sdb
```

確認新檔案系統之 UUID

```
root# blkid /dev/sdb
/dev/sdb: UUID="542a5102-6747-41b2-b56c-e0511b6f8169" BLOCK_SIZE="512" TYPE="xfs"
```

> 記下 UUID 字串

```
root# vi /etc/fstab
```

```
最後一行新增
...


UUID=542a5102-6747-41b2-b56c-e0511b6f8169 /mydata xfs defaults 0 0
```

測試 /etc/fstab 是否正確

```
root# systemctl daemon-reload
root# mount -a
```

> 必須沒有任何訊息出現
> ![image](https://hackmd.io/_uploads/rkT3ElFM-l.png)


```
root# reboot
```

### 2. 設定帳號群組

* 新增 `grp1`, `grp2`
* 新增使用者，並加到群組

    * grp1:
    
        * user11
        * user12

    * grp2:
    
        * user21
        * user22

* /mydata/ 目錄權限

    * `/mydata/prj1`: `grp1` 群組能讀寫, 其它人無權限
    * `/mydata/public`: 所有人能讀寫

@Server

新增群組

```
root# groupadd grp1
root# groupadd grp2
```

新增用戶

```
root# useradd -g grp1 user11
root# useradd -g grp1 user12

root# useradd -g grp2 user21
root# useradd -g grp2 user22
```

安裝 samba 套件

```
root# dnf install -y samba
```

設定密碼

```
root# smbpasswd -a user11
root# smbpasswd -a user12
root# smbpasswd -a user21
root# smbpasswd -a user22
```

建立分享目錄

```
root# cd /mydata

root# mkdir prj1 public
```

設定權限

```
root# chmod 770 prj1
root# chmod 777 public

root# ls -lh
```

```
root# chgrp -R grp1 prj1
root# ls -lh
```

權限測試

```
root# su - user11
user11$ touch /mydata/prj1/user11-file
user11$ touch /mydata/public/user11-file
user11$ exit

root#
```

```
root# su - user21
user21$ touch /mydata/prj1/user21-file
FAIL!
user21$ ls -lh /mydata/prj1/user11-file
FAIL!

user21$ touch /mydata/public/user21-file
user21$ exit

root#
```

### 3. 設定 Samba

@server2

備份設定檔案

```
root# cd /etc/samba/
root# ls

root# cp -a smb.conf smb.conf_backup
```

編輯分享目錄

```
root# vi smb.conf
```

```
最後新增
...

[class-share]
    comment = Class Share
    path = /mydata
    public = no
    writable = yes
    printable = no
    create mask = 0660
    directory mask = 0770
```

修正 SELinux 目錄標籤

```
root# ls -lZ /mydata/

root# chcon -t samba_share_t -R /mydata/

root# ls -lZ /mydata/
```

啟用 smb 服務

```
root# systemctl enable --now smb
```

設定防火牆允許用戶使用 SMB 連入

```
root# firewall-cmd --permanent --add-service=samba
root# firewall-cmd --reload
```

### 4. 驗證

@Windows

#### 連線方式

1. 開啟檔案總管
2. 連線 `\\{IP}`
3. 輸入帳號密碼
4. 放入檔案

使用不同帳號登入測試

1. 使用 `user11` 測試
2. 使用 `user21` 測試

### 清除帳號密碼

@Windows

如需清除密碼, 啟動 `services.mmc` 重新啟動 `Workstation` 服務

![image](https://hackmd.io/_uploads/BJDJCi5kme.png)

### 5. 指令掛載

@server1

安裝工具

```
root# dnf list cifs-utils

root# dnf install -y cifs-utils
```

建立掛載點

```
root# mkdir /smb-mount
```

#### 掛載時輸入帳號密碼

```
root# mount -t cifs -o username=user11,password=student //serverX/class-share /smb-mount
```

測試建立檔案成功後卸載目錄

```
root# touch /smb-mount/prj1/test-file

root# umount /smb-mount
```

#### 掛載時讀取設定檔

建立帳號密碼檔

```
root# vi /tmp/smbpass.txt
```

```
username=user11
password=student
```

設定權限

```
root# chmod 600 /tmp/smbpass.txt
```

使用帳號密碼檔掛載 Samba

```
root# mount -t cifs -o credentials=/tmp/smbpass.txt //serverX/class-share /mnt
```

### 清除作業

@Server

```
root# systemctl disable smb
root# systemctl stop smb
root# umount /mydata
```

```
root# vi /etc/fstab
```

```
清除最後一行 /mydata 掛載
...

```
