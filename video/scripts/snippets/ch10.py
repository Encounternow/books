# 光比：臉的亮面和暗面差多少
import math

print("主光固定，補光越來越弱：")
print("  補光比主光弱   亮面：暗面   兩邊相差")
for stops in (0, 1, 2, 3, 4):
    key = 1.0
    fill = key / 2 ** stops
    bright = key + fill          # 亮面同時被主光和補光照到
    dark = fill                  # 暗面只有補光
    ratio = bright / dark
    print(f"  {stops} 級           {ratio:>4.0f}：1       "
          f"{math.log2(ratio):.1f} 級")

print("\n把燈拉遠，光會變弱多少：")
base = 1.0
for d in (1.0, 1.4, 2.0, 2.8, 4.0):
    level = (base / d) ** 2
    print(f"  {d:.1f} 公尺：剩下 {level:>4.0%}（少 {abs(math.log2(level)):.0f} 級）")
