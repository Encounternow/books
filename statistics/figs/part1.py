#!/usr/bin/env python3
"""《統計》的圖。用法：python3 statistics/figs/part1.py [--apply]"""
import sys, pathlib, math
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / 'tools'))
from figlib import *

SOFT, SKY, PINK, MINT = '#fff8c5', '#ddf4ff', '#ffd8d3', '#dafbe1'
SUBJ, CNT = ['體育', '數學', '自然', '英文', '國文', '社會'], [6, 4, 4, 2, 2, 2]

ch = Chapter('statistics', '00-前言')
ch.sub('- 書裡的圖表用文字畫，長條圖與直方圖用 █ 這個方塊，看起來像這樣：', '- 書裡有些圖可以動手操作：看到「動手試」的框，就拖一拖、按一按，看數字和圖怎麼跟著變。')
ch.rep(1, '')
ch.save()

# ---------------------------------------------------------------- 第 1 章
ch = Chapter('statistics', '01-資料與問題')
D = Dia(560, 300, 13)
D.box(190, 10, 180, 36, '這個變數的值是什麼？', fill=SOFT, bold=True)
D.line([(280, 46), (280, 62), (140, 62), (140, 78)], INK, 1.8, arrow='end').line([(280, 62), (420, 62), (420, 78)], INK, 1.8, arrow='end')
D.box(60, 80, 160, 34, '是名字、類別', fill=SKY).box(330, 80, 190, 34, '是量出來、數出來的數字', fill=SKY)
D.text(140, 138, '類別之間有沒有', GREY, 12).text(140, 154, '自然的大小順序？', GREY, 12).text(425, 138, '值是「數」出來的，', GREY, 12).text(425, 154, '還是「量」出來的？', GREY, 12)
for x, lab, nm, eg, col in ((75, '沒有', '類別變數', '科目、血型', MINT), (205, '有', '順序變數', '滿意度、年級', MINT), (355, '數的', '離散數值', '運動天數、家裡人數', PINK), (490, '量的', '連續數值', '身高、時間、體重', PINK)):
    px = 140 if x < 280 else 425
    D.line([(px, 162), (px, 176), (x, 176), (x, 204)], INK, 1.6, arrow='end').text(x + 8, 192, lab, BLUE, 12, 'start')
    D.box(x - 58, 206, 116, 36, nm, fill=col, bold=True).text(x, 262, '（' + eg + '）', GREY, 11)
ch.rep(1, D.save('01-types', '判斷變數種類的流程：先看值是名字還是數字。是名字、沒有順序的叫類別變數，有順序的叫順序變數；是數字、用數的叫離散數值，用量的叫連續數值'))
ch.save()

# ---------------------------------------------------------------- 第 3 章
ch = Chapter('statistics', '03-整理資料')
ch.rep(2, hbars('03-subjects', '最喜歡的科目長條圖：體育 6 人最多，數學和自然各 4 人，英文、國文、社會各 2 人', SUBJ, CNT, unit=' 人', title='最喜歡的科目（人數）'))
ch.rep(3, vbars('03-days', '每週運動天數的長條圖：0 天 1 人、1 天 3 人、2 天 5 人、3 天 5 人、4 天 2 人、5 天 2 人、6 天 1 人、7 天 1 人', list(range(8)), [1, 3, 5, 5, 2, 2, 1, 1], yl='人數', xl='每週運動天數', yt=[1, 2, 3, 4, 5], ymax=5.8))
ch.sub('書裡不好畫圓，用一條「百分比帶」代替，每一格代表 2%：', '畫成圓餅圖，每一塊的角度照百分比分：')
D = Dia(420, 250, 13)
pie(D, 130, 125, 100, [(s + '\n' + str(c * 5) + '%', c, PAL[i]) for i, (s, c) in enumerate(zip(SUBJ, CNT))], labels=False)
a = -math.pi / 2
for i, (s, c) in enumerate(zip(SUBJ, CNT)):
    m = a + c / 20 * math.pi
    D.text(130 + 64 * math.cos(m), 125 + 64 * math.sin(m) + 4, f'{c*5}%', fs=13, bold=True)
    a += c / 20 * 2 * math.pi
    D.box(270, 44 + i * 30, 18, 18, r=3, fill=PAL[i], sw=1).text(296, 58 + i * 30, f'{s} {c*5}%', anchor='start')
