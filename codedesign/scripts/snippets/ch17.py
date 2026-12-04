from itertools import product

# 一段沒有人敢動的舊程式：沒有測試、沒有文件
def legacy_price(kind, qty, weekday, member):
    p = 0
    if kind == "A":
        p = 90 * qty
        if weekday == 3:
            p = p - 10 * qty
    elif kind == "B":
        p = 85 * qty
        if qty >= 3:
            p = p - 20
    else:
        p = 50 * qty
    if member:
        if p > 200:
            p = p * 0.9
        else:
            p = p - 5
    if p < 0:
        p = 0
    return int(p)

# 第一步：不去猜它「應該」怎樣，先把它「現在」怎樣全部錄下來
inputs = list(product("ABC", range(0, 6), range(1, 8), [False, True]))
golden = {args: legacy_price(*args) for args in inputs}
print("錄下", len(golden), "組輸入和輸出")

# 第二步：重構。每改一小步就和錄下來的結果比對
BASE = {"A": 90, "B": 85}

def subtotal(kind, qty, weekday):
    total = BASE.get(kind, 50) * qty
    if kind == "A" and weekday == 3:
        total -= 10 * qty                 # 星期三雞腿飯每份折 10 元
    if kind == "B" and qty >= 3:
        total -= 20                       # 排骨飯三份以上折 20 元
    return total

def member_adjust(total):
    return total * 0.9 if total > 200 else total - 5

def new_price(kind, qty, weekday, member):
    total = subtotal(kind, qty, weekday)
    if member:
        total = member_adjust(total)
    return int(max(total, 0))

def compare(candidate):
    return [(args, golden[args], candidate(*args)) for args in inputs if candidate(*args) != golden[args]]

print("仔細重構的版本：", len(compare(new_price)), "處不同")

# 一個「看起來更合理」的重構：順手把 > 200 改成 >= 200
def careless_price(kind, qty, weekday, member):
    total = subtotal(kind, qty, weekday)
    if member:
        total = total * 0.9 if total >= 200 else total - 5
    return int(max(total, 0))

diffs = compare(careless_price)
print("順手改了一個符號的版本：", len(diffs), "處不同")
args, old, new = diffs[0]
print(f"   例如輸入 {args}：原本 {old}，現在 {new}")
