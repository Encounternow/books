#!/usr/bin/env python3
"""《數學》第一本的圖。用法：python3 math/figs/part1.py [--apply]"""
import sys, pathlib, math
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / 'tools'))
from figlib import *

SOFT, SKY, PINK, MINT = '#fff8c5', '#ddf4ff', '#ffd8d3', '#dafbe1'


def flow(name, steps, back, back_text, alt):
    D = Dia(520, 132, 13)
    n = len(steps)
    w = (500 - (n - 1) * 18) / n
    for i, (a, b) in enumerate(steps):
        D.box(10 + i * (w + 18), 16, w, 50, a + '\n' + b, fill=SOFT)
        if i < n - 1:
            D.line([(10 + i * (w + 18) + w, 41), (10 + (i + 1) * (w + 18), 41)], INK, 2, arrow='end')
    xa, xb = 10 + back[0] * (w + 18) + w / 2, 10 + back[1] * (w + 18) + w / 2
    D.line([(xa, 66), (xa, 98), (xb, 98), (xb, 68)], RED, 2, arrow='end').text((xa + xb) / 2, 118, back_text, RED, 13)
    return D.save(name, alt)


def grid(D, x, y, cols, rows, cell, fills=None):
    for r in range(rows):
        for c in range(cols):
            D.box(x + c * cell, y + r * cell, cell, cell, r=0, fill=(fills or {}).get((r, c), '#fff'), sw=1.5)
    return D


# ---------------------------------------------------------------- 第 1 章
ch = Chapter('math', '01-數與數線')
D = Dia(520, 70); numline(D, 26, -5, 5)
ch.rep(1, D.save('01-line', '數線：中間是 0，往右是 1、2、3、4、5，往左是負 1 到負 5') + '\n\n' + LAB('numline'))
D = Dia(520, 110)
X = numline(D, 60, -4, 4)
D.line([(X(3), 34), (X(-2), 34)], RED, 2.5, arrow='end').dot(X(3), 60, BLUE, 6).dot(X(-2), 60, RED, 6).text(X(3), 22, '起點 3', BLUE, bold=True).text(X(-2), 22, '終點 −2', RED, bold=True).text(X(0.5), 26, '往左走 5 格', RED, 12)
ch.rep(2, '3 + (−5)：從 3 往左走 5 格。\n\n' + D.save('01-add', '在數線上算 3 加負 5：從 3 出發往左走 5 格，停在負 2'))
D = Dia(520, 80)
X = numline(D, 30, -7, 5)
for v in (-7, -3, 0, 2, 5):
    D.dot(X(v), 30, RED, 6)
ch.rep(3, D.save('01-order', '數線上標出負 7、負 3、0、2、5 五個點，越左邊的數越小'))
ch.save()

# ---------------------------------------------------------------- 第 2 章
ch = Chapter('math', '02-分數與小數')
D = Dia(520, 70)
numline(D, 26, 0, 2, labels={0: '0', 0.25: '¼', 0.5: '½', 0.75: '¾', 1: '1', 1.25: '5/4', 1.5: '3/2', 1.75: '7/4', 2: '2'}, step=0.25)
ch.rep(1, D.save('02-line', '數線上的分數：0 和 1 之間依序是四分之一、二分之一、四分之三；1 和 2 之間是四分之五、二分之三、四分之七'))
D = Dia(460, 170)
grid(D, 40, 20, 4, 3, 44, {(0, c): PINK for c in range(4)} | {(1, c): SKY for c in range(3)})
D.text(230, 46, '← 橫的一排 4 格 ＝ ⅓ ＝ 4/12', RED, anchor='start').text(230, 90, '← 3 格 ＝ ¼ ＝ 3/12', BLUE, anchor='start').text(230, 134, '全部 12 格', GREY, anchor='start')
ch.rep(2, D.save('02-common', '把一個長方形切成 3 排 4 行共 12 格：一整排 4 格是三分之一，也就是 12 分之 4；3 格是四分之一，也就是 12 分之 3'))
D = Dia(460, 190)
grid(D, 40, 40, 4, 3, 44, {(r, c): '#d8b9ff' for r in range(2) for c in range(3)} | {(2, c): SKY for c in range(3)} | {(r, 3): PINK for r in range(2)})
D.line([(40, 28), (172, 28)], BLUE, 1.5, arrow='both').text(106, 20, '¾（直的 4 份取 3）', BLUE).line([(228, 40), (228, 128)], RED, 1.5, arrow='both').text(238, 80, '⅔（橫的 3 份取 2）', RED, anchor='start')
D.text(238, 110, '紫色重疊的 6 格 ＝ 6/12 ＝ ½', PURPLE, anchor='start', bold=True)
ch.rep(3, D.save('02-multiply', '分數相乘：長方形直的切 4 份取 3 份，橫的切 3 份取 2 份，兩種顏色重疊的部分有 6 格，佔全部 12 格的一半') + '\n\n' + LAB('fracmul'))
ch.save()

