---
tags: [Linux, 上機考, find, grep, 正規表示式]
source: https://hackmd.io/@ntub-class/B12EXeiufx/%2FzVDsu-cSRvm4PqH8avCeuQ
---
# A2 找出指定檔案（UUID）

> [!abstract] 成果
> 在 `/etc/` 找出「**檔名是 UUID 格式、副檔名指定**，而且**所在目錄也是 UUID 格式**」的檔案，複製到指定位置並改名。
> 上一層：[[上機考題總覽]]｜觀念：[[02 檔案與目錄操作]]（find / grep / 正規表示式）

## 題目長相

- 練習 1（server-2）：副檔名 `.exam` → 複製成 `/tmp/exam_file.txt`
- 練習 2（Server2）：副檔名 `.txt` → 複製成 `/tmp/file`

## 先搞懂 UUID 長相

`8-4-4-4-12` 個十六進位字元，例：`542a5102-6747-41b2-b56c-e0511b6f8169`
正規表示式：`[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}`

## 需要替換的值

| 寫法 | 意思 | 範例 |
|---|---|---|
| `<EXT>` | 題目指定副檔名（不含點） | `exam`、`txt` |
| `<DEST>` | 目的檔 | `/tmp/exam_file.txt`、`/tmp/file` |

## 步驟

### 1. 精準搜尋（一行解）

```bash
U='[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}'
find /etc -type f -regextype posix-extended -iregex ".*/$U/$U\.<EXT>"
```

- **作用**：
  - `U=...` 先把 UUID 樣式存成變數，免得打兩次。
  - `-type f` 只找檔案；`-regextype posix-extended` 讓 `{8}` 這種寫法有效。
  - `-iregex` 比對**完整路徑**且不分大小寫：`.*/目錄UUID/檔名UUID.副檔名`。
- **結果**：印出唯一一個路徑，例如
  `/etc/xxx/3f2b...-.../9c1d...-....exam`
- 找不到時退一步，先列出所有該副檔名再用眼睛挑：
  ```bash
  find /etc -type f -name '*.<EXT>' 2>/dev/null
  ```
  題目通常會放**很多假檔案**（檔名是 UUID 但目錄不是、或目錄是 UUID 但檔名不是），所以一定要兩層都對。

### 2. 複製並改名

```bash
cp "<找到的完整路徑>" <DEST>
```

- **作用**：複製（不是 `mv`！題目說「複製到新位置」，原檔要留著）同時改名。
- 也可以直接串起來（確定只找到 1 筆時）：
  ```bash
  find /etc -type f -regextype posix-extended -iregex ".*/$U/$U\.<EXT>" -exec cp {} <DEST> \;
  ```

### 3. 驗證

```bash
ls -l <DEST>
diff "<找到的完整路徑>" <DEST> && echo SAME
```

- **預期**：檔案存在、`diff` 無輸出並印 `SAME`（內容一致），原檔仍存在。

## 常見錯誤

| 症狀 | 原因 |
|---|---|
| `find` 什麼都沒印 | 少了 `-regextype posix-extended`（預設語法不認 `{8}`）；或副檔名打錯 |
| 找到好幾個 | 規則沒包含目錄那層 → 用上面的 `.*/$U/$U\.ext` |
| 評分說找不到檔案 | 用了 `mv`（原檔不見）或目的檔名多打副檔名 |
| `Permission denied` 一大堆 | 沒用 root；或加 `2>/dev/null` 隱藏 |

## 延伸：找「內容」含 UUID 的檔案（課堂練習）

```bash
find /etc -type f | xargs grep -lE "$U" 2>/dev/null
```

- `grep -l` 只列出檔名；`-E` 延伸正規表示式。
