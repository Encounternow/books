#!/usr/bin/env python3
"""《動手玩電》第 4–8 章的圖。用法：python3 electric/figs/part2.py [--apply]"""
import sys, pathlib, math
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / 'tools'))
from figlib import *

# ---------------------------------------------------------------- 第 4 章　電功率與電池
ch = Chapter('electric', '04-電功率與電池')
ch.after(3, LAB('power'))
ch.after(7, LAB('battlife'))


def f(d):
    T(d, '－'); b = d.add(elm.Battery().right().reverse().label('完美電池 9V', loc='bot')); r = d.add(R('r（內阻）').right()); T(d, '＋', 'right')
    d.add(elm.EncircleBox([b, r], padx=0.5, pady=0.75).linestyle('--').color(GREY).label('真實電池', loc='top', color=GREY))
ch.rep(8, sch('04-internal', f, '真實電池可以想成一顆完美的 9V 電池串聯一顆很小的內阻 r') + '\n\n' + LAB('sag'))
ch.rep(12, sch('04-cells-series', lambda d: chain(d, '－', *[elm.BatteryCell().reverse().label('1.5V', loc='bot') for _ in range(4)], '＋'),
                   '四顆 1.5V 電池頭尾相接串聯') + '\n\n4 顆 1.5V 串聯 ＝ 6V，容量仍是 2000mAh。')
ch.rep(13, sch('04-cells-parallel', lambda d: par(d, '－', [[elm.BatteryCell().reverse().label('1.5V')], [elm.BatteryCell().reverse().label('1.5V', loc='bot')]], '＋'),
                   '兩顆 1.5V 電池正極接正極、負極接負極並聯') + '\n\n2 顆 1.5V 並聯 ＝ 1.5V，容量 2000 ＋ 2000 ＝ 4000mAh。')
ch.rep(14, sch('04-pack-led', lambda d: chain(d, '電池盒 ＋（6V）', R('220Ω'), LED(), '電池盒 －（GND）'), '6V 電池盒經過 220Ω 和 LED 回到電池盒負極'))
ch.rep(16, sch('04-r-only', lambda d: chain(d, '9V 電池 ＋', R('R'), '9V 電池 －'), '一顆電阻 R 直接接在 9V 電池兩端'))


def f(d):
    es = chain(d, '9V 電池 ＋', R('100Ω'), R('100Ω'), '9V 電池 －')
    a, b = es[1].start, es[2].end
    d.add(elm.Line().at(a).down().length(1.3).color(RED)); d.add(elm.MeterV().right().tox(b).label('三用電表（DCV）', loc='bot')); d.add(elm.Line().up().toy(b))
ch.rep(17, sch('04-load', f, '兩顆 100Ω 串聯當負載接在 9V 電池上，三用電表跨在電池兩端量電壓'))
ch.rep(20, '- 單顆 AA：紅棒 → 凸起那端（＋），黑棒 → 平的那端（－）\n- 電池盒：紅棒 → 紅線，黑棒 → 黑線')
p = Plot([('', (0, 10), [(0, '0V'), (6, '6V'), (9, '9V')])], xr=(0, 10), ph=130, w=460)
p.curve(0, [(0, 9), (3.6, 9), (3.75, 6.6), (3.9, 5.6), (4.6, 5.9), (6, 6), (10, 6)])
p.mark(0, 3.7, 9, '接上馬達', dx=30, dy=-4, anchor='start').note(0, 5.2, 7.0, '內阻吃掉電壓', RED)
ch.rep(21, p.save('04-sag', '示波器畫面：馬達接上去的瞬間，電池電壓從 9V 掉到 6V 左右'))
ch.save()

# ---------------------------------------------------------------- 第 5 章　電容
ch = Chapter('electric', '05-電容')


def f(d):
    d.add(elm.Capacitor().right().label('一般電容（陶瓷電容，沒有正負）', loc='right', ofst=0.3))
    d.add(elm.Capacitor(polar=True).right().at((0, -1.3)).label('電解電容（有正負，標 ＋ 的那邊是正極）', loc='right', ofst=0.3))