# ---------------------------------------------------------------- 第 4 章
ch = Chapter('math', '04-用符號想事情')
D = Dia(460, 130)
D.box(60, 50, 220, 60, '2x', r=0, fill=SKY, fs=18).box(280, 50, 90, 60, '6', r=0, fill=SOFT, fs=18)
D.line([(60, 34), (278, 34)], BLUE, 1.5, arrow='both').text(170, 26, 'x', BLUE, 16).line([(282, 34), (370, 34)], ORANGE, 1.5, arrow='both').text(326, 26, '3', ORANGE, 16).line([(44, 50), (44, 110)], INK, 1.5, arrow='both').text(34, 86, '2', anchor='end', fs=16)
ch.rep(1, D.save('04-distribute', '用面積看分配律：高是 2、寬是 x 加 3 的長方形，可以切成面積 2x 和面積 6 的兩塊'))
D = Dia(520, 120)
x = 30
for n, t in ((1, '4 根'), (2, '7 根'), (3, '10 根')):
    D.text(x + n * 22, 20, f'{n} 個正方形', bold=True)
    for i in range(n):
        D.box(x + i * 44, 36, 44, 44, r=0, sw=3, c='#bc4c00')
    D.text(x + n * 22, 104, t, RED, bold=True)
    x += n * 44 + 70
ch.rep(2, D.save('04-matches', '用火柴棒排正方形：1 個正方形要 4 根，2 個相連的要 7 根，3 個相連的要 10 根，每多一個只多 3 根'))
D = Dia(400, 230)
D.box(80, 50, 150, 150, 'a²', r=0, fill=SKY, fs=20).box(230, 50, 80, 150, 'ab', r=0, fill=SOFT, fs=18)
D.raw('').box(80, 200, 150, 0.1, r=0)
D2 = Dia(400, 300)
D2.box(80, 50, 150, 150, 'a²', r=0, fill=SKY, fs=20).box(230, 50, 80, 150, 'ab', r=0, fill=SOFT, fs=18).box(80, 200, 150, 80, 'ab', r=0, fill=SOFT, fs=18).box(230, 200, 80, 80, 'b²', r=0, fill=PINK, fs=20)
D2.line([(80, 34), (228, 34)], BLUE, 1.5, arrow='both').text(155, 26, 'a', BLUE, 16).line([(232, 34), (310, 34)], RED, 1.5, arrow='both').text(271, 26, 'b', RED, 16)
D2.line([(64, 50), (64, 198)], BLUE, 1.5, arrow='both').text(54, 130, 'a', BLUE, 16, 'end').line([(64, 202), (64, 280)], RED, 1.5, arrow='both').text(54, 246, 'b', RED, 16, 'end')
ch.rep(3, D2.save('04-square', '邊長 a 加 b 的正方形切成四塊：左上是 a 平方，右下是 b 平方，另外兩塊都是 ab，所以 a 加 b 的平方等於 a 平方加 2ab 加 b 平方'))
ch.save()

# ---------------------------------------------------------------- 第 5 章
ch = Chapter('math', '05-一元一次方程式')
D = Dia(500, 210)
D.line([(90, 110), (410, 110)], INK, 5).path('M250 112l-26 60h52z', INK, 2, '#d0d7de').line([(150, 110), (150, 96)], INK, 2).line([(350, 110), (350, 96)], INK, 2)
D.line([(90, 96), (210, 96)], INK, 3).line([(290, 96), (410, 96)], INK, 3)
for i in range(3):
    D.box(98 + i * 30, 66, 26, 28, 'x', fill=SOFT, r=3)
