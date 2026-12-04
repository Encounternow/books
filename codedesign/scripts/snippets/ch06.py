from dataclasses import dataclass, replace
from functools import reduce

# 一、純函式：同樣的輸入，永遠同樣的輸出，而且不改動外面的東西
counter = 0
def impure_price(price):
    global counter
    counter += 1                      # 偷偷改了外面的狀態
    return price - 5 if counter % 3 == 0 else price     # 每第三位客人折 5 元

def pure_price(price, nth_customer):
    return price - 5 if nth_customer % 3 == 0 else price

print("不純：", [impure_price(90) for _ in range(4)], "← 同樣的輸入，結果不一樣")
print("純的：", [pure_price(90, 3) for _ in range(4)], "← 永遠一樣，好測試")

# 二、不可變：不修改舊資料，產生新的
@dataclass(frozen=True)
class Item:
    name: str
    price: int
    qty: int = 1

rice = Item("雞腿飯", 90)
try:
    rice.price = 0
except Exception as error:
    print("改不動：", type(error).__name__)
big_rice = replace(rice, price=105)
print("舊的還在：", rice, "　新的：", big_rice)

# 三、把函式當成資料：map、filter、reduce
cart = [Item("雞腿飯", 90, 2), Item("紅茶", 25, 3), Item("布丁", 30, 0)]
bought = filter(lambda item: item.qty > 0, cart)
subtotals = map(lambda item: item.price * item.qty, bought)
print("總金額：", reduce(lambda a, b: a + b, subtotals, 0))
print("同一件事的 Python 寫法：", sum(i.price * i.qty for i in cart if i.qty > 0))

# 四、組合：小函式接成一條管線
def pipe(*steps):
    return lambda value: reduce(lambda acc, step: step(acc), steps, value)

member_discount = lambda total: total * 0.9
add_delivery = lambda total: total + 15
round_to_int = round
checkout = pipe(member_discount, add_delivery, round_to_int)
print("255 元經過管線：", checkout(255))

# 五、功能核心、命令外殼：決定要做什麼（純），和真的去做（有副作用）分開
def decide(order_total, balance):                 # 純的：只回傳「該做哪些事」
    if balance < order_total:
        return [("拒絕", "餘額不足")]
    return [("扣款", order_total), ("通知", "訂購成功")]

def run(actions):                                 # 外殼：這裡才真的動手
    for kind, detail in actions:
        print("  執行：", kind, detail)

run(decide(115, 200))
run(decide(115, 50))