ch.rep(1, sch('05-symbols', f, '電容的電路符號：一般電容是兩條平行線；電解電容其中一邊標正號'))
tau = 1.6
p = Plot([('充電', (0, 10), [(0, '0V'), (9, '9V')]), ('放電', (0, 10), [(0, '0V'), (9, '9V')])], xr=(0, 10), ph=95, w=460)
p.fn(0, lambda t: 9 * (1 - math.exp(-t / tau))).fn(1, lambda t: 9 * math.exp(-t / tau), RED)
p.note(0, 3.2, 4.2, '一開始快，越來越慢').note(1, 3.2, 4.6, '一開始掉得快，越來越慢')
ch.rep(3, p.save('05-curves', '電容充電和放電的曲線：都是一開始變化快，越接近終點越慢'))
ch.after(7, LAB('rc'))


def f(d):
    T(d, '9V ＋'); d.add(BTN().right()); d.add(R('220Ω').right()); n = d.add(elm.Dot())
    c = d.add(elm.Capacitor(polar=True).down().length(4)); g = d.here
    tag(d, n.start.x - 0.45, n.start.y - 2.0, '1000µF', fs=14, align='right')
    d.add(elm.Line().at(n.start).right().length(2.6)); r1 = d.add(elm.Resistor().down().length(2)); led = d.add(elm.LED().down().length(2))
    tag(d, r1.start.x + 0.45, r1.start.y - 1.0, '1kΩ', fs=14); tag(d, led.start.x + 0.55, led.start.y - 1.0, 'LED（長腳在上）', fs=14)
    d.add(elm.Line().left().tox(0)); T(d, '9V －（GND）'); d.add(elm.Dot().at(g))
ch.rep(8, sch('05-cap-led', f, '9V 經按鈕和 220Ω 對 1000µF 電解電容充電，電容旁邊並聯 1kΩ 和 LED'))


def f(d):
    T(d, '9V ＋'); d.add(BTN().right()); n = d.add(elm.Dot())
    d.add(elm.Capacitor(polar=True).down().label('100µF')); g = d.here
    d.add(elm.Line().at(n.start).right().length(2.2))
    k = d.add(elm.Dot()); d.add(R('10kΩ', loc='bot').down()); d.add(elm.Line().left().tox(0)); T(d, '9V －（GND）'); d.add(elm.Dot().at(g))
    d.add(elm.Line().at(k.start).right().length(1)); T(d, '紅棒', 'right', color=RED)
    d.add(elm.Line().at((k.start.x, g.y)).right().length(1)); T(d, '黑棒', 'right')
ch.rep(9, sch('05-discharge', f, '放電實驗：9V 經按鈕接 100µF 電容，電容並聯 10kΩ，三用電表量電容兩端') +
       '\n\n三用電表用 DCV 20V 檔：紅棒接電容 ＋，黑棒接 GND。')


def f(d):
    T(d, '9V ＋'); d.add(BTN().right()); d.add(R('10kΩ').right()); n = d.add(elm.Dot())
    d.add(elm.Capacitor(polar=True).down().label('100µF', loc='bot')); g = d.here
    d.add(elm.Line().left().tox(0)); T(d, '9V －')
    d.add(elm.Line().at(n.start).right().length(1)); T(d, '電表紅棒', 'right', color=RED)
    d.add(elm.Dot().at(g)); d.add(elm.Line().at(g).right().length(1)); T(d, '電表黑棒（GND）', 'right')
ch.rep(10, sch('05-charge', f, '充電實驗：9V 經按鈕和 10kΩ 對 100µF 充電，三用電表量電容兩端'))


