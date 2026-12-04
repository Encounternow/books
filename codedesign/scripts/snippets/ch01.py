# 第一版：同一條規則「滿 200 元折 20 元」寫在三個地方
def cart_total(prices):                 # 購物車頁
    total = sum(prices)
    return total - 20 if total >= 200 else total

def receipt_total(prices):              # 收據
    total = sum(prices)
    return total - 20 if total >= 150 else total      # 小安記得改這裡

def report_total(orders):               # 月報表
    result = 0
    for prices in orders:
        total = sum(prices)
        result += total - 20 if total >= 150 else total   # 也記得改這裡
    return result

# 新需求：門檻從 200 元降到 150 元。小安改了收據和報表，忘了購物車。
order = [90, 80]                        # 一張 170 元的訂單
print("購物車顯示：", cart_total(order), "元")
print("收據印出：  ", receipt_total(order), "元")
print("報表記錄：  ", report_total([order]), "元")
print("三個地方一致嗎？", cart_total(order) == receipt_total(order) == report_total([order]))

# 第二版：規則只住在一個地方，其他地方都來問它
THRESHOLD, DISCOUNT = 150, 20

def discounted(total):
    return total - DISCOUNT if total >= THRESHOLD else total

def cart_total_v2(prices):    return discounted(sum(prices))
def receipt_total_v2(prices): return discounted(sum(prices))
def report_total_v2(orders):  return sum(discounted(sum(p)) for p in orders)

print("第二版：", cart_total_v2(order), receipt_total_v2(order), report_total_v2([order]))
print("下次門檻再改，要動幾個地方？第一版 3 處，第二版 1 處")
