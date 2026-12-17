#!/usr/bin/env python3
"""把書裡所有算例重新算一次，印出來對照。改了任何一章的數字就重跑：
    python3 scripts/calc.py
"""
from itertools import product
from fractions import Fraction as F


def avg(xs):
    return sum(xs) / len(xs)


def r(x, n=2):
    return round(x + 1e-12, n)


print("== 第 1 章：猜是不是鳥 ==")
# 名稱: (會飛, 有羽毛, 生蛋, 腳數, 是鳥)
animals = {
    "麻雀": (1, 1, 1, 2, 1), "老鷹": (1, 1, 1, 2, 1), "鴿子": (1, 1, 1, 2, 1),
    "企鵝": (0, 1, 1, 2, 1), "鴕鳥": (0, 1, 1, 2, 1),
    "蝙蝠": (1, 0, 0, 2, 0), "蝴蝶": (1, 0, 1, 6, 0), "蜻蜓": (1, 0, 1, 6, 0),
    "烏龜": (0, 0, 1, 4, 0), "貓": (0, 0, 0, 4, 0),
}
rules = {
    "會飛就是鳥": lambda a: a[0] == 1,
    "生蛋就是鳥": lambda a: a[2] == 1,
    "兩隻腳就是鳥": lambda a: a[3] == 2,
    "有羽毛就是鳥": lambda a: a[1] == 1,
}
for name, f in rules.items():
    wrong = [k for k, a in animals.items() if int(f(a)) != a[4]]
    print(f"  {name}: 答對 {10 - len(wrong)}/10，答錯 {wrong}")

print("== 第 2 章：誤差 ==")
jar = 135
for who, g in [("小安", 120), ("阿哲", 150), ("小美", 131), ("小宇", 200)]:
    print(f"  {who} 猜 {g}，差 {abs(g - jar)}")
ans = [50, 80, 120, 150]
for who, gs in [("A", [60, 70, 130, 140]), ("B", [52, 83, 118, 151])]:
    signed = [g - a for g, a in zip(gs, ans)]
    print(f"  機器 {who}: 帶方向 {signed} 合計 {sum(signed)}；差多少 {[abs(s) for s in signed]} 平均 {avg([abs(s) for s in signed])}")
look = [("鉛筆", 15, 17.5), ("課本長邊", 30, 26), ("書桌寬", 100, 120), ("房門寬", 70, 85), ("手機長", 12, 15)]
errs = [abs(g - t) for _, g, t in look]
print("  目測王 誤差", errs, "合計", sum(errs), "平均", avg(errs))
print("  百分比誤差 書桌", r(20 / 120 * 100, 1), "鉛筆", r(2.5 / 17.5 * 100, 1))
books = [(96, 6), (160, 9), (224, 12), (288, 16), (352, 19)]
for name, f in [("A 頁數÷10", lambda p: p / 10), ("B 頁數÷20", lambda p: p / 20), ("C 頁數÷20+1", lambda p: p / 20 + 1)]:
    preds = [r(f(p), 1) for p, _ in books]
    es = [r(abs(f(p) - t), 1) for p, t in books]
    print(f"  機器 {name}: 預測 {preds} 誤差 {es} 平均 {r(avg(es), 2)}")

print("== 第 3 章：加權總分 ==")
w = (3, 4, 2)
T = 6
for x in product([1, 0], repeat=3):
    s = sum(a * b for a, b in zip(w, x))
    print(f"  天氣{x[0]} 功課{x[1]} 朋友{x[2]} → {s} → {'去' if s >= T else '不去'}")
sat = [(1, 1, 0, 0), (1, 0, 1, 0), (0, 1, 1, 0), (1, 1, 1, 1), (1, 1, 1, 0), (0, 1, 0, 0)]
for i, x in enumerate(sat, 1):
    s = 3 * x[0] + 4 * x[1] + 2 * x[2] - 5 * x[3]
    print(f"  週六{i}: {x} → {s} → {'去' if s >= T else '不去'}")
print("  成績 80×0.4+90×0.6 =", 80 * 0.4 + 90 * 0.6)
ex = [((1, 1, 0), 1), ((0, 1, 0), 1), ((1, 0, 0), 0), ((0, 1, 1), 0), ((1, 1, 1), 1), ((0, 0, 1), 0)]
for x, y in ex:
    print(f"  借書例子 {x} → 2a+3b-2c = {2 * x[0] + 3 * x[1] - 2 * x[2]} → {'借' if y else '不借'}")
sols = []
for a, b, c in product(range(-3, 4), repeat=3):
    for t in range(1, 6):
        if all((a * x[0] + b * x[1] + c * x[2] >= t) == bool(y) for x, y in ex):
            sols.append((a, b, c, t))
