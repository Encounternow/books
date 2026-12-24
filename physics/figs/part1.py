#!/usr/bin/env python3
"""《動手玩物理》的圖。用法：python3 physics/figs/part1.py [--apply]"""
import sys, pathlib, math
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / 'tools'))
from figlib import *

SKY, WATER, WOOD, SOFT = '#ddf4ff', '#b6e3ff', '#e8d3a2', '#fff8c5'

# ---------------------------------------------------------------- 第 1 章
ch = Chapter('physics', '01-測量與單位')
D = Dia(500, 190, 14)
for y, title, xs, c in ((60, '隨機誤差：散在真實值兩邊，平均後接近真實值', [150, 190, 235, 290, 345, 375], BLUE), (140, '系統誤差：全部偏同一邊，平均了也沒用', [330, 342, 354, 366, 378], RED)):
    D.text(20, y - 22, title, anchor='start').line([(30, y), (470, y)], GREY, 2)
    for x in xs:
        D.dot(x, y, c, 6)
D.line([(260, 20), (260, 165)], GREEN, 2, dash='5 4').text(260, 182, '真實值', GREEN, bold=True)
ch.rep(1, D.save('01-error', '隨機誤差的測量值散在真實值兩邊；系統誤差的測量值全部擠在真實值的同一邊') + '\n\n' + LAB('error'))
ch.save()

# ---------------------------------------------------------------- 第 2 章
ch = Chapter('physics', '02-運動')
D = Dia(520, 100, 14)
D.line([(20, 50), (505, 50)], INK, 2, arrow='end').text(505, 86, '位置（m）', GREY, 12, 'end')
for i, v in enumerate(range(-2, 6)):
    x = 40 + i * 58
    D.line([(x, 44), (x, 56)], INK, 2).text(x, 74, f'{v:+d}' if v else '0', GREY, 13)
for v, name, c in ((-2, '電視', INK), (0, '門（參考點）', RED), (2, '桌子', INK), (4, '沙發', INK)):
    x = 40 + (v + 2) * 58
    D.dot(x, 50, c, 6).text(x, 30, name, c, bold=(v == 0))
ch.rep(1, D.save('02-position', '用數線表示位置：門是參考點 0，電視在 −2 公尺，桌子在 +2 公尺，沙發在 +4 公尺'))
p = Plot([('位置 d（m）', (0, 9), [(0, '0'), (2, '2'), (4, '4'), (6, '6'), (8, '8')])], xr=(0, 4.4), ph=170, w=420, xl='時間 t（s）', xt=[(0, '0'), (1, '1'), (2, '2'), (3, '3'), (4, '4')])
p.curve(0, [(0, 0), (4, 8)]).dots(0, [(t, 2 * t) for t in range(5)])
ch.rep(2, p.save('02-dt-line', '等速運動的位置－時間圖：每秒多走 2 公尺，點連起來是一條直線'))
p = Plot([('d-t 圖：位置 d（m），越來越陡的曲線', (0, 17), [(0, '0'), (4, '4'), (9, '9'), (16, '16')]), ('v-t 圖：速度 v（m/s），斜直線', (0, 9), [(0, '0'), (2, '2'), (4, '4'), (6, '6'), (8, '8')])],
         xr=(0, 4.4), ph=120, w=420, xl='t（s）', xt=[(0, '0'), (1, '1'), (2, '2'), (3, '3'), (4, '4')])
p.fn(0, lambda t: t * t, BLUE, 0, 4).dots(0, [(t, t * t) for t in range(5)]).curve(1, [(0, 0), (4, 8)], RED).dots(1, [(t, 2 * t) for t in range(5)], RED)
ch.rep(3, p.save('02-accel', '等加速運動：位置－時間圖是越來越陡的曲線，速度－時間圖是一條斜直線') + '\n\n' + LAB('motion'))
ch.save()

