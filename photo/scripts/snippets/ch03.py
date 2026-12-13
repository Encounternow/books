# 用數字做一張小小的「照片」：一半是亮的天空，一半是暗的樹林
import random
random.seed(1)
sky = [random.gauss(200, 18) for _ in range(5000)]       # 亮度 0（全黑）到 255（全白）
forest = [random.gauss(45, 15) for _ in range(5000)]
scene = sky + forest

def expose(values, stops):
    """整張照片加減曝光：每加一級，光變兩倍。超過 255 或低於 0 的就死掉了。"""
    return [min(255, max(0, v * 2 ** stops)) for v in values]

def histogram(values, bins=16, width=30):
    counts = [0] * bins
    for v in values:
        counts[min(bins - 1, int(v / 256 * bins))] += 1
    top = max(counts)
    return ["█" * round(c / top * width) for c in counts]

def report(name, values):
    blown = sum(v >= 255 for v in values) / len(values)
    crushed = sum(v <= 0 for v in values) / len(values)
    print(f"{name}　死白 {blown:.0%}　死黑 {crushed:.0%}　平均亮度 {sum(values) / len(values):.0f}")
    for i, bar in enumerate(histogram(values)):
        label = "暗" if i == 0 else ("亮" if i == 15 else "  ")
        print(f"  {label} {bar}")

report("原本的曝光", scene)
report("多曝一級", expose(scene, +1))
report("少曝兩級", expose(scene, -2))

# 測光表假設畫面平均起來是「反射 18% 光線的中間灰」。拍一整片雪地或一隻黑貓會怎樣？
import math
MIDDLE = 0.18
for name, reflect in [("一般的草地", 0.18), ("雪地（反射約 85% 的光）", 0.85), ("黑貓（反射約 4% 的光）", 0.04)]:
    stops = round(math.log2(MIDDLE / reflect), 1)
    advice = "不用補償" if stops == 0 else f"拍出來變成灰的，要自己補償 {-stops:+} 級"
    print(f"{name}：相機自動調了 {stops:+} 級，{advice}")
