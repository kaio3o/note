# Linux 上機考指令速查

在 Rocky Linux／EL9 考試 VM 使用 Bash 的 root shell，Windows 用戶端題依區塊使用 Windows 終端機。用 Ctrl+F 搜尋 `[磁碟]`、`[設定檔]`、`[帳號]`、`[權限]`、`[網路]`、`[排程]`、`[服務]`，或直接搜 `C2 練習 2`、`fstab`、`myid.php`。

每節的 IP、代號與路徑均為可執行範例，先看「替換提醒」，再貼需要的單行。迴圈和 EOF 區塊需完整貼上。驗證欄中的預期失敗測試也請單獨執行。Linux 的 root 登入密碼依課程規則保留，資料庫與 Samba 帳密則依題目設定。

| 練習    | 題目 → 快查編號                                                                                                 |
| ----- | --------------------------------------------------------------------------------------------------------- |
| 練習 1  | 第 1 題網路 A1；第 2 題 UUID A2；第 3 題套件 A3；第 4 題校時 A4；第 5 題帳號與權限 A5；磁碟 A6；PATH A7；問題排程 A8；Swap A9；第 10 題 LAMP C1 |
| 練習 2  | 第 1 題網路 A1；第 2 題 UUID A2；第 3 題校時 A4；第 4～5 題帳號與權限 A5；第 6 題磁碟 A6；第 7～9 題 NFS、Web、DB C2                      |
| 單項服務  | Apache B1、PHP B2、MariaDB B3、NFS B4、Samba B5、SELinux／SSH B6、Nginx B7、DNS B8、Podman B9、WordPress B10        |
| 多服務變化 | 單機 LAMP C1、雙機 Web＋NFS C2、Samba＋Apache／NFS C3                                                              |

## A｜單項題

### ==================== [網路] A1 查第二張網卡與連線名稱 ====================

用途：找出沒有 IPv4 的第二張網卡及其 NetworkManager 連線設定。

指令：

```bash
ip -br addr
nmcli device status
```

驗證是否成功：

```bash
nmcli -f NAME,DEVICE,AUTOCONNECT connection show
```

### ==================== [網路] A1 設定固定 IP（已有連線） ====================

用途：在兩台各自設定第二張網卡，讓開機後仍可透過內網互通。

指令：

```bash
nmcli connection modify 'Wired connection 2' ipv4.addresses 10.6.23.11/24 ipv4.method manual ipv4.gateway '' ipv4.never-default yes connection.autoconnect yes && nmcli connection up 'Wired connection 2'
```

替換提醒：

- ens224 -> 第二張網卡；Wired connection 2 -> 對應連線名稱。
- 10.6.23.11/24 -> 練習 2 的 Server1，Server2 用 10.6.23.12/24；練習 1 用 192.168.23.11/24、192.168.23.12/24；23 換成代號。
- 驗證的 IP 填對方地址；兩台都設定後再 ping。練習 2 按題目在 VMware 配置 NAT、Bridge，第一張網卡使用 DHCP。

驗證是否成功：

```bash
ip -br addr show ens224
nmcli -g connection.autoconnect connection show 'Wired connection 2'
ping -c 4 10.6.23.12
```

### ==================== [網路] A1 設定固定 IP（第二張網卡沒有連線設定） ====================

用途：當第二張網卡顯示 CONNECTION 為 -- 時，建立開機自動連線。

指令：

```bash
nmcli connection add type ethernet ifname ens224 con-name ens224 ipv4.addresses 10.6.23.11/24 ipv4.method manual ipv4.never-default yes connection.autoconnect yes && nmcli connection up ens224
```

替換提醒：

- ens224 -> 第二張網卡；IP 與對方 IP 依 A1 的對照替換。

驗證是否成功：

```bash
ip -br addr show ens224
nmcli -g connection.autoconnect connection show ens224
ping -c 4 10.6.23.12
```

### ==================== [設定檔] A1 /etc/hosts 主機名稱對應 ====================

用途：在需要以名稱連線的那台 VM 建立本機名稱解析。

指令：

```bash
grep -Fxq '192.168.23.12 server23' /etc/hosts || echo '192.168.23.12 server23' | tee -a /etc/hosts
```

替換提醒：

- 192.168.23.12 server23 -> 對方 IP 與題目主機名稱；若已有同名條目指向不同 IP，先確認行號，再以 sed 替換該行。

驗證是否成功：

```bash
getent hosts server23
```

### ==================== [檔案] A2 搜尋 UUID 檔案（Server2） ====================

用途：在 /etc 找出檔名與直接上層目錄都是 UUID 的檔案。

指令：

```bash
u='[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}'
find /etc -regextype posix-extended -type f -iregex ".*/$u/$u\.exam"
```

替換提醒：

- exam -> 練習 1；練習 2 改 txt。確認只有一個符合的完整路徑。

驗證是否成功：

```bash
u='[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}'
find /etc -regextype posix-extended -type f -iregex ".*/$u/$u\.exam" | wc -l
```

### ==================== [檔案] A2 複製並改名（Server2） ====================

用途：將符合題目的 UUID 檔案複製到指定路徑並保留原檔。

指令：

```bash
cp -- /etc/example/source.exam /tmp/exam_file.txt
```

替換提醒：

- /etc/example/source.exam -> 搜尋結果的完整路徑；/tmp/exam_file.txt -> 練習 1，練習 2 改 /tmp/file。

驗證是否成功：

```bash
ls -l /tmp/exam_file.txt
cmp -- /etc/example/source.exam /tmp/exam_file.txt && echo SAME
```

### ==================== [套件] A3 啟用 Repo 與查套件 ====================

用途：啟用 baseos，再查詢 mail 指令由哪個套件提供。

指令：

```bash
dnf repolist --all
dnf config-manager --set-enabled baseos
```

替換提醒：

- baseos -> 停用的 Repo ID；mail -> 缺少的指令。

驗證是否成功：

```bash
dnf repolist --enabled
dnf provides '*/bin/mail'
```

### ==================== [設定檔] A3 沒有 config-manager 時啟用 Repo ====================

用途：定位 Repo 設定檔，將指定段落已有的 enabled=0 改為 enabled=1。

指令：

```bash
grep -l '^\[baseos\]' /etc/yum.repos.d/*.repo
cp -an /etc/yum.repos.d/rocky.repo /etc/yum.repos.d/rocky.repo.exam-bak
sed -i '/^\[baseos\]/,/^\[/{s/^[[:blank:]]*enabled[[:blank:]]*=[[:blank:]]*0[[:blank:]]*$/enabled=1/;}' /etc/yum.repos.d/rocky.repo
```

替換提醒：

- baseos -> Repo ID；rocky.repo -> grep 查到的檔名，確認該段落已有 enabled 欄位。

驗證是否成功：

```bash
dnf repolist --enabled
```

### ==================== [套件] A3 從 AppStream 安裝 mail ====================

用途：限定套件來源，驗證安裝結果及指令路徑。

指令：

```bash
dnf --repo=appstream install -y s-nail
```

替換提醒：

- appstream -> 題目指定的 Repo ID；s-nail -> dnf provides 查到的套件，EL8 可能是 mailx。

驗證是否成功：

```bash
dnf list installed s-nail
command -v mail
```

### ==================== [排程] A4 Chrony 指定校時來源與時區 ====================

用途：停用既有校時來源，設定題目指定的 NTP 主機及 Asia/Taipei。

指令：

```bash
dnf install -y chrony
cp -an /etc/chrony.conf /etc/chrony.conf.exam-bak
sed -i -E 's/^([[:blank:]]*(server|pool|peer|sourcedir)[[:blank:]]+)/#\1/' /etc/chrony.conf
tee -a /etc/chrony.conf >/dev/null <<'EOF'

server watch.stdtime.gov.tw iburst
server clock.stdtime.gov.tw iburst
EOF
systemctl enable chronyd && systemctl restart chronyd
timedatectl set-timezone Asia/Taipei
```

