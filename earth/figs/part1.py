#!/usr/bin/env python3
"""《腳下與頭上》的圖。用法：python3 earth/figs/part1.py"""
import sys, pathlib, math
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / 'tools'))
from figlib import *

setbook('earth')
SOFT, SKY, PINK, MINT, LILAC, GREYF = '#fff8c5', '#ddf4ff', '#ffd8d3', '#dafbe1', '#ecdcff', '#f6f8fa'
LINE = '#c9d1d9'; SAND = '#f3e2c0'; ROCK = '#c8c2b8'; SEA = '#b6e3ff'; MAG = '#ff9b6b'

# ---------------------------------------------------------------- 第 1 章
D = Dia(540, 300, 12.5)
cx, cy, Rr = 200, 420, 300
D.raw(f'<path d="M {cx-230} {cy-192.6} A {Rr} {Rr} 0 0 1 {cx+230} {cy-192.6} L {cx+230} 300 L {cx-230} 300 Z" fill="{SAND}" stroke="{INK}" stroke-width="2"/>')
for k in range(7):
    y0 = 20
    D.line([(40 + k * 62, y0), (40 + k * 62, y0 + 40)], ORANGE, 2, arrow='end')
D.text(470, 40, '太陽光\n（幾乎平行）', ORANGE, 12, 'middle', True)
# 賽伊尼：正上方 (角度 0)，亞歷山卓：7.2 度畫成 24 度方便看
a = math.radians(24)
sx, sy = cx, cy - Rr
ax, ay = cx + Rr * math.sin(a), cy - Rr * math.cos(a)
D.dot(sx, sy, RED, 5); D.text(sx - 8, sy + 22, '賽伊尼\n井底照得到太陽', RED, 12, 'end', True)
D.line([(sx, sy), (sx, 62)], ORANGE, 2, dash='5 4')
# 亞歷山卓的竿子（沿半徑方向）
px, py = cx + (Rr + 60) * math.sin(a), cy - (Rr + 60) * math.cos(a)
D.line([(ax, ay), (px, py)], INK, 4)
D.line([(px, py), (px, ay + 26)], ORANGE, 2, dash='5 4')
D.line([(ax, ay), (px, ay + 26)], GREY, 3)
D.text(ax + 56, ay - 34, '竿子', INK, 12, 'start', True); D.text(px + 10, ay + 44, '影子', GREY, 12, 'start', True)
D.text(px - 6, py + 34, '7.2°', BLUE, 13, 'end', True)
D.dot(ax, ay, RED, 5); D.text(ax - 6, ay + 30, '亞歷山卓', RED, 12, 'middle', True)
D.line([(sx, sy), (cx, cy - 30)], GREY, 1.5, dash='4 4'); D.line([(ax, ay), (cx + 30 * math.sin(a) * 9, cy - 30 * math.cos(a) * 9)], GREY, 1.5, dash='4 4')
D.text(cx + 34, 262, '兩條線在地心的夾角\n也是 7.2°', BLUE, 12, 'start', True)
D.text((sx + ax) / 2 + 4, sy - 8, '約 800 公里', GREEN, 12.5, 'middle', True)
D.save('01-erat', '埃拉托斯特尼量地球的方法：同一天中午，太陽在賽伊尼的正上方，在北邊大約 800 公里的亞歷山卓，竿子的影子顯示陽光偏了 7.2 度，這個角度就是兩地在地心的夾角，是一整圈的五十分之一')

arch('01-scale', '把地球縮成一顆直徑 24 公分的籃球：最高的山只有 0.17 毫米高，最深的海溝 0.2 毫米，大部分的大氣在 0.3 毫米以內，人類鑽過最深的洞只有 0.2 毫米', [
    N('地球直徑 12,742 公里 → 一顆籃球（24 公分）', SKY, bold=True),
    N('聖母峰 8.8 公里', SOFT, br=[('籃球上', '0.17 毫米：摸不出來', GREYF)]),
    N('最深的海溝 約 11 公里', SOFT, br=[('籃球上', '0.2 毫米：一道很淺的刮痕', GREYF)]),
    N('鑽過最深的洞 12 公里', PINK, br=[('籃球上', '0.2 毫米：連皮都沒穿過', GREYF)]),
    N('大部分的天氣發生在 0 到 12 公里高', MINT, br=[('籃球上', '0.2 毫米：一層保鮮膜', GREYF)]),
], w=540, fs=12)

# ---------------------------------------------------------------- 第 2 章
D = Dia(540, 300, 12.5)
cx, cy = 150, 280
for r, col, in [(250, '#d9c7a3'), (247, '#e8a66a'), (136, '#ffcf5c'), (48, '#fff3b0')]:
    D.raw(f'<path d="M {cx} {cy} L {cx} {cy-r} A {r} {r} 0 0 1 {cx+r*math.sin(math.radians(75)):.1f} {cy-r*math.cos(math.radians(75)):.1f} Z" fill="{col}" stroke="{INK}" stroke-width="1.6"/>')
