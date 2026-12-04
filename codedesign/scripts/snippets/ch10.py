# 一、策略：把「會變的演算法」抽出來，執行時再決定用哪一個
def no_discount(total):      return total
def member_discount(total):  return round(total * 0.9)
def over_200_minus_20(total): return total - 20 if total >= 200 else total

def checkout(total, strategy):
    return strategy(total)

for name, strategy in [("一般", no_discount), ("會員", member_discount), ("滿額", over_200_minus_20)]:
    print(f"{name}：230 元 → {checkout(230, strategy)} 元")

# 二、觀察者：事情發生時，通知所有登記過的人，發布的人不必認識他們
class EventBus:
    def __init__(self): self.handlers = {}
    def subscribe(self, event, handler):
        self.handlers.setdefault(event, []).append(handler)
    def publish(self, event, data):
        return [handler(data) for handler in self.handlers.get(event, [])]

bus = EventBus()
bus.subscribe("訂單成立", lambda o: f"廚房：準備 {o['meal']}")
bus.subscribe("訂單成立", lambda o: f"通知：告訴 {o['who']} 訂購成功")
bus.subscribe("訂單成立", lambda o: f"統計：{o['meal']} 銷量加一")
for line in bus.publish("訂單成立", {"who": "小華", "meal": "雞腿飯"}):
    print(line)

# 三、狀態：把「現在是什麼狀態、能做什麼」寫成一張表
TRANSITIONS = {
    ("草稿", "付款"): "已付款",
    ("草稿", "取消"): "已取消",
    ("已付款", "出餐"): "已送達",
    ("已付款", "取消"): "已取消",
}
def step(state, action):
    if (state, action) not in TRANSITIONS:
        raise ValueError(f"「{state}」的訂單不能「{action}」")
    return TRANSITIONS[(state, action)]

state = "草稿"
for action in ["付款", "出餐"]:
    state = step(state, action)
print("走完流程：", state)
try:
    step(state, "取消")
except ValueError as error:
    print("擋下：", error)

# 四、命令：把「一個動作」變成物件，就能記錄、排隊、復原
class AddItem:
    def __init__(self, cart, item): self.cart, self.item = cart, item
    def do(self):   self.cart.append(self.item)
    def undo(self): self.cart.remove(self.item)

cart, history = [], []
for item in ["雞腿飯", "紅茶", "布丁"]:
    command = AddItem(cart, item)
    command.do()
    history.append(command)
print("購物車：", cart)
history.pop().undo()
history.pop().undo()
print("復原兩步：", cart)