替換提醒：

- 練習 1 在 Server2，用 watch.stdtime.gov.tw 與 clock.stdtime.gov.tw；練習 2 兩台都做，兩行 server 合成一行 server time.stdtime.gov.tw iburst。

驗證是否成功：

```bash
grep -nE '^[[:blank:]]*(server|pool|peer|sourcedir)[[:blank:]]' /etc/chrony.conf
chronyc sources -v
chronyc tracking
timedatectl
```

### ==================== [帳號] A5 練習 1 建 avengers 群組和六個帳號 ====================

用途：依題目指定的主機建立以 avengers 為主要群組的六個帳號。

指令：

```bash
getent group avengers >/dev/null || groupadd avengers
for u in nick bruce tony odin thor loki; do
  id "$u" >/dev/null 2>&1 || useradd -g avengers "$u"
  printf '%s:%s\n' "$u" exam | chpasswd
done
```

替換提醒：

- exam -> 指定的 Linux 帳號密碼。

驗證是否成功：

```bash
for u in nick bruce tony odin thor loki; do id "$u"; done
passwd -S nick
```

### ==================== [權限] A5 練習 1 設定 /avenger 權限（Server2） ====================

用途：讓 nick 管理全部子目錄，依指定群組授權，並讓所有成員讀寫 temp。

指令：

```bash
for g in legal hr secret bifrost; do getent group "$g" >/dev/null || groupadd "$g"; done
gpasswd -a tony legal
gpasswd -a tony hr
gpasswd -a bruce hr
gpasswd -a bruce secret
for u in bruce odin thor loki; do gpasswd -a "$u" bifrost; done
mkdir -p /avenger/{legal,hr,secret,bifrost,temp}
chown nick:avengers /avenger /avenger/temp
chmod 710 /avenger
for d in legal hr secret bifrost; do chown "nick:$d" "/avenger/$d"; done
chmod 2770 /avenger/{legal,hr,secret,bifrost,temp}
```

替換提醒：

- 個別子目錄用 2770 繼承群組，上層 710 讓組員可通過；禁止測試預期回報 Permission denied。若題目還要求修改別人建立的檔案，接 A5 預設 ACL。

驗證是否成功：

```bash
ls -ld /avenger /avenger/*
id tony
su - tony -c 'test -r /avenger/legal && test -w /avenger/legal && test -w /avenger/hr && echo OK'
su - tony -c 'ls /avenger/secret'
su - bruce -c 'test -w /avenger/secret && test -w /avenger/bifrost && test -w /avenger/hr && echo OK'
su - thor -c 'test -w /avenger/bifrost && test -w /avenger/temp && echo OK'
```

### ==================== [帳號] A5 練習 2 建 staff 群組與帳號（Server1） ====================

用途：建立六個以 staff 為主要群組的帳號。

指令：

```bash
getent group staff >/dev/null || groupadd staff
for u in rowling voldemort dumbledore potter ron hermione; do
  id "$u" >/dev/null 2>&1 || useradd -g staff "$u"
  printf '%s:%s\n' "$u" exam | chpasswd
done
```

替換提醒：

- exam -> 題目指定的 Linux 帳號密碼。

驗證是否成功：

```bash
for u in rowling voldemort dumbledore potter ron hermione; do id "$u"; done
passwd -S rowling
```

### ==================== [權限] A5 練習 2 設定 /folder 權限（Server1） ====================

用途：讓 rowling 管理全部目錄，依題目限制 legal、hr、secret、it 的存取。

指令：

```bash
for g in legal hr secret it; do getent group "$g" >/dev/null || groupadd "$g"; done
gpasswd -a voldemort legal
gpasswd -a voldemort hr
gpasswd -a dumbledore hr
gpasswd -a dumbledore secret
for u in dumbledore potter ron hermione; do gpasswd -a "$u" it; done
mkdir -p /folder/{legal,hr,secret,it}
chown rowling:staff /folder
chmod 710 /folder
for d in legal hr secret it; do chown "rowling:$d" "/folder/$d"; done
chmod 2770 /folder/{legal,hr,secret,it}
```

驗證是否成功：

```bash
ls -ld /folder /folder/*
su - voldemort -c 'test -w /folder/legal && test -w /folder/hr && test ! -x /folder/secret && echo OK'
su - potter -c 'test -w /folder/it && test ! -x /folder/hr && echo OK'
```

### ==================== [權限] A5 預設 ACL 讓組員能修改新檔 ====================

用途：在 setgid 目錄指定預設 ACL，讓新建的一般檔案繼承群組寫入權限。

指令：

```bash
dnf install -y acl
setfacl -m d:u:nick:rwx,d:g::rwx,d:m::rwx,d:o::--- /avenger/{legal,hr,secret,bifrost,temp}
```

替換提醒：

- /avenger 路徑與 nick -> 依題目替換；練習 2 改 /folder 的四個子目錄及 rowling。程式若以 0600 建檔，仍受其建立模式限制。

驗證是否成功：

```bash
getfacl /avenger/hr
```

### ==================== [磁碟] A6 確認裝置、分割區與檔案系統 ====================

用途：在掛載或格式化之前辨認正確裝置並確認題目資料。

指令：

```bash
lsblk -fp /dev/sdb
blkid /dev/sdb
wipefs -n /dev/sdb
```

替換提醒：

- /dev/sdb -> 題目指定的裝置；若檔案系統在 /dev/sdb1，就使用分割區路徑。練習 1 的 /exam_resource 磁碟有題目檔案，直接掛載。

驗證是否成功：

```bash
lsblk -o NAME,SIZE,FSTYPE,UUID,MOUNTPOINTS /dev/sdb
```

### ==================== [磁碟] A6 僅題目要求時格式化空磁碟為 XFS ====================

用途：已確認裝置未掛載且無需保留任何資料時，建立題目指定的 XFS。

指令：

```bash
mkfs.xfs /dev/sdb
```

替換提醒：

- /dev/sdb -> 已確認可格式化的裝置；有分割表、檔案系統或題目資料時先回上一節確認。

驗證是否成功：

```bash
blkid /dev/sdb
```

### ==================== [磁碟] A6 手動掛載並寫入 /etc/fstab ====================

用途：以現有檔案系統的 UUID 與類型設定開機自動掛載。

指令：

```bash
mkdir -p /exam_resource && mount /dev/sdb /exam_resource
cp -an /etc/fstab /etc/fstab.exam-bak
findmnt --fstab --mountpoint /exam_resource
uuid=$(blkid -s UUID -o value /dev/sdb) && fs=$(blkid -s TYPE -o value /dev/sdb) && if ! findmnt --fstab --mountpoint /exam_resource >/dev/null; then printf 'UUID=%s /exam_resource %s defaults 0 0\n' "$uuid" "$fs" | tee -a /etc/fstab; fi
systemctl daemon-reload
```

替換提醒：

- /dev/sdb -> 含檔案系統的裝置；/exam_resource -> 練習 1，練習 2 改 /web-roots；課堂常用 /mydata、/web。

驗證是否成功：

```bash
findmnt --verify
findmnt --fstab --mountpoint /exam_resource
findmnt --mountpoint /exam_resource
ls -l /exam_resource
```

### ==================== [磁碟] A6 實測從 fstab 重新掛載 ====================

用途：在服務使用磁碟之前卸載，再依 fstab 對單一掛載點重掛。

指令：

```bash
cd /
umount /exam_resource && mount /exam_resource
```

替換提醒：

- /exam_resource -> 題目的掛載點。

驗證是否成功：

```bash
findmnt --mountpoint /exam_resource
```