D.circle(198, 82, 10, fill='#f2cc60').text(198, 87, '1', fs=11).box(310, 58, 80, 36, '16', fill='#f2cc60', r=18)
D.text(150, 46, '3x + 1', bold=True, fs=16).text(350, 46, '16', bold=True, fs=16).text(250, 196, '平衡 → 兩邊一樣重', GREEN, bold=True)
ch.rep(1, D.save('05-balance', '平衡的天平：左盤是 3 個各裝 x 枚硬幣的信封加 1 枚硬幣，右盤是 16 枚硬幣，兩邊一樣重') + '\n\n' + LAB('balance'))
D = Dia(500, 130)
D.dot(40, 40, INK, 6).dot(460, 40, INK, 6).text(40, 24, '出發點').text(460, 24, '追上的地方')
D.line([(40, 66), (458, 66)], BLUE, 3, arrow='end').text(250, 60, '哥哥走路：4 × (t + 0.5)', BLUE)
D.line([(40, 100), (458, 100)], RED, 3, arrow='end').text(250, 94, '弟弟騎車：12 × t', RED).text(250, 124, '兩段一樣長', GREY)
ch.rep(6, D.save('05-chase', '追上問題：哥哥先走半小時，走的距離是 4 乘以 t 加 0.5；弟弟騎車走的距離是 12 乘以 t；追上的時候兩段距離一樣長'))
ch.save()

# ---------------------------------------------------------------- 第 6 章
ch = Chapter('math', '06-坐標與直線')
P = Plane((-4, 4), (-3, 4))
P.pt(2, 3, 'A(2, 3)').pt(-3, 1, 'B(−3, 1)', BLUE, dx=-8, anchor='end').pt(0, -2, 'C(0, −2) 在 y 軸上', GREEN)
ch.rep(1, P.save('06-plane', '坐標平面：A 點在往右 2、往上 3 的地方，坐標是 2 逗號 3；B 點是負 3 逗號 1；C 點是 0 逗號負 2，在 y 軸上'))
P = Plane((-3, 3), (-4, 6), u=32)
P.seg((-2.4, -3.8), (2.4, 5.8))
for x in range(-2, 3):
    P.pt(x, 2 * x + 1, f'({x}, {2*x+1})'.replace('-', '−'), dx=12 if x >= 0 else -12, dy=5, anchor='start' if x >= 0 else 'end')
ch.rep(2, P.save('06-line', '把負 2 逗號負 3、負 1 逗號負 1、0 逗號 1、1 逗號 3、2 逗號 5 五個點標在坐標平面上，它們排成一條直線'))
D = Dia(360, 250)
pts = [(60, 220), (120, 220), (120, 130), (180, 130), (180, 40)]
D.line([(40, 250), (200, 10)], BLUE, 2.5).line(pts[:3], RED, 2).line(pts[2:], RED, 2)
for x, y in ((60, 220), (120, 130), (180, 40)):
    D.dot(x, y, INK, 5)
D.text(90, 238, '右 1', RED).text(130, 180, '上 2', RED, anchor='start').text(150, 148, '右 1', RED).text(190, 90, '上 2', RED, anchor='start').text(230, 130, '每往右 1 格，', GREY, anchor='start').text(230, 150, '就往上 2 格', GREY, anchor='start').text(230, 180, '斜率 ＝ 2', BLUE, anchor='start', bold=True)
ch.rep(3, D.save('06-stairs', '把直線畫成樓梯：每往右走 1 格就往上 2 格，所以斜率是 2') + '\n\n' + LAB('line'))
P = Plane((-2, 5), (0, 8), u=32)
P.seg((-0.5, 0), (3.5, 8), BLUE).seg((-1, 8), (5, 2), GREEN).pt(2, 5, '交點 (2, 5)', RED, dx=12, dy=4).pt(0, 1, '', BLUE, r=4).pt(0, 7, '', GREEN, r=4)
a, b = P.P(3.2, 7.6), P.P(4.2, 2.2)
P.text(a[0] + 8, a[1] + 16, 'y = 2x + 1', BLUE, anchor='start', bold=True).text(b[0] - 4, b[1] + 22, 'y = −x + 7', GREEN, bold=True)
ch.rep(4, P.save('06-intersect', '兩條直線 y 等於 2x 加 1 和 y 等於負 x 加 7 畫在同一個坐標平面上，交點是 2 逗號 5'))
P = Plane((-4, 5), (-3, 4))
P.pt(2, 3, 'A').pt(-3, 1, 'B', BLUE).pt(0, -2, 'C', GREEN).pt(4, -1, 'D', PURPLE)
ch.rep(5, P.save('06-exercise', '習題用的坐標平面：上面標了 A、B、C、D 四個點，請讀出它們的坐標'))
ch.save()

