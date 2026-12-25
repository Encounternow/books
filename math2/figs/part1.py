#!/usr/bin/env python3
"""《數學 2》第 1–8 章的圖。用法：python3 math2/figs/part1.py [--apply]"""
import sys, pathlib, math
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / 'tools'))
from figlib import *

SOFT, SKY, PINK, MINT = '#fff8c5', '#ddf4ff', '#ffd8d3', '#dafbe1'
pi = math.pi
PT = ['0', 'π/2', 'π', '3π/2', '2π']

# ---------------------------------------------------------------- 第 1 章
ch = Chapter('math2', '01-函數')
D = Dia(500, 190, 14)
D.box(190, 14, 140, 50, '乘 2，再加 1', fill=SOFT, bold=True).arrow(110, 39, 186, 39, INK, 2.5, '輸入 x').arrow(334, 39, 410, 39, INK, 2.5, '輸出 y')
for i, (a, b, c) in enumerate((('3', '2×3＋1', '7'), ('−2', '2×(−2)＋1', '−3'), ('0', '2×0＋1', '1'))):
    y = 100 + i * 30
    D.text(80, y, a, BLUE, bold=True).text(260, y, b, GREY).text(440, y, c, RED, bold=True).line([(110, y - 5), (186, y - 5)], GREY, 1.5, arrow='end').line([(334, y - 5), (410, y - 5)], GREY, 1.5, arrow='end')
ch.rep(1, D.save('01-machine', '函數機器：投入 x，機器把它乘 2 再加 1，吐出 y。投 3 得 7，投負 2 得負 3，投 0 得 1'))
f = lambda x: (x - 2) ** 2 - 3
P = XY((-1.5, 5.5), (-4, 7), 420, 300)
P.fn(f)
for x in range(-1, 6):
    P.pt(x, f(x), '', r=4.5)
P.pt(2, -3, '(2, −3)', dx=0, dy=20, anchor='middle')
ch.rep(2, P.save('01-parabola', '把七個點標在坐標平面上連成平滑曲線：一條開口向上的拋物線，最低點在 2 逗號負 3') + '\n\n' + LAB('transform'))
P = XY((-4.5, 4.5), (-2.6, 2.6), 440, 300, yt=[-2, -1, 1, 2])
P.fn(lambda x: 1 / x, a=-4.5, b=-0.05).fn(lambda x: 1 / x, a=0.05, b=4.5)
for x in (-4, -2, -1, -0.5, 0.5, 1, 2, 4):
    P.pt(x, 1 / x, '')
P.lab(1.2, 1.9, 'x 越接近 0，y 衝得越高', GREY, fs=12).lab(-4.3, 1.0, '左右兩支永遠碰不到兩條軸', GREY, fs=12)
ch.rep(3, P.save('01-reciprocal', 'y 等於 x 分之 1 的圖：兩支分開的曲線，一支在右上、一支在左下，越靠近 0 越陡，越遠越貼近 x 軸'))
P = XY((-1.5, 5.5), (0, 13), 420, 300, yt=[3, 4, 7, 12])
P.fn(lambda x: (x - 2) ** 2 + 3).fn(lambda x: x * x, GREY, dash='5 4', sw=1.8)
for x in range(-1, 6):
    P.pt(x, (x - 2) ** 2 + 3, '')
P.pt(2, 3, '').lab(3.1, 1.6, '最低點 (2, 3)', RED, bold=True).lab(-1.2, 4.2, 'y = x²', GREY, fs=12).seg((0, 0.4), (2, 0.4), GREEN, 2, arrow='end').lab(1, 1.2, '右 2', GREEN, 'middle', fs=12).seg((2.25, 0.2), (2.25, 2.8), GREEN, 2, arrow='end').lab(2.4, 1.5, '上 3', GREEN, fs=12)
ch.rep(4, P.save('01-shift', 'y 等於 x 減 2 的平方加 3：把虛線的 y 等於 x 平方往右移 2、往上移 3，最低點從原點搬到 2 逗號 3'))
ch.save()

