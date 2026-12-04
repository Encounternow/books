# 專題的起點：一支「能用，但是沒有人敢改」的午餐通
DB = {"balance": {"小華": 200, "小美": 60}, "orders": [], "log": []}

def handle(cmd, who, what=None, n=1, flag=False):
    if cmd == "order":
        p = 0
        if what == "雞腿飯": p = 90
        elif what == "排骨飯": p = 85
        elif what == "素食便當": p = 80
        else:
            DB["log"].append("bad item")
            return "沒有這道"
        t = p * n
        if flag:
            t = t * 0.9
        if t >= 200: t = t - 20
        if DB["balance"][who] < t:
            DB["log"].append("no money " + who)
            return "餘額不足"
        DB["balance"][who] = DB["balance"][who] - t
        DB["orders"].append([who, what, n, t])
        DB["log"].append("ok")
        return "成功 " + str(int(t))
    elif cmd == "cancel":
        for o in DB["orders"]:
            if o[0] == who:
                DB["balance"][who] = DB["balance"][who] + o[3]
                DB["orders"].remove(o)
                return "已取消"
        return "沒有訂單"
    elif cmd == "report":
        s = 0
        for o in DB["orders"]:
            s = s + o[3]
        return "今日營收 " + str(int(s))

print(handle("order", "小華", "雞腿飯", 2, True))
print(handle("order", "小美", "排骨飯"))
print(handle("order", "小美", "牛排"))
print(handle("report", None))
print(handle("cancel", "小華"))
print(handle("report", None), "　小華餘額：", DB["balance"]["小華"])
