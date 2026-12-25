#!/usr/bin/env python3
"""《為什麼不會倒》的圖。用法：python3 structure/figs/part1.py"""
import sys, pathlib, math
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / 'tools'))
from figlib import *

setbook('structure')
SOFT, SKY, PINK, MINT, LILAC, GREYF = '#fff8c5', '#ddf4ff', '#ffd8d3', '#dafbe1', '#ecdcff', '#f6f8fa'
CONC, EARTH = '#d0d7de', '#e6d5b8'


def ground(D, x1, x2, y, hatch=True):
    D.line([(x1, y), (x2, y)], INK, 2.5)
    if hatch:
        for x in range(int(x1) + 6, int(x2), 14):
            D.line([(x, y), (x - 8, y + 8)], GREY, 1)


def tri(D, x, y, s=12):
    """三角形支承，尖端在 (x, y)"""
    D.path(f'M{x} {y}l{-s} {s*1.5}h{2*s}z', INK, 2, '#fff')


def force(D, x1, y1, x2, y2, c=RED, lab='', dx=6, dy=0, sw=3):
    D.line([(x1, y1), (x2, y2)], c, sw, arrow='end')
    if lab:
        D.text(x2 + dx, y2 + dy, lab, c, 12, 'start' if dx >= 0 else 'end', True)


# ---------------------------------------------------------------- 第 1 章
D = Dia(540, 280, 13)
ground(D, 20, 520, 250)
D.box(170, 110, 200, 140, fill=GREYF, r=0).path('M150 110L270 40L390 110z', INK, 2.5, PINK)
D.box(200, 190, 40, 60, fill='#fff', r=0).box(290, 150, 50, 40, fill=SKY, r=0)
force(D, 270, 8, 270, 36, BLUE, '雪、積水', 8, -8)
force(D, 270, 132, 270, 172, INK, '', 0, 0); D.text(270, 126, '靜載重：房子自己的重量', fs=12, bold=True)
D.circle(255, 215, 7, fill=SOFT).line([(255, 222), (255, 242)], INK, 2)
D.text(100, 216, '活載重：', ORANGE, 12, 'end', True).text(100, 232, '人、家具', ORANGE, 12, 'end').line([(104, 220), (244, 220)], ORANGE, 1.5, '4 3', arrow='end')
force(D, 40, 140, 146, 140, GREEN, '', 0, 0); D.text(92, 130, '風', GREEN, 13, bold=True)
D.line([(400, 262), (500, 262)], RED, 3, arrow='both').text(450, 278, '地震：地面左右搖', RED, 12, bold=True)
D.save('01-loads', '房子要承受的各種載重')
D = Dia(540, 300, 13)
ground(D, 60, 480, 262)
D.box(120, 40, 300, 22, '樓板', fill=CONC, r=0, fs=12).box(120, 62, 300, 26, '梁', fill=SKY, r=0, fs=12, bold=True)
D.box(130, 88, 30, 130, fill=MINT, r=0).box(380, 88, 30, 130, fill=MINT, r=0).text(145, 158, '柱', fs=12, bold=True).text(395, 158, '柱', fs=12, bold=True)
D.box(104, 218, 82, 24, '基礎', fill=SOFT, r=0, fs=12).box(354, 218, 82, 24, '基礎', fill=SOFT, r=0, fs=12)
force(D, 270, 6, 270, 36, RED, '重量', 8, -8)
for x in (145, 395):
    D.line([(270, 75), (x + (40 if x < 270 else -40), 75)], RED, 2.5, arrow='end').line([(x, 96), (x, 210)], RED, 2.5, arrow='end').line([(x, 246), (x, 284)], RED, 2.5, arrow='end')
D.text(270, 294, '土地', fs=12, bold=True).text(480, 150, '重量一定要有一條', GREY, 12).text(480, 168, '不中斷的路', GREY, 12).text(480, 186, '一路走到地上', GREY, 12)
D.save('01-path', '力的路徑：重量怎麼一路傳到地上')
D = Dia(540, 210, 13)
D.box(60, 96, 420, 12, fill=SOFT, r=2); tri(D, 200, 108, 14); ground(D, 150, 250, 129, False)
D.box(68, 60, 44, 36, '30\n公斤', fill=PINK, fs=11).box(424, 72, 44, 24, '15\n公斤', fill=SKY, fs=10)
D.line([(90, 150), (200, 150)], RED, 1.5, arrow='both').text(145, 168, '1 公尺', RED, 12).line([(200, 150), (446, 150)], BLUE, 1.5, arrow='both').text(323, 168, '2 公尺', BLUE, 12)
D.text(145, 192, '30 × 1 ＝ 30', RED, 13, bold=True).text(323, 192, '15 × 2 ＝ 30', BLUE, 13, bold=True).text(234, 192, '＝', fs=14, bold=True).text(270, 24, '力矩 ＝ 力 × 到支點的距離。兩邊一樣大，就平衡。', bold=True)
D.save('01-moment', '翹翹板的力矩平衡')