# ---------------------------------------------------------------- 第 3 章
ch = Chapter('physics', '03-力與牛頓定律')
D = Dia(520, 110, 14)
for x0, name, dirn, L in ((20, '往右推 5 N', 1, 50), (195, '往左推 5 N', -1, 50), (360, '往右推 10 N', 1, 100)):
    bx = x0 + (60 if dirn < 0 else 0)
    D.text(x0 + 60, 20, name).box(bx, 44, 50, 44, '箱', fill=WOOD)
    D.arrow(bx + 50, 66, bx + 50 + L, 66, RED, 4) if dirn > 0 else D.arrow(bx, 66, bx - L, 66, RED, 4)
ch.rep(1, D.save('03-force', '力有大小和方向：往右 5 牛頓、往左 5 牛頓、往右 10 牛頓，箭頭越長力越大'))
D = Dia(520, 100, 14)
D.box(120, 34, 50, 44, '箱', fill=WOOD).arrow(120, 56, 60, 56, BLUE, 4, '3 N', dy=-12).arrow(170, 56, 270, 56, RED, 4, '5 N', dy=-12)
D.text(300, 60, '＝', fs=22).box(350, 34, 50, 44, '箱', fill=WOOD).arrow(400, 56, 440, 56, GREEN, 4).text(450, 61, '合力 2 N', GREEN, anchor='start')
ch.rep(2, D.save('03-net', '往左 3 牛頓加往右 5 牛頓，等於只有一個往右 2 牛頓的力') + '\n\n等於只有一個往右 2 N 的力。\n\n' + LAB('fma'))
D = Dia(520, 130, 14)
D.box(330, 14, 30, 100, '牆', fill='#d0d7de').circle(150, 50, 16, fill=SOFT).line([(150, 66), (150, 110)], INK, 3).line([(150, 80), (190, 70)], INK, 3)
D.arrow(200, 50, 326, 50, RED, 4, '你推牆 F', dy=-10).arrow(326, 96, 200, 96, BLUE, 4, '牆推你 F', dy=22)
D.text(372, 54, '← 作用在牆上', RED, 13, 'start').text(372, 100, '← 作用在你身上', BLUE, 13, 'start')
ch.rep(3, D.save('03-reaction', '作用與反作用：你推牆的力作用在牆上，牆推你的力作用在你身上，兩個力一樣大、方向相反') + '\n\n兩個力一樣大、方向相反，但一個在牆上、一個在你身上。')
ch.save()

# ---------------------------------------------------------------- 第 4 章
ch = Chapter('physics', '04-重力摩擦與壓力')
D = Dia(520, 190, 14)
D.line([(20, 120), (500, 120)], INK, 3).box(210, 60, 110, 60, '紙箱', fill=WOOD)
D.arrow(120, 90, 206, 90, RED, 4, '推力 F', dy=-10).arrow(410, 108, 324, 108, BLUE, 4, '摩擦力 f', dx=10, dy=-10)
D.text(410, 96, '（方向永遠跟滑動方向相反）', BLUE, 12, 'start') if False else None
D.arrow(265, 122, 265, 176, INK, 3, '重量 W', dx=40, dy=6).arrow(265, 58, 265, 10, GREEN, 3, '正向力 N', dx=46, dy=6)
D.raw('')
ch.rep(1, D.save('04-friction', '紙箱受到四個力：往右的推力、往左的摩擦力、往下的重量、地板往上托的正向力') +
       '\n\n摩擦力 f 的方向永遠跟滑動方向相反。正向力 N 是地板把紙箱托住的力，平地上 N ＝ W。\n\n' + LAB('pressure'))
ch.save()

# ---------------------------------------------------------------- 第 5 章
ch = Chapter('physics', '05-浮力與流體')
D = Dia(460, 220, 14)
D.box(40, 20, 380, 180, fill=WATER, c='#54aeff', r=4).box(170, 80, 120, 60, '物體', fill=WOOD)
for x in (195, 230, 265):
    D.arrow(x, 40, x, 76, BLUE, 2).arrow(x, 196, x, 144, RED, 4)
D.text(300, 60, '上面的水壓（小）', BLUE, 13, 'start').text(300, 178, '下面的水壓（大）', RED, 13, 'start')
D.arrow(120, 110, 166, 110, GREY, 2).arrow(340, 110, 294, 110, GREY, 2).text(52, 114, '兩側互相抵消', GREY, 12, 'start')
ch.rep(1, D.save('05-buoyancy', '浮力的來源：物體下面的水壓比上面的大，兩側的壓力互相抵消，合起來是往上的力') + '\n\n上下的壓力差合起來，就是往上的浮力。\n\n' + LAB('buoy'))
ch.save()