ch.rep(5, D.save('03-pie', '最喜歡的科目圓餅圖：體育佔 30%，數學 20%，自然 20%，英文、國文、社會各 10%'))
ch.sub('身高的直方圖（每根長條代表一組，用深淺交替只是為了看得清楚）：', '身高的直方圖（每根長條代表一組，長條之間沒有空隙）：')
ch.rep(6, vbars('03-height', '身高直方圖，每 5 公分一組：140 到 145 有 1 人，145 到 150 有 4 人，150 到 155 有 5 人，155 到 160 有 5 人，160 到 165 有 4 人，165 到 170 有 1 人', [140, 145, 150, 155, 160, 165, 170], [1, 4, 5, 5, 4, 1], yl='人數', xl='身高（cm）', yt=[1, 2, 3, 4, 5], ymax=5.8, hist=True) + '\n\n' + LAB('binwidth'))
ch.rep(7, vbars('03-phone', '每天手機分鐘數的直方圖，每 30 分鐘一組：大部分人在 30 到 120 分鐘，往右拖著一條長尾巴，最右邊 240 到 270 分鐘還有 1 人', list(range(0, 271, 30)), [2, 4, 4, 4, 2, 2, 1, 0, 1], w=500, yl='人數', xl='手機（分鐘／天）', yt=[1, 2, 3, 4], ymax=4.8, hist=True))
ch.rep(8, vbars('03-wide', '同一份身高資料改成每 10 公分一組：只剩三根長條，140 到 150 有 5 人，150 到 160 有 10 人，160 到 170 有 5 人，細節看不見了', [140, 150, 160, 170], [5, 10, 5], w=360, yl='人數', xl='身高（cm）', yt=[2, 4, 6, 8, 10], ymax=11.5, hist=True))
ch.save()

# ---------------------------------------------------------------- 第 4、5 章
def boxrow(D, X, y, mn, q1, md, q3, mx, col, lab='', nums=True):
    D.line([(X(mn), y), (X(q1), y)], INK, 2).line([(X(q3), y), (X(mx), y)], INK, 2).line([(X(mn), y - 9), (X(mn), y + 9)], INK, 2).line([(X(mx), y - 9), (X(mx), y + 9)], INK, 2)
    D.box(X(q1), y - 18, X(q3) - X(q1), 36, r=0, fill=col).line([(X(md), y - 18), (X(md), y + 18)], RED, 3)
    if lab:
        D.text(X.x0 - 14, y + 5, lab, anchor='end', bold=True)
    if nums:
        for v in (mn, q1, md, q3, mx):
            D.text(X(v), y + 36, f'{v:g}', GREY, 11)

def axis(D, lo, hi, step, y, x0=60, x1=None, fmt=str):
    x1 = x1 or D.w - 30
    X = lambda v: x0 + (v - lo) / (hi - lo) * (x1 - x0)
    X.x0 = x0
    D.line([(x0, y), (x1, y)], INK, 1.8)
    v = lo
    while v <= hi + 1e-9:
        D.line([(X(v), y - 5), (X(v), y + 5)], INK, 1.5).text(X(v), y - 10, fmt(v), GREY, 11)
        v += step
    return X

