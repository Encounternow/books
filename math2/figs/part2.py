#!/usr/bin/env python3
"""《數學 2》第 9–16 章的圖。用法：python3 math2/figs/part2.py [--apply]"""
import sys, pathlib, math
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / 'tools'))
from figlib import *

SOFT, SKY, PINK, MINT = '#fff8c5', '#ddf4ff', '#ffd8d3', '#dafbe1'
pi = math.pi
PT = ['0', 'π/2', 'π', '3π/2', '2π']

# ---------------------------------------------------------------- 第 9 章
ch = Chapter('math2', '09-微分一變化率')
s = lambda t: 4.9 * t * t
P = XY((0, 2.4), (0, 24), 440, 300, xt=[0, 1, 2], yt=[5, 10, 15, 20], xl='t（秒）', yl='s（公尺）')
P.fn(s).seg((0.6, 4.9 - 14.7 * 0.4), (2.3, 4.9 + 14.7 * 1.3), RED, 2.2).seg((1, 4.9), (2, 4.9), GREY, 1.5, '5 4').seg((2, 4.9), (2, 19.6), GREY, 1.5, '5 4')
P.pt(1, 4.9, '(1, 4.9)', INK, dx=-8, dy=-8, anchor='end').pt(2, 19.6, '(2, 19.6)', INK, dx=-10, dy=-6, anchor='end').lab(1.5, 3.2, '走了 1 秒', GREY, 'middle', fs=12).lab(2.05, 12, '多掉 14.7', GREY, fs=12).lab(1.05, 16.5, '割線斜率 ＝ 14.7', RED, bold=True)
ch.rep(4, P.save('09-secant', 's 等於 4.9 t 平方的曲線，連接 1 逗號 4.9 和 2 逗號 19.6 兩點的直線叫割線，它的斜率 14.7 就是這 1 秒的平均速度') + '\n\n' + LAB('secant'))
D = Dia(540, 280, 12)
ch.rep(11, None) if False else None
P1 = XY((-3.4, 3.4), (-0.6, 9.6), 270, 270, xt=[-3, -1, 1, 3], yt=[1, 4, 9], fs=12, left=30, right=24)
P1.fn(lambda x: x * x).lab(0.3, 8.6, 'f(x) = x²', BLUE, bold=True).lab(-2.9, 2.2, '下坡', GREY, fs=11).lab(1.9, 2.2, '上坡', GREY, fs=11).pt(0, 0, '谷底', GREEN, dx=8, dy=-10, bold=False)
P2 = XY((-3.4, 3.4), (-6.6, 6.6), 270, 270, xt=[-3, -1, 1, 3], yt=[-6, -2, 2, 6], fs=12, left=30, right=24)
P2.fn(lambda x: 2 * x, RED).lab(-3.2, 6.1, "f′(x) = 2x", RED, bold=True).lab(-3.0, -2.2, '負', GREY, fs=11).lab(2.2, 2.2, '正', GREY, fs=11).pt(0, 0, '剛好 0', GREEN, dx=8, dy=16, bold=False)
a = P1.save('09-fx', 'f(x) 等於 x 平方的圖：左邊下坡、右邊上坡，x 等於 0 是谷底')
b = P2.save('09-dfx', '導數 2x 的圖：一條穿過原點的斜線，左邊是負的、右邊是正的、中間剛好是 0')
ch.rep(11, a + '\n\n' + b + '\n\n左圖哪裡下坡，右圖就在哪裡是負的；左圖的谷底，右圖剛好穿過 0。')
ch.save()

