# 事件溯源：不存「現在的餘額」，只存「發生過的事」；現在的狀態是算出來的
events = [
    {"seq": 1, "type": "儲值", "who": "小美", "amount": 300},
    {"seq": 2, "type": "下單", "who": "小美", "amount": 80, "order": "A1"},
    {"seq": 3, "type": "下單", "who": "小美", "amount": 75, "order": "A2"},
    {"seq": 4, "type": "取消", "who": "小美", "amount": 75, "order": "A2"},
    {"seq": 5, "type": "儲值", "who": "小華", "amount": 100},
    {"seq": 6, "type": "下單", "who": "小華", "amount": 80, "order": "B1"},
]

def balance_view(events):                 # 讀取模型一：每個人的餘額
    view = {}
    for e in events:
        sign = +1 if e["type"] in ("儲值", "取消") else -1
        view[e["who"]] = view.get(e["who"], 0) + sign * e["amount"]
    return view

def order_view(events):                   # 讀取模型二：有效的訂單（同一批事件，另一種看法）
    orders = {}
    for e in events:
        if e["type"] == "下單":
            orders[e["order"]] = e["who"]
        elif e["type"] == "取消":
            orders.pop(e["order"], None)
    return orders

print("現在的餘額：", balance_view(events))
print("有效的訂單：", order_view(events))
print("第 3 件事發生之後的餘額：", balance_view(events[:3]), "← 可以回到任何一個時間點")

# Outbox：訂單和「要發出去的事件」寫在同一個交易裡，再由另一支程式搬去訊息系統
outbox = [{"id": 1, "event": "訂單A1已成立", "sent": False}, {"id": 2, "event": "訂單B1已成立", "sent": False}]
published, seen = [], set()
def relay(crash_after=None):
    for row in outbox:
        if row["sent"]:
            continue
        published.append(row["event"])    # 先發出去
        if crash_after == row["id"]:
            return "當機"                  # 還來不及標記就當機了
        row["sent"] = True
relay(crash_after=1); relay()             # 第一次當機，重跑一次
print("訊息系統收到：", published, "← 有重複")
print("消費者用事件編號去重複之後：", [e for e in published if not (e in seen or seen.add(e))])
