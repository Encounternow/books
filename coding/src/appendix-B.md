# 附錄 B　語法速查

忘記怎麼寫的時候來這裡查。每一項後面的數字是它出現的章。

## 輸出和輸入（第 2、3 章）

```python
print("你好")                 # 印出文字
print("答案是", 42)           # 印出好幾樣，中間自動加空格
name = "小安"
print(f"你好，{name}")        # f-string：把變數放進句子
print(f"{3.14159:.2f}")       # 小數留 2 位
```

讀取使用者打的字：

```text
name = input("你的名字？")          # 讀進一行文字（一定是字串）
age = int(input("你的年齡？"))      # 讀進來之後轉成整數
height = float(input("身高？"))     # 轉成有小數的數
```

## 變數和運算（第 2、3 章）

```python
x = 5            # 把 5 放進 x
x = x + 1        # x 加 1
x += 1           # 同上的縮寫
a, b = 1, 2      # 一次指定兩個
a, b = b, a      # 交換
```

| 運算 | 意思 | 例子 | 結果 |
|---|---|---|---|
| `+` `-` `*` | 加、減、乘 | `7 * 2` | 14 |
| `/` | 除（結果是浮點數） | `7 / 2` | 3.5 |
| `//` | 整除 | `7 // 2` | 3 |
| `%` | 餘數 | `7 % 2` | 1 |
| `**` | 次方 | `7 ** 2` | 49 |

## 型別和轉換（第 3 章）

| 型別 | 例子 | 轉換 |
|---|---|---|
| 整數 `int` | `42` | `int("42")`、`int(3.9)` 得 3 |
| 浮點數 `float` | `3.14` | `float("3.14")` |
| 字串 `str` | `"你好"` | `str(42)` |
| 布林 `bool` | `True`、`False` | |

`type(x)` 查型別；`round(x, 2)` 四捨五入到小數第 2 位。

## 比較和邏輯（第 4 章）

| 寫法 | 意思 |
|---|---|
| `==` `!=` | 等於、不等於 |
| `>` `<` `>=` `<=` | 大於、小於、大於等於、小於等於 |
| `A and B` | 兩個都成立 |
| `A or B` | 至少一個成立 |
| `not A` | 相反 |
| `10 < x < 20` | x 在 10 和 20 之間 |
| `x in 清單` | x 在清單裡 |

## 判斷（第 4 章）

```python
score = 75
if score >= 90:
    print("優")
elif score >= 60:
    print("及格")
else:
    print("再加油")
```

## 迴圈（第 5 章）

```python
for i in range(5):          # 0 1 2 3 4
    print(i)

for i in range(1, 6):       # 1 2 3 4 5
    print(i)

for i in range(0, 10, 2):   # 0 2 4 6 8
    print(i)

n = 3
while n > 0:                # 條件成立就繼續
    print(n)
    n -= 1
```

`break` 離開迴圈；`continue` 跳過這一圈、進行下一圈。

## 函式（第 6 章）

```python
def area(w, h):        # 定義
    return w * h       # 回傳

print(area(4, 6))      # 呼叫
```

## 清單（第 7 章）

```python
a = [85, 92, 78]
print(a[0], a[-1])     # 第一項、最後一項
print(len(a))          # 有幾項
a[1] = 90              # 修改
a.append(60)           # 加到最後
a.insert(0, 100)       # 插到索引 0
last = a.pop()         # 拿掉最後一項並取得它
a.remove(90)           # 拿掉第一個 90
print(a[1:3])          # 切片：索引 1 和 2
print(sum(a), max(a), min(a))
print(sorted(a))       # 排好的新清單
a.sort()               # 直接排好
for x in a:            # 走過每一項
    print(x)
```

| 寫法 | 做什麼 |
|---|---|
| `a.count(x)` | x 出現幾次 |
| `a.index(x)` | x 第一次出現在哪個索引 |
| `a.reverse()` | 倒過來 |
| `b = a[:]` | 複製一份 |
| `a + b` | 兩個清單接起來 |
| `grid[r][c]` | 清單裡的清單：第 r 列第 c 格 |

## 字串（第 3、7、13 章）

```python
s = "Hello"
print(len(s), s[0], s[-1], s[1:3])
print(s + "!", s * 2)
print(s.upper(), s.lower())
print("a,b,c".split(","))
print("-".join(["x", "y"]))
print(ord("A"), chr(66))
```

## 處理錯誤（第 8 章）

```text
try:
    n = int(input("數字："))
except ValueError:
    print("這不是數字")
```

`assert 條件` ：條件不成立就讓程式停下來，用來測試。

## 工具箱（第 9、11、13 章）

```python
import random
print(random.randint(1, 6))          # 1 到 6 的隨機整數
print(random.choice(["剪刀", "石頭", "布"]))   # 隨機挑一項

import time
start = time.time()                  # 現在的時間（秒）
```

## 常用的內建函式

| 函式 | 做什麼 |
|---|---|
| `print()`、`input()` | 輸出、輸入 |
| `int()`、`float()`、`str()` | 轉換型別 |
| `len()` | 長度 |
| `range()` | 產生一串整數 |
| `sum()`、`max()`、`min()` | 總和、最大、最小 |
| `sorted()` | 排序 |
| `abs()`、`round()` | 絕對值、四捨五入 |
| `type()` | 查型別 |
| `list()` | 轉成清單 |
| `help()` | 查說明 |
