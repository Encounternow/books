import random
random.seed(2)

# 一、可用性怎麼算
def downtime(avail):
    minutes = (1 - avail) * 365 * 24 * 60
    return f"{minutes / 60:.1f} 小時" if minutes >= 120 else f"{minutes:.0f} 分鐘"

for a in (0.99, 0.999, 0.9999, 0.99999):
    print(f"{a:.3%} → 一年停機約 {downtime(a)}")

series = 0.999 * 0.999 * 0.999                # 三個零件串在一起，壞一個就全壞
parallel = 1 - (1 - 0.99) ** 2                # 兩台互相備援，兩台同時壞才算壞
print(f"三個 99.9% 串聯：{series:.3%}　兩台 99% 並聯：{parallel:.2%}")

# 二、服務恢復的那一刻：1,000 個用戶端一起重試
def busiest_second(delays):
    count = {}
    for d in delays:
        count[int(d)] = count.get(int(d), 0) + 1
    return max(count.values())

fixed = [3 * attempt for _ in range(1000) for attempt in (1, 2, 3)]                           # 固定每 3 秒重試一次
backoff = [4 * 2 ** attempt for _ in range(1000) for attempt in (1, 2, 3)]                    # 第 8、16、32 秒重試
jitter = [random.uniform(0, 4 * 2 ** attempt) for _ in range(1000) for attempt in (1, 2, 3)]  # 在那段時間內隨機挑一刻
print("同一秒最多湧進幾個重試：固定間隔", busiest_second(fixed),
      "　指數退避", busiest_second(backoff), "　指數退避加隨機", busiest_second(jitter))
