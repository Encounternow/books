# 規格寫成「例子」：每一列都是一個可以自動檢查的驗收條件
# 規則：外送費 15 元；滿 200 元免費；會員滿 150 元就免費；超過 3 公里一律加 10 元
EXAMPLES = [
    # 說明                    金額  會員   公里  應收
    ("一般，未滿額",           120, False, 1,   15),
    ("一般，剛好 200",         200, False, 1,    0),
    ("一般，199 差一元",       199, False, 1,   15),
    ("會員，剛好 150",         150, True,  1,    0),
    ("會員，149",              149, True,  1,   15),
    ("遠距離，未滿額",         120, False, 5,   25),
    ("遠距離，滿額仍加 10",    300, False, 5,   10),
    ("剛好 3 公里不算遠",      120, False, 3,   15),
]

def first_try(total, member, km):          # 只給一句話「幫我寫外送費」得到的
    return 0 if total > 200 else 15

def second_try(total, member, km):         # 補了一句「會員 150 免運」之後
    threshold = 150 if member else 200
    fee = 0 if total >= threshold else 15
    return fee + 10 if km >= 3 else fee

def third_try(total, member, km):          # 把整張例子表交給它之後
    threshold = 150 if member else 200
    fee = 0 if total >= threshold else 15
    return fee + 10 if km > 3 else fee

for name, impl in [("第一版", first_try), ("第二版", second_try), ("第三版", third_try)]:
    failures = [(label, expected, impl(total, member, km))
                for label, total, member, km, expected in EXAMPLES
                if impl(total, member, km) != expected]
    print(f"{name}：{len(EXAMPLES) - len(failures)}/{len(EXAMPLES)} 條通過")
    for label, expected, actual in failures:
        print(f"    ✗ {label}：應收 {expected}，卻算出 {actual}")
