#!/usr/bin/env python3
"""《飛起來》的圖。用法：python3 flight/figs/part1.py"""
import sys, pathlib, math
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / 'tools'))
from figlib import *

setbook('flight')
SOFT, SKY, PINK, MINT, LILAC, GREYF = '#fff8c5', '#ddf4ff', '#ffd8d3', '#dafbe1', '#ecdcff', '#f6f8fa'


def plane(D, cx, cy, sc=1.0, fill='#fff', rot=0):
    """側面看的飛機，機頭朝右，中心 (cx, cy)"""
    D.raw(f'<g transform="translate({cx},{cy}) rotate({rot}) scale({sc})">'
          f'<path d="M-70 0Q-70 -10 -40 -11L40 -11Q70 -8 78 2Q70 10 40 10L-50 10Q-70 8 -70 0z" fill="{fill}" stroke="{INK}" stroke-width="2"/>'
          f'<path d="M-66 -8L-82 -34L-62 -34L-44 -11z" fill="{fill}" stroke="{INK}" stroke-width="2"/>'
          f'<path d="M-12 2L22 2L4 16L-30 16z" fill="{GREYF}" stroke="{INK}" stroke-width="2"/>'
          f'<path d="M-72 2L-52 2L-60 9L-80 9z" fill="{GREYF}" stroke="{INK}" stroke-width="1.5"/></g>')
    return D


def airfoil(D, x, y, w=140, t=22, fill=SOFT, rot=0):
    """機翼剖面，前緣在左，(x, y) 是前緣"""
    D.raw(f'<g transform="rotate({rot} {x + w*0.3} {y})"><path d="M{x} {y}Q{x + w*0.1} {y - t} {x + w*0.4} {y - t}Q{x + w*0.8} {y - t*0.6} {x + w} {y + 2}'
          f'Q{x + w*0.5} {y + t*0.15} {x + w*0.1} {y + t*0.25}Q{x - 4} {y + t*0.2} {x} {y}z" fill="{fill}" stroke="{INK}" stroke-width="2"/></g>')
    return D


# ---------------------------------------------------------------- 第 1 章
D = Dia(540, 250, 13)
plane(D, 270, 125, 1.25, SKY)
D.arrow(270, 108, 270, 34, BLUE, 4, '升力', dx=34, dy=6, fs=14)
D.arrow(270, 142, 270, 216, RED, 4, '重力', dx=34, dy=6, fs=14)
D.arrow(372, 125, 468, 125, GREEN, 4, '推力', dy=-10, fs=14)
D.arrow(168, 125, 72, 125, ORANGE, 4, '阻力', dy=-10, fs=14)
D.text(270, 22, '機翼把空氣往下推', BLUE, 12).text(270, 238, '地球把飛機往下拉', RED, 12)
D.text(470, 150, '引擎往後推空氣', GREEN, 12).text(72, 150, '空氣擋著不讓過', ORANGE, 12)
D.save('01-forces', '飛機受到四種力：往上的升力、往下的重力、往前的推力、往後的阻力。等速平飛時上下抵消、前後抵消')

# ---------------------------------------------------------------- 第 2 章
D = Dia(540, 290, 12)
rows = [(0, '海平面', 100, '15°C'), (1500, '阿里山附近', 84, '5°C'), (3952, '玉山頂', 62, '−11°C'), (8849, '聖母峰頂', 31, '−43°C'), (11000, '客機巡航', 22, '−56°C')]
D.text(270, 18, '越高，空氣越稀薄', bold=True, fs=13)
for i, (h, nm, pc, tc) in enumerate(reversed(rows)):
    y = 40 + i * 48
    D.text(8, y + 22, f'{h:,} 公尺', fs=12, anchor='start', bold=True).text(8, y + 38, nm, GREY, 11, 'start')
    D.box(118, y + 8, 300, 28, '', fill='#fff', r=3, sw=1)
    D.box(118, y + 8, 3 * pc, 28, '', fill=SKY, r=3, sw=1)
    D.text(126 + 3 * pc, y + 27, f'{pc}%', BLUE, 13, 'start', True)
    D.text(532, y + 27, tc, GREY, 12, 'end')
