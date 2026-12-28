---
tags: [Linux, 伺服器架設, Nginx, VirtualHost, MariaDB, phpMyAdmin]
source: https://hackmd.io/@ntub-class/B12EXeiufx
date: 2026-11-16
---

# Nginx 與 MariaDB、phpMyAdmin

> [!abstract] 這份筆記在講什麼
> 整理 2026-11-16 課程內容：Nginx Web Server 安裝、Nginx Virtual Hosting 設定、MariaDB 資料庫安裝與 phpMyAdmin 管理介面部署。
>
> 回到總目錄：[[伺服器架設與規劃]]。

原始頁面：[Nginx Web Server](https://hackmd.io/@ntub-class/B12EXeiufx/%2FyJ6mzRkNTxS0OeA8ctRgiA)、[Nginx Virtual Hosting](https://hackmd.io/@ntub-class/B12EXeiufx/%2FEq28Asp8QBGe5P75pdu4rA)、[MariaDB 資料庫安裝](https://hackmd.io/@ntub-class/B12EXeiufx/%2FEyz4nCViTz-u73LWNuxY7w)、[phpMyAdmin 管理介面](https://hackmd.io/@ntub-class/B12EXeiufx/%2FE9GJgbl6QmSzvUL5hSC4Ng)

---

## Nginx Web Server

@Server2

停用並移除 Apache

```
root# systemctl stop httpd
root# dnf remove httpd
```

安裝 nginx

```
root# dnf list nginx
root# dnf install -y nginx
```

啟用 nginx，設定防火牆

```
root# systemctl enable nginx
root# systemctl start nginx

root# firewall-cmd --permanent --add-service=http
root# firewall-cmd --reload
```

檢查 nginx 是否聆聽 TCP/80

```
root# ss -ntulp | grep nginx
```

查看 nginx 狀態

```
root# systemctl status nginx
```

@Desktop

Firefox: http://serverX

@Server2

修改首頁檔案

```
root# cd /usr/share/nginx/html/
root# echo Hello ServerX > index.html
```

@Desktop

Firefox: http://serverX

> ![](https://i.imgur.com/CDBWg5v.png)

---

## Nginx VirtualHost

### 建 serverX

@Server2

進入設定目錄

```
root# cd /etc/nginx/conf.d/

root# ls -lh
```

編輯站台設定 (serverX)

```
root# vi serverX.conf
```

```
server {
    listen 80;
    server_name serverX;

    index index.html;

    location / {
        root /var/www/html;
    }
}
```

測試設定檔是否正確

```
root# nginx -t
nginx: the configuration file /etc/nginx/nginx.conf syntax is ok
nginx: configuration file /etc/nginx/nginx.conf test is successful
```

載入新的設定值

```
root# nginx -s reload
root# systemctl reload nginx
```

@Desktop

查看 serverX 是否可瀏覽

```
student$ curl http://serverX
```

### 建立 web1.domainX.linux.class

* 首頁設定為 home.htm 與 index.php

進入設定目錄

```
root# cd /etc/nginx/conf.d/

root# ls -lh
```

編輯 `web1.domainX.linux.class.conf`

```
root# vi web1.domain11.linux.class.conf
```

```
server {
    listen 80;
    server_name web1.domainX.linux.class;

    index home.html index.php;

    location / {
        root /var/www/html/web1.domainX.linux.class;
    }
}
```

測試設定檔是否正確

```
root# nginx -t
nginx: the configuration file /etc/nginx/nginx.conf syntax is ok
nginx: configuration file /etc/nginx/nginx.conf test is successful
```

重新載入新的設定

```
root# nginx -s reload
root# systemctl reload nginx
```

@Desktop

```
student# curl http://web1.domainX.linux.class
FAIL!
```

![](https://i.imgur.com/7bJJ5Tk.png)

```
student# curl http://web1.domainX.linux.class/index.html
```

![](https://i.imgur.com/9VsIZAl.png)


### 設定支援 PHP

* 設定讓 `http://web1.domainX.linux.class/` 支援 PHP 功能

安裝 `php-fpm`

```
root# dnf install -y php-fpm
root# systemctl enable --now php-fpm
```

進入設定目錄

```
root# cd /etc/nginx/conf.d/

root# ls -lh
```

編輯 `web1.domainX.linux.class.conf`，增加 PHP 支援功能

```
root# vi web1.domainX.linux.class.conf
```

```
server {
    listen 80;
    server_name web1.domainX.linux.class;

    index home.html index.php;

    location / {
        root /var/www/html/web1.domainX.linux.class;
        location ~ \.(php|phar)(/.*)?$ {
            fastcgi_split_path_info ^(.+\.(?:php|phar))(/.*)$;

            fastcgi_intercept_errors on;
            fastcgi_index  index.php;
            include        fastcgi_params;
            fastcgi_param  SCRIPT_FILENAME  $document_root$fastcgi_script_name;
            fastcgi_param  PATH_INFO $fastcgi_path_info;
            fastcgi_pass   php-fpm;
        }
    }
}
```

```
root# nginx -t
```

```
root# systemctl reload nginx
```

@Server1

```
student$ curl http://serverX/
```

```
student$ curl http://web1.domainX.linux.class/phpinfo.php
```

```
student$ curl http://web2.domainX.linux.class/jsontest.php
```

---

## MariaDB 資料庫安裝

### 目標

* 瞭解 MariaDB 安裝方式。
* 能夠設定 MariaDB 管理者（`root`）密碼。
* 能夠使用指令模式做簡單的資料庫資訊查詢。

> [!info]
> 本範例在 `Server2` 中實作

### MariaDB 概述

MariaDB 是關連式資料庫的一種，採用 GPL license。

MariaDB 由原先 MySQL 創始員之一的開發者，使用 MySQL 原始碼進行複製開發而成。MariaDB 資料庫在處理方面，與 MySQL 能夠有高程度的相容性，使用 MySQL 開發的資料庫備份檔案，也能夠還原到 MariaDB 並且運作良好。

在伺服器端方面，Enterprise Linux 中，預設提供 MariaDB 10.3 版本使用。MariaDB Server 監聽 3306/TCP，與 MySQL 資料庫一樣。

在用戶端工具方面，可以使用原先生 `mysql` 指令進行管理，程式開發則一樣可以使用 `mysql driver` 進行連線操作。

### 安裝 MariaDB 服務

要提供 MariaDB 資料庫服務，必須安裝 `mairadb-server` 套件，我們可以直接使用作業系統提共的版本進行安裝。

**@Server2**

下列流程能夠在 Enterprise Linux 中安裝並初始化 MariaDB Server。

1. 查看系統中是否有 MariaDB 安裝套件。

    ```
    root# dnf list mariadb-server
    ```

2. 安裝 MariaDB Server。

    ```
    root# dnf install -y mariadb-server
    ```

3. 查看資料庫實體檔，並建立初始化資料。

    ```
    root# ls -l /var/lib/mysql/
    ```

    ```
    root# systemctl enable --now mariadb
    ```

    ```
    root# ls -l /var/lib/mysql/
    ```
    
4. 查看 MariaDB 服務狀態。

    ```
    root# systemctl status mariadb
    ```
    
### 設定管理者密碼

若要管理 MariaDB，在伺服器本機中最常使用 `mysql` 指令，這個指令在安裝 `mariadb-server` 時會一併安裝。

第一次登入 MariaDB 時不需要使用密碼，但這個有資料庫安全性的疑慮，因為我們必須在第一次安裝完成後為管理者設定密碼以確保資料庫服務受到基本的保護。

第一次設定密碼時，可以使用 `mysql_secure_installation` 指令進行設定，該指令提供了互動式方法可以快速設定 MariaDB 的管理者帳號（`root`）密碼。

設定流程如下：

```
root# mysql_secure_installation 
```

```

NOTE: RUNNING ALL PARTS OF THIS SCRIPT IS RECOMMENDED FOR ALL MariaDB
      SERVERS IN PRODUCTION USE!  PLEASE READ EACH STEP CAREFULLY!

In order to log into MariaDB to secure it, we'll need the current
password for the root user.  If you've just installed MariaDB, and
you haven't set the root password yet, the password will be blank,
so you should just press enter here.

Enter current password for root (enter for none): (直接按下 [Enter])
OK, successfully used password, moving on...

Setting the root password ensures that nobody can log into the MariaDB
root user without the proper authorisation.

Set root password? [Y/n] Y (是否設定 root 密碼)
New password: (輸入 rockylinux)
Re-enter new password: (輸入 rockylinux)
Password updated successfully!
Reloading privilege tables..
 ... Success!


By default, a MariaDB installation has an anonymous user, allowing anyone
to log into MariaDB without having to have a user account created for
them.  This is intended only for testing, and to make the installation
go a bit smoother.  You should remove them before moving into a
production environment.

Remove anonymous users? [Y/n] Y (是否移除匿名帳號)
 ... Success!

Normally, root should only be allowed to connect from 'localhost'.  This
ensures that someone cannot guess at the root password from the network.

Disallow root login remotely? [Y/n] Y (是否關閉 root 遠端登入功能)
 ... Success!

By default, MariaDB comes with a database named 'test' that anyone can
access.  This is also intended only for testing, and should be removed
before moving into a production environment.

Remove test database and access to it? [Y/n] Y (是否移除 test 資料庫)
 - Dropping test database...
 ... Success!
 - Removing privileges on test database...
 ... Success!

Reloading the privilege tables will ensure that all changes made so far
will take effect immediately.

Reload privilege tables now? [Y/n] Y (是否立即載入新的權限)
 ... Success!

Cleaning up...

All done!  If you've completed all of the above steps, your MariaDB
installation should now be secure.

Thanks for using MariaDB!

```

透過以上設定流程後，就可以完成資料庫 `root` 密碼的設定。

### 登入 MariaDB

使用 `mysql` 工具登入 MariaDB 後，就可以進行資料庫管理，使用下列方式進行登入：

```
root# mysql -u root -p -h localhost
Enter password:  (輸入 rockylinux，畫面不會出現任何字符)
Welcome to the MariaDB monitor.  Commands end with ; or \g.
Your MariaDB connection id is 16
Server version: 10.3.35-MariaDB MariaDB Server

Copyright (c) 2000, 2018, Oracle, MariaDB Corporation Ab and others.

Type 'help;' or '\h' for help. Type '\c' to clear the current input statement.

MariaDB [(none)]>
```

上述示範裡，`-u` 代表登入的帳號、`-p` 代表使用密碼登入、`-h` 代表登入到指定的主機。

### 簡易查看資料庫資訊

當您看到 `MariaDB [(none)]>` 字眼後，代表已經成功登入並且可以開始進行資料庫操作。在 MariaDB 中的每一個語法完成時必須加入分號（`;`）表示該言句的結束。

下列為常用的資料庫資訊查詢方法

* 查看資料庫版本

    ```
    MariaDB [(none)]> select @@version;
    +-----------------+
    | @@version       |
    +-----------------+
    | 10.3.35-MariaDB |
    +-----------------+
    1 row in set (0.000 sec)
    ```
    
* 查看哪些語法正在執行

    ```
    MariaDB [(none)]> show processlist;
    +----+-------------+-----------+------+---------+------+--------------------------+------------------+----------+
    | Id | User        | Host      | db   | Command | Time | State                    | Info             | Progress |
    +----+-------------+-----------+------+---------+------+--------------------------+------------------+----------+
    |  2 | system user |           | NULL | Daemon  | NULL | InnoDB purge worker      | NULL             |    0.000 |
    |  1 | system user |           | NULL | Daemon  | NULL | InnoDB purge coordinator | NULL             |    0.000 |
    |  4 | system user |           | NULL | Daemon  | NULL | InnoDB purge worker      | NULL             |    0.000 |
    |  3 | system user |           | NULL | Daemon  | NULL | InnoDB purge worker      | NULL             |    0.000 |
    |  5 | system user |           | NULL | Daemon  | NULL | InnoDB shutdown handler  | NULL             |    0.000 |
    | 16 | root        | localhost | NULL | Query   |    0 | Init                     | show processlist |    0.000 |
    +----+-------------+-----------+------+---------+------+--------------------------+------------------+----------+
    6 rows in set (0.000 sec)
    ```

* 查看有哪些資料庫

    ```
    MariaDB [(none)]> show databases;
    +--------------------+
    | Database           |
    +--------------------+
    | information_schema |
    | mysql              |
    | performance_schema |
    +--------------------+
    3 rows in set (0.001 sec)
    ```

* 查看資料庫有哪些使用者

    ```
    MariaDB [(none)]> select user,host from mysql.user;
    +------+-----------+
    | user | host      |
    +------+-----------+
    | root | 127.0.0.1 |
    | root | ::1       |
    | root | localhost |
    +------+-----------+
    3 rows in set (0.000 sec)
    ```
    
* 查看指定使用者的權限

    ```
    MariaDB [(none)]> show grants for `root`@`localhost`;
    +----------------------------------------------------------------------------------------------------------------------------------------+
    | Grants for root@localhost                                                                                                              |
    +----------------------------------------------------------------------------------------------------------------------------------------+
    | GRANT ALL PRIVILEGES ON *.* TO `root`@`localhost` IDENTIFIED BY PASSWORD '*5ADEB5B2D6B3373F856DC3C959CD30227CA329F8' WITH GRANT OPTION |
    | GRANT PROXY ON ''@'%' TO 'root'@'localhost' WITH GRANT OPTION                                                                          |
    +----------------------------------------------------------------------------------------------------------------------------------------+
    2 rows in set (0.000 sec)
    ```
    
* 建立一個 `classdb` 資料庫

    ```
    MariaDB [(none)]> CREATE DATABASE classdb;
    ```
    
* 刪除 `classdb` 資料庫

    ```
    MariaDB [(none)]> DROP DATABASE classdb;
    ```

---

## phpMyAdmin Web 管理介面

### 目標

* 能夠在主機中搭配 phpMyAdmin 管理 MariaDB 資料庫。
* 能夠在 phpMyAdmin 中備份與還原資料庫。

> [!info]
> - 本範例在 `Server2` 中實作，在 `Windows` 中驗證

### phpMyAdmin 概述

phpMyAdmin 是用來管理 MariaDB/MySQL 的套件，使用 PHP 編寫而成，所以我們必須提供有 PHP 的 Web 執行環境讓 phpMyAdmin 可以運作。

phpMyAdmin 的下載網址為 https://www.phpmyadmin.net/downloads/ ，phpMyAdmin 有很多版本可以使用，最重要的是要和伺服器中的 PHP 與 MariaDB 有所對應，才能選擇合適的版本使用。

在 Enterprise Linux 的 PHP 版本為 7.2，MariaDB 的版本為 10.3，所以在此規格以上的 phpMyAdmin 版本就可以使用。

![](https://i.imgur.com/ajVqasu.png)

選定使用的版本後，會有多個打包版本可供選擇，在 Linux 中選擇 tar.gz 最為通用，建議可以使用該打包版本。

### 安裝必要套件

在 Server2 執行下列程式，讓 Web 服務提供可以執行 phpMyAdmin 的環境。

@Server2 (Apache/Nginx 二選一)

#### Apache

安裝 Apache (httpd) 與 PHP (php-fpm) 服務。

```
root# dnf install -y httpd php-fpm
```

#### Nginx

安裝 Nginx (nginx) 與 PHP (php-fpm) 服務。

```
root# dnf install -y nginx php-fpm php
```

#### 安裝 phpMyAdmin 必要套件

安裝 phpMyAdmin 需要的 PHP 模組。

```
root# dnf install -y php-pdo php-mysqli php-mbstring php-json php-xml
```

安裝解開 `.tar.gz` 的套件。

```
root# dnf install -y unzip
```

重新啟動 `php-fpm`，讓剛才安裝好的模組生效。

```
root# systemctl restart php-fpm
```

### 安裝 phpMyAdmin

由於 Enterprise Linux 8 提供的 PHP 與 MairaDB 的版本符合目前 phpMyAdmin 最高版本的需求，所以在此選擇 `phpMyAdmin-5.2.0-all-languages.tar.gz` 的檔案，使用下列流程就可以快速安裝好 phpMyAdmin。

因為 phpMyAdmin 是 Web 應用程式，所以在搭配 Apache 的情況下必須放置於 `/var/www/html/` 的根目錄路徑，這樣開啟時才能夠被執行。

@Server2

```
root# cd /var/www/html/web1.domainX.linux.class/

root# curl -OJL https://files.phpmyadmin.net/phpMyAdmin/5.2.3/phpMyAdmin-5.2.3-all-languages.zip

root# tar -zxf phpMyAdmin-5.2.3-all-languages.zip

root# mv phpMyAdmin-5.2.3-all-languages sql
```

### 登入 phpMyAdmin

完成以上安裝後，就可以在 Server1 中開啟 phpMyAdmin。

@Windows

Firefox: http://web1.domainX.linux.class/sql/

![image](https://hackmd.io/_uploads/rJLVqEORzx.png)

使用設定好的帳號登入，就可以開始進行 phpMyAdmin 的操作。

![image](https://hackmd.io/_uploads/H1Z79EORzx.png)
