"""從練習資料集算出書中引用的所有數字（作者驗算用）。"""
import csv
from collections import defaultdict, Counter
from datetime import date, datetime
from pathlib import Path

P = Path(__file__).resolve().parent.parent / "src" / "data" / "stickerlab_events.csv"
rows = list(csv.DictReader(P.open(encoding="utf-8")))
START = date(2026, 9, 7)
print("events", len(rows))
print("event counts", Counter(r["event"] for r in rows))

users = {}
first = defaultdict(dict)  # uid -> event -> first ts
for r in rows:
    u = r["distinct_id"]
    if u not in users:
        users[u] = {"source": r["source"], "device": r["device"], "first_date": r["date"]}
    if r["event"] not in first[u]:
        first[u][r["event"]] = r
print("visitors", len(users))

# --- Trends ---
daily_uv = defaultdict(set)
daily = defaultdict(Counter)
weekly = defaultdict(Counter)
weekly_uv = defaultdict(set)
for r in rows:
    daily_uv[r["date"]].add(r["distinct_id"])
    daily[r["date"]][r["event"]] += 1
    weekly[int(r["week"])][r["event"]] += 1
    if r["event"] == "$pageview":
        weekly_uv[int(r["week"])].add(r["distinct_id"])
print("\nweek | uv | pageviews | signups | stickers | checkout | pay")
for w in range(1, 9):
    c = weekly[w]
    print(w, len(weekly_uv[w]), c["$pageview"], c["signed_up"], c["sticker_generated"], c["checkout_started"], c["payment_completed"])
print("\nfirst 7 days daily stickers:", [daily[d]["sticker_generated"] for d in sorted(daily)[:7]])
print("first 7 days daily uv:", [len(daily_uv[d]) for d in sorted(daily_uv)[:7]])
print("first 7 days dates:", sorted(daily)[:7])
top = sorted(daily_uv, key=lambda d: -len(daily_uv[d]))[:5]
print("peak uv days", [(d, len(daily_uv[d])) for d in top])
print("10/5..10/9 uv", [(d, len(daily_uv[d])) for d in sorted(daily_uv) if "2026-10-04" <= d <= "2026-10-10"])

# weekly payments by device
wp = defaultdict(Counter); wc = defaultdict(Counter)
for r in rows:
    if r["event"] == "payment_completed":
        wp[int(r["week"])][r["device"]] += 1
    if r["event"] == "checkout_started":
        wc[int(r["week"])][r["device"]] += 1
print("\nweek: checkout(m/d) pay(m/d)")
for w in range(1, 9):
    print(w, wc[w]["mobile"], wc[w]["desktop"], wp[w]["mobile"], wp[w]["desktop"])
print("rageclick by week", Counter(int(r["week"]) for r in rows if r["event"] == "$rageclick"),
      "total", sum(1 for r in rows if r["event"] == "$rageclick"),
      "users", len({r["distinct_id"] for r in rows if r["event"] == "$rageclick"}))

# --- Funnel ---
steps = ["$pageview", "signed_up", "sticker_generated", "checkout_started", "payment_completed"]


def funnel(uids):
    out = []
    for i in range(len(steps)):
        out.append(sum(1 for u in uids if all(s in first[u] for s in steps[: i + 1])))
    return out


allu = list(users)
f = funnel(allu)
print("\nfunnel all", f, [round(f[i] / f[i - 1] * 100, 1) if i else 100 for i in range(5)], "overall", round(f[-1] / f[0] * 100, 2))
for s in ["google", "instagram", "line", "youtube", "direct"]:
    uu = [u for u in allu if users[u]["source"] == s]
    f = funnel(uu)
    print(s, f, "signup%", round(f[1] / f[0] * 100, 1), "pay% of visit", round(f[4] / f[0] * 100, 2))
for d in ["mobile", "desktop"]:
    uu = [u for u in allu if users[u]["device"] == d]
    f = funnel(uu)
    print(d, f, [round(f[i] / f[i - 1] * 100, 1) if i else 100 for i in range(5)])