# ---------------------------------------------------------------- 第 7 章
ch = Chapter('math', '07-角與三角形')
D = Dia(460, 250)
D.line([(40, 80), (420, 80)], INK, 2.5).line([(40, 180), (420, 180)], INK, 2.5).line([(300, 20), (150, 240)], BLUE, 2.5).text(30, 85, 'L₁', anchor='end', bold=True).text(30, 185, 'L₂', anchor='end', bold=True)
ix1, ix2 = 300 - (80 - 20) * 150 / 220, 300 - (180 - 20) * 150 / 220
for (x, y), nums in (((ix1, 80), '1234'), ((ix2, 180), '5678')):
    for n, (dx, dy) in zip(nums, ((-26, -10), (30, -10), (30, 22), (-26, 22))):
        D.text(x + dx, y + dy, n, RED, 15, bold=True)
D.text(430, 130, 'L₁ ∥ L₂', GREY, anchor='end')
ch.rep(2, D.save('07-parallel', '兩條平行線 L1、L2 被一條斜線切過，在兩個交點各形成四個角：上面的交點是角 1、2、3、4，下面的交點是角 5、6、7、8'))
D = Dia(460, 240)
A, B, C = (230, 50), (110, 210), (370, 210)
D.line([(40, 50), (420, 50)], GREY, 2, dash='6 4').path(f'M{A[0]} {A[1]}L{B[0]} {B[1]}L{C[0]} {C[1]}z', INK, 2.5, SOFT)
D.text(230, 34, 'A', bold=True).text(96, 222, 'B', bold=True).text(384, 222, 'C', bold=True).text(424, 44, '直線 L：過 A 且平行於 BC', GREY, 12, 'end')
D.text(230, 86, '1', GREEN, 16, bold=True).text(196, 66, '2', BLUE, 16, bold=True).text(264, 66, '3', RED, 16, bold=True).text(138, 200, '2', BLUE, 16, bold=True).text(342, 200, '3', RED, 16, bold=True)
ch.rep(3, D.save('07-angle-sum', '證明三角形內角和 180 度：過頂點 A 畫一條平行於底邊 BC 的直線。A 點左邊的角等於 B 角，右邊的角等於 C 角，這三個角剛好排成一條直線') + '\n\n' + LAB('tri'))
D = Dia(480, 220)
D.path('M210 40L110 190L310 190z', INK, 2.5, SOFT).line([(310, 190), (450, 190)], INK, 2.5, dash='7 4').text(210, 28, 'A', bold=True).text(98, 204, 'B', bold=True).text(310, 208, 'C', bold=True).text(452, 208, 'D', bold=True)
D.path('M340 190A30 30 0 0 0 293.4 165', RED, 2).text(350, 166, '外角 ∠ACD', RED, anchor='start', bold=True)
ch.rep(4, D.save('07-exterior', '三角形 ABC 的底邊 BC 往右延長到 D，延長線和 AC 邊夾出來的角 ACD 是外角'))
D = Dia(460, 120)
D.line([(40, 40), (110, 40)], BLUE, 6).line([(110, 40), (215, 40)], GREEN, 6).line([(40, 80), (250, 80)], RED, 6).text(75, 28, '2', BLUE, bold=True).text(162, 28, '3', GREEN, bold=True).text(262, 85, '6 公分的棒子', RED, anchor='start', bold=True)
D.text(232, 45, '← 短的兩根接起來才 5，合不攏', GREY, anchor='start')
ch.rep(5, D.save('07-inequality', '2 公分和 3 公分的棒子接起來只有 5 公分，比 6 公分的棒子短，所以圍不成三角形'))
ch.save()

