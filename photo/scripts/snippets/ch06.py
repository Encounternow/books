# 一、畫素、檔案大小、可以印多大
def megapixels(w, h): return w * h / 1e6

for name, (w, h) in {"1200 萬": (4000, 3000), "2400 萬": (6000, 4000), "4500 萬": (8192, 5464)}.items():
    raw_mb = w * h * 14 / 8 / 1e6                 # 每個像素 14 位元，還沒壓縮
    jpeg_mb = w * h * 24 / 8 / 1e6 / 10           # 每個像素 24 位元，壓縮成大約十分之一
    print(f"{name}畫素（{w}×{h}）：RAW 約 {raw_mb:.0f} MB、JPEG 約 {jpeg_mb:.0f} MB，"
          f"用 300 dpi 可以印 {w / 300 * 2.54:.0f}×{h / 300 * 2.54:.0f} 公分")

# 二、裁切之後還剩多少
w, h = 6000, 4000
for keep in (1.0, 0.7, 0.5, 0.25):
    print(f"  每邊只留 {keep:.0%}：剩 {megapixels(w * keep, h * keep):4.1f} 百萬畫素")

# 三、位元深度：每個顏色可以分成幾階
for bits in (8, 10, 12, 14):
    print(f"  {bits} 位元：每個顏色 {2 ** bits:>6,} 階，三個顏色合起來 {(2 ** bits) ** 3:,} 種")

# 四、為什麼暗部拉亮會出現色塊：暗的地方，階數本來就少
print("最亮的那一級用掉一半的階數，每暗一級再少一半：")
for bits in (8, 14):
    levels = 2 ** bits
    shares = [levels // 2 ** (i + 1) for i in range(6)]
    print(f"  {bits} 位元，由亮到暗的六級各有幾階：", shares)

# 五、感光元件的面積
SENSORS = {"全片幅": (36.0, 24.0), "APS-C": (23.6, 15.7), "M4/3": (17.3, 13.0), "一吋": (13.2, 8.8), "手機主鏡頭": (9.8, 7.3)}
full = 36.0 * 24.0
for name, (sw, sh) in SENSORS.items():
    print(f"  {name:6} {sw * sh:5.0f} 平方公釐，是全片幅的 {sw * sh / full:4.0%}")