# ---------------------------------------------------------------- 第 6 章
ch = Chapter('physics', '06-功能量與功率')
D = Dia(520, 220, 14)
D.path('M30 30 C120 30 150 190 250 190 S330 70 380 70 S450 190 500 190', INK, 4)
D.dot(30, 30, RED, 9).dot(250, 190, BLUE, 9).dot(380, 70, ORANGE, 9)
D.text(46, 26, '起點（最高）：位能最大', RED, 13, 'start').text(250, 212, '谷底：動能最大、位能最小', BLUE, 13).text(380, 54, '小山頂：位能又變多、動能變少', ORANGE, 13)
D.text(130, 130, '位能 → 動能', GREY, 13, 'start')
ch.rep(1, D.save('06-coaster', '雲霄飛車：起點最高，位能最大；衝到谷底時動能最大；爬上小山頂時動能又換回位能') + '\n\n' + LAB('energy'))
p = Plot([('平均滑行距離 d（cm）', (0, 22), [(0, '0'), (5, '5'), (10, '10'), (15, '15'), (20, '20')])], xr=(0, 22), ph=150, w=420, xl='', xt=[(5, '5'), (10, '10'), (15, '15'), (20, '20')])
p.dots(0, [(5, 5), (10, 10), (15, 15), (20, 20)]).curve(0, [(0, 0), (21, 21)], GREY, 1.5, '5 4')
ch.rep(2, p.save('06-scatter', '示意資料的散佈圖：橫軸每增加 5，縱軸的平均滑行距離也增加 5 公分，四個點排成一條直線'))
ch.save()

# ---------------------------------------------------------------- 第 7 章
ch = Chapter('physics', '07-簡單機械')
D = Dia(520, 170, 14)
D.line([(40, 80), (480, 80)], '#7a4a21', 8).path('M340 86L320 124H360z', INK, 2, GREY).text(340, 142, '支點', bold=True)
D.arrow(60, 24, 60, 72, RED, 4, '施力 F₁', dx=44).arrow(460, 24, 460, 72, BLUE, 4, '抗力 F₂（重物往下壓）', dx=-88)
D.line([(60, 104), (336, 104)], RED, 1.5, arrow='both').text(198, 122, 'd₁（施力臂）', RED, 13).line([(344, 104), (460, 104)], BLUE, 1.5, arrow='both').text(420, 122, 'd₂（抗力臂）', BLUE, 13)
ch.rep(1, D.save('07-lever', '槓桿：施力 F₁ 壓在長的那一邊，離支點 d₁；重物的抗力 F₂ 在短的那一邊，離支點 d₂') + '\n\n' + LAB('lever'))
D = Dia(520, 260, 14)
for x0, name in ((40, '定滑輪'), (290, '動滑輪')):
    D.text(x0 + 90, 20, name, bold=True).line([(x0, 34), (x0 + 180, 34)], INK, 4)
D.line([(130, 34), (130, 70)], GREY, 2).circle(130, 90, 20, fill='#d0d7de').line([(110, 90), (110, 190)], '#7a4a21', 2.5).line([(150, 90), (150, 170)], '#7a4a21', 2.5)
D.box(92, 190, 36, 30, 'W', fill=WOOD).arrow(150, 120, 150, 176, RED, 3, '手拉 F ＝ W', dx=50)
D.text(130, 246, '只改變方向，MA ＝ 1', GREY, 13)
D.line([(350, 34), (350, 150)], '#7a4a21', 2.5).circle(370, 150, 20, fill='#d0d7de').line([(390, 150), (390, 60)], '#7a4a21', 2.5).arrow(390, 110, 390, 56, RED, 3, '往上拉 F', dx=40)
D.line([(370, 170), (370, 186)], GREY, 2).box(352, 186, 36, 30, 'W', fill=WOOD).text(342, 100, '固定端', GREY, 12, 'end')
D.text(380, 246, '兩段繩子一起托，F ＝ W ÷ 2，MA ＝ 2', GREY, 13)
ch.rep(2, D.save('07-pulley', '定滑輪固定在天花板，只改變拉力的方向；動滑輪跟著重物一起動，兩段繩子分擔重量，只要出一半的力'))
ch.save()

