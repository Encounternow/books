# 旁白要唸多久？要拍多少素材？

CHARS_PER_SECOND = 4      # 一般的旁白速度，請自己唸一次計時來修正

narration = [
    ("開場", "每個星期三放學後，這間教室會傳出奇怪的聲音。"),
    ("介紹", "這是我們學校的機器人社。十二個人，三台機器人，"
             "還有一場下個月的比賽。"),
    ("轉折", "但是在比賽前兩週，最重要的那台機器人壞了。"),
]
total = 0
print("旁白的長度：")
for name, text in narration:
    seconds = len(text) / CHARS_PER_SECOND
    total += seconds
    print(f"  {name}：{len(text):>2} 個字 → 約 {seconds:>4.1f} 秒")
print(f"  合計約 {total:.0f} 秒")

# 鏡頭表：（說明, 成品裡預計用幾秒, 預計拍幾次, 每次錄幾秒）
shots = [
    ("教室外觀", 4, 2, 15),
    ("社員走進教室", 5, 3, 20),
    ("機器人特寫", 6, 4, 20),
    ("訪談社長", 40, 1, 600),
    ("除錯的過程", 20, 1, 900),
    ("測試成功的反應", 8, 1, 300),
]
used = sum(s[1] for s in shots)
recorded = sum(s[2] * s[3] for s in shots)
print(f"\n成品預計 {used} 秒，要錄的素材約 {recorded / 60:.0f} 分鐘")
print(f"拍攝比約 {recorded / used:.0f}：1")
mbps = 50
print(f"用 {mbps} Mbps 錄，素材約 {recorded * mbps / 8 / 1000:.1f} GB")

setup_minutes = 10        # 每換一個鏡位：搬器材、構圖、測試
shooting = sum(s[2] * s[3] for s in shots) / 60
print(f"換 {len(shots)} 次鏡位約 {len(shots) * setup_minutes} 分鐘，"
      f"加上錄影 {shooting:.0f} 分鐘，"
      f"至少要排 {(len(shots) * setup_minutes + shooting) / 60:.1f} 小時")
