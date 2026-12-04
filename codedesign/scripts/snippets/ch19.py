import random

# 一個簡化的模型：每一層防線各擋下一部分的錯，漏掉的往下一層流
# 數字是假設的，重點是「疊起來」的效果，不是數字本身
CHANGES = 100          # AI 產生的 100 次修改
DEFECT_RATE = 0.25     # 假設四次裡有一次帶著缺陷

LAYERS = [("型別檢查與靜態分析", 0.20), ("自動化測試", 0.60), ("人工審查", 0.40)]

def escaped(layers, defects):
    for _, catch_rate in layers:
        defects *= (1 - catch_rate)
    return defects

defects = CHANGES * DEFECT_RATE
print(f"{CHANGES} 次修改，預期有 {defects:.0f} 個缺陷")
print(f"完全不看、能跑就收：        {escaped([], defects):4.1f} 個進到正式環境")
for i in range(len(LAYERS)):
    name = "＋".join(n for n, _ in LAYERS[: i + 1])
    print(f"{name}：{escaped(LAYERS[: i + 1], defects):4.1f} 個")
print("只靠人工審查：              ", f"{escaped(LAYERS[2:], defects):4.1f} 個")

# 審查的品質會隨著一次要看的量下降
def review_catch_rate(lines):
    return max(0.05, 0.6 - 0.0006 * lines)      # 假設：每多 100 行，抓到的比例少 6 個百分點

for lines in (50, 200, 500, 1000):
    print(f"一次審 {lines:4} 行：估計抓到 {review_catch_rate(lines):.0%} 的問題")

# 用亂數模擬十次，看只靠審查和三層防線的差別
random.seed(7)
def simulate(layers):
    leaked = 0
    for _ in range(CHANGES):
        if random.random() < DEFECT_RATE and all(random.random() > rate for _, rate in layers):
            leaked += 1
    return leaked

print("模擬十次，漏掉的缺陷數")
print("   只靠審查：", [simulate(LAYERS[2:]) for _ in range(10)])
print("   三層防線：", [simulate(LAYERS) for _ in range(10)])
