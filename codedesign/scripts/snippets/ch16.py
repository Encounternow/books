# 題目：主餐配飲料算套餐，每一組折 10 元
PRICES = {"雞腿飯": 90, "排骨飯": 85, "紅茶": 25, "豆漿": 20}
MAINS, DRINKS = {"雞腿飯", "排骨飯"}, {"紅茶", "豆漿"}

# 測試一條一條加上去（每一條都是先寫、先看它失敗）
TESTS = [
    ("空的訂單是 0 元",            [],                             0),
    ("一樣東西就是它的價格",        ["雞腿飯"],                     90),
    ("主餐加飲料折 10 元",          ["雞腿飯", "紅茶"],             105),
    ("兩組套餐折兩次",              ["雞腿飯", "排骨飯", "紅茶", "豆漿"], 200),
    ("兩個主餐一杯飲料只折一組",    ["雞腿飯", "排骨飯", "紅茶"],   190),
]

# 實作也一步一步長出來：每次只寫「剛好讓新測試通過」的程式
def v0(items): return 0
def v1(items): return sum(PRICES[i] for i in items)
def v2(items):
    total = sum(PRICES[i] for i in items)
    if any(i in MAINS for i in items) and any(i in DRINKS for i in items):
        total -= 10
    return total
def v3(items):
    mains = sum(i in MAINS for i in items)
    drinks = sum(i in DRINKS for i in items)
    return sum(PRICES[i] for i in items) - 10 * min(mains, drinks)

def run(impl, tests):
    if impl is None:                       # 函式還不存在：測試當然是紅的
        return "紅" * len(tests)
    return "".join("綠" if impl(items) == expected else "紅" for _, items, expected in tests)

steps = [(1, None, v0), (2, v0, v1), (3, v1, v2), (4, v2, v3), (5, v3, v3)]
for count, before, after in steps:
    name = TESTS[count - 1][0]
    print(f"第 {count} 條測試「{name}」")
    print(f"   加上測試後：{run(before, TESTS[:count])}   改完程式後：{run(after, TESTS[:count])}")
print("最後的版本跑全部測試：", run(v3, TESTS))
