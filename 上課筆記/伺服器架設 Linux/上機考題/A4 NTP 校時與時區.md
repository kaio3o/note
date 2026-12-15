---
tags: [Linux, 上機考, chrony, NTP, 時區]
source: https://hackmd.io/@ntub-class/B12EXeiufx/%2FDq4kQ5HKRNOKSTaKh1GSMA
---
# A4 NTP 校時與時區

> [!abstract] 成果
> chrony **只**向題目指定的 NTP 主機校時（其它來源全取消），時區為 `Asia/Taipei`，重開機後仍有效。
> 上一層：[[上機考題總覽]]｜觀念：[[07 時間與系統排程]]

## 題目長相

- 練習 1（server-2）：來源 `watch.stdtime.gov.tw`、`clock.stdtime.gov.tw`，**取消其它同步來源**。
- 練習 2（兩台都做）：來源 `time.stdtime.gov.tw`。題目還附了 SOP：刪/註解 `pool` → 新增 `server ... iburst` → 重啟 → 檢查。

## 需要替換的值

| 寫法 | 意思 |
|---|---|
| `<NTP1>`、`<NTP2>` | 題目指定的校時主機 |
| `<TZ>` | 時區，幾乎都是 `Asia/Taipei` |

## 步驟

### 1. 確認 chrony 有裝、有開機啟動

```bash
dnf install -y chrony
systemctl enable --now chronyd
```

- **作用**：`enable --now` = 設定開機啟動 + 立即啟動。

### 2. 備份並編輯設定檔

```bash
cp -a /etc/chrony.conf /etc/chrony.conf_backup
vi /etc/chrony.conf
```

改成這樣（只動這幾行）：

```conf
#pool 2.rocky.pool.ntp.org iburst      ← 原本的 pool 註解掉
server <NTP1> iburst
server <NTP2> iburst                   ← 只有一個來源就只寫一行
#sourcedir /run/chrony-dhcp            ← 有這行也註解（DHCP 會偷塞來源）
```

- **作用**：
  - `pool` = 一組公用主機（就是「其它的同步來源」），必須取消。
  - `server 主機 iburst` = 指定單一來源；`iburst` 開始時連發封包，加快第一次同步。
  - `sourcedir /run/chrony-dhcp`：Rocky 9 會從 DHCP 拿 NTP 來源，不註解可能多出不明來源。
- 快速做法（等效）：
  ```bash
  sed -i -e 's/^pool/#pool/' -e 's/^sourcedir/#sourcedir/' /etc/chrony.conf
  echo "server <NTP1> iburst" >> /etc/chrony.conf
  echo "server <NTP2> iburst" >> /etc/chrony.conf
  ```

### 3. 重啟並檢查來源

```bash
systemctl restart chronyd
grep -E '^(server|pool|sourcedir)' /etc/chrony.conf
chronyc sources
```

- **結果**：`grep` 只剩你的 `server` 行；`chronyc sources` 只列出指定主機，例
  ```
  MS Name/IP address         Stratum Poll Reach LastRx Last sample
  ^* watch.stdtime.gov.tw          1   6    17    10   +120us[...]
  ^+ clock.stdtime.gov.tw          1   6    17    11   -80us[...]
  ```
  `^*` = 目前採用的來源，`^+` = 可用的備援。剛重啟時可能是 `^?`，等 10～30 秒再看。

### 4. 設定時區

```bash
timedatectl set-timezone <TZ>
timedatectl
```

- **作用**：改 `/etc/localtime` 連結，永久有效。
- **結果**：`Time zone: Asia/Taipei (CST, +0800)`、`NTP service: active`、（同步後）`System clock synchronized: yes`。

## 驗收

```bash
chronyc sources          # 只有指定來源
timedatectl | grep -E 'Time zone|NTP service'
systemctl is-enabled chronyd    # enabled
```

## 常見錯誤

| 症狀 | 原因 / 解法 |
|---|---|
| 來源顯示 `^?` 一直不變 | VM 連不到外網（NAT 網卡沒通）或 DNS 解析不到名稱 → `ping time.stdtime.gov.tw` |
| `chronyc sources` 還有其它主機 | `pool` 或 `sourcedir` 沒註解；或忘記 `restart` |
| 時區打錯 | `timedatectl list-timezones | grep Taipei` 查正確拼法 |
