#!/usr/bin/env python3
"""《會自己做決定的機器》的圖。用法：python3 robot/figs/part1.py"""
import sys, pathlib, math, random
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / 'tools'))
from figlib import *

setbook('robot')
SOFT, SKY, PINK, MINT, LILAC, GREYF = '#fff8c5', '#ddf4ff', '#ffd8d3', '#dafbe1', '#ecdcff', '#f6f8fa'


def sim(Kp, Ki=0, Kd=0, vL=0, g0=60, T=12, dt=0.01, tau=0.3, umax=60, cdt=0.05, delay=0.2):
    """跟車模型：和 theme/lab.js 的 pid 元件用同一組數字"""
    g, v, I, ep, u, t, nxt, out = g0, 0.0, 0.0, None, 0.0, 0.0, 0.0, []
    hist = [g0] * int(delay / dt + 1)
    while t < T:
        hist.append(g); gm = hist[-int(delay / dt) - 1]
        if t >= nxt - 1e-9:
            e = gm - 30; I = max(-40, min(40, I + e * cdt)); d = 0 if ep is None else (e - ep) / cdt; ep = e
            u = max(-umax, min(umax, Kp * e + Ki * I + Kd * d)); nxt += cdt
        v += (u - v) / tau * dt; g += (vL - v) * dt; t += dt; out.append((t, g))
    return out[::5]


def car(D, x, y, w=70, h=44, c=SKY, label=''):
    """從上面看的小車：車身加左右兩個輪子（車頭朝右）"""
    D.box(x - w / 2, y - h / 2, w, h, label, fill=c, r=6, fs=12)
    D.box(x - 14, y - h / 2 - 9, 28, 9, r=3, fill='#57606a', sw=0).box(x - 14, y + h / 2, 28, 9, r=3, fill='#57606a', sw=0)
    D.path(f'M{x + w/2} {y - 8}l10 8l-10 8z', INK, 1.5, '#fff')


# ---------------------------------------------------------------- 第 1 章
D = Dia(500, 250, 14)
D.box(190, 10, 120, 46, '感測\n（看、量）', fill=SKY, bold=True).box(350, 100, 130, 46, '判斷\n（算、決定）', fill=SOFT, bold=True).box(190, 190, 120, 46, '動作\n（馬達）', fill=MINT, bold=True).box(20, 100, 130, 46, '外面的世界', fill=GREYF)
D.path('M312 33Q410 36 414 96', INK, 2.2).path('M414 148Q410 208 314 213', INK, 2.2).path('M188 213Q90 208 86 150', INK, 2.2).path('M86 98Q90 38 186 33', INK, 2.2)
for x, y, a in ((414, 96, 90), (314, 213, 180), (86, 150, 270), (186, 33, 0)):
    D.raw(f'<path d="M0 0L-11 -5.5L-11 5.5z" fill="{INK}" transform="translate({x},{y}) rotate({a})"/>')
D.text(250, 128, '一秒鐘繞很多圈', GREY, 12)
D.save('01-loop', '感測、判斷、動作的循環')
D = Dia(540, 230, 13)
D.text(10, 20, '開迴路：做了就算，不回頭看', anchor='start', bold=True, fs=14)
for i, (t, c) in enumerate((('指令\n「走 2 秒」', SOFT), ('馬達', MINT), ('車子\n走了多遠？不知道', GREYF))):
    D.box(10 + i * 180, 34, 150, 50, t, fill=c)
    if i < 2:
        D.line([(162 + i * 180, 59), (188 + i * 180, 59)], INK, 2.2, arrow='end')
D.text(10, 122, '閉迴路：邊做邊量，差多少補多少', anchor='start', bold=True, fs=14)
for i, (t, c) in enumerate((('目標\n「走 100 cm」', SOFT), ('比較\n還差多少？', PINK), ('馬達', MINT), ('車子', GREYF))):
    D.box(10 + i * 134, 136, 106, 50, t, fill=c)
    if i < 3:
        D.line([(118 + i * 134, 161), (142 + i * 134, 161)], INK, 2.2, arrow='end')
D.line([(465, 186), (465, 212), (197, 212), (197, 189)], RED, 2.2, arrow='end').text(331, 228, '感測器量到的實際距離（回授）', RED, 12)
D.save('01-open-closed', '開迴路和閉迴路')

