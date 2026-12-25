#!/usr/bin/env python3
"""《動手玩電》第 9–13 章的圖。用法：python3 electric/figs/part3.py [--apply]"""
import sys, pathlib, math
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / 'tools'))
from figlib import *

V5 = [(0, '0V'), (5, '5V')]


def to92(name, pins, alt, w=300):
    """TO-92 之類的三腳零件：平面朝自己，三隻腳往下"""
    D = Dia(w, 190)
    D.path('M80 30H220V95H80z', INK, 2.5, '#30363d').text(150, 68, name, '#fff', 16, bold=True)
    for i, (a, b, c) in enumerate(pins):
        x = 100 + i * 50
        D.line([(x, 95), (x, 128)], GREY, 4).text(x, 146, a, bold=True).text(x, 164, b, fs=13).text(x, 181, c, GREY, 12)
    return D


# ---------------------------------------------------------------- 第 9 章　電晶體
ch = Chapter('electric', '09-電晶體')
D = to92('2N2222', [('E', '射極', 'Emitter'), ('B', '基極', 'Base'), ('C', '集極', 'Collector')], '')
D.text(150, 20, '平面（印字那一面）朝向自己', GREY, 13)
ch.rep(1, D.save('09-to92', '2N2222 的腳位：平面朝自己時，由左到右是 E 射極、B 基極、C 集極'))


def f(d):
    q = d.add(elm.BjtNpn(circle=True))
    d.add(elm.Line().at(q.base).left().length(1)); T(d, 'B（基極）')
    d.add(elm.Line().at(q.collector).up().length(0.6)); T(d, 'C（集極）', 'top')
    d.add(elm.Line().at(q.emitter).down().length(0.6)); T(d, 'E（射極）', 'bot')
ch.rep(2, sch('09-npn', f, 'NPN 電晶體的符號：左邊是基極 B，上面是集極 C，下面是射極 E，箭頭在射極上而且朝外'))
ch.rep(3, sch('09-lowside', lambda d: lowside(d, 'Arduino 腳位', 'R_B', '負載', gnd='GND（和 Arduino 共地）'), '低邊開關：負載接在 +5V 和集極之間，Arduino 腳位經過 R_B 接基極，射極接 GND') +
       '\n\n負載可以是馬達、繼電器線圈、蜂鳴器、LED 加電阻。如果是馬達或線圈，要並聯 1N4007，白線朝上。\n\n' + LAB('bjt'))
D = Dia(300, 215)
D.path('M75 20H225V120H75z', INK, 2.5, '#30363d').circle(150, 45, 11, '#fff', '#8b949e').text(150, 92, 'IRLZ44N', '#fff', 16, bold=True)
for i, (a, b, c) in enumerate([('G', '閘極', 'Gate'), ('D', '汲極', 'Drain'), ('S', '源極', 'Source')]):
    x = 100 + i * 50
    D.line([(x, 120), (x, 152)], GREY, 5).text(x, 170, a, bold=True).text(x, 188, b, fs=13).text(x, 205, c, GREY, 12)
ch.rep(4, D.save('09-irlz44n', 'IRLZ44N 的腳位：印字那面朝自己時，由左到右是 G 閘極、D 汲極、S 源極；上面是金屬散熱片和鎖孔') +
       '\n\n印字那一面朝向自己。上面的金屬散熱片和 D 腳是相通的。')
ch.rep(5, sch('09-fet-lowside', lambda d: lowside(d, 'Arduino 腳位', '220Ω', '負載', q='IRLZ44N', fet=True, pulldown='10kΩ'), 'MOSFET 低邊開關：Arduino 腳位經 220Ω 接閘極，閘極另外用 10kΩ 接 GND，負載接在 +5V 和汲極之間') +
       '\n\n負載是馬達時，一樣要並聯 1N4007，白線朝上。')


