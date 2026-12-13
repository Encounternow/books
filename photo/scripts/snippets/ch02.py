import math

# 曝光值（EV）：光圈和快門合起來「放進多少光」。數字每加 1，光少一半。
def ev(aperture, shutter):
    return math.log2(aperture ** 2 / shutter)

# 一、同一個曝光，有很多種組合
print("晴天戶外、ISO 100，下面每一組的曝光都一樣：")
for aperture, shutter in [(16, 1/125), (11, 1/250), (8, 1/500), (5.6, 1/1000), (4, 1/2000), (2.8, 1/4000)]:
    print(f"  f/{aperture:<4} 1/{round(1 / shutter):<5} 秒   EV {ev(aperture, shutter):.0f}")

# 二、光圈的數字為什麼這麼怪：每一級是面積變一半，直徑除以 1.4
stops = [1.4, 2, 2.8, 4, 5.6, 8, 11, 16, 22]
print("光圈的整級：", " ".join(f"f/{s}" for s in stops))
print("相鄰兩個數字的比：", [round(b / a, 2) for a, b in zip(stops, stops[1:])], "（都接近 1.4）")
area = lambda f, n: math.pi * (f / n / 2) ** 2
print(f"50mm 鏡頭：f/2 的開口面積是 f/2.8 的 {area(50, 2) / area(50, 2.8):.1f} 倍、是 f/4 的 {area(50, 2) / area(50, 4):.1f} 倍")

# 三、補償：動了其中一個，就用另一個補回來
def shutter_for(target_ev, aperture, iso):
    return aperture ** 2 / 2 ** (target_ev + math.log2(iso / 100))

scenes = {"晴天": 15, "陰天": 12, "明亮的室內": 8, "夜晚的街道": 5}
print("想用 f/4 拍，各種光線下快門要多慢？")
for name, scene_ev in scenes.items():
    for iso in (100, 1600):
        t = shutter_for(scene_ev, 4, iso)
        text = f"1/{round(1 / t)} 秒" if t < 1 else f"{t:.1f} 秒"
        print(f"  {name:6} ISO {iso:<5} {text}")

# 四、差幾級
def stops_between(a, b):
    return math.log2(a / b)
print(f"ISO 100 到 ISO 6400 差 {stops_between(6400, 100):.0f} 級，1/30 秒到 1/1000 秒差 {stops_between(1/30, 1/1000):.0f} 級")
