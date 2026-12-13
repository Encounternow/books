# 麥克風的距離、聲音檔的大小、聲音的延遲
import math

print("麥克風離嘴巴越遠，人聲越小（環境的噪音不會跟著變小）：")
near = 0.2
for d in (0.2, 0.4, 0.8, 1.6, 3.2):
    db = 20 * math.log10(near / d)
    print(f"  {d:.1f} 公尺：{db:>5.0f} 分貝，聲音的幅度剩下 {near / d:.0%}")

print("\n聲音檔的大小（不壓縮）：")
for rate, bits, ch, name in ((48000, 24, 1, "48 kHz、24 位元、單聲道"),
                             (48000, 24, 2, "48 kHz、24 位元、立體聲"),
                             (48000, 32, 1, "48 kHz、32 位元浮點、單聲道")):
    mb_min = rate * bits / 8 * ch * 60 / 1e6
    print(f"  {name}：每分鐘 {mb_min:.1f} MB，一小時 {mb_min * 60 / 1000:.2f} GB")

print("\n聲音每秒走約 343 公尺。離得遠，聲音會比畫面晚到：")
fps = 30
for d in (1, 3, 10, 34, 100):
    ms = d / 343 * 1000
    print(f"  {d:>3} 公尺：晚 {ms:>5.1f} 毫秒 ＝ {ms / 1000 * fps:.1f} 格")
