import random
random.seed(5)

# 每一秒進來的訂單數：平常 20 筆，中間有 10 秒湧進 300 筆
arrivals = [20] * 20 + [300] * 10 + [20] * 60
capacity = 60                                 # 後端每秒最多處理 60 筆

# 做法一：沒有佇列，處理不完的直接失敗
failed = sum(max(0, a - capacity) for a in arrivals)
print(f"沒有佇列：總共 {sum(arrivals):,} 筆，失敗 {failed:,} 筆")

# 做法二：先放進佇列，後端照自己的速度慢慢拿
queue, longest, waited = 0, 0, []
for second, a in enumerate(arrivals):
    queue += a
    done = min(queue, capacity)
    queue -= done
    longest = max(longest, queue)
    waited.append(queue / capacity)           # 這時候才進來的訂單大約要等幾秒
print(f"有佇列：失敗 0 筆，佇列最長排到 {longest:,} 筆，最久等 {max(waited):.0f} 秒，第 {waited.index(0, 30)} 秒清空")

# 至少送達一次：訊息可能重複，所以處理的人要能認出「這筆做過了」
messages = [("order-1", 80), ("order-2", 60), ("order-1", 80), ("order-3", 70), ("order-2", 60)]
total_naive = sum(price for _, price in messages)
seen, total_safe = set(), 0
for order_id, price in messages:
    if order_id in seen:
        continue                              # 做過了，跳過
    seen.add(order_id)
    total_safe += price
print("不檢查重複，收到的金額：", total_naive, "　用訂單編號去重複之後：", total_safe)