rows = [(248, '地殼', '厚 5 到 70 公里｜固體的岩石', '#d9c7a3'), (190, '地函', '到 2,900 公里深｜固體，但會極慢地流動', '#e8a66a'), (92, '外核', '到 5,150 公里深｜液體的鐵和鎳', '#ffcf5c'), (24, '內核', '到 6,371 公里（地心）｜固體的鐵和鎳，大約五六千度', '#fff3b0')]
for i, (r, n, t, col) in enumerate(rows):
    y = 34 + i * 62
    D.box(296, y, 238, 50, '', INK, col, r=6, sw=1.4)
    a, b = t.split('｜')
    D.text(304, y + 20, n + '｜' + a, INK, 12.5, 'start', True)
    D.text(304, y + 39, b, INK, 11.5, 'start')
    ang = math.radians(38 + i * 9)
    D.line([(cx + r * math.sin(ang), cy - r * math.cos(ang)), (296, y + 25)], GREY, 1.2, dash='3 3')
D.text(40, 24, '從地表到地心：6,371 公里', INK, 13, 'start', True)
D.save('02-layers', '地球的四層：最外面是薄薄的固體地殼，往下是很厚的地函，它是固體但會極慢地流動，再往下是液體的外核，最中心是固體的內核，溫度大約五六千度')

D = Dia(540, 300, 12.5)
cx, cy, R0 = 270, 144, 118
D.circle(cx, cy, R0, INK, '#e8a66a', 2); D.circle(cx, cy, 64, INK, '#ffcf5c', 1.6); D.circle(cx, cy, 23, INK, '#fff3b0', 1.6)
D.dot(cx, cy - R0, RED, 6); D.text(cx, cy - R0 - 10, '地震', RED, 12.5, 'middle', True)
# P 波穿過
D.path(f'M {cx} {cy-R0} Q {cx-10} {cy} {cx-22} {cy+R0-3}', BLUE, 2.4); D.path(f'M {cx} {cy-R0} Q {cx-96} {cy-40} {cx-R0+6} {cy+26}', BLUE, 2.4)
D.path(f'M {cx} {cy-R0} Q {cx+96} {cy-40} {cx+R0-6} {cy+26}', GREEN, 2.4, dash='6 4'); D.path(f'M {cx} {cy-R0} Q {cx+40} {cy-46} {cx+58} {cy-30}', GREEN, 2.4, dash='6 4')
D.text(cx + 62, cy - 14, '✕', GREEN, 16, 'middle', True)
D.text(60, 60, 'P 波（縱波）\n固體、液體都能走', BLUE, 12, 'middle', True)
D.text(480, 60, 'S 波（橫波）\n不能穿過液體', GREEN, 12, 'middle', True)
D.text(cx, cy + R0 + 22, '地球另一邊收不到 S 波 → 中間有一層是液體', INK, 12.5, 'middle', True)
D.text(cx, cy + 5, '內核', INK, 10.5); D.text(cx, cy + 46, '外核（液體）', INK, 10.5); D.text(cx, cy + 96, '地函', INK, 10.5)
D.save('02-waves', '用地震波看地球內部：P 波可以穿過固體和液體，S 波不能穿過液體，地球另一邊的測站收不到 S 波，所以知道地球中間有一層是液體')

# ---------------------------------------------------------------- 第 3 章
D = Dia(540, 300, 12.5)
D.box(190, 14, 160, 50, '岩漿', INK, MAG, 14, bold=True)
D.box(30, 120, 160, 54, '火成岩\n（岩漿冷卻凝固）', INK, PINK, 12.5, bold=True)
D.box(350, 120, 160, 54, '變質岩\n（高溫高壓下改變）', INK, LILAC, 12.5, bold=True)
D.box(190, 232, 160, 54, '沉積岩\n（碎屑堆積壓實）', INK, SAND, 12.5, bold=True)
D.arrow(200, 64, 120, 118, RED, 2.4, '冷卻', -26, 0, 12)
D.arrow(110, 176, 200, 232, BLUE, 2.4, '風化、侵蝕\n搬運、堆積', -58, 4, 11.5)
D.arrow(350, 250, 430, 176, PURPLE, 2.4, '埋到深處\n高溫高壓', 52, 16, 11.5)
D.arrow(430, 118, 345, 64, RED, 2.4, '熔化', 28, 0, 12)
D.arrow(350, 140, 192, 140, PURPLE, 1.8, '高溫高壓', 0, -8, 11)
D.arrow(350, 160, 300, 230, BLUE, 1.8, '風化侵蝕', -4, -4, 11, 'end')
D.save('03-cycle', '岩石的循環：岩漿冷卻變成火成岩，岩石被風化侵蝕、搬運堆積之後壓實成沉積岩，埋到深處受到高溫高壓變成變質岩，再熔化又回到岩漿')

D = Dia(540, 250, 12.5)
cols = ['#d9c7a3', '#c9b189', '#e6d5b0', '#b99f76', '#d2bf97']
for i in range(5):
    y = 40 + i * 36
    D.box(30, y, 300, 36, '', INK, cols[i], r=0, sw=1.2)
labs = ['最上面：最年輕', '', '', '', '最下面：最老']
for i, t in enumerate(labs):
    if t: D.text(180, 40 + i * 36 + 23, t, INK, 12.5, 'middle', True)
