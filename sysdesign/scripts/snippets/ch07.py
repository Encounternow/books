import random
from collections import OrderedDict
random.seed(3)

# 1,000 道菜，但大家點的很集中：越熱門的菜被查得越多
dishes = list(range(1000))
weights = [1 / (rank + 1) for rank in range(1000)]
requests = random.choices(dishes, weights, k=50_000)

def hit_rate(capacity):
    cache, hits = OrderedDict(), 0
    for dish in requests:
        if dish in cache:
            hits += 1
            cache.move_to_end(dish)           # 剛用過的排到最後面
        else:
            cache[dish] = True                # 沒命中：去資料庫拿，放進快取
            if len(cache) > capacity:
                cache.popitem(last=False)     # 滿了：丟掉最久沒用的（LRU）
    return hits / len(requests)

print("快取大小  命中率  資料庫要處理的查詢")
for capacity in (0, 10, 50, 100, 200, 500, 1000):
    rate = hit_rate(capacity) if capacity else 0
    print(f"{capacity:>6}   {rate:>6.1%}   {round(50_000 * (1 - rate)):>8,}")

# 回應時間：快取 1 毫秒，資料庫 50 毫秒
for capacity in (0, 100):
    rate = hit_rate(capacity) if capacity else 0
    print(f"快取 {capacity} 筆時，平均回應時間 {rate * 1 + (1 - rate) * 50:.1f} 毫秒")
