# 改寫之前：能跑，但是要讀很久
def proc(d, t, f):
    r = 0
    for x in d:
        if x[2] == 1:
            if t == 1:
                r = r + x[1] * 0.9
            else:
                r = r + x[1]
    if f:
        r = r + 15
    return round(r)

# 改寫之後：做的事完全一樣，名字說出了意圖
MEMBER_DISCOUNT = 0.9      # 會員打九折
DELIVERY_FEE = 15          # 外送費

def is_available(item):
    return item["in_stock"]

def price_for(item, is_member):
    return item["price"] * MEMBER_DISCOUNT if is_member else item["price"]

def order_total(items, is_member, needs_delivery):
    subtotal = sum(price_for(item, is_member) for item in items if is_available(item))
    fee = DELIVERY_FEE if needs_delivery else 0
    return round(subtotal + fee)

# 用同一批資料確認兩個版本的行為相同
old_items = [("雞腿飯", 90, 1), ("排骨飯", 85, 0), ("紅茶", 25, 1)]
new_items = [{"name": n, "price": p, "in_stock": s == 1} for n, p, s in old_items]

cases = [(1, True), (1, False), (0, True), (0, False)]
for t, f in cases:
    before = proc(old_items, t, f)
    after = order_total(new_items, is_member=(t == 1), needs_delivery=f)
    print(f"會員={t == 1!s:5} 外送={f!s:5}  改寫前 {before:3}  改寫後 {after:3}  相同：{before == after}")