D.text(60, 40 + 2 * 36 + 23, '貝殼化石', INK, 11.5, 'start'); D.raw(f'<path d="M 130 {40+2*36+14} q 10 -10 20 0 q -10 12 -20 0" fill="#fff" stroke="{INK}" stroke-width="1.3"/>')
D.arrow(360, 216, 360, 44, BLUE, 2.5, '', 0, 0)
D.text(376, 70, '一層一層往上疊', BLUE, 12.5, 'start', True)
D.text(376, 100, '一公分厚的泥', INK, 12, 'start'); D.text(376, 118, '可能要堆幾十年到幾千年', INK, 12, 'start')
D.text(376, 152, '幾百公尺厚的岩層', INK, 12, 'start'); D.text(376, 170, '= 非常非常久', RED, 12.5, 'start', True)
D.text(376, 204, '海裡的化石出現在山上', INK, 12, 'start'); D.text(376, 222, '= 這裡以前是海底', RED, 12.5, 'start', True)
D.save('03-strata', '地層像一疊書：沒有被翻動過的地層，下面的比較老，上面的比較年輕，岩層裡的貝殼化石表示這裡以前在水底，幾百公尺厚的岩層需要非常長的時間才能堆成')

# ---------------------------------------------------------------- 第 4 章
D = Dia(540, 250, 12)
def plate(x, y, w, col, t=''):
    D.box(x, y, w, 30, t, INK, col, 11, r=3, sw=1.4)
# 張裂
D.text(90, 22, '張裂：兩邊分開', INK, 12.5, 'middle', True)
plate(10, 70, 70, ROCK); plate(100, 70, 70, ROCK); D.box(10, 100, 160, 60, '', INK, '#e8a66a', r=3, sw=1.2)
D.arrow(70, 60, 30, 60, RED, 2.4); D.arrow(110, 60, 150, 60, RED, 2.4)
D.path('M 90 158 L 90 78', MAG, 8); D.text(90, 180, '岩漿湧上來\n長出新的地殼', INK, 11.5); D.text(90, 226, '例：大西洋中間的海嶺', GREY, 11)
# 聚合
D.text(270, 22, '聚合：兩邊相撞', INK, 12.5, 'middle', True)
D.box(190, 100, 160, 60, '', INK, '#e8a66a', r=3, sw=1.2)
D.raw(f'<path d="M 190 70 L 268 70 L 330 150 L 300 158 L 250 100 L 190 100 Z" fill="{ROCK}" stroke="{INK}" stroke-width="1.4"/>')
D.raw(f'<path d="M 262 70 L 290 40 L 312 70 L 350 70 L 350 100 L 286 100 Z" fill="{SAND}" stroke="{INK}" stroke-width="1.4"/>')
D.arrow(200, 60, 240, 60, RED, 2.4); D.arrow(346, 56, 318, 56, RED, 2.4)
D.text(270, 180, '一邊鑽到另一邊下面\n擠出高山、海溝、火山', INK, 11.5); D.text(270, 226, '例：台灣、日本、喜馬拉雅山', GREY, 11)
# 錯動
D.text(450, 22, '錯動：兩邊擦過', INK, 12.5, 'middle', True)
D.box(370, 60, 160, 48, '', INK, ROCK, r=3, sw=1.4); D.box(370, 108, 160, 48, '', INK, SAND, r=3, sw=1.4)
D.arrow(420, 84, 490, 84, RED, 2.4); D.arrow(490, 132, 420, 132, RED, 2.4)
D.text(450, 180, '卡住、突然滑動\n地震很多', INK, 11.5); D.text(450, 226, '例：美國加州的聖安德列斯斷層', GREY, 11)
D.save('04-boundaries', '板塊交界的三種方式：張裂是兩邊分開，岩漿湧上來長出新地殼；聚合是兩邊相撞，一邊鑽到另一邊下面，擠出高山、海溝和火山；錯動是兩邊互相擦過，常常發生地震')

D = Dia(540, 230, 12.5)
D.box(20, 120, 500, 90, '', INK, '#e8a66a', r=3, sw=1.2); D.text(430, 180, '地函', INK, 12)
D.raw(f'<path d="M 20 96 L 250 96 L 300 190 L 270 196 L 226 124 L 20 124 Z" fill="{ROCK}" stroke="{INK}" stroke-width="1.6"/>')
D.raw(f'<path d="M 520 96 L 300 96 L 262 124 L 520 124 Z" fill="{SAND}" stroke="{INK}" stroke-width="1.6"/>')
D.raw(f'<path d="M 232 96 L 262 40 L 282 62 L 300 96 Z" fill="{MINT}" stroke="{INK}" stroke-width="1.6"/>')
D.raw(f'<rect x="20" y="84" width="212" height="12" fill="{SEA}" stroke="none"/><rect x="300" y="84" width="220" height="12" fill="{SEA}" stroke="none"/>')
D.text(110, 116, '歐亞板塊', INK, 12.5, 'middle', True); D.text(420, 116, '菲律賓海板塊', INK, 12.5, 'middle', True)
D.text(266, 30, '台灣（中央山脈）', GREEN, 12.5, 'middle', True)
D.arrow(480, 70, 380, 70, RED, 3, '每年約 8 公分', 0, -10, 12.5)
D.text(110, 70, '台灣海峽', BLUE, 11.5)
D.text(24, 225, '（示意圖：實際的情形比這張圖複雜得多）', GREY, 11, 'start')
D.save('04-taiwan', '台灣為什麼有高山和地震的示意圖：菲律賓海板塊每年大約 8 公分的速度向西北推擠歐亞板塊，把海底的岩層擠高，堆成了台灣的山脈，擠壓累積的力量就是地震的來源')