# ---------------------------------------------------------------- 第 2 章
ch = Chapter('math2', '02-二次函數與多項式')
g = lambda x: x * x - 6 * x + 5
P = XY((-0.8, 6.8), (-5, 6), 440, 300)
P.fn(g).seg((3, -5), (3, 6), GREY, 1.5, '5 4').pt(0, 5, '(0, 5)').pt(6, 5, '(6, 5)', dx=-8, anchor='end').pt(1, 0, '', GREEN).pt(5, 0, '', GREEN).lab(3, 0.7, '穿過 x 軸於 1 和 5', GREEN, 'middle', fs=12).pt(3, -4, '頂點 (3, −4)', dx=14, dy=5).pt(2, -3, '').pt(4, -3, '')
P.lab(3.1, 4.2, '對稱軸 x = 3', GREY, fs=12)
ch.rep(1, P.save('02-vertex', 'y 等於 x 平方減 6x 加 5 的圖：開口向上，頂點在 3 逗號負 4，穿過 x 軸於 1 和 5，左右對稱於直線 x 等於 3'))
D = Dia(440, 210, 14)
D.line([(40, 40), (400, 40)], INK, 7).text(220, 26, '牆（這一邊不用繩子）', GREY).path('M90 44V160H350V44', RED, 3, MINT).text(220, 110, '面積 ＝ x(20 − 2x)', bold=True).text(78, 106, 'x', RED, 16, 'end', True).text(362, 106, 'x', RED, 16, 'start', True).text(220, 184, '20 − 2x', RED, 16, bold=True)
ch.rep(2, D.save('02-garden', '靠牆圍菜園：牆的那一邊不用繩子，垂直牆的兩邊各長 x，平行牆的一邊長 20 減 2x'))
c3 = lambda x: x ** 3 - 3 * x
P = XY((-3.3, 3.3), (-20, 20), 440, 300, yt=[-18, -10, 10, 18])
P.fn(c3)
for x in range(-3, 4):
    P.pt(x, c3(x), '')
P.pt(-1, 2, '(−1, 2)', dx=-8, dy=-10, anchor='end').pt(1, -2, '(1, −2)', dx=8, dy=20)
ch.rep(3, P.save('02-cubic', 'y 等於 x 立方減 3x 的圖：從左下升到負 1 逗號 2 的小山頂，降到 1 逗號負 2 的谷底，再一路往右上衝'))
ch.save()

# ---------------------------------------------------------------- 第 3 章
ch = Chapter('math2', '03-指數')
P = XY((-3.5, 5.5), (0, 34), 440, 300, yt=[4, 8, 16, 32])
P.fn(lambda x: 2 ** x)
for x in range(-3, 6):
    P.pt(x, 2 ** x, '')
P.pt(0, 1, '(0, 1)', dx=-10, dy=-10, anchor='end').lab(-3.2, 26, '每往右 1 格，高度變 2 倍', GREY, fs=12).lab(-3.4, 11, '往左越來越貼近 0', GREY, fs=12)
ch.rep(1, P.save('03-growth', 'y 等於 2 的 x 次方的圖：往左越來越貼近 x 軸，通過 0 逗號 1，往右每 1 格變 2 倍，越來越陡') + '\n\n' + LAB('expo'))
P = XY((0, 27.5), (0, 210), 440, 280, xt=[0, 4, 8, 12, 16, 20, 24], yt=[25, 50, 100, 200], xl='小時', yl='剩下的量')
P.fn(lambda t: 200 * 0.5 ** (t / 4))
for t in range(0, 25, 4):
    P.pt(t, 200 * 0.5 ** (t / 4), '')
P.lab(5, 150, '每 4 小時剩一半', GREY, fs=12)
ch.rep(2, P.save('03-decay', '指數衰減的圖：從 200 開始，每 4 小時剩一半，100、50、25、12.5，越來越平，接近 0 但不會到 0'))
ch.save()

# ---------------------------------------------------------------- 第 4 章
ch = Chapter('math2', '04-對數')
D = Dia(480, 130, 14)
D.box(30, 40, 70, 50, '2', fill=SKY, fs=22, bold=True).box(380, 40, 70, 50, '8', fill=SKY, fs=22, bold=True).box(205, 40, 70, 50, '3', fill=SOFT, fs=22, bold=True)
D.path('M100 50Q240 0 378 50', BLUE, 2.2).text(240, 20, '指數：2 的 3 次方是多少？ → 8', BLUE, 13).path('M378 82Q240 132 102 82', RED, 2.2).text(240, 122, '對數：2 要乘幾次才是 8？ → 3', RED, 13)
ch.rep(1, D.save('04-inverse', '指數和對數是同一件事的兩種問法：指數問 2 的 3 次方是多少，答案是 8；對數問 2 要乘幾次才是 8，答案是 3'))
D = Dia(540, 250, 12)
D.text(20, 22, '普通刻度（每格 ＋1000 公尺）', anchor='start', fs=14, bold=True)
X = lambda v: 30 + v / 10000 * 480
D.line([(30, 60), (510, 60)], INK, 2)
for v in range(0, 10001, 1000):
    D.line([(X(v), 54), (X(v), 66)], INK, 1.5).text(X(v), 84, str(v), GREY)
