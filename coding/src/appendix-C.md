# 附錄 C　錯誤訊息對照

看到紅字的時候，照這個順序讀：

1. **看最後一行**：冒號前面是錯誤的名字，後面是原因。
2. **往上找 `line` 後面的數字**：那是出問題的行號。
3. **到下面的表找這個錯誤的名字**。
4. 如果那一行看起來沒錯，**看它的上一行**。

錯誤訊息的英文會因為 Python 的版本有一點不同，但錯誤的名字是一樣的。

## SyntaxError　語法錯誤

程式還沒開始執行就被擋下來。

| 訊息裡的關鍵字 | 意思 | 常見原因 |
|---|---|---|
| `'(' was never closed` | 左括號沒有關 | 少了 `)`；也可能是上一行少的 |
| `unterminated string literal` | 字串沒有結束 | 少了一個引號，或頭尾的引號不同種 |
| `expected ':'` | 這裡應該有冒號 | `if`、`else`、`for`、`while`、`def` 那一行的最後少了 `:` |
| `invalid syntax` | 寫法不對 | 打錯字、多了或少了符號；看箭頭指的位置 |
| `Maybe you meant '==' …` | 你是不是要用 `==` | 在 `if` 裡把 `==` 寫成 `=` |
| `invalid character` | 有不認得的字元 | 用了全形的括號、引號、冒號或逗號 |

## IndentationError　縮排錯誤

| 訊息裡的關鍵字 | 意思 | 常見原因 |
|---|---|---|
| `expected an indented block` | 這裡應該要縮排 | 冒號的下一行沒有往右縮 |
| `unexpected indent` | 不該縮排的地方縮排了 | 行首多了空格 |
| `unindent does not match` | 退回來的位置對不上 | 同一個區塊裡各行縮排的格數不一樣 |

## NameError　名字錯誤

`name '…' is not defined`：沒有這個名字。

- 變數或函式的名字打錯了（大小寫也算）。
- 還沒建立就先拿來用。
- 字串忘了加引號，例如 `print(你好)`。
- 用了函式裡面的區域變數。
- 忘了 `import`（例如直接用 `random.randint`）。

## TypeError　型別錯誤

| 訊息裡的關鍵字 | 意思 | 常見原因 |
|---|---|---|
| `can only concatenate str (not "int") to str` | 字串只能接字串 | `"分數：" + 90`；改用 f-string 或 `str(90)` |
| `unsupported operand type(s)` | 這兩種型別不能做這個運算 | 忘了把 `input()` 的結果轉成數字 |
| `'NoneType'` | 用到了 `None` | 函式忘了 `return`；或寫了 `a = a.sort()` |
| `missing 1 required positional argument` | 少給了一個引數 | 呼叫函式時括號裡的東西不夠 |
| `takes 1 positional argument but 2 were given` | 多給了引數 | 呼叫函式時括號裡的東西太多 |
| `'int' object is not callable` | 整數不能被呼叫 | 把內建函式的名字拿去當變數了（例如 `sum = 0` 之後又用 `sum(...)`） |
| `'str' object does not support item assignment` | 字串不能改其中一格 | `s[0] = "A"` |

## ValueError　值的錯誤

`invalid literal for int() with base 10: '…'`：這段文字不能變成整數。

- 使用者輸入的不是數字。
- 輸入的是 `3.5` 這種有小數點的（要用 `float()`）。
- 輸入的前後有多餘的字。

用第 8 章的 `try`／`except ValueError` 處理。

## IndexError　索引錯誤

`list index out of range`：索引超出範圍。

- 多數了一格：有 n 項的清單，最後一格是 `[n - 1]`。
- 清單是空的，卻去拿 `[0]`。
- 迴圈的 `range` 寫得比清單長。

## ZeroDivisionError　除以零

`division by zero`：除數是 0。

- 算平均的時候清單是空的，或計數器還是 0。
- 先用 `if` 檢查除數是不是 0。

## RecursionError　遞迴錯誤

`maximum recursion depth exceeded`：遞迴太深。

- 遞迴函式沒有終止條件。
- 有終止條件，但參數沒有往它靠近（例如該減 1 卻沒減）。

## AssertionError　斷言錯誤

`assert` 後面的條件不成立。看行號就知道是哪一個測試沒通過。

## 沒有錯誤訊息，但結果不對

這是邏輯錯誤，Python 不會提醒你。常見的原因：

| 症狀 | 先檢查 |
|---|---|
| 兩個數「加起來」變成接在一起（3 ＋ 4 變 34） | `input()` 的結果沒有轉成數字 |
| 算出來的平均、總和不對 | 運算順序少了括號；累加的變數放錯位置 |
| 迴圈少做一次或多做一次 | `range` 的起點和終點；`<` 和 `<=` |
| `if` 該成立卻沒成立 | `=` 和 `==`；`>` 和 `>=`；`elif` 的順序 |
| 某幾行沒有被執行（或不該執行的執行了） | 縮排 |
| 函式的結果是 `None` | 忘了 `return`，或用了 `print` 代替 |
| 程式跑不停 | `while` 的條件永遠成立；遞迴沒有終止 |
| 改了一個清單，另一個也跟著變 | `b = a` 沒有複製，要用 `b = a[:]` |

找不出來的時候，用第 8 章的方法：加 `print` 把中間的值印出來，或者畫追蹤表，找出第一個和預期不同的地方。