# ---------------------------------------------------------------- 第 5 章
D = Dia(540, 260, 12.5)
D.box(20, 80, 500, 160, '', INK, SAND, r=3, sw=1.4)
D.line([(120, 240), (330, 80)], RED, 3); D.text(96, 228, '斷層', RED, 12.5, 'middle', True)
fx, fy = 225, 160
for r in (26, 52, 78):
    D.raw(f'<circle cx="{fx}" cy="{fy}" r="{r}" fill="none" stroke="{BLUE}" stroke-width="1.6" stroke-dasharray="5 4"/>')
D.dot(fx, fy, RED, 7); D.text(30, 110, '震源：岩層開始\n破裂的地方', RED, 12, 'start', True); D.line([(118, 122), (fx - 8, fy - 3)], RED, 1.2)
D.line([(fx, fy), (fx, 80)], GREY, 1.6, dash='4 4'); D.dot(fx, 80, INK, 6)
D.text(fx, 66, '震央：震源正上方的地表', INK, 12.5, 'middle', True)
D.text(fx + 6, 100, '震源深度', INK, 11, 'start')
D.box(400, 44, 34, 36, '', INK, '#fff', r=2, sw=1.4); D.raw(f'<path d="M 396 44 L 417 26 L 438 44 Z" fill="{PINK}" stroke="{INK}" stroke-width="1.4"/>')
D.text(470, 40, '離得越遠\n通常搖得越小', INK, 11.5)
D.text(410, 150, '地震波向\n四面八方傳出去', BLUE, 12, 'middle', True)
D.save('05-fault', '地震的剖面：地下的岩層沿著斷層突然破裂滑動，開始破裂的地方叫震源，震源正上方的地表叫震央，地震波從震源向四面八方傳出去，離得越遠通常搖得越小')

arch('05-scale', '規模和震度的差別：規模是這次地震放出多少能量，一次地震只有一個數字；震度是某一個地方搖得多厲害，每個地方都不一樣，台灣的震度分成 0 級到 7 級共十個等級', [
    N('規模：這次地震放出多少能量', SKY, bold=True, br=[('一次地震', '只有一個數字（例如規模 6.5）', GREYF), ('每加 1', '搖晃的振幅大 10 倍，能量大約 32 倍', GREYF), ('像', '一顆燈泡有幾瓦', SOFT)]),
    N('震度：你所在的地方搖得多厲害', PINK, bold=True, br=[('每個地方', '都不一樣：離震源越近、地盤越軟，震度越大', GREYF), ('台灣分成', '0、1、2、3、4、5 弱、5 強、6 弱、6 強、7 級', GREYF), ('像', '你站的位置有多亮', SOFT)]),
], w=540, fs=12)

# ---------------------------------------------------------------- 第 6 章
D = Dia(540, 290, 12.5)
D.box(20, 150, 500, 130, '', INK, SAND, r=3, sw=1.2)
D.raw(f'<path d="M 120 150 L 250 50 L 290 50 L 420 150 Z" fill="{ROCK}" stroke="{INK}" stroke-width="1.8"/>')
D.raw(f'<ellipse cx="270" cy="244" rx="90" ry="26" fill="{MAG}" stroke="{INK}" stroke-width="1.6"/>')
D.raw(f'<path d="M 262 222 L 264 54 L 276 54 L 278 222 Z" fill="{MAG}" stroke="{INK}" stroke-width="1.2"/>')
D.raw(f'<path d="M 250 50 q -30 -30 -6 -40 q 10 -16 30 -6 q 26 -10 30 12 q 20 14 -14 34 Z" fill="#d0d7de" stroke="{GREY}" stroke-width="1.4"/>')
D.raw(f'<path d="M 290 52 Q 340 84 372 116 L 384 124 L 360 124 Q 330 92 286 60 Z" fill="{RED}" stroke="{INK}" stroke-width="1"/>')
D.text(270, 250, '岩漿庫', INK, 12.5, 'middle', True)
D.text(196, 190, '火山通道', INK, 11.5, 'end'); D.line([(200, 186), (262, 170)], GREY, 1.2)
D.text(130, 34, '火山灰和氣體', INK, 12, 'middle', True); D.line([(176, 32), (240, 22)], GREY, 1.2)
D.text(450, 96, '熔岩流', RED, 12, 'middle', True); D.line([(424, 98), (372, 110)], GREY, 1.2)
D.text(270, 44, '火山口', INK, 11); D.text(450, 200, '岩漿：在地下\n熔岩：流出地表', INK, 11.5)
D.text(92, 200, '一層熔岩、一層火山灰\n堆成了山', INK, 11.5); D.line([(120, 176), (170, 130)], GREY, 1.2)
D.save('06-volcano', '火山的剖面：地下深處的岩漿庫裡，岩漿沿著火山通道上升，從火山口噴出火山灰、氣體和熔岩流，一層熔岩一層火山灰慢慢堆成一座山')

