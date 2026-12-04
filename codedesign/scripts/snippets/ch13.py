from dataclasses import dataclass, field

# 值物件：沒有身分，值一樣就是一樣；不可變
@dataclass(frozen=True)
class Money:
    amount: int
    currency: str = "TWD"
    def __add__(self, other):
        if self.currency != other.currency:
            raise ValueError("不同幣別不能直接相加")
        return Money(self.amount + other.amount, self.currency)

print("兩張 90 元相等嗎？", Money(90) == Money(90))
try:
    Money(90) + Money(3, "USD")
except ValueError as error:
    print("擋下：", error)

# 實體：有身分，就算內容一樣也是不同的兩個
@dataclass
class Order:                                 # 這也是一個聚合的「根」
    order_id: str
    student: str
    lines: list = field(default_factory=list)
    confirmed: bool = False
    events: list = field(default_factory=list)

    MAX_LINES = 3
    LIMIT = Money(300)

    def add(self, meal, price: Money):
        if self.confirmed:
            raise ValueError("訂單已確認，不能修改")
        if len(self.lines) >= self.MAX_LINES:
            raise ValueError(f"一張訂單最多 {self.MAX_LINES} 樣")
        if (self.total + price).amount > self.LIMIT.amount:
            raise ValueError(f"一張訂單不能超過 {self.LIMIT.amount} 元")
        self.lines.append((meal, price))

    @property
    def total(self):
        result = Money(0)
        for _, price in self.lines:
            result = result + price
        return result

    def confirm(self):
        if not self.lines:
            raise ValueError("空的訂單不能確認")
        self.confirmed = True
        self.events.append(("訂單已確認", self.order_id, self.total.amount))   # 領域事件

a = Order("A001", "小華")
b = Order("A002", "小華")
print("兩張內容一樣的訂單相等嗎？", a.order_id == b.order_id)

a.add("雞腿飯", Money(90))
a.add("排骨飯", Money(85))
for meal, price in [("牛肉麵", Money(150)), ("紅茶", Money(25)), ("布丁", Money(30))]:
    try:
        a.add(meal, price)
        print(f"加入 {meal}，目前 {a.total.amount} 元")
    except ValueError as error:
        print(f"加入 {meal} 被擋下：{error}")
a.confirm()
try:
    a.add("餅乾", Money(10))
except ValueError as error:
    print("確認後：", error)
print("發生的事件：", a.events)