# ---------------------------------------------------------------- 第 2 章
D = Dia(560, 200, 12)
X = [60, 170, 280, 390, 500]
for x, nm, sub in zip(X, ('壓', '拉', '彎', '剪', '扭'), ('被擠短', '被拉長', '一邊擠、一邊拉', '被錯開', '被轉')):
    D.text(x, 22, nm, fs=18, bold=True).text(x, 190, sub, GREY, 12)
x = X[0]; D.box(x - 16, 62, 32, 76, fill=CONC, r=2); force(D, x, 34, x, 60); force(D, x, 166, x, 140)
x = X[1]; D.box(x - 10, 62, 20, 76, fill=CONC, r=2); force(D, x, 62, x, 36, BLUE); force(D, x, 138, x, 164, BLUE)
x = X[2]; D.path(f'M{x-44} 84Q{x} 122 {x+44} 84L{x+44} 98Q{x} 136 {x-44} 98z', INK, 2, CONC); tri(D, x - 38, 100, 8); tri(D, x + 38, 100, 8); force(D, x, 54, x, 92)
x = X[3]; D.box(x - 34, 86, 34, 28, fill=CONC, r=0).box(x, 96, 34, 28, fill=CONC, r=0); force(D, x - 17, 56, x - 17, 84); force(D, x + 17, 154, x + 17, 126)
x = X[4]; D.box(x - 12, 60, 24, 80, fill=CONC, r=2); D.path(f'M{x-22} 70A22 9 0 0 0 {x+22} 70', RED, 2.5); D.raw(f'<path d="M{x+22} 70l-9 -1l5 8z" fill="{RED}"/>'); D.path(f'M{x+22} 130A22 9 0 0 0 {x-22} 130', RED, 2.5); D.raw(f'<path d="M{x-22} 130l9 1l-5 -8z" fill="{RED}"/>')
D.save('02-five', '五種受力：壓、拉、彎、剪、扭')
D = Dia(540, 220, 13)
D.path('M60 70Q270 130 480 70L480 120Q270 180 60 120z', INK, 2, GREYF)
D.path('M60 70Q270 130 480 70', RED, 4).path('M60 120Q270 180 480 120', BLUE, 4).path('M60 95Q270 155 480 95', GREY, 1.5, 'none', '6 4')
tri(D, 76, 122, 12); tri(D, 464, 122, 12); force(D, 270, 30, 270, 92, INK, '重量', 8, -40)
D.text(150, 70, '上緣：被擠短（壓）', RED, 12, bold=True).text(270, 186, '下緣：被拉長（拉）', BLUE, 12, bold=True).text(500, 100, '中間：', GREY, 11, 'start').text(500, 114, '不長', GREY, 11, 'start').text(500, 128, '不短', GREY, 11, 'start')
D.text(270, 212, '彎曲其實是「上面壓、下面拉」同時發生', bold=True)
D.save('02-bend', '梁彎曲時上面受壓、下面受拉')