### ==================== [檔案] A7 把程式移到 PATH（Server2） ====================

用途：把題目給的程式移到 /usr/local/bin，讓一般帳號可直接執行。

指令：

```bash
mv -- /opt/exam_check_disk /usr/local/bin/ && chmod a+x /usr/local/bin/exam_check_disk && restorecon -v /usr/local/bin/exam_check_disk
hash -r
```

替換提醒：

- /opt/exam_check_disk -> 原始位置；exam_check_disk -> 題目指定的檔名。以題目要求的帳號測輸出。

驗證是否成功：

```bash
command -v exam_check_disk
su - student -c 'command -v exam_check_disk'
su - student -c 'exam_check_disk'
```

### ==================== [排程] A8 由 syslog 找到行程與排程來源（Server2） ====================

用途：用日誌辨認反覆執行的程式，定位完整路徑及觸發行。

指令：

```bash
journalctl -n 50 --no-pager
tail -n 50 /var/log/messages
ps -fp 2345
readlink /proc/2345/exe
tr '\0' ' ' < /proc/2345/cmdline
grep -Fi examtest /var/log/cron
```

替換提醒：

- 2345 -> 日誌 PID；examtest -> 日誌標籤；examtest.sh -> 找到的程式檔名。短命行程以 cron 日誌與排程內容確認。

驗證是否成功：

```bash
grep -rnF examtest.sh /etc/crontab /etc/cron.d /var/spool/cron /etc/cron.hourly /etc/cron.daily 2>/dev/null
systemctl list-timers --all
```

### ==================== [排程] A8 保存程式副本並註解系統 cron 行（Server2） ====================

用途：在已掛載的 /exam_resource 保留原檔名副本並取消執行權限，再停用查出的排程。

指令：

```bash
findmnt --mountpoint /exam_resource && cp -- /usr/local/sbin/examtest.sh /exam_resource/ && chmod a-x /exam_resource/examtest.sh
sed -n '1p' /etc/cron.d/examjob
sed -i.exam-bak '1s/^\([^#]\)/#\1/' /etc/cron.d/examjob
```

替換提醒：

- /usr/local/sbin/examtest.sh -> 原程式；/etc/cron.d/examjob -> 系統排程檔；第 1 行 -> grep 查到的觸發行，先核對。使用者排程改用下一節。

驗證是否成功：

```bash
stat -c '%A %n' /exam_resource/examtest.sh
grep -nF examtest.sh /etc/cron.d/examjob
```

### ==================== [排程] A8 註解使用者 crontab ====================

用途：若觸發來源是使用者 crontab，可匯出後註解指定行並重新匯入。

指令：

```bash
crontab -u root -l | nl -ba
crontab -u root -l > /root/exam-crontab.bak && sed '3s/^\([^#]\)/#\1/' /root/exam-crontab.bak | crontab -u root -
```

替換提醒：

- root -> 排程帳號；第 3 行 -> 已核實的行號。若查到的是 systemd timer，改用下一節。

驗證是否成功：

```bash
crontab -u root -l | nl -ba
```

### ==================== [排程] A8 停用 systemd timer ====================

用途：若題目程式由 systemd timer 啟動，取消開機啟用並停止排程。

指令：

```bash
systemctl disable --now examjob.timer
```

替換提醒：

- examjob.timer -> 已確認的計時器。

驗證是否成功：

```bash
systemctl is-enabled examjob.timer
systemctl is-active examjob.timer
```

### ==================== [排程] A8 停止行程並刪除原程式（Server2） ====================

用途：在副本與觸發行都驗證後，完成題目要求的停止與移除。

指令：

```bash
ps -fp 2345
kill 2345
test -f /exam_resource/examtest.sh && rm -- /usr/local/sbin/examtest.sh
```

替換提醒：

- 2345 -> 重新以 ps 核對的 PID，行程已結束可略過 kill；路徑、標籤依題目替換。

驗證是否成功：

```bash
test ! -e /usr/local/sbin/examtest.sh && echo REMOVED
journalctl -t examtest --since '2 minutes ago' --no-pager
```

### ==================== [磁碟] A9 只停用檔案型 Swap ====================

用途：即時停用指定 swap 檔並註解其 fstab 條目，保留分割區型 Swap。

指令：

```bash
swapon --show
cp -an /etc/fstab /etc/fstab.exam-bak
swapoff /swap.img && sed -i -E '\@^[[:blank:]]*/swap\.img[[:blank:]]+[^[:blank:]]+[[:blank:]]+swap([[:blank:]]|$)@s/^/#/' /etc/fstab
systemctl daemon-reload
```

替換提醒：

- /swap.img -> swapon 顯示 TYPE 為 file 的路徑；若換檔名，sed 比對中的特殊字元也要跳脫。

驗證是否成功：

```bash
swapon --show
grep -nF /swap.img /etc/fstab
systemctl list-units --type swap --all
free -h
```

## B｜服務題

### ==================== [服務] B1 Apache 安裝與預設首頁 ====================

用途：建立 HTTP 網站、開機啟動並讓另一台主機連線。

指令：

```bash
dnf install -y httpd && systemctl enable --now httpd
echo 'Hello Server23' | tee /var/www/html/index.html
firewall-cmd --permanent --add-service=http && firewall-cmd --reload
```

替換提醒：

- Hello Server23 -> 題目要求的首頁內容；遠端驗證用題目指定 IP 或站名。

驗證是否成功：

```bash
systemctl is-enabled httpd
firewall-cmd --query-service=http
curl -fsS http://localhost/
```

### ==================== [設定檔] B1 Apache VirtualHost 多站台 ====================

用途：為同一個 IP 上的指定主機名稱建立獨立網站。

指令：

```bash
mkdir -p /var/www/html/web1.exam.class
echo web1 | tee /var/www/html/web1.exam.class/index.html
tee /etc/httpd/conf.d/web1.exam.class.conf >/dev/null <<'EOF'
<VirtualHost *:80>
    ServerName web1.exam.class
    DocumentRoot "/var/www/html/web1.exam.class"
    <Directory "/var/www/html/web1.exam.class">
        Require all granted
    </Directory>
    ErrorLog "/var/log/httpd/web1.exam.class-error_log"
    CustomLog "/var/log/httpd/web1.exam.class-access_log" common
</VirtualHost>
EOF
httpd -t && systemctl reload httpd
```

替換提醒：

- web1.exam.class -> 站名；web1 -> 首頁指定內容。若改用 /var/www 之外的目錄，保留 Directory 授權並套 B6 的 SELinux 標籤。

驗證是否成功：

```bash
httpd -S
curl -fsS -H 'Host: web1.exam.class' http://127.0.0.1/
```

### ==================== [服務] B2 PHP-FPM、PDO、mysqli ====================

用途：讓 Apache 執行 PHP 並驗證連 MariaDB 所需的模組。

指令：

```bash
dnf install -y php php-fpm php-pdo php-mysqlnd && systemctl enable --now php-fpm
systemctl restart httpd
echo '<?php echo "PHP OK";' | tee /var/www/html/php-ok.php
```

替換提醒：

- php-ok.php -> 題目指定的測試頁可換此名；自訂站台則同步替換文件根目錄與驗證網址。

驗證是否成功：

```bash
php -m | grep -ixE 'PDO|pdo_mysql|mysqli'
systemctl is-active php-fpm httpd
curl -fsS http://localhost/php-ok.php
```

### ==================== [服務] B3 MariaDB 安裝、開機啟動及 root 密碼 ====================

用途：安裝 MariaDB 並用互動工具設定資料庫 root 密碼。

指令：

```bash
dnf install -y mariadb-server && systemctl enable --now mariadb
mariadb-secure-installation
```

替換提醒：