arch('06-types', '岩漿的黏稠程度決定火山的樣子：稀的岩漿氣體容易跑掉，安靜地流出來，堆成又寬又扁的盾狀火山；黏的岩漿把氣體關在裡面，壓力大到爆炸，堆成又高又陡的錐狀火山', [
    N('稀的岩漿（像蜂蜜）', MINT, bold=True, br=[('氣體', '容易跑掉', GREYF), ('噴發', '安靜地流出來，熔岩流得很遠', GREYF), ('山形', '又寬又扁：盾狀火山（夏威夷）', SOFT)]),
    N('黏的岩漿（像花生醬）', PINK, bold=True, br=[('氣體', '被關在裡面，壓力越來越大', GREYF), ('噴發', '爆炸，噴出大量火山灰和碎屑', GREYF), ('山形', '又高又陡：錐狀火山（富士山）', SOFT)]),
    N('搖過的汽水：氣體跑不掉 → 一開瓶就噴', SKY),
], w=540, fs=12)

# ---------------------------------------------------------------- 第 7 章
D = Dia(540, 280, 12.5)
D.raw(f'<rect x="0" y="200" width="300" height="80" fill="{SEA}"/>')
D.raw(f'<path d="M 250 280 L 290 200 L 380 80 L 430 50 L 480 90 L 540 150 L 540 280 Z" fill="{MINT}" stroke="{INK}" stroke-width="1.6"/>')
D.text(120, 248, '海洋', BLUE, 13, 'middle', True)
D.raw(f'<ellipse cx="150" cy="60" rx="64" ry="24" fill="#fff" stroke="{GREY}" stroke-width="1.6"/><ellipse cx="400" cy="34" rx="60" ry="20" fill="#d0d7de" stroke="{GREY}" stroke-width="1.6"/>')
D.arrow(90, 196, 110, 90, RED, 2.4, '蒸發', -26, 0, 12.5); D.text(150, 64, '凝結成雲', INK, 12, 'middle', True)
D.arrow(214, 54, 338, 36, GREY, 2.4, '風把雲吹向陸地', 0, -10, 12)
for k in range(4):
    D.line([(376 + k * 16, 56), (370 + k * 16, 72)], BLUE, 2)
D.text(366, 84, '降水', BLUE, 12.5, 'end', True)
D.path('M 420 70 Q 380 120 350 140 Q 320 170 292 200', BLUE, 3); D.text(322, 136, '河流', BLUE, 12, 'end', True)
D.arrow(450, 120, 450, 180, BLUE, 2, '滲入地下', -32, 6, 11.5); D.line([(450, 196), (320, 244)], BLUE, 1.6, dash='5 4'); D.text(420, 236, '地下水', BLUE, 11.5)
D.arrow(500, 130, 520, 84, GREEN, 2, '植物蒸散', 8, -34, 11.5, 'end')
D.save('07-cycle', '水的循環：太陽讓海水蒸發，水氣上升後凝結成雲，風把雲吹向陸地，變成雨或雪降下來，一部分流進河流回到海裡，一部分滲入地下變成地下水，還有一部分被植物吸收再蒸散回空中')

D = Dia(540, 250, 12.5)
D.path('M 20 40 Q 120 60 190 130 Q 280 190 520 200', BLUE, 3.5)
D.raw(f'<path d="M 20 40 Q 120 60 190 130 Q 280 190 520 200 L 520 220 L 20 220 Z" fill="{SAND}" stroke="none"/>')
D.line([(20, 220), (520, 220)], INK, 1.6)
for x in (190, 360): D.line([(x, 30), (x, 220)], GREY, 1.2, dash='4 4')
D.text(100, 24, '上游', INK, 13.5, 'middle', True); D.text(275, 24, '中游', INK, 13.5, 'middle', True); D.text(440, 24, '下游', INK, 13.5, 'middle', True)
D.text(104, 150, '坡陡、水急\n向下切：V 形谷\n大石頭、有稜角', INK, 11.5); D.text(275, 100, '坡緩一點\n向兩邊挖：河道變寬、彎曲\n鵝卵石', INK, 11.5); D.text(440, 110, '幾乎平了、水慢\n放下泥沙：平原、三角洲\n細沙和泥', INK, 11.5)
D.text(100, 240, '侵蝕為主', RED, 12.5, 'middle', True); D.text(275, 240, '搬運為主', ORANGE, 12.5, 'middle', True); D.text(440, 240, '堆積為主', GREEN, 12.5, 'middle', True)
D.save('07-river', '一條河從上游到下游：上游坡陡水急，以侵蝕為主，切出 V 形谷，石頭又大又有稜角；中游以搬運為主，河道變寬變彎，石頭磨成鵝卵石；下游水流變慢，以堆積為主，放下細沙和泥，形成平原和三角洲')

