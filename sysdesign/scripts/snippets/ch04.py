import random
random.seed(7)

# 1,000 個請求，每個需要的處理時間不一樣（大多很短，少數很長）
jobs = [random.choice([1, 1, 1, 2, 2, 3, 20]) for _ in range(1000)]

def simulate(pick, servers=4):
    load = [0] * servers                      # 每台伺服器累積的工作量
    for i, cost in enumerate(jobs):
        load[pick(i, load)] += cost
    return load

rules = {
    "輪流（round robin）": lambda i, load: i % len(load),
    "隨機": lambda i, load: random.randrange(len(load)),
    "挑目前最閒的": lambda i, load: load.index(min(load)),
}
for name, pick in rules.items():
    load = simulate(pick)
    print(f"{name:　<16} 各台工作量 {load}  最忙和最閒相差 {max(load) - min(load)}")

# 其中一台壞了：有沒有健康檢查的差別
alive = [True, True, False, True]
lost = sum(1 for i in range(1000) if not alive[i % 4])
print("沒有健康檢查：1,000 個請求裡有", lost, "個被送到壞掉的那台")
healthy = [s for s in range(4) if alive[s]]
lost = sum(1 for i in range(1000) if not alive[healthy[i % len(healthy)]])
print("有健康檢查：  1,000 個請求裡有", lost, "個被送到壞掉的那台")
