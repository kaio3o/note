---
tags: [Linux, 伺服器架設, DNS, Apache, httpd, PHP]
source: https://hackmd.io/@ntub-class/B12EXeiufx
date: 2026-11-09
---

# DNS 用戶端與 Apache

> [!abstract] 這份筆記在講什麼
> 整理 2026-11-09 課程內容：DNS 用戶端查詢與 `/etc/hosts`、Apache（httpd）網頁伺服器架設、Apache 整合 PHP。
>
> 回到總目錄：[[伺服器架設與規劃]]。

原始頁面：[DNS 用戶端](https://hackmd.io/@ntub-class/B12EXeiufx/%2F-gdnlzUBTHWvBmS-FG46dw)、[Apache Web Server](https://hackmd.io/@ntub-class/B12EXeiufx/%2F4wLHTFTDSWCqQsDVlnWTWA)、[Apache + PHP](https://hackmd.io/@ntub-class/B12EXeiufx/%2F_3N8j-icSoCubeJN0to8sw)

---

## DNS 用戶端

目標:

* 瞭解如何使用 DNS 工具進行名稱解悉查詢。
* 瞭解作業系統對於 主機名稱與 IP 對應的查找關係。

> [!info]
> 本範例均在 `server1` 中實作

### DNS 概述

DNS 全名為 Domain Name Service，主要用來負責主機名稱與 IP 的對應。在現代的 DNS 服務範圍內已經擴大到了和資訊安全有關的議題。

我們知道設備傳送資料時是使用 IP 進行溝通，但是人們無法記錄這些看起沒有意義的數字，人們對於文字的記憶相對是好的，所以就要有方式把 "名稱" 和 "IP" 做對應。

在 DNS 對於主機名稱的說法中，通常有 2 種說法，分別為 FQDN 與 Sort Name，簡單說明如下：

* FQDN: 全名為 Fully Qualified Domain Name，稱為完整名稱，包含了主機的簡短名稱與其網域名稱的完整組合。比如有一個短名稱為 www，網域名稱為 linux.class，其完整名稱 FQDN 為 `www.linux.class`。
* Sort Name: 移為短名稱、簡易名稱 (Simple Name) 等說法，主要是為了簡化表示，比方一個 `www.linux.class` 的 FQDN 來說，人們說了 `www` 就知道該短名稱代表者 `www.linux.class`。

不論是 FQDN 或是 Sort Name，在 DNS 系統裡都是有其意義的，在用戶端則是查詢記錄的方法表示。

### 瞭解名稱對應表（hosts）

在 DNS 發展之前，計算機數量不多，我們為每台計算機進行取名，然後把 IP 位置對應起來，通常是以檔案的方式做為對應的方式，看起來就像下列的結果：

```
127.0.0.1 localhost localhost.localdoman

192.168.1.5 erp erp.internal.linux.class
```

以上案例我們可以很明顯的知道有一個對應表，這個對應表是以空白（或 [TAB]） 隔開。其意思代表 `127.0.0.1` 對應到 `localhost` 與 `localhost.localdomain`；192.168.1.5 對應到 `erp` 與 `erp.internal.linux.class`。這時候人們就可以很容易瞭解該 IP 主機的名稱。

作業系統會把這個表取名稱 `hosts` 做為初步查詢的對應表，在 Unix/Linux 中完整位置為 `/etc/hosts`，在 Windows 中為 `C:\Windows\System32\drivers\etc\hosts`。

透過以上的方法我們可以自行修改 `/etc/hosts` 檔案新增自己的 IP 與主機對應表。

#### 應用

* 設定一主機名稱為 `myweb.linux.class` 對應到 `10.6.X.11`

    測試找不到 `myweb.linux.class`
    
    ```
    root# ping myweb.linux.class
    ping: myweb.linux.class: Name or service not known
    ```
    
    修改 `/etc/hosts`

    ```
    root# vi /etc/hosts
    ```
    
    ```
    最後一筆新增
    ...
    
    10.6.X.11 myweb.linux.class
    ```
    
    測試 `myweb.linux.class` 應會回覆 `10.6.X.11`
    
    ```
    root# ping myweb.linux.class
    PING myweb.linux.class (10.6.3.11) 56(84) bytes of data.
    ```
    
    > ![](https://i.imgur.com/mHOdti3.png)

### 瞭解 DNS 用戶端

使用對應表的方式可以簡單進行對應，但是數量一多的時候就會變成維護麻煩，而且每一台相關的主機也要一同更新才能互相溝通。

此時我們需要一個名稱查詢服務，也就是 DNS 服務。在一般的應用中我們會使用 DNS 工具驗證服務對應是否正確。

下表中列出幾個常見的 DNS 記錄：

| 類型 | 用意 |
| -------- | -------- |
| A     | IPv4 對應     |
| AAAA     | IPv6 對應     |
| CNAME     | 別名對應     |
| NS     | DNS 主機位置   |
| MX     | 該位置的郵件主機位置   |

在 Enterprise Linux 中，至少有 3 種用戶端工具讓管理者可以使用，分別為 `nslookup`、`host` 與 `dig` 最為常用，這 3 個工具被包裝在 `bind-utils` 套件中，使用下列方式就可以將其安裝好：

```
root# dnf install -y bind-utils
```

透過下列示範，我們可以簡單的瞭解使用 `host` 工具來做用戶端檢測方法：

* 查詢 `google.com` 的主機位置，只查 IPv4

    ```
    root# host -t a www.google.com
    www.google.com has address 172.217.163.36
    ```

* 查詢 `google.com` 的主機位置，只查 IPv6

    ```
    root# host -t aaaa www.google.com
    www.google.com has IPv6 address 2404:6800:4012:2::2004
    ```

* 查出寄到 `gmail.com` 有哪些主機

    ```
    root# host -t mx gmail.com
    gmail.com mail is handled by 40 alt4.gmail-smtp-in.l.google.com.
    gmail.com mail is handled by 30 alt3.gmail-smtp-in.l.google.com.
    gmail.com mail is handled by 10 alt1.gmail-smtp-in.l.google.com.
    gmail.com mail is handled by 20 alt2.gmail-smtp-in.l.google.com.
    gmail.com mail is handled by 5 gmail-smtp-in.l.google.com.
    ```

* 查出 `yahoo.com` 的 DNS 服由哪些主機負責

    ```
    root# host -t ns yahoo.com
    yahoo.com name server ns3.yahoo.com.
    yahoo.com name server ns1.yahoo.com.
    yahoo.com name server ns5.yahoo.com.
    yahoo.com name server ns2.yahoo.com.
    yahoo.com name server ns4.yahoo.com.
    ```

* 查出 `tw.yahoo.com` 的 IP 資訊

    ```
    root# host tw.yahoo.com
    tw.yahoo.com is an alias for fp-ycpi.g03.yahoodns.net.
    fp-ycpi.g03.yahoodns.net has address 119.161.15.252
    fp-ycpi.g03.yahoodns.net has address 119.161.16.11
    fp-ycpi.g03.yahoodns.net has address 119.161.15.251
    fp-ycpi.g03.yahoodns.net has address 119.161.16.12
    fp-ycpi.g03.yahoodns.net has IPv6 address 2406:2000:9c:800::11
    fp-ycpi.g03.yahoodns.net has IPv6 address 2406:2000:9c:800::12
    fp-ycpi.g03.yahoodns.net has IPv6 address 2406:2000:a0:807::1
    fp-ycpi.g03.yahoodns.net has IPv6 address 2406:2000:a0:807::2
    ```

    解悉：`tw.yahoo.com` 沒有專屬的 IP 對應，它是 `p-ycpi.g03.yahoodns.net` 的別名，而 `p-ycpi.g03.yahoodns.net` 同時對應到多個 IP，顯示應有多個主機進行服務。
    
    
### 查詢順序

在 Linux 中，如同一開始使用 `ping` 工具進行最簡單的測試，一般程式端會使用作業系統提供的相關函式讓程式快速取得 IP 位置，但作業系統怎麼知道要先查 `hosts` 還是要查 DNS 呢？在 `/etc/nsswitch.conf` 檔案就有把順序指定好了。

查看主機查找順序：

```
root# grep hosts: /etc/nsswitch.conf
hosts:      files dns myhostname
```

由上輸出我們可以看到當作業系統要找出主機與 IP 對應時，會先找 `files（/etc/hosts）`，再找 `dns`，最後再機本機的電腦名稱作為回覆 `myhostname`。

在 Unix/Linux 作業系統中，如果需要使用 DNS 查詢主機與 IP 對應的話，會先參考主機設定的 DNS 主機是哪一台，這個設定檔為 `/etc/resolv.conf`。

`/etc/resolv.conf` 檔案格式相當單純，以下為示範內容：

```
# Generated by NetworkManager
nameserver 168.95.1.1
nameserver 8.8.8.8
search linux.class
```

以上輸出結果，以 `nameserver` 關鍵字我們可以知道主機設定了 DNS 主機有 2 台，分別為 `168.95.1.1` 與 `8.8.8.8`，預設詢找域名（關鍵字為 `search`）為 `linux.class`。

在 Enterprise Linux 中，管理者無須手動修改 `/etc/resolv.conf` 檔案，使用 NetworkManager 提供的 `nmtui` 指令就可以設定了。

由於 `search` 指令中輸入了 linux.class，所以用戶端在查詢 `www.linux.class` 這個 FQDN 時，就可以縮短為 `www` 就可以了。

### 練習

* `www.google.com` 在網路上是實際的存在的 DNS 記錄，如果在 `/etc/hosts` 裡也加入一筆 `www.google.com` 對應到 192.168.1.20 的話，`ping` 會得到哪一個 IP？
* 因為專案關係必需要有 `demo.abc.com` 作為示範，但該 FQDN 並未在網路上流通，如何在主機讓此筆記錄是有效的。

---

## Apache Web Server

### 目標

* 瞭解 HTTP 使用協定與連接 Port。
* 瞭解 "用戶端" 與 "伺服器端" 差異。
* 能夠設定伺服器提供 Web 服務。
* 能夠設定讓伺服器讓其它 IP 連入。

> [!info]
> 本範例在 `Server2` 建立服務; 在 `Server1` 驗證

### HTTP 概述

隨著 Web 應用程式的普級，人們已習慣使用 "瀏覽器" 開啟 "網站" 或 "網頁式應用系統"。在此段的操作流程，瀏覽器扮演但者 "用戶端" 的角色，透過這些使用者端工具連向網站，而提供站或系統的服務則稱之為 "伺服器端"。

伺服器必須透過必要設定才能提供網頁服務，在實際操作之前，管理者必須先瞭解一些必要的標準知識，以便在除錯或設定時更加的準確與順利。

HTTP 服務標準在 RFC 2616 中提供了標準說明，這個說在 https://datatracker.ietf.org/doc/html/rfc2616 中有完整描述。

因 RFC 內容細節較多，其實在建立 Web 服務時，留意下列 2 點重點即可完成基本服務：

* HTTP 服務通常使用 TCP/IP 連線。
* HTTP 通常使用 80 Port。

在 Linux 裡以 Apache 為最常用的網站伺服器服務，Apache 在整個 HTTP 歷史中也扮演重要著重要的角色，筆者認為有幾點原因：

* 歷史悠久，入門容易。
* 整合的模組完整，不論是官方或第三方均有合適的應用。
* 由 Apache 基金會提供維運。

在 Enterprise Linux 8 中，Apache 被打包名為 `httpd` 的套件，因此我門必須先行安裝再設定設定，因為 Web 服務需要讓其它主機（使用者）連入，所以我們可以使用 `firewall-cmd` 設定 `httpd` 服務的允許連入。

### 設定基本網站服務

本小節裡我們必須在主機中安裝 Apache 服務並設定讓服務順利啟動。

以下為 `httpd` 安裝流程參考：

**@Server2**

1. 使用下列方式安裝 httpd 套件。

    ```
    root# dnf install httpd
    ```

2. 設定開機時啟動 `httpd` 服務，並且一併啟動。

    設定開機時啟動 `httpd`
    ```
    root# systemctl enable httpd
    ```
    
    直接啟動 `httpd` 服務
    
    ```
    root# systemctl start httpd
    ```

    確認 `httpd` 服務狀態
    
    ```
    root# systemctl status httpd
    ● httpd.service - The Apache HTTP Server
       Loaded: loaded (/usr/lib/systemd/system/httpd.service; enabled; vendor preset: disabled)
      Drop-In: /usr/lib/systemd/system/httpd.service.d
               └─php-fpm.conf
       Active: active (running) since Sat 2022-11-12 21:51:45 CST; 1min 38s ago
         Docs: man:httpd.service(8)
     Main PID: 738583 (httpd)
       Status: "Running, listening on: port 80"
        Tasks: 213 (limit: 23672)
       Memory: 25.4M
       CGroup: /system.slice/httpd.service
               ├─738583 /usr/sbin/httpd -DFOREGROUND
               ├─738589 /usr/sbin/httpd -DFOREGROUND
               ├─738590 /usr/sbin/httpd -DFOREGROUND
               ├─738591 /usr/sbin/httpd -DFOREGROUND
               └─738592 /usr/sbin/httpd -DFOREGROUND

    ~ 略 ~
    ```
    
3. 設定防火牆讓其它 IP 可以連入。

    檢查 80/TCP 被 httpd 所使用
    
    ```
    root# ss -ntulp | grep :80
    tcp   LISTEN 0      128                *:80              *:*    users:(("httpd",pid=738592,fd=4),("httpd",pid=738591,fd=4),("httpd",pid=738590,fd=4),("httpd",pid=738583,fd=4))
    ```
    
    設定其它 IP 可使用 80/TCP 連入，並且啟用該防火牆規則。
    
    ```
    root# firewall-cmd --permanent --add-service=http
    root# firewall-cmd --reload
    ```
    
    檢查防火牆設定是否包含了 http 服務。
    
    ```
    root# firewall-cmd --list-all | grep http
     services: cockpit dhcpv6-client http ssh
    ```
    
以上完成後，在整個伺服器端就大致完成初步設定，我們可以使用用戶端進行測試，如果有預設畫面代表服務已啟動。

**@Server1**

```
root# echo 172.16.X.32 server2 >> /etc/hosts
```

* 使用 `curl` 檢視網頁

    ```
    root# curl http://172.16.X.32/
    ```

#### 網站首頁

`httpd` 服務預設會讀取 `/var/www/html/` 裡的檔案提供服務，使用者打入網址後出現的第一個畫面叫做首頁，透過修改首頁檔案我們可以讓使用者看到伺服器端設定的畫面。

以流程中，會讓用戶端看到首頁為 `Hello ServerX` 的文字：

@Server2

切換到預設目錄並查看有無首頁檔。

```
root# cd /var/www/html/

root# ls -lh index.html
ls: cannot access 'index.html': No such file or directory
```

設定首頁檔內容並確認檔案存在。

```
root# echo "Hello ServerX" > index.html
root# ls -lh index.html
-rw-r--r--. 1 root root 14 Nov 12 21:55 index.html
```

完成後，我們可以在用戶端確認：

**@Server1**

* 使用 `curl` 檢視網頁

    ```
    root# curl http://172.16.X.32/
    ```
    
    > ![image](https://hackmd.io/_uploads/HJVTglJRGl.png)


### 提供多站台服務

在 2022 年，公開的 Web 站台約為 1,980,000,000 個，還不包含其它私有或不允許爬蟲擷取的數字。

如果每一個網站都要提供一台主機進行服務，那麼這將會消耗很多的成本，此時我們可以使用虛擬站台做為簡單的解決方案，讓管理者在同一台主機中提供多個站台服務。

因為現行的硬體技術快速成長，在很多情況下硬體所展現的效能已經遠超出平常會使用的用量，換句話說也代表有很多的硬體資源被閒置著沒有使用到。
    
使用 Apache 的 Virtual Host 功能可以讓管理者在同一個硬體環境上服務多個網站，讓不同網站使用同一硬體資源，這樣可以較充份的使用現有資源而減少浪費的情況。`httpd` 提供的 VirtualHost 功能不需要每一個網站設定獨立的 IP，您可以把多個網站綁在同一個 IP 上，這種模式稱之為 `Name Based Virtual Hosting`。
    
在預設的情況下安裝好 `httpd` 套件後就已經支援虛擬站台（以下稱為 `VirtualHost`）的功能，主要的問題是在於如何編寫虛擬站台的設定檔案，所幸在安裝 `httpd` 套件時會同時把參考文件一同安裝到系統中，管理者可以複製這些範例檔案來參考，並修改必要的參數就可以了。
    
使用 `httpd` 套件內附的參考文件來使用，並放置到 `httpd` 的設定檔位置：
    
```
root# cd /etc/httpd/conf.d
root# cp /usr/share/doc/httpd-core/httpd-vhosts.conf www.my-example.com.conf
```

> 此為示範流程
    
我們把一個網站獨立為一個設定檔案，附檔名設定為 .conf 結尾，這樣可以避免同一檔案有過多的牽連，如此在除錯時也更加容易。
    
複製好的檔案內容如下所示：
    
```
root# cat www.my-example.com.conf
~~ 以上略 ~~
<VirtualHost *:@@Port@@>
    ServerAdmin webmaster@dummy-host.example.com
    DocumentRoot "@@ServerRoot@@/docs/dummy-host.example.com"
    ServerName dummy-host.example.com
    ServerAlias www.dummy-host.example.com
    ErrorLog "/var/log/httpd/dummy-host.example.com-error_log"
    CustomLog "/var/log/httpd/dummy-host.example.com-access_log" common
</VirtualHost>
~~ 以下略 ~~
```

> 此為示範流程
    
系統提供的範例檔中會有兩個 VirutalHost 區段，您可以只保留一個並刪除其它無用的註解或設定。
    
最後，再修改必要的參數讓 VirtualHost 生效：
    

| 參數 | 說明 |
| -------- | -------- |
| @@Port@@     | 該站台要在哪個網路連接埠提供服務     |
| DocumentRoot     | 站台主要的網站檔案在主機中的哪一個目錄     |
| ServerAdmin     | 站台的管理者電子郵件     |
| ServerName     | 站台的完整名稱（FQDN）     |
| ServerAlias     | 站台的別名，通常可以乎略，如不需要可以刪除此條設定     |
| ErrorLog     | 網頁存取時若發生錯誤，這些錯誤記錄要存放的位置     |
| CustomLog     | 網頁存取時記錄要存放的位置     |

現在我們已經瞭解了要設定 `VirtualHost` 必要的檔案與設定檔參數後，就可以開始實做出第一個虛擬站台。

#### 設定虛擬站台

**@Server2**

在 Server2 中，建立一個名為 `web1.domainX.linux.class` 的站台，首頁顯示為 `Hello web1`。

其主要流程如下：

1. 複製範例檔案成為設定檔。

    ```
    root# cd /etc/httpd/conf.d/
    
    root# cp /usr/share/doc/httpd-core/httpd-vhosts.conf web1.domainX.linux.class.conf
    ```
    
2. 修改 `web1.domainX.linux.class.conf`。

    ```
    <VirtualHost *:80>
        ServerAdmin webmaster@web1.domainX.linux.class
        DocumentRoot "/var/www/html/web1.domainX.linux.class"
        ServerName web1.domainX.linux.class
        ErrorLog "/var/log/httpd/web1.domainX.linux.class-error_log"
        CustomLog "/var/log/httpd/web1.domainX.linux.class-access_log" common
    </VirtualHost>
    ```

3. 因為 `DocumentRoot` 參數位置為 `"/var/www/html/web1.domainX.linux.class"`，這個位置有可能不存在，所以必須手動新增該目錄。

    ```
    root# mkdir -p /var/www/html/web1.domainX.linux.class/
    ```

4. 設定首頁內容。

    ```
    root# cd /var/www/html/web1.domainX.linux.class/
    root# echo "Hello web1" > index.html
    ```

5. 重新啟動 `httpd` 服務讓設定生效：

    ```
    root# systemctl restart httpd
    ```

以上設定完成後，就可以在用戶端進行測試作業。

#### 用戶端測試

**@Server1**

相關操作流程如下：

```
root# echo 172.16.X.32 web1.domainX.linux.class >> /etc/hosts
```

1. 測試 `web1.domainX.linux.class` 是否設定。

    ```
    root$ ping web1.domainX.linux.class
    ```
    
3. 開啟 Firefox，連入 `http://web1.domainX.linux.class`。

4. 也可以使用 `curl` 工具，連入網址。

    ```
    root# curl http://web1.domainX.linux.class
    ```
    
### 練習

* 在 **Server2** 中，設定一站台，相關資訊如下：

    * ServerName：`web2.domainX.linux.class`
    * 目錄位置：`/var/www/html/web2.domainX.linux.class`
    * 首頁文字：`Hello web2`

* 在 **Server1** 中可以正確瀏覽 `http://web2.domainX.linux.class/`。

#### Solution

@Server2

複製 `web1.domainX.linux.class.conf` 設定檔為 `web2.domainX.linux.class.conf`

```
root# cd /etc/httpd/conf.d/

root# cp web1.domainX.linux.class.conf web2.domainX.linux.class.conf
```

取代 `web1` 字串為 `web2`。

```
root# sed -i -e 's/web1/web2/g' web2.domainX.linux.class.conf

root# cat web2.domainX.linux.class.conf
```

建立站台根目錄。

```
root# mkdir /var/www/html/web2.domainX.linux.class
root# cd /var/www/html/web2.domainX.linux.class
```

產生首頁檔案。

```
root# echo Hello web2 > index.html
```

重新啟動 `httpd`。
```
root# systemctl restart httpd
```

在 Server1 中驗證。

@Server1

```
root# echo 172.16.X.32 web2.domainX.linux.class >> /etc/hosts
```

```
root# curl http://web2.domainX.linux.class
```

![](https://i.imgur.com/B3w1fet.png)

Firefox: http://web2.domainX.linux.class

![](https://i.imgur.com/ZZB2WPB.png)

---

## Apache + PHP

### 目標

* 瞭解 PHP 伺服器端語言支援。
* 透過 PHP-FPM 提供 PHP 支援功能。
* 能夠瞭解 PHP 較多使用的模組與相關套件。

> [!info]
> 本範例在 `Server1`、`Server2` 中實作

### PHP 功能支援概述

PHP 是目前世界上最流行的伺服器端網頁開發語言之一，Apache 在很久之前就可以和 PHP 緊密的整合，也是知名 LAMP（Linux + Apache + MySQL + PHP）組合的成員之一。

Apache 在 Enterprise Linux 裡原本使用 `mod_php.so` 載入 PHP 模組，在 `httpd` 服務啟動時直接帶起的方式，已經改由 **PHP-FPM** 的方法來提供 PHP（提供的 PHP 版本為 7.2 版本）支援。

在 Enterprise Linux 8 中，內建提供的常用模組套件如下：


| 模組名 | 模組功能 |
| -------- | -------- |
| php-gd     | PHP 影像處理模組     |
| php-mbstring     | PHP 多位元字串處理模組，多用來處理 UTF-8 字元     |
| php-pdo     | PHP 連接資料庫通用介面，可用來連接不同的資料庫     |
| php-soap     | 提供 PHP 連接 SOAP 服務功能     |
| php-xml     | 提供 PHP 處理 XML 功能     |
| php-json     | 提供 PHP 處理 JSON 功能     |
| php-snmp     | 提供 PHP 存取 SNMP 資訊功能     |

### PHP FastCGI 整合

傳統上，PHP 使用模組的方式和 Apache 進行整合，當 Apache 服務啟動後其 PHP 的功能也隨之運作。但這會有一些延伸性問題：

* `httpd` 一旦起動後，若模組加載越多就會用到更多的系統資源，比方記憶體的使用量。
* 若使用了 VirtualHost 進行多網站管理，某些不需要 PHP 的網站也會被加載 PHP 功能。
* 模組啟動後，通常對整個服務都會有影響，如果只想在某些特定的目錄才能執行 PHP，這樣就無法設定限制。
* 針對服務擴展能力來說，若要增加 PHP 服務量，那麼就得連同 Apache 一併設定，無法單獨把 PHP 功能獨立擴展。

使用 PHP-FPM 可以解決上述的問題，讓 Web 服務配置更有彈性，這也是目前整合的趨勢之一。PHP-FPM 為一種 FastCGI，會以一個名為 `php-fpm` 的系統服務進行運作，安裝完成後如同 `httpd` 一樣以系統服務的方式啟用它。

因為 `php-fpm` 使用服務的方式進行處理，所以除了與 `httpd` 之外，也可以使用其它網頁伺服器如 `nginx` 等服務進行整合，在 Enterprise Linux 中有關和 PHP 模組相關的設定也都是由 `php-fpm` 來控制與應用，這樣就可以達成功能各司其職的目標。

### PHP 功能安裝

**@Server2**

使用下列安裝流程，就可以讓原本的 Web 功能增加 PHP 支援。

操作流程如下：

1. 安裝 PHP 相關基本套件。

    安裝套件

    ```
    root# dnf install -y php
    ```
    
    查看套件安裝
    
    ```
    root# dnf list php php-fpm
    Last metadata expiration check: 3:26:55 ago on Sat 12 Nov 2022 06:58:50 PM CST.
    Installed Packages
    php.x86_64        7.2.24-1.module+el8.4.0+413+c9202dda    @appstream
    php-fpm.x86_64    7.2.24-1.module+el8.4.0+413+c9202dda    @appstream
    ```
    
2. 首次安裝，需要重新啟動 `httpd` 套用相關設定檔案。

    重新啟動 `httpd` 服務

    ```
    root# systemctl restart httpd
    ```
    
    查看 `php-fpm` 服務
    
    ```
    root# systemctl status php-fpm
    ● php-fpm.service - The PHP FastCGI Process Manager
       Loaded: loaded (/usr/lib/systemd/system/php-fpm.service; disabled; vendor preset: disabled)
       Active: active (running) since Sat 2022-11-12 22:20:24 CST; 3s ago
     Main PID: 739542 (php-fpm)
       Status: "Ready to handle connections"
        Tasks: 6 (limit: 23672)
       Memory: 8.9M
       CGroup: /system.slice/php-fpm.service
               ├─739542 php-fpm: master process (/etc/php-fpm.conf)
               ├─739543 php-fpm: pool www
               ├─739544 php-fpm: pool www
               ├─739545 php-fpm: pool www
               ├─739546 php-fpm: pool www
               └─739547 php-fpm: pool www
    
    ~ 略 ~
    ```
    
    > PHP-FPM 會在 `httpd` 啟動時被啟動。

3. 在 `web1.domainX.linux.class` 中，新增 PHP 測試程式

    新增 phpinfo 測試程式，供之後驗證 PHP 使用
    
    ```
    root# cd /var/www/html/web1.domainX.linux.class/
    ```
    
    輸入測試程式
    
    ```
    root# echo '<?php phpinfo(); ?>' > phpinfo.php
    ```
    
### 用戶端測試

**@Server1**

在 Server1 裡，開啟 Firefox後輸入 `http://web1.domainX.linux.class/phpinfo.php` 查看 PHP 資訊。

* Firefox: http://web1.domainX.linux.class/phpinfo.php

> ![image](https://hackmd.io/_uploads/BJ_Z3d8bZg.png)


### 練習

* 在 **Server2** 的 `web2.domainX.linux.class` 站台上，建立一 PHP 檔案（檔名 `jsontest.php`），內容如下：

    ```php
    <?php
    ini_set('display_errors', 1);
    ini_set('display_startup_errors', 1);
    error_reporting(E_ALL);

    $j = array(1, 2, 3, 4);

    echo json_encode($j, true);
    ?>
    ```
    
    以上內容會使 PHP 將陣列 Array() 轉為 JSON 物件，並輸出到前端網頁，結果參考如下：
    
    ![](https://i.imgur.com/r4Jzsw2.png)
    
    請將上述說明與需求，於 **Desktop** 上驗證，在 `curl` 或 Firefox 中存取 `http://web2.domainX.linux.class/jsontest.php` 可以得到上述參考結果。

> [!info]
> 在 Rocky Linux 9 版本中應已支援 json 操作方式, 無需額外安裝.

#### Solution

@Server2

```
root# vi /var/www/html/web2.domainX.linux.class/jsontest.php
```

```
<?php
ini_set('display_errors', 1);
ini_set('display_startup_errors', 1);
error_reporting(E_ALL);

$j = array(1, 2, 3, 4);

echo json_encode($j, true);
?>
```

```
root# dnf install -y php-json

root# systemctl restart httpd
```

@Server1

```
root# curl http://web2.domainX.linux.class/jsontest.php
```