# ---------------------------------------------------------------- 第 8 章
ch = Chapter('physics', '08-熱與溫度')
D = Dia(520, 200, 13)
for i, (name, sub) in enumerate((('傳導', '靠「接觸」傳'), ('對流', '靠「流體流動」傳'), ('輻射', '靠「光（電磁波）」傳'))):
    D.text(87 + i * 173, 22, name, fs=16, bold=True).text(87 + i * 173, 190, sub, GREY)
D.box(30, 90, 120, 16, r=3, fill='#f0883e').path('M40 150q10 -30 20 0q10 -30 20 0', RED, 2, '#ffb1a8').text(60, 170, '火', RED).arrow(70, 78, 140, 78, RED, 2, '熱沿著金屬走', dy=-10).text(150, 126, '手', anchor='end')
D.box(203, 60, 110, 90, r=6, fill=WATER, c='#54aeff').arrow(235, 136, 235, 76, RED, 3).arrow(281, 76, 281, 136, BLUE, 3).text(226, 168, '熱水上升', RED, 12).text(292, 168, '冷水下沉', BLUE, 12)
D.circle(385, 100, 24, fill='#f2cc60', c=ORANGE).circle(485, 100, 12, fill='#54aeff', c=BLUE).text(385, 146, '太陽').text(485, 146, '地球')
D.path('M412 100q8 -12 16 0t16 0t16 0t10 0', ORANGE, 2).text(440, 78, '不需要介質', GREY, 12)
ch.rep(1, D.save('08-transfer', '熱傳播的三條路：傳導是熱沿著鍋子的金屬傳到手；對流是熱水上升、冷水下沉；輻射是太陽的光穿過太空傳到地球') + '\n\n' + LAB('mixing'))
ch.save()

# ---------------------------------------------------------------- 第 9 章
ch = Chapter('physics', '09-波與聲音')
D = Dia(520, 240, 14)
D.text(20, 22, '橫波：質點上下動，波往右跑（繩波、水波）', anchor='start', bold=True)
D.line([(30 + i * 4, 70 - 28 * math.sin(i * 4 / 22)) for i in range(100)], BLUE, 3).arrow(440, 70, 500, 70, RED, 3, '波的方向', dy=-10, dx=-4).line([(64, 50), (64, 90)], GREY, 1.5, arrow='both')
D.text(20, 142, '縱波：質點前後動，波也往右跑（聲波、彈簧的疏密波）', anchor='start', bold=True)
x = 30.0
k = 0
while x < 430:
    D.line([(x, 160), (x, 200)], BLUE, 2)
    x += 9 - 6 * math.cos(k * 0.55); k += 1
for xx, s in ((36, '密'), (86, '疏'), (140, '密'), (192, '疏'), (244, '密')):
    D.text(xx, 222, s, GREY, 13) if False else None
D.text(34, 222, '密', GREY, 13).text(84, 222, '疏', GREY, 13).arrow(440, 180, 500, 180, RED, 3)
ch.rep(1, D.save('09-two-waves', '橫波的質點上下振動，波往右傳；縱波的質點前後振動，形成一段密、一段疏'))
D = Dia(520, 170, 14)
f = lambda X: 90 - 40 * math.sin((X - 40) / 150 * 2 * math.pi)
D.line([(30, 90), (500, 90)], GREY, 1.5, dash='4 4').line([(40 + i * 3, f(40 + i * 3)) for i in range(150)], BLUE, 3)
D.line([(77.5, 30), (227.5, 30)], RED, 1.5, arrow='both').text(152, 22, '波長 λ', RED, bold=True).line([(77.5, 34), (77.5, 50)], RED, 1, dash='3 3').line([(227.5, 34), (227.5, 50)], RED, 1, dash='3 3')
D.line([(377.5, 88), (377.5, 52)], GREEN, 1.5, arrow='both').text(388, 76, '振幅 A', GREEN, anchor='start', bold=True)
ch.rep(2, D.save('09-wave', '波長是相鄰兩個波峰之間的距離，振幅是波峰離中間平衡位置的高度') + '\n\n' + LAB('wave'))
ch.save()