# ---------------------------------------------------------------- 第 8 章
ch = Chapter('math', '08-面積與體積')
D = Dia(420, 180)
grid(D, 40, 20, 5, 3, 40, {(r, c): SKY for r in range(3) for c in range(5)})
D.text(250, 44, '← 一排 5 塊', anchor='start').text(250, 84, '← 第 2 排', anchor='start').text(250, 124, '← 第 3 排', anchor='start').text(140, 166, '5 × 3 ＝ 15 塊', RED, bold=True)
ch.rep(1, D.save('08-rect', '長 5 公分、寬 3 公分的長方形，可以切成 3 排、每排 5 塊，一共 15 塊邊長 1 公分的小方格'))
D = Dia(520, 170)
D.text(130, 20, '原來的平行四邊形', bold=True).text(400, 20, '切一刀搬過去', bold=True)
D.path('M70 120L100 50L260 50L230 120z', INK, 2.5, SKY).path('M70 120L100 50L100 120z', RED, 2, PINK).text(92, 100, '', RED).text(110, 90, '高 3', anchor='start').text(150, 142, '底 8')
D.arrow(274, 85, 318, 85, INK, 2.5)
D.path('M340 50H500V120H340z', INK, 2.5, SKY).path('M470 120L500 50L500 120z', RED, 2, PINK).text(420, 142, '8').text(352, 90, '3', anchor='start')
ch.rep(2, D.save('08-parallelogram', '平行四邊形：把左邊多出來的三角形切下來，搬到右邊補上去，就變成底 8、高 3 的長方形'))
D = Dia(520, 170)
D.text(100, 20, '一個三角形', bold=True).text(380, 20, '兩個拼起來', bold=True)
D.path('M40 130L100 50L160 130z', INK, 2.5, SKY).text(100, 150, '底 6').line([(100, 50), (100, 130)], GREY, 1.5, dash='4 3').text(108, 116, '高 4', GREY, anchor='start')
D.arrow(190, 90, 236, 90, INK, 2.5)
D.path('M280 130L340 50L400 130z', INK, 2.5, SKY).path('M340 50L460 50L400 130z', INK, 2.5, PINK).text(370, 150, '底 6、高 4 的平行四邊形：6 × 4 ＝ 24').text(370, 166, '三角形是它的一半 → 12', RED, 13, bold=True)
ch.rep(3, D.save('08-triangle', '三角形面積：拿兩個一樣的三角形，把其中一個轉 180 度拼上去，會變成底 6、高 4 的平行四邊形，面積 24，所以一個三角形是一半，12'))
D = Dia(520, 170)
D.path('M70 120L100 50L160 50L220 120z', INK, 2.5, SKY).text(130, 40, '上底 4').text(145, 140, '下底 10').text(110, 90, '高 3', anchor='start')
D.arrow(250, 85, 296, 85, INK, 2.5)
D.path('M320 120L350 50L410 50L470 120z', INK, 2.5, SKY).path('M410 50L500 50L500 50L560 50' if False else 'M410 50L500 50L470 120z', INK, 2.5, PINK)
D.text(380, 40, '上底 4').text(456, 40, '下底 10').text(395, 140, '下底 10 ＋ 上底 4 ＝ 14').text(395, 158, '兩個合起來是底 14、高 3 的平行四邊形', GREY, 12)
ch.rep(4, D.save('08-trapezoid', '梯形面積：拿兩個一樣的梯形，把其中一個倒過來拼上去，會變成底是上底加下底、高不變的平行四邊形，所以梯形是它的一半'))
D = Dia(520, 200)
D.text(110, 20, '切成 16 片', bold=True).text(380, 20, '交錯排成一排', bold=True)
cx, cy, r = 110, 110, 70
for i in range(16):
    a0, a1 = i * math.pi / 8, (i + 1) * math.pi / 8
    D.path(f'M{cx} {cy}L{cx + r*math.cos(a0):.1f} {cy + r*math.sin(a0):.1f}A{r} {r} 0 0 1 {cx + r*math.cos(a1):.1f} {cy + r*math.sin(a1):.1f}z', INK, 1.2, SKY if i % 2 else PINK)
D.arrow(196, 110, 236, 110, INK, 2.5)
w = 27.0
for i in range(8):
    x = 250 + i * w
    D.path(f'M{x} {150}L{x + w/2} {80}L{x + w} {150}z', INK, 1.2, SKY).path(f'M{x + w/2} {80}L{x + w} {150}L{x + w*1.5} {80}z', INK, 1.2, PINK)
D.line([(250, 166), (250 + 8 * w, 166)], RED, 1.5, arrow='both').text(250 + 4 * w, 184, '底 ≈ 半個圓周 ＝ πr', RED).line([(250 + 8.5 * w + 16, 80), (250 + 8.5 * w + 16, 150)], BLUE, 1.5, arrow='both').text(250 + 8.5 * w + 8, 70, '高 ≈ r', BLUE, 12, 'end')
ch.rep(5, D.save('08-circle', '圓面積：把圓切成 16 片扇形，一正一反交錯排成一排，會很像一個平行四邊形，底大約是半個圓周 π 乘 r，高大約是半徑 r，所以面積是 π 乘 r 平方') + '\n\n' + LAB('circle'))
D = Dia(460, 230)
D.raw(f'<ellipse cx="90" cy="60" rx="50" ry="14" fill="{SKY}" stroke="{INK}" stroke-width="2"/><path d="M40 60V170A50 14 0 0 0 140 170V60" fill="{SKY}" stroke="{INK}" stroke-width="2"/>')
D.arrow(160, 115, 200, 115, INK, 2.5).circle(260, 40, 26, fill=PINK).text(296, 45, '上底 πr²', anchor='start').box(220, 76, 200, 80, '側面：長 2πr、高 h', r=0, fill=SKY).circle(260, 192, 26, fill=PINK).text(296, 197, '下底 πr²', anchor='start')
D.line([(220, 166), (420, 166)], RED, 1.5, arrow='both').text(400, 184, '2πr', RED).text(432, 120, 'h', BLUE, anchor='start')
ch.rep(6, D.save('08-cylinder', '圓柱攤開：上下各一個面積 π r 平方的圓，側面攤平是一張長方形，長是圓周 2πr，高是 h'))
ch.save()

