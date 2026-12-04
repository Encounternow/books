# 一、封裝：把資料和「保護資料的規則」放在一起
class Order:
    def __init__(self):
        self._items = []          # 底線開頭：外面不要直接碰
        self._paid = False

    def add(self, name, price):
        if self._paid:
            raise ValueError("已付款的訂單不能再加東西")
        if price <= 0:
            raise ValueError("價格必須大於 0")
        self._items.append((name, price))

    def pay(self):
        if not self._items:
            raise ValueError("空的訂單不能付款")
        self._paid = True

    @property
    def total(self):
        return sum(price for _, price in self._items)

order = Order()
order.add("雞腿飯", 90)
order.add("紅茶", 25)
order.pay()
print("總金額：", order.total)
try:
    order.add("布丁", 30)
except ValueError as error:
    print("被擋下來：", error)

# 二、多型：不同的東西，回應同一個訊息
class CashPayment:
    def pay(self, amount): return f"收現金 {amount} 元"
class CardPayment:
    def pay(self, amount): return f"刷卡 {amount} 元，手續費 {round(amount * 0.02)} 元"
class PointsPayment:
    def pay(self, amount): return f"扣點數 {amount * 10} 點"

def checkout(payment, amount):        # 這個函式不需要知道是哪一種付款
    return payment.pay(amount)

for method in (CashPayment(), CardPayment(), PointsPayment()):
    print(checkout(method, 115))

# 三、組合優於繼承：用「擁有」取代「是一種」
sizes, extras = ["小", "中", "大"], ["加蛋", "加辣", "加飯", "不要蔥"]
print("用繼承，每種組合一個類別：", len(sizes) * 2 ** len(extras), "個類別")

class Meal:
    def __init__(self, name, base_price, size="中", extras=()):
        self.name, self.base_price, self.size, self.extras = name, base_price, size, list(extras)
    def price(self):
        size_fee = {"小": -10, "中": 0, "大": 15}[self.size]
        return self.base_price + size_fee + 10 * self.extras.count("加蛋") + 5 * self.extras.count("加飯")

print("用組合，一個類別就夠：", Meal("雞腿飯", 90, "大", ["加蛋", "加辣"]).price(), "元")
