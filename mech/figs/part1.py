#!/usr/bin/env python3
"""《動手玩機構》第 1–7 章的圖。用法：python3 mech/figs/part1.py [--apply]"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from common import *

# ---------------------------------------------------------------- 第 1 章
ch = Chapter('mech', '01-機械是什麼')
D = Dia(520, 130, 14)
D.box(10, 44, 130, 56, '輸入端\n小力、長距離', fill=SKY, c=BLUE).box(195, 44, 130, 56, '機構\n槓桿／齒輪／連桿', fill=SOFT).box(380, 44, 130, 56, '輸出端\n大力、短距離', fill='#dafbe1', c=GREEN)
D.arrow(142, 72, 193, 72, INK, 3).arrow(327, 72, 378, 72, INK, 3).text(10, 26, '你出的力、你移動的距離', GREY, 12, 'start').text(510, 26, '對方得到的力、對方移動的距離', GREY, 12, 'end')
ch.rep(1, D.save('01-io', '機械的三個部分：輸入端是你出的力和你移動的距離，經過中間的機構，輸出端是對方得到的力和移動的距離'))
D = Dia(520, 330, 13)
for i, (title, x1, x2, fx, fy_, rx, sub) in enumerate((('第一類：支點在中間', 60, 460, 300, 0, 440, '剪刀、蹺蹺板、撬棍'), ('第二類：抗力在中間 → 一定省力', 60, 460, 460, 0, 330, '開瓶器、手推車、胡桃鉗'), ('第三類：施力在中間 → 費力，但換到速度和距離', 60, 460, 60, 0, 440, '鑷子、釣竿、掃把、你的前臂'))):
    y = 62 + i * 110
    ex = 80 if i < 2 else 200
    D.text(20, y - 40, title, anchor='start', bold=True).text(500, y - 40, sub, GREY, 12, 'end')
    bar(D, (x1, y), (x2, y)); D.path(f'M{fx} {y+5}l-14 26h28z', INK, 2, STEEL).text(fx, y + 48, '支點')
    D.arrow(ex, y - 34, ex, y - 6, RED, 4).text(ex + 10, y - 20, '施力', RED, anchor='start')
    D.arrow(rx, y - 6, rx, y - 34, BLUE, 4).text(rx - 10, y - 20, '抗力', BLUE, anchor='end')
ch.rep(2, D.save('01-levers', '三類槓桿：第一類支點在中間；第二類抗力在中間，一定省力；第三類施力在中間，費力但換到速度和距離'))
D = Dia(520, 130, 13)
bar(D, (20, 30), (80, 30)); D.text(100, 35, '桿（Link）：不會變形的一段硬物，例如冰棒棍、筆桿', anchor='start')
joint(D, 50, 66); D.text(100, 71, '關節（Joint）：兩根桿可以互相轉動的地方，例如兩腳釘、鉚釘', anchor='start')
ground(D, 50, 98); D.text(100, 106, '固定端（Ground）：接在不動的東西上，例如桌子、機殼', anchor='start')
ch.rep(3, D.save('01-symbols', '機構簡圖的三個符號：粗線是桿，小圓圈是關節，底下有斜線的橫線是固定端'))
D = Dia(460, 170, 13)
bar(D, (40, 40), (420, 130), '#57606a'); bar(D, (40, 130), (420, 40), '#8c959f'); joint(D, 230, 85)
D.text(40, 26, '刀刃 A').text(40, 156, '刀刃 B').text(420, 156, '握把 A').text(420, 26, '握把 B').text(230, 60, '鉚釘（關節，也是支點）', bold=True)
ch.rep(4, D.save('01-scissors', '剪刀的機構簡圖：兩根桿在中間用一顆鉚釘接在一起，每一根都是第一類槓桿，共用同一個支點') + '\n\n兩葉各是一根第一類槓桿，共用一個支點。')
ch.save()

# ---------------------------------------------------------------- 第 2 章
ch = Chapter('mech', '02-齒輪')
D = Dia(520, 190, 13)
D.text(130, 20, '摩擦輪：靠邊緣摩擦，會打滑', bold=True).text(390, 20, '齒輪：齒卡齒，不打滑', bold=True)
D.circle(90, 100, 40, fill=STEEL).circle(170, 100, 40, fill=STEEL).text(90, 105, 'A').text(170, 105, 'B')
gear(D, 350, 100, 38, 12, label='A'); gear(D, 430, 100, 38, 12, label='B', rot=math.pi / 12)
for cx, cw in ((90, True), (170, False), (350, True), (430, False)):
    spin(D, cx, 100, 52, cw)
D.text(130, 178, '兩個輪子轉的方向相反', GREY).text(390, 178, '轉向一樣相反，但不會滑', GREY)
ch.rep(1, D.save('02-friction-gear', '摩擦輪和齒輪：兩個輪子邊緣相貼，轉向相反；摩擦輪會打滑，齒輪的齒互相卡住所以不會') + '\n\n' + LAB('gears'))
D = Dia(580, 244, 13)
# 從側面看（齒輪變成長方形，高度就是直徑）：三根軸由上到下
for y, name in ((44, '手搖的軸'), (104, '中間的軸'), (164, '輸出的軸')):
    D.line([(70, y), (400, y)], '#57606a', 4).text(60, y + 5, name, GREY, 12, 'end')
D.box(150, 32, 26, 24, '12', fill=SOFT, r=2, fs=12).box(150, 56, 26, 96, '36', fill=STEEL, r=2, fs=12)
D.box(270, 92, 26, 24, '12', fill=SOFT, r=2, fs=12).box(270, 116, 26, 96, '36', fill='#c8e1ff', r=2, fs=12)
D.text(163, 22, '第一級 ×3', RED, bold=True).text(283, 82, '第二級 ×3', RED, bold=True).text(410, 49, '← 手搖', anchor='start').text(410, 169, '→ 輸出', anchor='start').text(410, 109, '36 齒和 12 齒鎖在同一根軸上', GREY, 12, 'start')
D.text(300, 232, '總共 3 × 3 ＝ 9：手搖 9 圈，輸出才轉 1 圈', RED, bold=True)
ch.rep(2, D.save('02-compound', '兩級齒輪組：手搖的 12 齒帶動 36 齒；36 齒同一根軸上的另一個 12 齒，再帶動第二個 36 齒。每一級是 3 倍，合起來 9 倍'))
D = Dia(480, 190, 13)
gear(D, 100, 96, 28, 12, SOFT, ''); gear(D, 156, 96, 28, 12, rot=math.pi / 12); gear(D, 240, 96, 56, 24, '#c8e1ff', rot=math.pi / 24 * 0)
spin(D, 100, 96, 42, True); spin(D, 156, 96, 42, False); spin(D, 240, 96, 70, True)
D.text(86, 146, '主動 12 齒', anchor='end').text(156, 30, '惰輪 12 齒', GREY).text(240, 182, '從動 24 齒').text(400, 90, '主動和從動', GREY).text(400, 108, '轉向相同', RED, bold=True)
ch.rep(3, D.save('02-idler', '惰輪：主動輪和從動輪中間夾一個惰輪，主動輪順時針、惰輪逆時針、從動輪又是順時針，所以輸入和輸出同方向'))
D = Dia(500, 190, 13)
D.box(40, 60, 200, 30, r=4, fill=STEEL)
for i in range(9):
    D.line([(52 + i * 22, 90), (66 + i * 22, 60)], INK, 2.5)
D.line([(10, 75), (40, 75)], INK, 4).line([(240, 75), (262, 75)], INK, 4).text(140, 44, '蝸桿（側面看）', bold=True).text(140, 112, '轉 1 圈', RED)
gear(D, 380, 100, 60, 30, '#c8e1ff'); D.text(380, 76, '蝸輪 30 齒', bold=True).text(380, 132, '只走 1 齒', RED).arrow(268, 75, 312, 75, INK, 2.5)
D.text(250, 180, '齒輪比 ＝ 30：蝸桿轉 30 圈，蝸輪才轉 1 圈', GREY)
ch.rep(4, D.save('02-worm', '蝸桿和蝸輪：蝸桿轉一圈，30 齒的蝸輪只前進一齒，所以要轉 30 圈蝸輪才轉一圈'))
D = Dia(500, 170, 13)
gear(D, 200, 70, 36, 12, SOFT); spin(D, 200, 70, 50, True)
pts = [(40, 150), (40, 124)]
for i in range(22):
    x = 40 + i * 19
    pts += [(x + 4, 124), (x + 7, 112), (x + 12, 112), (x + 15, 124)]
pts += [(460, 124), (460, 150)]
D.path('M' + 'L'.join(f'{x} {y}' for x, y in pts) + 'z', INK, 1.8, STEEL).text(120, 144, '齒條', bold=True).text(136, 40, '小齒輪', bold=True)
D.line([(300, 96), (420, 96)], RED, 2, arrow='both').text(360, 86, '齒條左右直線移動', RED)
ch.rep(5, D.save('02-rack', '齒條與小齒輪：小齒輪轉動，底下一整排齒的齒條就左右直線移動'))
ch.save()

# ---------------------------------------------------------------- 第 3 章
ch = Chapter('mech', '03-連桿與凸輪')
D = Dia(520, 200, 13)
for pts_, title, sub, x0 in (([(50, 130), (130, 130), (90, 60)], '三根桿', '三角形，動不了', 90), ([(200, 130), (220, 60), (300, 60), (320, 130)], '四根桿', '推一根，其他都被決定：剛好會動', 260),
                              ([(390, 130), (380, 80), (430, 46), (480, 80), (470, 130)], '五根以上', '還會亂晃，要兩個輸入', 430)):
    for i in range(len(pts_)):
        bar(D, pts_[i], pts_[(i + 1) % len(pts_)])
    for p in pts_:
        joint(D, *p, r=5)
    D.text(x0, 24, title, bold=True).text(x0, 160, sub, GREY, 12)
D.text(90, 178, '（第 5 章會說這是最穩的結構）', GREY, 11)
ch.rep(1, D.save('03-bars', '三根桿接成三角形，完全動不了；四根桿接成一圈，推其中一根，其他每一根的位置都跟著被決定；五根以上還可以亂晃'))
A, B, C_, D_ = (110, 190), (160, 80), (380, 60), (420, 190)
D = Dia(520, 240, 13)
bar(D, A, B, RED); bar(D, B, C_, BLUE); bar(D, C_, D_, GREEN); D.line([A, D_], GREY, 2, dash='6 5')
for p, n, dx, dy in ((A, 'A', -16, 5), (B, 'B', -14, -8), (C_, 'C', 14, -8), (D_, 'D', 16, 5)):
    joint(D, *p, n, dx, dy)
ground(D, A[0], A[1] + 10); ground(D, D_[0], D_[1] + 10)
D.text(96, 130, '曲柄', RED, anchor='end', bold=True).text(96, 146, '（Crank）', RED, 11, 'end').text(270, 54, '連桿（Coupler）', BLUE, bold=True).text(440, 124, '搖桿', GREEN, anchor='start', bold=True).text(440, 140, '（Rocker）', GREEN, 11, 'start').text(265, 216, '固定桿（Ground）', GREY, bold=True)
ch.rep(2, D.save('03-fourbar', '四連桿機構：A、D 兩點固定；AB 是曲柄，BC 是連桿，CD 是搖桿，A 到 D 之間是固定桿') + '\n\n' + LAB('fourbar'))
D = Dia(520, 170, 13)
for x0, lean, title in ((30, 34, '曲柄斜的時候'), (300, 0, '曲柄直立的時候')):
    a, d_ = (x0, 140), (x0 + 150, 140)
    b, c = (x0 + lean, 60), (x0 + 150 + lean, 60)
    bar(D, a, b, RED); bar(D, b, c, BLUE); bar(D, d_, c, GREEN); D.line([a, d_], GREY, 2, dash='6 5')
    for p, n, dx, dy in ((a, 'A', -14, 6), (b, 'B', -14, -4), (c, 'C', 14, -4), (d_, 'D', 14, 6)):
        joint(D, *p, n, dx, dy, r=5)
    D.text(x0 + 90, 24, title, GREY)
D.arrow(232, 100, 280, 100, INK, 2.5).text(260, 164, '連桿 BC 永遠和 AD 平行：不管曲柄轉到哪，BC 都是橫的', GREY)
ch.rep(3, D.save('03-parallel', '平行四邊形連桿：曲柄和搖桿一樣長、連桿和固定桿一樣長，所以連桿 BC 不管轉到哪裡都保持水平'))
D = Dia(520, 200, 13)
a, b = (90, 150), (140, 70)
bar(D, a, b, RED); bar(D, b, (400, 150), BLUE); joint(D, *a, 'A', -14, 6); joint(D, *b, 'B', -12, -8); ground(D, 90, 160)
D.line([(300, 166), (500, 166)], INK, 3).box(400, 134, 70, 30, '滑塊', fill=SOFT); joint(D, 400, 150, r=5)
D.line([(330, 118), (470, 118)], RED, 2, arrow='both').text(400, 108, '來回直線運動', RED).text(100, 104, '曲柄', RED, anchor='end', bold=True).text(270, 96, '連桿', BLUE, bold=True).text(400, 186, '滑槽', GREY)
ch.rep(4, D.save('03-slider', '曲柄滑塊機構：曲柄繞著 A 點轉，連桿把滑塊在滑槽裡推過去又拉回來，旋轉變成來回的直線運動'))
D = Dia(500, 260, 13)
D.path('M' + 'L'.join(f'{250 + (40 + 20 * ((1 + math.cos(t / 60 * 2 * math.pi)) / 2) ** 4) * math.sin(t / 60 * 2 * math.pi):.1f} {170 - (40 + 20 * ((1 + math.cos(t / 60 * 2 * math.pi)) / 2) ** 4) * math.cos(t / 60 * 2 * math.pi):.1f}' for t in range(60)) + 'z', INK, 2.5, STEEL).dot(250, 170, INK, 5)
D.box(226, 88, 48, 22, '腳', fill=SOFT, r=3).line([(250, 88), (250, 22)], INK, 5).box(238, 34, 24, 34, r=3, fill='none', c=BLUE)
D.text(274, 54, '← 導管（吸管），讓它不會歪', BLUE, anchor='start').text(284, 103, '← 平貼在凸輪上', GREY, anchor='start').text(250, 14, '從動件（只能上下）', bold=True)
D.line([(250, 170), (250, 110)], RED, 1.5, dash='4 3').line([(250, 170), (210, 170)], BLUE, 1.5, dash='4 3')
D.text(196, 120, '最長半徑 30 mm →', RED, 12, 'end').text(196, 175, '最短半徑 20 mm →', BLUE, 12, 'end').text(380, 150, '升程 ＝ 30 − 20', anchor='start').text(380, 168, '＝ 10 mm', anchor='start', bold=True).text(250, 250, '凸輪（繞著軸心轉）', bold=True)
ch.rep(5, D.save('03-cam', '凸輪和從動件：凸輪是一片蛋形的板子，繞軸心轉；最長的半徑 30 毫米轉到上面時把從動件頂高，最短的半徑 20 毫米轉到上面時從動件落下，升程是 10 毫米') + '\n\n' + LAB('cam'))
D = Dia(500, 210, 13)
pts = []
n, R1, R2, cx, cy = 12, 62, 44, 190, 120
for i in range(n):
    a0, a1 = i / n * 2 * math.pi, (i + 1) / n * 2 * math.pi
    pts += [(cx + R1 * math.cos(a0), cy + R1 * math.sin(a0)), (cx + R2 * math.cos(a1), cy + R2 * math.sin(a1))]
D.path('M' + 'L'.join(f'{x:.1f} {y:.1f}' for x, y in pts) + 'z', INK, 2, STEEL).circle(cx, cy, 7, fill='#fff').text(cx, cy + 34, '棘輪', bold=True)
D.line([(300, 30), (248, 92)], '#7a4a21', 7).circle(300, 30, 6, fill='#fff').text(310, 26, '棘爪（Pawl），橡皮筋壓著', anchor='start', bold=True)
D.text(280, 110, '順時針：棘爪滑過斜面，可以轉', GREEN, anchor='start').text(280, 140, '逆時針：棘爪頂住直面，卡死', RED, anchor='start')
ch.rep(6, D.save('03-ratchet', '棘輪和棘爪：棘輪的每個齒一邊是斜面、一邊是直面。往一個方向轉時棘爪滑過斜面，往另一個方向轉時棘爪頂住直面卡死'))
ch.save()

# ---------------------------------------------------------------- 第 4 章
ch = Chapter('mech', '04-皮帶鏈條與軸')
D = Dia(520, 200, 13)
x1, r1, x2, r2, y = 110, 26, 370, 78, 110
D.circle(x1, y, r1, fill=STEEL).circle(x2, y, r2, fill=STEEL).dot(x1, y, INK, 4).dot(x2, y, INK, 4)
k = math.asin((r2 - r1) / (x2 - x1))
for sgn in (1, -1):
    D.line([(x1 - sgn * 0 - r1 * math.sin(k), y - sgn * r1 * math.cos(k)), (x2 - r2 * math.sin(k), y - sgn * r2 * math.cos(k))], '#24292f', 4)
D.text(x1, 20, '驅動輪（馬達轉它）', bold=True).text(x1, 166, '直徑 20 mm').text(x2, 20, '從動輪（被帶著轉）', bold=True).text(x2, 134, '直徑 60 mm').text(230, 100, '皮帶', GREY)
ch.rep(1, D.save('04-belt', '皮帶傳動：直徑 20 毫米的驅動輪用一條皮帶帶動直徑 60 毫米的從動輪') + '\n\n' + LAB('belt'))
D = Dia(500, 230, 13)
D.circle(170, 115, 96, fill=STEEL).circle(170, 115, 74, fill='#fff').circle(170, 115, 52, fill=STEEL).circle(170, 115, 30, fill='#fff')
for i in range(10):
    a = i / 10 * 2 * math.pi
    D.circle(170 + 63 * math.cos(a), 115 + 63 * math.sin(a), 10, fill='#8c959f', sw=1.5)
D.text(290, 40, '← 外環（Outer Race）', anchor='start').text(290, 90, '← 滾珠（Ball）', anchor='start').text(290, 140, '← 內環（Inner Race），套在軸上', anchor='start').text(290, 190, '滾珠之間有保持架（Cage），', GREY, 12, 'start').text(290, 206, '讓滾珠不會擠在一起', GREY, 12, 'start').text(170, 120, '軸', GREY)
ch.rep(2, D.save('04-bearing', '滾珠軸承的剖面：外環和內環之間夾著一圈滾珠，內環套在軸上跟著轉，外環固定不動'))
D = Dia(520, 130, 13)
for x0, title, sub, c, kind in ((30, '對齊良好', 'OK', GREEN, 0), (200, '偏移', '震動、磨損', RED, 1), (370, '角度不對', '震動、磨損', RED, 2)):
    D.text(x0 + 60, 20, title, bold=True).text(x0 + 60, 118, sub, c)
    D.line([(x0, 60), (x0 + 56, 60)], '#57606a', 7).box(x0 + 50, 48, 20, 28 if kind != 1 else 40, r=3, fill=SOFT)
    if kind == 0:
        D.line([(x0 + 64, 60), (x0 + 120, 60)], '#57606a', 7)
    elif kind == 1:
        D.line([(x0 + 64, 76), (x0 + 120, 76)], '#57606a', 7)
    else:
        D.line([(x0 + 64, 62), (x0 + 118, 88)], '#57606a', 7)
ch.rep(3, D.save('04-misalign', '兩根軸接在一起的三種情況：對齊良好；兩根軸平行但錯開；兩根軸之間有夾角。後兩種都會震動和磨損'))
ch.save()

# ---------------------------------------------------------------- 第 5 章
ch = Chapter('mech', '05-結構與材料')
D = Dia(520, 170, 13)
D.text(130, 20, '四邊形：一推就歪', bold=True).text(410, 20, '三角形：推不動', bold=True)
for pts_ in ([(30, 130), (30, 60), (100, 60), (100, 130)], [(150, 130), (180, 66), (250, 66), (220, 130)]):
    for i in range(4):
        bar(D, pts_[i], pts_[(i + 1) % 4])
    for p in pts_:
        joint(D, *p, r=5)
D.arrow(108, 96, 142, 96, INK, 2.5).arrow(150, 50, 176, 50, RED, 3, '推', dy=-8)
tri = [(360, 130), (460, 130), (410, 50)]
for i in range(3):
    bar(D, tri[i], tri[(i + 1) % 3])
for p in tri:
    joint(D, *p, r=5)
D.arrow(350, 60, 396, 60, RED, 3, '推', dy=-8)
ch.rep(2, D.save('05-tri', '四根桿釘成的四邊形一推就歪成平行四邊形；三根桿釘成的三角形推不動') + '\n\n' + LAB('truss'))
D = Dia(520, 150, 13)
top = [(80 + i * 80, 40) for i in range(5)]
bot = [(40 + i * 80, 110) for i in range(6)]
for i in range(4):
    bar(D, top[i], top[i + 1], RED, 6)
for i in range(5):
    bar(D, bot[i], bot[i + 1], BLUE, 6); bar(D, bot[i], top[i], '#7a4a21', 5); bar(D, top[i], bot[i + 1], '#7a4a21', 5)
for p in top + bot:
    joint(D, *p, r=4)
D.text(240, 24, '上弦：受壓', RED, bold=True).text(240, 136, '下弦：受拉', BLUE, bold=True).text(430, 136, '斜桿：有拉有壓', GREY, 12)
ch.rep(3, D.save('05-truss', '華倫式桁架：上下兩條長桿之間用斜桿連成一格一格的三角形。上面那條受壓，下面那條受拉，斜桿有的拉有的壓'))
D = Dia(520, 170, 13)
D.text(90, 20, '實心方樑', bold=True).text(260, 20, '工字樑', bold=True).text(430, 20, '空心管', bold=True)
D.box(50, 40, 80, 80, r=0, fill='#8c959f').path('M220 40h80v18h-30v44h30v18h-80v-18h30v-44h-30z', INK, 2, '#8c959f').box(390, 40, 80, 80, r=0, fill='#8c959f').box(408, 58, 44, 44, r=0, fill='#fff')
D.text(90, 144, '材料多、重', GREY).text(260, 144, '材料少，幾乎一樣強', GREY).text(430, 144, '各方向都強', GREY)
ch.rep(4, D.save('05-sections', '三種樑的斷面：實心方樑材料多又重；工字樑把材料集中在上下兩邊，材料少但幾乎一樣強；空心管各個方向都強'))
ch.save()

# ---------------------------------------------------------------- 第 6 章
ch = Chapter('mech', '06-固定與連接')
D = Dia(520, 210, 13)
D.box(60, 50, 60, 36, r=6, fill=STEEL).text(90, 73, '╳', fs=16).box(72, 86, 36, 100, r=2, fill=STEEL)
for i in range(11):
    D.line([(72, 92 + i * 8.6), (108, 96 + i * 8.6)], INK, 1.5)
D.text(140, 62, '← 頭（Head）', anchor='start', bold=True).text(240, 62, '上面的槽是驅動槽：十字、一字、內六角、星形', GREY, 12, 'start')
D.text(140, 120, '← 螺紋（Thread）', anchor='start', bold=True).line([(116, 135.6), (132, 135.6)], RED, 1.2).line([(116, 144.2), (132, 144.2)], RED, 1.2).text(140, 146, '← 螺距（Pitch）：相鄰兩牙的距離', RED, anchor='start')
D.line([(56, 86), (56, 186)], BLUE, 1.5, arrow='both').text(48, 132, '長', BLUE, anchor='end').text(48, 150, '度', BLUE, anchor='end')
D.line([(72, 198), (108, 198)], GREEN, 1.5, arrow='both').text(118, 203, '螺紋外徑（公稱直徑，M3 就是 3 mm）', GREEN, anchor='start')
ch.rep(1, D.save('06-screw', '螺絲的部位：最上面是頭，頭上的槽叫驅動槽；下面是螺紋，相鄰兩牙的距離叫螺距；長度從頭的下緣量起；螺紋的外徑就是公稱直徑') + '\n\n沉頭螺絲的長度是連頭一起算。')
D = Dia(460, 200, 13)
D.box(60, 20, 240, 130, r=4, fill=PLA).box(140, 56, 80, 40, r=2, fill='#fff').box(146, 60, 68, 32, '螺帽', r=2, fill=STEEL).box(172, 92, 16, 100, r=0, fill='#8c959f', sw=1.5)
D.text(80, 42, '列印件', anchor='start', bold=True).text(232, 80, '← 六角凹槽，裝 M3 螺帽', anchor='start').text(196, 176, '← 螺絲從另一片零件穿過來', anchor='start')
ch.rep(2, D.save('06-nut-trap', '螺帽槽的側視圖：列印件裡面留一個六角形的凹槽放螺帽，螺絲從另一片零件穿過來鎖進去'))
D = Dia(520, 190, 13)
D.text(80, 20, '嵌入件', bold=True).text(260, 20, '壓入前', bold=True).text(430, 20, '壓入後', bold=True)
D.box(60, 50, 40, 60, r=3, fill='#c9a227').box(72, 50, 16, 60, r=0, fill='#fff', sw=1)
for i in range(5):
    D.line([(60, 58 + i * 11), (72, 62 + i * 11)], INK, 1).line([(88, 58 + i * 11), (100, 62 + i * 11)], INK, 1)
D.text(112, 70, '← 滾花', anchor='start', fs=12).text(112, 100, '← 內螺紋', anchor='start', fs=12)
D.box(200, 110, 120, 60, r=3, fill=PLA).box(244, 110, 32, 46, r=0, fill='#fff').box(240, 62, 40, 46, r=3, fill='#c9a227').path('M250 30h20l-4 30h-12z', INK, 2, '#8c959f').text(284, 44, '烙鐵頭', anchor='start', fs=12).arrow(260, 36, 260, 20, RED, 0.1)
D.box(370, 110, 120, 60, r=3, fill=PLA).box(410, 110, 40, 46, r=3, fill='#c9a227').box(422, 110, 16, 46, r=0, fill='#fff', sw=1).text(430, 186, '塑膠融化後包住滾花', GREY, 12).text(260, 186, '列印件上先留一個孔', GREY, 12)
ch.rep(3, D.save('06-insert', '熱熔螺母嵌入件：外面有滾花、裡面有螺紋的小銅柱。用烙鐵頭加熱壓進列印件預留的孔裡，塑膠融化後包住滾花就固定了'))
D = Dia(520, 200, 13)
D.box(20, 50, 90, 110, '零件\n本體', fill=PLA).path('M110 80H400l22 16l-22 14H110z', INK, 2, PLA)
D.line([(110, 40), (400, 40)], BLUE, 1.5, arrow='both').text(255, 32, 'L（懸臂長度）', BLUE)
D.line([(440, 80), (440, 110)], GREEN, 1.5, arrow='both').text(450, 100, 't（厚度）', GREEN, anchor='start')
D.line([(400, 124), (422, 124)], RED, 1.5).line([(411, 96), (411, 124)], RED, 1, dash='3 3').text(430, 140, '倒鉤', RED, anchor='start').text(120, 136, '根部要有圓角（Fillet）', GREY, anchor='start')
D.text(120, 180, '倒鉤的進入面做斜角（約 30°），拆卸面比較陡（約 90°）', GREY, anchor='start')
ch.rep(4, D.save('06-snap', '懸臂卡扣的側視圖：一根長度 L、厚度 t 的懸臂從零件本體伸出來，末端有一個倒鉤；根部要做圓角'))
ch.save()

# ---------------------------------------------------------------- 第 7 章
ch = Chapter('mech', '07-公差與量測')
D = Dia(520, 200, 13)
for x0, title, hole, sub, gap in ((40, '間隙配合', '孔 5.3 mm', '軸可以轉、可以滑', 7), (300, '緊配合（過盈配合）', '孔 4.9 mm', '要敲進去，不會動', 0)):
    D.text(x0 + 90, 20, title, bold=True).text(x0 + 90, 40, hole, GREY)
    D.box(x0, 52, 180, 110, r=4, fill=PLA).circle(x0 + 90, 107, 44, fill='#fff').circle(x0 + 90, 107, 44 - gap, fill=STEEL).text(x0 + 90, 112, '軸 5.0').text(x0 + 90, 186, sub, GREY)
D.text(200, 86, '有縫隙 →', GREY, 12, 'end') if False else None
ch.rep(1, D.save('07-fit', '間隙配合：孔 5.3 毫米比軸 5.0 毫米大，中間有縫，軸可以轉可以滑。緊配合：孔 4.9 毫米比軸小，要敲進去，裝好就不會動') + '\n\n' + LAB('fit'))
D = Dia(520, 230, 12)
D.box(30, 70, 460, 34, r=3, fill=STEEL).path('M30 70V20h16l10 50z', INK, 2, STEEL).path('M30 104v70h30l-8 -70z', INK, 2, STEEL)
D.box(110, 62, 130, 60, r=4, fill='#fff', sw=2).path('M110 62V26h-14l-8 36z', INK, 2, '#fff').path('M110 122v52h-22l6 -52z', INK, 2, '#fff').box(490, 82, 24, 10, r=0, fill='#8c959f', sw=1.5)
for i in range(46):
    D.line([(56 + i * 9.4, 70), (56 + i * 9.4, 82 if i % 5 else 88)], INK, 1)
for i in range(0, 11):
    D.line([(120 + i * 10.6, 122), (120 + i * 10.6, 112)], INK, 1)
D.text(300, 60, '主尺（上面的刻度，一格 1 mm）', bold=True).text(175, 144, '游標（會滑動）', bold=True)
D.text(64, 18, '← 內測爪：量孔的內徑', anchor='start').text(74, 196, '外測爪：量外徑、厚度', anchor='start').text(500, 122, '深度尺', anchor='end').text(500, 138, '從尾端伸出來', GREY, 11, 'end')
ch.rep(2, D.save('07-caliper', '游標卡尺：長長的主尺上有毫米刻度，可以滑動的游標上有小刻度；上面的一對尖爪量內徑，下面的一對大爪量外徑和厚度，尾端伸出來的細桿量深度'))
D = Dia(520, 200, 12)
mm, x0 = 30.0, 40        # 1 mm 畫 30 px；主尺從 10 mm 開始
D.box(20, 30, 480, 50, r=3, fill=STEEL).box(20 + (12.14 - 10) * mm + x0 - 30, 80, 330, 56, r=3, fill='#fff')
for i in range(0, 15):
    x = x0 + i * mm
    D.line([(x, 80), (x, 56)], INK, 1.5).text(x, 48, str(10 + i))
for k in range(11):
    x = x0 + (12.14 - 10 + k * 0.98) * mm
    D.line([(x, 80), (x, 104)], RED if k == 7 else INK, 3 if k == 7 else 1.5).text(x, 120, str(k), RED if k == 7 else INK, bold=(k == 7))
D.text(34, 22, '主尺（mm）', anchor='start', bold=True).text(120, 152, '游標', anchor='start', bold=True)
xa = x0 + (12.14 - 10) * mm
D.line([(xa, 170), (xa, 140)], BLUE, 1.5, arrow='end').text(xa, 186, '游標 0 在 12 右邊一點 → 整數 12', BLUE, anchor='start')
xb = x0 + (12.14 - 10 + 7 * 0.98) * mm
D.line([(xb, 20), (xb, 30)], RED, 0.1).text(xb, 20, '第 7 條和主尺刻度對齊 ↓', RED, bold=True)
ch.rep(3, D.save('07-vernier', '讀游標卡尺：游標的 0 落在主尺 12 的右邊一點，整數是 12；游標上第 7 條線剛好和主尺的某一條線對齊，小數是 7 乘以 0.02 等於 0.14；讀數 12.14 毫米') +
       '\n\n- 小數部分 ＝ 7 × 0.02 ＝ 0.14 mm\n- 讀數 ＝ 12 ＋ 0.14 ＝ 12.14 mm\n\n' + LAB('vernier'))
ch.rep(4, flowloop('07-workflow', ['1 量測', '2 加公差', '3 建模', '4 列印', '5 再量一次'], (4, 1), '6 修正數字，再來一輪', '設計流程：量測真的零件、加公差決定配合、在 Fusion 建模、列印、再量一次，然後修正數字重來',
                   sub=['真的零件', '決定配合', 'Fusion', 'Bambu', '對不對']))
ch.save()