def darl(d, left, top_items=()):
    q1 = d.add(elm.BjtNpn(circle=True).label('Q1', loc='right', ofst=0.1))
    q2 = d.add(elm.BjtNpn(circle=True).anchor('base').at((q1.emitter.x + 1.2, q1.emitter.y - 0.6)).label('Q2', loc='right', ofst=0.1))
    d.add(elm.Line().at(q1.emitter).toy(q2.base)); d.add(elm.Line().tox(q2.base))
    y = q1.collector.y + 0.8
    d.add(elm.Line().at(q1.collector).toy(y)); d.add(elm.Line().at(q2.collector).toy(y)); d.add(elm.Line().at((q1.collector.x, y)).tox(q2.collector)); d.add(elm.Dot().at((q1.collector.x, y)))
    d.add(elm.Line().at(q2.emitter).down().length(0.6)); d.add(elm.Ground().label('GND', loc='right', ofst=(0.4, -0.1)))
    d.add(elm.Line().at(q1.base).left().length(1.2)); T(d, left)
    return q1, (q1.collector.x, y)
def f(d):
    q1, c = darl(d, 'B')
    d.add(elm.Line().at(c).up().length(0.6)); T(d, 'C（共用）', 'top')
ch.rep(6, sch('09-darlington', f, '達靈頓接法：Q1 的射極接 Q2 的基極，兩顆的集極接在一起'))


def f(d):
    o = lowside(d, '+5V', '10kΩ', '220Ω', led='LED', pre=BTN())
ch.rep(7, sch('09-btn-led', f, '+5V 經 220Ω 和 LED 接集極；+5V 經按鈕和 10kΩ 接基極；射極接 GND'))


def f(d):
    q1, c = darl(d, '杜邦線（手指碰這裡）')
    d.add(elm.LED().at(c).up().reverse().length(2)); tag(d, c[0] + 0.5, c[1] + 1.0, 'LED', fs=14)
    d.add(elm.Resistor().up().length(2)); tag(d, c[0] + 0.5, c[1] + 3.0, '220Ω', fs=14); d.add(elm.Vdd().label('+5V'))
ch.rep(8, sch('09-touch', f, '達靈頓觸控開關：+5V 經 220Ω 和 LED 接到兩顆電晶體共用的集極，Q1 的基極拉一條杜邦線給手指碰'))


def f(d):
    o = lowside(d, 'Arduino D9', '1kΩ', '馬達', vcc='Arduino 5V', motor=True, diode='1N4007\n白線端朝上（接 5V）', gnd='Arduino GND\n兩個接地夾都夾這裡')
    probe(d, o['c'], 'CH2 探棒', dx=-1.7, color=BLUE)
    d.add(elm.Line().at(o['pin']).up().length(0.8).color(ORANGE)); note(d, o['pin'].x, o['pin'].y + 0.85, 'CH1 探棒', ORANGE, loc='top')
ch.rep(9, sch('09-motor', f, 'Arduino D9 經 1kΩ 推 2N2222 開關馬達，1N4007 和馬達並聯；CH1 量 D9，CH2 量集極'))
p = Plot([('CH1（D9）', (0, 6), V5), ('CH2（集極）', (0, 6), V5)], xr=(0, 10), ph=70, w=480)
p.curve(0, square(0, 10, 4.4, phase=1.4), ORANGE).curve(1, [(x, 5 - y) for x, y in square(0, 10, 4.4, phase=1.4)], BLUE)
for x, s in ((0.7, '馬達停'), (2.5, '馬達轉'), (4.7, '馬達停'), (6.9, '馬達轉'), (9.1, '馬達停')):
    p.note(1, x, 2.2, s, GREY, 'middle', 12)
ch.rep(10, p.save('09-invert', 'D9 和集極的波形剛好相反：D9 是 5V 時集極接近 0V，馬達轉；D9 是 0V 時集極是 5V，馬達停'))


