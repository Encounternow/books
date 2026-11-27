"""把練習資料集 stickerlab_events.csv 匯入你自己的 PostHog 專案。

用法（在終端機）：
    pip install posthog
    export POSTHOG_TOKEN=phc_你的專案金鑰          # Windows PowerShell：$env:POSTHOG_TOKEN="phc_..."
    export POSTHOG_HOST=https://us.i.posthog.com    # 如果你選的是歐洲區，改成 https://eu.i.posthog.com
    python import_to_posthog.py --dry-run           # 先看看會送出什麼，不會真的送
    python import_to_posthog.py                     # 真的匯入（約 1 萬 1 千筆，幾分鐘）

說明：
- 原始資料的日期是 2026-09-07 到 2026-11-01。PostHog 規定「歷史匯入」的事件
  至少要比現在早 48 小時，所以程式會把日期整週平移，讓最後一天落在 3～10 天前。
  星期幾不變，圖形的形狀也不變，只是日期換了。
- 每個事件都會多一個屬性 dataset = stickerlab。免費方案只有一個專案，
  練習資料會和你自己網站的資料放在一起，用這個屬性就能分開看。
- 請只匯入一次。匯入兩次，所有數字都會變兩倍（那就只好開一個新專案重來）。
"""
import csv
import os
import random
import sys
import uuid
from datetime import datetime, timedelta, timezone
from pathlib import Path

CSV_PATH = Path(__file__).with_name("stickerlab_events.csv")
SITE = "https://stickerlab.example"
REFERRER = {  # 來源 → 從哪個網站點進來
    "google": "www.google.com",
    "instagram": "l.instagram.com",
    "line": "line.me",
    "youtube": "www.youtube.com",
    "direct": "$direct",
}


def uuid7(dt):
    """依照時間產生 UUIDv7，PostHog 用它當 session id。"""
    ms = int(dt.timestamp() * 1000)
    rand = random.getrandbits(74)
    value = (ms & ((1 << 48) - 1)) << 80
    value |= 0x7 << 76                      # 版本 7
    value |= ((rand >> 62) & 0xFFF) << 64   # 12 bits 亂數
    value |= 0b10 << 62                     # variant
    value |= rand & ((1 << 62) - 1)         # 62 bits 亂數
    return str(uuid.UUID(int=value))


def load_rows():
    with CSV_PATH.open(encoding="utf-8") as f:
        return list(csv.DictReader(f))


def main():
    dry_run = "--dry-run" in sys.argv
    rows = load_rows()

    # 1. 算出要平移幾週：讓最後一個事件落在「現在」的 3～10 天前
    last = datetime.fromisoformat(rows[-1]["timestamp"])
    target = datetime.now(timezone.utc) - timedelta(days=3)
    weeks = (target - last).days // 7
    shift = timedelta(weeks=weeks)
    print(f"共 {len(rows)} 筆事件，日期往後平移 {weeks} 週")

    # 2. 每個 session 給一個 UUIDv7（用那個 session 第一個事件的時間）
    session_ids = {}
    for r in rows:
        if r["session_id"] not in session_ids:
            t = datetime.fromisoformat(r["timestamp"]) + shift
            session_ids[r["session_id"]] = uuid7(t)

    if not dry_run:
        from posthog import Posthog
        token = os.environ.get("POSTHOG_TOKEN")
        if not token:
            sys.exit("請先設定環境變數 POSTHOG_TOKEN（專案設定頁的 Project token，phc_ 開頭）")
        host = os.environ.get("POSTHOG_HOST", "https://us.i.posthog.com")
        client = Posthog(token, host=host, historical_migration=True)

    # 3. 一筆一筆轉成 PostHog 的事件格式
    for i, r in enumerate(rows):
        t = datetime.fromisoformat(r["timestamp"]) + shift
        props = {
            "dataset": "stickerlab",  # 標記：這是練習資料，跟你自己網站的資料分得開
            "$session_id": session_ids[r["session_id"]],
            "$device_type": "Mobile" if r["device"] == "mobile" else "Desktop",
        }
        if r["page"]:
            props["$current_url"] = SITE + r["page"]
            props["$pathname"] = r["page"]
            props["$host"] = "stickerlab.example"
        if r["source"]:  # 只有第一次進站的事件帶來源
            props["$referring_domain"] = REFERRER[r["source"]]
            if r["source"] != "direct":
                props["utm_source"] = r["source"]
        for key in ("style", "plan"):
            if r[key]:
                props[key] = r[key]
        if r["amount"]:
            props["amount"] = int(r["amount"])
        if r["event"] == "signed_up":
            # 註冊時把來源與裝置記到「人」身上，之後做分群用得到
            props["$set"] = {"device": r["device"]}
            props["$set_once"] = {"first_source": r["source"], "signup_date": t.date().isoformat()}
        if r["event"] == "payment_completed":
            props["$set"] = {"plan": r["plan"], "is_paying": True}

        if dry_run:
            if i < 5:
                print(r["event"], r["distinct_id"], t.isoformat(), props)
            continue
        client.capture(r["event"], distinct_id=r["distinct_id"], properties=props, timestamp=t)
        if i % 1000 == 0:
            print(f"已送出 {i} 筆…")

    if dry_run:
        print(f"（試跑）以上是前 5 筆，總共會送出 {len(rows)} 筆。拿掉 --dry-run 就會真的匯入。")
    else:
        client.shutdown()  # 等所有事件送完再結束
        print("完成！約 5～10 分鐘後可以在 PostHog 的 Activity 頁看到資料。")


if __name__ == "__main__":
    main()