D.text(268, 284, '橫條：氣壓是海平面的百分之幾　　右邊：標準大氣的氣溫', GREY, 11)
D.save('02-atmosphere', '氣壓隨高度下降：玉山頂大約是海平面的百分之六十二，聖母峰頂百分之三十一，客機巡航的高度只剩百分之二十二')

# ---------------------------------------------------------------- 第 3 章
D = Dia(540, 230, 12)
airfoil(D, 190, 112, 170, 26, SOFT, rot=6)
for k, y0 in enumerate([52, 76, 96]):
    D.path(f'M20 {y0 + 20}C120 {y0 + 20} 170 {y0 - 12} 260 {y0 - 8}S420 {y0 + 40} 520 {y0 + 62}', BLUE, 2)
for k, y0 in enumerate([136, 158, 180]):
    D.path(f'M20 {y0}C140 {y0} 200 {y0 + 4} 290 {y0 + 10}S440 {y0 + 34} 520 {y0 + 44}', BLUE, 2)
D.line([(500, 112), (518, 124)], BLUE, 2, arrow='end').line([(500, 214), (518, 222)], BLUE, 2, arrow='end')
D.arrow(280, 96, 280, 30, GREEN, 4, '升力', dx=30, dy=4, fs=14)
D.text(70, 40, '空氣從前面來', BLUE, 12).text(440, 76, '離開時被壓向下方', BLUE, 12, bold=True)
D.text(270, 222, '機翼把空氣往下推；空氣反過來把機翼往上推', GREY, 12)
D.save('03-wing', '空氣流過傾斜的機翼之後被壓向下方；機翼把空氣往下推，空氣就把機翼往上推，這就是升力')

D = Dia(540, 210, 12)
for i, (ang, t, c, note) in enumerate([(3, '攻角小', MINT, '升力小，阻力小'), (12, '攻角大', SOFT, '升力大，阻力也大'), (24, '攻角太大', PINK, '失速：氣流貼不住，升力驟降')]):
    x = 30 + i * 178
    airfoil(D, x, 96, 120, 18, c, rot=ang)
    D.line([(x - 14, 96), (x + 130, 96)], GREY, 1, dash='4 3')
    if i < 2:
        D.path(f'M{x - 14} {74}C{x + 30} {70 - ang} {x + 80} {74} {x + 134} {96 + ang * 1.6}', BLUE, 1.8)
    else:
        D.path(f'M{x - 14} {70}C{x + 20} {56} {x + 50} {52} {x + 136} {56}', BLUE, 1.8)
        for k in range(3):
            D.path(f'M{x + 56 + k*22} {86 - k*4}q8 -10 16 0q-8 10 -16 0', RED, 1.5)
    D.text(x + 56, 26, t, fs=14, bold=True).text(x + 56, 44, f'{ang}°', GREY, 12)
    D.text(x + 56, 176, note, RED if i == 2 else INK, 12, bold=(i == 2))
D.text(270, 200, '攻角：機翼和迎面氣流之間的夾角', GREY, 12)
D.save('03-aoa', '攻角小的時候升力小；攻角加大升力變大；攻角太大時上方的氣流貼不住機翼、變成亂流，升力突然掉下來，叫做失速')

# ---------------------------------------------------------------- 第 4 章
D = Dia(540, 190, 12)
D.text(270, 18, '同樣的正面大小，形狀不同，阻力差很多', bold=True, fs=13)
shapes = [('平板', 100), ('圓球', 40), ('水滴形（流線）', 4)]
for i, (nm, d) in enumerate(shapes):
    y = 44 + i * 46
    D.line([(20, y + 14), (70, y + 14)], BLUE, 2, arrow='end')
    if i == 0: D.box(96, y, 6, 28, '', fill=INK, r=1)
    elif i == 1: D.circle(102, y + 14, 14, fill=SOFT)
    else: D.path(f'M88 {y + 14}Q92 {y} 106 {y}Q140 {y + 4} 168 {y + 14}Q140 {y + 24} 106 {y + 28}Q92 {y + 28} 88 {y + 14}z', INK, 2, MINT)
    D.text(188, y + 19, nm, fs=12, anchor='start')
    D.box(300, y + 4, 2.1 * d, 20, '', fill=PINK if d > 50 else SOFT if d > 10 else MINT, r=3, sw=1)
    D.text(308 + 2.1 * d, y + 19, f'{d}', fs=13, anchor='start', bold=True)