# ---------------------------------------------------------------- 第 3 章
P = XY((0, 10), (0, 10), 480, 260, xt=[], yt=[], xl='被拉長多少', yl='拉力', fs=12, grid=False)
P.curve([(0, 0), (1.6, 8.2)], RED, 3).pt(1.6, 8.2, '', RED).lab(1.9, 8.6, '脆：幾乎沒變形就突然斷', RED, fs=12, bold=True).lab(1.9, 7.7, '（玻璃、粉筆、沒有鋼筋的混凝土）', RED, fs=11)
P.curve([(0, 0), (1.2, 5), (2, 5.3), (4, 6.2), (6.5, 6.6), (8.6, 6.2)], BLUE, 3).pt(8.6, 6.2, '', BLUE).lab(4.2, 4.6, '韌：先拉長很多、發出警告，才斷', BLUE, fs=12, bold=True).lab(4.2, 3.7, '（鋼、銅、新鮮的樹枝）', BLUE, fs=11)
P.seg((1.2, 0), (1.2, 5), GREY, 1.2, '4 3').lab(1.3, 0.5, '這之前放手會彈回去', GREY, fs=11)
P.save('03-brittle', '脆的材料和韌的材料')
D = Dia(540, 240, 13)
D.text(135, 18, '只有混凝土', bold=True).text(405, 18, '加了鋼筋', bold=True)
for x0, rc in ((20, False), (290, True)):
    D.path(f'M{x0} 70Q{x0+115} 96 {x0+230} 70L{x0+230} 120Q{x0+115} 146 {x0} 120z', INK, 2, CONC)
    tri(D, x0 + 14, 121, 10); tri(D, x0 + 216, 121, 10); force(D, x0 + 115, 36, x0 + 115, 80, INK)
    if rc:
        D.path(f'M{x0+8} 111Q{x0+115} 137 {x0+222} 111', BLUE, 4).text(x0 + 115, 164, '鋼筋放在下面，替混凝土承受拉力', BLUE, 12, bold=True)
    else:
        for k in (-14, 0, 14):
            D.line([(x0 + 115 + k, 132 - abs(k) * 0.12), (x0 + 115 + k * 0.7, 108)], RED, 2)
        D.text(x0 + 115, 164, '下面被拉開，從底部裂上來', RED, 12, bold=True)
D.text(270, 200, '混凝土很耐壓，但一拉就裂；鋼很耐拉。', bold=True).text(270, 222, '把鋼筋埋在會被拉的那一側，兩種材料各做自己擅長的事。', fs=12)
D.save('03-rc', '鋼筋混凝土：鋼筋放在受拉的那一側')

# ---------------------------------------------------------------- 第 4 章
D = Dia(560, 230, 12)
for i, (nm, draw, note, mult) in enumerate((('平放', 'flat', '很容易彎', '1'), ('立著放', 'edge', '同一塊板，硬很多', '約 44 倍'), ('工字梁', 'I', '材料更少，一樣硬', ''))):
    cx = 80 + i * 160
    D.text(cx, 20, nm, fs=15, bold=True)
    if draw == 'flat':
        D.box(cx - 50, 96, 100, 15, fill=SOFT, r=0)
    elif draw == 'edge':
        D.box(cx - 7.5, 50, 15, 100, fill=SOFT, r=0)
    else:
        D.box(cx - 30, 50, 60, 12, fill=SKY, r=0).box(cx - 30, 138, 60, 12, fill=SKY, r=0).box(cx - 4, 62, 8, 76, fill=SKY, r=0)
        D.text(cx + 40, 60, '上翼板：壓', RED, 11, 'start').text(cx + 40, 148, '下翼板：拉', BLUE, 11, 'start').text(cx + 14, 104, '腹板：把兩片撐開', GREY, 11, 'start')
    force(D, cx, 28, cx, 46 if draw != 'flat' else 92, INK)
    D.text(cx, 178, note, fs=12, bold=True)
    if mult:
        D.text(cx, 196, '硬度：' + mult, GREY, 11)
D.text(280, 222, '離中間越遠的材料，抵抗彎曲越有效。所以要把材料放到上下兩端。', bold=True)
D.save('04-shape', '同樣的材料，擺法不同，硬度差很多')
D = Dia(540, 210, 13)
for i, (L, d, lab) in enumerate(((120, 4, '跨度 1：下垂 1'), (240, 32, '跨度 2：下垂 8'))):
    y = 50 + i * 80; x0 = 50
    D.path(f'M{x0} {y}Q{x0 + L/2} {y + d*2} {x0 + L} {y}', INK, 5).line([(x0, y), (x0 + L, y)], GREY, 1, '4 3')
    tri(D, x0 + 4, y + 3, 9); tri(D, x0 + L - 4, y + 3, 9); force(D, x0 + L / 2, y - 34, x0 + L / 2, y - 6 + d)
    D.text(x0 + L + 30, y + 6, lab, anchor='start', bold=True)
D.text(270, 200, '同一根梁、同樣的重量：跨度變 2 倍，中間下垂變 2 × 2 × 2 ＝ 8 倍', fs=12)
D.save('04-span', '跨度加倍，下垂變成八倍')

