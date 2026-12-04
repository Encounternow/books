# 一張 200 KB 的菜色照片，放在不同地方，使用者要等多久？
def round_trip_ms(km):
    return km / 200 * 2 * 1.5                 # 光纖來回，再乘 1.5 當作繞路和設備的延遲

origin_km = 10400                             # 源站在美國西岸，使用者在台北
edge_km = 30                                  # CDN 節點就在台北
trips = 4                                     # 連線、握手、請求、傳檔案，大約來回 4 趟

print(f"直接連源站：每趟 {round_trip_ms(origin_km):.0f} ms，共約 {round_trip_ms(origin_km) * trips:.0f} ms")
print(f"連附近的 CDN：每趟 {round_trip_ms(edge_km):.1f} ms，共約 {round_trip_ms(edge_km) * trips:.1f} ms")

# 源站的負擔：一天 1,800 萬次圖片請求
requests = 18_000_000
for hit_ratio in (0, 0.5, 0.9, 0.99):
    to_origin = requests * (1 - hit_ratio)
    gb = to_origin * 200_000 / 1e9
    print(f"CDN 命中率 {hit_ratio:>4.0%}：回源站 {to_origin:>12,.0f} 次，源站送出 {gb:>7,.0f} GB")