print(f"  權重 -3..3、門檻 1..5 共有 {len(sols)} 組解，例如 {sols[:6]}")
print("  (1,1,1) 門檻 2 會錯的例子:", [x for x, y in ex if (sum(x) >= 2) != bool(y)])
print("  (0,1,0) 門檻 1 [只看冒險] 會錯的例子:", [x for x, y in ex if (x[1] >= 1) != bool(y)])
print("  (1,2,-1) 門檻 2:", [x for x, y in ex if (x[0] + 2 * x[1] - x[2] >= 2) != bool(y)])

print("== 第 4 章：預測線 ==")
steps = [(10, 6.2), (20, 11.8), (30, 18.5), (40, 23.6), (50, 30.4)]
for wt in (0.5, 0.6, 0.7):
    es = [r(abs(wt * x - y), 1) for x, y in steps]
    print(f"  每步 {wt}: 預測 {[r(wt * x, 1) for x, _ in steps]} 誤差 {es} 平均 {r(avg(es), 2)}")
n = len(steps)
mx, my = avg([x for x, _ in steps]), avg([y for _, y in steps])
slope = sum((x - mx) * (y - my) for x, y in steps) / sum((x - mx) ** 2 for x, _ in steps)
print("  趨勢線 斜率", r(slope, 3), "截距", r(my - slope * mx, 2))
print("  每步長各例:", [r(y / x, 3) for x, y in steps], "平均", r(avg([y / x for x, y in steps]), 3))
coins = [(0, 12), (2, 27), (4, 43), (6, 57), (8, 72)]
print("  硬幣: 每枚", (72 - 12) / 8, "預測 10 枚", 12 + 7.5 * 10,
      "各點預測", [12 + 7.5 * c for c, _ in coins], "誤差", [abs(12 + 7.5 * c - g) for c, g in coins])
print("  小火車 20+5×站:", [(s, 20 + 5 * s) for s in (0, 1, 2, 3, 6)])

print("== 第 5 章：訓練 ==")
secret = 6
wv = 2
for i, x in enumerate([5, 3, 10, 4, 2, 8], 1):
    pred = wv * x
    diff = secret * x - pred
    per = F(diff, x)
    new = wv + F(1, 2) * per
    print(f"  第{i}題 輸入{x} 正確{secret * x} 預測{float(pred)} 差{float(diff)} 每1個差{float(per)} 調{float(per) / 2} 新倍數{float(new)}")
    wv = new
for lr in (0.1, 0.5):
    wv, k = 2.0, 0
    seq = []
    while abs(6 - wv) >= 0.1:
        wv += lr * (6 - wv)
        k += 1
        if k <= 5:
            seq.append(r(wv, 3))
    print(f"  學習率 {lr}: 前幾步 {seq}，第 {k} 步才進到差 0.1 以內")
for lr in (1, 1.5, 2, 2.5):
    wv = 2.0
    seq = []
    for _ in range(5):
        wv += lr * (6 - wv)
        seq.append(r(wv, 4))
    print(f"  學習率 {lr}: {seq}")
ts = [y / x for x, y in steps]
for lr in (1, 0.2, 0.05):
    wv = 0.3
    seq = []
    for _ in range(3):
        for t in ts:
            wv += lr * (t - wv)
            seq.append(r(wv, 3))
    print(f"  步長資料 學習率 {lr}: 15 步 {seq}")

print("== 第 6 章：背答案 ==")
train = ["麻雀", "鴿子", "老鷹", "貓", "烏龜"]
test = ["企鵝", "鴕鳥", "蝙蝠", "蝴蝶", "蜻蜓"]
for name, f in rules.items():
    tr = sum(int(f(animals[k])) == animals[k][4] for k in train)
    te = sum(int(f(animals[k])) == animals[k][4] for k in test)
    print(f"  {name}: 練習題 {tr}/5，考試題 {te}/5")
print("  17/20 =", 17 / 20 * 100, "%")

print("== 第 7 章：最近鄰 ==")
club = {"小安": (9, 2, "田徑"), "阿哲": (8, 4, "田徑"), "小宇": (7, 1, "田徑"), "小凱": (9, 5, "田徑"),
        "小美": (2, 9, "美術"), "小晴": (3, 7, "美術"), "阿倫": (1, 8, "美術"), "小蓉": (4, 9, "美術")}
for q in [(5, 7), (6, 5), (5, 5)]:
    ds = sorted((abs(a - q[0]) + abs(b - q[1]), k, c) for k, (a, b, c) in club.items())
    print(f"  新同學 {q}: {[(k, d, c) for d, k, c in ds]}")
print("  刻度問題: (140,3)-(150,3) =", abs(140 - 150) + 0, "；(140,3)-(141,9) =", 1 + 6)

print("== 第 8 章：像素 ==")
T0 = ["01110", "10001", "10001", "10001", "01110"]
T1 = ["00100", "01100", "00100", "00100", "01110"]
tests = {
    "甲": ["01110", "10001", "10001", "10010", "01100"],
    "乙": ["00100", "00100", "00100", "00100", "00100"],
    "丙": ["00010", "00110", "00010", "00010", "00111"],
}


