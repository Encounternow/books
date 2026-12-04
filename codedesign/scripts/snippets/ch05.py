from typing import Protocol

# 開放封閉＋依賴反轉：訂單服務只認識「通知者」這個介面
class Notifier(Protocol):
    def send(self, who: str, text: str) -> str: ...

class EmailNotifier:
    def send(self, who, text): return f"寄信給 {who}：{text}"
class AppNotifier:
    def send(self, who, text): return f"推播給 {who}：{text}"
class SmsNotifier:                        # 後來新增的，訂單服務一行都沒改
    def send(self, who, text): return f"傳簡訊給 {who}：{text}"

class OrderService:
    def __init__(self, notifiers: list[Notifier]):
        self.notifiers = notifiers        # 從外面交進來，不在裡面自己建立
    def place(self, who, meal):
        return [n.send(who, f"已收到你的訂單（{meal}）") for n in self.notifiers]

for line in OrderService([EmailNotifier(), AppNotifier(), SmsNotifier()]).place("小華", "雞腿飯"):
    print(line)

# 里氏替換：子類別必須能站在父類別的位置上，不嚇到使用者
class Menu:
    def __init__(self): self.items = []
    def add(self, name): self.items.append(name)

class ReadOnlyMenu(Menu):
    def add(self, name): raise RuntimeError("這份菜單不能修改")

def add_daily_special(menu: Menu):        # 這個函式相信「菜單都能加東西」
    menu.add("今日特餐")
    return menu.items

print(add_daily_special(Menu()))
try:
    add_daily_special(ReadOnlyMenu())
except RuntimeError as error:
    print("換成子類別就壞了：", error)

# 介面隔離：只要求你真正需要的那一小塊
class Readable(Protocol):
    def items_today(self) -> list[str]: ...

class WeekMenu:
    def items_today(self): return ["雞腿飯", "素食便當"]
    def add(self, name): ...
class FixedMenu:                          # 沒有 add，也完全沒問題
    def items_today(self): return ["排骨飯"]

def show(menu: Readable):
    return "、".join(menu.items_today())

print(show(WeekMenu()), "｜", show(FixedMenu()))
