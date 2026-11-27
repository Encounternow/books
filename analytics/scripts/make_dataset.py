"""產生《看懂使用者行為》的練習資料集：虛構的「貼圖工坊 StickerLab」網站 8 週事件紀錄。

固定亂數種子，每次跑出來的資料都一樣，書裡的數字才對得起來。
輸出：src/data/stickerlab_events.csv
"""
import csv
import random
from datetime import datetime, timedelta, timezone
from pathlib import Path

random.seed(20260907)
TZ = timezone(timedelta(hours=8))
START = datetime(2026, 9, 7, tzinfo=TZ)  # 星期一
DAYS = 56                                 # 8 週，到 2026-11-01（星期日）
END = START + timedelta(days=DAYS)

SOURCES = ["google", "instagram", "line", "youtube", "direct"]
SOURCE_W = [0.30, 0.30, 0.15, 0.10, 0.15]
P_MOBILE = {"google": 0.50, "instagram": 0.88, "line": 0.80, "youtube": 0.62, "direct": 0.45}
P_SIGNUP = {"google": 0.30, "instagram": 0.11, "line": 0.24, "youtube": 0.17, "direct": 0.28}
LANDING = {"google": "/", "instagram": "/gallery", "line": "/", "youtube": "/", "direct": "/"}
STYLES = ["可愛", "像素", "水彩", "Q版", "復古"]
STYLE_W = [0.35, 0.2, 0.15, 0.2, 0.1]
BUG_START = START + timedelta(days=28)   # 10/5 改版，手機付款頁壞掉
BUG_END = START + timedelta(days=42)     # 10/19 修好

rows = []
session_no = 0
visitor_no = 0


def new_session():
    global session_no
    session_no += 1
    return f"s{session_no:05d}"


def add(t, uid, event, sid, page="", source="", device="", style="", plan="", amount=""):
    if t >= END:
        return
    rows.append([t, uid, event, sid, page, source, device, style, plan, amount])


def rand_time(day_start):
    # 晚上比較多人：8 點到 23 點的機率較高
    hour = random.choices(range(24), weights=[1, 1, 1, 1, 1, 1, 2, 3, 4, 4, 4, 5, 6, 5, 5, 5, 6, 7, 8, 9, 10, 10, 8, 4])[0]
    return day_start + timedelta(hours=hour, minutes=random.randint(0, 59), seconds=random.randint(0, 59))


def return_sessions(uid, device, first_day, paid_at):
    """活躍使用者之後幾週回來做貼圖。付費的人回來機率高很多。"""
    week = 1
    cal_week0 = first_day - timedelta(days=first_day.weekday())  # 該週的星期一
    while True:
        wk_start = cal_week0 + timedelta(days=7 * week)
        if wk_start >= END:
            break
        paid = paid_at is not None and paid_at < wk_start
        if paid:
            p = max(0.62, 0.80 - 0.03 * week)
        else:
            p = max(0.10, 0.36 * (0.72 ** (week - 1)))
        if random.random() < p:
            for _ in range(random.choices([1, 2, 3], weights=[6, 3, 1])[0]):
                t = rand_time(wk_start + timedelta(days=random.randint(0, 6)))
                sid = new_session()
                add(t, uid, "$pageview", sid, "/editor", "", device)
                for k in range(random.choices([1, 2, 3, 4, 5], weights=[3, 3, 2, 1, 1])[0]):
                    t += timedelta(seconds=random.randint(20, 240))
                    add(t, uid, "sticker_generated", sid, "/editor", "", device,
                        random.choices(STYLES, STYLE_W)[0])
        week += 1