- 練習 1 在 Server2，密碼 P@ssw0rd；練習 2 在 Server1，密碼 exam。此處輸入的是 MariaDB root 密碼；工具名稱若只有 mysql_secure_installation，改用該名稱。驗證用 -p 依提示輸入密碼。

驗證是否成功：

```bash
systemctl is-enabled mariadb
mariadb -u root -p -e 'SELECT VERSION();'
```

### ==================== [資料庫] B3 建庫並還原 SQL ====================

用途：先確認備份是否含建庫或 USE，再將資料還原到題目指定的 exam。

指令：

```bash
grep -inE '^[[:blank:]]*(CREATE DATABASE|USE[[:blank:]])' /db-backup/db.sql
mariadb -u root -p -e 'CREATE DATABASE IF NOT EXISTS exam;'
mariadb -u root -p exam < /db-backup/db.sql
```

替換提醒：

- /db-backup/db.sql -> 練習 2；練習 1 換 /exam_resource/db_backup 下的實際檔名。若備份自帶 CREATE DATABASE 與 USE，且確認會匯入題目的庫，略過建庫並將匯入指令中的 exam 參數拿掉。

驗證是否成功：

```bash
mariadb -u root -p exam -e 'SHOW TABLES;'
```

### ==================== [資料庫] B3 查資料表、欄位及備份 ====================

用途：用 SELECT 確認資料匯入，並在題目要求時另存 SQL 備份。

指令：

```bash
mariadb -u root -p exam -e 'SHOW TABLES;'
mariadb -u root -p exam -e 'DESCRIBE example_table; SELECT * FROM example_table LIMIT 5;'
mariadb-dump -u root -p --databases exam > /root/exam_backup.sql
```

替換提醒：

- example_table -> SHOW TABLES 查到的表名；exam 與 /root/exam_backup.sql -> 題目指定的庫與備份檔。

驗證是否成功：

```bash
test -s /root/exam_backup.sql && ls -lh /root/exam_backup.sql
```

### ==================== [服務] B4 NFS 伺服器唯讀分享（Server2） ====================

用途：將指定目錄透過 NFS 只讀分享給題目網段。

指令：

```bash
dnf install -y nfs-utils
mkdir -p /web-roots
chmod 755 /web-roots
grep -Fxq '/web-roots 10.6.23.0/24(ro)' /etc/exports || echo '/web-roots 10.6.23.0/24(ro)' | tee -a /etc/exports
systemctl enable --now nfs-server && exportfs -rav
firewall-cmd --permanent --add-service=nfs --add-service=mountd --add-service=rpc-bind && firewall-cmd --reload
```

替換提醒：

- /web-roots -> 分享目錄，需磁碟的題型先做 A6；10.6.23.0/24 -> 題目允許的網段或單一 IP；讀寫題改 rw。已有相同分享時，先調整原規則的位置與內容。

驗證是否成功：

```bash
exportfs -v
showmount -e localhost
systemctl is-enabled nfs-server
```

### ==================== [磁碟] B4 NFS 用戶端手動掛載（Server1） ====================

用途：確認遠端分享可見，手動掛載用於檢查。

指令：

```bash
dnf install -y nfs-utils
showmount -e 10.6.23.12
mkdir -p /mnt/nfs && mount -t nfs -o ro 10.6.23.12:/web-roots /mnt/nfs
```

替換提醒：

- 10.6.23.12 -> NFS 伺服器 IP；/web-roots -> 分享目錄；/mnt/nfs -> 本機掛載點；讀寫題才改 rw。

驗證是否成功：

```bash
findmnt --mountpoint /mnt/nfs
ls -la /mnt/nfs
```

### ==================== [磁碟] B4 NFS 用戶端開機自動掛載（Server1） ====================

用途：將 NFS 寫入 fstab 並用單一掛載點測試開機設定。

指令：

```bash
findmnt --fstab --mountpoint /mnt/nfs
cp -an /etc/fstab /etc/fstab.exam-bak
findmnt --fstab --mountpoint /mnt/nfs >/dev/null || echo '10.6.23.12:/web-roots /mnt/nfs nfs ro,_netdev 0 0' | tee -a /etc/fstab
systemctl daemon-reload
mkdir -p /mnt/nfs
mountpoint -q /mnt/nfs || mount /mnt/nfs
```

替換提醒：

- 10.6.23.12:/web-roots -> 伺服器及分享路徑；/mnt/nfs -> 掛載點；讀寫題才改 rw。先用 findmnt 查現有 fstab 條目，若此前手動掛載，先切離目錄並卸載。

驗證是否成功：

```bash
findmnt --verify
findmnt --fstab --mountpoint /mnt/nfs
findmnt --mountpoint /mnt/nfs
```

### ==================== [服務] B5 Samba 課堂分享與帳號（Server2） ====================

用途：建立 class-share，讓 grp1 可存取 prj1，已驗證的使用者皆可存取 public。

指令：

```bash
dnf install -y samba samba-client policycoreutils-python-utils
getent group grp1 >/dev/null || groupadd grp1
getent group grp2 >/dev/null || groupadd grp2
for u in user11 user12; do id "$u" >/dev/null 2>&1 || useradd -g grp1 "$u"; done
for u in user21 user22; do id "$u" >/dev/null 2>&1 || useradd -g grp2 "$u"; done
for u in user11 user12 user21 user22; do printf '%s\n' student student | smbpasswd -s -a "$u"; done
mkdir -p /mydata/{prj1,public}
chgrp grp1 /mydata/prj1
chmod 770 /mydata/prj1
chmod 777 /mydata/public
semanage fcontext -a -t samba_share_t '/mydata(/.*)?' && restorecon -Rv /mydata
cp -an /etc/samba/smb.conf /etc/samba/smb.conf.exam-bak
grep -Fxq '[class-share]' /etc/samba/smb.conf || tee -a /etc/samba/smb.conf >/dev/null <<'EOF'

[class-share]
    path = /mydata
    guest ok = no
    read only = no
    create mask = 0660
    directory mask = 0770
EOF
testparm -s && systemctl enable smb && systemctl restart smb
firewall-cmd --permanent --add-service=samba && firewall-cmd --reload
```

替換提醒：

- /mydata -> 分享路徑，若題目要求獨立磁碟先做 A6；student -> Samba 密碼；已設定同名分享時先檢查其內容；user11 可進 prj1，user21 應出現 NT_STATUS_ACCESS_DENIED。

驗證是否成功：

```bash
pdbedit -L
ls -ldZ /mydata /mydata/{prj1,public}
smbclient //localhost/class-share -U user11 -c 'cd prj1; ls'
smbclient //localhost/class-share -U user21 -c 'cd prj1; ls'
```

### ==================== [磁碟] B5 Samba 用戶端 CIFS 掛載與 fstab（Server1） ====================

用途：用只限 root 讀取的帳密檔掛載 Samba；開機掛載題才執行 fstab 那行。

指令：

```bash
dnf install -y cifs-utils
mkdir -p /smb-mount
(umask 077; printf 'username=%s\npassword=%s\n' user11 student > /root/smbpass.txt)
chmod 600 /root/smbpass.txt
mount -t cifs -o credentials=/root/smbpass.txt //172.16.23.32/class-share /smb-mount
findmnt --fstab --mountpoint /smb-mount >/dev/null || echo '//172.16.23.32/class-share /smb-mount cifs credentials=/root/smbpass.txt,_netdev 0 0' | tee -a /etc/fstab
```

替換提醒：

- 172.16.23.32 -> Samba 伺服器 IP；user11、student、class-share -> 帳號、密碼、分享名；B5 的 user21 連 prj1 應被拒。

驗證是否成功：

```bash
findmnt --mountpoint /smb-mount
findmnt --verify
ls -la /smb-mount/prj1
```

### ==================== [服務] B5 Windows 用戶端連線 Samba ====================

