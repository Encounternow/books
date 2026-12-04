import random, time
random.seed(4)
N = 300_000
dishes = ["雞腿飯", "排骨飯", "咖哩飯", "素食便當"]

# 列式（row）：一筆訂單的所有欄位放在一起，適合「拿出某一筆」
rows = [{"id": i, "school": random.randrange(500), "dish": random.choice(dishes),
         "price": random.choice([70, 75, 80, 90]), "note": "不要香菜" * 3} for i in range(N)]

# 欄式（column）：同一個欄位的值放在一起，適合「把某一欄從頭加到尾」
columns = {key: [r[key] for r in rows] for key in rows[0]}

def timed(fn):
    start = time.perf_counter()
    result = fn()
    return result, (time.perf_counter() - start) * 1000

total_r, ms_r = timed(lambda: sum(r["price"] for r in rows))
total_c, ms_c = timed(lambda: sum(columns["price"]))
print(f"全部訂單的總金額：列式 {ms_r:.1f} 毫秒，欄式 {ms_c:.1f} 毫秒（快 {ms_r / ms_c:.0f} 倍），答案相同：{total_r == total_c}")

one_r, ms_r = timed(lambda: rows[123456])
one_c, ms_c = timed(lambda: {k: v[123456] for k, v in columns.items()})
print(f"拿出第 123456 筆的所有欄位：列式 {ms_r * 1000:.1f} 微秒，欄式 {ms_c * 1000:.1f} 微秒")

# 欄式的另一個好處：同一欄的值很像，很好壓縮。先排序，再記「值 × 連續幾次」
def run_length(values):
    runs, prev, n = [], None, 0
    for v in values:
        if v == prev:
            n += 1
        else:
            if prev is not None:
                runs.append((prev, n))
            prev, n = v, 1
    return runs + [(prev, n)]

runs = run_length(sorted(columns["dish"]))
print(f"dish 這一欄有 {N:,} 個值，排序後用連續長度編碼只要 {len(runs)} 組：{runs}")
