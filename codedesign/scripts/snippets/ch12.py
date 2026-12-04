from typing import Protocol

# ── 核心：只有商業規則，不知道資料存在哪、錢怎麼扣 ──
class Menu(Protocol):
    def price_of(self, meal: str) -> int | None: ...
class Wallet(Protocol):
    def charge(self, student: str, amount: int) -> bool: ...
class OrderBook(Protocol):
    def save(self, student: str, meal: str, amount: int) -> None: ...

def place_order(student, meal, hour, *, menu: Menu, wallet: Wallet, orders: OrderBook):
    if not 7 <= hour < 10:
        return "失敗：現在不是訂餐時間"
    price = menu.price_of(meal)
    if price is None:
        return "失敗：今天沒有這道"
    if not wallet.charge(student, price):
        return "失敗：餘額不足"
    orders.save(student, meal, price)
    return f"成功：{student} 訂了 {meal}，{price} 元"

# ── 轉接器甲：測試用，全部放在記憶體 ──
class MemoryMenu:
    def __init__(self, prices): self.prices = prices
    def price_of(self, meal): return self.prices.get(meal)
class MemoryWallet:
    def __init__(self, balances): self.balances = balances
    def charge(self, student, amount):
        if self.balances.get(student, 0) < amount:
            return False
        self.balances[student] -= amount
        return True
class MemoryOrders:
    def __init__(self): self.rows = []
    def save(self, student, meal, amount): self.rows.append((student, meal, amount))

menu, wallet, orders = MemoryMenu({"雞腿飯": 90}), MemoryWallet({"小華": 100, "小美": 50}), MemoryOrders()
deps = dict(menu=menu, wallet=wallet, orders=orders)
print(place_order("小華", "雞腿飯", 8, **deps))
print(place_order("小美", "雞腿飯", 8, **deps))
print(place_order("小華", "牛排", 8, **deps))
print(place_order("小華", "雞腿飯", 13, **deps))
print("訂單簿：", orders.rows, "　小華餘額：", wallet.balances["小華"])

# ── 轉接器乙：換一種儲存方式（這裡用文字行假裝是檔案或資料庫）──
class TextOrders:
    def __init__(self): self.lines = []
    def save(self, student, meal, amount): self.lines.append(f"{student},{meal},{amount}")

text_orders = TextOrders()
print(place_order("小華", "雞腿飯", 9, menu=MemoryMenu({"雞腿飯": 10}),
                  wallet=wallet, orders=text_orders))
print("換了儲存方式，核心一行都沒改：", text_orders.lines)