def f(d):
    o = lowside(d, 'Arduino D9', '220Ω', '馬達', q='IRLZ44N', vcc='Arduino 5V', fet=True, pulldown='10kΩ', motor=True, diode='1N4007\n白線端朝上', gnd='Arduino GND\n接地夾')
    probe(d, o['c'], 'CH2 探棒', dx=-1.7, color=BLUE)
    d.add(elm.Line().at(o['pin']).up().length(0.8).color(ORANGE)); note(d, o['pin'].x, o['pin'].y + 0.85, 'CH1 探棒', ORANGE, loc='top')
ch.rep(11, sch('09-fet-motor', f, 'Arduino D9 經 220Ω 接 IRLZ44N 的閘極，閘極用 10kΩ 下拉到 GND，馬達和 1N4007 接在汲極和 5V 之間'))
ch.save()

# ---------------------------------------------------------------- 第 10 章　交流訊號與濾波
ch = Chapter('electric', '10-交流訊號與濾波')
p = Plot([('', (-2.1, 1.4), [(-1, '−1V'), (0, '0V'), (1, '+1V')])], xr=(0, 10), ph=140, w=460)
p.fn(0, lambda t: math.sin(2 * math.pi * (t - 0.6) / 4.4)).span(0, 0.6, 5.0, -1.35, '一個週期 T')
ch.rep(1, p.save('10-sine', '正弦波：電壓在 +1V 和 −1V 之間平滑地來回，走完一次完整的上下叫一個週期 T'))
p = Plot([('analogWrite(9, 128)：約 490Hz，占空比 50%', (-2.4, 6), V5)], xr=(0, 7), ph=100, w=460)
p.curve(0, [(0, 0), (0.5, 0)] + square(0.5, 7, 2.04, phase=0.5)).span(0, 0.5, 2.54, -1.3, '約 2 ms')
ch.rep(4, p.save('10-pwm', 'Arduino D9 的 PWM 波形：0V 和 5V 之間的方波，一個週期大約 2 毫秒') + '\n\n' + LAB('filter'))


def lowpass(d, pin='Arduino D9', r='R', c='C', out='輸出（接近平均電壓）', polar=False, ch1=None, gnd='GND', clabel=None):
    T(d, pin); a = d.add(elm.Dot()) if ch1 else None
    d.add(R(r).right()); n = d.add(elm.Dot())
    d.add((elm.Capacitor(polar=True) if polar else elm.Capacitor()).down().label(clabel or c, loc='bot')); g = d.here
    d.add(elm.Line().at(n.start).right().length(0.8)); T(d, out, 'right', color=BLUE if ch1 else INK)
    if ch1:
        d.add(elm.Line().at(a.start).up().length(0.7).color(ORANGE)); T(d, ch1, 'top', color=ORANGE)
        d.add(elm.Line().at(g).left().tox(0)); T(d, 'Arduino GND'); d.add(elm.Dot().at(g)); d.add(elm.Line().at(g).right().length(0.8)); T(d, gnd, 'right')
    else:
        d.add(elm.Ground().at(g))
ch.rep(5, sch('10-lowpass', lambda d: lowpass(d), 'RC 低通濾波器：D9 經電阻 R 到輸出，輸出再用電容 C 接到 GND'))
ch.rep(7, sch('10-lowpass-scope', lambda d: lowpass(d, r='10kΩ', clabel='10µF（長腳 ＋ 在上方）', polar=True, out='CH2 探棒', ch1='CH1 探棒', gnd='兩支探棒的接地夾'),
                  'D9 經 10kΩ 到 10µF 電容；CH1 量 D9，CH2 量電容上的電壓'))
