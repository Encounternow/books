import math

SENSORS = {"全片幅": (36.0, 24.0), "APS-C": (23.6, 15.7), "M4/3": (17.3, 13.0), "一吋": (13.2, 8.8), "手機主鏡頭": (9.8, 7.3)}

def angle(focal, width):
    return math.degrees(2 * math.atan(width / (2 * focal)))

# 一、焦距和視角（全片幅，水平方向）
print("全片幅上，各焦距看得到多寬：")
for focal in (16, 24, 35, 50, 85, 135, 200, 400):
    a = angle(focal, 36)
    wide = 2 * 10 * math.tan(math.radians(a / 2))        # 站在 10 公尺外，畫面橫向拍到幾公尺
    print(f"  {focal:3}mm  視角 {a:5.1f} 度   10 公尺外拍到 {wide:5.1f} 公尺寬")

# 二、等效焦距：同一顆 50mm 的鏡頭，裝在不同大小的感光元件上
full_diagonal = math.hypot(36, 24)
print("同一顆 50mm，裝在不同的機身上：")
for name, (w, h) in list(SENSORS.items())[:4]:
    crop = full_diagonal / math.hypot(w, h)
    print(f"  {name:6} 裁切倍率 {crop:.1f}   視角 {angle(50, w):4.1f} 度   相當於全片幅的 {50 * crop:.0f}mm")
w, h = SENSORS["手機主鏡頭"]
crop = full_diagonal / math.hypot(w, h)
print(f"  手機主鏡頭的實際焦距大約只有 7mm，裁切倍率 {crop:.1f}，相當於全片幅的 {7 * crop:.0f}mm")

# 三、透視是「距離」決定的，不是焦距
# 一個人站在鏡頭前，後面 20 公尺有一棟 10 公尺高的樓。把人拍成一樣大。
person_height, building_height, gap = 1.7, 10, 20
print("把同一個人拍成一樣大，背景的樓在畫面裡有多大？")
for focal, distance in ((24, 1.5), (50, 3.1), (100, 6.25), (200, 12.5)):
    person_size = focal * person_height / distance              # 人在感光元件上的高度（公釐）
    building_size = focal * building_height / (distance + gap)
    print(f"  {focal:3}mm 站在 {distance:5.2f} 公尺外：人 {person_size:.0f}mm，樓 {building_size:5.1f}mm（樓是人的 {building_size / person_size:.1f} 倍）")
