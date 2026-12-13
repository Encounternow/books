# 白平衡：讓「應該是白的東西」變回白的
def balance(pixel, white):
    """white 是畫面中一張白紙被拍到的顏色。把三個顏色各自乘上一個倍數，讓白紙變成三個數字一樣。"""
    target = sum(white) / 3
    gains = [target / channel for channel in white]
    return tuple(min(255, round(value * gain)) for value, gain in zip(pixel, gains)), gains

# 在鎢絲燈下，一張白紙被拍成偏橘黃色
paper_under_bulb = (255, 214, 170)
skin_under_bulb = (236, 168, 118)
leaf_under_bulb = (120, 150, 60)

fixed_paper, gains = balance(paper_under_bulb, paper_under_bulb)
print("三個顏色的倍數（紅、綠、藍）：", [round(g, 2) for g in gains])
for name, pixel in [("白紙", paper_under_bulb), ("皮膚", skin_under_bulb), ("葉子", leaf_under_bulb)]:
    print(f"  {name}：原本 {pixel} → 校正後 {balance(pixel, paper_under_bulb)[0]}")

# 色溫：數字越低越橘，越高越藍（單位是 K）
LIGHTS = [("蠟燭", 1900), ("鎢絲燈泡", 2800), ("日出日落", 3500), ("中午的太陽", 5500),
          ("閃光燈", 5600), ("陰天", 6500), ("晴天的陰影下", 7500), ("日落後的藍調時刻", 10000)]
print("常見光源的色溫：")
for name, kelvin in LIGHTS:
    side = "偏橘" if kelvin < 5000 else ("中性" if kelvin < 6000 else "偏藍")
    print(f"  {kelvin:>6} K  {name}（{side}）")

# 相機設錯了會怎樣
print("白平衡設定和光源差越多，顏色偏得越多：")
for setting, light in [(5500, 5500), (5500, 2800), (5500, 7500), (2800, 5500)]:
    if setting == light:   result = "正常"
    elif setting > light:  result = "偏橘黃"
    else:                  result = "偏藍"
    print(f"  相機設 {setting} K，實際光源 {light} K → {result}")
