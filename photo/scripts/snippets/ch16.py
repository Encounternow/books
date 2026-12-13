# 近拍：放大率、景深、光的損失
def macro_dof_mm(aperture, magnification, coc=0.030):
    """近拍時的景深（公釐）。放大率是「感光元件上的影像」和「實物」的大小比。"""
    return 2 * aperture * coc * (magnification + 1) / magnification ** 2

print("一、放大率是什麼：全片幅感光元件寬 36 公釐")
for m, example in [(0.1, "一個便當"), (0.25, "一朵大花"), (0.5, "一顆雞蛋"), (1.0, "一枚硬幣")]:
    print(f"  放大率 {m:<4}：畫面橫向拍到 {36 / m:4.0f} 公釐寬，大約是{example}")

print("二、越近，景深越薄（單位：公釐）")
print("  放大率   f/2.8   f/8    f/16")
for m in (0.1, 0.25, 0.5, 1.0):
    row = "".join(f"{macro_dof_mm(n, m):7.1f}" for n in (2.8, 8, 16))
    print(f"  {m:<6} {row}")

print("三、近拍時，實際進來的光比光圈數字顯示的少")
import math
for m in (0.25, 0.5, 1.0):
    effective = 2.8 * (1 + m)
    print(f"  放大率 {m}：設定 f/2.8，實際相當於 f/{effective:.1f}，少了 {2 * math.log2(1 + m):.1f} 級")

print("四、焦點堆疊：要拍幾張才能讓整個東西都清楚")
depth_needed = 20                                   # 想要 20 公釐的清楚範圍
for m, n in ((0.5, 8), (1.0, 8), (1.0, 4)):
    each = macro_dof_mm(n, m)
    frames = math.ceil(depth_needed / (each * 0.7))  # 相鄰兩張重疊三成
    print(f"  放大率 {m}、f/{n}：每張清楚 {each:.1f} 公釐，要拍 {frames} 張")
