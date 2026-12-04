import json

# 同一筆訂單的兩種存法
# 一、關聯式：拆成三張表，用編號連起來
students = {1: {"name": "小華", "class": "六年三班"}}
orders = {101: {"student_id": 1, "date": "2026-12-04"}}
order_items = [{"order_id": 101, "dish": "雞腿飯", "price": 80, "qty": 1},
               {"order_id": 101, "dish": "紅茶", "price": 15, "qty": 2}]

def load_order_relational(order_id):         # 要查三次，再自己組起來
    o = orders[order_id]
    s = students[o["student_id"]]
    items = [i for i in order_items if i["order_id"] == order_id]
    return {"id": order_id, "student": s["name"], "items": items}

# 二、文件式：一筆訂單就是一份完整的文件，相關的東西直接放在裡面
order_doc = {
    "_id": 101, "date": "2026-12-04",
    "student": {"id": 1, "name": "小華", "class": "六年三班"},     # 內嵌
    "items": [{"dish": "雞腿飯", "price": 80, "qty": 1},
              {"dish": "紅茶", "price": 15, "qty": 2, "note": "去冰"}],   # 這一項多了一個欄位，沒關係
}
print("關聯式要讀 3 次：", load_order_relational(101)["student"], len(load_order_relational(101)["items"]), "項")
print("文件式讀 1 次：", order_doc["student"]["name"], len(order_doc["items"]), "項，總價",
      sum(i["price"] * i["qty"] for i in order_doc["items"]))
print("文件的大小：", len(json.dumps(order_doc, ensure_ascii=False).encode()), "位元組")

# 內嵌的代價：小華換班了
students[1]["class"] = "六年五班"            # 關聯式：改一個地方，所有訂單自然就對了
history = [dict(order_doc, _id=i) for i in range(101, 301)]   # 文件式：他有 200 筆歷史訂單
stale = sum(d["student"]["class"] == "六年三班" for d in history)
print("關聯式改 1 筆；文件式有", stale, "份文件裡還寫著舊的班級")
print("（但「當時是哪一班下的單」本來就該留著 → 內嵌的是當時的快照，這有時候正是你要的）")

# 內嵌還是引用？看「會不會無限長大」和「是不是一起讀」
comments_per_post = 100_000
print("一篇貼文內嵌", f"{comments_per_post:,}", "則留言，每則 200 位元組 →",
      comments_per_post * 200 / 1e6, "MB，超過 MongoDB 單一文件 16 MB 的上限")