D.text(410, 182, '阻力（把平板當作 100）', GREY, 11)
D.save('04-shapes', '同樣的迎風面積，平板的阻力當作 100，圓球大約 40，水滴形的流線體只有 4 左右')

D = Dia(540, 210, 12)
D.line([(40, 40), (40, 170), (500, 170)], INK, 2)
D.line([(40, 40), (500, 170)], BLUE, 3)
plane(D, 150, 62, 0.42, SKY, rot=16)
D.text(26, 108, '高度', fs=13, bold=True).text(26, 126, '1', RED, 14, bold=True)
D.text(270, 192, '前進的距離', fs=13, bold=True).text(370, 192, '10', RED, 14, bold=True)
D.text(390, 62, '滑翔比 10：每下降 1 公尺', BLUE, 13, bold=True).text(390, 82, '可以往前滑 10 公尺', BLUE, 13, bold=True)
D.text(270, 26, '沒有引擎也能飛：用高度換距離', bold=True, fs=13)
D.save('04-glide', '滑翔比的意思：滑翔比是 10 的飛機，每下降 1 公尺可以往前滑 10 公尺，是用高度換距離')

# ---------------------------------------------------------------- 第 5 章
D = Dia(540, 250, 12)
# 俯視的飛機
cx, cy = 200, 130
D.path(f'M{cx - 90} {cy}Q{cx - 90} {cy - 10} {cx - 60} {cy - 10}L{cx + 70} {cy - 10}Q{cx + 100} {cy} {cx + 70} {cy + 10}L{cx - 60} {cy + 10}Q{cx - 90} {cy + 10} {cx - 90} {cy}z', INK, 2, '#fff')
D.path(f'M{cx + 10} {cy - 10}L{cx - 10} {cy - 100}L{cx - 34} {cy - 100}L{cx - 24} {cy - 10}z', INK, 2, GREYF)
D.path(f'M{cx + 10} {cy + 10}L{cx - 10} {cy + 100}L{cx - 34} {cy + 100}L{cx - 24} {cy + 10}z', INK, 2, GREYF)
D.path(f'M{cx - 66} {cy - 10}L{cx - 80} {cy - 42}L{cx - 94} {cy - 42}L{cx - 88} {cy - 10}z', INK, 2, GREYF)
D.path(f'M{cx - 66} {cy + 10}L{cx - 80} {cy + 42}L{cx - 94} {cy + 42}L{cx - 88} {cy + 10}z', INK, 2, GREYF)
D.box(cx - 32, cy - 98, 12, 34, '', fill=PINK, r=2, sw=1.2).box(cx - 32, cy + 64, 12, 34, '', fill=PINK, r=2, sw=1.2)
D.box(cx - 94, cy - 40, 8, 28, '', fill=MINT, r=2, sw=1.2).box(cx - 94, cy + 12, 8, 28, '', fill=MINT, r=2, sw=1.2)
D.box(cx - 96, cy - 3, 14, 6, '', fill=SKY, r=2, sw=1.2)
D.line([(cx - 20, cy - 82), (60, 40)], RED, 1.5).text(6, 30, '副翼（左右各一片）', RED, 12, 'start', True)
D.line([(cx - 90, cy + 28), (60, 222)], GREEN, 1.5).text(6, 238, '升降舵（水平尾翼後緣）', GREEN, 12, 'start', True)
D.line([(cx - 92, cy), (40, 130)], BLUE, 1.5).text(6, 122, '方向舵', BLUE, 12, 'start', True).text(6, 150, '（垂直尾翼', BLUE, 11, 'start').text(6, 164, '後緣）', BLUE, 11, 'start')
for i, (t, s1, s2, c) in enumerate([('滾轉', '左右傾斜', '用副翼', RED), ('俯仰', '機頭抬高或壓低', '用升降舵', GREEN), ('偏航', '機頭往左或往右', '用方向舵', BLUE)]):
    y = 38 + i * 72
    D.box(360, y, 170, 58, '', fill='#fff', c=c).text(445, y + 20, t, c, 15, bold=True).text(445, y + 38, s1, fs=12).text(445, y + 52, s2, GREY, 11)