ch.rep(8, '- Arduino D8 → 蜂鳴器「＋」\n- Arduino GND → 蜂鳴器「－」\n- Arduino D2 → 按鈕 1 → Arduino GND\n- Arduino D3 → 按鈕 2 → Arduino GND\n- Arduino D4 → 按鈕 3 → Arduino GND\n- CH1 探棒尖端 → D8，接地夾 → GND')
p = Plot([('CH1（D9）', (-2.6, 6), V5), ('CH2（電容端）', (0, 6), [(0, '0V'), (2.5, '2.5V'), (5, '5V')])], xr=(0, 7), ph=84, w=460)
p.curve(0, [(0, 0), (0.5, 0)] + square(0.5, 7, 2.04, phase=0.5), ORANGE).curve(1, [(0, 2.5), (7, 2.5)], BLUE).note(1, 0.3, 3.4, '幾乎是一條直線，停在 2.5V', BLUE).span(0, 0.5, 2.54, -1.3, '約 2 ms')
ch.rep(9, p.save('10-smooth', '10kΩ 配 10µF：上面 D9 是方波，下面電容端幾乎是一條停在 2.5V 的直線'))
p = Plot([('CH2（10kΩ ＋ 100nF，τ ＝ 1 ms）', (0, 6), [(0, '0V'), (2.5, '2.5V'), (5, '5V')])], xr=(0, 7), ph=90, w=460)
p.curve(0, [(x * 1.02, 1.35 + 2.3 * (x % 2 if x % 2 else (0 if int(x) % 2 == 0 else 1))) for x in []] or [(k * 1.02, 3.65 if k % 2 else 1.35) for k in range(8)], BLUE).note(0, 3.4, 4.6, '三角波，上下晃約 2.3V', BLUE)
ch.rep(10, p.save('10-ripple', '10kΩ 配 100nF：電容端變成上下晃大約 2.3V 的三角波'))
ch.save()

# ---------------------------------------------------------------- 第 11 章　數位邏輯
ch = Chapter('electric', '11-數位邏輯')
D = Dia(420, 230)
for y, hgt, fill, s, c in ((20, 76, '#dafbe1', '一定是 HIGH', GREEN), (96, 57, '#eaeef2', '灰色地帶（不保證）', GREY), (153, 57, '#ddf4ff', '一定是 LOW', BLUE)):
    D.box(90, y, 110, hgt, r=0, fill=fill, sw=1.5).text(215, y + hgt / 2 + 5, s, c, anchor='start', bold=True)
for v, y in ((5, 20), (3.0, 96), (1.5, 153), (0, 210)):
    D.text(80, y + 5, f'{v:g}V', anchor='end')
ch.rep(1, D.save('11-threshold', 'Arduino 輸入的判斷：3.0V 以上一定是 HIGH，1.5V 以下一定是 LOW，中間是不保證的灰色地帶'))


def f(d):
    g = d.add(logic.And().label('AND', loc='center', fontsize=13))
    d.add(elm.Line().at(g.in1).left().length(1)); T(d, '門開了（doorOpen）')
    d.add(elm.Line().at(g.in2).left().length(1)); T(d, '天黑了（isDark）')
    d.add(elm.Line().at(g.out).right().length(1)); T(d, '亮燈', 'right')
ch.rep(2, sch('11-and', f, 'AND 閘：「門開了」和「天黑了」兩個輸入都成立，輸出才是「亮燈」') + '\n\n' + LAB('gates'))


def pull(up):
    def f(d):
        if up:
            T(d, '5V', 'top'); r_ = d.add(elm.Resistor().down()); tag(d, r_.start.x - 0.4, r_.start.y - 1.0, '10kΩ（上拉電阻）', fs=14, align='right'); n = d.add(elm.Dot()); d.add(elm.Button().down().label('按鈕', loc='bot')); d.add(elm.Ground())
        else:
            T(d, '5V', 'top'); d.add(elm.Button().down().label('按鈕', loc='bot')); n = d.add(elm.Dot()); r_ = d.add(elm.Resistor().down()); tag(d, r_.start.x - 0.4, r_.start.y - 1.0, '10kΩ（下拉電阻）', fs=14, align='right'); d.add(elm.Ground())
        d.add(elm.Line().at(n.start).right().length(1.4)); T(d, 'Arduino D2', 'right')
    return f