# ---------------------------------------------------------------- 第 9 章
ch = Chapter('math', '09-平方根與畢氏定理')
D = Dia(360, 200)
D.path('M80 160L200 160L200 0L200 0' if False else 'M80 160H200V0z', INK, 2.5, SOFT).path('M186 160v-14h14', INK, 1.5)
D.text(140, 180, 'a ＝ 3').text(210, 84, 'b ＝ 4', anchor='start').text(124, 74, 'c ＝ 5', RED, anchor='end', bold=True).text(280, 150, '9 ＋ 16 ＝ 25 ✓', GREEN, bold=True)
ch.rep(1, D.save('09-345', '直角三角形：兩股是 3 和 4，斜邊是 5；3 的平方 9 加 4 的平方 16 等於 5 的平方 25'))
u = 22
D = Dia(460, 330)
ox, oy = 200, 220          # 直角頂點
D.path(f'M{ox} {oy}h{-3*u}v{3*u}h{3*u}z', INK, 2, PINK).path(f'M{ox} {oy}v{-4*u}h{4*u}v{4*u}z', INK, 2, SKY)
ax, ay, bx, by = ox - 3 * u, oy, ox, oy - 4 * u      # 斜邊的兩個端點
D.path(f'M{ax} {ay}L{bx} {by}L{bx - 4*u} {by - 3*u}L{ax - 4*u} {ay - 3*u}z', INK, 2, '#d8b9ff').path(f'M{ox} {oy}L{ax} {ay}L{bx} {by}z', INK, 2.5, SOFT)
D.text(ox - 1.5 * u, oy + 1.5 * u + 6, '9', fs=20, bold=True).text(ox + 2 * u, oy - 2 * u + 6, '16', fs=20, bold=True).text((ax + bx) / 2 - 2 * u, (ay + by) / 2 - 1.5 * u + 6, '25', fs=20, bold=True)
D.text(330, 300, '9 ＋ 16 ＝ 25', RED, 16, bold=True)
ch.rep(2, D.save('09-squares', '在直角三角形的三個邊上各畫一個正方形：邊長 3 的正方形面積 9，邊長 4 的面積 16，斜邊上的正方形面積 25，剛好是前兩個相加') + '\n\n' + LAB('pythag'))
a_, b_ = 90, 150
def proof(D, x0, y0, kind):
    s = a_ + b_
    D.box(x0, y0, s, s, r=0, fill='#fff', sw=2.5)
    if kind == 1:
        P4 = [(x0 + b_, y0), (x0 + s, y0 + b_), (x0 + a_, y0 + s), (x0, y0 + a_)]
        D.path('M' + 'L'.join(f'{x} {y}' for x, y in P4) + 'z', INK, 2, '#d8b9ff').text(x0 + s / 2, y0 + s / 2 + 8, 'c²', fs=22, bold=True)
        for tri in ([(x0, y0), P4[0], P4[3]], [(x0 + s, y0), P4[1], P4[0]], [(x0 + s, y0 + s), P4[2], P4[1]], [(x0, y0 + s), P4[3], P4[2]]):
            D.path('M' + 'L'.join(f'{x} {y}' for x, y in tri) + 'z', INK, 1.5, SOFT)
    else:
        D.box(x0, y0, a_, a_, 'a²', r=0, fill=PINK, fs=20, bold=True).box(x0 + a_, y0 + a_, b_, b_, 'b²', r=0, fill=SKY, fs=20, bold=True)
        D.path(f'M{x0+a_} {y0}h{b_}v{a_}z', INK, 1.5, SOFT).path(f'M{x0+a_} {y0}v{a_}h{b_}z', INK, 1.5, SOFT).path(f'M{x0} {y0+a_}h{a_}v{b_}z', INK, 1.5, SOFT).path(f'M{x0} {y0+a_}v{b_}h{a_}z', INK, 1.5, SOFT)