# ---------------------------------------------------------------- 第 10 章
ch = Chapter('physics', '10-光')
D = Dia(520, 220, 14)
D.line([(260, 20), (260, 96)], INK, 5).line([(260, 106), (260, 190)], INK, 5).text(260, 14, '遮光板（中間一個小孔）', GREY, 13)
D.line([(60, 40), (60, 160)], GREEN, 5).text(52, 44, 'A', anchor='end', bold=True).text(52, 164, 'B', anchor='end', bold=True).text(60, 180, '樹', GREEN)
D.line([(60, 40), (460, 162)], ORANGE, 1.8).line([(60, 160), (460, 40)], BLUE, 1.8).line([(460, 40), (460, 162)], GREEN, 5)
D.text(470, 166, "A'", anchor='start', bold=True).text(470, 44, "B'", anchor='start', bold=True).text(460, 184, '倒立的像', GREEN)
D.line([(62, 204), (258, 204)], GREY, 1.5, arrow='both').text(160, 218, '物距', GREY, 13).line([(262, 204), (458, 204)], GREY, 1.5, arrow='both').text(360, 218, '像距', GREY, 13)
ch.rep(1, D.save('10-pinhole', '針孔成像：樹頂 A 的光穿過小孔後落在下面，樹根 B 的光落在上面，所以像是上下顛倒的'))
D = Dia(460, 190, 14)
D.line([(40, 160), (420, 160)], INK, 5).line([(230, 20), (230, 160)], GREY, 1.5, dash='5 4').text(236, 30, '法線', GREY, 13, 'start')
D.arrow(100, 40, 228, 158, ORANGE, 3, '入射光', dx=-44).arrow(232, 158, 360, 40, RED, 3, '反射光', dx=44)
D.path('M230 110A50 50 0 0 0 196 124', ORANGE, 1.5).path('M230 110A50 50 0 0 1 264 124', RED, 1.5).text(210, 104, 'i', ORANGE, bold=True).text(250, 104, 'r', RED, bold=True).text(230, 182, '鏡面', GREY, 13)
ch.rep(2, D.save('10-reflection', '反射：入射光和反射光分別在法線的兩邊，入射角 i 等於反射角 r') + '\n\ni ＝ r。')
D = Dia(460, 230, 14)
D.box(40, 115, 380, 100, fill=WATER, c=WATER, r=0).line([(40, 115), (420, 115)], '#54aeff', 3).line([(230, 15), (230, 215)], GREY, 1.5, dash='5 4')
D.text(60, 40, '空氣', GREY, anchor='start').text(60, 200, '水', BLUE, anchor='start').text(236, 28, '法線', GREY, 13, 'start')
D.arrow(120, 30, 228, 113, ORANGE, 3, '入射光', dx=-44).arrow(231, 117, 290, 210, RED, 3, '折射光往法線靠近', dx=84)
ch.rep(3, D.save('10-refraction', '折射：光從空氣斜斜射進水裡，在水面轉彎，折射光比入射光更靠近法線') + '\n\n' + LAB('refract'))
D = Dia(520, 200, 14)
D.path('M250 30Q290 100 250 170Q210 100 250 30z', BLUE, 2.5, SKY).text(250, 196, '凸透鏡', BLUE, 13)
for y in (50, 75, 100, 125, 150):
    D.line([(40, y), (250, y)], ORANGE, 2, arrow=None).line([(250, y), (420, 100)], ORANGE, 2)
    D.path(f'M140 {y}l-8 -4v8z', ORANGE, 1, ORANGE)