ch = Chapter('statistics', '05-離散量數')
D = Dia(540, 190, 13)
X = axis(D, 3, 12, 1, 40, x0=30, fmt=lambda v: str(int(v)))
D.text(30, 16, '步數（千步）', GREY, 12, 'start')
boxrow(D, lambda v: X(v / 1000), 100, 3200, 5000, 6200, 7500, 12000, SKY, nums=False)
for v, nm in ((3200, '最小'), (5000, 'Q1'), (6200, '中位數'), (7500, 'Q3'), (12000, '最大')):
    D.text(X(v / 1000), 140, nm, BLUE if nm != '中位數' else RED, 12, bold=True).text(X(v / 1000), 158, str(v), GREY, 11)
D.text(X(6.25), 182, '盒子裡是中間的一半資料', GREY, 11)
ch.rep(7, D.save('05-box', '步數的盒鬚圖：最小 3200、Q1 是 5000、中位數 6200、Q3 是 7500、最大 12000。盒子從 Q1 畫到 Q3，中間一條線是中位數，兩邊的鬚伸到最小和最大') + '\n\n' + LAB('outlier'))
D = Dia(540, 190, 13)
X = axis(D, 50, 100, 5, 36, x0=70, fmt=lambda v: str(int(v)))
D.text(70, 14, '分數', GREY, 12, 'start')
boxrow(D, X, 80, 70, 72, 74, 76, 78, SOFT, 'A 班')
boxrow(D, X, 146, 50, 60, 74, 88, 98, SKY, 'B 班')
ch.rep(8, D.save('05-box2', '兩個班的盒鬚圖畫在同一把尺上：A 班從 70 到 78，盒子很窄；B 班從 50 到 98，盒子很寬。兩班的中位數都是 74'))
ch.save()

# ---------------------------------------------------------------- 第 6 章
ch = Chapter('statistics', '06-圖表會說謊')
ch.sub('我們用 ASCII 把兩種畫法放在一起：', '把兩種畫法放在一起：')
a = vbars('06-honest', '誠實版長條圖：Y 軸從 0 開始，A 牌 92%、B 牌 95%，兩根長條幾乎一樣高', ['A 牌', 'B 牌'], [92, 95], w=260, h=250, yl='誠實版：從 0 開始', yt=[0, 20, 40, 60, 80, 100], ymax=110, vf=lambda v: f'{v}%')
b = vbars('06-truncated', '截斷版長條圖：Y 軸從 90 開始，同樣的 92% 和 95%，B 牌的長條看起來是 A 牌的兩倍半高', ['A 牌', 'B 牌'], [92, 95], w=260, h=250, yl='截斷版：從 90 開始', yt=[90, 91, 92, 93, 94, 95], ymax=95.6, y0=90, vf=lambda v: f'{v}%', color='#ff9492')
ch.rep(1, a + '\n\n' + b + '\n\n' + LAB('truncate'))
D = Dia(540, 230, 13)
parts = [('遊樂園\n40%', 40, PAL[0]), ('海邊\n35%', 35, PAL[1]), ('博物館\n25%', 25, PAL[2])]
D.text(120, 20, '平面圓餅圖', bold=True).text(390, 20, '3D 圓餅圖（斜躺）', bold=True)
pie(D, 120, 125, 85, [(n.split('\n')[0], v, c) for n, v, c in parts], start=-90)
pie(D, 390, 110, 120, [(n.split('\n')[0], v, c) for n, v, c in parts], ry=52, start=20, depth=26)
D.text(390, 212, '前面這塊有「厚度」，看起來特別大', RED, 12).text(120, 226, '40%、35%、25%', GREY, 12)
ch.rep(2, D.save('06-pie3d', '同一份資料的兩種圓餅圖：左邊平面的，三塊的大小照比例；右邊斜躺的 3D 圓餅，靠近前面的那一塊多了一層厚度，看起來比實際大'))
D = Dia(460, 200, 13)
D.box(60, 110, 50, 50, r=0, fill=PAL[0]).box(230, 60, 100, 100, r=0, fill=PAL[0]).text(85, 30, 'A 公司', bold=True).text(280, 30, 'B 公司（營收 2 倍）', bold=True)
D.text(85, 180, '1 格寬 × 1 格高', GREY, 12).text(85, 196, '面積 1', RED, bold=True).text(280, 180, '2 格寬 × 2 格高', GREY, 12).text(280, 196, '面積 4', RED, bold=True)
D.text(350, 110, '長和寬都放大 2 倍，', GREY, 12, 'start').text(350, 128, '面積變成 4 倍', GREY, 12, 'start')
ch.rep(3, D.save('06-area', '圖案圖的陷阱：B 公司是 A 公司的 2 倍，可是把圖案的長和寬都放大 2 倍，面積就變成 4 倍，看起來差了 4 倍'))
steps = [5200, 5600, 6100, 6400, 6800, 7200, 7000, 6500, 7600, 8000, 8300, 8600]
P = XY((5.6, 8.4), (6400, 7300), 250, 250, xt=[6, 7, 8], yt=[6500, 7000, 7200], xl='月', yl='只畫 6～8 月', fs=12, left=46, right=24)
P.curve([(m, steps[m - 1]) for m in (6, 7, 8)], RED)
for m in (6, 7, 8):
    P.pt(m, steps[m - 1], '')
