---
tags: [Linux, 伺服器架設, ShellScript, Bash]
source: https://hackmd.io/@ntub-class/B12EXeiufx
date: 2026-12-21
---

# Shell Script 入門與流程控制

> [!abstract] 這份筆記在講什麼
> 整理 2026-12-21 Shell Script 課程內容：腳本宣告、變數、狀態碼、條件判斷與迴圈流程控制，以及 99 乘法表練習。
>
> 回到總目錄：[[伺服器架設與規劃]]。

原始頁面：[Shell Script 入門](https://hackmd.io/@ntub-class/B12EXeiufx/%2F8nSJFskKSu2qbUw327k3ZA)、[程式流程](https://hackmd.io/@ntub-class/B12EXeiufx/%2FJQrdHByWT4q8BYMP9wQR-g)、[99 乘法表](https://hackmd.io/@ntub-class/B12EXeiufx/%2FMdSQIVWpQ8azKsBiNuhHwA)

---

## Shell Script 入門

* Script 宣告

    ```
    #!/bin/bash
    ```
    
* 變數使用

    下列方式合法

    ```
    a
    B
    
    _a
    _B
    
    a1
    B333_5
    ```
    
    下列方式不合法
    
    ```
    123
    567A
    ```
    
* 取得上一程式執行結果狀態碼

    ```
    student$ ls -l /etc/passwd &> /dev/null
    
    student$ echo $?
    ```
    
    ```
    student$ ls -l /etc/passwd1 &> /dev/null
    
    student$ echo $?
    ```

* 取得自己的 PID

    ```
    echo $$
    ```
    
* 把輸出結果存到變數，並使用之

    ```
    student$ date
    student$ mydate=$(date)

    student$ echo ${mydate}
    ```
    
* 算式

    * Bash 只能處理整數計算。
    * 使用 2 個小刮號進行計算 `((1＋1))`。

---

## 程式流程

### if.sh (整數)

```
#!/bin/bash

x=1

if [ ${x} -eq 1 ]; then
    echo "hello"
else
    echo "World"
fi
```

```
student$ chmod +x if.sh
```

> 修改 `x` 查看變化


### if-string.sh (String)

```
#!/bin/bash

x=c
if [ "${x}" == "a" ]; then
    echo "hello string: a"
elif [ "${x}" == "b" ]; then
    echo "hello string: b"
else
    echo "World string"
fi
```

```
student$ chmod +x if-string.sh
```

> 修改 `x` 查看變化


> https://tldp.org/LDP/Bash-Beginners-Guide/html/sect_07_01.html
> https://tldp.org/LDP/abs/html/comparison-ops.html

### for

* for

    ```
    for d in 1 2 3 4
    do
        echo ${d}
    done
    ```

* for + if

    ```
    for d in 1 2 3 4 5
    do
        if [ ${d} -eq 3 ]; then
            continue
        elif [ ${d} -eq 4 ]; then
            break
        else
            echo ${d}
        fi
    done

    ```
    
### while

* while

    ```
    c=1
    while [ ${c} -lt 10 ]
    do
        echo ${c}
        
        ((c++))
    done
    ```
    
* while-infinite
    
    ```
    c=1
    while true
    do
        echo ${c}
        ((c++))
        
        if [ ${c} -gt 10 ]; then
            break
        fi
    done
    ```
    
### case

* case
    ```
    c="a b"
    case ${c} in
        1)
            echo "Hello 1"
        ;;
        2)
            echo "Hello 2"
        ;;
        3)
            echo "Hello 3"
        ;;
        "a b")
            echo "Hello a, b"
        ;;
        *)
            echo "Not match"
        ;;
    esac
    ```
    
### function

* case + function

    ```
    say () {
        words="${1}"
        
        echo "Hello ${words}"
    }
    
    c="a b"
    case ${c} in
        1)
            say "1"
        ;;
        2)
            say "2"
        ;;
        3)
            say "3"
        ;;
        "a b")
            say "a b"
        ;;
        *)
            echo "Not match"
        ;;
    esac
    ```

---

## 99 乘法表

for

```bash
#!/bin/bash


for ((i=1; i<=9; i++)); do
    for ((j=1; j<=9; j++)); do
        calc=$((i * j))
        echo "${i} x ${j} = ${calc}"
    done

    echo
done
```

> ![image](https://hackmd.io/_uploads/H1AP58UW7g.png)

while

```bash
#!/bin/bash

i=1
while [ ${i} -le 9 ]; do

    j=1
    while [ ${j} -le 9 ]; do

        calc=$(( i * j ))
        echo "${i} x ${j} = ${calc}"

        (( j++ ))

    done

    echo
    (( i++ ))
done
```

> ![image](https://hackmd.io/_uploads/SyNojLIZml.png)

### 被乘數為奇數

```bash
#!/bin/bash


for ((i=1; i<=9; i++)); do

    x=$(( i % 2))
    [ ${x} -eq 0 ] && continue

    for ((j=1; j<=9; j++)); do
        calc=$((i * j))
        echo "${i} x ${j} = ${calc}"
    done

    echo
done
```

> `%` 為取餘數

> ![image](https://hackmd.io/_uploads/SkAVkv8WQe.png)