D.dot(420, 100, RED, 6).text(428, 96, '焦點 F', RED, anchor='start', bold=True).line([(252, 170), (418, 170)], GREY, 1.5, arrow='both').text(336, 188, '焦距 f', GREY, 13)
D.text(40, 16, '平行光（來自很遠的太陽或窗外景物）', GREY, 13, 'start')
ch.rep(4, D.save('10-lens', '凸透鏡把平行射進來的光線折向同一點，那一點叫焦點；透鏡到焦點的距離是焦距'))
ch.save()

# ---------------------------------------------------------------- 第 11 章
ch = Chapter('physics', '11-電與磁')
D = Dia(460, 240, 14)
D.box(170, 100, 60, 40, 'N', fill='#ffb1a8', c=RED, r=0, bold=True).box(230, 100, 60, 40, 'S', fill=WATER, c=BLUE, r=0, bold=True)
for k, (ry, rx) in enumerate(((46, 96), (78, 150), (106, 196))):
    for sgn in (1, -1):
        D.path(f'M176 {120 - sgn*20}C{176 - rx*0.8} {120 - sgn*ry*1.2} {284 + rx*0.8} {120 - sgn*ry*1.2} 284 {120 - sgn*20}', GREY, 1.6)
        D.path(f'M230 {120 - sgn*(20 + ry*0.905)}l-9 -5v10z', GREY, 1, GREY)
D.text(230, 232, '磁力線：從 N 出發，繞到外面，回到 S', GREY, 13)
ch.rep(1, D.save('11-field', '條形磁鐵的磁力線：從 N 極出發，在磁鐵外面繞一圈，回到 S 極') + '\n\n' + LAB('emag'))
ch.save()

# ---------------------------------------------------------------- 第 12 章
ch = Chapter('physics', '12-地球與天文')
D = Dia(520, 330, 13)
D.raw(f'<ellipse cx="260" cy="150" rx="190" ry="100" fill="none" stroke="{GREY}" stroke-width="1.5" stroke-dasharray="5 5"/>').circle(260, 150, 26, fill='#f2cc60', c=ORANGE).text(260, 155, '太陽', bold=True)
for x, y, name, note_ in ((450, 150, '夏至（6 月）', '北極朝太陽'), (70, 150, '冬至（12 月）', '北極朝外'), (260, 50, '春分（3 月）', ''), (260, 250, '秋分（9 月）', '')):
    D.circle(x, y, 14, fill='#54aeff', c=BLUE).line([(x - 9, y + 20), (x + 9, y - 20)], RED, 2)
    D.text(x, y - 28 if y <= 150 else y + 40, name, bold=True)
    if note_:
        D.text(x, y + 44, note_, GREY, 12)
D.text(260, 322, '紅線是地軸：一整年都斜向同一個方向（圖中往右上）', RED, 13)
ch.rep(1, D.save('12-seasons', '地球繞太陽公轉一圈：地軸一整年都斜向同一個方向，六月夏至時北極那一端朝向太陽，十二月冬至時朝外') + '\n\n' + LAB('season'))
D = Dia(520, 250, 13)
D.circle(260, 330, 220, fill=SKY, c=BLUE).text(260, 232, '地球', BLUE, 15, bold=True).path('M250 112L260 84L270 112z', INK, 2, GREY).dot(260, 82, RED, 6).text(260, 70, '山頂', GREY, 12)
D.path('M260 82Q300 86 318 118', GREEN, 2).path('M260 82Q360 84 404 164', ORANGE, 2).path('M260 82C400 70 500 180 508 240', RED, 2.5)
D.text(300, 138, '慢：掉到附近', GREEN, 12, 'end').text(386, 186, '快一點：掉遠一點', ORANGE, 12, 'end').text(498, 44, '夠快：永遠在掉，但一直錯過地面 ＝ 繞軌道', RED, 12, 'end')
ch.rep(2, D.save('12-cannon', '從山頂水平丟石頭：丟得慢就掉在附近，快一點掉得遠一點，夠快的話地面一直往下彎、石頭永遠掉不到地上，就變成繞著地球轉'))
D = Dia(520, 300, 13)
stars = [(40, 250), (95, 262), (150, 252), (200, 232), (262, 250), (282, 196), (216, 180)]
D.line(stars[:4], GREY, 1.5).line([stars[3], stars[4], stars[5], stars[6], stars[3]], GREY, 1.5)
ux, uy = stars[5][0] - stars[4][0], stars[5][1] - stars[4][1]
px, py = stars[5][0] + ux * 3.2, stars[5][1] + uy * 3.2
D.line([stars[5], (px, py + 10)], RED, 1.8, dash='6 5')
for x, y in stars:
    D.text(x, y + 7, '★', YEL, 20)