P.lab(5.7, 6450, '「步數持續下滑！」', RED, fs=12)
a = P.save('06-crop', '只畫 6 到 8 月的步數折線圖：7200、7000、6500，看起來一路下滑')
P = XY((0.5, 12.6), (5000, 9000), 330, 250, xt=list(range(1, 13)), yt=[5000, 6000, 7000, 8000, 9000], xl='月', yl='畫整年', fs=12, left=46, right=24)
P.bar(5.6, 8.4, 9000, SOFT, '#fff', 5000).curve([(m + 1, v) for m, v in enumerate(steps)], BLUE)
for m, v in enumerate(steps):
    P.pt(m + 1, v, '', BLUE, r=3.5)
P.lab(1, 8500, '「整年穩定上升」', BLUE, fs=12)
b = P.save('06-full', '畫整年的步數折線圖：從 1 月的 5200 走到 12 月的 8600，整體穩定上升，6 到 8 月只是中間一小段回落')
ch.rep(4, a + '\n\n' + b)
ch.save()

# ---------------------------------------------------------------- 第 7 章
ch = Chapter('statistics', '07-機率入門')
D = Dia(500, 110, 13)
D.defs += f'<linearGradient id="gr"><stop offset="0" stop-color="{PINK}"/><stop offset="0.5" stop-color="{SOFT}"/><stop offset="1" stop-color="{MINT}"/></linearGradient>'
D.raw('<rect x="40" y="30" width="420" height="16" rx="8" fill="url(#gr)" stroke="#24292f" stroke-width="1.5"/>')
for x, v, a, b in ((40, '0', '不可能', '骰子擲出 7'), (250, '0.5', '一半一半', '硬幣正面'), (460, '1', '一定會', '明天太陽會升起')):
    D.line([(x, 24), (x, 52)], INK, 2).text(x, 18, v, bold=True, fs=15).text(x, 72, a, bold=True).text(x, 92, '（' + b + '）', GREY, 12)
ch.rep(1, D.save('07-scale', '機率的尺：最左邊 0 是不可能，例如骰子擲出 7；中間 0.5 是一半一半，例如硬幣出現正面；最右邊 1 是一定會，例如明天太陽會升起'))
ch.sub('用 ASCII 畫出正面比例的走勢：', '把正面比例的走勢畫出來：')
ch.sub('畫一張長條圖（可以用 ASCII 或方格紙）', '畫一張長條圖（用方格紙）')
ns, ps = [10, 20, 50, 100, 200, 500, 1000], [0.30, 0.30, 0.36, 0.49, 0.49, 0.468, 0.489]
P = XY((0.8, 3.15), (0.2, 0.62), 460, 250, xt=[math.log10(n) for n in ns], yt=[0.2, 0.3, 0.4, 0.5, 0.6], xl='擲的次數', yl='正面比例', xf=lambda v: str(round(10 ** v)), fs=12)
P.seg((0.8, 0.5), (3.15, 0.5), GREEN, 1.8, '6 4').curve([(math.log10(n), p) for n, p in zip(ns, ps)], BLUE)
for n, p in zip(ns, ps):
    P.pt(math.log10(n), p, '', BLUE)
