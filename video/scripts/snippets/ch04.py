# 白天想用 1/50 秒的快門，需要多少減光？
import math

SCENES = {"晴天": 15, "薄雲": 14, "陰天": 12, "陰影下": 11, "明亮的室內": 8}
ND = [(0, "不用"), (1, "ND2"), (2, "ND4"), (3, "ND8"), (4, "ND16"),
      (5, "ND32"), (6, "ND64"), (7, "ND128"), (8, "ND256"), (10, "ND1000")]

def stops_too_bright(scene_ev, aperture, shutter, iso=100):
    setting_ev = math.log2(aperture ** 2 / shutter) - math.log2(iso / 100)
    return scene_ev - setting_ev

def nearest_nd(stops):
    if stops < 0.5:
        return "不用"
    return min(ND, key=lambda item: abs(item[0] - stops))[1]

shutter = 1 / 50
print("每秒 25 格、快門 1/50 秒、ISO 100：")
print("  場景          f/2.8          f/5.6          f/11")
for name, ev in SCENES.items():
    cells = []
    for ap in (2.8, 5.6, 11):
        s = stops_too_bright(ev, ap, shutter)
        if s < -0.5:
            cells.append(f"不夠亮 {-s:.0f} 級".ljust(13))
        else:
            cells.append(f"多 {s:.0f} 級 {nearest_nd(s)}".ljust(13))
    print(f"  {name:<8}" + "  ".join(cells))

print("\n減光鏡的數字＝光剩下幾分之一：")
for stops, name in ND[1:]:
    print(f"  {name:<7} 減 {stops:>2} 級，光剩下 1/{2 ** stops}")