D.save('05-axes', '飛機有三種轉動：滾轉是左右傾斜，由機翼上的副翼控制；俯仰是機頭上下，由升降舵控制；偏航是機頭左右，由方向舵控制')

D = Dia(540, 220, 12)
for i, (ok, t, cgx, note) in enumerate([(True, '重心在升力中心的前面', -18, '機頭被風吹高 → 自己會低回來：穩定'), (False, '重心在升力中心的後面', 22, '機頭被風吹高 → 越抬越高：不穩定')]):
    ox = 20 + i * 270
    plane(D, ox + 120, 110, 0.9, MINT if ok else PINK)
    lx = ox + 118
    D.arrow(lx, 98, lx, 44, BLUE, 3, '升力', dx=22, dy=2, fs=12)
    D.arrow(lx + cgx, 118, lx + cgx, 170, RED, 3, '重力', dx=22 if cgx > 0 else -22, dy=4, fs=12)
    D.dot(lx + cgx, 112, RED, 5)
    D.text(ox + 125, 22, t, fs=13, bold=True).text(ox + 125, 200, note, GREEN if ok else RED, 11, bold=True)
D.line([(270, 10), (270, 210)], GREY, 1, dash='4 4')
D.save('05-cg', '重心在升力中心前面的飛機是穩定的，機頭被吹高會自己回來；重心在後面的飛機不穩定，機頭會越抬越高')

# ---------------------------------------------------------------- 第 6 章
D = Dia(540, 220, 12)
for i, (t, bend, air, res, c) in enumerate([('機尾後緣往上折', -1, '空氣把機尾往下壓', '機頭抬高', GREEN), ('機尾後緣往下折', 1, '空氣把機尾往上推', '機頭往下栽', RED)]):
    ox = 10 + i * 270
    D.text(ox + 125, 24, t, fs=13, bold=True)
    D.path(f'M{ox + 60} 96L{ox + 220} 88L{ox + 220} 96L{ox + 60} 104z', INK, 2, SOFT)
    D.line([(ox + 60, 100), (ox + 40, 100 + bend * 14)], c, 5)
    if bend < 0: D.line([(ox + 50, 52), (ox + 50, 82)], BLUE, 2.5, arrow='end')
    else: D.line([(ox + 50, 146), (ox + 50, 118)], BLUE, 2.5, arrow='end')
    D.line([(ox + 232, 92), (ox + 232, 92 + bend * 34)], c, 3, arrow='end')
    D.text(ox + 20, 104, '機尾', GREY, 11).text(ox + 200, 80 if bend > 0 else 120, '機頭', GREY, 11)
    D.text(ox + 125, 166, air, BLUE, 12).text(ox + 125, 186, '→ ' + res, c, 14, bold=True)
D.line([(270, 10), (270, 194)], GREY, 1, dash='4 4')
D.text(270, 212, '紙飛機的機尾就是它的升降舵：後緣往哪邊折，機頭就往哪邊去', GREY, 12)
D.save('06-trim', '紙飛機機尾的後緣往上折，空氣會把機尾往下壓，機頭就抬高；往下折則機頭往下栽')

# ---------------------------------------------------------------- 第 7 章
D = Dia(540, 210, 12)
D.text(135, 18, '螺旋槳：會轉的機翼', bold=True, fs=13).text(405, 18, '推很多空氣，還是推很快？', bold=True, fs=13)
D.line([(270, 30), (270, 200)], GREY, 1, dash='4 4')
D.circle(110, 110, 9, fill=GREYF)
D.path('M110 101Q124 60 116 30Q100 60 106 101z', INK, 2, SOFT).path('M110 119Q96 160 104 190Q120 160 114 119z', INK, 2, SOFT)
D.path('M70 70A56 56 0 0 1 150 70', GREY, 1.5).line([(146, 64), (150, 70)], GREY, 1.5, arrow='end')
for y in (70, 110, 150):
    D.line([(140, y), (220, y)], BLUE, 2.5, arrow='end')
