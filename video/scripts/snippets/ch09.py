# 軸線：從上往下看，算每台攝影機拍到的左右關係

A = (0.0, 0.0)      # 小宇
B = (2.0, 0.0)      # 社長
TARGET = (1.0, 0.0)  # 攝影機都看向兩人中間

def screen_x(point, cam, target):
    """point 在畫面上偏左（負）還是偏右（正）"""
    fx, fy = target[0] - cam[0], target[1] - cam[1]
    rx, ry = fy, -fx                    # 攝影機的右手邊
    return (point[0] - cam[0]) * rx + (point[1] - cam[1]) * ry

def side_of_line(cam):
    """攝影機在 A→B 這條線的哪一側"""
    cross = (B[0] - A[0]) * (cam[1] - A[1]) - (B[1] - A[1]) * (cam[0] - A[0])
    return "近側" if cross < 0 else "遠側"

cameras = {
    "1 號：正面的雙人鏡頭": (1.0, -3.0),
    "2 號：越過小宇的肩膀": (-0.6, -1.2),
    "3 號：越過社長的肩膀": (2.6, -1.2),
    "4 號：繞到另一邊": (1.0, 3.0),
}
for name, cam in cameras.items():
    xa, xb = screen_x(A, cam, TARGET), screen_x(B, cam, TARGET)
    left = "小宇在左、社長在右" if xa < xb else "社長在左、小宇在右"
    print(f"{name}（{side_of_line(cam)}）→ {left}")

print()
# 一個人從左走到右，兩側的攝影機看到的方向相反
start, end = (0.0, 0.0), (2.0, 0.0)
for name, cam in (("近側的攝影機", (1.0, -3.0)), ("遠側的攝影機", (1.0, 3.0))):
    x0, x1 = screen_x(start, cam, TARGET), screen_x(end, cam, TARGET)
    print(f"{name}：畫面上是{'由左往右' if x1 > x0 else '由右往左'}走")
