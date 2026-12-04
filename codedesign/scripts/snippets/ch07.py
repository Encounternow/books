from dataclasses import dataclass
from enum import Enum

# 一、讓不合法的狀態表示不出來
bad_order = {"paid": True, "cancelled": True, "delivered": False}   # 付了錢又取消？程式不會抗議
print("用三個布林值，可以寫出", 2 ** 3, "種組合，其中有意義的只有 4 種")

class Status(Enum):
    DRAFT = "草稿"
    PAID = "已付款"
    DELIVERED = "已送達"
    CANCELLED = "已取消"

ALLOWED = {
    Status.DRAFT: {Status.PAID, Status.CANCELLED},
    Status.PAID: {Status.DELIVERED, Status.CANCELLED},
    Status.DELIVERED: set(),
    Status.CANCELLED: set(),
}

def move(current, target):
    if target not in ALLOWED[current]:
        raise ValueError(f"不能從「{current.value}」變成「{target.value}」")
    return target

state = move(move(Status.DRAFT, Status.PAID), Status.DELIVERED)
print("正常流程走到：", state.value)
try:
    move(state, Status.CANCELLED)
except ValueError as error:
    print("擋下：", error)

# 二、在邊界就把資料變成可信的型別
@dataclass(frozen=True)
class StudentId:
    value: str
    def __post_init__(self):
        if not (len(self.value) == 6 and self.value.isdigit()):
            raise ValueError(f"學號格式不對：{self.value!r}")

def order_for(student: StudentId, meal: str):      # 走到這裡的學號一定是對的
    return f"{student.value} 訂了 {meal}"

for raw in ["110234", "11O234", ""]:
    try:
        print(order_for(StudentId(raw), "雞腿飯"))
    except ValueError as error:
        print("在門口擋下：", error)

# 三、吞掉錯誤，比錯誤本身更糟
def charge(balance, amount):
    if amount > balance:
        raise ValueError("餘額不足")
    return balance - amount

def pay_silently(balance, amount):
    try:
        return charge(balance, amount)
    except Exception:
        return balance                    # 假裝沒事：錢沒扣，訂單卻成立了

def pay_loudly(balance, amount):
    return charge(balance, amount)        # 讓錯誤往上傳，由知道該怎麼辦的人處理

print("吞掉錯誤：餘額", pay_silently(50, 115), "元，沒有任何警告")
try:
    pay_loudly(50, 115)
except ValueError as error:
    print("讓它響：", error)