# ---------------------------------------------------------------- 第 10 章
ch = Chapter('math2', '10-微分二規則與函數')
D = Dia(460, 260, 13)
D.box(70, 50, 230, 130, '原本的面積\nf × g', r=0, fill=SKY, fs=15).box(300, 50, 70, 130, 'g × Δf', r=0, fill=MINT).box(70, 180, 230, 46, 'f × Δg', r=0, fill=SOFT).box(300, 180, 70, 46, '小角', r=0, fill=PINK, fs=11)
D.line([(70, 34), (298, 34)], BLUE, 1.5, arrow='both').text(185, 26, 'f', BLUE, 16, bold=True).line([(302, 34), (370, 34)], GREEN, 1.5, arrow='both').text(336, 26, 'Δf', GREEN, 14, bold=True)
D.line([(54, 50), (54, 178)], BLUE, 1.5, arrow='both').text(44, 120, 'g', BLUE, 16, 'end', True).line([(54, 182), (54, 226)], ORANGE, 1.5, arrow='both').text(44, 208, 'Δg', ORANGE, 14, 'end', True)
D.text(380, 208, '← Δf × Δg', GREY, 12, 'start').text(380, 224, '   小到可以不管', GREY, 12, 'start')
ch.rep(1, D.save('10-product', '乘法律的面積圖：原本是長 f、寬 g 的長方形。長多了一點 Δf、寬多了一點 Δg 之後，多出右邊一條 g 乘 Δf、下面一條 f 乘 Δg，還有角落很小的一塊 Δf 乘 Δg'))
P = XY((0, 2 * pi + 0.3), (-1.3, 1.3), 500, 240, xt=[k * pi / 2 for k in range(5)], yt=[-1, 1], xf=lambda v: PT[round(v / (pi / 2))], yl='')
P.fn(math.sin, BLUE, 0, 2 * pi).fn(math.cos, RED, 0, 2 * pi, dash='7 4')
for k, (sl, tx) in enumerate(((1, '最陡往上'), (0, '山頂'), (-1, '最陡往下'), (0, '谷底'))):
    x = k * pi / 2
    P.seg((x - 0.45, math.sin(x) - 0.45 * sl), (x + 0.45, math.sin(x) + 0.45 * sl), GREEN, 2.2).pt(x, math.sin(x), '', GREEN)
P.lab(0.5, 1.12, 'sin x', BLUE, bold=True).lab(5.4, 1.12, 'cos x（虛線）', RED, bold=True)
ch.rep(7, P.save('10-sincos', 'sin x 和 cos x 畫在一起：sin 在 0 最陡往上，cos 那裡是 1；sin 在 2 分之 π 到山頂、切線水平，cos 那裡是 0；sin 在 π 最陡往下，cos 是負 1；sin 在 2 分之 3π 到谷底，cos 又是 0') + '''

綠色短線是 sin x 在那一點的切線，它的斜率就是同一個 x 的 cos 值：

| x | sin x 的走勢 | 斜率 ＝ cos x |
|---|---|---|
| 0 | 最陡（往上） | 1 |
| π/2 | 山頂、水平 | 0 |
| π | 最陡（往下） | −1 |
| 3π/2 | 谷底、水平 | 0 |''')
ch.save()