D = Dia(360, 320); proof(D, 60, 40, 1)
D.line([(60, 26), (300, 26)], GREY, 1.5, arrow='both').text(180, 18, 'a ＋ b', GREY).text(180, 306, '大正方形 ＝ 4 個三角形 ＋ 中間的 c²', bold=True)
ch.rep(3, D.save('09-proof1', '拼法一：邊長 a 加 b 的大正方形裡，四個角各放一個直角三角形，中間剩下一個斜放的正方形，邊長是 c，面積 c 平方'))
D = Dia(360, 320); proof(D, 60, 40, 2)
D.line([(60, 26), (300, 26)], GREY, 1.5, arrow='both').text(180, 18, 'a ＋ b', GREY).text(180, 306, '大正方形 ＝ 4 個三角形 ＋ a² ＋ b²', bold=True)
ch.rep(4, D.save('09-proof2', '拼法二：同樣的大正方形和同樣四個三角形，換一種擺法，兩兩拼成長方形，剩下的是一個 a 平方的正方形和一個 b 平方的正方形'))
P = Plane((0, 5), (0, 7), u=34)
P.seg((1, 2), (4, 6), RED).seg((1, 2), (4, 2), BLUE, dash='6 4').seg((4, 2), (4, 6), BLUE, dash='6 4').pt(1, 2, '(1, 2)', INK, dx=-4, dy=20, anchor='end').pt(4, 6, '(4, 6)', INK)
a, b, c = P.P(2.5, 2), P.P(4, 4), P.P(2.3, 4.2)
P.text(a[0], a[1] + 18, '3', BLUE, bold=True).text(b[0] + 10, b[1], '4', BLUE, anchor='start', bold=True).text(c[0] - 6, c[1], '5', RED, anchor='end', bold=True)
ch.rep(5, P.save('09-distance', '坐標平面上 1 逗號 2 和 4 逗號 6 兩點：往右差 3、往上差 4，連起來是直角三角形的斜邊，長度是 5'))
ch.save()

# ---------------------------------------------------------------- 第 10 章
ch = Chapter('math', '10-統計與機率簡介')
D = Dia(480, 270)
vals = [('50–59', 3), ('60–69', 11), ('70–79', 7), ('80–89', 3), ('90–100', 6)]
D.line([(60, 20), (60, 220), (460, 220)], INK, 2)
for v in range(0, 12, 2):
    y = 220 - v * 17
    D.line([(56, y), (460, y)], '#e6e9ed', 1).text(50, y + 4, str(v), GREY, 12, 'end')
for i, (lab, v) in enumerate(vals):
    D.box(80 + i * 76, 220 - v * 17, 56, v * 17, r=0, fill='#54aeff', sw=1.5).text(108 + i * 76, 238, lab, fs=12).text(108 + i * 76, 214 - v * 17, str(v), bold=True)
D.text(50, 14, '人數', GREY, 12, 'end').text(260, 262, '分數', GREY, 12)
ch.rep(1, D.save('10-histogram', '成績的直方圖：50 到 59 分有 3 人，60 到 69 分有 11 人，70 到 79 分有 7 人，80 到 89 分有 3 人，90 到 100 分有 6 人'))
D = Dia(360, 320)
D.text(210, 20, '第二顆', bold=True).text(22, 190, '第', bold=True).text(22, 208, '一', bold=True).text(22, 226, '顆', bold=True)
for i in range(1, 7):
    D.text(82 + i * 40, 50, str(i), BLUE, bold=True).text(74, 64 + i * 40, str(i), BLUE, bold=True)
    for j in range(1, 7):
        D.box(62 + j * 40, 38 + i * 40, 40, 40, str(i + j), r=0, fill='#f2cc60' if i + j == 7 else '#fff', sw=1)
ch.rep(2, D.save('10-dice', '擲兩顆骰子的 36 種結果：每一格是兩顆點數的和。和是 7 的格子排在對角線上，一共 6 格，是最多的') + '\n\n和是 7 的有 6 格（黃色），是所有點數和裡面最多的。\n\n' + LAB('dice'))
ch.save()

# ---------------------------------------------------------------- 第 11 章
ch = Chapter('math', '11-數學推理與證明')
D = Dia(520, 200)
cols = [RED, BLUE, GREEN, PURPLE]
x = 30
for n in range(1, 5):
    for r in range(n):
        for c in range(n):
            D.box(x + c * 22, 40 + r * 22, 20, 20, r=3, fill=cols[max(r, c)], sw=0)
    D.text(x + n * 11, 24, f'n＝{n}', bold=True).text(x + n * 11, 150, '＋'.join(str(2 * k + 1) for k in range(n)), fs=12).text(x + n * 11, 172, f'＝{n*n}', RED, bold=True)
    x += n * 22 + 54
