# 解析度、資料量與檔案大小

RES = {"720p": (1280, 720), "1080p": (1920, 1080),
       "4K": (3840, 2160), "8K": (7680, 4320)}

print("每一格有多少像素：")
for name, (w, h) in RES.items():
    print(f"  {name:>5} {w}×{h} = {w * h / 1e6:>5.1f} 百萬像素")

# 不壓縮的話：每個像素 3 個位元組（紅綠藍各 8 位元）
w, h = RES["1080p"]
fps = 30
raw_mb_s = w * h * 3 * fps / 1e6
print(f"\n1080p、每秒 {fps} 格、完全不壓縮：每秒 {raw_mb_s:.0f} MB，"
      f"每分鐘 {raw_mb_s * 60 / 1000:.1f} GB")
mbps = 8
print(f"壓縮成 {mbps} Mbps：每秒 {mbps / 8:.0f} MB，"
      f"只剩原本的 1/{raw_mb_s / (mbps / 8):.0f}")

print("\n位元率 → 檔案大小（128 GB 的記憶卡可以錄多久）：")
for mbps in (8, 16, 45, 100, 200, 400):
    mb_min = mbps * 60 / 8
    minutes = 128_000 / mb_min
    print(f"  {mbps:>3} Mbps：每分鐘 {mb_min:>6.0f} MB，"
          f"128 GB 約 {minutes / 60:>4.1f} 小時")

print("\n色度抽樣：顏色的資料可以比亮度少")
for name, samples in (("4:4:4", 3), ("4:2:2", 2), ("4:2:0", 1.5)):
    print(f"  {name} 每個像素平均 {samples} 個數值，"
          f"是完整的 {samples / 3:.0%}")

print("\n位元深度：每個顏色有幾階")
for bits in (8, 10, 12):
    print(f"  {bits} 位元 → {2 ** bits} 階")