# ---------------------------------------------------------------- 第 11 章
ch = Chapter('math2', '11-微分的應用')
c3 = lambda x: x ** 3 - 3 * x
P = XY((-2.4, 2.4), (-3.4, 3.4), 420, 290)
P.fn(c3).seg((-1.6, 2), (-0.4, 2), GREEN, 2).seg((0.4, -2), (1.6, -2), GREEN, 2).pt(-1, 2, '(−1, 2) 極大', dx=0, dy=-12, anchor='middle').pt(1, -2, '(1, −2) 極小', dx=0, dy=22, anchor='middle')
ch.rep(1, P.save('11-extrema', 'f(x) 等於 x 立方減 3x 的圖：爬到負 1 逗號 2 的山頂（極大），往下降到 1 逗號負 2 的谷底（極小），再往上爬。山頂和谷底的切線都是水平的'))
D = Dia(520, 230, 13)
D.box(20, 20, 480, 130, r=0, fill=SKY, sw=0).box(20, 150, 480, 50, r=0, fill=SOFT, sw=0).line([(20, 150), (500, 150)], INK, 2.5)
D.dot(90, 40, RED, 7).text(102, 38, '溺水者', RED, anchor='start', bold=True).dot(440, 150, BLUE, 7).text(440, 176, '救生員', BLUE, bold=True).dot(250, 150, INK, 5)
D.line([(440, 150), (250, 150)], BLUE, 3.5, arrow='end').line([(250, 150), (94, 45)], RED, 3.5, arrow='end').line([(90, 46), (90, 148)], GREY, 1.5, '5 4')
D.text(82, 104, '40 m', GREY, 12, 'end').text(345, 142, '跑 x', BLUE, bold=True).text(170, 142, '100 − x', GREY, 12).text(190, 90, '游泳', RED, anchor='start', bold=True).text(250, 176, '下水點', GREY, 12)
D.line([(90, 214), (440, 214)], GREY, 1.5, arrow='both').text(265, 208, '100 m', GREY, 12).text(40, 40, '海', BLUE, 12).text(40, 190, '沙灘', ORANGE, 12)
ch.rep(6, D.save('11-lifeguard', '救生員問題：溺水者在沿岸 100 公尺遠、離岸 40 公尺的海裡。救生員先在沙灘上跑一段 x 到下水點，再斜著游過去') + '\n\n' + LAB('lifeguard'))
f = lambda x: x * x - 2
P = XY((0, 2.4), (-2.4, 3), 420, 280, xt=[1])
P.fn(f).seg((1.5, 0), (2, 2), RED, 2.2).seg((2, 0), (2, 2), GREY, 1.5, '5 4').pt(2, 2, '(x₀, f(x₀))', INK, dx=8, dy=4).pt(1.5, 0, 'x₁', RED, dx=0, dy=20, anchor='middle').pt(2, 0, 'x₀', INK, dx=0, dy=20, anchor='middle', r=3.5).pt(math.sqrt(2), 0, '真正的根', GREEN, dx=-6, dy=-10, anchor='end', bold=False)
P.lab(0.15, 2.5, '切線交 x 軸於 x₁，比 x₀ 更接近根', GREY, fs=12)
ch.rep(13, P.save('11-newton', '牛頓法：在曲線 x 平方減 2 上的點 x0 畫切線，切線和 x 軸的交點 x1 比 x0 更接近真正的根') + '\n\n' + LAB('newton'))
ch.save()

# ---------------------------------------------------------------- 第 12 章
ch = Chapter('math2', '12-積分一累積與面積')
P = XY((0, 4.8), (0, 12), 400, 240, xt=[0, 2, 4], yt=[5, 10], xl='t（秒）', yl='v（m/s）')
P.bar(0, 4, 10).seg((0, 10), (4, 10), BLUE, 3).lab(2, 5.6, '長方形：寬 4、高 10', anchor='middle').lab(2, 4, '面積 ＝ 40 ＝ 距離', RED, 'middle', bold=True)
ch.rep(1, P.save('12-const', '速度固定 10 公尺每秒跑 4 秒：速度對時間的圖是一條水平線，下面的長方形寬 4、高 10，面積 40 就是距離'))
P = XY((0, 4.8), (0, 9.5), 400, 240, xt=[0, 2, 4], yt=[4, 8], xl='t', yl='v')
P.fill(lambda t: 2 * t, 0, 4).seg((0, 0), (4, 8), BLUE, 3).seg((4, 0), (4, 8), BLUE, 1.5).lab(2.9, 2.2, '½ × 4 × 8 ＝ 16', RED, 'middle', bold=True)
ch.rep(2, P.save('12-tri', '速度從 0 均勻增加到 8：圖是一條斜線，下面的三角形底 4、高 8，面積 16 就是距離'))
P = XY((0, 3.5), (0, 10), 400, 260, xt=[0, 1, 2, 3], yt=[1, 4, 9], xl='t', yl='v = t²')
for i in range(3):
    P.bar(i, i + 1, (i + 1) ** 2)