用途：在 Windows 終端機連線到 Samba 分享並依提示輸入密碼。

指令：

```powershell
net use \\172.16.23.32\class-share * /user:user11
```

替換提醒：

- 172.16.23.32 和 class-share -> 伺服器 IP 及分享名；user11 -> 登入帳號。Windows 檔案總管也可直接貼 UNC 路徑。

驗證是否成功：

```powershell
net use
```

### ==================== [SELinux] B6 排查 403、服務啟動失敗與 AVC ====================

用途：從 AVC 日誌辨認被拒的路徑、連接埠及行為。

指令：

```bash
getenforce
ausearch -m avc -ts recent
```

驗證是否成功：

```bash
journalctl -t setroubleshoot -n 20 --no-pager
```

### ==================== [SELinux] B6 永久啟用服務所需 Boolean ====================

用途：依題型授權 httpd 讀 NFS、讀 CIFS，或透過 TCP 連資料庫。

指令：

```bash
setsebool -P httpd_use_nfs on
setsebool -P httpd_use_cifs on
setsebool -P httpd_can_network_connect_db on
```

替換提醒：

- 下方三行擇題目所需執行；依序對應 NFS、CIFS、PHP TCP 資料庫。其他開關用 getsebool -a 查。

驗證是否成功：

```bash
getsebool httpd_use_nfs httpd_use_cifs httpd_can_network_connect_db
```

### ==================== [SELinux] B6 網站與分享目錄永久標籤 ====================

用途：將非預設位置的網頁設為 httpd 可讀，讓重開機後規則仍保存。

指令：

```bash
dnf install -y policycoreutils-python-utils
semanage fcontext -a -t httpd_sys_content_t '/srv/site(/.*)?' && restorecon -Rv /srv/site
```

替換提醒：

- /srv/site -> 實際路徑；類型依題目可改 httpd_sys_rw_content_t、samba_share_t、public_content_t 或 public_content_rw_t。已有同一條自訂規則要改類型時，用 -m；先用 semanage fcontext -l -C 查。

驗證是否成功：

```bash
ls -ldZ /srv/site
semanage fcontext -l -C
```

### ==================== [SELinux] B6 Apache 改聽 8888 並放行防火牆 ====================

用途：為 Apache 設定非標準 HTTP 埠、永久 SELinux 埠標籤和防火牆。

指令：

```bash
dnf install -y policycoreutils-python-utils
semanage port -a -t http_port_t -p tcp 8888
cp -an /etc/httpd/conf/httpd.conf /etc/httpd/conf/httpd.conf.exam-bak
sed -i -E 's/^[[:blank:]]*Listen[[:blank:]]+80[[:blank:]]*$/Listen 8888/' /etc/httpd/conf/httpd.conf
httpd -t && systemctl restart httpd
firewall-cmd --permanent --add-port=8888/tcp && firewall-cmd --reload
```

替換提醒：

- 8888 -> 指定埠；80 -> 原本的 Listen 埠。若站台用 VirtualHost，該 VirtualHost 的 *:80 也要換成相同新埠。

驗證是否成功：

```bash
semanage port -l | grep '^http_port_t'
ss -ltn 'sport = :8888'
curl -fsS http://localhost:8888/
```

### ==================== [設定檔] B6 SSH 增加指定連接埠（保留目前 SSH 連線測試） ====================

用途：透過 sshd 設定片段、SELinux 及防火牆，讓 SSH 監聽題目指定的埠。

指令：

```bash
dnf install -y policycoreutils-python-utils
grep -nE '^[[:blank:]]*(Include|Port)[[:blank:]]' /etc/ssh/sshd_config
semanage port -a -t ssh_port_t -p tcp 8866
echo 'Port 8866' | tee /etc/ssh/sshd_config.d/60-exam-port.conf
firewall-cmd --permanent --add-port=8866/tcp && firewall-cmd --reload
sshd -t && systemctl reload sshd
```

替換提醒：