D.dot(X(0) + 2, 60, RED, 5).text(36, 44, '螞蟻、人、樹、101 全擠在這', RED, 11, 'start').dot(X(3952), 60, BLUE, 5).text(X(3952), 44, '玉山', BLUE)
D.text(20, 138, '對數刻度（每格 ×10）', anchor='start', fs=14, bold=True)
Lx = lambda e: 30 + (e + 3) / 9 * 480
D.line([(30, 180), (510, 180)], INK, 2)
for e, s in zip(range(-3, 7), ['0.001', '0.01', '0.1', '1', '10', '100', '1000', '10⁴', '10⁵', '10⁶']):
    D.line([(Lx(e), 174), (Lx(e), 186)], INK, 1.5).text(Lx(e), 204, s, GREY)
for v, s, c in ((0.003, '螞蟻', RED), (1.7, '人', RED), (10, '一棵樹', GREEN), (508, '101', PURPLE), (3952, '玉山', BLUE), (394000, '台灣長度', ORANGE)):
    D.dot(Lx(math.log10(v)), 180, c, 5).text(Lx(math.log10(v)), 162, s, c)
D.text(510, 232, '（公尺）', GREY, anchor='end')
ch.rep(2, D.save('04-logscale', '普通刻度和對數刻度的比較：普通刻度上螞蟻、人、樹、101 大樓全擠在 0 附近分不開；對數刻度每格乘 10，從螞蟻到台灣的長度都能排開'))
ch.save()

# ---------------------------------------------------------------- 第 5 章
ch = Chapter('math2', '05-三角比')
def rt(D, x, y, adj, opp, fill=SOFT):
    D.path(f'M{x} {y}h{adj}v{-opp}z', INK, 2.5, fill).path(f'M{x+adj-12} {y}v-12h12', INK, 1.5)
t35 = math.tan(math.radians(35))
D = Dia(540, 250, 13)
rt(D, 30, 200, 120, 120 * t35); rt(D, 230, 200, 240, 240 * t35, SKY)
for x, s, k in ((30, 1, ''), (230, 2, "′")):
    D.path(f'M{x+30} 200A30 30 0 0 0 {x + 30*math.cos(math.radians(35)):.1f} {200 - 30*math.sin(math.radians(35)):.1f}', RED, 2).text(x + 46, 192, '35°', RED, 12)