def visitor(day_index, source):
    global visitor_no
    visitor_no += 1
    uid = f"u{visitor_no:05d}"
    day = START + timedelta(days=day_index)
    device = "mobile" if random.random() < P_MOBILE[source] else "desktop"
    t = rand_time(day)
    sid = new_session()
    add(t, uid, "$pageview", sid, LANDING[source], source, device)
    # 第一次來：隨便逛
    if random.random() < 0.40:
        t += timedelta(seconds=random.randint(10, 90))
        add(t, uid, "$pageview", sid, "/gallery" if LANDING[source] == "/" else "/", source, device)
    looked_pricing = random.random() < 0.30
    if looked_pricing:
        t += timedelta(seconds=random.randint(10, 120))
        add(t, uid, "$pageview", sid, "/pricing", source, device)
        # 看完價格頁：有些人直接離開，有些人回首頁或去範例
        r = random.random()
        if r < 0.25:
            t += timedelta(seconds=random.randint(5, 60))
            add(t, uid, "$pageview", sid, "/", source, device)
        elif r < 0.40:
            t += timedelta(seconds=random.randint(5, 60))
            add(t, uid, "$pageview", sid, "/gallery", source, device)

    p_signup = P_SIGNUP[source] * (1.25 if looked_pricing else 1.0)
    if random.random() >= p_signup:
        return
    # 註冊：大多當場，少數隔幾天才回來
    if random.random() < 0.8:
        t += timedelta(seconds=random.randint(20, 180))
    else:
        t = rand_time(day + timedelta(days=random.randint(1, 3)))
        sid = new_session()
        add(t, uid, "$pageview", sid, "/", "direct", device)
    add(t, uid, "signed_up", sid, "", source, device)

    # 啟用：第一次做出貼圖
    p_act = 0.60 if device == "desktop" else 0.50
    if random.random() >= p_act:
        return
    t += timedelta(seconds=random.randint(30, 300))
    add(t, uid, "$pageview", sid, "/editor", "", device)
    first_day = t.replace(hour=0, minute=0, second=0)
    for k in range(random.choices([1, 2, 3, 4], weights=[3, 3, 2, 2])[0]):
        t += timedelta(seconds=random.randint(20, 200))
        add(t, uid, "sticker_generated", sid, "/editor", "", device, random.choices(STYLES, STYLE_W)[0])

    paid_at = None
    if random.random() < 0.30:
        # 開始結帳：當天或 10 天內
        if random.random() < 0.5:
            t += timedelta(seconds=random.randint(30, 300))
        else:
            today = t.replace(hour=0, minute=0, second=0)
            t = rand_time(today + timedelta(days=random.randint(1, 10)))
            sid = new_session()
            add(t, uid, "$pageview", sid, "/editor", "", device)
        add(t, uid, "$pageview", sid, "/pricing", "", device)
        plan = "monthly" if random.random() < 0.8 else "yearly"
        t += timedelta(seconds=random.randint(10, 90))
        add(t, uid, "$pageview", sid, "/checkout", "", device, "", plan)
        add(t + timedelta(seconds=1), uid, "checkout_started", sid, "/checkout", "", device, "", plan)
        if device == "mobile" and BUG_START <= t < BUG_END:
            p_pay = 0.08
        else:
            p_pay = 0.62 if device == "desktop" else 0.55
        if random.random() < p_pay:
            t += timedelta(seconds=random.randint(30, 200))
            amount = "149" if plan == "monthly" else "1490"
            add(t, uid, "payment_completed", sid, "/checkout", "", device, "", plan, amount)
            paid_at = t
        else:
            # 結帳失敗的手機使用者，在 bug 期間會狂按付款鈕
            if device == "mobile" and BUG_START <= t < BUG_END and random.random() < 0.9:
                for _ in range(random.randint(2, 6)):
                    t += timedelta(seconds=random.randint(2, 20))
                    add(t, uid, "$rageclick", sid, "/checkout", "", device)
    return_sessions(uid, device, first_day, paid_at)


for d in range(DAYS):
    weekday = (START + timedelta(days=d)).weekday()  # 0=一
    base = 40 * (1 + 0.012 * d) * (1.25 if weekday >= 5 else 1.0)
    n = max(0, int(random.gauss(base, base ** 0.5)))
    for _ in range(n):
        visitor(d, random.choices(SOURCES, SOURCE_W)[0])
    # 10/7–10/9：有 YouTuber 介紹，YouTube 流量暴增
    if 30 <= d <= 32:
        for _ in range([170, 90, 40][d - 30]):
            visitor(d, "youtube")

rows.sort(key=lambda r: (r[0], r[1]))
out = Path(__file__).resolve().parent.parent / "src" / "data" / "stickerlab_events.csv"
with out.open("w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["timestamp", "date", "week", "distinct_id", "event", "session_id",
                "page", "source", "device", "style", "plan", "amount"])
    for t, uid, ev, sid, page, src, dev, style, plan, amount in rows:
        week = (t - START).days // 7 + 1
        w.writerow([t.isoformat(), t.date().isoformat(), week, uid, ev, sid, page, src, dev, style, plan, amount])
print(f"{len(rows)} 列事件、{visitor_no} 位訪客 → {out}")
