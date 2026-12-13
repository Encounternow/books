# 時間碼：時:分:秒:格

def to_frames(tc, fps):
    h, m, s, f = (int(x) for x in tc.split(":"))
    return ((h * 60 + m) * 60 + s) * fps + f

def to_tc(frames, fps):
    s, f = divmod(frames, fps)
    m, s = divmod(s, 60)
    h, m = divmod(m, 60)
    return f"{h:02}:{m:02}:{s:02}:{f:02}"

FPS = 30
print(to_tc(100, FPS), "← 第 100 格")
print(to_tc(5432, FPS), "← 第 5432 格")
print(to_frames("00:10:00:00", FPS), "格 ← 十分鐘")

# 初剪的清單：（素材, 入點, 出點）
cuts = [
    ("A001 教室外觀", "00:00:12:10", "00:00:16:10"),
    ("A004 走進教室", "00:01:03:00", "00:01:07:20"),
    ("A010 訪談社長", "00:04:30:05", "00:04:52:00"),
    ("A015 機器人特寫", "00:00:08:00", "00:00:11:15"),
    ("A010 訪談社長", "00:07:10:00", "00:07:28:10"),
]
position = 0
print("\n時間軸位置    素材              長度")
for name, tc_in, tc_out in cuts:
    length = to_frames(tc_out, FPS) - to_frames(tc_in, FPS)
    print(f"{to_tc(position, FPS)}  {name:<12} {length / FPS:>5.1f} 秒")
    position += length
print(f"{to_tc(position, FPS)}  （結尾）合計 {position / FPS:.1f} 秒")

footage_minutes = 25
print(f"\n素材 {footage_minutes} 分鐘，成品 {position / FPS / 60:.1f} 分鐘，"
      f"拍攝比約 {footage_minutes * 60 / (position / FPS):.0f}：1")
