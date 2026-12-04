# 一、權杖桶限流：桶子最多裝 5 個權杖，每秒補 2 個；每個請求要用掉 1 個
class TokenBucket:
    def __init__(self, capacity, refill_per_second):
        self.capacity, self.rate = capacity, refill_per_second
        self.tokens, self.last = capacity, 0.0

    def allow(self, now):
        self.tokens = min(self.capacity, self.tokens + (now - self.last) * self.rate)
        self.last = now
        if self.tokens >= 1:
            self.tokens -= 1
            return True
        return False

bucket = TokenBucket(capacity=5, refill_per_second=2)
times = [i * 0.1 for i in range(20)] + [3.0, 3.1, 3.2, 5.0]      # 前 2 秒狂按 20 次，之後偶爾按
result = ["過" if bucket.allow(t) else "擋" for t in times]
print("".join(result[:20]), "｜", "".join(result[20:]))
print("前 2 秒的 20 次請求，放行", result[:20].count("過"), "次")

# 二、每個月的帳單大概長什麼樣子（單價是假設的，只是為了看比例）
usage = {
    "運算（2 台小型主機，全月開著）": 2 * 730 * 0.02,
    "資料庫（1 台，全月開著）": 730 * 0.05,
    "物件儲存（500 GB）": 500 * 0.023,
    "流出的流量（2,000 GB）": 2000 * 0.09,
    "負載平衡器": 730 * 0.025,
}
total = sum(usage.values())
for name, cost in sorted(usage.items(), key=lambda x: -x[1]):
    print(f"{name:　<18} {cost:>7.1f} 美元  {cost / total:>4.0%}")
print(f"合計 {total:.1f} 美元")
