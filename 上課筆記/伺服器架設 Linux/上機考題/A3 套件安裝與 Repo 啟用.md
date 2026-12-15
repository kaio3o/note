---
tags: [Linux, 上機考, dnf, repo]
source: https://hackmd.io/@ntub-class/B12EXeiufx/%2FE4bWmADQTxqRbUb2orKniw
---
# A3 套件安裝與 Repo 啟用

> [!abstract] 成果
> 把被停用的 Repository 重新啟用，並找出「某個指令屬於哪個套件」，**從指定的 Repo** 安裝它。
> 上一層：[[上機考題總覽]]｜觀念：[[10 RPM 與 dnf 套件管理]]｜之後所有服務安裝都靠它：[[B1 Apache Web 與 VirtualHost]]、[[B3 MariaDB 安裝密碼與備份還原]]

## 題目長相（練習 1）

- `mail` 指令不能用 → 補裝提供它的套件，**必須從 `appstream` 安裝**。
- `baseos` 被停用 → 啟用它。

## 需要替換的值

| 寫法 | 意思 | 範例 |
|---|---|---|
| `<REPO_ID>` | 要啟用的 repo ID | `baseos`（`dnf repolist --all` 第一欄） |
| `<FROM_REPO>` | 指定安裝來源 | `appstream` |
| `<CMD>` | 缺少的指令 | `mail` |
| `<PKG>` | 提供該指令的套件 | EL9 是 `s-nail`（EL8 是 `mailx`），以 `dnf provides` 查到的為準 |

## 步驟

### 1. 看 repo 狀態

```bash
dnf repolist --all
```

- **作用**：列出所有 repo 與 enabled / disabled 狀態。
- **結果**：`baseos ... disabled` 就是被停用的那個。

### 2. 啟用 repo（擇一）

**方法 A：config-manager**

```bash
dnf config-manager --set-enabled <REPO_ID>
```

- 需要 `dnf-plugins-core`（Rocky 9 通常已內建）。若顯示 `No such command: config-manager`，用方法 B。

**方法 B：直接改設定檔**

```bash
grep -l '^\[<REPO_ID>\]' /etc/yum.repos.d/*.repo        # 找出 repo 在哪個檔案
vi /etc/yum.repos.d/<該檔案>.repo
```

```ini
[baseos]
...
enabled=1        ← 原本是 0，改成 1
```

- **作用**：`enabled=1` 表示 dnf 會使用這個來源。只改 `[baseos]` 區段內的那一行。

**驗證**

```bash
dnf repolist          # 只列啟用中的，baseos 應出現
```

### 3. 查指令屬於哪個套件

```bash
dnf provides '*/bin/<CMD>'
```

- **作用**：搜尋所有 repo 中「哪個套件含有 `.../bin/mail` 這個檔案」。
- **結果**：類似 `s-nail-14.9.22-6.el9.x86_64 : Environment for sending and receiving mail ... Repo : appstream`。記下套件名與 Repo。

### 4. 從指定 repo 安裝

```bash
dnf install -y --repo <FROM_REPO> <PKG>
```

- **作用**：`--repo` 讓這次安裝**只看** `appstream`，保證來源正確。
- 若因相依套件在別的 repo 而失敗，改用：
  ```bash
  dnf install -y --disablerepo='*' --enablerepo=<FROM_REPO>,<REPO_ID> <PKG>
  ```
  （仍以 appstream 為該套件來源，相依可從 baseos 取得。）

### 5. 驗證

```bash
dnf list installed <PKG>      # 最右欄應是 @appstream
which <CMD>                   # 應印出 /usr/bin/mail
dnf repolist | grep -i <REPO_ID>
```

- **預期**：`@appstream` 表示是從 appstream 裝的；`which` 找得到指令。

## 常見錯誤

| 症狀 | 原因 / 解法 |
|---|---|
| `No match for argument: mailx` | EL9 沒有 mailx，改裝 `dnf provides` 查到的 `s-nail` |
| `Error: Unknown repo: 'appstream'` | repo ID 大小寫或名稱不同 → 以 `dnf repolist --all` 第一欄為準 |
| 裝完 `dnf list installed` 顯示 `@baseos` | 沒加 `--repo`，被其他來源裝走 → `dnf remove` 後重裝 |