D.text(190, 60, '空氣被往後推', BLUE, 11).arrow(84, 110, 24, 110, GREEN, 3.5, '推力', dy=-10, fs=13)
D.box(290, 46, 60, 60, '', fill=SKY, r=30).text(320, 124, '大螺旋槳', fs=12, bold=True)
for y in (60, 76, 92): D.line([(356, y), (392, y)], BLUE, 2, arrow='end')
D.text(455, 70, '很多空氣', BLUE, 12).text(455, 88, '慢慢推', BLUE, 12).text(455, 110, '省力、安靜', GREEN, 12, bold=True)
D.box(308, 150, 24, 24, '', fill=PINK, r=12).text(320, 192, '小噴嘴', fs=12, bold=True)
D.line([(338, 162), (420, 162)], RED, 3, arrow='end')
D.text(470, 150, '少少空氣', RED, 12).text(470, 168, '很快地推', RED, 12).text(470, 190, '費力、吵', ORANGE, 12, bold=True)
D.save('07-prop', '螺旋槳的每片槳葉都是一片旋轉的機翼，把空氣往後推而得到往前的推力；推很多空氣慢慢推，比推少量空氣快快推省力')

flowh('07-jet', '噴射引擎的四個步驟：前面吸進空氣，壓縮機把它壓縮，燃燒室噴油點火，高溫氣體往後噴出並帶動渦輪',
      ['① 吸\n前面的大風扇\n把空氣吸進來', '② 壓\n一排排葉片\n把空氣壓縮', '③ 燒\n噴進燃料點火\n氣體急速膨脹', '④ 噴\n高速往後噴出\n順便推動渦輪\n帶動前面的風扇'], w=540, bh=86, fs=12, fill=SOFT)

# ---------------------------------------------------------------- 第 8 章
D = Dia(540, 220, 12)
D.path('M90 120Q90 96 130 96L200 96Q232 100 236 120Q232 138 200 140L130 140Q90 140 90 120z', INK, 2, SKY)
D.path('M236 116L330 108L330 122L236 126z', INK, 2, SKY)
D.line([(60, 82), (270, 82)], INK, 4).line([(165, 82), (165, 96)], INK, 3)
D.circle(332, 106, 16, fill='#fff').line([(332, 90), (332, 122)], INK, 2.5)
D.path('M100 62A70 22 0 0 1 230 62', BLUE, 2).line([(224, 56), (230, 62)], BLUE, 2, arrow='end')
D.text(165, 48, '主旋翼往這邊轉', BLUE, 12, bold=True)
D.path('M120 166A60 18 0 0 0 220 166', RED, 2).line([(126, 170), (120, 166)], RED, 2, arrow='end')
D.text(170, 196, '機身會想往反方向轉', RED, 12, bold=True)
D.text(430, 60, '尾旋翼往旁邊吹', GREEN, 12, bold=True).text(430, 78, '把機身頂住', GREEN, 12)
D.line([(380, 72), (350, 100)], GREEN, 1.5)
D.text(430, 150, '你推東西，東西也推你：', GREY, 12).text(430, 168, '引擎轉動旋翼，', GREY, 12).text(430, 186, '旋翼也反過來轉動機身', GREY, 12)
D.save('08-heli', '直升機的主旋翼往一個方向轉，機身就會想往反方向轉；尾旋翼往旁邊吹風，把機身頂住不讓它轉')

D = Dia(540, 240, 12)
cx, cy = 180, 124
P4 = [(-70, -70, '1', True), (70, -70, '2', False), (70, 70, '3', True), (-70, 70, '4', False)]
D.line([(cx - 70, cy - 70), (cx + 70, cy + 70)], INK, 6).line([(cx + 70, cy - 70), (cx - 70, cy + 70)], INK, 6)
D.box(cx - 22, cy - 22, 44, 44, '', fill=GREYF, r=8)
for dx, dy, n, cw in P4:
    c = BLUE if cw else ORANGE
    D.circle(cx + dx, cy + dy, 36, c=c, fill=SKY if cw else SOFT, sw=2.5).text(cx + dx, cy + dy + 5, n, fs=16, bold=True)
    D.path(f'M{cx + dx - 24} {cy + dy - 14}A28 28 0 0 1 {cx + dx + 24} {cy + dy - 14}' if cw else f'M{cx + dx + 24} {cy + dy - 14}A28 28 0 0 0 {cx + dx - 24} {cy + dy - 14}', c, 2)
    D.line([(cx + dx + (20 if cw else -20), cy + dy - 19), (cx + dx + (24 if cw else -24), cy + dy - 14)], c, 2, arrow='end')
