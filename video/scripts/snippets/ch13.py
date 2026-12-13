# 縮時攝影：間隔、拍多久、成品多長

def timelapse(interval_s, real_minutes, fps=30):
    frames = real_minutes * 60 / interval_s
    return frames, frames / fps, interval_s * fps

plans = [
    ("雲的流動", 3, 20),
    ("日落", 2, 40),
    ("城市入夜", 5, 120),
    ("教室佈置", 10, 180),
    ("豆芽發芽（三天）", 600, 3 * 24 * 60),
]
print("  題材               間隔    實際時間   張數   成品    加速")
for name, interval, minutes in plans:
    frames, clip, speed = timelapse(interval, minutes)
    real = f"{minutes} 分" if minutes < 600 else f"{minutes / 60:.0f} 小時"
    print(f"  {name:<12} {interval:>4} 秒  {real:>8}  {frames:>5.0f}  "
          f"{clip:>5.1f} 秒  {speed:>6.0f} 倍")

# 反過來算：我想要 10 秒的成品
want_seconds, fps = 10, 30
need = want_seconds * fps
print(f"\n想要 {want_seconds} 秒的成品（每秒 {fps} 格）需要 {need} 張：")
for minutes in (10, 30, 60, 180):
    print(f"  事件持續 {minutes:>3} 分鐘 → 每 {minutes * 60 / need:.0f} 秒拍一張")

print(f"\n{need} 張，每張 8 MB，約 {need * 8 / 1000:.1f} GB")