P.lab(1.1, 0.53, '真正的機率 0.5', GREEN, fs=12)
ch.rep(3, P.save('07-lln', '擲硬幣的正面比例走勢：擲 10 次和 20 次時是 0.30，50 次 0.36，100 次以後就一直在 0.5 的虛線附近') + '\n\n' + LAB('coin'))
D = tree2('', '', '第一枚', '第二枚', [('正', '1/2'), ('反', '1/2')], [[('正', '1/2'), ('反', '1/2')]] * 2, [('正正', '1/2 × 1/2 ＝ 1/4'), ('正反', '1/2 × 1/2 ＝ 1/4'), ('反正', '1/2 × 1/2 ＝ 1/4'), ('反反', '1/2 × 1/2 ＝ 1/4')])
D.text(530, 240, '合計 ＝ 1', RED, anchor='end', bold=True)
ch.rep(4, D.save('07-tree-coin', '擲兩枚硬幣的樹狀圖：第一枚分成正、反兩枝，機率各二分之一；每一枝再分成第二枚的正、反。四條路徑正正、正反、反正、反反的機率都是四分之一，合計是 1'))
D = tree2('', '', '第一顆', '第二顆（剩 7 顆）', [('紅', '5/8'), ('藍', '3/8')], [[('紅', '4/7'), ('藍', '3/7')], [('紅', '5/7'), ('藍', '2/7')]], [('紅紅', '5/8 × 4/7 ＝ 20/56'), ('紅藍', '5/8 × 3/7 ＝ 15/56'), ('藍紅', '3/8 × 5/7 ＝ 15/56'), ('藍藍', '3/8 × 2/7 ＝ 6/56')])
D.text(530, 240, '合計 ＝ 56/56 ＝ 1', RED, anchor='end', bold=True)
ch.rep(5, D.save('07-tree-ball', '不放回抽球的樹狀圖：第一顆抽到紅球的機率是八分之五、藍球八分之三。抽到紅球之後剩 4 紅 3 藍，第二顆紅球是七分之四；抽到藍球之後剩 5 紅 2 藍，第二顆紅球是七分之五。四條路徑的機率合計是 1'))
ch.save()

# ---------------------------------------------------------------- 第 8 章
ch = Chapter('statistics', '08-機率分布')
ch.rep(1, vbars('08-dice', '兩顆骰子點數和的機率分布：和是 2 的機率 36 分之 1，一路增加到和是 7 的 36 分之 6，再對稱地降到和是 12 的 36 分之 1，形狀像一座小山', list(range(2, 13)), [1, 2, 3, 4, 5, 6, 5, 4, 3, 2, 1], w=480, yl='機率（幾個 1/36）', xl='點數和', yt=[1, 2, 3, 4, 5, 6], ymax=6.8))
ch.rep(2, vbars('08-binom', '擲 5 枚硬幣的正面個數分布：0 個和 5 個各 32 分之 1，1 個和 4 個各 32 分之 5，2 個和 3 個各 32 分之 10', list(range(6)), [1, 5, 10, 10, 5, 1], w=400, yl='機率（幾個 1/32）', xl='正面個數', yt=[1, 5, 10], ymax=11.5) + '\n\n' + LAB('binom'))
SIG = ['−3σ', '−2σ', '−1σ', '平均', '+1σ', '+2σ', '+3σ']
P = XY((-3.6, 3.6), (0, 1.12), 500, 220, xt=list(range(-3, 4)), yt=[], xl='', yl='', xf=lambda v: SIG[int(v) + 3], yaxis=False)
normal(P)
ch.rep(3, P.save('08-normal', '常態分布的鐘形曲線：中間的平均最高，往兩邊對稱地降下去，離平均 3 個標準差以外幾乎貼到底'))
P = XY((-3.6, 3.6), (0, 1.55), 500, 280, xt=list(range(-3, 4)), yt=[], xl='', yl='', xf=lambda v: SIG[int(v) + 3], yaxis=False)
g = lambda x: math.exp(-x * x / 2)
P.fill(g, -3, 3, '#eef6ff').fill(g, -2, 2, '#b6e3ff').fill(g, -1, 1, '#54aeff')
normal(P)
for k, pc, y in ((1, '68%', 1.12), (2, '95%', 1.28), (3, '99.7%', 1.44)):
    P.seg((-k, y), (k, y), INK, 1.5, arrow='both').lab(0, y + 0.03, pc, anchor='middle', bold=True, dx=0).seg((-k, 0), (-k, y), GREY, 1, '3 3').seg((k, 0), (k, y), GREY, 1, '3 3')
