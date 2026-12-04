from itertools import product

# 一、錯誤的抽象：為了「不要重複」，把兩件不同的事硬塞進同一個函式
def receipt(order, for_teacher=False, compact=False, with_note=False):
    lines = []
    if not compact:
        lines.append("== 午餐通 ==")
    for name, price in order:
        if for_teacher:
            lines.append(name)                      # 老師的統計單不印價格
        elif compact:
            lines.append(f"{name}{price}")
        else:
            lines.append(f"{name} {price} 元")
    if not for_teacher or not compact:
        lines.append(f"合計 {sum(p for _, p in order)} 元")
    if with_note and not compact:
        lines.append("請在 10 點前取餐")
    return lines

order = [("雞腿飯", 90), ("紅茶", 25)]
flags = ["for_teacher", "compact", "with_note"]
combos = list(product([False, True], repeat=len(flags)))
print(f"{len(flags)} 個開關 → {len(combos)} 種組合，每一種都要測")
print("再加兩個開關就是", 2 ** 5, "種")
odd = receipt(order, for_teacher=True, compact=False)
print("老師的統計單不該有金額，卻印出：", odd[-1])

# 分開之後：兩個函式各自簡單，各自演化
def student_receipt(order):
    return ["== 午餐通 =="] + [f"{n} {p} 元" for n, p in order] + [f"合計 {sum(p for _, p in order)} 元"]

def teacher_summary(order):
    return [name for name, _ in order]

print("學生收據：", student_receipt(order))
print("老師統計：", teacher_summary(order))

# 二、過度設計：需求只是「會員打九折」
class DiscountStrategy:                               # 一個抽象
    def apply(self, total): raise NotImplementedError
class PercentageDiscountStrategy(DiscountStrategy):   # 一個實作
    def __init__(self, percent): self.percent = percent
    def apply(self, total): return round(total * (100 - self.percent) / 100)
class DiscountStrategyFactory:                        # 一個工廠
    registry = {"member": lambda: PercentageDiscountStrategy(10)}
    @classmethod
    def create(cls, kind): return cls.registry[kind]()
class DiscountContext:                                # 一個使用它的類別
    def __init__(self, strategy): self.strategy = strategy
    def execute(self, total): return self.strategy.apply(total)

fancy = DiscountContext(DiscountStrategyFactory.create("member")).execute(230)

def member_price(total):                              # 需求真正需要的
    return round(total * 0.9)

print("四個類別的版本：", fancy, "　一個函式的版本：", member_price(230))
print("答案一樣。多出來的三層，是在替還沒出現的需求付利息")