ch.rep(3, sch('11-pulldown', pull(False), '下拉電阻：按鈕接在 5V 和 D2 之間，10kΩ 把 D2 接到 GND'))
ch.rep(4, sch('11-pullup', pull(True), '上拉電阻：10kΩ 把 D2 接到 5V，按鈕接在 D2 和 GND 之間') + '\n\n' + LAB('pull'))
bounce = [(0, 5), (3, 5), (3, 0), (3.5, 0), (3.5, 5), (3.8, 5), (3.8, 0), (4.4, 0), (4.4, 5), (4.6, 5), (4.6, 0), (10, 0)]
p = Plot([('電壓（上拉，按下時）', (-2.4, 6), V5)], xr=(0, 10), ph=100, w=460)
p.curve(0, bounce).note(0, 2.8, 2.4, '手指按下 →', INK, 'end').span(0, 3, 4.6, -1.3, '彈跳約 1～10 ms')
ch.rep(5, p.save('11-bounce', '按鈕彈跳：按下的瞬間電壓不是一次掉到 0V，而是在幾毫秒內上下跳了好幾次'))
ch.rep(6, '- Arduino D2 → 一條杜邦線，另一頭什麼都不接（懸空）')
ch.rep(7, sch('11-internal', lambda d: chain(d, 'Arduino D2', BTN(), 'Arduino GND'), 'D2 經過按鈕接到 GND') + '\n\n上拉電阻用 Arduino 裡面內建的那一顆，在程式裡打開，不用另外接。')


def f(d):
    chain(d, 'Arduino D2', BTN('按鈕 A'), 'GND')
    d.here = (0, -1.5); chain(d, 'Arduino D3', BTN('按鈕 B'), 'GND')
    d.here = (0, -3.2); chain(d, 'Arduino D9', R('220Ω'), LED(), 'GND')
ch.rep(8, sch('11-two-btn', f, '按鈕 A 接 D2 和 GND，按鈕 B 接 D3 和 GND，D9 經 220Ω 和 LED 接 GND') + '\n\n兩顆按鈕是輸入 A、B，都用內建上拉；LED 是輸出。')
p = Plot([('', (-2.4, 6), V5)], xr=(0, 10), ph=100, w=460)
p.curve(0, [(0, 5), (3, 5), (3, 0), (3.5, 0), (3.5, 5), (4.1, 5), (4.1, 0), (4.9, 0), (4.9, 5), (5.1, 5), (5.1, 0), (10, 0)]).note(0, 2.8, 2.4, '觸發點 →', RED, 'end').span(0, 3, 5.1, -1.3, '彈跳約 1～5 ms')
ch.rep(9, p.save('11-bounce-scope', '示波器單次觸發抓到的按鈕彈跳：按下後電壓上下跳了三次才穩定在 0V'))
p = Plot([('CH0（A）', (0, 1.4), []), ('CH1（B）', (0, 1.4), []), ('CH2（LED，AND）', (0, 1.4), [])], xr=(0, 10), ph=34, w=460)
A = [(0, 1), (2, 1), (2, 0), (4.6, 0), (4.6, 1), (6, 1), (6, 0), (8.6, 0), (8.6, 1), (10, 1)]
B = [(0, 1), (3.4, 1), (3.4, 0), (7.6, 0), (7.6, 1), (10, 1)]
Y = [(0, 1), (3.4, 1), (3.4, 0), (4.6, 0), (4.6, 1), (10, 1)] if False else [(0, 0), (3.4, 0), (3.4, 1), (4.6, 1), (4.6, 0), (6, 0), (6, 1), (7.6, 1), (7.6, 0), (10, 0)]
p.curve(0, A, ORANGE).curve(1, B, BLUE).curve(2, Y, GREEN)
ch.rep(10, p.save('11-la', '邏輯分析儀的三條線：A、B 是兩顆按鈕（按下是 0），LED 只有在 A、B 同時是 0 的那幾段才亮') +
       '\n\n按鈕用上拉，所以按下是 0。LED 那條線只有在 A、B **都是 0**（兩顆都按著）的時候才變高。')