ch.rep(4, P.save('08-rule', '68-95-99.7 法則：常態分布裡，平均加減 1 個標準差之間有 68% 的資料，加減 2 個標準差之間有 95%，加減 3 個標準差之間有 99.7%'))
ch.save()

# ---------------------------------------------------------------- 第 9 章
ch = Chapter('statistics', '09-抽樣與估計')
cdf = lambda z: 0.5 * (1 + math.erf(z / math.sqrt(2)))
edges = list(range(70, 131, 6))
cnt = [round(1000 * (cdf((b - 100) / 12) - cdf((a - 100) / 12))) for a, b in zip(edges, edges[1:])]
ch.rep(2, vbars('09-means', '1000 個樣本平均的直方圖（示意）：像一座山，山頂在 100 元附近，大部分擠在 80 到 120 元之間', edges, cnt, w=500, yl='次數', xl='樣本平均（元）', yt=[50, 100, 150, 200], hist=True, show=False))
out = []
for nm, lab, vals, labs, alt in (('n1', 'n = 1（一顆骰子）', [1] * 6, list(range(1, 7)), '只擲一顆骰子：1 到 6 一樣高，是平的'),
                                 ('n2', 'n = 2（兩顆平均）', [1, 2, 3, 4, 5, 6, 5, 4, 3, 2, 1], ['1', '', '2', '', '3', '', '4', '', '5', '', '6'], '兩顆骰子的平均：三角形，3.5 最高'),
                                 ('n30', 'n = 30（三十顆平均）', [round(100 * math.exp(-((x - 3.5) / 0.31) ** 2 / 2), 1) for x in [1 + i * 0.125 for i in range(41)]], [str(1 + i // 8) if i % 8 == 0 else '' for i in range(41)], '三十顆骰子的平均：又瘦又高的鐘形，全部擠在 3.5 附近')):
    P = vbars('', '', labs, vals, w=250, h=190, yl=lab, show=False, save=False, fs=12, ymax=max(vals) * 1.25)
    out.append(P.save('09-clt-' + nm, alt))
ch.rep(3, '\n\n'.join(out) + '\n\n' + LAB('clt'))
D = Dia(520, 240, 13)
mu = 250
D.line([(mu, 26), (mu, 230)], GREEN, 2, '6 4').text(mu, 18, '真正的 μ', GREEN, bold=True)
import random
random.seed(7)
rows = [(-18, 46, True), (10, 40, True), (62, 44, False), (-30, 52, True), (22, 42, True), (-8, 48, True)]
for i, (off, half, ok) in enumerate(rows):
    y = 50 + i * 30
    c = BLUE if ok else RED
    D.text(20, y + 5, f'第 {i+1} 次抽', GREY, 12, 'start').line([(mu + off - half, y), (mu + off + half, y)], c, 3).line([(mu + off - half, y - 7), (mu + off - half, y + 7)], c, 3).line([(mu + off + half, y - 7), (mu + off + half, y + 7)], c, 3).dot(mu + off, y, c, 5)
    D.text(420, y + 5, '包住 ✓' if ok else '沒包住 ✗', c, anchor='start', bold=True)
ch.rep(4, D.save('09-ci', '重複抽樣得到的信賴區間：每抽一次就得到一條區間，位置和長短都不太一樣。大部分的區間包住了真正的 μ，偶爾有一條沒包住') + '\n\n' + LAB('ci'))
ch.save()

# ---------------------------------------------------------------- 第 10、11 章
ch = Chapter('statistics', '10-相關')
hs, ft = [150, 155, 160, 165, 170, 175, 180, 185], [22.5, 23.5, 23.0, 24.5, 25.5, 25.0, 26.5, 27.0]
P = XY((146, 189), (22, 27.6), 460, 280, xt=hs, yt=[22, 23, 24, 25, 26, 27], xl='身高（公分）', yl='腳長（公分）', fs=12)
for a, b, n in zip(hs, ft, 'ABCDEFGH'):
    P.pt(a, b, n, BLUE, dx=8, dy=14, bold=False)
ch.rep(1, P.save('10-scatter', '8 位同學身高和腳長的散布圖：點從左下往右上排，身高越高的人腳也大致越長'))
import random as rnd
out = []
for nm, lab, f, alt in (('pos', '正相關', lambda x, e: x + e, '正相關：點從左下排到右上'), ('neg', '負相關', lambda x, e: 10 - x + e, '負相關：點從左上排到右下'), ('none', '無相關', lambda x, e: 5 + e * 3.2, '無相關：點散成一團，看不出方向')):
    rnd.seed(3)
    P = XY((0, 10), (0, 10), 180, 180, xt=[], yt=[], xl='', yl='', left=20, right=16, top=30, bottom=16, grid=False)
    for i in range(16):
        x = 0.8 + rnd.random() * 8.4
        y = min(9.5, max(0.5, f(x, rnd.gauss(0, 0.9))))
        P.pt(x, y, '', BLUE, r=4)
    P.text(90, 16, lab, bold=True)
    out.append(P.save('10-' + nm, alt))
ch.rep(2, '\n'.join(out) + '\n\n' + LAB('corr'))
P = XY((0, 6.4), (0, 10.5), 400, 240, xt=[0, 2, 4, 6], yt=[], xl='每天運動小時', yl='快樂程度')
for x in [0.3, 0.8, 1.4, 2.0, 2.6, 3.0, 3.4, 4.0, 4.6, 5.2, 5.7]:
    P.pt(x, 9.5 - (x - 3) ** 2, '', BLUE)
P.lab(3, 3.5, '先上升再下降：關係很明顯，', GREY, 'middle', fs=12).lab(3, 2.4, '但不是直線，r 接近 0', GREY, 'middle', fs=12)
ch.rep(3, P.save('10-curve', '運動時數和快樂程度的散布圖：點排成一個倒過來的 U 字形，運動 3 小時左右最快樂，太少或太多都比較低。關係很明顯，但因為不是直線，r 會接近 0'))
ch.save()

ch = Chapter('statistics', '11-迴歸與預測')
xs, ys = [1, 2, 2, 3, 4, 5, 5, 6, 7, 8], [58, 55, 68, 62, 70, 65, 80, 78, 85, 82]
P = XY((0, 8.6), (48, 92), 460, 300, xt=list(range(9)), yt=[50, 60, 70, 80, 90], xl='每天讀書時數', yl='分數', fs=12)
P.seg((0, 53.2), (8.5, 53.2 + 3.97 * 8.5), RED, 2.5)
for a, b in zip(xs, ys):
    P.pt(a, b, '', BLUE)
P.lab(4.6, 58, '預測分數 ＝ 53.2 ＋ 3.97 × 時數', RED, fs=12, bold=True)
ch.sub('畫成散布圖，再畫一條穿過點群中間的線（用「·」表示）：', '畫成散布圖，再畫一條穿過點群中間的線：')
ch.rep(1, P.save('11-fit', '讀書時數和分數的散布圖，加上一條穿過點群中間的紅色直線：截距 53.2，斜率 3.97，點大致沿著這條線分布在兩側') + '\n\n' + LAB('fitline'))
ch.save()

# ---------------------------------------------------------------- 第 12、14 章、附錄 C
ch = Chapter('statistics', '12-假設檢定的想法')
D = Dia(500, 330, 13)
D.text(250, 18, '16 張寫著分數的卡片', bold=True)
for i, v in enumerate((82, 75, 90, 68, 88, 79, 85, 73)):
    D.box(52 + i * 50, 30, 42, 30, str(v), fill=SOFT)
D.text(462, 50, '…', fs=18)
D.arrow(250, 64, 250, 96, INK, 2.5).box(150, 98, 200, 34, '洗牌（把 A、B 標籤打散）', fill=PINK)
D.line([(250, 132), (250, 148), (130, 148), (130, 164)], INK, 2, arrow='end').line([(250, 148), (370, 148), (370, 164)], INK, 2, arrow='end')
D.box(50, 166, 160, 44, '前 8 張\n當「新 A 組」', fill=SKY).box(290, 166, 160, 44, '後 8 張\n當「新 B 組」', fill=MINT)
D.line([(130, 210), (130, 226), (250, 226), (250, 240)], INK, 2, arrow='end').line([(370, 210), (370, 226), (250, 226)], INK, 2)
D.box(110, 242, 280, 34, '算出「新 A 組平均 − 新 B 組平均」', fill=SOFT).arrow(250, 276, 250, 294, INK, 2.5).text(250, 314, '記下來，重複很多次', bold=True)
D.line([(110, 310), (30, 310), (30, 115), (146, 115)], RED, 2, '6 4', arrow='end')
ch.rep(1, D.save('12-shuffle', '重新洗牌的流程：把 16 張寫著分數的卡片洗勻，前 8 張當新的 A 組，後 8 張當新的 B 組，算出兩組平均的差，記下來，然後重複很多次') + '\n\n' + LAB('perm'))
ch.save()

ch = Chapter('statistics', '14-專題')
ch.rep(1, flowv('14-flow', '統計專題的六個步驟：提問、計畫、蒐集、整理、分析、報告；做完常常會冒出新問題，再回到提問', ['① 提問（第 1 章）', '② 計畫（第 2 章）', '③ 蒐集（第 2 章）', '④ 整理（第 3 章）', '⑤ 分析（第 4–12 章）', '⑥ 報告（本章最後一節）'], back=(5, 0, '做完常常會\n冒出新問題'), bh=34, gap=14))
ch.sub('畫出 ASCII 折線圖或長條圖', '畫出折線圖或長條圖')
ch.save()

ch = Chapter('statistics', 'appendix-C')
P = XY((-3.6, 3.6), (0, 1.2), 500, 240, xt=list(range(-3, 4)), yt=[], xl='z', yl='高度（機率密度）')
P.fill(g, -3.6, 1, '#b6e3ff')
normal(P)
P.seg((1, 0), (1, g(1)), RED, 2.5).lab(1.08, 0.72, 'z ＝ 1', RED, bold=True).lab(-0.9, 0.3, '累積機率', BLUE, 'middle', bold=True).lab(-0.9, 0.16, '＝ 這塊面積', BLUE, 'middle', fs=12)
ch.rep(1, P.save('c-cumulative', '標準常態分布的鐘形曲線，從最左邊到 z 這條線之間的面積塗上顏色：這塊面積就是表裡的累積機率') + '\n\n表裡的「累積機率」＝ 從最左邊到 z 這條線，曲線底下的面積。')
ch.save()