def rc_probe(pin, r, c, ch2='CH2 探棒', ch1='CH1 探棒', gnd='接地夾（兩支都夾這裡）', polar=False):
    def f(d):
        T(d, pin); a = d.add(elm.Dot()); d.add(R(r).right()); n = d.add(elm.Dot())
        d.add((elm.Capacitor(polar=True) if polar else elm.Capacitor()).down().label(c, loc='bot')); g = d.here
        d.add(elm.Line().left().tox(0)); T(d, 'Arduino GND')
        d.add(elm.Line().at(n.start).right().length(0.8)); T(d, ch2, 'right', color=BLUE)
        d.add(elm.Dot().at(g)); d.add(elm.Line().at(g).right().length(0.8)); T(d, gnd, 'right')
        d.add(elm.Line().at(a.start).up().length(0.7).color(ORANGE)); T(d, ch1, 'top', color=ORANGE)
    return f
ch.rep(11, sch('05-rc-scope', rc_probe('Arduino D9', '10kΩ', '100nF'), 'Arduino D9 經 10kΩ 接 100nF 到 GND。CH1 量 D9，CH2 量電容電壓，兩個接地夾都夾 GND'))
T_ = 1.0


def vc(t):
    ph = t % 10
    return 5 * (1 - math.exp(-(ph) / T_)) if ph < 5 else 5 * math.exp(-(ph - 5) / T_)
p = Plot([('CH1：D9 的方波（1V/div，1ms/div）', (0, 5.8), [(0, '0V'), (5, '5V')]), ('CH2：電容電壓（1V/div，1ms/div）', (0, 5.8), [(0, '0V'), (3.2, '3.2V'), (5, '5V')])],
         xr=(0, 20), ph=95, w=500, xt=[(0, '0'), (5, '5ms'), (10, '10ms'), (15, '15ms'), (20, '20ms')])
p.curve(0, square(0, 20, 10), ORANGE).fn(1, vc, BLUE)
p.dot(p.X(1), p.Y(1, 3.16), RED, 5).dot(p.X(5), p.Y(1, 4.97), RED, 5)
p.note(1, 1.35, 2.75, '①', RED, fs=15).note(1, 5.0, 5.35, '②', RED, 'middle', 15)
ch.rep(12, p.save('05-rc-wave', '上面是 D9 的方波，下面是電容電壓：每次方波跳變，電容電壓用彎彎的曲線慢慢跟上，1ms 時爬到 3.2V，5ms 時充飽') +
       '\n\n① 過了 1ms（＝τ），電容電壓爬到 3.2V。② 過了 5ms（＝5τ），充飽到 5V。')
ch.save()

# ---------------------------------------------------------------- 第 6 章　示波器入門
ch = Chapter('electric', '06-示波器入門')
S = Scope('CH1 1.00V　　M 200µs　　觸發 CH1 ⎍ 2.50V')
S.trace([(0, -1), (10, -1)], zero=-1)
S.note(5.1, -0.75, '← 0V 基準線（CH1）').span(0, 10, -3.3, '橫向 10 格：時間，每格 ＝ s/div 的設定值')
x, y = S.P(9.5, 0)
S.text(x, y - 60, '縱', '#e6edf3', 13).text(x, y - 44, '向', '#e6edf3', 13).text(x, y - 22, '8', '#e6edf3', 13).text(x, y - 6, '格', '#e6edf3', 13)
ch.rep(1, S.save('06-screen', '示波器畫面：橫向 10 格是時間，縱向 8 格是電壓，左邊的小三角標出 0V 基準線') +
       '\n\n縱向 8 格，每格 ＝ V/div 的設定值。\n\n' + LAB('scope'))