D.text(90, 220, 'AB ＝ 10', BLUE).text(158, 160, 'BC ＝ 7.0', RED, anchor='start').text(90, 240, '7.0 ÷ 10 ＝ 0.700', bold=True)
D.text(350, 220, 'A′B′ ＝ 20', BLUE).text(478, 120, 'B′C′', RED, anchor='start').text(478, 138, '＝ 14.0', RED, anchor='start').text(350, 240, '14.0 ÷ 20 ＝ 0.700 ← 一樣！', bold=True)
ch.rep(1, D.save('05-similar', '兩個都有 35 度角的直角三角形，一小一大：小的鄰邊 10、對邊 7；大的鄰邊 20、對邊 14。對邊除以鄰邊都是 0.7'))
D = Dia(480, 230, 14)
rt(D, 110, 180, 220, 140)
D.path('M146 180A36 36 0 0 0 140.4 160.7', RED, 2).text(160, 172, 'θ', RED, 16, bold=True).text(205, 100, '斜邊 (hyp)', PURPLE, anchor='end', bold=True).text(340, 114, '對邊 (opp)', RED, anchor='start', bold=True).text(220, 202, '鄰邊 (adj)', BLUE, bold=True)
D.text(240, 224, 'sin θ ＝ 對 ÷ 斜　　cos θ ＝ 鄰 ÷ 斜　　tan θ ＝ 對 ÷ 鄰', fs=13)
ch.rep(2, D.save('05-sohcahtoa', '直角三角形三個邊的名字：θ 對面的是對邊，θ 旁邊貼著直角的是鄰邊，最長的是斜邊。sin 是對邊除以斜邊，cos 是鄰邊除以斜邊，tan 是對邊除以鄰邊'))
D = Dia(480, 190, 13)
D.box(40, 30, 120, 120, r=0, fill=SOFT).line([(40, 150), (160, 30)], RED, 2.5).text(100, 170, '1').text(170, 96, '1', anchor='start').text(86, 84, '√2', RED, bold=True).text(72, 142, '45°', RED, 12)
D.text(220, 70, 'sin 45° ＝ 1/√2 ＝ √2/2 ≈ 0.7071', anchor='start').text(220, 98, 'cos 45° ＝ 1/√2 ＝ √2/2 ≈ 0.7071', anchor='start').text(220, 126, 'tan 45° ＝ 1/1 ＝ 1', anchor='start')
ch.rep(3, D.save('05-45', '邊長 1 的正方形沿對角線切開，得到兩股都是 1、斜邊是根號 2 的等腰直角三角形，所以 sin 45 度和 cos 45 度都是 2 分之根號 2，tan 45 度是 1'))
D = Dia(360, 230, 13)
hh = 160 * math.sqrt(3) / 2 * 1.0
D.path(f'M180 30L90 {30+155.9:.1f}L270 {30+155.9:.1f}z', INK, 2.5, SOFT).line([(180, 30), (180, 185.9)], RED, 2.2, '6 4')
D.text(122, 104, '2', anchor='end', bold=True).text(238, 104, '2', anchor='start', bold=True).text(135, 206, '1').text(225, 206, '1').text(188, 130, '√3', RED, anchor='start', bold=True).text(170, 66, '30°', BLUE, 12, 'end').text(114, 178, '60°', BLUE, 12, 'start')
ch.rep(4, D.save('05-3060', '邊長 2 的正三角形從頂點往下切到底邊中點：得到斜邊 2、短股 1、長股根號 3 的直角三角形，頂上的角是 30 度，底下的角是 60 度') + '''

| | sin | cos | tan |
|---|---|---|---|
| 30°（對邊 1、鄰邊 √3、斜邊 2） | 1/2 | √3/2 ≈ 0.866 | 1/√3 ≈ 0.577 |
| 60°（對邊 √3、鄰邊 1、斜邊 2） | √3/2 ≈ 0.866 | 1/2 | √3 ≈ 1.732 |''')
D = Dia(520, 270, 13)
D.line([(20, 240), (500, 240)], INK, 3).box(400, 60, 70, 180, r=0, fill='#d0d7de').line([(90, 240), (90, 190)], INK, 3).circle(90, 182, 8, fill=SOFT)
D.line([(98, 182), (400, 182)], GREY, 1.8, '6 4').line([(98, 182), (400, 60)], RED, 2.5).path('M150 182A52 52 0 0 0 146.2 162.5', RED, 2).text(176, 174, '35°', RED, bold=True)
D.line([(488, 60), (488, 180)], BLUE, 1.5, arrow='both').text(496, 124, 'h', BLUE, 16, 'start', True).text(250, 202, '20 m', bold=True).line([(70, 184), (70, 238)], GREY, 1.5, arrow='both').text(62, 216, '1.5 m', GREY, 12, 'end')
D.text(435, 50, '樓頂').text(250, 262, '地面', GREY, 12).text(250, 170, '和眼睛同高的水平線', GREY, 11)
ch.rep(5, D.save('05-building', '量大樓高度：人站在離大樓 20 公尺的地方，眼睛離地 1.5 公尺，仰角 35 度。眼睛到樓頂的視線、水平線和大樓牆面圍成一個直角三角形，眼睛以上的高度是 h'))
D = Dia(420, 250, 13)
cx, cy, r = 170, 130, 100
ex, ey = cx + r * math.cos(1), cy - r * math.sin(1)
D.circle(cx, cy, r, GREY, 'none', 1.8).path(f'M{cx} {cy}L{cx+r} {cy}A{r} {r} 0 0 0 {ex:.1f} {ey:.1f}z', INK, 2, SOFT).path(f'M{cx+r} {cy}A{r} {r} 0 0 0 {ex:.1f} {ey:.1f}', RED, 4)
D.text(cx + 50, cy + 18, 'r', BLUE, 15, bold=True).text(cx + 18, cy - 40, 'r', BLUE, 15, bold=True).text(cx + r + 6, cy - 50, '弧長 ＝ r', RED, anchor='start', bold=True).text(cx + 30, cy - 10, '1 rad', PURPLE, 12, 'start')
D.text(258, 206, '弧長剛好等於半徑時，', GREY, 12, 'start').text(258, 224, '圓心角 ＝ 1 弧度 ≈ 57.3°', GREY, 12, 'start')
ch.rep(6, D.save('05-radian', '弧度的定義：圓上截一段弧，弧長剛好等於半徑的時候，它對應的圓心角就是 1 弧度，大約 57.3 度'))
ch.save()

