# 景深計算。距離單位：公尺；焦距單位：公釐
COC = {"全片幅": 0.030, "APS-C": 0.020, "M4/3": 0.015, "一吋": 0.011}   # 可以接受的模糊圈（公釐）

def hyperfocal(focal, aperture, coc):
    return (focal ** 2 / (aperture * coc) + focal) / 1000

def depth_of_field(focal, aperture, distance, coc):
    h = hyperfocal(focal, aperture, coc)
    f = focal / 1000
    near = distance * (h - f) / (h + distance - 2 * f)
    far = distance * (h - f) / (h - distance) if distance < h else float("inf")
    return near, far

def show(label, focal, aperture, distance, sensor="全片幅"):
    near, far = depth_of_field(focal, aperture, distance, COC[sensor])
    total = "無限遠" if far == float("inf") else f"{far:.2f} 公尺"
    depth = "很深" if far == float("inf") else f"{(far - near) * 100:.0f} 公分"
    print(f"  {label:22} 清楚的範圍 {near:.2f} 公尺 到 {total}（{depth}）")

print("一、光圈：50mm、對焦在 2 公尺")
for n in (1.8, 4, 8, 16):
    show(f"f/{n}", 50, n, 2)
print("二、距離：50mm、f/2.8")
for d in (0.5, 1, 3, 10):
    show(f"對焦在 {d} 公尺", 50, 2.8, d)
print("三、焦距：f/4、對焦在 3 公尺")
for f in (24, 50, 100, 200):
    show(f"{f}mm", f, 4, 3)
print("四、同樣把人拍成一樣大（焦距加倍，距離也加倍）、f/4")
for f, d in ((35, 1.4), (70, 2.8), (140, 5.6)):
    show(f"{f}mm 在 {d} 公尺", f, 4, d)
print("五、超焦距：對焦在這個距離，從一半到無限遠都清楚")
for f, n in ((16, 8), (24, 8), (35, 8), (50, 8), (24, 16)):
    h = hyperfocal(f, n, COC["全片幅"])
    print(f"  {f}mm f/{n}：對焦在 {h:.1f} 公尺，{h / 2:.1f} 公尺到無限遠都清楚")
