import random
random.seed(11)

def stale_read_rate(n, w, r, trials=20_000):
    stale = 0
    for _ in range(trials):
        replicas = [1] * n                    # 每個副本目前存的版本
        for i in random.sample(range(n), w):  # 寫入：只等 w 個副本確認就回報成功
            replicas[i] = 2
        picked = random.sample(range(n), r)   # 讀取：問 r 個副本，取最新的版本
        if max(replicas[i] for i in picked) < 2:
            stale += 1                        # 讀到的全是舊資料
    return stale / trials

print(" N  W  R   W+R>N   讀到舊資料的機率")
for n, w, r in [(3, 1, 1), (3, 2, 1), (3, 1, 2), (3, 2, 2), (3, 3, 1), (5, 2, 2), (5, 3, 3)]:
    print(f"{n:>2} {w:>2} {r:>2}   {'是' if w + r > n else '否':^5}   {stale_read_rate(n, w, r):>8.1%}")