# ---------------------------------------------------------------- 第 6 章
ch = Chapter('math2', '06-三角函數與波')
D = Dia(420, 340, 13)
cx, cy, r = 200, 170, 120
th = math.radians(40); px, py = cx + r * math.cos(th), cy - r * math.sin(th)
D.line([(40, cy), (382, cy)], INK, 1.8, arrow='end').line([(cx, 320), (cx, 22)], INK, 1.8, arrow='end').text(392, cy + 5, 'x').text(cx, 16, 'y').circle(cx, cy, r, GREY, 'none', 1.8)
D.line([(cx, cy), (px, py)], INK, 2.5).line([(px, py), (px, cy)], RED, 3).line([(cx, cy + 0.1), (px, cy)], BLUE, 3).dot(px, py, INK, 6)
D.path(f'M{cx+34} {cy}A34 34 0 0 0 {cx+34*math.cos(th):.1f} {cy-34*math.sin(th):.1f}', PURPLE, 2).text(cx + 46, cy - 12, 'θ', PURPLE, 15, bold=True)
D.text(px + 8, py - 8, 'P ＝ (cos θ, sin θ)', anchor='start', bold=True).text(px + 8, (py + cy) / 2 + 4, 'sin θ', RED, anchor='start', bold=True).text((cx + px) / 2, cy + 20, 'cos θ', BLUE, bold=True).text(cx + 40, cy - 58, 'r ＝ 1', GREY, 12).text(cx - 8, cy + 18, 'O', GREY, 12, 'end')
ch.rep(1, D.save('06-unit', '單位圓：半徑 1 的圓，圓上一點 P 和 x 軸正向夾角 θ。P 的 x 座標就是 cos θ，y 座標就是 sin θ') + '\n\n' + LAB('unitcircle'))
def wave(name, f, lab, alt, c=BLUE):
    P = XY((0, 2 * pi + 0.3), (-1.3, 1.3), 500, 220, xt=[k * pi / 2 for k in range(5)], yt=[-1, 1], xf=lambda v: PT[round(v / (pi / 2))])
    P.fn(f, c, 0, 2 * pi)
    P.lab(0.2, 1.12, lab, c, bold=True)
    return P.save(name, alt)
ch.rep(2, wave('06-sin', math.sin, 'sin x', 'sin x 的圖：從 0 出發，在 2 分之 π 爬到最高 1，在 π 回到 0，在 2 分之 3π 掉到最低負 1，在 2π 回到 0，然後重複'))
ch.rep(3, wave('06-cos', math.cos, 'cos x', 'cos x 的圖：形狀和 sin 一樣，只是提前了 2 分之 π。從最高點 1 出發，在 2 分之 π 降到 0，在 π 到最低負 1，在 2π 回到 1', RED))
P = XY((0, 1.5), (-2.4, 3.0), 520, 240, xt=[], yt=[-2, 2], xl='時間', yl='')
b = lambda t: math.sin(2 * pi * 40 * t) + math.sin(2 * pi * 42 * t)
P.fn(b, BLUE, steps=1500, sw=1.3).fn(lambda t: 2 * abs(math.cos(2 * pi * t)), RED, steps=300, sw=2).fn(lambda t: -2 * abs(math.cos(2 * pi * t)), RED, steps=300, sw=2)
P.lab(0.5, 2.4, '大聲', RED, 'middle', bold=True).lab(0.25, 2.4, '小聲', GREY, 'middle').lab(1.0, 2.4, '大聲', RED, 'middle', bold=True).lab(0.75, 2.4, '小聲', GREY, 'middle').lab(1.25, 2.4, '小聲', GREY, 'middle')
ch.rep(4, '兩個頻率接近的波相加後的樣子（示意）：\n\n' + P.save('06-beats', '兩個頻率很接近的波相加：裡面是密密的小波，外面的包絡線慢慢地一大一小起伏，聽起來就是一陣大聲、一陣小聲') + '''

- 外面的「包絡線」（紅線）慢慢起伏，起伏的頻率 = f₁ − f₂（拍頻）。
- 裡面密密的小波，頻率是平均值 (f₁ + f₂)/2。
- 大聲 → 小聲 → 大聲 → 小聲：每秒 |f₁ − f₂| 次。

''' + LAB('beats'))
S = Scope('CH1 1.00V　　M 500µs')
S.fn(lambda x: 2 * math.sin(2 * pi * (x - 0.5) / 4), zero=0)
ch.rep(5, S.save('06-scope', '示波器畫面：一條正弦波，最高點在中線上方 2 格、最低點在下方 2 格，每 4 格重複一次。垂直每格 1 伏特，水平每格 500 微秒') + '\n\n最高點在中線上方 2 格，最低點在下方 2 格；一個完整的波佔水平 4 格。')
ch.save()

