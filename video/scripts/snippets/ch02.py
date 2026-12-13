# 影格率、快門角度、慢動作與燈光閃爍

def shutter_time(fps, angle=180):
    """快門角度 360 度＝整格都在曝光；180 度＝半格"""
    return angle / 360 / fps

print("180 度快門（每格曝光半格的時間）：")
for fps in (24, 25, 30, 50, 60, 120):
    print(f"  {fps:>3} 格／秒 → 快門 1/{round(1 / shutter_time(fps))} 秒")

# 一顆球 2 秒橫越 1920 像素寬的畫面
speed = 1920 / 2
fps = 24
gap = speed / fps
print(f"\n球每秒移動 {speed:.0f} 像素，每格之間前進 {gap:.0f} 像素")
print("  角度   快門      每格的拖影   拖影佔間距")
for angle in (360, 180, 90, 45):
    t = shutter_time(fps, angle)
    blur = speed * t
    print(f"  {angle:>3} 度  1/{round(1 / t):<5} {blur:>6.1f} 像素   {blur / gap:>5.0%}")

print("\n慢動作：拍攝的格數 ÷ 播放的格數")
for shoot, play in ((60, 30), (60, 24), (120, 30), (120, 24), (240, 30)):
    factor = shoot / play
    print(f"  拍 {shoot:>3}、播 {play} → 慢 {factor:g} 倍，"
          f"0.5 秒的跳躍變成 {0.5 * factor:g} 秒")

print("\n燈光閃爍：燈每秒亮暗的次數是電源頻率的兩倍")
for mains in (60, 50):
    pulses = mains * 2
    print(f"  {mains} Hz 的電源（每秒 {pulses} 次）：")
    for denom in (50, 60, 100, 120, 250):
        n = pulses / denom
        ok = abs(n - round(n)) < 0.01 and n >= 1
        print(f"    快門 1/{denom:<3} 涵蓋 {n:>4.2f} 次 → "
              f"{'安全' if ok else '可能閃爍'}")
