# 一、轉接器：兩家金流的介面不一樣，包成同一種
class OldPay:                                   # 舊廠商：用「分」當單位，回傳字串
    def charge_cents(self, cents): return "OK" if cents <= 50000 else "FAIL"
class NewPay:                                   # 新廠商：收一個字典，回傳字典
    def create_payment(self, request): return {"status": "succeeded", "id": "p_001"}

class OldPayAdapter:
    def __init__(self, vendor): self.vendor = vendor
    def pay(self, amount): return self.vendor.charge_cents(amount * 100) == "OK"
class NewPayAdapter:
    def __init__(self, vendor): self.vendor = vendor
    def pay(self, amount):
        return self.vendor.create_payment({"amount": amount, "currency": "TWD"})["status"] == "succeeded"

for gateway in (OldPayAdapter(OldPay()), NewPayAdapter(NewPay())):
    print(type(gateway).__name__, "付 115 元：", gateway.pay(115))

# 二、裝飾器：不改原本的物件，在外面包一層新的行為
class FlakyNotifier:                            # 一個前兩次會失敗的通知服務
    def __init__(self): self.calls = 0
    def send(self, text):
        self.calls += 1
        if self.calls < 3:
            raise ConnectionError("連不上")
        return f"已送出：{text}"

class Retry:
    def __init__(self, inner, times): self.inner, self.times = inner, times
    def send(self, text):
        for attempt in range(1, self.times + 1):
            try:
                return self.inner.send(text)
            except ConnectionError:
                print(f"  第 {attempt} 次失敗，重試")
        raise ConnectionError("重試後仍然失敗")

class Logged:
    def __init__(self, inner): self.inner = inner
    def send(self, text):
        print("  記錄：準備送出", repr(text))
        return self.inner.send(text)

print(Logged(Retry(FlakyNotifier(), times=3)).send("便當到了"))

# 三、代理：長得和本尊一樣，但是多管一件事（這裡是快取）
class MenuService:
    def __init__(self): self.queries = 0
    def today(self):
        self.queries += 1                        # 假裝這是一次很慢的資料庫查詢
        return ["雞腿飯", "排骨飯", "素食便當"]

class CachedMenu:
    def __init__(self, inner): self.inner, self.cache = inner, None
    def today(self):
        if self.cache is None:
            self.cache = self.inner.today()
        return self.cache

real = MenuService()
menu = CachedMenu(real)
for _ in range(100):
    menu.today()
print("問了 100 次菜單，真正查資料庫", real.queries, "次")

# 四、外觀：把一串步驟藏在一個簡單的入口後面
class LunchFacade:
    def __init__(self, menu, gateway, notifier):
        self.menu, self.gateway, self.notifier = menu, gateway, notifier
    def order(self, meal, amount):
        if meal not in self.menu.today():
            return "今天沒有這道"
        if not self.gateway.pay(amount):
            return "付款失敗"
        return self.notifier.send(f"{meal} 訂購成功")

class SimpleNotifier:
    def send(self, text): return f"已送出：{text}"

print(LunchFacade(menu, NewPayAdapter(NewPay()), SimpleNotifier()).order("雞腿飯", 90))