ch.save()

# ---------------------------------------------------------------- 第 12 章　Arduino 入門
ch = Chapter('electric', '12-Arduino入門')
D = Dia(520, 300, 13)
D.box(40, 20, 450, 250, r=14, fill='#0e7c86', c='#064d54')
D.box(20, 50, 70, 50, 'USB', fill='#d0d7de', r=4).box(20, 190, 80, 55, 'DC 電源', fill='#30363d', r=4, tc='#fff')
D.box(130, 48, 40, 26, '重置', fill='#e5534b', r=6, tc='#fff', fs=12)
D.box(190, 150, 200, 44, 'ATmega328P（大腦）', fill='#24292f', r=4, tc='#fff')
D.box(190, 28, 286, 26, r=3, fill='#24292f').box(150, 236, 150, 26, r=3, fill='#24292f').box(330, 236, 146, 26, r=3, fill='#24292f')
for i, s in enumerate(['13', '12', '~11', '~10', '~9', '8', '7', '~6', '~5', '4', '~3', '2', '1', '0']):
    D.text(202 + i * 20, 72, s, '#fff', 11).circle(202 + i * 20, 41, 4, '#f2cc60', '#f2cc60', 1)
for i, s in enumerate(['3V3', '5V', 'GND', 'GND', 'Vin']):
    D.text(166 + i * 29, 228, s, '#fff', 11).circle(166 + i * 29, 249, 4, '#f2cc60', '#f2cc60', 1)
for i, s in enumerate(['A0', 'A1', 'A2', 'A3', 'A4', 'A5']):
    D.text(344 + i * 23, 228, s, '#fff', 11).circle(344 + i * 23, 249, 4, '#f2cc60', '#f2cc60', 1)
D.text(333, 100, '數位腳位 D13 … D0（有 ~ 的可以 PWM）', '#fff', 13).text(225, 210, '電源腳位', '#fff', 13).text(403, 210, '類比腳位', '#fff', 13)
D.text(265, 292, 'USB 孔朝左看', GREY, 13)
ch.rep(1, D.save('12-uno', 'Arduino UNO 的配置：左邊是 USB 孔和 DC 電源孔，上排是數位腳位 D13 到 D0，下排左邊是電源腳位、右邊是類比腳位 A0 到 A5，中間是 ATmega328P 晶片'))
ch.rep(2, sch('12-led', lambda d: chain(d, 'Arduino D9', R('220Ω'), LED(), 'Arduino GND'), 'D9 經 220Ω 和 LED 接 GND'))


def f(d):
    chain(d, 'Arduino D9', R('220Ω'), LED(), 'GND')
    d.here = (0, -1.7); chain(d, 'Arduino D2', BTN(), 'GND')
ch.rep(3, sch('12-led-btn', f, 'D9 經 220Ω 和 LED 接 GND；D2 經按鈕接 GND') + '\n\n按鈕那一路在程式裡打開內建上拉。')
p = Plot([('', (-2.4, 6), V5)], xr=(0, 10), ph=100, w=460)
p.curve(0, [(0, 0), (1.5, 0)] + square(1.5, 10, 5, phase=1.5)).span(0, 1.5, 6.5, -1.3, '1 秒（5 格 × 200 ms）')
ch.rep(4, p.save('12-blink-slow', 'delay(500) 的 Blink：0V 和 5V 之間的方波，一個週期 1 秒') + '\n\n' + LAB('blink'))
p = Plot([('', (-2.4, 6), V5)], xr=(0, 10), ph=100, w=460)
p.curve(0, [(0, 0), (0.6, 0)] + square(0.6, 10, 2.2, phase=0.6)).span(0, 0.6, 2.8, -1.3, '約 2 ms → 約 500 Hz')
ch.rep(5, p.save('12-blink-fast', 'delay(1) 的 Blink：方波一個週期大約 2 毫秒，也就是大約 500Hz'))
ch.save()