# check order & window
bad = 0
for u in allu:
    ts = [first[u][s]["timestamp"] for s in steps if s in first[u]]
    if ts != sorted(ts):
        bad += 1
print("order violations", bad)

# --- Cohorts ---
paid = [u for u in allu if "payment_completed" in first[u]]
signed = [u for u in allu if "signed_up" in first[u]]
oct_signed = [u for u in signed if first[u]["signed_up"]["date"] >= "2026-10-01"]
print("\npaid", len(paid), "signed", len(signed), "oct signups", len(oct_signed),
      "google visitors", sum(1 for u in allu if users[u]["source"] == "google"))
print("source of visitors", Counter(users[u]["source"] for u in allu))
print("device of visitors", Counter(users[u]["device"] for u in allu))
print("paid by device", Counter(users[u]["device"] for u in paid), "paid by source", Counter(users[u]["source"] for u in paid))
print("plans", Counter(r["plan"] for r in rows if r["event"] == "payment_completed"),
      "revenue", sum(int(r["amount"]) for r in rows if r["event"] == "payment_completed"))

# --- Retention: cohort = signup week, return = sticker_generated in week N ---
active_weeks = defaultdict(set)
for r in rows:
    if r["event"] == "sticker_generated":
        active_weeks[r["distinct_id"]].add(int(r["week"]))


def retention(uids, label):
    print(f"\nretention {label}")
    by = defaultdict(list)
    for u in uids:
        by[int(first[u]["signed_up"]["week"])].append(u)
    totals = defaultdict(lambda: [0, 0])
    for w in range(1, 9):
        us = by[w]
        line = []
        for n in range(0, 9 - w):
            k = sum(1 for u in us if (w + n) in active_weeks.get(u, set()))
            line.append(f"{k}({round(k / len(us) * 100) if us else 0}%)")
            totals[n][0] += k; totals[n][1] += len(us)
        print(f"W{w} n={len(us)}:", " ".join(line))
    print("weighted avg:", [f"{n}:{round(a / b * 100, 1)}%" for n, (a, b) in sorted(totals.items())])


retention(signed, "all signups")
retention([u for u in signed if u in set(paid)], "paid")
retention([u for u in signed if u not in set(paid)], "not paid")
act = [u for u in signed if "sticker_generated" in first[u]]
retention([u for u in act if u not in set(paid)], "activated not paid")

# --- Lifecycle (weekly, event = sticker_generated) ---
print("\nlifecycle week: new returning resurrecting dormant")
for w in range(1, 9):
    new = ret = res = dor = 0
    for u, ws in active_weeks.items():
        firstw = min(ws)
        if w in ws:
            if firstw == w:
                new += 1
            elif (w - 1) in ws:
                ret += 1
            else:
                res += 1
        elif (w - 1) in ws:
            dor += 1
    print(w, new, ret, res, dor)

# --- Paths: what next after /pricing (within session) ---
by_sess = defaultdict(list)
for r in rows:
    by_sess[r["session_id"]].append(r)
after = Counter()
for s, evs in by_sess.items():
    pvs = [e for e in evs if e["event"] == "$pageview" or e["event"] == "signed_up"]
    for i, e in enumerate(pvs):
        if e["event"] == "$pageview" and e["page"] == "/pricing":
            nxt = pvs[i + 1] if i + 1 < len(pvs) else None
            after["(離開)" if nxt is None else (nxt["page"] if nxt["event"] == "$pageview" else "signed_up")] += 1
print("\nafter /pricing", after.most_common(), sum(after.values()))

# --- sessions & bounce ---
bounce = sum(1 for s, evs in by_sess.items() if len(evs) == 1 and evs[0]["event"] == "$pageview")
print("sessions", len(by_sess), "single-pageview sessions", bounce, round(bounce / len(by_sess) * 100, 1))
landing = Counter(evs[0]["page"] for evs in by_sess.values())
print("landing pages", landing)
style = Counter(r["style"] for r in rows if r["event"] == "sticker_generated")
print("styles", style)
hours = Counter(int(r["timestamp"][11:13]) for r in rows if r["event"] == "sticker_generated")
print("top hours", hours.most_common(4))