def ham(a, b):
    return sum(x != y for ra, rb in zip(a, b) for x, y in zip(ra, rb))


print("  0 和 1 兩個樣板差", ham(T0, T1), "格；樣板 0 有", sum(row.count("1") for row in T0), "格黑，樣板 1 有", sum(row.count("1") for row in T1))
for k, t in tests.items():
    print(f"  測試 {k}: 和 0 差 {ham(t, T0)} 格，和 1 差 {ham(t, T1)} 格")
heart = ["01100110", "11111111", "11111111", "11111111", "01111110", "00111100", "00011000", "00000000"]
print("  愛心每列黑格數", [row.count("1") for row in heart], "共", sum(row.count("1") for row in heart))
img = [[9, 9, 9, 9, 9, 9], [9, 9, 2, 2, 2, 9], [9, 9, 2, 2, 2, 9], [9, 9, 2, 2, 2, 9], [9, 9, 9, 9, 9, 9]]
for row in img:
    print("  ", row, "→ 相鄰差", [abs(row[i] - row[i + 1]) for i in range(5)])
print("  8×8 =", 64, "；1200 萬 ×3 =", 12_000_000 * 3, "；224×224 =", 224 * 224, "×3 =", 224 * 224 * 3)

print("== 第 9 章：下一個詞 ==")
corpus = ["我 喜歡 吃 蘋果", "我 喜歡 吃 餅乾", "我 喜歡 玩 積木", "我 討厭 吃 苦瓜",
          "小狗 喜歡 吃 骨頭", "小狗 喜歡 玩 球", "小狗 討厭 洗澡",
          "貓咪 喜歡 吃 魚", "貓咪 喜歡 睡覺", "貓咪 討厭 洗澡"]
nxt = {}
for s in corpus:
    ws = ["<開頭>"] + s.split() + ["<結束>"]
    for a, b in zip(ws, ws[1:]):
        nxt.setdefault(a, {}).setdefault(b, 0)
        nxt[a][b] += 1
for a, d in nxt.items():
    tot = sum(d.values())
    print(f"  {a} 後面（共 {tot} 次）: " + "、".join(f"{b} {c}" for b, c in d.items()))
print("  喜歡後面: 吃", r(4 / 7 * 100, 0), "% 玩", r(2 / 7 * 100, 0), "% 睡覺", r(1 / 7 * 100, 0), "%")


def gen(prefix, p):
    last = prefix[-1]
    out = []
    for b, c in nxt[last].items():
        q = p * F(c, sum(nxt[last].values()))
        if b == "<結束>":
            out.append((" ".join(prefix[1:]), q))
        else:
            out += gen(prefix + [b], q)
    return out


allsent = gen(["<開頭>"], F(1))
print("  可以造出", len(allsent), "種句子，機率合計", sum(q for _, q in allsent))
orig = sum(q for s, q in allsent if s in corpus)
print("  抽到原本 10 句之一的機率", orig, "=", r(float(orig) * 100, 1), "%；新句子", len(allsent) - 10, "種")
for s in ["我 喜歡 吃 蘋果", "小狗 討厭 洗澡", "貓咪 喜歡 吃 骨頭", "我 討厭 洗澡", "貓咪 喜歡 玩 球"]:
    q = dict(allsent)[s]
    print(f"  「{s}」機率 {q} = {r(float(q) * 100, 1)}%  {'原本就有' if s in corpus else '新的'}")
ctx = {}
for s in corpus:
    ws = s.split()
    for i in range(len(ws) - 2):
        ctx.setdefault((ws[i], ws[i + 1]), {}).setdefault(ws[i + 2], 0)
        ctx[(ws[i], ws[i + 1])][ws[i + 2]] += 1
for k in [("我", "喜歡"), ("貓咪", "喜歡"), ("小狗", "喜歡")]:
    print("  看兩個詞", k, ctx[k])

print("== 第 10 章：兩層 ==")
for x1, x2 in product([0, 1], repeat=2):
    A = int(x1 + x2 >= 1)
    B = int(x1 + x2 >= 2)
    out = int(A - B >= 1)
    print(f"  開關 {x1},{x2}: A={A} B={B} 總分={A - B} 燈={'亮' if out else '暗'}")
for x in product([0, 1], repeat=3):
    A = int(sum(x) >= 1)
    B = int(sum(x) >= 2)
    print(f"  三個開關 {x}: 至少兩個={int(sum(x) >= 2)} 剛好一個(A-B>=1)={int(A - B >= 1)}")
print("  單一神經元能不能做樓梯燈:", any(
    all((a * x1 + b * x2 >= t) == bool(x1 ^ x2) for x1, x2 in product([0, 1], repeat=2))
    for a, b in product(range(-5, 6), repeat=2) for t in range(-5, 6)))
print("  8×8 網路參數: 權重", 64 * 10 + 10 * 2, "門檻", 12, "合計", 64 * 10 + 10 * 2 + 12)
print("  784-100-10 網路參數:", 784 * 100 + 100 * 10 + 110)
