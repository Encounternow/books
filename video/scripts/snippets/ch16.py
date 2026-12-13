# 分貝、音量和正規化
import math

def db_to_ratio(db):
    return 10 ** (db / 20)

def ratio_to_db(ratio):
    return 20 * math.log10(ratio)

print("分貝是「幾倍」的另一種寫法：")
for db in (6, 0, -6, -12, -20, -40):
    print(f"  {db:>+4} dB → 幅度 {db_to_ratio(db):.2f} 倍")

# 用數字做一段假的錄音：前半段小聲，後半段大聲
samples = [0.05 * math.sin(i / 5) for i in range(500)]
samples += [0.4 * math.sin(i / 5) for i in range(500)]

peak = max(abs(s) for s in samples)
rms = math.sqrt(sum(s * s for s in samples) / len(samples))
print(f"\n這段錄音：峰值 {ratio_to_db(peak):.1f} dBFS，"
      f"平均（RMS）{ratio_to_db(rms):.1f} dBFS")

target_peak = -1.0
gain = target_peak - ratio_to_db(peak)
print(f"把峰值拉到 {target_peak} dBFS：整段加 {gain:.1f} dB，"
      f"也就是乘以 {db_to_ratio(gain):.2f}")
louder = [s * db_to_ratio(gain) for s in samples]
print(f"  調整後最大值 {max(abs(s) for s in louder):.2f}（超過 1.00 就會破音）")

print("\n人聲和配樂：")
voice, music = -12, -30
print(f"  人聲 {voice} dB、配樂 {music} dB，配樂的幅度是人聲的 "
      f"{db_to_ratio(music - voice):.0%}")
too_loud = -15
print(f"  如果配樂開到 {too_loud} dB，就是人聲的 "
      f"{db_to_ratio(too_loud - voice):.0%}，會蓋住說話")