# ---------------------------------------------------------------- 第 8 章
hbars('08-height', '不同高度的氣壓：海平面大約 1013 百帕，阿里山大約 780 百帕，玉山頂大約 630 百帕，聖母峰頂大約 315 百帕，客機巡航的高度只有大約 230 百帕', ['海平面（0 公尺）', '阿里山（約 2,200 公尺）', '玉山頂（3,952 公尺）', '聖母峰頂（8,849 公尺）', '客機巡航（約 11,000 公尺）'], [1013, 780, 630, 315, 230], w=540, unit=' 百帕', colors=['#54aeff', '#80c1ff', '#a5d4ff', '#c8e4ff', '#e3f1ff'], fs=12.5, vmax=1150)

D = Dia(540, 250, 12.5)
for ox, title, landc, seac in [(0, '白天：海風', PINK, SKY), (270, '晚上：陸風', SKY, PINK)]:
    D.text(ox + 135, 22, title, INK, 13.5, 'middle', True)
    D.box(ox + 14, 190, 120, 40, '海', INK, SEA, 12.5, r=3, sw=1.2); D.box(ox + 134, 180, 122, 50, '陸地', INK, SAND, 12.5, r=3, sw=1.2)
    warm = ox + 195 if ox == 0 else ox + 74; cool = ox + 74 if ox == 0 else ox + 195
    D.arrow(warm, 170, warm, 70, RED, 2.6, '熱空氣\n上升', 34 if ox == 0 else -34, 0, 11.5)
    D.arrow(cool, 70, cool, 170, BLUE, 2.6, '冷空氣\n下沉', -34 if ox == 0 else 34, 0, 11.5)
    D.arrow(cool + (20 if cool < warm else -20), 172, warm - (20 if cool < warm else -20), 172, GREEN, 3.2)
    D.arrow(warm - (20 if cool < warm else -20), 56, cool + (20 if cool < warm else -20), 56, GREY, 2)
    D.text(ox + 135, 160, '海風' if ox == 0 else '陸風', GREEN, 13, 'middle', True)
    D.text(ox + 135, 46, '高空反方向', GREY, 11)
D.text(135, 246, '陸地熱得快 → 氣壓低', INK, 11.5); D.text(405, 246, '陸地涼得快 → 氣壓高', INK, 11.5)
D.line([(270, 30), (270, 236)], LINE, 1.4)
D.save('08-breeze', '海風和陸風：白天陸地比海熱得快，陸地上的空氣上升、氣壓變低，海上較涼的空氣吹向陸地，就是海風；晚上陸地涼得快，方向反過來，風從陸地吹向海，就是陸風')

# ---------------------------------------------------------------- 第 9 章
D = Dia(540, 290, 12)
D.raw(f'<rect x="0" y="0" width="540" height="262" fill="#eef7ff"/><rect x="0" y="262" width="540" height="28" fill="{MINT}"/>')
for y, t in [(22, '12 公里'), (100, '6 公里'), (182, '2 公里')]:
    D.line([(56, y), (530, y)], LINE, 1.2, dash='4 4'); D.text(8, y + 4, t, GREY, 11, 'start')
def cloud(x, y, w, hh, col='#fff'):
    D.raw(f'<ellipse cx="{x}" cy="{y}" rx="{w}" ry="{hh}" fill="{col}" stroke="{GREY}" stroke-width="1.4"/>')
for k in range(4): D.path(f'M {90+k*34} {60-k*3} q 14 -10 30 -4', GREY, 1.6)
D.text(150, 80, '卷雲：像羽毛，冰晶', INK, 11.5, 'middle', True)
cloud(180, 140, 70, 10); D.text(180, 166, '高層雲、高積雲', INK, 11.5, 'middle', True)
cloud(150, 226, 90, 9, '#d0d7de'); D.text(150, 252, '層雲：一整片灰灰的', INK, 11.5, 'middle', True)
cloud(330, 214, 30, 16); cloud(350, 204, 24, 14); D.text(340, 248, '積雲：像棉花', INK, 11.5, 'middle', True)
D.raw(f'<path d="M 420 232 q -14 -30 6 -60 q -10 -50 20 -90 q -30 -30 30 -40 q 50 4 40 36 q 20 40 4 96 q 14 34 -4 58 Z" fill="#aab4be" stroke="{INK}" stroke-width="1.5"/>')
for k in range(5): D.line([(436 + k * 14, 236), (430 + k * 14, 256)], BLUE, 1.8)
D.text(470, 30, '積雨雲：雷雨', INK, 11.5, 'middle', True); D.text(470, 284, '', INK)
D.text(270, 282, '地面', INK, 11.5)
D.save('09-clouds', '雲依高度和形狀分類：最高的卷雲像羽毛，由冰晶組成；中層有高層雲和高積雲；低層的層雲是一整片灰色，積雲像一朵一朵的棉花；積雨雲從低層一直長到十幾公里高，會帶來雷雨')

