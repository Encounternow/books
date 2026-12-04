import random
random.seed(1)

def simulate(arrivals, servers, per_server, queue_limit=0, cache_hit=0.0):
    """一秒一格的模擬。回傳 (成功, 失敗, 最長佇列, 等待秒數的清單)"""
    waiting = []                               # 佇列：每一格記下「第幾秒進來的」
    ok = failed = longest = 0
    waits = []
    for second, coming in enumerate(arrivals):
        capacity = servers * per_server        # 這一秒後端能處理幾個
        for _ in range(coming):
            if random.random() < cache_hit:    # 被快取擋下，不佔後端
                ok += 1
                waits.append(0)
            elif len(waiting) < queue_limit + capacity:
                waiting.append(second)
            else:
                failed += 1                    # 佇列滿了，直接拒絕
        for _ in range(min(capacity, len(waiting))):
            waits.append(second - waiting.pop(0))
            ok += 1
        longest = max(longest, len(waiting))
    failed += len(waiting)                     # 模擬結束還沒處理到的
    return ok, failed, longest, sorted(waits)

def report(name, **settings):
    ok, failed, longest, waits = simulate(arrivals, **settings)
    p99 = waits[int(len(waits) * 0.99)] if waits else 0
    print(f"{name:　<14} 成功 {ok:>6,}  失敗 {failed:>6,}  最長佇列 {longest:>5,}  p99 等待 {p99:>3} 秒")

# 午餐通的最後兩分鐘：平常每秒 50 個請求，中間 20 秒衝到 400 個
arrivals = [50] * 40 + [400] * 20 + [50] * 60

report("一台、沒有佇列", servers=1, per_server=100)
report("三台、沒有佇列", servers=3, per_server=100)
report("一台、有佇列", servers=1, per_server=100, queue_limit=10_000)
report("一台、佇列加快取", servers=1, per_server=100, queue_limit=10_000, cache_hit=0.6)
report("三台、佇列加快取", servers=3, per_server=100, queue_limit=10_000, cache_hit=0.6)