ch.rep(1, D.save('11-odd', '用方塊看奇數的和：1 是一格；加上 3 格的 L 形變成 2 乘 2；再加 5 格的 L 形變成 3 乘 3；再加 7 格變成 4 乘 4。每次加上去的 L 形剛好是下一個奇數'))
ch.save()

# ---------------------------------------------------------------- 第 12 章
ch = Chapter('math', '12-解題策略')
ch.rep(1, flow('12-polya', [('1. 理解', '題目問什麼'), ('2. 計畫', '用哪種策略'), ('3. 執行', '一步步做'), ('4. 回顧', '合理嗎')], (3, 0), '答案怪怪的？回到第 1 步重讀', '波利亞的解題四步驟：理解題目、擬定計畫、執行、回顧；答案不合理就回到第一步'))
D = Dia(500, 110)
D.line([(60, 50), (440, 50)], INK, 2.5).dot(60, 50, INK, 6).dot(440, 50, INK, 6).text(60, 30, '甲', bold=True).text(440, 30, '乙', bold=True)
D.arrow(70, 70, 150, 70, BLUE, 3).text(110, 90, '小明 50 km/h', BLUE).arrow(430, 70, 350, 70, RED, 3).text(390, 90, '小華 30 km/h', RED).text(250, 40, '240 km', GREY)
ch.rep(2, D.save('12-meet', '相遇問題：甲、乙兩地相距 240 公里，一個人從甲地以時速 50 公里出發，另一個人從乙地以時速 30 公里迎面而來'))
D = Dia(500, 130)
for i, (a, b) in enumerate((('紅包', '400'), ('？', '200'), ('150', '150'))):
    D.box(30 + i * 180, 20, 80, 34, a, fill=SOFT).box(30 + i * 180, 80, 80, 34, b, fill=MINT)
for i, (a, b) in enumerate((('÷ 2', '× 2'), ('− 50', '＋ 50'))):
    D.arrow(114 + i * 180, 37, 206 + i * 180, 37, BLUE, 2.5, a, dy=-8).arrow(206 + i * 180, 97, 114 + i * 180, 97, RED, 2.5, b, dy=-8)
D.text(20, 14, '順著走', BLUE, 12, 'start').text(20, 74, '倒著走', RED, 12, 'start')
ch.rep(3, D.save('12-backward', '倒推法：順著走是紅包先除以 2、再減 50，剩下 150；倒著走就從 150 加 50 得 200，再乘 2 得 400'))
ch.save()

# ---------------------------------------------------------------- 第 13 章
ch = Chapter('math', '13-專題')
ch.rep(1, flow('13-flow', [('問題', '要決定什麼'), ('蒐集數據', '量、查、擲'), ('計算', '用哪一章'), ('檢查', '換方法再算')], (3, 1), '數字怪怪的？回去重量', '專題的流程：問題、蒐集數據、計算、檢查；數字不合理就回去重新量'))
D = Dia(520, 330, 12)
D.box(60, 40, 360, 250, r=0, fill='#fffdf5', sw=3).box(90, 70, 150, 95, '床\n190 × 150', fill=SKY, r=2).box(300, 150, 60, 100, '書桌\n120×60', fill=SOFT, r=2)
D.line([(60, 26), (420, 26)], GREY, 1.5, arrow='both').text(240, 18, '360 cm（圖上 18 cm）', GREY).line([(440, 40), (440, 290)], GREY, 1.5, arrow='both').text(448, 160, '300 cm', GREY, anchor='start').text(448, 178, '（圖上 15 cm）', GREY, 11, 'start')
D.line([(60, 245), (60, 290)], '#fff', 5).path('M60 245A45 45 0 0 1 105 290', BLUE, 1.5, dash='4 3').line([(60, 245), (105, 290)], BLUE, 0.1).text(112, 276, '門 90', BLUE, anchor='start')
D.line([(420, 110), (420, 185)], '#54aeff', 7).text(412, 150, '窗 150', BLUE, anchor='end').text(240, 316, '比例尺 1：20', bold=True)
ch.rep(3, D.save('13-room', '房間平面圖的範例：外框 360 公分乘 300 公分，用 1 比 20 的比例尺畫成 18 公分乘 15 公分；裡面畫了床、書桌，標了門和窗的位置'))
ch.save()