P.fn(lambda t: t * t, RED, 0, 3.15).lab(0.15, 8.6, '右和（3 段）', bold=True).lab(0.15, 7.4, '每條長方形的高', GREY, fs=12).lab(0.15, 6.5, '＝ 該段右端點的 t²', GREY, fs=12)
ch.rep(3, P.save('12-right', '用 3 條長方形估 t 平方下面的面積：每條寬 1，高度取該段右端點的值 1、4、9，所以長方形都比曲線高一點，估出來偏大') + '\n\n' + LAB('riemann'))
q = lambda x: x * x - 4
P = XY((0, 3.4), (-4.8, 6), 400, 270, yt=[-4, 5])
P.fill(q, 0, 2, PINK).fill(q, 2, 3, MINT).fn(q).seg((3, 0), (3, 5), BLUE, 1.5).lab(0.9, -1.6, '負：−16/3', RED, 'middle', bold=True).lab(2.3, 3.4, '正：7/3', GREEN, 'end', bold=True).lab(0.2, 5.2, 'y = x² − 4', BLUE, bold=True)
ch.rep(4, P.save('12-signed', 'y 等於 x 平方減 4 的圖：0 到 2 之間曲線在 x 軸下面，面積算負的，是負 3 分之 16；2 到 3 之間曲線在 x 軸上面，面積是正的 3 分之 7'))
P = XY((0, 2.8), (0, 7), 400, 260, xt=[0, 2], yt=[4], xl='t', yl='y = t²')
P.fill(lambda t: t * t, 0, 2).bar(2, 2.18, 4, SOFT, RED).fn(lambda t: t * t, BLUE, 0, 2.6).lab(2.3, 2.0, '← Δx', RED, bold=True).lab(1.45, 0.5, 'A(x)', BLUE, 'middle', bold=True)
P.lab(0.15, 6.4, '新增的細長條：高 ≈ f(2) = 4，寬 = Δx', RED, fs=12).lab(0.15, 5.6, 'A(x + Δx) − A(x) ≈ f(x) · Δx', fs=12).lab(0.15, 4.8, '所以 A′(x) = f(x)', fs=12, bold=True)
ch.rep(5, P.save('12-ftc', '微積分基本定理的圖：t 平方下面從 0 到 x 的面積是 A(x)。x 往右多走一點點 Δx，面積多出一條很窄的長方形，高大約是 f(x)、寬是 Δx，所以面積的變化率就是 f(x)'))
ch.save()

# ---------------------------------------------------------------- 第 13 章
ch = Chapter('math2', '13-積分二技巧與應用')
P = XY((0, 1.2), (0, 1.2), 340, 300, xt=[0, 0.5, 1], yt=[0.5, 1])
P.fill(lambda x: x, 0, 1, SOFT, lambda x: x * x).fn(lambda x: x, BLUE, 0, 1.15).fn(lambda x: x * x, RED, 0, 1.1).pt(0, 0, '', INK).pt(1, 1, '(1, 1)', INK, dx=10, dy=16).lab(0.45, 0.62, 'y = x', BLUE, 'end', bold=True).lab(0.78, 0.45, 'y = x²', RED, bold=True)
ch.rep(1, P.save('13-between', 'y 等於 x 和 y 等於 x 平方在 0 到 1 之間圍出來的區域：上面是直線、下面是拋物線，兩條線在原點和 1 逗號 1 相交'))
D = Dia(480, 260, 13)
prof = lambda x: 40 + 45 * math.sin((x - 80) / 300 * pi) ** 0.8
top = 'M80 130' + ''.join(f'L{x} {130 - prof(x):.1f}' for x in range(80, 381, 10)) + ''.join(f'L{x} {130 + prof(x):.1f}' for x in range(380, 79, -10)) + 'z'
D.path(top, INK, 2, SKY).line([(30, 130), (450, 130)], INK, 1.8, arrow='end').text(458, 135, 'x', anchor='start')
rr = prof(220)
D.raw(f'<ellipse cx="220" cy="130" rx="14" ry="{rr:.1f}" fill="{SOFT}" stroke="{RED}" stroke-width="2.5"/>').line([(220, 130), (220, 130 - rr)], RED, 2).text(240, 100, 'f(x)', RED, anchor='start', bold=True)
D.text(70, 150, 'a', anchor='end', bold=True).text(390, 150, 'b', anchor='start', bold=True).text(120, 40, 'y = f(x)', BLUE, bold=True)
D.text(240, 252, '每一片：半徑 f(x)、厚 dx，體積 π f(x)² dx', GREY, 12)
ch.rep(2, D.save('13-disk', '圓盤法：曲線 y 等於 f(x) 繞 x 軸轉一圈變成一個立體。把它切成很多薄片，每一片是半徑 f(x)、厚度 dx 的圓盤，體積是 π 乘 f(x) 平方乘 dx'))
ch.save()

