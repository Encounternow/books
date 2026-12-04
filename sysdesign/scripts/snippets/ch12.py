import random, statistics
random.seed(9)

# 10,000 個請求的回應時間：大多數很快，少數很慢
latencies = [random.gauss(80, 15) for _ in range(9_700)] + [random.uniform(500, 3000) for _ in range(300)]
latencies = sorted(max(5, x) for x in latencies)

def percentile(p):
    return latencies[min(len(latencies) - 1, int(len(latencies) * p / 100))]

print(f"平均 {statistics.mean(latencies):.0f} ms")
for p in (50, 90, 95, 99, 99.9):
    print(f"p{p:<5} {percentile(p):>6.0f} ms")

# 金絲雀發布：新版本先只給 5% 的流量。新版本有 bug，錯誤率是 8%
def release(share_new, requests=100_000, old_error=0.002, new_error=0.08):
    errors = 0
    for _ in range(requests):
        is_new = random.random() < share_new
        errors += random.random() < (new_error if is_new else old_error)
    return errors
print("一次全部換成新版本：", f"{release(1.0):,}", "個請求出錯")
print("只放 5% 流量給新版本：", f"{release(0.05):,}", "個請求出錯（然後發現問題，退回舊版本）")
