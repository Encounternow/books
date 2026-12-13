import math

# 一、減光鏡：讓白天也能用慢快門
base = 1 / 125                                   # 不加濾鏡時的快門
for name, stops in [("ND8", 3), ("ND64", 6), ("ND1000", 10)]:
    t = base * 2 ** stops
    text = f"1/{round(1 / t)} 秒" if t < 1 else f"{t:.0f} 秒"
    print(f"{name}（減 {stops} 級）：1/125 秒 → {text}")

# 二、接圖：要拍幾張
def shots_needed(total_angle, lens_angle, overlap=0.3):
    step = lens_angle * (1 - overlap)
    return math.ceil((total_angle - lens_angle) / step) + 1
for focal in (24, 50, 85):
    upright = math.degrees(2 * math.atan(24 / (2 * focal)))     # 相機直著拿時，橫向的視角
    print(f"用 {focal}mm 直拍（每張橫向 {upright:.0f} 度）接出 180 度的全景：重疊三成，要拍 {shots_needed(180, upright)} 張")

# 三、光線最好的時間有多短（以日出日落前後各約一小時估算）
day_minutes = 12 * 60
golden = 2 * 60
print(f"白天 {day_minutes} 分鐘裡，光線最柔和的時段大約只有 {golden} 分鐘，佔 {golden / day_minutes:.0%}")

# 四、包圍曝光：一個場景的明暗差超過相機能記錄的範圍
scene_range, camera_range = 17, 13               # 單位：級
extra = scene_range - camera_range
frames = math.ceil(extra / 2) + 1
print(f"場景明暗差 {scene_range} 級，相機記得住 {camera_range} 級：差 {extra} 級，每張差 2 級的話要拍 {frames} 張")