# ---------------------------------------------------------------- 第 14 章
ch = Chapter('math2', '14-微分方程與模型')
T = lambda t: 25 + 65 * (45 / 65) ** (t / 10)
P = XY((0, 70), (0, 98), 460, 280, xt=list(range(0, 61, 10)), yt=[25, 50, 70, 90], xl='t（分）', yl='T（°C）')
P.seg((0, 25), (62, 25), GREEN, 1.8, '6 4').fn(T, RED, 0, 62)
for t in range(0, 61, 10):
    P.pt(t, T(t), '')
P.lab(36, 18, '室溫 25°C', GREEN, fs=12).lab(22, 62, '一開始降得快，後來越來越慢', GREY, fs=12)
ch.rep(1, P.save('14-cooling', '熱水冷卻的曲線：從 90 度開始，10 分鐘後 70 度，之後降得越來越慢，越來越貼近室溫 25 度的虛線'))
L = lambda t: 100 / (1 + 19 * math.exp(-0.6 * t))
P = XY((0, 17), (0, 112), 440, 270, xt=[], yt=[], xl='t', yl='P')
P.seg((0, 100), (16.5, 100), GREEN, 1.8, '6 4').fn(L, BLUE, 0, 16.5).lab(0.4, 106, 'K（承載量）', GREEN, fs=12).lab(1, 14, '一開始：像指數成長', GREY, fs=12).lab(6, 50, '中段最快', GREY, fs=12).lab(10.5, 88, '快滿了：慢下來', GREY, fs=12)
ch.rep(2, P.save('14-logistic', 'S 形的邏輯斯成長曲線：一開始像指數成長，中段長得最快，接近承載量 K 的時候慢下來，最後貼著 K 的水平虛線'))
ch.save()

# ---------------------------------------------------------------- 第 15 章
ch = Chapter('math2', '15-專題')
def track(x):
    if x <= 4: return 0.5 * x
    if x <= 8: return 2 + 0.5 * (x - 4) - 0.125 * (x - 4) ** 2
    if x <= 12: return 2 - 0.5 * (x - 8)
    return 0.125 * (x - 12) ** 2 - 0.5 * (x - 12)
P = XY((0, 16.8), (-1, 3.2), 520, 250, xt=[0, 4, 8, 12, 16], yt=[-0.5, 1, 2, 2.5], yl='y（1 單位 = 5 m）')
for a, b, c in ((0, 4, BLUE), (4, 8, RED), (8, 12, BLUE), (12, 16, RED)):
    P.fn(track, c, a, b, sw=3)
for x in (0, 4, 8, 12, 16):
    P.pt(x, track(x), '', INK, r=4)
P.pt(6, 2.5, '山頂 (6, 2.5)', GREEN, dx=0, dy=-10, anchor='middle').pt(14, -0.5, '谷底 (14, −0.5)', GREEN, dx=0, dy=20, anchor='middle')
P.lab(1.6, 0.45, '①', BLUE, fs=14).lab(5.2, 1.8, '②', RED, fs=14).lab(10.2, 1.2, '③', BLUE, fs=14).lab(13.2, 0.1, '④', RED, fs=14)
ch.rep(1, P.save('15-track', '雲霄飛車軌道的側面圖，分四段：先直線上坡，接一段拋物線山頂（最高在 6 逗號 2.5），再直線下坡，最後一段拋物線谷底（最低在 14 逗號負 0.5）。接點在 x 等於 4、8、12'))
D = Dia(380, 330, 13)
D.box(60, 30, 250, 250, r=0, fill='#fff', sw=2.5).box(110, 80, 150, 150, '底面', r=0, fill=SKY, fs=16)
for x, y in ((60, 30), (260, 30), (60, 230), (260, 230)):
    D.box(x, y, 50, 50, '剪', r=0, fill=PINK, c=RED)
for x in (110, 260):
    D.line([(x, 30), (x, 280)], GREY, 1.2, '5 4')
for y in (80, 230):
    D.line([(60, y), (310, y)], GREY, 1.2, '5 4')
