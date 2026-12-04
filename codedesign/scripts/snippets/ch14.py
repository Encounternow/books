# 檢查「回應格式」的新版本會不會弄壞舊的使用者
# 每個欄位：(型別, 是否一定會出現)
v1 = {"id": ("int", True), "meal": ("str", True), "price": ("int", True), "note": ("str", False)}

v2_safe = dict(v1, pickup_time=("str", False))                       # 多一個選填欄位
v2_breaking = {"id": ("str", True), "meal_name": ("str", True),      # 改型別、改名
               "price": ("int", False), "note": ("str", False)}      # 必有變成不一定有

def breaking_changes(old, new):
    problems = []
    for name, (old_type, old_required) in old.items():
        if name not in new:
            problems.append(f"欄位 {name} 不見了")
            continue
        new_type, new_required = new[name]
        if new_type != old_type:
            problems.append(f"欄位 {name} 的型別從 {old_type} 變成 {new_type}")
        if old_required and not new_required:
            problems.append(f"欄位 {name} 以前一定有，現在不一定有")
    return problems

for label, new in [("只加選填欄位", v2_safe), ("改名又改型別", v2_breaking)]:
    problems = breaking_changes(v1, new)
    print(f"{label}：", "相容" if not problems else f"{len(problems)} 個破壞性變更")
    for problem in problems:
        print("   -", problem)

# 使用的一方也要寬容：只讀自己需要的欄位，看不懂的就略過
def read_order(response):
    return f"{response['meal']} {response['price']} 元"

old_response = {"id": 7, "meal": "雞腿飯", "price": 90}
new_response = {"id": 7, "meal": "雞腿飯", "price": 90, "pickup_time": "11:50", "kitchen": "二號"}
print("舊回應：", read_order(old_response))
print("新回應（多了兩個欄位）：", read_order(new_response))

# 模組的公開介面：外面能用的越少，裡面越能自由修改
public_api = ["place_order", "cancel_order", "today_menu"]
internal = ["_calc_discount", "_check_balance", "_format_row", "_retry", "_db_session", "_cache"]
print(f"公開 {len(public_api)} 個、內部 {len(internal)} 個：改內部的 {len(internal)} 個不必通知任何人")