# ---------------------------------------------------------------- 第 2 章
D = Dia(570, 270, 13)
def hb(x0, title, closed, col, note):
    D.text(x0 + 120, 18, title, bold=True, fs=14)
    D.line([(x0 + 30, 40), (x0 + 210, 40)], RED, 2.5).text(x0 + 120, 34, '電池 ＋', RED, 11).line([(x0 + 30, 220), (x0 + 210, 220)], INK, 2.5).text(x0 + 120, 238, '電池 −', fs=11)
    pos = {'S1': (x0 + 30, 85), 'S2': (x0 + 210, 85), 'S3': (x0 + 30, 175), 'S4': (x0 + 210, 175)}
    for k, (x, y) in pos.items():
        on = k in closed
        D.line([(x, y - 45), (x, y - 16)], INK, 2).line([(x, y + 16), (x, y + 45)], INK, 2)
        if on:
            D.line([(x, y - 16), (x, y + 16)], col, 5)
        else:
            D.line([(x, y + 16), (x + 16, y - 12)], GREY, 2.5)
        D.text(x + (-12 if x < x0 + 100 else 12), y + 5, k + (' 通' if on else ''), col if on else GREY, 12, 'end' if x < x0 + 100 else 'start', on)
    D.line([(x0 + 30, 130), (x0 + 92, 130)], INK, 2).line([(x0 + 148, 130), (x0 + 210, 130)], INK, 2).circle(x0 + 120, 130, 28, fill=SOFT).text(x0 + 120, 135, 'M', fs=18, bold=True)
    D.text(x0 + 120, 262, note, col, 12, bold=True)
    return pos
hb(10, '正轉：S1 和 S4 通', ('S1', 'S4'), GREEN, '電流從左往右流過馬達')
D.line([(64, 118), (176, 118)], GREEN, 2.5, arrow='end')
hb(304, '反轉：S2 和 S3 通', ('S2', 'S3'), BLUE, '電流從右往左流過馬達')
D.line([(470, 118), (358, 118)], BLUE, 2.5, arrow='end')
D.save('02-hbridge', 'H 橋的正轉和反轉')

D = Dia(540, 300, 12)
D.box(10, 110, 100, 70, '6 顆 AA\n電池盒\n（有開關）', fill=SOFT).box(190, 60, 150, 170, r=10, fill=PINK).text(265, 82, 'L298N 驅動板', bold=True, fs=13)
D.box(420, 30, 110, 50, '左馬達', fill=MINT, bold=True).box(420, 210, 110, 50, '右馬達', fill=MINT, bold=True).box(190, 250, 150, 44, 'Arduino UNO', fill=SKY, bold=True, fs=13)
D.line([(110, 130), (188, 130)], RED, 2.5).text(150, 124, '＋ → 12V', RED, 11).line([(110, 162), (188, 162)], INK, 2.5).text(150, 178, '− → GND', fs=11)
D.line([(340, 100), (380, 100), (380, 55), (418, 55)], ORANGE, 2.5).text(350, 94, 'OUT1 OUT2', ORANGE, 10, 'start').line([(340, 200), (380, 200), (380, 235), (418, 235)], ORANGE, 2.5).text(350, 216, 'OUT3 OUT4', ORANGE, 10, 'start')
D.line([(230, 230), (230, 248)], BLUE, 2.5).line([(265, 230), (265, 248)], BLUE, 2.5).line([(300, 230), (300, 248)], INK, 2.5)
D.text(182, 244, '六條控制線 ＋ GND →', BLUE, 11, 'end')
D.line([(60, 180), (60, 272), (188, 272)], RED, 2, '6 4').text(64, 288, '＋ 也接到 UNO 的 VIN', RED, 11, 'start')
D.text(265, 120, '12V　GND　5V', fs=11).text(265, 146, '5V 的跳線帽留著', GREY, 11).text(265, 164, 'ENA、ENB 的拔掉', GREY, 11).text(265, 200, 'ENA IN1 IN2 IN3 IN4 ENB', fs=10)
D.save('02-wiring', 'L298N 的接線')

