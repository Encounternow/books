# 調色在算什麼：亮度、飽和度、對比、查表

def luma(r, g, b):
    """眼睛對綠色最敏感，所以綠色的比重最大"""
    return 0.2126 * r + 0.7152 * g + 0.0722 * b

def saturate(rgb, amount):
    y = luma(*rgb)
    return tuple(round(min(255, max(0, y + (c - y) * amount))) for c in rgb)

def contrast(rgb, amount, pivot=128):
    return tuple(round(min(255, max(0, pivot + (c - pivot) * amount))) for c in rgb)

skin = (210, 160, 130)
print("一個膚色的像素", skin, f"亮度 {luma(*skin):.0f}")
for amount in (0, 0.5, 1, 1.5, 2.5):
    print(f"  飽和度 ×{amount:<3} → {saturate(skin, amount)}")

print("\n對比：以中間的 128 為支點，把數字推開")
for value in (30, 100, 128, 160, 230):
    out = contrast((value,) * 3, 1.4)[0]
    print(f"  {value:>3} → {out:>3}")

# 一維的 LUT：一張「輸入多少、輸出多少」的對照表
LUT = [(0, 0), (64, 40), (128, 128), (192, 215), (255, 255)]

def apply_lut(value):
    for (x0, y0), (x1, y1) in zip(LUT, LUT[1:]):
        if x0 <= value <= x1:
            return round(y0 + (y1 - y0) * (value - x0) / (x1 - x0))

print("\n查表（暗的更暗、亮的更亮）：")
print("  " + "，".join(f"{v}→{apply_lut(v)}" for v in (20, 64, 100, 128, 160, 220)))

# Log：把每一級亮度分到差不多一樣多的階數
print("\n10 位元（1024 階）裡，每一級亮度分到幾階：")
print("  往下第幾級   一般的曲線   Log 曲線")
STOPS = 8
for stop in range(STOPS):
    hi, lo = 0.5 ** stop, 0.5 ** (stop + 1)
    normal = (hi ** (1 / 2.2) - lo ** (1 / 2.2)) * 1023
    log = 1023 / STOPS
    print(f"  {stop + 1:>6}        {normal:>6.0f}       {log:>6.0f}")