# ---------------------------------------------------------------- 第 13 章　感測器與類比輸入
ch = Chapter('electric', '13-感測器與類比輸入')


def ldr(a, g, a0):
    def f(d):
        T(d, a); d.add(LDR().right()); n = d.add(elm.Dot()); d.add(R('10kΩ').right()); T(d, g, 'right')
        d.add(elm.Line().at(n.start).down().length(0.8)); T(d, a0, 'bot', color=RED)
    return f
ch.rep(1, sch('13-ldr', ldr('5V', 'GND', 'A0'), 'LDR 和 10kΩ 串聯在 5V 和 GND 之間，中間那一點接 A0') + '\n\n' + LAB('adc'))


def f(d):
    T(d, 'Arduino 5V', 'top'); p = d.add(elm.Potentiometer().down().length(3).flip().label('10kΩ 可變電阻', loc='top', ofst=0.3)); d.add(elm.Ground().label('Arduino GND', loc='right', ofst=(0.5, -0.1)))
    d.add(elm.Line().at(p.tap).right().length(1)); T(d, '中間腳 → Arduino A0', 'right', color=RED)
ch.rep(2, sch('13-pot', f, '可變電阻兩端接 5V 和 GND，中間腳接 A0'))


def f(d):
    ldr('Arduino 5V', 'Arduino GND', 'Arduino A0')(d)
    d.here = (0, -2.6); chain(d, 'Arduino D9', R('220Ω'), LED(), 'Arduino GND')
ch.rep(3, sch('13-ldr-led', f, 'LDR 和 10kΩ 分壓接 A0；D9 經 220Ω 和 LED 接 GND'))
D = Dia(460, 170)
D.box(300, 20, 130, 130, fill='#ddf4ff', c=BLUE).text(418, 142, 'DHT11', BLUE, 15, 'end', True)
for y, a, b, c in ((45, 'Arduino 5V', 'VCC（＋）', RED), (85, 'Arduino D2', 'DATA（OUT）', ORANGE), (125, 'Arduino GND', 'GND（－）', INK)):
    D.line([(120, y), (300, y)], c, 2.5).text(112, y + 5, a, anchor='end').text(308, y - 6, b, c, 12, 'start')
D.line([(200, 45), (200, 55)], GREY, 2).box(190, 55, 20, 22, r=3, c=GREY).line([(200, 77), (200, 85)], GREY, 2).dot(200, 45, GREY).dot(200, 85, GREY).text(214, 70, '10kΩ', GREY, 12, 'start')
ch.rep(4, D.save('13-dht11', 'DHT11 接線：VCC 接 5V，DATA 接 D2，GND 接 GND；裸件版要在 DATA 和 5V 之間加一顆 10kΩ') +
       '\n\n灰色那顆 10kΩ 上拉電阻只有裸件版才要加，接在 DATA 和 5V 之間；模組版板子上已經有了。')
p = Plot([('', (0, 5.5), [(0, '0V'), (1, '1V'), (2, '2V'), (3, '3V'), (4, '4V'), (5, '5V')])], xr=(0, 10), ph=140, w=460)
p.curve(0, [(0, 4), (2.2, 4), (2.5, 1), (6.6, 1), (6.9, 4), (10, 4)]).note(0, 7.1, 4.3, '手移開，亮', BLUE).note(0, 3.4, 1.3, '手蓋住，暗', BLUE)
ch.rep(5, p.save('13-ldr-scope', '示波器看 A0：手蓋住 LDR 時電壓從 4V 掉到 1V，手移開又回到 4V') + '\n\n500ms/div，整個畫面 5 秒。')
ch.save()