P = XY((0, 35), (0, 42), 540, 270, xt=[0, 5, 10, 15, 20, 25, 30, 35], yt=[0, 10, 20, 30, 40], xl='氣溫（°C）', yl='每立方公尺最多能有幾公克水氣', fs=12)
es = lambda T: 216.7 * 6.112 * math.exp(17.62 * T / (243.12 + T)) / (T + 273.15)
P.fill(es, 0, 35, SKY).fn(es, BLUE, sw=2.8)
P.pt(30, es(30), '30°C：約 30 公克', RED, -8, -8, 'end'); P.pt(10, es(10), '10°C：約 9 公克', RED, 8, -10, 'start')
P.seg((30, 17.3), (20, 17.3), GREEN, 2, '5 4', 'end'); P.pt(30, 17.3, '', GREEN, r=4); P.pt(20, es(20), '', GREEN, r=4); P.lab(20.6, 11.5, '降到 20°C 就滿了：露點', GREEN, fs=12, bold=True)
P.lab(3, 36, '線的上方：裝不下，多的凝結成水滴', INK, fs=12, bold=True)
P.save('09-dew', '空氣能容納的水氣隨溫度增加：30 度時每立方公尺最多約 30 公克，10 度時只有約 9 公克；一團含有 17 公克水氣的空氣，從 30 度降到 20 度就飽和了，這個溫度叫露點，再冷下去水氣就凝結成水滴')

# ---------------------------------------------------------------- 第 10 章
D = Dia(540, 270, 12.5)
D.raw(f'<rect x="0" y="230" width="540" height="40" fill="{SEA}"/>')
D.text(270, 256, '溫暖的海面（約 26.5°C 以上）', BLUE, 12.5, 'middle', True)
for x, w, hh in [(60, 44, 60), (130, 50, 110), (410, 50, 110), (480, 44, 60)]:
    D.raw(f'<path d="M {x-w/2} 228 q -10 -{hh*0.6} 4 -{hh} q {w/2} -16 {w-8} 0 q 14 {hh*0.4} 4 {hh} Z" fill="#d0d7de" stroke="{GREY}" stroke-width="1.4"/>')
for x in (200, 340):
    D.raw(f'<path d="M {x-30} 228 q -12 -100 0 -180 q 30 -18 60 0 q 12 80 0 180 Z" fill="#8b98a5" stroke="{INK}" stroke-width="1.6"/>')
D.raw(f'<path d="M 150 50 q 120 -40 240 0 l 0 12 q -120 -30 -240 0 Z" fill="#eaeef2" stroke="{GREY}" stroke-width="1.2"/>')
D.text(270, 130, '颱風眼\n下沉、無雲\n風很小', INK, 11.5, 'middle', True); D.arrow(270, 70, 270, 100, BLUE, 2)
D.text(270, 18, '眼牆：風雨最強', RED, 12.5, 'middle', True); D.line([(222, 22), (204, 60)], RED, 1.2); D.line([(318, 22), (336, 60)], RED, 1.2)
D.arrow(200, 210, 200, 80, RED, 2.4); D.arrow(340, 210, 340, 80, RED, 2.4)
D.arrow(30, 220, 166, 220, GREEN, 2.4); D.arrow(510, 220, 374, 220, GREEN, 2.4); D.text(96, 100, '溼熱的空氣\n從低層流進來', GREEN, 11.5, 'middle', True); D.line([(96, 122), (96, 214)], GREEN, 1, dash='3 3')
D.arrow(150, 56, 40, 40, GREY, 2, '高空向外流出', -6, -12, 11.5); D.arrow(390, 56, 500, 40, GREY, 2)
D.text(445, 110, '螺旋雨帶', INK, 12, 'middle', True); D.line([(445, 116), (430, 150)], GREY, 1); D.line([(445, 116), (478, 176)], GREY, 1)
D.save('10-typhoon', '颱風的剖面：溫暖海面上溼熱的空氣從四周流進來，在眼牆猛烈上升，那裡的風雨最強；中心的颱風眼空氣下沉，沒有雲，風很小；外圍是一圈一圈的螺旋雨帶，空氣在高空向外流出')

arch('10-scale', '中央氣象署的颱風強度分級，看中心附近的最大風速：每秒 17.2 公尺以上是輕度颱風，每秒 32.7 公尺以上是中度颱風，每秒 51 公尺以上是強烈颱風', [
    N('熱帶性低氣壓：每秒 17.2 公尺以下', GREYF, br=[('', '還不算颱風，但也會帶來大雨', '#fff')]),
    N('輕度颱風：每秒 17.2 到 32.6 公尺（8 到 11 級風）', MINT, br=[('', '大樹枝折斷，行走困難', '#fff')]),
    N('中度颱風：每秒 32.7 到 50.9 公尺（12 到 15 級風）', SOFT, br=[('', '樹被連根拔起，招牌、鐵皮被吹走', '#fff')]),
    N('強烈颱風：每秒 51 公尺以上（16 級風以上）', PINK, br=[('', '破壞力極大', '#fff')]),
    N('強度看的是風。雨下多少要另外看：「輕度」不等於「災害輕」', SKY, bold=True),
], w=540, fs=12)

# ---------------------------------------------------------------- 第 11 章
flowh('11-process', '天氣預報怎麼做出來：先蒐集全世界的觀測資料，整理成電腦模式的起點，再用超級電腦照物理定律一步一步往後算，算很多次得到各種可能，最後由預報員判讀修正後發布', ['觀測\n氣象站、氣球\n雷達、衛星', '整理成\n模式的\n起始狀態', '超級電腦\n照物理定律\n往後算', '算很多次\n（系集預報）', '預報員\n判讀、修正\n發布'], fs=11.5, bh=70)

