import random

# 一、性質測試：不列舉例子，而是說出「永遠都該成立的事」，讓機器去找反例
def split_bill_v1(total, people):            # AI 寫的第一版，看起來很合理
    return [round(total / people)] * people

def split_bill_v2(total, people):            # 修正版：餘數一元一元分給前面的人
    base, extra = divmod(total, people)
    return [base + 1 if i < extra else base for i in range(people)]

def properties_hold(split, total, people):
    parts = split(total, people)
    return sum(parts) == total and max(parts) - min(parts) <= 1 and len(parts) == people

def find_counterexample(split, tries=1000, seed=1):
    rng = random.Random(seed)
    for _ in range(tries):
        total, people = rng.randint(0, 2000), rng.randint(1, 12)
        if not properties_hold(split, total, people):
            while True:                      # 縮小反例：找一個更小但仍然失敗的
                smaller = [(t, p) for t, p in ((total // 2, people), (total - 1, people), (total, people - 1))
                           if t >= 0 and p >= 1 and not properties_hold(split, t, p)]
                if not smaller:
                    return total, people
                total, people = smaller[0]
    return None

case = find_counterexample(split_bill_v1)
print("第一版的反例：", case, "→", split_bill_v1(*case), "加起來是", sum(split_bill_v1(*case)))
print("第二版跑 1000 組：", "找不到反例" if find_counterexample(split_bill_v2) is None else "有反例")

# 二、變異測試：故意把程式改壞，看測試有沒有發現
SOURCE = """
def fee(total, member):
    threshold = 150 if member else 200
    return 0 if total >= threshold else 15
"""
MUTATIONS = [(">=", ">"), (">=", "<"), ("150", "151"), ("200", "199"),
             ("0 if", "15 if"), ("else 15", "else 0"), ("if member", "if not member")]

def load(source):
    scope = {}
    exec(source, scope)
    return scope["fee"]

def weak_tests(fee):                         # 只確認「有跑、有回傳數字」
    return isinstance(fee(100, False), int) and fee(500, False) == 0

def strong_tests(fee):                       # 邊界兩側、會員與非會員都測
    cases = [(199, False, 15), (200, False, 0), (149, True, 15), (150, True, 0), (150, False, 15)]
    return all(fee(total, member) == expected for total, member, expected in cases)

for name, tests in [("弱的測試", weak_tests), ("強的測試", strong_tests)]:
    assert tests(load(SOURCE))               # 原本的程式一定要通過
    survived = [f"{old} → {new}" for old, new in MUTATIONS if tests(load(SOURCE.replace(old, new, 1)))]
    killed = len(MUTATIONS) - len(survived)
    print(f"{name}：{len(MUTATIONS)} 個改壞的版本裡抓到 {killed} 個")
    if survived:
        print("    沒被發現的：", "；".join(survived))