# ---------------------------------------------------------------- 第 5 章
D = Dia(540, 250, 13)
ground(D, 30, 510, 220)
D.box(80, 150, 50, 70, fill=CONC, r=0); force(D, 105, 100, 105, 146); D.text(105, 240, '短而粗：被壓碎', bold=True, fs=12)
for k in (-12, 0, 12):
    D.line([(105 + k, 160), (105 + k * 1.6, 210)], RED, 1.5)
D.path('M270 60Q310 140 270 220', INK, 8).line([(270, 60), (270, 220)], GREY, 1, '4 3'); force(D, 270, 14, 270, 54); D.text(270, 240, '細而長：突然往旁邊彎（挫屈）', bold=True, fs=12)
D.path('M430 60Q446 100 430 140Q414 180 430 220', INK, 8).line([(380, 140), (424, 140)], GREEN, 5).box(350, 126, 30, 28, fill=MINT, r=3); force(D, 430, 14, 430, 54)
D.text(430, 240, '中間拉住：能撐 4 倍', GREEN, 12, bold=True).text(365, 116, '側撐', GREEN, 11)
D.save('05-buckle', '柱子的兩種壞法：壓碎和挫屈')

# ---------------------------------------------------------------- 第 6 章
D = Dia(540, 230, 13)
D.text(100, 20, '四邊形：一推就歪', RED, 13, bold=True).text(270, 20, '加一根斜的', GREEN, 13, bold=True).text(440, 20, '三角形：推不動', GREEN, 13, bold=True)
D.path('M50 180L50 80L150 80L150 180z', GREY, 1.5, 'none', '5 4').path('M50 180L84 86L184 86L150 180z', INK, 3, 'none'); force(D, 20, 86, 80, 86)
for p in ((50, 180), (84, 86), (184, 86), (150, 180)):
    D.circle(p[0], p[1], 5, fill='#fff')
D.path('M220 180L220 80L320 80L320 180z', INK, 3, 'none').line([(220, 180), (320, 80)], GREEN, 4); force(D, 190, 80, 216, 80)
for p in ((220, 180), (220, 80), (320, 80), (320, 180)):
    D.circle(p[0], p[1], 5, fill='#fff')
D.path('M390 180L440 86L490 180z', INK, 3, 'none'); force(D, 400, 86, 434, 86)
for p in ((390, 180), (440, 86), (490, 180)):
    D.circle(p[0], p[1], 5, fill='#fff')
D.text(270, 210, '三條邊的長度固定，三角形的形狀就固定了。四邊形不行。', bold=True).text(270, 226, '（圓圈是可以轉動的接頭）', GREY, 11)
D.save('06-triangle', '三角形是唯一不會變形的多邊形')
D = Dia(560, 270, 12)
n = 4; x0, dx, yb, yt = 60, 110, 170, 80
bot = [(x0 + i * dx, yb) for i in range(n + 1)]; top = [(x0 + dx / 2 + i * dx, yt) for i in range(n)]
for i in range(n):
    D.line([bot[i], bot[i + 1]], BLUE, 5)
for i in range(n - 1):
    D.line([top[i], top[i + 1]], RED, 5)
for i in range(n):
    out = i in (0, n - 1)
    D.line([bot[i], top[i]], RED if i < n / 2 else BLUE, 5 if out else 3).line([top[i], bot[i + 1]], BLUE if i < n / 2 else RED, 3 if not (i == n - 1) else 5)
for p in bot + top:
    D.circle(p[0], p[1], 5, fill='#fff')
tri(D, bot[0][0], yb + 5, 11); tri(D, bot[-1][0], yb + 5, 11); force(D, bot[2][0], yb + 6, bot[2][0], yb + 48, INK, '重量', 8, -4)
D.text(280, 22, '桁架：把很多三角形接成一根「空心的梁」', bold=True, fs=13).text(280, 60, '上弦：受壓', RED, 12, bold=True).text(150, 196, '下弦：受拉', BLUE, 12, bold=True)
D.text(280, 244, '斜桿：有的受壓、有的受拉，一根隔一根輪流', GREY, 11).text(280, 262, '紅色 ＝ 受壓　　藍色 ＝ 受拉　　每一根桿子只有壓或拉，沒有彎', fs=12)
D.save('06-truss', '桁架：上弦受壓、下弦受拉')