- 8866 -> 題目埠；適用 EL9 已啟用 /etc/ssh/sshd_config.d/*.conf Include 的預設設定。若題目只要新埠，確認新連線可用再處理其他已明寫的 Port 行。

驗證是否成功：

```bash
sshd -T | grep '^port '
ss -ltn 'sport = :8866'
```

### ==================== [服務] B7 Nginx 靜態站台 ====================

用途：在 Nginx 題型配置站名及首頁，讓服務開機自動啟動。

指令：

```bash
ss -ltnp 'sport = :80'
systemctl disable --now httpd
dnf install -y nginx
mkdir -p /var/www/html/web1.domain23.linux.class
echo 'Hello web1' | tee /var/www/html/web1.domain23.linux.class/index.html
tee /etc/nginx/conf.d/web1.domain23.linux.class.conf >/dev/null <<'EOF'
server {
    listen 80;
    server_name web1.domain23.linux.class;
    root /var/www/html/web1.domain23.linux.class;
    index index.html;
}
EOF
nginx -t && systemctl enable nginx && systemctl restart nginx
firewall-cmd --permanent --add-service=http && firewall-cmd --reload
```

替換提醒：

- web1.domain23.linux.class -> 題目站名；題目要求 Nginx 接管 80 且 httpd 占用時，才執行停用 httpd 的那一行。

驗證是否成功：

```bash
systemctl is-enabled nginx
curl -fsS -H 'Host: web1.domain23.linux.class' http://localhost/
```

### ==================== [設定檔] B7 Nginx 站台啟用 PHP-FPM ====================

用途：用完整 server 區塊啟用 PHP 並驗證後端真的有執行。

指令：

```bash
dnf install -y php-fpm && systemctl enable --now php-fpm
tee /etc/nginx/conf.d/web1.domain23.linux.class.conf >/dev/null <<'EOF'
server {
    listen 80;
    server_name web1.domain23.linux.class;
    root /var/www/html/web1.domain23.linux.class;
    index index.html index.php;
    location ~ \.php$ {
        try_files $uri =404;
        include fastcgi_params;
        fastcgi_param SCRIPT_FILENAME $document_root$fastcgi_script_name;
        fastcgi_pass unix:/run/php-fpm/www.sock;
    }
}
EOF
echo '<?php echo "PHP OK";' | tee /var/www/html/web1.domain23.linux.class/php-ok.php
nginx -t && systemctl reload nginx
```

替換提醒：

- 站名及文件根目錄 -> 與上一節一致；socket -> 以 /etc/php-fpm.d/www.conf 的 listen 為準。若 SELinux 要求 PHP 存取額外資源，先查 B6 的 AVC。

驗證是否成功：

```bash
systemctl is-active nginx php-fpm
curl -fsS -H 'Host: web1.domain23.linux.class' http://localhost/php-ok.php
```

### ==================== [服務] B8 BIND 權威 DNS、A／TXT／CNAME（Server2） ====================

用途：部署指定正解區域並用區域檔建立 A、TXT、CNAME 與多筆 A 記錄。

指令：

```bash
dnf install -y bind-chroot bind-utils
cp -an /etc/named.conf /etc/named.conf.exam-bak
tee /etc/named.conf >/dev/null <<'EOF'
options {
    listen-on port 53 { 127.0.0.1; 172.16.23.32; };
    listen-on-v6 { none; };
    directory "/var/named";
    recursion no;
};

zone "domain23.linux.class" IN {
    type master;
    file "db.domain23.linux.class";
    allow-query { any; };
};
EOF
tee /var/named/db.domain23.linux.class >/dev/null <<'EOF'
$TTL 3H
@       IN SOA   ns.domain23.linux.class. nsadmin.domain23.linux.class. (
                 1 1D 1H 1W 3H )
@       IN NS    ns
ns      IN A     172.16.23.32
myweb   IN A     192.168.1.20
www     IN TXT   "WEB HOSTING to here"
www     IN A     192.168.20.1
www     IN A     192.168.20.2
web     IN CNAME www
web1    IN CNAME www
EOF
chown root:named /var/named/db.domain23.linux.class
chmod 640 /var/named/db.domain23.linux.class
restorecon -v /var/named/db.domain23.linux.class
named-checkconf -z && systemctl enable named-chroot && systemctl restart named-chroot
firewall-cmd --permanent --add-service=dns && firewall-cmd --reload
```

替換提醒：

- 172.16.23.32 -> Server2 IP，配置中有兩處；domain23.linux.class -> 題目網域；區域檔內的範例 IP 與 TXT -> 題目值；更新區域檔時也增加 SOA serial。此區用完整最小主設定，適合 DNS 專用練習 VM。

驗證是否成功：

```bash
named-checkzone domain23.linux.class /var/named/db.domain23.linux.class
host -t ns domain23.linux.class 127.0.0.1
ss -lntup 'sport = :53'
```

### ==================== [網路] B8 從 Server1 查詢指定 DNS ====================

用途：用 host 指定 DNS 伺服器確認區域的各種記錄。

指令：

```bash
dnf install -y bind-utils
host -t a myweb.domain23.linux.class 172.16.23.32
host -t txt www.domain23.linux.class 172.16.23.32
host -t cname web1.domain23.linux.class 172.16.23.32
```

替換提醒：

- 172.16.23.32 -> DNS IP；domain23.linux.class 及各記錄名稱依題目替換。

驗證是否成功：

```bash
host -t a www.domain23.linux.class 172.16.23.32
```

### ==================== [容器] B9 Podman 埠轉發與目錄持久化 ====================

用途：用 -p 將主機 8080 轉到容器 80，並將首頁存於主機。

指令：

```bash
dnf install -y podman
mkdir -p /srv/podman-web
echo 'hello from host' | tee /srv/podman-web/index.html
podman run -d --name web-lab -p 8080:80 -v /srv/podman-web:/usr/share/nginx/html:ro,Z --restart=always docker.io/library/nginx:latest
systemctl enable podman-restart.service
firewall-cmd --permanent --add-port=8080/tcp && firewall-cmd --reload
```

替換提醒：

- web-lab -> 容器名；8080 -> 主機埠；/srv/podman-web -> 主機網站目錄；:Z 用於容器專用目錄，同目錄需給多個容器時用 :z。

驗證是否成功：

```bash
podman ps
podman port web-lab
curl -fsS http://localhost:8080/
systemctl is-enabled podman-restart.service
```

### ==================== [容器] B9 Podman 自訂網路與名稱互通 ====================

用途：讓掛在同一自訂網路的容器用名稱找到對方。

指令：

```bash
podman network create --subnet 192.168.88.0/24 --gateway 192.168.88.254 net88
podman run -d --name lab1 --network net88 docker.io/library/rockylinux:9 sleep infinity
podman run -d --name lab2 --network net88 docker.io/library/rockylinux:9 sleep infinity
```

替換提醒：

- net88、192.168.88.0/24、192.168.88.254 -> 題目指定網路名稱、子網及閘道。若與其他題型共用同一網路，先檢查既有配置。

驗證是否成功：

```bash
podman network inspect net88
podman exec lab1 getent hosts lab2
```

### ==================== [容器] B9 Podman Named Volume ====================

用途：使用 Podman 管理的 Volume 保存容器網站檔案。

指令：

```bash
podman volume create webdata
podman run -d --name web-volume -p 8081:80 -v webdata:/usr/share/nginx/html docker.io/library/nginx:latest
```

替換提醒：

- webdata -> 資料卷名；web-volume -> 容器名；8081 -> 主機埠。

驗證是否成功：

```bash
podman volume inspect webdata
podman inspect --format '{{range .Mounts}}{{println .Name .Destination}}{{end}}' web-volume
curl -fsS http://localhost:8081/
```

### ==================== [容器] B9 Dockerfile 建映像與匯出匯入 ====================

用途：建立含自訂首頁的映像，並在需要搬移時使用 save／load。

指令：

```bash
mkdir -p /root/mysite/site
echo 'my site built by Dockerfile' | tee /root/mysite/site/index.html
tee /root/mysite/Dockerfile >/dev/null <<'EOF'
FROM docker.io/library/nginx:alpine
COPY ./site /usr/share/nginx/html
EXPOSE 80
EOF
podman build -t mysite:v1 /root/mysite
podman run -d --name mysite -p 8082:80 mysite:v1
podman save -o /root/mysite-v1.tar mysite:v1
podman load -i /root/mysite-v1.tar
```

替換提醒：

- mysite:v1 -> 映像與標籤；8082 -> 主機埠；/root/mysite-v1.tar -> 匯出路徑。搬移到另一 VM 時在目標機執行 load。

驗證是否成功：

```bash
podman image exists mysite:v1 && echo OK
curl -fsS http://localhost:8082/
```

### ==================== [容器] B10 Podman WordPress 與 MySQL（Server2） ====================

用途：讓 WordPress 以容器名稱連到 MySQL，並保存兩個容器的資料。

指令：

```bash
dnf install -y podman
podman run -d --name db --network net88 --restart=always -e 'MYSQL_ROOT_PASSWORD=P@ssw0rd' -e MYSQL_DATABASE=wordpress -e MYSQL_USER=wordpress -e 'MYSQL_PASSWORD=P@ssw0rd' -v wp-db:/var/lib/mysql docker.io/library/mysql:8.0.33-debian
podman logs --tail 30 db
podman exec -it db mysql -u root -p -e 'SHOW TABLES FROM wordpress;'
podman run -d --name web --network net88 --restart=always -p 8080:80 -e WORDPRESS_DB_HOST=db -e WORDPRESS_DB_USER=wordpress -e 'WORDPRESS_DB_PASSWORD=P@ssw0rd' -e WORDPRESS_DB_NAME=wordpress -v wp-web:/var/www/html docker.io/library/wordpress:php8.2-apache
systemctl enable podman-restart.service
firewall-cmd --permanent --add-port=8080/tcp && firewall-cmd --reload
```

替換提醒：

- P@ssw0rd -> 題目資料庫密碼；WORDPRESS_DB_PASSWORD 與 MYSQL_PASSWORD 要一致。使用 B9 的網路步驟建立 net88。8080 若已被 B9 佔用，依題目選別的埠或單獨停止佔用它的練習容器。
- 等 db 可連線再啟動 web；瀏覽器開 http://172.16.23.32:8080/ 完成安裝，再查 wp_users 等資料表。

驗證是否成功：

```bash
podman ps
curl -fsSI http://localhost:8080/
podman exec -it db mysql -u root -p -e 'SHOW TABLES FROM wordpress;'
```

## C｜組合題與重開機驗收

### ==================== [組合題] C1 單機 LAMP 練習 1：確認磁碟、安裝三個服務（Server2） ====================

用途：確認 A6 已掛載 /exam_resource，然後安裝 LAMP 並開放 HTTP。

指令：

```bash
findmnt --mountpoint /exam_resource
ls -l /exam_resource/db_backup /exam_resource/ap_backup
dnf install -y httpd php php-fpm php-pdo php-mysqlnd mariadb-server && systemctl enable --now mariadb php-fpm httpd
firewall-cmd --permanent --add-service=http && firewall-cmd --reload
```

替換提醒：

- 若目錄內沒有 db_backup、ap_backup，回 A6 確認掛載的磁碟；練習 1 的磁碟已放題目檔。

驗證是否成功：

```bash
systemctl is-enabled mariadb php-fpm httpd
php -m | grep -ixE 'PDO|pdo_mysql|mysqli'
```

### ==================== [組合題] C1 練習 1：設定 MariaDB 並匯入備份（Server2） ====================

用途：將題目提供的 SQL 匯入 exam，讓 myid.php 有資料可讀。

指令：

```bash
mariadb-secure-installation
ls -l /exam_resource/db_backup/
grep -inE '^[[:blank:]]*(CREATE DATABASE|USE[[:blank:]])' /exam_resource/db_backup/backup.sql
mariadb -u root -p -e 'CREATE DATABASE IF NOT EXISTS exam;'
mariadb -u root -p exam < /exam_resource/db_backup/backup.sql
```

替換提醒：

- MariaDB root 密碼依練習 1 設為 P@ssw0rd；backup.sql -> db_backup 中實際的檔名。若備份已指定庫，參照 B3。

驗證是否成功：

```bash
mariadb -u root -p exam -e 'SHOW TABLES;'
```

### ==================== [組合題] C1 練習 1：部署 myid.php（Server2） ====================

用途：部署題目提供的 PHP，改第 11 行資料庫密碼並逐層驗證輸出。

指令：

```bash
nl -ba /exam_resource/ap_backup/myid.php
cp -- /exam_resource/ap_backup/myid.php /var/www/html/myid.php
sed -i "11s/^[[:blank:]]*\\\$pass[[:blank:]]*=.*/\$pass = 'P@ssw0rd';/" /var/www/html/myid.php
chmod 644 /var/www/html/myid.php
restorecon -v /var/www/html/myid.php
```

替換提醒：

- 先確認原始檔第 11 行確實是 $pass 再執行 sed；P@ssw0rd -> 資料庫密碼；若用 127.0.0.1 與出現 SELinux TCP 拒絕，套用 B6 對應的 DB 開關。

驗證是否成功：

```bash
ls -lZ /var/www/html/myid.php
php -l /var/www/html/myid.php
php /var/www/html/myid.php
curl -fsS http://localhost/myid.php
```

### ==================== [組合題] C1 練習 1：依題目網址、代號驗收 ====================

用途：在需要執行驗收的那一台加入名稱對應，確認網頁輸出考生代號。

指令：

```bash
grep -Fxq '192.168.23.12 server23' /etc/hosts || echo '192.168.23.12 server23' | tee -a /etc/hosts
```

替換提醒：

- 192.168.23.12 和 server23 -> Server2 的 IP 和題目指定名稱，23 是範例代號。

驗證是否成功：

```bash
getent hosts server23
curl -fsS http://server23/myid.php
```

### ==================== [組合題] C2 練習 2：建立兩個靜態站與 NFS 唯讀分享（Server2） ====================

用途：在 A1 已互通、A6 已掛載 /web-roots 後，從 Server2 建立網站目錄並分享。

指令：

```bash
findmnt --mountpoint /web-roots
dnf install -y nfs-utils
findmnt --mountpoint /web-roots >/dev/null && mkdir -p /web-roots/{web1.exam.class,web2.exam.class,hello.exam.class}
echo web1 | tee /web-roots/web1.exam.class/index.html
echo web2 | tee /web-roots/web2.exam.class/index.html
chmod 755 /web-roots /web-roots/{web1.exam.class,web2.exam.class,hello.exam.class}
chmod 644 /web-roots/{web1.exam.class,web2.exam.class}/index.html
grep -Fxq '/web-roots 10.6.23.0/24(ro)' /etc/exports || echo '/web-roots 10.6.23.0/24(ro)' | tee -a /etc/exports
systemctl enable --now nfs-server && exportfs -rav
firewall-cmd --permanent --add-service=nfs --add-service=mountd --add-service=rpc-bind && firewall-cmd --reload
```

替換提醒：

- 10.6.23.0/24 -> 題目網段；web1、web2 -> 題目規定的首頁輸出；已預置檔案先確認。課堂單站版把 /web 分享給 172.16.23.31，首頁直接放 /web/index.html，內容 hello23。

驗證是否成功：

```bash
findmnt --mountpoint /web-roots
showmount -e localhost
exportfs -v
```

### ==================== [組合題] C2 練習 2：安裝 LAMP 並匯入 exam（Server1） ====================

用途：在 Web 主機啟用 PHP 和 MariaDB，從題目指定的 SQL 匯入資料。

指令：

```bash
dnf install -y httpd php php-fpm php-pdo php-mysqlnd mariadb-server nfs-utils && systemctl enable --now mariadb php-fpm httpd
firewall-cmd --permanent --add-service=http && firewall-cmd --reload
mariadb-secure-installation
grep -inE '^[[:blank:]]*(CREATE DATABASE|USE[[:blank:]])' /db-backup/db.sql
mariadb -u root -p -e 'CREATE DATABASE IF NOT EXISTS exam;'
mariadb -u root -p exam < /db-backup/db.sql
```

替換提醒：

- MariaDB root 密碼設 exam；example_table -> SHOW TABLES 找到的表名，記下 myid.php 要讀取的欄位。若備份已指定庫，參照 B3。

驗證是否成功：

```bash
systemctl is-enabled mariadb php-fpm httpd
php -m | grep -ixE 'PDO|pdo_mysql|mysqli'
mariadb -u root -p exam -e 'SHOW TABLES;'
mariadb -u root -p exam -e 'DESCRIBE example_table; SELECT * FROM example_table LIMIT 5;'
```

### ==================== [組合題] C2 練習 2：NFS 永久掛到 Apache 根目錄（Server1） ====================

用途：將 Server2 的唯讀分享掛到 /var/www/html，讓 Apache 持久讀取 NFS 上的網站。

指令：

```bash
showmount -e 10.6.23.12
cp -an /etc/fstab /etc/fstab.exam-bak
findmnt --fstab --mountpoint /var/www/html >/dev/null || echo '10.6.23.12:/web-roots /var/www/html nfs ro,_netdev 0 0' | tee -a /etc/fstab
systemctl daemon-reload
mountpoint -q /var/www/html || mount /var/www/html
setsebool -P httpd_use_nfs on
```

替換提醒：

- 10.6.23.12 -> Server2；/web-roots -> 分享路徑；若已有相同掛載點的 fstab 條目，先核對來源及選項。

驗證是否成功：

```bash
findmnt --verify
findmnt --mountpoint /var/www/html
ls -l /var/www/html/
getsebool httpd_use_nfs
```

### ==================== [組合題] C2 練習 2：設定三個 VirtualHost（Server1） ====================

用途：在 Apache 建立 web1、web2、hello 三個指定站台。

指令：

```bash
for s in web1 web2 hello; do
  tee "/etc/httpd/conf.d/$s.exam.class.conf" >/dev/null <<EOF