D = Dia(520, 230, 13)
for i, (duty, lab) in enumerate(((0.25, '25%：慢'), (0.5, '50%：中'), (0.9, '90%：快'))):
    y0 = 20 + i * 70
    D.text(10, y0 + 28, lab, anchor='start', bold=True)
    pts = []; x = 110
    for k in range(5):
        pts += [(x, y0 + 40), (x, y0 + 6), (x + 72 * duty, y0 + 6), (x + 72 * duty, y0 + 40), (x + 72, y0 + 40)]
        x += 72
    D.line(pts, BLUE, 2.5).line([(110, y0 + 40 - 34 * duty), (470, y0 + 40 - 34 * duty)], RED, 1.8, '6 4').text(476, y0 + 44 - 34 * duty, '平均', RED, 11, 'start')
D.text(290, 224, '開關切換得很快（每秒幾百到上千次），馬達只感覺到平均', GREY, 12)
D.save('02-pwm', 'PWM 的三種佔空比')

# ---------------------------------------------------------------- 第 3 章
D = Dia(540, 210, 13)
for i, (t, a, b, note) in enumerate((('直走', 40, 40, '左右一樣快'), ('往左彎', 18, 44, '左慢右快'), ('原地左轉', -30, 30, '左退右進'))):
    cx = 90 + i * 180
    D.text(cx, 20, t, bold=True, fs=15)
    D.box(cx - 30, 80, 60, 70, r=8, fill=SKY).box(cx - 42, 96, 12, 38, r=3, fill='#57606a', sw=0).box(cx + 30, 96, 12, 38, r=3, fill='#57606a', sw=0).path(f'M{cx - 10} 80l10 -12l10 12z', INK, 1.5, '#fff')
    for x, v, c in ((cx - 54, a, BLUE), (cx + 54, b, RED)):
        if v:
            D.line([(x, 115 + v / 2), (x, 115 - v / 2)], c, 3.5, arrow='end')
    D.text(cx - 54, 170, f'左 {a}', BLUE, 12).text(cx + 54, 170, f'右 {b}', RED, 12).text(cx, 196, note, GREY, 12)
D.save('03-diff', '差速驅動的三種走法')
D = Dia(460, 300, 13)
ox, oy = 90, 250
for r, c in ((120, BLUE), (250, RED)):
    D.path(f'M{ox + r} {oy}A{r} {r} 0 0 0 {ox} {oy - r}', c, 2, 'none', '7 5')
D.dot(ox, oy, INK, 5).text(ox - 8, oy + 18, '圓心', anchor='end', fs=12)
D.box(ox + 120 - 6, oy - 24, 12, 44, r=3, fill='#57606a', sw=0).box(ox + 250 - 6, oy - 24, 12, 44, r=3, fill='#57606a', sw=0).box(ox + 132, oy - 34, 106, 64, r=8, fill=SKY).path(f'M{ox + 175} {oy - 34}l10 -12l10 12z', INK, 1.5, '#fff')
D.line([(ox, oy + 30), (ox + 185, oy + 30)], INK, 1.5, arrow='both').text(ox + 92, oy + 46, '轉彎半徑 R（到車子正中間）', fs=12)
D.line([(ox + 120, oy - 66), (ox + 250, oy - 66)], INK, 1.5, arrow='both').text(ox + 185, oy - 74, '輪距 W', fs=12)
D.text(ox + 52, oy - 62, '內側輪', BLUE, 12, bold=True).text(ox + 52, oy - 44, '圈小、走得少', BLUE, 12).text(ox + 150, oy - 150, '外側輪', RED, 12, bold=True).text(ox + 150, oy - 132, '圈大、走得多', RED, 12)
D.save('03-radius', '轉彎時內外輪走的圈不一樣大')

# ---------------------------------------------------------------- 第 4 章
D = Dia(540, 190, 13)
D.box(20, 60, 70, 70, r=8, fill=SKY).circle(74, 80, 11, fill='#fff').circle(74, 110, 11, fill='#fff').text(55, 150, '超音波模組', fs=12).text(74, 84, 'T', fs=11).text(74, 114, 'R', fs=11)
D.box(460, 30, 24, 130, r=3, fill='#d0d7de').text(472, 22, '障礙物', fs=12)
for k in range(4):
    D.path(f'M{130 + k * 70} 60q14 20 0 40', BLUE, 2.2)
