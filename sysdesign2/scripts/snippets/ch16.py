# Prometheus 的兩個基本功：從「只會往上加的計數器」算出速率，從「分桶的直方圖」估百分位數
samples = [(0, 1000), (15, 1300), (30, 1660), (45, 2080), (60, 2380), (75, 140), (90, 500)]   # (秒, 累計請求數)

def rate(samples):                             # 相鄰兩點相減再除以時間；計數器歸零代表程式重啟過
    out = []
    for (t0, v0), (t1, v1) in zip(samples, samples[1:]):
        increase = v1 - v0 if v1 >= v0 else v1  # 重啟：把新的值當成增加量
        out.append((t1, increase / (t1 - t0)))
    return out

for t, r in rate(samples):
    print(f"第 {t:>2} 秒：每秒 {r:>5.1f} 個請求")

# 直方圖：只記「回應時間 ≤ 某個界線的請求有幾個」（累計）
buckets = [(50, 6200), (100, 8900), (250, 9600), (500, 9850), (1000, 9960), (float("inf"), 10000)]

def quantile(q, buckets):
    target = q * buckets[-1][1]
    lower_bound, lower_count = 0, 0
    for bound, count in buckets:
        if count >= target:
            if bound == float("inf"):
                return lower_bound
            return lower_bound + (bound - lower_bound) * (target - lower_count) / (count - lower_count)
        lower_bound, lower_count = bound, count

for q in (0.5, 0.9, 0.99):
    print(f"p{int(q * 100)} 大約 {quantile(q, buckets):.0f} 毫秒")

# 警報規則：錯誤率連續 3 個時間點都超過 2% 才響，避免一閃而過就吵醒人
error_rate = [0.4, 0.5, 3.1, 0.6, 2.4, 2.9, 3.5, 4.0, 1.0]
streak = 0
for minute, e in enumerate(error_rate):
    streak = streak + 1 if e > 2 else 0
    state = "響！" if streak >= 3 else ("觀察中" if streak else "正常")
    print(f"第 {minute} 分鐘 錯誤率 {e:>3.1f}% → {state}")
