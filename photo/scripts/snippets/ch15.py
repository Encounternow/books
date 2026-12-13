# 一、平方反比：光走得越遠，攤得越開
def relative_light(distance, reference=1.0):
    return (reference / distance) ** 2

import math
print("同一盞燈，離不同距離的亮度（以 1 公尺為 100%）：")
for d in (0.5, 1, 1.4, 2, 2.8, 4, 8):
    light = relative_light(d)
    print(f"  {d:3} 公尺：{light:7.1%}（{math.log2(light):+.0f} 級）")

# 二、燈離人近一點，背景會暗很多
print("人和背景相距 2 公尺。燈放在不同的位置時，背景比人暗幾級：")
for lamp_to_person in (0.5, 1, 2, 4):
    lamp_to_wall = lamp_to_person + 2
    stops = math.log2(relative_light(lamp_to_wall) / relative_light(lamp_to_person))
    print(f"  燈離人 {lamp_to_person:3} 公尺：背景 {stops:+.1f} 級")

# 三、閃燈指數（GN）：在 ISO 100 時，距離 × 光圈
GN = 36
print(f"一顆 GN {GN} 的閃燈全力閃一次，各光圈能打到多遠：")
for aperture in (2.8, 5.6, 11):
    for iso in (100, 400):
        reach = GN / aperture * math.sqrt(iso / 100)
        print(f"  f/{aperture:<4} ISO {iso}：{reach:4.1f} 公尺")

# 四、閃燈的曝光有兩個部分：快門只管環境光，光圈兩個都管
print("閃燈加環境光：動哪個設定，影響哪一部分")
for change, ambient, flash in [("快門慢一級", "+1 級", "不變"), ("光圈開大一級", "+1 級", "+1 級"),
                               ("ISO 高一級", "+1 級", "+1 級"), ("閃燈出力加一級", "不變", "+1 級"),
                               ("燈離人近一點", "不變", "變亮")]:
    print(f"  {change:10} 背景（環境光）{ambient:5}  主體（閃燈）{flash}")

# 五、光源的大小決定影子的軟硬：看的是「從主體看過去，光源有多大」
def apparent_size(diameter, distance):
    return math.degrees(2 * math.atan(diameter / (2 * distance)))
for name, diameter, distance in [("機頂閃燈", 0.06, 2), ("60 公分柔光罩", 0.6, 1), ("同一個柔光罩拉遠", 0.6, 4),
                                 ("大窗戶", 1.5, 1.5), ("太陽", 1.39e9, 1.496e11)]:
    print(f"  {name:10} 看起來有 {apparent_size(diameter, distance):5.1f} 度寬")
