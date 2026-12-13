# 字幕檢查、SRT 格式、輸出的檔案大小

MAX_PER_LINE = 16      # 每行的字數上限（常見的做法，依平台和觀眾調整）
MAX_PER_SECOND = 8     # 每秒的字數上限

subs = [
    (1.0, 3.5, "每個星期三放學後"),
    (3.5, 6.0, "這間教室會傳出奇怪的聲音"),
    (6.2, 7.0, "這是我們學校的機器人社，十二個人，三台機器人"),
    (7.2, 10.0, "還有一場下個月的比賽"),
]

def stamp(t):
    ms = round(t * 1000)
    h, ms = divmod(ms, 3_600_000)
    m, ms = divmod(ms, 60_000)
    s, ms = divmod(ms, 1000)
    return f"{h:02}:{m:02}:{s:02},{ms:03}"

print("檢查：")
for i, (start, end, text) in enumerate(subs, 1):
    rate = len(text) / (end - start)
    problems = []
    if len(text) > MAX_PER_LINE:
        problems.append(f"太長（{len(text)} 字）")
    if rate > MAX_PER_SECOND:
        problems.append(f"太快（每秒 {rate:.0f} 字）")
    print(f"  第 {i} 句：{'、'.join(problems) or '可以'}")

print("\nSRT 檔的樣子：")
for i, (start, end, text) in enumerate(subs[:2], 1):
    print(i)
    print(f"{stamp(start)} --> {stamp(end)}")
    print(text)
    print()

print("輸出的檔案大小＝位元率 × 時間：")
minutes = 5
upload_mbps = 20
for name, mbps in (("1080p", 8), ("1080p 高影格率", 12), ("4K", 40)):
    mb = (mbps + 0.32) * 60 * minutes / 8      # 加上聲音約 320 kbps
    upload = mb * 8 / upload_mbps / 60
    print(f"  {name:<10} {mbps:>2} Mbps × {minutes} 分鐘 ≈ {mb:>5.0f} MB，"
          f"用 {upload_mbps} Mbps 上傳約 {upload:.0f} 分鐘")