# ---------------------------------------------------------------- 第 7 章
D = Dia(540, 260, 13)
ground(D, 20, 520, 220)
cx, R, r = 270, 150, 116
for k in range(9):
    a1 = math.pi - k * math.pi / 9; a2 = math.pi - (k + 1) * math.pi / 9
    pts = [(cx + R * math.cos(a1), 220 - R * math.sin(a1)), (cx + R * math.cos(a2), 220 - R * math.sin(a2)), (cx + r * math.cos(a2), 220 - r * math.sin(a2)), (cx + r * math.cos(a1), 220 - r * math.sin(a1))]
    D.path('M' + 'L'.join(f'{x:.1f} {y:.1f}' for x, y in pts) + 'z', INK, 1.5, SOFT if k == 4 else CONC)
D.text(cx, 62, '拱心石', fs=12, bold=True); force(D, cx, 14, cx, 44, INK)
D.path(f'M{cx} 84Q{cx-90} 96 {cx-128} 190', RED, 2.5, 'none', '6 4').path(f'M{cx} 84Q{cx+90} 96 {cx+128} 190', RED, 2.5, 'none', '6 4')
D.box(58, 150, 62, 70, '橋台\n頂住', fill=MINT, r=0, fs=11).box(420, 150, 62, 70, '橋台\n頂住', fill=MINT, r=0, fs=11)
D.line([(118, 136), (66, 136)], RED, 3, arrow='end').text(92, 126, '往外推', RED, 12, bold=True).line([(422, 136), (474, 136)], RED, 3, arrow='end').text(448, 126, '往外推', RED, 12, bold=True)
D.text(cx, 150, '每一塊石頭都只受壓', fs=12, bold=True).text(cx, 168, '重量沿著拱的曲線', GREY, 12).text(cx, 184, '擠向兩邊的腳', GREY, 12).text(cx, 252, '拱把「往下的重量」變成「斜斜往外的推力」，所以兩腳一定要有東西頂住', fs=12)
D.save('07-arch', '拱：每一塊都受壓，兩腳往外推')

# ---------------------------------------------------------------- 第 8 章
D = Dia(560, 250, 12)
ground(D, 10, 550, 222, False)
D.box(10, 222, 540, 20, fill=SKY, sw=0, r=0)
t1, t2, ty, dy = 160, 400, 50, 168
D.box(t1 - 7, ty, 14, 182, fill=CONC, r=0).box(t2 - 7, ty, 14, 182, fill=CONC, r=0)
D.path(f'M{t1} {ty}Q280 {ty + 190} {t2} {ty}', RED, 3.5).line([(t1, ty), (30, dy)], RED, 3.5).line([(t2, ty), (530, dy)], RED, 3.5)
D.box(20, dy - 4, 520, 9, fill=INK, r=0)
for k in range(1, 12):
    x = t1 + k * 20; y = ty + 4 * 95 * (k / 12) * (1 - k / 12)
    D.line([(x, y), (x, dy - 4)], BLUE, 1.5)
D.box(8, dy - 16, 30, 30, fill=MINT, r=3).box(522, dy - 16, 30, 30, fill=MINT, r=3)
force(D, t1, ty - 34, t1, ty - 4, INK); force(D, t2, ty - 34, t2, ty - 4, INK)
D.text(280, 30, '主纜：受拉', RED, 13, bold=True).text(300, dy + 46, '吊索（藍色細線）：受拉，把橋面掛在主纜上', BLUE, 12, bold=True).text(t1 + 12, ty - 14, '橋塔：受壓', anchor='start', fs=12, bold=True).text(t2 - 12, ty - 14, '橋塔：受壓', anchor='end', fs=12, bold=True).text(10, dy + 30, '錨碇：拉住主纜', GREEN, 11, 'start', True)
D.save('08-suspension', '懸索橋的各個部分')
D = Dia(560, 220, 12)
D.box(10, 190, 540, 20, fill=SKY, sw=0, r=0)
tx, ty, dy = 280, 30, 150
D.box(tx - 8, ty, 16, 172, fill=CONC, r=0).box(30, dy - 4, 500, 9, fill=INK, r=0)
for k in range(1, 6):
    D.line([(tx, ty + 8 + k * 10), (tx - k * 44, dy - 4)], RED, 2.2).line([(tx, ty + 8 + k * 10), (tx + k * 44, dy - 4)], RED, 2.2)