D.arrow(cx, cy - 30, cx, cy - 62, GREY, 2.5, '機頭', dx=22, dy=6, fs=11)
D.text(410, 50, '1 號和 3 號：順時針', BLUE, 13, bold=True).text(410, 76, '2 號和 4 號：逆時針', ORANGE, 13, bold=True)
D.text(410, 116, '對角的兩顆轉同一個方向。', fs=12).text(410, 136, '兩組的扭力互相抵消，', fs=12).text(410, 156, '所以不需要尾旋翼。', fs=12)
D.text(410, 196, '改變四顆馬達各自的轉速，', GREEN, 12, bold=True).text(410, 216, '就能做出所有的動作', GREEN, 12, bold=True)
D.save('08-quad', '四軸無人機從上面看：對角的 1 號和 3 號馬達順時針轉，2 號和 4 號逆時針轉，兩組的扭力互相抵消')

# ---------------------------------------------------------------- 第 9、10 章
arch('09-parts', '無人機的組成：電池供電給電調和飛控，飛控讀感測器和遙控器的指令，算出四顆馬達各要轉多快，交給電調去驅動馬達和螺旋槳',
     [N('遙控器／任務指令：我想往哪裡飛', SOFT, bold=True), N('接收機：把無線電訊號變成數字', GREYF),
      N('飛控（一台小電腦）：每秒算幾百次「四顆馬達各要轉多快」', SKY, br=[('讀', '感測器：陀螺儀、加速度計、氣壓計、GPS', MINT)], bold=True),
      N('電調 × 4：照飛控的指示，控制送給馬達的電', MINT, br=[('供電', '電池', PINK)]), N('馬達 × 4 ＋ 螺旋槳 × 4：把空氣往下推', LILAC)], w=540, mw=300)

D = Dia(540, 220, 12)
nodes = [(270, 28, '想要的姿態\n（例如：保持水平）', SOFT), (450, 110, '飛控比較：\n差多少？', SKY), (270, 190, '調整四顆馬達\n的轉速', MINT), (90, 110, '感測器量到\n現在的姿態', LILAC)]
for x, y, t, c in nodes:
    D.box(x - 80, y - 24, 160, 48, t, fill=c, fs=12, bold=True)
D.line([(350, 34), (450, 34), (450, 84)], INK, 2.5, arrow='end')
D.line([(450, 136), (450, 190), (352, 190)], INK, 2.5, arrow='end')
D.line([(188, 190), (90, 190), (90, 136)], INK, 2.5, arrow='end')
D.line([(170, 110), (368, 110)], INK, 2.5, arrow='end')
D.text(270, 100, '一圈一圈不停地做', RED, 12, bold=True).text(270, 128, '每秒幾百到幾千次', RED, 12)
D.text(60, 176, '機身動了', GREY, 11)
D.save('10-loop', '飛行控制的迴圈：感測器量出現在的姿態，飛控和想要的姿態比較算出差多少，調整四顆馬達的轉速，機身改變後再量一次，每秒重複幾百次')

# ---------------------------------------------------------------- 第 11 章
D = Dia(540, 250, 12)
sats = [(120, 50, 120, BLUE), (420, 46, 190, GREEN), (290, 30, 152, ORANGE)]
tx, ty = 262, 180
for i, (x, y, r, c) in enumerate(sats):
    r = math.hypot(tx - x, ty - y)
    D.raw(f'<circle cx="{x}" cy="{y}" r="{r:.1f}" fill="none" stroke="{c}" stroke-width="2" stroke-dasharray="6 4"/>')
    D.box(x - 16, y - 9, 32, 18, f'{i + 1}', fill='#fff', c=c, r=4, fs=12, bold=True)
    D.line([(x - 30, y), (x - 16, y)], c, 4).line([(x + 16, y), (x + 30, y)], c, 4)
