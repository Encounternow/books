import math

# 兩種付費方式：全月開著的主機，和「有請求才收費」的無伺服器
# 單價是為了看趨勢而假設的，不是任何一家的報價
server_per_month = 30.0        # 一台小型主機開一整個月（美元）
server_capacity = 200          # 一台每秒大約能處理幾個請求
price_per_million = 2.0        # 無伺服器：每 100 萬次請求的費用（含執行時間）
free_requests = 1_000_000      # 無伺服器每個月免費的請求數
peak_factor = 5                # 尖峰是平均的幾倍

def server_cost(monthly):
    peak_qps = monthly / (30 * 86400) * peak_factor
    servers = max(2, math.ceil(peak_qps / server_capacity) + 1)   # 至少 2 台，並多 1 台備援
    return servers, servers * server_per_month

def serverless_cost(monthly):
    return max(0, monthly - free_requests) / 1_000_000 * price_per_million

print("每月請求數　　　主機方案　　　　　無伺服器方案　　比較便宜的")
for monthly in (100_000, 1_000_000, 10_000_000, 30_000_000, 100_000_000, 1_000_000_000):
    servers, a = server_cost(monthly)
    b = serverless_cost(monthly)
    print(f"{monthly:>13,}　{servers:>2} 台 {a:>7.0f} 美元　{b:>8.0f} 美元　　{'主機' if a < b else '無伺服器'}")

# 找出兩種方案價錢交叉的地方
monthly = 1_000_000
while serverless_cost(monthly) < server_cost(monthly)[1]:
    monthly += 1_000_000
print(f"大約每月 {monthly:,} 次請求以上，主機方案開始比較便宜")