D = Dia(520, 150, 14)
for i, (name, cap, shape) in enumerate([('剛好（正確）', '角落方方正正', 0), ('過補償', '角落翹起來（尖角）', 1), ('欠補償', '角落圓圓的（塌陷）', 2)]):
    x0 = 20 + i * 170
    D.text(x0 + 70, 20, name, bold=True).text(x0 + 70, 140, cap, GREY, 13)
    pts = []
    for k in range(2):
        a = x0 + 10 + k * 70
        if shape == 0:
            pts += [(a, 110), (a, 45), (a + 35, 45), (a + 35, 110), (a + 70, 110)]
        elif shape == 1:
            pts += [(a, 110), (a, 30), (a + 5, 40), (a + 12, 45), (a + 35, 45), (a + 35, 125), (a + 40, 115), (a + 47, 110), (a + 70, 110)]
        else:
            pts += [(a, 110)] + [(a + 35 * t / 10, 110 - 65 * (1 - math.exp(-t / 2.5))) for t in range(11)] + [(a + 35 + 35 * t / 10, 45 + 65 * (1 - math.exp(-t / 2.5))) for t in range(11)]
    D.line(pts, [GREEN, RED, RED][shape], 2.5)
ch.rep(2, D.save('06-compensation', '探棒補償的三種方波：補償剛好時角落方正；過補償時角落有尖角；欠補償時角落圓圓的'))
ch.rep(4, '**第一階段：**\n\n- 探棒鉤子 → 示波器面板的 Probe Comp 訊號端\n- 接地夾 → Probe Comp 旁邊的接地端（⏚ 符號）\n\n**第二階段：**\n\n- 探棒鉤子 → 9V 電池扣紅線（＋）\n- 接地夾 → 9V 電池扣黑線（－）')
S = Scope('CH1 2.00V (DC)　　M 1.00ms　　Auto')
S.trace([(0, -3.5), (10, -3.5)], '#6e7681').trace([(0, 1), (10, 1)], zero=-3.5)
S.note(0.3, 1.35, '9V：基準線上方 4.5 格（4.5 × 2V）').note(0.3, -3.2, '0V 基準線', '#8b949e')
ch.rep(5, S.save('06-dc9v', '示波器量 9V 電池：一條水平線在 0V 基準線上方 4.5 格，每格 2V'))
ch.rep(6, '- Arduino D9 → CH1 探棒鉤子\n- Arduino GND → CH1 接地夾')
S = Scope('CH1 1.00V (DC)　M 200µs　觸發 CH1 ⎍ 2.50V　　Vpp=5.04V　Freq=1.000kHz')
S.trace([(x, y / 1 - 3) for x, y in [(0, 0), (0.5, 0)] + square(0.5, 10, 5, phase=0.5)], zero=-3)
S.span(0.5, 5.5, -3.45, '一個週期 ＝ 5 格 × 200µs ＝ 1ms　→　f ＝ 1 ÷ 0.001 ＝ 1000Hz')
S.note(3.2, 2.25, '方波上緣 5V：基準線上方 5 格').line([S.P(0, -0.5), S.P(10, -0.5)], '#f85149', 1, dash='4 4').note(8.6, -0.3, 'T 2.5V', '#f85149')
ch.rep(7, S.save('06-1khz', '示波器量 Arduino D9 的 1kHz 方波：上緣在基準線上方 5 格，一個週期佔 5 格') +
       '\n\n方波上緣是 5V（基準線上方 5 格）；紅色虛線 T 是觸發準位 2.5V；左邊的小三角是 0V 基準線。')
ch.rep(8, '- Arduino D9 → CH1 探棒鉤子（tone 1kHz）\n- Arduino D10 → CH2 探棒鉤子（digitalWrite 約 500Hz）\n- Arduino GND → CH1 接地夾、CH2 接地夾')
S = Scope('CH1 2.00V　　CH2 2.00V　　M 500µs　　觸發 CH1 ⎍ 2.50V')
S.trace([(x, 1 + y * 0.5) for x, y in square(0, 10, 2, phase=0.5)], zero=1)
S.trace([(x, -3.2 + y * 0.5) for x, y in square(0, 10, 4, phase=0.7)], '#58a6ff', zero=-3.2, label='2')
S.note(0.2, 3.75, 'CH1：1kHz，每 2 格一個週期', '#f2cc60', fs=12).note(0.2, -0.45, 'CH2：約 500Hz，每 4 格一個週期（會慢慢左右漂）', '#58a6ff', fs=12)
ch.rep(9, S.save('06-two-ch', '示波器同時看兩個通道：上面 CH1 是 1kHz 方波，下面 CH2 是約 500Hz 方波') +
       '\n\n這張圖為了讓兩條波形都放得下，畫的是 2V/div。照步驟設 1V/div 時，每條波形會高一倍，用位置旋鈕把兩條分開就好。')
