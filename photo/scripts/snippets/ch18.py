# 一、照片會累積得多快
shots_per_month, keep_rate = 800, 0.25
raw_mb, jpeg_mb = 45, 8
for years in (1, 3, 5, 10):
    shots = shots_per_month * 12 * years
    all_gb = shots * raw_mb / 1024
    kept_gb = shots * keep_rate * raw_mb / 1024
    print(f"{years:2} 年：拍了 {shots:>6,} 張。全部留著 {all_gb:6,.0f} GB；只留四分之一 {kept_gb:5,.0f} GB")

# 二、三二一備份：三份、兩種媒介、一份在別的地方
def survive(copies):
    """每一份在一年內壞掉的機率，全部同時壞掉才算資料沒了"""
    risk = 1.0
    for p in copies:
        risk *= p
    return risk
plans = {
    "只有電腦裡一份": [0.05],
    "電腦加一顆外接硬碟（放同一個房間）": [0.05, 0.05],
    "電腦、外接硬碟、雲端": [0.05, 0.05, 0.01],
}
for name, copies in plans.items():
    print(f"{name}：一年內全部遺失的機率約 {survive(copies):.4%}")
print("（放在同一個房間的兩份，遇到火災、淹水、小偷會一起沒有，上面的數字沒有把這個算進去）")

# 三、輸出：不同的用途需要多少像素
import math
USES = [("手機上看", 1080, None), ("電腦螢幕全螢幕", 2560, None), ("4×6 吋相片", None, (6, 4)),
        ("A4 列印", None, (11.7, 8.3)), ("A2 海報", None, (23.4, 16.5))]
print("長邊需要的像素（列印以每英吋 300 點計算）：")
for name, pixels, inches in USES:
    need = pixels if pixels else round(max(inches) * 300)
    print(f"  {name:10} 長邊 {need:>5,} 像素，約 {need * need * 2 / 3 / 1e6:4.1f} 百萬畫素")
