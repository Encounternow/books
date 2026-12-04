# 信封背面的估算：午餐通如果全台灣的國中小都在用
students = 1_800_000          # 假設：使用的學生人數
orders_per_day = 1            # 每人每天訂一次
views_per_order = 10          # 每訂一次，大約看 10 個頁面（讀取）
order_bytes = 500             # 一筆訂單大約 500 位元組
photo_bytes = 200_000         # 一張菜色照片大約 200 KB
photos_per_day = 5_000        # 全部餐廳每天新上傳的照片

writes = students * orders_per_day
reads = writes * views_per_order
seconds = 24 * 3600
print(f"每天寫入 {writes:,} 次，讀取 {reads:,} 次")
print(f"平均每秒：寫 {writes / seconds:.0f} 次，讀 {reads / seconds:.0f} 次")

# 訂餐集中在早上 7:30 到 8:30：假設八成的量擠在這一小時
peak_writes = writes * 0.8 / 3600
peak_reads = reads * 0.8 / 3600
print(f"尖峰每秒：寫 {peak_writes:.0f} 次，讀 {peak_reads:.0f} 次（是平均的 {peak_writes / (writes / seconds):.0f} 倍）")

# 儲存：一年 200 個上學日
order_gb = writes * order_bytes * 200 / 1e9
photo_gb = photos_per_day * photo_bytes * 200 / 1e9
print(f"一年的訂單資料約 {order_gb:.0f} GB，照片約 {photo_gb:.0f} GB")

# 頻寬：尖峰時每個頁面平均 100 KB
mbps = peak_reads * 100_000 * 8 / 1e6
print(f"尖峰頻寬約 {mbps:,.0f} Mbps")