D.box(0, 214, 540, 36, '', fill='#fff', c='#fff', r=0)
D.dot(tx, ty, RED, 6).text(tx + 12, ty - 10, '你在這裡', RED, 13, 'start', True)
D.text(10, 238, '每顆衛星告訴你「你離我多遠」＝ 一個圓', GREY, 12, 'start').text(532, 238, '三個圓只交在一個點', RED, 12, 'end', True)
D.save('11-gps', '衛星定位的原理：每顆衛星告訴你離它多遠，等於畫出一個圓；三個圓只會交在同一個點，那裡就是你的位置')

D = Dia(540, 250, 12)
D.line([(20, 220), (520, 220)], INK, 3)
D.box(20, 60, 500, 160, '', fill='#eaf6ff', r=0, sw=0, c='#eaf6ff')
D.box(20, 150, 300, 70, '', fill=MINT, r=0, sw=1, c=GREEN)
D.line([(20, 150), (520, 150)], GREEN, 2, dash='6 4').text(26, 144, '400 呎（約 120 公尺）', GREEN, 12, 'start', True)
D.box(340, 60, 180, 160, '', fill=PINK, r=0, sw=1, c=RED)
D.text(430, 96, '機場周圍', RED, 13, bold=True).text(430, 116, '以及其他禁航、限航區', RED, 12).text(430, 140, '不能飛', RED, 14, bold=True)
D.text(170, 180, '一般無人機活動的高度', GREEN, 12, bold=True).text(170, 200, '（還要看當地有沒有另外的限制）', GREEN, 11)
plane(D, 150, 40, 0.5, '#fff')
D.text(250, 44, '載人的飛機在上面', GREY, 12, 'start')
D.text(270, 240, '示意圖：實際的範圍和高度以主管機關公布的為準', GREY, 11)
D.save('11-airspace', '空域的示意圖：地面到四百呎左右是一般無人機活動的高度，載人的飛機在更高的地方；機場周圍等禁航區不能飛')

# ---------------------------------------------------------------- 第 12 章
D = Dia(540, 240, 12)
D.path('M100 30Q40 30 40 96Q40 140 86 176L114 176Q160 140 160 96Q160 30 100 30z', INK, 2, PINK)
D.box(86, 196, 28, 22, '', fill=SOFT, r=3).line([(88, 176), (90, 196)], INK, 1.5).line([(112, 176), (110, 196)], INK, 1.5)
D.text(100, 100, '熱空氣', RED, 13, bold=True).text(100, 120, '比較輕', RED, 12)
D.arrow(100, 26, 100, 4, BLUE, 3)
D.text(180, 60, '熱氣球：整個「泡」在空氣裡，', fs=12, anchor='start').text(180, 80, '裡面的熱空氣比外面的冷空氣輕，', fs=12, anchor='start').text(180, 100, '所以被往上頂（浮力）', BLUE, 12, 'start', True)
D.path('M230 150L320 130L300 190z', INK, 2, MINT).line([(300, 190), (240, 232)], INK, 1.5)
D.line([(190, 150), (226, 150)], BLUE, 2, arrow='end').text(184, 142, '風', BLUE, 12)
D.arrow(286, 150, 286, 118, BLUE, 2.5)
D.text(340, 148, '風箏：線拉著它斜斜地迎著風，', fs=12, anchor='start').text(340, 166, '風把它往上頂。', fs=12, anchor='start').text(340, 190, '和機翼是同一個道理，', BLUE, 12, 'start', True).text(340, 208, '只是它靠線拉著不被吹走', BLUE, 12, 'start', True)
D.save('12-others', '兩種不靠引擎的飛法：熱氣球裡的熱空氣比外面的冷空氣輕，被浮力往上頂；風箏被線拉著斜斜迎風，風把它往上頂')

flowv('13-method', '公平的飛行測試流程：一次只改一個地方，每種設計丟好幾次，量出距離取平均，比較後再決定下一步改什麼',
      ['① 決定要比什麼：飛得遠？還是飛得久？', '② 做一架「基準機」，丟 5 次，量平均', '③ 只改一個地方（例如機尾往上折 2 毫米）', '④ 用同樣的丟法再丟 5 次，量平均', '⑤ 比基準機好就留著，不好就改回去'], back=(4, 2, '再改\n下一個\n地方'), w=500, bh=38, gap=14, fs=13, fill=MINT)
print('figs ok')