ch.save()

# ---------------------------------------------------------------- 第 7 章　電感與電磁
ch = Chapter('electric', '07-電感與電磁')


def f(d):
    d.add(elm.Vdd().label('+5V')); d.add(elm.Line().down().length(0.5)); t = d.add(elm.Dot())
    d.add(elm.Inductor2().down()); c = d.add(elm.Dot()); d.add(elm.Line().down().length(0.6)); T(d, '接電晶體集極', 'bot')
    tag(d, t.start.x - 0.55, (t.start.y + c.start.y) / 2, '線圈', fs=15, align='right')
    d.add(elm.Line().at(t.start).right().length(2)); dd = d.add(elm.Diode().down().reverse().toy(c.start)); d.add(elm.Line().left().tox(c.start))
    tag(d, dd.start.x + 0.45, (t.start.y + c.start.y) / 2 + 0.22, '1N4007'); tag(d, dd.start.x + 0.45, (t.start.y + c.start.y) / 2 - 0.23, '白線那端朝上（接 +5V）')
ch.rep(1, sch('07-flyback', f, '飛輪二極體：1N4007 和線圈並聯，陰極（白線）朝上接 +5V') + '\n\n' + LAB('flyback'))


def f(d):
    T(d, '電池盒 ＋（3V）'); d.add(BTN().right()); d.add(elm.Line().right().length(0.6))
    d.add(elm.Inductor2(loops=5).down().label('線圈（50～100 匝，纏在鐵釘上）', loc='bot'))
    d.add(elm.Line().left().tox(0)); T(d, '電池盒 －')
ch.rep(2, sch('07-electromagnet', f, '電磁鐵：3V 電池盒經過按鈕接到纏在鐵釘上的線圈'))


def f(d):
    m = d.add(elm.Motor().up()); tag(d, m.start.x - 0.75, (m.start.y + m.end.y) / 2, '直流馬達（用手轉）', fs=14, align='right')
    d.add(elm.Line().at(m.end).right().length(1.2)); T(d, '紅棒', 'right', color=RED)
    d.add(elm.Line().at(m.start).right().length(1.2)); T(d, '黑棒（三用電表 DC V 檔）', 'right')
ch.rep(3, sch('07-generator', f, '馬達當發電機：用手轉馬達，三用電表量馬達兩條線之間的電壓'))
D = Dia(520, 190, 14)
D.box(30, 50, 460, 26, '', fill='#d0d7de', r=4).text(260, 38, '鐵釘', GREY)
for x0, c, name in ((70, RED, '線圈 1（電磁鐵）'), (290, BLUE, '線圈 2（感應）')):
    for k in range(9):
        D.line([(x0 + k * 18, 46), (x0 + k * 18 + 10, 80)], c, 3)
    D.text(x0 + 76, 104, name, c, bold=True)
    D.line([(x0, 46), (x0, 150)], c, 2).line([(x0 + 154, 80), (x0 + 154, 150)], c, 2)
D.text(70, 170, '按鈕 ＋ 電池', anchor='middle').text(224, 170, '電池 －').text(290, 170, 'CH1 探棒').text(444, 170, '接地夾')
ch.rep(4, D.save('07-faraday', '兩個線圈纏在同一根鐵釘上：線圈 1 接按鈕和電池當電磁鐵，線圈 2 接示波器'))


def f(d):
    o = lowside(d, 'Arduino D9', '1kΩ', '馬達', vcc='Arduino 5V', motor=True, diode='1N4007\n（第二階段才加，\n白線端朝上）', gnd='Arduino GND\n示波器接地夾')
    probe(d, o['c'], 'CH1 探棒', dx=-1.7)