P = XY((0, 30), (0, 1.3), 540, 270, xt=[0, 5, 10, 15, 20, 25, 30], yt=[0, 0.5, 1], xl='往後算了幾步', yl='算出來的數值', fs=12)
def traj(x0, n=31, r=3.9):
    out, x = [], x0
    for i in range(n): out.append((i, x)); x = r * x * (1 - x)
    return out
P.curve(traj(0.506127), BLUE, 2.4); P.curve(traj(0.506), RED, 2.2, '6 4')
P.lab(1, 1.2, '藍線：從 0.506127 開始', BLUE, fs=12, bold=True); P.lab(15.5, 1.2, '紅線：從 0.506 開始', RED, fs=12, bold=True)
P.lab(1, 1.07, '一開始幾乎重疊', INK, fs=12); P.lab(20, 1.07, '後來完全不一樣', INK, fs=12, bold=True)
P.save('11-chaos', '起點只差一點點，結果差很多：兩條線用同一條公式往後算，一條從 0.506127 開始，一條從 0.506 開始，前十幾步幾乎重疊，之後越差越遠，最後完全不一樣')

# ---------------------------------------------------------------- 第 12 章
P = XY((1958, 2026), (300, 440), 540, 270, xt=[1960, 1970, 1980, 1990, 2000, 2010, 2020], yt=[300, 320, 340, 360, 380, 400, 420, 440], xl='年', yl='二氧化碳濃度（ppm）', fs=12)
def co2(t):
    x = t - 1958
    return 314.5 + 0.77 * x + 0.0134 * x * x + 3.0 * math.sin(2 * math.pi * (t - 0.12))
P.fn(co2, RED, 1958.2, 2025.9, 1400, 1.8)
P.fn(lambda t: 314.5 + 0.77 * (t - 1958) + 0.0134 * (t - 1958) ** 2, INK, 1958.2, 2025.9, 100, 1.4, '5 4')
P.pt(1958.3, 315, '1958 年：約 315', BLUE, 8, 16, 'start'); P.pt(2025.5, 427.4, '2025 年：約 427', BLUE, -8, -6, 'end')
P.lab(1990, 322, '鋸齒：每年春天升、秋天降\n（北半球的植物在「呼吸」）', INK, fs=12)
P.save('12-keeling', '基林曲線的示意圖：茂納羅亞山上量到的二氧化碳濃度，1958 年大約 315 ppm，2025 年平均大約 427 ppm，一路上升而且越升越快；每年還有一上一下的鋸齒，是北半球植物春夏吸收、秋冬釋放二氧化碳造成的')

D = Dia(540, 260, 12.5)
D.raw(f'<rect x="0" y="210" width="540" height="50" fill="{MINT}"/>'); D.text(270, 240, '地面', INK, 12.5, 'middle', True)
D.raw(f'<rect x="0" y="70" width="540" height="46" fill="#eaeef2" opacity="0.9"/>'); D.text(456, 98, '溫室氣體\n（水氣、二氧化碳、甲烷…）', INK, 11.5, 'middle', True)
D.arrow(70, 10, 130, 206, ORANGE, 3.2, '陽光進來\n（大部分穿得過）', 62, -40, 12)
D.arrow(200, 206, 230, 124, RED, 2.6, '地面放出\n紅外線', -36, 10, 12)
D.arrow(236, 70, 256, 12, RED, 2, '一部分\n散到太空', 34, 0, 11.5)
D.arrow(280, 116, 330, 204, RED, 2.6, '一部分被吸收\n再送回地面', 62, -6, 12)
D.text(270, 150, '', INK)
D.text(120, 250, '', INK)
D.save('12-greenhouse', '溫室效應：陽光大部分可以穿過大氣照到地面，地面變暖後放出紅外線，其中一部分散到太空，一部分被水氣、二氧化碳等溫室氣體吸收之後再送回地面，所以地面比沒有大氣時溫暖')

# ---------------------------------------------------------------- 第 13 章
arch('13-station', '自己的小氣象站可以量六樣東西：溫度計量氣溫，溼度計量溼度，氣壓計量氣壓，自製雨量筒量雨量，風向袋和蒲福風級表看風，眼睛看雲量和雲的種類', [
    N('每天同一個時間、同一個地點、同樣的方法', SKY, bold=True),
    N('氣溫', SOFT, br=[('溫度計', '放在陰涼通風處，離地約 1.5 公尺，不曬太陽', GREYF)]),
    N('溼度和氣壓', SOFT, br=[('溼度計、氣壓計', '或手機裡的感測器；記數字，也記比昨天高還是低', GREYF)]),
    N('雨量', MINT, br=[('自製雨量筒', '直筒的容器加尺，放在空曠處，每天量完倒掉', GREYF)]),
    N('風', MINT, br=[('風向袋、看樹和旗子', '記風從哪個方向來，用蒲福風級估強弱', GREYF)]),
    N('雲', PINK, br=[('眼睛', '天空被雲遮住幾成、是哪一種雲', GREYF)]),
], w=540, fs=12)
print('figs ok')