# ---------------------------------------------------------------- 第 7 章
ch = Chapter('math2', '07-數列與級數')
D = Dia(460, 150, 13)
cols = [RED, BLUE, GREEN]
x = 50
for n in range(1, 4):
    for r_ in range(n):
        for c_ in range(n):
            D.box(x + c_ * 26, 20 + r_ * 26, 24, 24, r=3, fill=cols[max(r_, c_)], sw=0)
    D.text(x + n * 13, 124, ['1', '1 ＋ 3 ＝ 4', '1 ＋ 3 ＋ 5 ＝ 9'][n - 1], bold=True)
    x += n * 26 + 90
ch.rep(3, D.save('07-odd', '奇數相加會拼成正方形：1 是一格；加 3 格的 L 形成為 2 乘 2；再加 5 格的 L 形成為 3 乘 3'))
D = Dia(480, 150, 14)
x, w = 30, 420
for i, s in enumerate(('1/2', '1/4', '1/8', '1/16', '…')):
    ww = w / 2 ** (i + 1) if i < 4 else w / 16
    D.box(x, 20, ww, 90, s if ww > 24 else '', r=0, fill=[SKY, SOFT, PINK, MINT, '#eee'][i], fs=14 if ww > 50 else 11)
    x += ww
D.text(240, 136, '全部加起來 ＝ 整張紙 ＝ 1', bold=True)
ch.rep(6, D.save('07-halves', '把一張紙先塗一半，再塗剩下的一半，再塗一半：每次塗的面積是二分之一、四分之一、八分之一，越來越小，全部加起來剛好是整張紙'))
ch.save()

# ---------------------------------------------------------------- 第 8 章
ch = Chapter('math2', '08-極限')
P = XY((-1.5, 3.4), (-1, 4.4), 440, 290)
P.fn(lambda x: x + 1).pt(1, 2, '洞：(1, 2) 沒有定義', dx=14, dy=8, hollow=True, r=6, bold=False)
ch.rep(3, P.save('08-hole', 'y 等於 x 減 1 分之 x 平方減 1 的圖：是一條直線 y 等於 x 加 1，但在 1 逗號 2 的位置有一個空心圓圈，表示那一點沒有定義'))
P = XY((0, 3.3), (0, 105), 440, 260, xt=[0, 1, 2, 3], yt=[30, 60, 90], xl='時數', yl='費用')
for i in range(3):
    P.seg((i, 30 * (i + 1)), (i + 1, 30 * (i + 1)), BLUE, 3.5).pt(i, 30 * (i + 1), '', BLUE, r=6).pt(i + 1, 30 * (i + 1), '', BLUE, r=6, hollow=True)
P.lab(0.15, 98, '● 包含這一點　○ 不包含這一點', GREY, fs=12)
ch.rep(4, P.save('08-step', '停車費的階梯圖：0 到未滿 1 小時是 30 元，1 到未滿 2 小時是 60 元，2 到未滿 3 小時是 90 元。每一階的左端是實心點，右端是空心點'))
P = XY((-0.4, 4.6), (-0.4, 3.6), 420, 270)
P.fn(lambda x: 1 / x, a=0.05, b=4.6).lab(2.2, 0.75, '越往右越貼近 x 軸，但不碰到', GREY, fs=12).lab(0.45, 3.2, '越靠近 0 衝得越高', GREY, fs=12)
ch.rep(5, P.save('08-asymptote', 'y 等於 x 分之 1 在 x 大於 0 的部分：靠近 0 的時候往上衝到無限大，x 變大的時候越來越貼近 x 軸但不會碰到'))
ch.save()