D.text(85, 302, 'x', RED, 15, bold=True).text(185, 302, '30 − 2x', bold=True).text(285, 302, 'x', RED, 15, bold=True).text(322, 60, 'x', RED, 15, 'start', True).text(322, 160, '30 − 2x', anchor='start', bold=True).text(322, 260, 'x', RED, 15, 'start', True)
D.text(185, 322, '虛線往上摺，就是高 x 的無蓋盒子', GREY, 12)
ch.rep(3, D.save('15-box', '做無蓋盒子：30 乘 30 的紙，四個角各剪掉邊長 x 的正方形，沿虛線往上摺。底面是邊長 30 減 2x 的正方形，盒子高 x') + '\n\n' + LAB('box'))
ch.save()

# ---------------------------------------------------------------- 第 16 章
ch = Chapter('math2', '16-傅立葉與拉普拉斯')
def sq(n):
    return lambda x: 4 / pi * sum(math.sin((2 * k + 1) * x) / (2 * k + 1) for k in range(n))
out = []
for n, lab, alt in ((1, 'N = 1：只有 sin x', '只有一個正弦波'), (2, 'N = 2：加上 sin 3x / 3', '頂部開始變平，但有兩個小駝峰'), (3, 'N = 3：再加 sin 5x / 5', '頂部更平，波紋變細'), (10, 'N = 10：加到 sin 19x / 19', '幾乎是方波了，只剩轉角有小尖角')):
    P = XY((0, 2 * pi + 0.2), (-1.45, 1.45), 265, 170, xt=[0, pi, 2 * pi], yt=[-1, 1], xf=lambda v: PT[round(v / (pi / 2))], fs=12, left=30, right=20, top=30, bottom=26, xl='', yl='')
    P.curve([(0, 1), (pi, 1), (pi, -1), (2 * pi, -1)], '#c9d1d9', 2).fn(sq(n), BLUE, 0, 2 * pi, steps=400, sw=2).text(132, 14, lab, fs=12, bold=True)
    out.append(P.save(f'16-square-{n}', f'用 {n} 個正弦波疊出方波：{alt}'))
ch.rep(1, '\n\n'.join(out) + '\n\n灰線是目標的方波。N = 2 時頂開始變平，但有兩個小駝峰；N = 10 幾乎是方波了，只剩轉角有小尖角。\n\n' + LAB('fourier'))
P = XY((0, 10), (0, 1.15), 440, 250, xt=[1, 3, 5, 7, 9], yt=[0.2, 0.33, 0.5, 1], xl='頻率（倍）', yl='音量')
for k in (1, 3, 5, 7, 9):
    P.bar(k - 0.3, k + 0.3, 1 / k, '#54aeff').lab(k, 1 / k + 0.04, f'1/{k}' if k > 1 else '1', anchor='middle', fs=12)
ch.rep(2, P.save('16-spectrum', '方波的頻譜：只有 1、3、5、7、9 倍頻這些奇數倍有長條，高度依序是 1、3 分之 1、5 分之 1、7 分之 1、9 分之 1，越高頻越小'))
D = Dia(540, 250, 12)
D.text(125, 20, '時間域（t 的世界）', bold=True, fs=13).text(410, 20, 's 域（s 的世界）', bold=True, fs=13)
D.box(20, 34, 210, 70, '微分方程\ndV/dt = −V/RC\n（難：有導數）', fill=PINK).box(300, 34, 220, 70, '代數方程\ns·V = −V/RC + V₀\n（易：移項就好）', fill=MINT)
D.box(20, 160, 210, 60, '答案\nV(t) = V₀ e^(−t/RC)', fill=SOFT).box(300, 160, 220, 60, '解出 V(s)\nV(s) = V₀ / (s + 1/RC)', fill=SOFT)
D.arrow(234, 69, 296, 69, BLUE, 2.5, '翻譯').arrow(410, 108, 410, 156, INK, 2.5, '移項', dx=24, dy=4).arrow(296, 190, 234, 190, RED, 2.5, '查表翻回')
ch.rep(3, D.save('16-laplace', '拉普拉斯轉換的流程：把時間域的微分方程翻譯成 s 域的代數方程，在 s 域用移項解出 V(s)，再查表翻回時間域，得到答案 V(t)'))
ch.save()