<VirtualHost *:80>
    ServerName $s.exam.class
    DocumentRoot "/var/www/html/$s.exam.class"
    ErrorLog "/var/log/httpd/$s.exam.class-error_log"
    CustomLog "/var/log/httpd/$s.exam.class-access_log" common
</VirtualHost>
EOF
done
httpd -t && systemctl reload httpd
```

替換提醒：

- exam.class 與 web1、web2、hello -> 題目指定的網域和站名，須與 Server2 的目錄完全一致。課堂單站版可直接用 /var/www/html。

驗證是否成功：

```bash
httpd -S
curl -fsS -H 'Host: web1.exam.class' http://127.0.0.1/
curl -fsS -H 'Host: web2.exam.class' http://127.0.0.1/
```

### ==================== [組合題] C2 練習 2：從資料庫讀資料的 myid.php（Server2 寫入） ====================

用途：將 PHP 寫進 Server2 的可寫目錄，讓 Server1 經 NFS 讀取並透過本機 MariaDB 查資料。

指令：

```bash
tee /web-roots/hello.exam.class/myid.php >/dev/null <<'EOF'
<?php
$pdo = new PDO('mysql:host=localhost;dbname=exam;charset=utf8mb4', 'root', 'exam', [PDO::ATTR_ERRMODE => PDO::ERRMODE_EXCEPTION]);
echo $pdo->query('SELECT example_column FROM example_table LIMIT 1')->fetchColumn();
EOF
chmod 644 /web-roots/hello.exam.class/myid.php
```

替換提醒：

- example_column、example_table -> Server1 匯入後查到的欄位和表名；PHP 中最後的 exam 是 MariaDB 密碼。優先使用題目提供的 PHP；若題目只要求固定 MYID23，才用下一節。

驗證是否成功：

```bash
test -r /web-roots/hello.exam.class/myid.php && ls -l /web-roots/hello.exam.class/myid.php
```

### ==================== [組合題] C2 練習 2：只要求固定字串時的 myid.php（Server2） ====================

用途：題目只要求顯示 MYID 加考生代號時，建立簡單的 PHP 輸出頁。

指令：

```bash
echo '<?php echo "MYID23";' | tee /web-roots/hello.exam.class/myid.php
chmod 644 /web-roots/hello.exam.class/myid.php
```

替換提醒：

- MYID23 -> 將 23 換成考生代號；這會覆寫同名頁面，依題意和上一節擇一。

驗證是否成功：

```bash
ls -l /web-roots/hello.exam.class/myid.php
```

### ==================== [組合題] C2 練習 2：三個網址驗收（Server2） ====================

用途：從 Server2 用指定名稱連 Server1，檢查三站輸出。

指令：

```bash
grep -Fxq '10.6.23.11 web1.exam.class web2.exam.class hello.exam.class' /etc/hosts || echo '10.6.23.11 web1.exam.class web2.exam.class hello.exam.class' | tee -a /etc/hosts
```

替換提醒：

- 10.6.23.11 -> Server1 的內網 IP；預期分別為 web1、web2、MYID 加代號。正式驗收前先重開 Server2、再重開 Server1，依練習 2 題意重開後直接評分。

驗證是否成功：

```bash
getent hosts web1.exam.class web2.exam.class hello.exam.class
curl -fsS http://web1.exam.class/
curl -fsS http://web2.exam.class/
curl -fsS http://hello.exam.class/myid.php
```

### ==================== [組合題] C3 推估練習：Samba 與 Apache 共用目錄（Server2） ====================

用途：在 A6 已掛載 /share 後，讓 webadm 經 Samba 寫入，Apache 從同一目錄讀取。

指令：

```bash
findmnt --mountpoint /share
dnf install -y samba samba-client httpd policycoreutils-python-utils
getent group webadm >/dev/null || groupadd webadm
for u in webu1 webu2; do id "$u" >/dev/null 2>&1 || useradd -g webadm "$u"; done
for u in webu1 webu2; do printf '%s\n' student student | smbpasswd -s -a "$u"; done
mkdir -p /share/www
chown root:webadm /share/www
chmod 2775 /share/www
semanage fcontext -a -t public_content_rw_t '/share/www(/.*)?' && restorecon -Rv /share/www
setsebool -P smbd_anon_write on
cp -an /etc/samba/smb.conf /etc/samba/smb.conf.exam-bak
grep -Fxq '[www]' /etc/samba/smb.conf || tee -a /etc/samba/smb.conf >/dev/null <<'EOF'