D.line([(92, 80), (452, 80)], BLUE, 2, arrow='end').text(272, 52, '① 發出一串聽不見的聲音（40 kHz）', BLUE, 12)
D.line([(452, 110), (92, 110)], RED, 2, arrow='end').text(272, 134, '② 碰到東西彈回來', RED, 12)
D.line([(90, 172), (458, 172)], INK, 1.5, arrow='both').text(272, 166, '距離 ＝ 聲速 × 來回時間 ÷ 2', bold=True)
D.save('04-sonar', '超音波量距離的原理')
random.seed(11)
raw = [50 + random.gauss(0, 1.2) for _ in range(40)]
for k in (9, 24, 25):
    raw[k] = 190 if k != 24 else 12
mean5 = [sum(raw[max(0, i - 4):i + 1]) / len(raw[max(0, i - 4):i + 1]) for i in range(40)]
med5 = [sorted(raw[max(0, i - 4):i + 1])[len(raw[max(0, i - 4):i + 1]) // 2] for i in range(40)]
P = XY((0, 40), (0, 200), 500, 270, xt=[0, 10, 20, 30, 40], yt=[50, 100, 150, 200], xl='第幾次量', yl='距離（cm）', fs=12)
P.curve(list(enumerate(raw)), GREY, 1.2).curve(list(enumerate(mean5)), RED, 2.5).curve(list(enumerate(med5)), GREEN, 3)
for i, v in enumerate(raw):
    P.pt(i, v, '', GREY, r=2.5)
P.lab(11, 186, '突然跳出來的怪數字', GREY, fs=12).lab(27, 96, '平均：被怪數字拖走', RED, fs=12, bold=True).lab(27, 30, '中位數：幾乎不受影響', GREEN, fs=12, bold=True)
P.save('04-filter', '平均和中位數怎麼對付怪數字')

# ---------------------------------------------------------------- 第 5 章
D = Dia(540, 220, 13)
for i, (t, floor, back, val, note) in enumerate((('白色地面', '#ffffff', 4, '讀到的數字小\n（例如 80）', '反射多'), ('黑色的線', '#24292f', 1, '讀到的數字大\n（例如 850）', '反射少'))):
    x0 = 30 + i * 270
    D.text(x0 + 100, 18, t, bold=True, fs=14).box(x0 + 40, 30, 120, 46, '反射式紅外線模組', fill=SKY, fs=11).box(x0, 150, 200, 16, r=0, fill=floor)
    D.line([(x0 + 70, 78), (x0 + 95, 148)], RED, 2.5, arrow='end').text(x0 + 56, 110, '紅外線', RED, 11, 'end')
    for k in range(back):
        D.line([(x0 + 100 + k * 6, 148), (x0 + 124 + k * 3, 80)], RED, 1.8 if back > 1 else 1.2, '' if back > 1 else '3 4', arrow='end')
    D.text(x0 + 150, 114, note, GREY, 11, 'start').text(x0 + 100, 190, val, fs=12)
D.save('05-reflect', '白色和黑色反射的紅外線不一樣多')
D = Dia(540, 200, 13)
for i, (t, off, l, r, act) in enumerate((('在線的正中間', 0, '白', '白', '直走'), ('車子偏右了', -22, '黑', '白', '往左修'), ('車子偏左了', 22, '白', '黑', '往右修'))):
    cx = 90 + i * 180
    D.text(cx, 18, t, bold=True)
    D.box(cx - 9 + off, 30, 18, 120, r=0, fill='#24292f', sw=0)
    D.box(cx - 42, 60, 84, 60, r=8, fill='rgba(221,244,255,.8)')
    for sx, v in ((cx - 22, l), (cx + 22, r)):
        D.circle(sx, 72, 8, fill='#d1242f' if v == '黑' else '#fff', sw=2)
    D.text(cx, 168, f'左：{l}　右：{r}', fs=12).text(cx, 188, '→ ' + act, GREEN, 13, bold=True)
D.save('05-two-sensor', '兩顆感測器跨在線的兩邊')

# ---------------------------------------------------------------- 第 6 章
def thermo(band, T=60):
    t, temp, on, out = 0, 22.0, True, []
    while t < T:
        if temp >= 25 + band: on = False
        if temp <= 25 - band: on = True
        temp += (0.35 if on else -0.2) * 0.1; t += 0.1; out.append((t, temp, on))
    return out
P = XY((0, 60), (21, 28), 500, 250, xt=[0, 20, 40, 60], yt=[22, 24, 25, 26, 28], xl='時間（分鐘）', yl='溫度（°C）', fs=12)
o = thermo(1.0)
P.fill(lambda x: 26, 0, 60, '#fff8c5', lambda x: 24).seg((0, 25), (60, 25), GREEN, 1.5, '6 4').curve([(t, v) for t, v, _ in o], RED, 2.5)
P.lab(40, 26.3, '升到 26°C：關掉暖氣', GREY, fs=11).lab(40, 23.4, '降到 24°C：打開暖氣', GREY, fs=11)
P.save('06-hysteresis', '恆溫器在 24 到 26 度之間來回')

# ---------------------------------------------------------------- 第 7、8 章
D = Dia(560, 190, 12)
D.box(10, 40, 76, 44, '目標\n30 cm', fill=SOFT).circle(124, 62, 16, fill='#fff').text(124, 67, '−', fs=18, bold=True).box(176, 40, 86, 44, '× Kp', fill=PINK, fs=15, bold=True).box(300, 40, 76, 44, '馬達', fill=MINT).box(414, 40, 136, 44, '車子和前車的距離', fill=GREYF)
for a, b in ((86, 106), (140, 174), (262, 298), (376, 412)):
    D.line([(a, 62), (b, 62)], INK, 2.2, arrow='end')
D.text(158, 52, '誤差', RED, 11).text(281, 52, '速度', BLUE, 11)
D.line([(482, 84), (482, 140), (124, 140), (124, 81)], RED, 2.2, arrow='end').box(240, 122, 130, 36, '超音波量到的距離', fill=SKY)
D.text(280, 180, '誤差 ＝ 量到的距離 − 目標距離　　速度 ＝ Kp × 誤差', bold=True, fs=13)
D.save('07-block', '比例控制的方塊圖')
P = XY((0, 8), (10, 62), 500, 280, xt=list(range(0, 9, 2)), yt=[20, 30, 40, 50, 60], xl='時間（秒）', yl='和前車的距離（cm）', fs=12)
P.seg((0, 30), (8, 30), GREEN, 1.5, '6 4')
for kp, c, lab, lx, ly in ((0.5, BLUE, 'Kp = 0.5：慢慢靠近', 3.4, 60), (1.5, GREEN, 'Kp = 1.5：快，只衝過頭一點', 3.4, 56.5), (5, RED, 'Kp = 5：來回晃個不停', 3.4, 53)):
    P.curve([(t, g) for t, g in sim(kp, T=8)], c, 2.5).lab(lx, ly, lab, c, fs=12, bold=True)
P.lab(6.3, 31.5, '目標 30 cm', GREEN, fs=11)
P.save('07-kp', '三種 Kp 的反應')
P = XY((0, 10), (0, 32), 500, 260, xt=[], yt=[], xl='時間', yl='誤差', fs=12, grid=False)
ef = lambda t: 26 * math.exp(-t / 3.2) * (1 + 0.25 * math.sin(t * 1.3)) + 3
P.fill(ef, 0, 6, '#ddf4ff').fn(ef, INK, 0, 9.6, sw=2.5).seg((6, 0), (6, ef(6)), RED, 2.5).pt(6, ef(6), '', RED)
sl = (ef(6.01) - ef(5.99)) / 0.02
P.seg((4.2, ef(6) - sl * 1.8), (8.6, ef(6) + sl * 2.6), GREEN, 2.5)
P.lab(6.15, 2.0, 'P：現在差多少', RED, fs=12, bold=True).lab(1.3, 6, 'I：一路累積了多少（面積）', BLUE, fs=12, bold=True).lab(6.6, 12.5, 'D：正在變好還是變壞（斜率）', GREEN, fs=12, bold=True).lab(6, -2.4, '現在', anchor='middle', fs=12)
P.save('08-terms', 'P、I、D 各看什麼')
P = XY((0, 16), (26, 40), 500, 260, xt=list(range(0, 17, 4)), yt=[30, 35, 40], xl='時間（秒）', yl='和前車的距離（cm）', fs=12)
P.seg((0, 30), (16, 30), GREEN, 1.5, '6 4')
P.curve([(t, g) for t, g in sim(1.5, vL=10, g0=30, T=16)], BLUE, 2.5).curve([(t, g) for t, g in sim(1.5, 0.5, vL=10, g0=30, T=16)], RED, 2.5)
P.lab(8, 37.6, '只有 P：一直差 6.7 cm', BLUE, fs=12, bold=True).lab(8, 31.2, 'P ＋ I：慢慢補回 30 cm', RED, fs=12, bold=True)
P.save('08-steady', '前車等速前進時，只有 P 會一直差一截')
flowv('08-tune', 'PID 調參的順序', ['① Ki、Kd 先設 0，只調 Kp', '② Kp 從小往上加，加到開始來回晃', '③ Kp 退回一半左右', '④ 加一點 Kd，讓衝過頭變小', '⑤ 還有差一截才加 Ki，從很小開始'], w=420, bh=36, gap=14, fs=13)

# ---------------------------------------------------------------- 第 9 章
D = Dia(540, 300, 13)
S = {'前進': (120, 80, MINT), '後退': (420, 80, PINK), '轉彎': (420, 230, SOFT), '停止': (120, 230, GREYF)}
for k, (x, y, c) in S.items():
    D.circle(x, y, 44, fill=c).text(x, y + 5, k, fs=16, bold=True)
D.line([(166, 70), (374, 70)], INK, 2.2, arrow='end').text(270, 60, '前面不到 20 cm', fs=12)
D.line([(420, 126), (420, 184)], INK, 2.2, arrow='end').text(430, 158, '退滿 0.5 秒', fs=12, anchor='start')
D.line([(382, 206), (156, 104)], INK, 2.2, arrow='end').text(250, 178, '轉滿 0.4 秒', fs=12)
D.line([(110, 126), (110, 184)], RED, 2.2, arrow='end').text(100, 158, '按下按鈕', RED, 12, 'end')
D.line([(134, 186), (134, 128)], GREEN, 2.2, arrow='end').text(144, 170, '再按一次', GREEN, 12, 'start')
D.line([(44, 284), (86, 259)], INK, 2.2, arrow='end').text(30, 296, '開機', fs=12)
D.save('09-fsm', '避障車的狀態圖')

# ---------------------------------------------------------------- 第 10 章
D = Dia(540, 230, 13)
cx, cy = 110, 110
D.circle(cx, cy, 70, fill='#d0d7de')
for k in range(20):
    a = k * 2 * math.pi / 20
    D.raw(f'<path d="M{cx + 46*math.cos(a - 0.08):.1f} {cy + 46*math.sin(a - 0.08):.1f}L{cx + 64*math.cos(a - 0.08):.1f} {cy + 64*math.sin(a - 0.08):.1f}L{cx + 64*math.cos(a + 0.08):.1f} {cy + 64*math.sin(a + 0.08):.1f}L{cx + 46*math.cos(a + 0.08):.1f} {cy + 46*math.sin(a + 0.08):.1f}z" fill="#fff" stroke="{INK}" stroke-width="1"/>')
D.circle(cx, cy, 8, fill=INK).text(cx, 204, '編碼盤：一圈 20 個縫', fs=12)
D.box(152, 92, 40, 36, 'U 形\n感測器', fill=SKY, fs=10, r=4)
pts = []; x = 250
for k in range(7):
    pts += [(x, 130), (x, 90), (x + 18, 90), (x + 18, 130), (x + 38, 130)]; x += 38
D.line(pts, BLUE, 2.5).line([(194, 110), (244, 110)], INK, 2, arrow='end').text(385, 76, '每經過一個縫，就多一個脈波', BLUE, 12)
D.text(385, 166, '數脈波 → 知道輪子轉了幾圈', bold=True).text(385, 190, '20 個脈波 ＝ 1 圈 ＝ 走了一個輪子周長', GREY, 12)
D.save('10-encoder', '編碼器怎麼數輪子轉了多少')
P = XY((0, 10), (-1, 5), 480, 270, xt=[], yt=[], xl='', yl='', fs=12, grid=True)
tru = [(0, 0), (4, 0), (4, 3), (8, 3), (8, 0)]
est = [(0, 0), (4.05, 0.12), (4.35, 3.2), (8.5, 3.75), (9.1, 0.9)]
P.curve(tru, GREEN, 3).curve(est, RED, 2.5, '7 4')
for (a, b), (c, d) in zip(tru, est):
    P.pt(a, b, '', GREEN).pt(c, d, '', RED, hollow=True)
P.lab(0.2, -0.6, '出發', fs=12).lab(1.0, 0.45, '實際走的路', GREEN, fs=12, bold=True).lab(5.2, 4.3, '里程計「以為」走的路', RED, fs=12, bold=True).lab(8.2, 1.6, '越走差越多', RED, fs=11)
P.save('10-drift', '里程計的誤差會一路累積')

# ---------------------------------------------------------------- 第 11 章
D = Dia(560, 180, 12)
D.box(10, 50, 86, 44, '指令\n「轉到 90°」', fill=SOFT).circle(132, 72, 16, fill='#fff').text(132, 77, '−', fs=18, bold=True).box(180, 50, 84, 44, '小電路板\n（控制器）', fill=PINK).box(300, 50, 70, 44, '小馬達', fill=MINT).box(406, 50, 66, 44, '減速\n齒輪', fill=GREYF).box(496, 50, 56, 44, '擺臂', fill=SKY)
for a, b in ((96, 114), (148, 178), (264, 298), (370, 404), (472, 494)):
    D.line([(a, 72), (b, 72)], INK, 2.2, arrow='end')
D.line([(439, 94), (439, 140), (132, 140), (132, 91)], RED, 2.2, arrow='end').box(230, 122, 120, 36, '電位器量到的角度', fill=SKY)
D.text(280, 174, '伺服馬達的殼子裡，本來就裝了一整個閉迴路', GREY, 12)
D.save('11-servo', '伺服馬達裡面的閉迴路')
D = Dia(460, 300, 13)
bx, by, L1, L2 = 110, 250, 150, 110
a1, a2 = math.radians(60), math.radians(60 - 70)
ex, ey = bx + L1 * math.cos(a1), by - L1 * math.sin(a1)
tx, ty = ex + L2 * math.cos(a2), ey - L2 * math.sin(a2)
D.line([(30, by), (430, by)], INK, 2.5).line([(bx, by), (ex, ey)], BLUE, 9).line([(ex, ey), (tx, ty)], RED, 9).circle(bx, by, 11, fill='#fff').circle(ex, ey, 11, fill='#fff').dot(tx, ty, GREEN, 8)
D.path(f'M{bx + 46} {by}A46 46 0 0 0 {bx + 46*math.cos(a1):.1f} {by - 46*math.sin(a1):.1f}', BLUE, 2).text(bx + 62, by - 22, '肩膀 60°', BLUE, 12, 'start')
D.line([(ex, ey), (ex + 70 * math.cos(a1), ey - 70 * math.sin(a1))], GREY, 1.5, '5 4').text(ex + 66, ey - 32, '手肘彎 70°', RED, 12, 'start')
D.text((bx + ex) / 2 - 16, (by + ey) / 2, '上臂 15 cm', BLUE, 12, 'end').text((ex + tx) / 2 + 6, (ey + ty) / 2 + 26, '前臂 11 cm', RED, 12).text(tx + 12, ty + 4, '手', GREEN, 13, 'start', True)
D.line([(tx, ty), (tx, by)], GREY, 1.2, '3 4').line([(bx, by + 22), (tx, by + 22)], INK, 1.5, arrow='both').text((bx + tx) / 2, by + 40, '伸出去多遠', fs=12)
D.save('11-arm', '兩節手臂：兩個角度決定手的位置')

# ---------------------------------------------------------------- 第 12 章
arch('12-power', '電源怎麼分', [N('6 顆 AA 電池盒（約 9 V）', SOFT, bold=True, e='先過電池盒上的開關'), N('分成兩路', GREYF, br=[('大電流', 'L298N 的 12V → 兩顆馬達', PINK), ('小電流', 'UNO 的 VIN → 板上穩壓成 5 V\n→ 感測器、伺服的訊號', SKY)]), N('所有的 GND 接在一起：電池 −、L298N GND、UNO GND', MINT, bold=True)], w=560, mw=250)
print('figs ok')