ch.rep(5, sch('07-motor-drive', f, 'Arduino D9 經 1kΩ 推動 2N2222，馬達接在集極和 5V 之間；1N4007 和馬達並聯；示波器 CH1 量集極'))
p = Plot([('集極電壓（10 V/div、20 µs/div）', (0, 34), [(0, '0V'), (5, '5V'), (10, '10V'), (20, '20V'), (30, '30V')])], xr=(0, 10), ph=170, w=480)
p.curve(0, [(0, 0.2), (4, 0.2), (4.02, 31)] + [(4.02 + t * 0.1, 5 + 26 * math.exp(-t / 5)) for t in range(1, 60)], RED)
p.mark(0, 4, 0.2, '關掉的這一瞬間', dx=-80, dy=-90, c=INK).note(0, 0.3, 2.6, '電晶體導通（≈0.2V）').note(0, 6.6, 7.0, '← 馬達關掉後停在 5V').span(0, 8, 9, 28, '每格 20 µs')
ch.rep(6, p.save('07-spike', '沒有飛輪二極體：電晶體關掉的瞬間，集極電壓衝到 30V 再慢慢落回 5V'))
p = Plot([('集極電壓（2 V/div）', (0, 7), [(0, '0V'), (2, '2V'), (4, '4V'), (5, '5V'), (6, '6V')])], xr=(0, 10), ph=120, w=480)
p.curve(0, [(0, 0.2), (4, 0.2), (4.02, 5.7), (4.5, 5.7), (4.6, 5), (10, 5)], GREEN).note(0, 5.0, 6.1, '← 最高只到約 5.7V')
ch.rep(7, p.save('07-clamped', '加了 1N4007 之後：集極電壓最高只到大約 5.7V'))
ch.save()

# ---------------------------------------------------------------- 第 8 章　二極體與 LED
ch = Chapter('electric', '08-二極體與LED')


def f(d):
    T(d, '陽極'); e = d.add(elm.Diode().right().length(2.4)); T(d, '陰極', 'right')
    d.add(elm.Arrow().at((e.start.x + 0.2, e.start.y - 0.7)).right().length(2).color(RED).label('電流只能往這邊', loc='bot', color=RED))
ch.rep(1, sch('08-diode', f, '二極體符號：電流只能從陽極流向陰極') + '\n\n' + LAB('diode'))
D = Dia(520, 120, 14)
for x0, fill, band, name, bname, bw in ((20, '#24292f', '#f6f8fa', '1N4007 實體（黑色塑膠）', '白線', 150), (290, '#f0883e', '#24292f', '1N4148 實體（橘紅色玻璃）', '黑線', 110)):
    D.text(x0 + 105, 18, name, bold=True)
    D.line([(x0, 55), (x0 + 210, 55)], GREY, 3)
    bx = x0 + 105 - bw / 2
    D.box(bx, 40, bw, 30, r=6, fill=fill).box(bx + bw - 30, 40, 10, 30, r=0, fill=band, sw=0)
    D.text(x0 + 8, 82, '陽極', anchor='start').text(x0 + 202, 82, '陰極', anchor='end')
    D.line([(bx + bw - 25, 104), (bx + bw - 25, 74)], RED, 1.5, arrow='end').text(bx + bw - 34, 108, bname, RED, anchor='end')