[www]
    path = /share/www
    valid users = @webadm
    guest ok = no
    read only = no
    force group = webadm
    create mask = 0664
    force create mode = 0664
    directory mask = 2775
    force directory mode = 2775
EOF
testparm -s && systemctl enable smb && systemctl restart smb
firewall-cmd --permanent --add-service=samba && firewall-cmd --reload
```

替換提醒：

- webadm、webu1、webu2、www、student、/share/www -> 題目指定值。若同時做了 B5，確認 www 分享名稱與原段落。

驗證是否成功：

```bash
ls -ldZ /share/www
getsebool smbd_anon_write
smbclient //localhost/www -U webu1 -c 'ls'
```

### ==================== [組合題] C3 推估練習：發佈共用目錄的 Apache 站台（Server2） ====================

用途：讓 Apache 讀取 Samba 上傳到 /share/www 的網頁。

指令：

```bash
tee /etc/httpd/conf.d/share.domain23.linux.class.conf >/dev/null <<'EOF'
<VirtualHost *:80>
    ServerName share.domain23.linux.class
    DocumentRoot "/share/www"
    <Directory "/share/www">
        Require all granted
    </Directory>
</VirtualHost>
EOF
httpd -t && systemctl enable httpd && systemctl restart httpd
firewall-cmd --permanent --add-service=http && firewall-cmd --reload
```

替換提醒：

- share.domain23.linux.class -> 題目站名；/share/www -> 上一節共用目錄。

驗證是否成功：

```bash
httpd -S
systemctl is-enabled smb httpd
```

### ==================== [組合題] C3 推估練習：Samba 上傳後 HTTP 驗收（Server1） ====================

用途：在遠端經 Samba 上傳首頁，再用 HTTP 驗證兩服務讀寫同一檔案。

指令：

```bash
dnf install -y samba-client
echo 'uploaded by webu1' | tee /tmp/index.html
smbclient //172.16.23.32/www -U webu1 -c 'put /tmp/index.html index.html'
grep -Fxq '172.16.23.32 share.domain23.linux.class' /etc/hosts || echo '172.16.23.32 share.domain23.linux.class' | tee -a /etc/hosts
```

替換提醒：

- 172.16.23.32 -> Server2；www、webu1、share.domain23.linux.class -> 分享名、帳號、站名；Samba 依提示輸入 student。

驗證是否成功：

```bash
smbclient //172.16.23.32/www -U webu1 -c 'ls'
curl -fsS http://share.domain23.linux.class/
```

### ==================== [組合題] C3 變化：同目錄加上 NFS 唯讀分享（Server2） ====================

用途：在已可由 Samba 或 Apache 存取的目錄加上 NFS 唯讀分享。

指令：

```bash
dnf install -y nfs-utils
grep -Fxq '/share/www 172.16.23.0/24(ro)' /etc/exports || echo '/share/www 172.16.23.0/24(ro)' | tee -a /etc/exports
systemctl enable --now nfs-server && exportfs -rav
firewall-cmd --permanent --add-service=nfs --add-service=mountd --add-service=rpc-bind && firewall-cmd --reload
```

替換提醒：

- /share/www -> 共用目錄；若是純 Apache 加 NFS，可換 /var/www/html/site；172.16.23.0/24 -> 題目指定的網段。NFS 用戶端掛載見 B4。

驗證是否成功：

```bash
showmount -e localhost
exportfs -v
```

### ==================== [服務] 重開機後依題目驗收 ====================

用途：確認網路、掛載、Swap、時區與服務的開機設定，最終用各題網址或用戶端測試。

指令：

```bash
reboot
```

替換提醒：

- 只驗證該主機有做的項目，服務名稱填題目要求的項目。正式驗收前的重開機與登入依考卷指示。

驗證是否成功：

```bash
ip -br addr
findmnt --verify
findmnt -t xfs,nfs,nfs4,cifs
swapon --show
timedatectl
chronyc sources -v
systemctl is-enabled httpd php-fpm mariadb
systemctl is-active httpd php-fpm mariadb
firewall-cmd --list-all
```

## 參考

- 同資料夾《上機考題總覽》與 A1～C3 題型筆記、《期末練習與DNS補充》。
- Chrony 設定與驗證、SELinux 持久設定及共用標籤參考。[RHEL 9 系統設定](https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/9/htmlsingle/configuring_basic_system_settings/index)、[RHEL 9 SELinux](https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/9/html-single/using_selinux/index)、[Samba SELinux 政策手冊](https://www.linuxcampus.net/documentation/selinux-policy/smbd.html)。
