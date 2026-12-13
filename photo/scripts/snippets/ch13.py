# 動的東西，快門要多快才凝結得住？
# 想法：曝光的這段時間裡，主體在畫面上移動了幾個像素。移動得越多，看起來越糊。
def blur_pixels(speed_kmh, shutter, frame_width_m, image_width_px=6000):
    speed = speed_kmh / 3.6                       # 每秒幾公尺
    return speed * shutter * image_width_px / frame_width_m

SUBJECTS = [("散步的人", 5, 4), ("跑步的小孩", 15, 4), ("騎腳踏車", 25, 6), ("奔跑的狗", 40, 4), ("賽車", 200, 12)]
SHUTTERS = [1/60, 1/250, 1/1000, 1/4000]

print("主體橫向穿過畫面時，各種快門下移動的像素數（6000 像素寬的照片）：")
print("  " + " " * 12 + "".join(f"1/{round(1 / s):<7}" for s in SHUTTERS))
for name, speed, width in SUBJECTS:
    row = "".join(f"{blur_pixels(speed, s, width):<9.0f}" for s in SHUTTERS)
    print(f"  {name:8} {row}")

def shutter_needed(speed_kmh, frame_width_m, max_blur_px=12, image_width_px=6000):
    return max_blur_px * frame_width_m / (speed_kmh / 3.6 * image_width_px)
print("想讓模糊不超過畫面寬度的五百分之一（12 個像素），需要的快門：")
for name, speed, width in SUBJECTS:
    print(f"  {name:8} 約 1/{round(1 / shutter_needed(speed, width))} 秒")

# 手震：安全快門的老規則是「焦距分之一秒」，防手震每一級讓它慢一倍
for focal in (24, 50, 200):
    for stabilizer in (0, 4):
        t = 1 / focal * 2 ** stabilizer
        text = f"1/{round(1 / t)}" if t < 1 else f"{t:.1f}"
        print(f"  {focal:3}mm、防手震 {stabilizer} 級：手持大約可以到 {text} 秒")

# 連拍：一秒幾張，才拍得到關鍵的那一刻
for fps in (5, 10, 30):
    gap = 1 / fps
    moved = 40 / 3.6 * gap
    print(f"  每秒 {fps:2} 張：兩張之間隔 {gap * 1000:.0f} 毫秒，奔跑的狗移動了 {moved * 100:.0f} 公分")