force(D, tx, ty - 26, tx, ty - 2, INK)
D.text(110, 60, '斜拉索：直接從塔拉到橋面', RED, 12, bold=True).text(tx + 16, ty + 4, '橋塔：受壓', anchor='start', fs=12, bold=True).text(450, 172, '橋面：被拉索往塔的方向擠（受壓）', GREY, 11)
D.text(280, 216, '斜張橋沒有主纜和錨碇，左右的拉索在塔上互相平衡', fs=12)
D.save('08-cablestay', '斜張橋')

# ---------------------------------------------------------------- 第 9 章
D = Dia(560, 250, 12)
for i, (nm, kind) in enumerate((('柱子直接放在土上', 'none'), ('擴大基礎：把面積放大', 'spread'), ('樁：穿過軟土，站到硬層上', 'pile'))):
    x = 95 + i * 185
    D.text(x, 18, nm, fs=12, bold=True)
    D.box(x - 80, 110, 160, 70, fill=EARTH, sw=0, r=0).box(x - 80, 180, 160, 50, fill='#b7a57a', sw=0, r=0).line([(x - 80, 110), (x + 80, 110)], INK, 2)
    D.text(x - 76, 124, '軟土', GREY, 10, 'start').text(x - 76, 222, '硬層', '#fff', 10, 'start')
    D.box(x - 10, 40, 20, 70 if kind != 'none' else 86, fill=CONC, r=0); force(D, x, 24, x, 38, INK, sw=2.5)
    if kind == 'none':
        D.text(x, 150, '壓力集中，陷下去', RED, 11, bold=True)
        for k in (-1, 1):
            D.line([(x + k * 12, 128), (x + k * 26, 118)], RED, 1.5, arrow='end')
    elif kind == 'spread':
        D.box(x - 50, 110, 100, 14, fill=CONC, r=0)
        for k in range(-2, 3):
            D.line([(x + k * 20, 126), (x + k * 20, 144)], BLUE, 1.5, arrow='end')
        D.text(x, 160, '同樣的重量分給大面積', BLUE, 11, bold=True)
    else:
        D.box(x - 30, 110, 60, 12, fill=CONC, r=0)
        for k in (-20, 0, 20):
            D.box(x + k - 4, 122, 8, 66, fill=CONC, r=0)
        D.text(x + 36, 160, '樁', fs=11, anchor='start', bold=True)
D.text(280, 246, '壓力 ＝ 重量 ÷ 面積。面積越大，土受的壓力越小。', bold=True)
D.save('09-footing', '三種把重量交給土地的方式')

# ---------------------------------------------------------------- 第 10 章
D = Dia(540, 240, 13)
ground(D, 20, 520, 200)
D.path('M90 200L90 60L170 60L170 200', GREY, 1.5, 'none', '5 4').path('M130 200L96 62L176 62L210 200z', INK, 2.5, GREYF)
for k in (1, 2, 3):
    D.line([(130 - k * 8.5, 200 - k * 34.5), (210 - k * 8.5, 200 - k * 34.5)], INK, 1.5)
D.line([(60, 218), (170, 218)], RED, 3, arrow='end').text(115, 236, '① 地面突然往右', RED, 12, bold=True)
D.line([(180, 50), (110, 50)], BLUE, 2, '5 3', arrow='end').text(145, 40, '② 上面「想留在原地」', BLUE, 12, bold=True)
D.text(370, 70, '房子沒有被「推」。', bold=True).text(370, 92, '是地面帶著房子的腳跑掉，', fs=12).text(370, 110, '上面因為慣性跟不上。', fs=12).text(370, 140, '越重的樓層，越不想動，', GREY, 12).text(370, 158, '被扯的力就越大。', GREY, 12).text(370, 186, '地震力 ≈ 重量 × 搖得多猛', RED, 12, bold=True)
D.save('10-inertia', '地震時房子為什麼會受力：慣性')
D = Dia(560, 250, 12)
for i, (nm, kind, note) in enumerate((('耐震', 'strong', '梁柱做強、做韌\n硬撐，可以壞但不能倒'), ('制震', 'damp', '加裝阻尼器\n把搖晃的能量吸掉'), ('隔震', 'iso', '房子和地面之間墊一層\n地面搖，房子不太動'))):
    x = 95 + i * 185
    D.text(x, 20, nm, fs=16, bold=True)
    ground(D, x - 80, x + 80, 190)
    yb = 190 if kind != 'iso' else 176
    D.box(x - 40, yb - 120, 80, 120, fill=GREYF, r=0, sw=3 if kind == 'strong' else 2)
    for k in (1, 2):
        D.line([(x - 40, yb - k * 40), (x + 40, yb - k * 40)], INK, 3 if kind == 'strong' else 1.5)
    if kind == 'damp':
        for k in range(3):
            D.line([(x - 38, yb - k * 40 - 2), (x + 38, yb - k * 40 - 38)], GREEN, 3)
            D.box(x - 9, yb - k * 40 - 27, 18, 14, fill=MINT, r=2, sw=1.5)
    if kind == 'iso':
        for k in (-28, 0, 28):
            D.box(x + k - 9, 176, 18, 14, fill=ORANGE, r=3, sw=1.5)
        D.text(x + 52, 188, '隔震墊', ORANGE, 10, 'start')
    for j, l in enumerate(note.split('\n')):
        D.text(x, 214 + j * 16, l, fs=11, bold=j == 0)
