# 一、一部影片要轉成幾種版本？各佔多少空間？
ladder = [("240p", 0.4), ("360p", 0.8), ("480p", 1.5), ("720p", 3.0), ("1080p", 5.0), ("4K", 16.0)]   # (畫質, Mbps)
minutes = 10
total = 0
for name, mbps in ladder:
    mb = mbps * 60 * minutes / 8
    total += mb
    print(f"{name:>6} {mbps:>5} Mbps → {mb:>7.0f} MB")
print(f"一部 {minutes} 分鐘的影片，六種畫質共 {total / 1000:.1f} GB（還沒算不同的編碼格式和備份）")
per_day = 500 * 60 * 1440 * total / minutes        # 每分鐘上傳 500 小時 = 每天 4,320 萬分鐘的影片
print(f"每分鐘有 500 小時的影片上傳的話，一天新增約 {per_day / 1e9:.1f} PB")

# 二、自適應串流：影片切成 4 秒一段，播放器每一段都依「目前的網速」挑畫質
bandwidth = [6.0, 5.5, 2.2, 0.9, 0.7, 1.8, 3.5, 6.5, 6.2, 20.0]      # 每一段下載時量到的網速（Mbps）
def choose(mbps, safety=0.8):                  # 留兩成餘裕，挑不會卡的最高畫質
    best = ladder[0]
    for name, need in ladder:
        if need <= mbps * safety:
            best = (name, need)
    return best

print("自適應：", " → ".join(choose(b)[0] for b in bandwidth))
stalls = sum(5.0 > b for b in bandwidth)
print(f"如果固定用 1080p：10 段裡有 {stalls} 段的網速不夠，畫面會停下來轉圈圈")

# 三、為什麼要自己蓋 CDN：流量有多大
viewers, mbps = 5_000_000, 5
print(f"{viewers:,} 人同時看 {mbps} Mbps 的影片 → 需要 {viewers * mbps / 1e6:.0f} Tbps 的頻寬")
