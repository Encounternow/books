# 一、工廠：「要建立哪一種」只寫在一個地方
class CashPayment:
    def pay(self, amount): return f"收現金 {amount} 元"
class CardPayment:
    def pay(self, amount): return f"刷卡 {amount} 元"

PAYMENTS = {"cash": CashPayment, "card": CardPayment}

def make_payment(kind):
    if kind not in PAYMENTS:
        raise ValueError(f"不支援的付款方式：{kind}")
    return PAYMENTS[kind]()

print(make_payment("card").pay(115))

# 二、建造者：一步一步組出複雜的物件，最後才檢查是否完整
class MealBuilder:
    def __init__(self, name):
        self.parts = {"name": name, "size": "中", "extras": [], "note": ""}
    def size(self, size):   self.parts["size"] = size; return self
    def extra(self, item):  self.parts["extras"].append(item); return self
    def note(self, text):   self.parts["note"] = text; return self
    def build(self):
        if len(self.parts["extras"]) > 3:
            raise ValueError("加點最多三樣")
        return dict(self.parts)

print(MealBuilder("雞腿飯").size("大").extra("加蛋").note("不要蔥").build())

# 三、單例的麻煩：全域共用的狀態，會讓測試互相干擾
class Settings:
    discount = 1.0                       # 所有人共用同一份

def price(amount):
    return round(amount * Settings.discount)

def test_half_price_day():
    Settings.discount = 0.5              # 改了全域狀態，忘了改回來
    return price(100) == 50

def test_normal_price():
    return price(100) == 100

def run_tests(tests):
    Settings.discount = 1.0
    return [(t.__name__, "通過" if t() else "失敗") for t in tests]

print("順序一：", run_tests([test_normal_price, test_half_price_day]))
print("順序二：", run_tests([test_half_price_day, test_normal_price]))

# 四、依賴注入：需要的東西從外面交進來，不自己去拿
import datetime

def is_open_hidden():                    # 自己去拿現在時間：結果隨執行的時刻改變，沒辦法測
    return 7 <= datetime.datetime.now().hour < 10

def is_open(now_hour):                   # 時間從外面給：想測幾點就測幾點
    return 7 <= now_hour < 10

print("早上 8 點開放訂餐：", is_open(8), "　中午 12 點：", is_open(12))

class OrderService:
    def __init__(self, payment, clock):  # 付款方式和時鐘都是注入的
        self.payment, self.clock = payment, clock
    def order(self, amount):
        return self.payment.pay(amount) if is_open(self.clock()) else "現在不是訂餐時間"

print(OrderService(make_payment("cash"), clock=lambda: 9).order(90))
print(OrderService(make_payment("cash"), clock=lambda: 15).order(90))
