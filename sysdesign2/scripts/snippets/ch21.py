import random
random.seed(12)

# 一、保留座位：先佔住、限時付款、逾時自動放回
seats = {f"{row}{col}": {"state": "空", "by": None, "until": 0} for row in (12, 13) for col in "ABC"}

def hold(seat, who, now, ttl=600):
    s = seats[seat]
    if s["state"] == "保留" and now >= s["until"]:      # 上一個人逾時了，放回去
        s.update(state="空", by=None)
    if s["state"] != "空":
        return f"{who} 想選 {seat}：失敗（{s['state']}中，{s['by']}）"
    s.update(state="保留", by=who, until=now + ttl)
    return f"{who} 想選 {seat}：保留成功，請在 {ttl // 60} 分鐘內付款"

def pay(seat, who, now):
    s = seats[seat]
    if s["state"] == "保留" and s["by"] == who and now < s["until"]:
        s.update(state="已售")
        return f"{who} 付款：{seat} 出票"
    return f"{who} 付款：失敗，保留已失效"

print(hold("12A", "小華", now=0))
print(hold("12A", "小美", now=5))
print(pay("12A", "小華", now=300))
print(hold("12B", "小安", now=10))
print(pay("12B", "小安", now=700))                  # 超過 10 分鐘
print(hold("12B", "小美", now=705))

# 二、航空公司為什麼敢超賣：180 個座位，每位旅客有 8% 的機率不出現
def simulate(sold, seats=180, no_show=0.08, flights=20_000):
    bumped_flights = empty = 0
    for _ in range(flights):
        showed = sum(random.random() > no_show for _ in range(sold))
        bumped_flights += showed > seats
        empty += max(0, seats - showed)
    return bumped_flights / flights, empty / flights

print("賣出張數  有人上不了飛機的班次  平均空位")
for sold in (180, 186, 190, 194, 198):
    p, e = simulate(sold)
    print(f"{sold:>6}   {p:>14.1%}   {e:>10.1f}")
