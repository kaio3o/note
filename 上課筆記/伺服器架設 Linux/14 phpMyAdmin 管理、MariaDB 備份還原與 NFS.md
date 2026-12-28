---
tags: [Linux, 伺服器架設, phpMyAdmin, MariaDB, 備份還原, NFS]
source: https://hackmd.io/@ntub-class/B12EXeiufx
date: 2026-11-23
---

# phpMyAdmin 管理、MariaDB 備份還原與 NFS

> [!abstract] 這份筆記在講什麼
> 整理 2026-11-23 課程內容：使用 phpMyAdmin 管理資料庫、MariaDB 備份與還原、NFS 網路檔案系統設定，以及 Web 服務與 NFS 整合。
>
> 回到總目錄：[[伺服器架設與規劃]]。

原始頁面：[使用 phpMyAdmin 管理資料庫](https://hackmd.io/@ntub-class/B12EXeiufx/%2FWOi09GmTSZuGUm-ng2wWPA)、[MariaDB 備份還原](https://hackmd.io/@ntub-class/B12EXeiufx/%2FkxNpF8_GSV-AneE5bQM0Ag)、[NFS 網路檔案系統](https://hackmd.io/@ntub-class/B12EXeiufx/%2FvlSNRI5MTKKqwNMVB7MGig)、[Web 服務與 NFS 整合](https://hackmd.io/@ntub-class/B12EXeiufx/%2F2BEJMxlrRS-iHtzC9KmJFQ)

---

## 使用 phpMyAdmin 管理資料庫

### 建立資料庫與資料表

使用下列流程，在 phpMyAdmin 中建立資料庫：

#### 建立資料庫

點選 [Home] > [Databases]。然後輸入要新增的資料庫名稱，再點選 [Create]。

![](https://i.imgur.com/BxXPbEH.png)

#### 建立資料表與欄位

1. 點選已新增的資料庫 > [Structure]，輸入資料表名稱，再點選 [Create]。

    ![](https://i.imgur.com/zF7qLF0.png)

2. 建立 2 個欄位，分別如下：

    * Name: `id`；Type: `INT`
    * Name: `name`, Type `VARCHAR`, LENGTH/Values `100`

    ![reference link](https://i.imgur.com/lbyv52E.png)

3. 完成後下拉最後選擇 [Save]

#### 輸入資料

1. 點選剛剛建好的資料表，按下 [Import]，依欄位輸入一些測試資料，完成後按下 [Go]。

    ![](https://i.imgur.com/zNBfoVe.png)

2. 點選 [Browse] 查看資料是否正確存取資料表中。

    ![](https://i.imgur.com/nPW80eC.png)

### 備份與還原

在 phpMyAdmin 中，提供了資料庫備份與還原的功能，讓管理者可以更直覺的完成資料庫管理作業。

#### 備份

如要進行備份，可以使用下列流程：

1. 點選要備份的資料庫 > [Export] 頁籤，選擇 `Quick`，最後按下 [Export] 按鈕。

    ![](https://i.imgur.com/dxDDHqa.png)

2. phpMyAdmin 會把資料庫的結構與內容整理好成為 sql 檔案，供管理下載。

    ![](https://i.imgur.com/Zo90aKH.png)

#### 還原

在本小節中，我們使用剛剛下載的資料庫 sql 檔案作為資料來原，還原到指定的資料庫。

1. 先建立一個新的資料庫，點選 [Home] > [Databases]，輸入新增資料庫名稱，點選 [Create]。

    ![](https://i.imgur.com/RFfrwrH.png)

2. 點選新增的資料庫 > [Import]，按下 [Browser]。

    ![](https://i.imgur.com/y4T06ES.png)

3. 選擇 sql 檔案所在位置。

    ![](https://i.imgur.com/6RsLJIh.png)

4. 完成後點選 [Import]

---

## MariaDB 備份還原

### 目標

* 能夠在資料庫主機中，以指令方式備份資料庫。
* 能夠在資料庫主機中，以指令方式還原資料庫。

> [!info]
> 本範例在 `server2` 中實作，在 `Windows` 中驗證

### 概述

使用 UI 工具可以加速管理階段的任務，不僅更加直覺也減少錯誤的發生，但 UI 工具通常降低了操作彈性，因此使用指令操作的方式可以讓管理有更多應用。

在本小節裡，示範如何使用 `mysqldump` 工具來備份資料庫，並使用 `mysql` 指令進行資料庫還原，這對於自動化或進行大型資料庫管理作業會有直接的幫助。

如要進行資料庫備份自動化可以透過本小節的備份方式，搭配先前的系排程技巧完成，這可以確保資料庫的保存與再利用。

### 準備測試資料

@server2

下載範例資料庫。

```
student# curl -OJL https://www.mysqltutorial.org/wp-content/uploads/2018/03/mysqlsampledatabase.zip
```

安裝解壓縮套件。

```
student# sudo dnf install -y unzip
```

使用 `unzip` 開開範例資料庫。

```
student# unzip mysqlsampledatabase.zip
student# ls -lh
```

將範例資料庫匯入 MariaDB 中。

```
student# mysql -u root -p -h localhost < mysqlsampledatabase.sql
```

匯入完成會出現一個新的資料庫，名為 `classicmodels`。

```
root# mysql -u root -p -h localhost
MariaDB [(none)]> show databases;
+--------------------+
| Database           |
+--------------------+
| classicmodels      |
| information_schema |
| mysql              |
| performance_schema |
+--------------------+
5 rows in set (0.001 sec)
```

### 備份

在 Enterprise Linux 裡，使用 `mysqldump` 工具可以用來備份資料庫。`mysqldump` 可以用來備份 MariaDB 或是 MySQL 資料庫。

@Server

在家目錄中建立 `db_backup` 資料夾，並切換到該目錄。

```
student$ cd; mkdir db_backup; cd db_backup/
```

使用 `mysqldump` 指令進行備份。`-u` 指定了登入資料庫的帳號；`-p` 代表要輸入密碼；`-h` 代表要連到哪一台資料庫主機，最後加上要備份的資料庫名稱。

預設 `mysqldump` 會把備份的結果以 `sql` 指令方式傳送到標準輸出（比如螢幕畫面），我們可以將輸出轉送到另一檔案儲存起來，以供日後使用。

```
student$ mysqldump -u root -p -h localhost classicmodels > classicmodels.sql
Password: (輸入的密碼不會顯示)

student$ ls
```

如果需要一口氣就做完整個指令，不要 `mysqldump` 以互動方式輸入密碼，那麼可以把參數與值連接起來（不要有空白），就可以直接提供帳號密碼進行備份。

```
student$ mysqldump -u{YOUR_LOGIN_ID} -p{YOUR_PASS_WORD} -h localhost classicmodels > classicmodels_001.sql

student$ ls
```

### 還原

在 MariaDB 裡要還原資料庫，可以使用 `mysql` 指令完成。這個流程和我們先前匯入範例資料庫流程是一樣的，現在我們需要把它還原到另一個指定資料庫中。

將工作目錄切換到資料庫備份備置。

```
student$ cd ~/db_backup/
```

先建立一個新的資料庫 `classdb3`，以供還原使用。

```
student$ mysql -u root -p -h localhost
MySQL> SHOW DATABASES;
MySQL> CREATE DATABASE classdb3;
MySQL> SHOW DATABASES;
MySQL> exit;
```

使用 `mysql` 資料庫進行還原。`-u` 代表登入的帳號、`-p` 代表使用密碼登入、`-h` 代表登入到指定的主機，最後加上要還原的資料庫名稱，還原時要把資料庫備份檔轉送到 `mysql` 的標準輸入，這樣 `mysql` 就可以從輸入中執行還原作業。

```
student$ mysql -u root -p -h localhost classdb3 < classicmodels.sql
```

### 檢驗與練習

* 在 phpMyAdmin 中，查看使用指令還原的資料是否和備份資料相同。
* phpMyAdmin 與指令操作的差異性為何？
* 確認 `classicmodels` 與 `classdb3` 中的資料表均相同。

---

## NFS 網路檔案系統

### NFS 概述

Network File System, NFS 是在 Unix 與 Linux 作業系統中最常用來整合檔案共享的解決方案之一，因為 Linux 作業系統核心直接支援了這個機制，所以使用 NFS 作為檔案分享的話會有良好的運作效率。

NFS 最初為 昇陽電腦（已經被 Oracle 所併購）所開發，在 NFSv2 時開始受大家的使用與應用，資料傳輸時使用 UDP 進行傳遞。隨著技術成長與需求，一路開發到了 NFSv3 版本，在 NFSv3 中可以傳送 2GB 以上的大型檔案，並且引進了 TCP 傳送機制，增加資料傳送的完整性。

NFS 至今已發展到第 4 版本，其後又有 4.0/4.1/4.2 等版本，其主要項目為整合驗證等進階功能，而 NFSv4 版本開始，其維護與開發已轉交給 IETF 所主導，不再由特定廠商進行開發。
在本節中，您應該要瞭解 NFS 的幾個主要重點如下：

* NFSv4 主要使用了 TCP 傳送模式，這在資料交換時提升了資料完整性。
* 在防火牆設定上，只需要開啟 `nfs` 服務就可以完成設定。
* 使用 `nfs-utils` 來完成 Server 的實作與 Client 的使用。

在 Enterprise Linux 8 中，NFS 的服務端與用戶端都使用 `nfs-utils` 這個套件，如需要扮演服務角色的話，必須先修改設定檔 `/etc/exports` 檔案，並啟用 `nfs-server` 服務。

`nfs-utils` 提供了 `nfs` 用戶端協定，用戶端可以使用 NFS 的方式把主機端分享出來的目錄掛載到本機指定的目錄，就像磁碟的方式一樣使用 `mount` 指令來掛載，一旦成功掛載後就可以在該目錄操作檔案。

為了檔案安全性，當用戶端以 `root` 身份將檔案寫到 NFS 伺服器目錄時，NFS 服務會把該物件的 Owner 與 Group 重新轉為 `nobody` 的身份，在 Enterprise Linux 9 之前的版本，這個名稱為 `nfsnobody`。

![image](https://hackmd.io/_uploads/S1XIlaZHa.png)


### 目標

* 能夠使用 NFS 方式分享檔案。
* 能夠使用 NFS Server 出來的目錄進行檔案操作。

> [!info]
> 本範例在 `server2` 中實作分享，在 `server1` 中掛載使用

### 1. 設定 NFS

@server2

安裝 `nfs-utils` 套件。

```
root# dnf list nfs-utils

root# dnf install -y nfs-utils

root# dnf list nfs-utils
```

建立檔案存放路徑。

```
root# mkdir /nfsshare
```

設定分享目錄路徑，允許 `172.16.X.31` 的 IP 使用這個分享目錄，並且對於 `/nfsshare` 目錄有讀寫權限。

```
root# vi /etc/exports
```

```
/nfsshare 172.16.X.31(rw)
```

設定開機自動啟動 NFS 服務，並設定防火牆可使用 NFS 連線進入。

```
root# systemctl enable --now nfs-server

root# firewall-cmd --list-all
root# firewall-cmd --permanent --add-service=nfs
root# firewall-cmd --reload
root# firewall-cmd --list-all
```

### 2. 驗證

@server1

建立掛載目錄，並測試將 server2 中的 NFS 目錄掛載起來。

```
root# mkdir /nfs-mount

root# mount -t nfs 172.16.X.32:/nfsshare /nfs-mount
```

在掛載目錄中測試新增檔案，會出現錯誤。

```
root# cd /nfs-mount

root# touch file
FAIL!
```

@server2

在 NFS Server 中，設定分享目錄的擁有者與群組均為 `nobody`。

```
root# chown -R nobody:nobody /nfsshare
```

@server1

在 server1，再次測試新增檔案，此時應能順利新增。

```
root# cd /nfs-mount

root# touch file
```

當 server1 寫入檔案時，實際上應該會寫到 Server 的分享目錄，可以使用 `ls` 進行確認檔案是否存在。

@Server

```
root# ls -l /nfsshare
```

### 3. 用戶端開機自動掛載

若要在 server1 中將 NFS 的分享目錄在開機時自動掛載，必須修改 `/etc/fstab` 檔案。

@server1

```
root# dnf list nfs-utils
root# dnf install nfs-utils

root# dnf list nfs-utils
```

備份設定檔。

```
root# cp -a /etc/fstab /etc/fstab_backup
```

編輯開機掛載檔案。

```
root# vi /etc/fstab
```

```
最後新增
...


172.16.X.32:/nfsshare /nfs-mount nfs rw,soft 0 0
```

> Ref: https://docs.aws.amazon.com/zh_tw/efs/latest/ug/mounting-fs-nfs-mount-settings.html

卸除正在使用的掛載目錄。

```
root# cd
root# umount /nfs-mount
```

確認沒有任何磁碟機掛載到 `/nfs-mount/`。

```
root# df -h /nfs-mount/
```

測試 `/etc/fstab` 掛載是否正確，如正確不會出現任何訊息。

```
root# mount -a
```

> `mount -a` 如出現訊息，代表 `/etc/fstab` 設定有誤，需再檢查。

確認 `/nfs-mount/` 自動掛載成功。

```
root# df -h /nfs-mount/
```

重新開機

```
root# reboot
```

檢查主機重開機後，`/nfs-mount/` 有正確自動掛載指定目錄上。

```
root# df -h /nfs-mount
```

### 清除作業

在 server1 中，還原 `/etc/fstab` 中的 NFS 掛載項目。

@server1

1. 修改 `/etc/fstab` 檔案，移除 NFS 自動掛載設定。

    ```
    root# vi /etc/fstab
    ```

    ```
    刪除 nfs 掛載至 /nfs-mount 行
    ...


    刪除此行: 172.16.X.32:/nfsshare /nfs-mount nfs rw,_netdev,soft 0 0
    ```

2. 手動卸除 /nfs-mount/ 掛載

    ```
    root# umount /nfs-mount
    ```

    再次確認 `/nfs-mount/` 在開機時不會自動掛載。

    ```
    root# mount -a
    root# df -h /nfs-mount/
    ```

    > 確認 /nfs-mount 沒有獨立掛載
    
3. 重新開機

    ```
    root# reboot
    ```

主機重開機後，確認 `/nfs-mount` 不會自動掛載

```
root# df -h /nfs-mount
```

@server2

在 server2 中，清空 NFS 設定檔，並移除相關套件。

1. 清空 NFS 設定

    ```
    root# &> /etc/exports
    ```

2. 關閉 NFS 服務

    ```
    root# systemctl disable nfs-server
    root# systemctl stop nfs-server
    ```

3. 移除 NFS 套件

    ```
    root# dnf remove nfs-utils
    ```

---

## Web 服務與 NFS 整合

### 目標

* 能夠使用 NFS 方式分享檔案。
* 在 HTTP 角色主機中能夠自動掛載 NFS 目錄並提供服務。
* 能夠搭配額外磁碟空間存放 NFS 實際檔案。

> [!info]
> 本範例在 `server2` 中實作分享，在 `server1` 中掛載使用。

### Prepare

@server1

```
root# dnf install -y httpd php-fpm

root# systemctl enable --now httpd
root# systemctl enable --now php-fpm
```

### 實作

#### 一、設定獨立儲存空間

@server2

檢視並格式化 `/dev/sdb`。

```
root# lsblk /dev/sdb

root# mkfs.xfs /dev/sdb
```

取得 `/dev/sdb` 格式化後的 UUID。

```
root# blkid /dev/sdb
```

> 將 UUID 資訊記錄下來，供 `/etc/fstab` 設定使用。

建立 NFS 分享目錄。

```
root# mkdir /web/
```

設定磁碟自動掛載

```
root# vi /etc/fstab
```

```
最後一行新增
...

UUID=XXXX-YYY-ZZZ /web xfs defaults 0 0
```

確認 `/etc/fstab` 檔案設定正確

```
root# mount -a
```

> 如發生錯誤，必須再次檢查 `/etc/fstab` 配置是否正確。

此時 `/web/`目錄應有獨立可用空間。

```
root# df -h /web/
```

#### 二、設定 NFS 服務

@server2

安裝 NFS 套件。

```
root# dnf install -y nfs-utils
```

設定 172.16.X.31 主機才能夠使用 `/web` 分享目錄，且只能使用唯讀方式存取。

```
root# vi /etc/exports
```

```
/web 172.16.X.31(ro)
```

啟動 NFS 服務

```
root# systemctl enable --now nfs-server

root# systemctl reload nfs-server
```

設定防火牆讓 NFS 服務提供對外服務，讓其它主機可以連入。

```
root# firewall-cmd --permanent --add-service=nfs

root# firewall-cmd --reload
```

檢視防火牆規則，確認有提供 nfs 可連入。

```
root# firewall-cmd --list-all | grep nfs
```

檢視 NFS 分享路徑

```
root# showmount -e localhost
```

@server2

為網站建立首頁檔案，該檔案放在 NFS Server 的分享目錄中。

```
root# cd /web
root# echo helloX > index.html
```

#### 三、設定 Web Server 服務

@server1

安裝 Apache `httpd` 套件。

```
root# dnf install -y httpd
```

將 Server 的 NFS 分享目錄掛載到 server1 的 `/var/www/html` 網站根目錄中，並以唯讀方式掛載。

```
root# mount -t nfs -o ro 172.16.X.32:/web /var/www/html
```

啟動 `httpd` Web 服務

```
root# systemctl enable --now httpd
```

在 server1 防火牆中新增規則，讓其它主機可以存取 http 服務。

```
root# firewall-cmd --permanent --add-service=http
```

重新載入防火牆規則，使其生效。

```
root# firewall-cmd --reload
```

檢視防火牆規則，應包含 `http` 服務。

```
root# firewall-cmd --list-all | grep http
```

初次檢視首頁，應無法檢視自訂網頁內容。

```
root# curl http://localhost
FAIL!
```

在 server1 檢查是否為 SELinux 阻檔

```
root# ausearch -m avc
----
time->Mon Nov 23 16:17:22 2026
type=PROCTITLE msg=audit(1795421842.536:114): proctitle=2F7573722F7362696E2F6874747064002D44464F524547524F554E44
type=SYSCALL msg=audit(1795421842.536:114): arch=c000003e syscall=262 success=no exit=-13 a0=ffffff9c a1=7fdb4c006838 a2=7fdb547f77c0 a3=100 items=0 ppid=1011 pid=1050 auid=4294967295 uid=48 gid=48 euid=48 suid=48 fsuid=48 egid=48 sgid=48 fsgid=48 tty=(none) ses=4294967295 comm="httpd" exe="/usr/sbin/httpd" subj=system_u:system_r:httpd_t:s0 key=(null)
type=AVC msg=audit(1795421842.536:114): avc:  denied  { getattr } for  pid=1050 comm="httpd" path="/var/www/html/index.html" dev="0:43" ino=131 scontext=system_u:system_r:httpd_t:s0 tcontext=system_u:object_r:nfs_t:s0 tclass=file permissive=0
```

> ![image](https://hackmd.io/_uploads/ryGMPd-yXe.png)


#### 四、設定 SELinux 規則

@server1

打開 SELinux 規則中的 `httpd_use_nfs` 功能，讓 `httpd` 可以存取 NFS 內容。

檢視 `httpd_use_nfs` 目前規則，目前為 `off` 狀態。

```
root# getsebool -a | grep httpd_use_nfs 
```

設定 `httpd_use_nfs` 為 `on`。

```
root# setsebool -P httpd_use_nfs on
```

再次檢視 `httpd_use_nfs` 目前規則，應顯示為 `on`。

```
root# getsebool -a | grep httpd_use_nfs 
```

> 參考: https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/7/html/selinux_users_and_administrators_guide/sect-managing_confined_services-the_apache_http_server-configuration_examples

#### 五、檢視 Web 網頁

使用 `curl` 工具再次檢視網站首頁，應能顯示自訂內容。

```
root# curl http://localhost
helloX
```

#### 六、開機自動掛載 NFS 目錄

在 server1 主機中，設定重開機後能夠自動掛載 NFS 目錄。

@server1

修改 `/etc/fstab` 檔案。

```
root# vi /etc/fstab
```

```
最後一行新增
...


172.16.X.32:/web /var/www/html nfs ro 0 0
```

卸載 `/var/www/html/` 目錄，供自動掛載測試。

```
root# umount /var/www/html/
```

確認 `/var/www/html/` 已無掛載。

```
root# df -h /var/www/html/
```

測試 `/etc/fstab` 設定。

```
root# mount -a
```

確認 `/var/www/html/` 順利掛載。

```
root# df -h /var/www/html/
```

在 server1 重開機確認各目錄與服務自動啟用。

```
root# reboot
```

#### 七、再次檢視 Web 網頁

server1 重開機後，使用 `curl` 工具再次檢視網站首頁，應能顯示自訂內容。

```
root# curl http://localhost
helloX
```

或在 PC 中開啟 Browser, 輸入 http://{IP}, 可看到首頁內容

### Arch

![](https://i.imgur.com/8FksZw9.png)

### 驗收參考畫面

![image](https://hackmd.io/_uploads/SyahZ_WJmx.png)