ch.rep(2, D.save('08-packages', '二極體實體：1N4007 是黑色身體配一條白線，1N4148 是橘紅色玻璃配一條黑線；有線的那一端是陰極'))
p = Plot([('整流前（交流）', (-1.3, 1.3), [(-1, '−V'), (0, '0'), (1, '+V')]), ('整流後（半波）', (-1.3, 1.3), [(-1, '−V'), (0, '0'), (1, '+V')])], xr=(0, 10), ph=80, w=460)
p.fn(0, lambda t: math.sin(t * 1.4), BLUE).fn(1, lambda t: max(0, math.sin(t * 1.4)), RED).note(1, 2.6, -0.6, '負半週被切掉，變成 0', RED)
ch.rep(3, p.save('08-halfwave', '半波整流：上面是整流前的交流訊號，下面是整流後只剩正半週'))
ch.rep(4, sch('08-drops', lambda d: chain(d, '+5V', Di('1N4007\n（白線朝右）'), R('220Ω'), LED('紅色 LED\n（長腳在左）', RED), 'GND'), '+5V 經過 1N4007、220Ω、紅色 LED 串聯到 GND') +
       '\n\n- 量 V1：電表紅棒在 1N4007 左邊、黑棒在右邊\n- 量 V2：電表跨在 220Ω 兩端\n- 量 V3：電表跨在 LED 兩端')
ch.rep(5, sch('08-led-color', lambda d: chain(d, '+5V', R('220Ω'), LED('LED（換不同顏色）'), 'GND'), '+5V 經過 220Ω 和 LED 到 GND，LED 換不同顏色') +
       '\n\n- V_R：電表跨在 220Ω 兩端\n- V_LED：電表跨在 LED 兩端（紅棒接長腳）\n\n' + LAB('ledcalc'))


def f(d):
    T(d, 'Arduino D9（tone）'); d.add(CP('10µF（＋ 極接 D9）', loc='bot').right()); a = d.add(elm.Dot())
    d.add(Di('1N4148（黑線朝右）').right()); b = d.add(elm.Dot())
    d.add(elm.Line().right().length(0.8)); T(d, 'CH2', 'right', color=BLUE)
    d.add(R('10kΩ', loc='bot').at(a.start).down().length(2.6)); g = d.here; d.add(R('100kΩ', loc='bot').at(b.start).down().length(2.6))
    d.add(elm.Line().left().tox(0)); T(d, 'Arduino GND'); d.add(elm.Dot().at(g))
    d.add(elm.Line().at((b.start.x, g.y)).right().length(0.8)); T(d, '接地夾', 'right')
    d.add(elm.Line().at(a.start).up().length(0.8).color(ORANGE)); T(d, 'A 點：CH1', 'top', color=ORANGE)
    note(d, b.start.x, b.start.y + 0.75, 'B 點', BLUE, 15)
ch.rep(6, sch('08-rectifier', f, unit=2.2, alt='D9 的 tone 訊號經 10µF 電容變成交流，A 點接 10kΩ 到地；再經 1N4148 到 B 點，B 點接 100kΩ 到地。CH1 量 A 點，CH2 量 B 點'))
p = Plot([('CH1（A 點，整流前）', (-4.4, 2.6), [(-2, '−2V'), (0, '0V'), (2, '+2V')]), ('CH2（B 點，整流後）', (-2.6, 2.6), [(-2, '−2V'), (0, '0V'), (2, '+2V')])], xr=(0, 6), ph=100, w=480)
p.curve(0, square(0, 6, 2, 2, -2, phase=0.3), ORANGE).curve(1, square(0, 6, 2, 1.5, 0, phase=0.3), BLUE)
p.span(0, 0.3, 2.3, -2.7, '2 ms（500 Hz）').note(1, 0.35, 2.0, '比 CH1 矮約 0.5V', BLUE).note(1, 1.5, -1.1, '↑ 負半週變成 0V', BLUE)
ch.rep(7, p.save('08-rect-wave', '整流前後的波形：A 點在正負 2V 之間跳；B 點只剩正半週，而且矮了大約 0.5V'))
p = Plot([('CH2（B 點，二極體反接）', (-2.6, 2.6), [(-2, '−2V'), (0, '0V'), (2, '+2V')])], xr=(0, 6), ph=85, w=480)
p.curve(0, square(0, 6, 2, 0, -1.5, phase=0.3), BLUE).note(0, 2.6, 1.2, '只剩下負半週', BLUE)
ch.rep(8, p.save('08-rect-rev', '二極體反接之後，B 點只剩下負半週'))
ch.save()