D.text(px, py + 8, '★', RED, 26).text(px + 18, py + 4, '北極星', RED, 15, 'start', True)
D.text(95, 290, '勺柄', GREY).text(250, 290, '勺口', GREY).text(326, 130, '把勺口兩顆星的連線', RED, 12, 'start').text(326, 146, '往外延伸 5 倍', RED, 12, 'start')
ch.rep(3, D.save('12-polaris', '用北斗七星找北極星：把勺口最外面兩顆星連成一條線，往勺口開的方向延伸大約五倍的距離，就是北極星'))
ch.save()

# ---------------------------------------------------------------- 第 13 章
ch = Chapter('physics', '13-專題')
D = Dia(520, 120, 15)
for i, s in enumerate(['問題', '假設', '設計', '測量', '分析', '報告']):
    D.box(10 + i * 86, 20, 68, 40, s, fill=SOFT, bold=True)
    if i < 5:
        D.line([(78 + i * 86, 40), (94 + i * 86, 40)], INK, 2, arrow='end')
D.line([(388, 60), (388, 92), (130, 92), (130, 62)], RED, 2, arrow='end').text(259, 110, '結果和假設不合就回頭改', RED, 14)
ch.rep(1, D.save('13-flow', '做專題的流程：問題、假設、設計、測量、分析、報告；結果和假設不合就回到假設重新改'))
D = Dia(460, 170, 13)
D.line([(60, 130), (330, 130)], '#7a4a21', 7).line([(60, 124), (330, 60)], '#7a4a21', 7).box(60, 100, 40, 26, r=3, fill=WOOD)
D.path('M316 52a22 14 0 0 0 44 -6', INK, 3).text(350, 30, '湯匙', bold=True)
D.text(340, 134, '← 發射臂（下）', GREY, anchor='start').text(340, 86, '← 發射臂（上）', GREY, anchor='start').text(80, 92, '支點塊（7 根疊）', GREY)
ch.rep(2, D.save('13-catapult', '冰棒棍投石機：兩根冰棒棍在一端綁住，中間夾一疊七根冰棒棍當支點，上面那根的末端貼一支湯匙'))
ch.sub('材料清單、裝置圖（ASCII 或手繪拍照）、步驟。', '材料清單、裝置圖（手繪拍照）、步驟。')
ch.save()

# ---------------------------------------------------------------- 附錄 B
ch = Chapter('physics', 'appendix-B')
D = Dia(360, 250, 13)
D.box(20, 10, 320, 230, r=14, fill='#f6f8fa').text(36, 38, '←  Acceleration (without g)', anchor='start', bold=True).text(326, 38, '▶  ⋮', anchor='end')
for i, s in enumerate(['Graph', 'Simple', 'Multi', 'Raw Data']):
    D.text(62 + i * 78, 70, s, ORANGE if i == 0 else GREY, 13, bold=(i == 0))
D.line([(30, 80), (330, 80)], '#d0d7de', 1.5).line([(40, 180), (320, 180)], GREY, 1.5).text(40, 104, 'a (m/s²)', GREY, 12, 'start').text(320, 196, 't (s)', GREY, 12, 'end')
D.line([(40 + i * 4, 150 - (26 * math.exp(-((i % 35) - 8) ** 2 / 18.0))) for i in range(70)], ORANGE, 2.5)
D.text(180, 226, 'x: 0.12　　y: −0.05　　z: 9.81', GREY, 12)
ch.rep(1, D.save('b-phyphox', 'Phyphox 實驗畫面的樣子：最上面是實驗名稱和開始鍵，下面一排分頁 Graph、Simple、Multi、Raw Data，中間是隨時間變化的曲線，最下面是三個方向的讀數'))
ch.save()