D.save('10-three', '對付地震的三種做法：耐震、制震、隔震')

# ---------------------------------------------------------------- 第 11 章
D = Dia(540, 260, 13)
ground(D, 20, 520, 236)
D.box(240, 40, 60, 196, fill=GREYF, r=0)
for k in range(1, 9):
    D.line([(240, 40 + k * 22), (300, 40 + k * 22)], GREY, 1)
for i, y in enumerate((60, 100, 140, 180, 215)):
    L = 110 - i * 18
    D.line([(230 - L, y), (232, y)], GREEN, 3, arrow='end')
D.text(110, 36, '越高的地方風越大', GREEN, 12, bold=True)
for k in range(3):
    cx = 340 + k * 52; cy = 90 + (k % 2) * 60
    D.path(f'M{cx + 16} {cy}A16 16 0 1 {1 if k % 2 else 0} {cx - 16} {cy}', BLUE, 2, 'none'); D.raw(f'<path d="M{cx - 16} {cy}l-4 {9 if k % 2 == 0 else -9}l9 -2z" fill="{BLUE}"/>'.replace('--', ''))
D.text(410, 200, '背風面：一左一右輪流', BLUE, 12, bold=True).text(410, 218, '甩出旋渦，把大樓左右推', BLUE, 12)
D.circle(270, 70, 12, fill=YEL, sw=2).line([(270, 44), (270, 58)], INK, 1.5).text(270, 28, '阻尼器（大鐘擺）', fs=12, bold=True)
D.save('11-wind', '風怎麼推高樓')

# ---------------------------------------------------------------- 第 12 章
flowv('12-process', '一棟房子從想法到完工', ['① 業主提出需求：要蓋什麼、多大、預算多少', '② 地質鑽探：這塊地底下是什麼土', '③ 建築師設計：空間、外觀、動線', '④ 結構技師計算：梁柱多粗、鋼筋多少、基礎多深', '⑤ 政府審查：符合法規才發建造執照', '⑥ 施工：基礎 → 一層一層往上 → 裝修', '⑦ 每個階段檢查（勘驗）；完工後檢查合格才能使用'], w=470, bh=32, gap=12, fs=12, fill=SKY)

# ---------------------------------------------------------------- 第 13 章
D = Dia(560, 270, 12)
rows = [('梁橋', '幾公尺到約 300 公尺', 40, SKY, '最簡單：一根梁跨過去'), ('桁架橋', '幾十到約 550 公尺', 72, MINT, '用三角形把梁做高、做輕'), ('拱橋', '幾十到約 600 公尺', 78, SOFT, '全部受壓，兩岸要頂得住'), ('斜張橋', '約 200 到 1100 公尺', 144, LILAC, '塔直接用鋼索拉住橋面'), ('懸索橋', '約 300 到 2000 公尺', 262, PINK, '最長：主纜掛在兩座塔上')]
for i, (nm, rng, w, c, note) in enumerate(rows):
    y = 34 + i * 44
    D.text(66, y + 18, nm, anchor='end', fs=13, bold=True).box(76, y, w, 26, fill=c, r=3).text(84 + w, y + 12, rng, anchor='start', fs=11, bold=True).text(84 + w, y + 26, note, GREY, 10.5, 'start')
D.text(280, 16, '五種橋，各自適合的跨度（一跨最長大約能到多遠）', bold=True, fs=13).text(280, 262, '跨度越長，越要讓材料「只受拉或只受壓」，不要受彎', fs=12)
D.save('13-bridges', '五種橋和它們適合的跨度')
print('figs ok')
