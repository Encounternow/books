#!/usr/bin/env python3
"""《動手玩電》第 14–17 章與附錄的圖。用法：python3 electric/figs/part4.py [--apply]"""
import sys, pathlib, math
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / 'tools'))
from figlib import *

V5 = [(0, '0V'), (5, '5V')]


def modules(mods, w=460):
    """幾個模組的接線：mods = [(模組名, [(板子腳位, 模組腳位, 顏色), …]), …]"""
    hgt = sum(40 + 34 * len(p) for _, p in mods)
    D = Dia(w, hgt)
    y = 10
    for name, pins in mods:
        bh = 24 + 34 * len(pins)
        D.box(270, y, 160, bh, fill='#ddf4ff', c=BLUE).text(420, y + bh - 10, name, BLUE, 15, 'end', True)
        for i, (a, b, c) in enumerate(pins):
            yy = y + 28 + i * 34
            D.line([(130, yy), (270, yy)], c, 2.5).text(122, yy + 5, a, anchor='end').text(280, yy + 5, b, c, 13, 'start')
        y += bh + 16
    return D


def pinout(left, right, top='', bottom='', title='', w=520, row=24):
    """直立的開發板：兩排腳位"""
    n = max(len(left), len(right))
    D = Dia(w, 70 + n * row + 60, 13)
    x0, x1, y0 = 190, 330, 50
    D.box(x0, 20, x1 - x0, 66 + n * row, r=8, fill='#1f2933', c=INK)
    if top:
        D.box(x0 + 30, 26, x1 - x0 - 60, 20, top, fill='#3d4a57', c='#3d4a57', tc='#fff', fs=11, r=3)
    if bottom:
        D.text((x0 + x1) / 2, 76 + n * row, bottom, '#fff', 11)
    for i, s in enumerate(left):
        y = y0 + 14 + i * row
        if s:
            D.circle(x0 + 10, y, 4, '#f2cc60', '#f2cc60', 1).line([(x0 - 12, y), (x0 + 6, y)], GREY, 2).text(x0 - 18, y + 4, s, anchor='end')
    for i, s in enumerate(right):
        y = y0 + 14 + i * row
        if s:
            D.circle(x1 - 10, y, 4, '#f2cc60', '#f2cc60', 1).line([(x1 - 6, y), (x1 + 12, y)], GREY, 2).text(x1 + 18, y + 4, s, anchor='start')
    if title:
        D.text((x0 + x1) / 2, 50 + n * row / 2, title, '#fff', 13, bold=True)
    return D


def divider_h(a, r1, r2, g, tap, extra=None):
    def f(d):
        T(d, a); d.add(R(r1).right()); n = d.add(elm.Dot()); d.add(R(r2).right()); T(d, g, 'right')
        d.add(elm.Line().at(n.start).down().length(0.8)); T(d, tap, 'bot', color=RED)
        if extra:
            extra(d, n)
    return f


# ---------------------------------------------------------------- 第 14 章　PWM 與馬達控制
ch = Chapter('electric', '14-PWM與馬達控制')
p = Plot([('占空比 25%（平均 1.25V）', (-2.4, 6), V5), ('占空比 75%（平均 3.75V）', (-2.4, 6), V5)], xr=(0, 10), ph=84, w=460)
p.curve(0, [(0, 0), (0.5, 0)] + square(0.5, 10, 3, duty=0.25, phase=0.5)).curve(1, [(0, 0), (0.5, 0)] + square(0.5, 10, 3, duty=0.75, phase=0.5), RED)
p.span(0, 0.5, 3.5, -1.3, '一個週期').span(1, 0.5, 3.5, -1.3, '一個週期')
ch.rep(1, p.save('14-duty', '占空比 25% 和 75% 的 PWM 波形：週期一樣長，差別在每個週期裡 HIGH 佔多久') + '\n\n' + LAB('pwm'))
p = Plot([('', (-4.6, 6), V5)], xr=(0, 50), ph=120, w=480)
p.curve(0, [(0, 0), (2, 0), (2, 5), (3.5, 5), (3.5, 0), (22, 0), (22, 5), (23.5, 5), (23.5, 0), (42, 0), (42, 5), (43.5, 5), (43.5, 0), (50, 0)])
p.span(0, 2, 22, -2.6, '20ms（50Hz）').note(0, 4.2, 2.6, '← 脈寬 1.5ms（90 度）')
ch.rep(2, p.save('14-servo', '伺服馬達的控制訊號：每 20 毫秒來一個脈波，脈波寬 1.5 毫秒代表 90 度') + '\n\n' + LAB('servo'))
ch.rep(3, sch('14-led', lambda d: chain(d, 'Arduino D9', R('220Ω'), LED(), 'Arduino GND'), 'D9 經 220Ω 和 LED 接 GND'))
ch.rep(4, modules([('SG90', [('Arduino D9', '橘線（訊號）', ORANGE), ('Arduino 5V', '紅線（5V）', RED), ('Arduino GND', '棕線（GND）', '#7a4a21')])]).save('14-sg90', 'SG90 接線：橘線接 D9，紅線接 5V，棕線接 GND'))


def f(d):
    lowside(d, 'Arduino D9', '220Ω', '馬達', q='IRLZ44N', vcc='Arduino 5V', fet=True, pulldown='10kΩ', motor=True, diode='1N4007\n（色環朝 5V）', gnd='Arduino GND')
ch.rep(5, sch('14-fet-motor', f, 'D9 經 220Ω 接 IRLZ44N 閘極，閘極用 10kΩ 下拉；馬達和 1N4007 接在汲極和 5V 之間，源極接 GND') + '\n\n可變電阻：左腳 → 5V，右腳 → GND，中間腳 → A0。')
p = Plot([('', (-4.6, 6), V5)], xr=(0, 7), ph=120, w=460)
p.curve(0, [(0, 0), (0.5, 0)] + square(0.5, 7, 2.04, duty=0.25, phase=0.5)).span(0, 0.5, 2.54, -2.6, '2.04ms（490Hz）').note(0, 1.1, 2.6, '← 0.51ms')
ch.rep(6, p.save('14-quarter', '占空比 25% 的 PWM：每 2.04 毫秒一個週期，其中 HIGH 佔 0.51 毫秒'))
p = Plot([('0 度：0.5ms', (0, 6), V5), ('90 度：1.5ms', (0, 6), V5), ('180 度：2.5ms', (0, 6), V5)], xr=(0, 5), ph=46, w=460, xt=[(0.5, '0'), (1.5, '1ms'), (2.5, '2ms'), (3.5, '3ms'), (4.5, '4ms')])
for i, wd in enumerate((0.5, 1.5, 2.5)):
    p.curve(i, [(0, 0), (0.5, 0), (0.5, 5), (0.5 + wd, 5), (0.5 + wd, 0), (5, 0)], [BLUE, GREEN, RED][i])
ch.rep(7, p.save('14-servo-3', '伺服馬達三個角度的脈波：0 度是 0.5 毫秒，90 度是 1.5 毫秒，180 度是 2.5 毫秒'))
ch.save()

# ---------------------------------------------------------------- 第 15 章　通訊協定與邏輯分析儀
ch = Chapter('electric', '15-通訊協定與邏輯分析儀')
bits = [1, 0, 0, 0, 0, 1, 0, 0, 1, 0, 1, 1]
names = ['閒置', '起始', 'b0', 'b1', 'b2', 'b3', 'b4', 'b5', 'b6', 'b7', '停止', '閒置']
p = Plot([('', (-1.9, 2.3), [(0, 'LOW'), (1, 'HIGH')])], xr=(0, 12), ph=150, w=520)
pts = []
for i, b in enumerate(bits):
    pts += [(i, b), (i + 1, b)]
    p.note(0, i + 0.5, 1.95, names[i], GREY, 'middle', 12)
    if 1 <= i <= 10:
        p.note(0, i + 0.5, 1.3, str(b), INK, 'middle', 14)
p.curve(0, pts).span(0, 1, 2, -0.5, '104µs（9600 鮑率）').span(0, 1, 11, -1.25, '')
p.note(0, 6, -1.75, '10 個位元 ≈ 1.04ms', INK, 'middle')
ch.rep(1, p.save('15-uart-h', 'UART 送出字母 H 的波形：起始位元是 LOW，接著資料位元 b0 到 b7 依序是 0、0、0、1、0、0、1、0，最後停止位元是 HIGH') + '\n\n' + LAB('uart'))
abits = [0, 1, 1, 1, 1, 0, 0, 0, 0]           # 0x3C 的 7 個位址位元、W、ACK
p = Plot([('SCL', (0, 1.5), []), ('SDA', (0, 1.5), [])], xr=(0, 24), ph=40, w=520, left=58)
scl = [(0, 1), (2.2, 1), (2.2, 0)]
sda = [(0, 1), (1.4, 1), (1.4, 0)]
x, prev = 3, 0
for i, b in enumerate(abits):
    scl += [(x, 0), (x, 1), (x + 1, 1), (x + 1, 0)]
    if b != prev:
        sda += [(x - 0.5, prev), (x - 0.5, b)]
    prev = b
    p.note(1, x + 0.5, -0.75, ['A6', 'A5', 'A4', 'A3', 'A2', 'A1', 'A0', 'W', 'ACK'][i], GREY, 'middle', 11)
    p.note(0, x + 0.5, 1.2, str(b), INK, 'middle', 12)
    x += 2
scl += [(x, 0), (x, 1), (24, 1)]
sda += [(x + 0.8, 0), (x + 0.8, 1), (24, 1)]
p.curve(0, scl, ORANGE).curve(1, sda, BLUE)
p.note(1, 1.4, -0.75, 'START', RED, 'middle', 11).note(1, x + 0.8, -0.75, 'STOP', RED, 'middle', 11)
p.h += 18
ch.rep(2, p.save('15-i2c', 'I2C 寫入位址 0x3C 的波形：START 之後 SCL 打九個脈波，SDA 依序送出 0、1、1、1、1、0、0、寫入位元 0，第九個脈波時從機把 SDA 拉低當作 ACK，最後 STOP') +
       '\n\n- START：SCL 是 HIGH 的時候，SDA 往下掉。\n- 七個位址位元 0111100 就是 0x3C，接著的 W（0）表示寫入。\n- ACK：第九個脈波時，從機把 SDA 拉低，表示「我收到了」。\n- STOP：SCL 是 HIGH 的時候，SDA 往上升。')
ch.rep(3, '- 邏輯分析儀 CH0 → Arduino D1（TX）\n- 邏輯分析儀 GND → Arduino GND')
ch.rep(4, '- Arduino 5V → OLED VCC\n- Arduino GND → OLED GND\n- Arduino A4 → OLED SDA，同一點再接邏輯分析儀 CH0\n- Arduino A5 → OLED SCL，同一點再接邏輯分析儀 CH1\n- Arduino GND → 邏輯分析儀 GND')
ch.save()

# ---------------------------------------------------------------- 第 16 章　ESP32 與無線
ch = Chapter('electric', '16-ESP32與無線')
ch.rep(1, sch('16-level', divider_h('UNO 5V 訊號', '10kΩ', '10kΩ', 'GND', 'ESP32 輸入腳（這裡是 2.5V）'), 'UNO 的 5V 訊號經過兩顆 10kΩ 分壓，中間那一點 2.5V 接到 ESP32 的輸入腳') + '\n\n' + LAB('level'))
L_ = ['3V3', 'GND', 'GPIO 36', 'GPIO 39', 'GPIO 34 ★', 'GPIO 35', 'GPIO 32', 'GPIO 33', 'GPIO 25', 'GPIO 26', 'GPIO 27', 'GPIO 14', 'GPIO 12', 'GND', 'GPIO 13']
R_ = ['VIN', 'GND', 'GPIO 23', 'GPIO 22（SCL）', 'GPIO 21（SDA）', 'GPIO 19', 'GPIO 18 ★', 'GPIO 5', 'GPIO 17', 'GPIO 16', 'GPIO 4', 'GPIO 2 ★', 'GPIO 15', 'GND', '']
ch.rep(2, pinout(L_, R_, bottom='[EN]　USB　[BOOT]', title='ESP32').save('16-esp32', 'ESP32 DevKit V1 常用腳位：左排由上到下是 3V3、GND、GPIO 36、39、34、35、32、33、25、26、27、14、12、GND、13；右排是 VIN、GND、GPIO 23、22、21、19、18、5、17、16、4、2、15、GND；USB 孔在下面') +
       '\n\n- 3V3：3.3V 輸出（最多約 500mA）\n- VIN：5V 輸入（USB 供電時這裡有 5V）\n- GPIO 34、35、36（VP）、39（VN）：只能輸入\n- GPIO 34：★類比輸入預設\n- GPIO 18：★PWM 輸出預設\n- GPIO 21／22：I2C SDA／SCL（OLED）\n- GPIO 4：DHT11 預設\n- GPIO 2：★板上藍色 LED\n- GPIO 12：開機時必須是 LOW\n- EN、BOOT：板上的兩顆按鈕')
ch.rep(3, '- 電腦 USB → Micro USB 線 → ESP32 DevKit V1\n- GPIO 2 接著板上的藍色 LED（已內建，不用接）')
ch.rep(5, sch('16-led', lambda d: chain(d, 'ESP32 GPIO 2', R('220Ω'), LED(), 'GND'), 'GPIO 2 經 220Ω 和 LED 接 GND'))
M = modules([('DHT11', [('3V3', 'VCC', RED), ('GPIO 4', 'DATA', ORANGE), ('GND', 'GND', INK)]), ('OLED SSD1306', [('3V3', 'VCC', RED), ('GND', 'GND', INK), ('GPIO 21', 'SDA', BLUE), ('GPIO 22', 'SCL', YEL)])])
ch.rep(6, M.save('16-modules', 'ESP32 接 DHT11 和 OLED：DHT11 的 VCC 接 3V3、DATA 接 GPIO 4、GND 接 GND；OLED 的 VCC 接 3V3、GND 接 GND、SDA 接 GPIO 21、SCL 接 GPIO 22') +
       '\n\n裸元件版的 DHT11，要在 DATA 和 VCC 之間加一顆 10kΩ 上拉電阻。')
D = Dia(520, 190, 14)
D.box(210, 55, 110, 80, 'Broker\n（公布欄）', fill='#fff8c5', bold=True).box(20, 30, 100, 44, 'ESP32', fill='#ddf4ff', c=BLUE).box(20, 116, 100, 44, '手機', fill='#dafbe1', c=GREEN)
D.box(410, 30, 100, 44, '手機 App', fill='#dafbe1', c=GREEN).box(410, 116, 100, 44, 'ESP32', fill='#ddf4ff', c=BLUE)
D.line([(120, 52), (208, 80)], BLUE, 2, arrow='end').line([(120, 138), (208, 112)], GREEN, 2, arrow='end').line([(320, 80), (408, 52)], BLUE, 2, arrow='end').line([(320, 112), (408, 138)], GREEN, 2, arrow='end')
D.text(165, 20, '發布「教室/溫度 = 27.5」', BLUE, 12).text(165, 180, '發布「教室/風扇 = 開」', GREEN, 12).text(365, 20, '通知', BLUE, 12).text(365, 180, '通知', GREEN, 12)
ch.rep(7, D.save('16-mqtt', 'MQTT：ESP32 把溫度發布到 Broker，Broker 通知訂閱的手機 App；手機把風扇指令發布到 Broker，Broker 通知訂閱的 ESP32'))
ch.rep(8, '- UNO D9 → CH1 探棒尖端\n- UNO GND → CH1 鱷魚夾\n- ESP32 GPIO 2 → CH2 探棒尖端\n- ESP32 GND → CH2 鱷魚夾\n- UNO GND 和 ESP32 GND 要接在一起')
p = Plot([('CH1：UNO D9', (-2.6, 6), V5), ('CH2：ESP32 GPIO 2', (0, 6), [(0, '0V'), (3.3, '3.3V')])], xr=(0, 10), ph=80, w=460)
p.curve(0, [(0, 0), (0.6, 0)] + square(0.6, 10, 3.2, phase=0.6), ORANGE).curve(1, [(0, 0), (1.2, 0)] + square(1.2, 10, 3.2, hi=3.3, phase=1.2), BLUE).span(0, 0.6, 3.8, -0.8, '1 秒（一個週期）')
ch.rep(9, p.save('16-two-boards', '兩塊板子的方波：UNO D9 的高度是 5V，ESP32 GPIO 2 的高度只有 3.3V'))
ch.save()

# ---------------------------------------------------------------- 第 17 章　專題製作
ch = Chapter('electric', '17-專題製作')
D = Dia(520, 120, 15)
for i, s in enumerate(['問題', '規劃', '接線', '程式', '測試', '展示']):
    D.box(10 + i * 86, 20, 68, 40, s, fill='#fff8c5', bold=True)
    if i < 5:
        D.line([(78 + i * 86, 40), (94 + i * 86, 40)], INK, 2, arrow='end')
D.line([(388, 60), (388, 92), (130, 92), (130, 62)], RED, 2, arrow='end').text(259, 110, '測試不過就回頭改', RED, 14)
ch.rep(1, D.save('17-flow', '做專題的流程：問題、規劃、接線、程式、測試、展示；測試不過就回到規劃重新改'))


def f(d):
    divider_h('UNO 5V', 'LDR', '10kΩ', 'GND', 'UNO A0')(d)
    d.here = (0, -2.6); chain(d, 'UNO D9', R('220Ω'), LED('白色 LED'), 'GND')
ch.rep(2, sch('17-nightlight', f, '智慧夜燈：LDR 和 10kΩ 分壓接 A0；D9 經 220Ω 和白色 LED 接 GND'))
p = Plot([('LED 全暗，占空比 0%', (0, 6), V5), ('半亮，占空比約 50%', (-2.6, 6), V5), ('LED 全亮，占空比 100%', (0, 6), V5)], xr=(0, 7), ph=56, w=460)
p.curve(0, [(0, 0), (7, 0)]).curve(1, [(0, 0), (0.5, 0)] + square(0.5, 7, 2.04, phase=0.5), GREEN).curve(2, [(0, 5), (7, 5)], RED).span(1, 0.5, 2.54, -1.3, '約 2.04 ms（490 Hz）')
ch.rep(3, p.save('17-duty-3', '三種亮度的波形：全暗是一條 0V 的直線，半亮是占空比 50% 的方波，全亮是一條 5V 的直線'))
ch.rep(4, '![ESP32 接 DHT11 和 OLED 的接線](images/16-modules.svg)')
p = Plot([('SCL', (0, 1.5), []), ('SDA', (0, 1.5), [])], xr=(0, 24), ph=36, w=500)
p.curve(0, scl, ORANGE).curve(1, sda, BLUE)
x = 3
for i, s in enumerate(['0', '1', '1', '1', '1', '0', '0', 'W', 'A']):
    p.note(1, x + 0.5, -0.75, s, GREY, 'middle', 12); x += 2
p.note(1, 1.4, -0.75, 'S', RED, 'middle', 12)
p.h += 18
ch.rep(5, p.save('17-i2c', '邏輯分析儀抓到的 I2C 開頭：START 之後位址位元是 0111100，接著寫入位元和 ACK') + '\n\n解碼器會顯示：位址 0x3C，寫入，ACK。')


def f(d):
    lowside(d, 'ESP32 GPIO 18', '220Ω', '馬達', q='IRLZ44N\n（正面看：G D S）', vcc='電池盒 +4.5V', fet=True, pulldown='10kΩ', motor=True, diode='1N4007\n有條紋那端朝電池盒 ＋', gnd='電池盒 −\nESP32 GND')
ch.rep(6, sch('17-fan', f, 'ESP32 GPIO 18 經 220Ω 接 IRLZ44N 閘極，閘極用 10kΩ 下拉；馬達和 1N4007 接在汲極和電池盒 +4.5V 之間；源極接電池盒負極和 ESP32 GND') +
       '\n\n電池盒的負極一定要和 ESP32 的 GND 接在一起。')
p = Plot([('CH1 閘極（中速，占空比約 70%）', (-2.4, 4), [(0, '0V'), (3.3, '3.3V')]), ('CH2 汲極（和閘極相反）', (0, 5.4), [(0, '0V'), (4.5, '4.5V')])], xr=(0, 10), ph=76, w=480)
g = [(0, 0), (0.5, 0)] + square(0.5, 10, 3, hi=3.3, duty=0.7, phase=0.5)
p.curve(0, g, ORANGE).curve(1, [(x, 4.5 - y / 3.3 * 4.5) for x, y in g], BLUE).span(0, 0.5, 3.5, -1.3, '1 ms（1 kHz）')
ch.rep(7, p.save('17-gate-drain', '閘極和汲極的波形相反：閘極 HIGH 時 MOSFET 導通，汲極被拉到 0V') + '\n\n閘極 HIGH 時 MOSFET 導通，汲極被拉到 0V，所以兩條線剛好相反。')


def f(d):
    T(d, 'UNO D8（tone 方波 0–5V）'); d.add(R('10kΩ').right()); n = d.add(elm.Dot()); d.add(R('10kΩ').right()); T(d, 'GND', 'right')
    d.add(elm.Line().at(n.start).down().length(0.9)); m = d.add(elm.Dot()); d.add(elm.Line().right().length(1)); T(d, 'ESP32 GPIO 34（0–2.5V）', 'right', color=RED)
    d.add(elm.Line().at(m.start).down().length(0.9)); d.add(elm.Line().right().length(1)); T(d, '示波器 CH1 探棒（比對用）', 'right', color=ORANGE)
ch.rep(8, sch('17-mini-scope', f, 'UNO D8 的方波經兩顆 10kΩ 分壓，中間那一點接 ESP32 GPIO 34，也接示波器 CH1') + '\n\nUNO GND、ESP32 GND、示波器鱷魚夾三個要接在一起。')
p = Plot([('序列繪圖器畫面（示意）', (-1.3, 3), [(0, '0V'), (2.5, '2.5V')])], xr=(0, 10), ph=90, w=460)
p.curve(0, [(0, 0), (0.7, 0)] + square(0.7, 10, 2.4, hi=2.5, phase=0.7)).span(0, 0.7, 3.1, -0.4, '大約 50 個點 ＝ 一個週期')
ch.rep(9, p.save('17-plotter', '序列繪圖器上的方波：高的地方約 2.5V，低的地方約 0V，一個週期大約 50 個點'))
ch.rep(10, '- UNO D2 → 按鈕 1 → GND\n- UNO D3 → 按鈕 2 → GND\n- UNO D4 → 按鈕 3 → GND\n- UNO D9 → 220Ω → 紅 LED → GND（對應按鈕 1）\n- UNO D10 → 220Ω → 綠 LED → GND（對應按鈕 2）\n- UNO D11 → 220Ω → 藍 LED → GND（對應按鈕 3）\n- UNO D8 → 蜂鳴器 ＋；蜂鳴器 − → GND\n\n三顆按鈕都用內建上拉：沒按 ＝ HIGH，按下 ＝ LOW。')
p = Plot([('CH0 紅 LED', (0, 1.5), []), ('CH3 按鈕 1', (-1.3, 1.5), [])], xr=(0, 10), ph=44, w=480)
p.curve(0, [(0, 0), (2.4, 0), (2.4, 1), (7.4, 1), (7.4, 0), (10, 0)], RED).curve(1, [(0, 1), (6.6, 1), (6.6, 0), (6.8, 0), (6.8, 1), (6.95, 1), (6.95, 0), (10, 0)], BLUE)
p.span(1, 2.4, 6.6, -0.5, '反應時間')
ch.rep(11, p.save('17-reaction', '反應時間：上面是紅 LED 亮起，下面是按鈕被按下，兩個邊緣之間的時間就是反應時間') + '\n\n從燈亮到按下的這一段就是反應時間，用游標量。')
ch.rep(12, '| 段落 | 要寫什麼 |\n|---|---|\n| 1. 題目與一句話說明 | 例：「智慧夜燈：天暗自動漸亮的 LED 燈」 |\n| 2. 問題 | 誰、在什麼情況、需要什麼 |\n| 3. 規劃 | 輸入 → 處理 → 輸出 表格，加上材料清單 |\n| 4. 接線圖 | 電路圖或手繪，標清楚每個腳位 |\n| 5. 程式說明 | 不要貼全部程式，只貼最關鍵的 5–10 行並解釋 |\n| 6. 測試與量測數據 | ★至少一張示波器或邏輯分析儀的畫面（拍照）；★至少一張填好的量測表格；★程式設定值和儀器量測值的比較 |\n| 7. 遇到的問題與解法 | 列 2–3 個真的卡住過的地方 |\n| 8. 延伸與反思 | 如果有更多時間會改什麼 |')
ch.save()

# ---------------------------------------------------------------- 附錄 B
ch = Chapter('electric', 'appendix-B')
ch.rep(1, sch('b-divider', divider_h('Vin', 'R1', 'R2', 'GND', 'Vout'), '分壓器：Vin 經 R1、R2 串聯到 GND，Vout 在中間'))
D = Dia(520, 90, 16)
for i, s in enumerate(['p', 'n', 'µ', 'm', '（1）', 'k', 'M']):
    D.box(8 + i * 74, 26, 50, 36, s, fill='#fff8c5', bold=True)
    if i < 6:
        D.line([(60 + i * 74, 38), (80 + i * 74, 38)], GREEN, 2, arrow='end').line([(80 + i * 74, 52), (60 + i * 74, 52)], RED, 2, arrow='end')
D.text(260, 16, '往右一格 ×1000', GREEN, 13).text(260, 82, '往左一格 ÷1000', RED, 13)
ch.rep(2, D.save('b-prefix', '單位字首的階梯：p、n、µ、m、1、k、M，每往右一格乘以 1000，每往左一格除以 1000'))
ch.save()

# ---------------------------------------------------------------- 附錄 C
ch = Chapter('electric', 'appendix-C')


def bands(n, labels, alt, name):
    D = Dia(480, 130, 13)
    D.line([(20, 50), (460, 50)], GREY, 3).box(110, 24, 260, 52, r=24, fill='#9ecbff' if n == 5 else '#e8d3a2')
    xs = [135, 195, 255, 335] if n == 4 else [125, 175, 225, 275, 340]
    cols = ['#f2cc60', '#8250df', '#d1242f', '#c9a227'] if n == 4 else ['#f2cc60', '#8250df', '#1b1b1b', '#7a4a21', '#7a4a21']
    for x, c, l in zip(xs, cols, labels):
        D.box(x, 25, 16, 50, r=0, fill=c, sw=1).text(x + 8, 96, l[0]).text(x + 8, 114, l[1], GREY, 12)
    return D.save(name, alt)
ch.rep(1, bands(4, [('第 1 環', '數字'), ('第 2 環', '數字'), ('第 3 環', '倍數'), ('第 4 環', '誤差（金色）')], '四環電阻：前兩環是數字，第三環是倍數，第四環是誤差', 'c-4band') +
       '\n\n讀法：把「金色（或銀色）那一環」放右邊，從左邊讀起。圖上這顆是黃、紫、紅、金：4、7，補 2 個 0，也就是 4.7kΩ ±5%。\n\n' + LAB('colorcode'))
ch.rep(2, bands(5, [('第 1 環', '數字'), ('第 2 環', '數字'), ('第 3 環', '數字'), ('第 4 環', '倍數'), ('第 5 環', '誤差（棕＝±1%）')], '五環電阻：前三環是數字，第四環是倍數，第五環是誤差', 'c-5band') +
       '\n\n讀法：前三環是三位數字，第四環是倍數。誤差環通常離其他環遠一點。圖上這顆是黃、紫、黑、棕、棕：470，補 1 個 0，也就是 4.7kΩ ±1%。')
ch.rep(3, '| 1.0 | 1.2 | 1.5 | 1.8 | 2.2 | 2.7 | 3.3 | 3.9 | 4.7 | 5.6 | 6.8 | 8.2 |\n|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|')
D = Dia(360, 200, 14)
D.path('M130 96V58a50 50 0 0 1 100 0V96z', INK, 2.5, '#ffd8d3').path('M118 96H232V112H118z', INK, 2.5, '#ffb1a8')
D.line([(160, 112), (160, 186)], GREY, 4).line([(204, 112), (204, 160)], GREY, 4)
D.text(150, 180, '長腳（＋）', anchor='end').text(214, 158, '短腳（－）', anchor='start').line([(92, 104), (116, 104)], RED, 1.5, arrow='end').text(86, 96, '側邊有小平面', RED, 12, 'end').text(86, 112, '的那邊是（－）', RED, 12, 'end')
ch.rep(4, D.save('c-led', 'LED 的腳位：長腳是正極，短腳是負極；塑膠殼底部側邊有個小平面的那一邊是負極'))
ch.rep(5, '![2N2222 的腳位：平面朝自己時，由左到右是 E 射極、B 基極、C 集極](images/09-to92.svg)\n\n平的那一面朝自己，腳朝下。')
ch.rep(6, '![IRLZ44N 的腳位：印字那面朝自己時，由左到右是 G 閘極、D 汲極、S 源極](images/09-irlz44n.svg)\n\n金屬散熱片在背面，有字的那一面朝自己。')
ch.rep(7, '![二極體實體：有線（色環）的那一端是陰極](images/08-packages.svg)\n\n![二極體符號：電流只能從陽極流向陰極](images/08-diode.svg)\n\n電流只能從陽極（＋）流到陰極（色環那一端）。電路符號的三角形尖端指的方向，就是色環那一端。')
ch.rep(8, '![飛輪二極體：1N4007 和線圈並聯，陰極（白線）朝上接電源](images/07-flyback.svg)\n\n圖上的線圈換成馬達或繼電器線圈也一樣：色環朝上接 +V，下面接到 2N2222 的 C。')
ch.rep(9, modules([('SG90', [('Arduino D9', '橘（或黃）：訊號', ORANGE), ('5V（電源）', '紅', RED), ('GND', '棕（或黑）', '#7a4a21')])]).save('c-sg90', 'SG90 的三條線：橘或黃是訊號，紅是 5V，棕或黑是 GND'))


def part(name, pins, w=64, alt='', fname='', note_=''):
    n = len(pins)
    D = Dia(360, 190, 14)
    bw = max(120, n * w)
    x0 = 180 - bw / 2
    D.box(x0, 20, bw, 80, name, fill='#ddf4ff', c=BLUE, bold=True)
    for i, (a, b) in enumerate(pins):
        x = x0 + bw / (n + 1) * (i + 1)
        D.line([(x, 100), (x, 132)], GREY, 4).text(x, 152, a, bold=True).text(x, 172, b, GREY, 12)
    return D.save(fname, alt)
ch.rep(10, part('DHT11（格子面朝自己）', [('VCC', '（＋）'), ('DATA', '訊號'), ('NC', '不接'), ('GND', '（－）')], 64, '四腳裸件 DHT11：格子面朝自己，由左到右是 VCC、DATA、NC 不接、GND', 'c-dht11-4') +
       '\n\nDATA 和 VCC 之間要接一顆 4.7 kΩ–10 kΩ 上拉電阻。')
ch.rep(11, part('DHT11 模組', [('＋', 'VCC'), ('out', 'DATA'), ('－', 'GND')], 64, '三腳模組版 DHT11：常見的順序是 ＋、out、－', 'c-dht11-3') + '\n\n順序各家不同！一定要看板子上的印字。')
D = Dia(360, 220, 14)
D.box(60, 14, 240, 196, r=8, fill='#1f2933').box(84, 78, 192, 110, '128×64', fill='#0d1117', c='#58a6ff', tc='#58a6ff')
for i, s in enumerate(['GND', 'VCC', 'SCL', 'SDA']):
    D.circle(108 + i * 48, 34, 6, '#f2cc60', '#f2cc60').text(108 + i * 48, 62, s, '#fff', 13)
ch.rep(12, D.save('c-oled', 'SSD1306 OLED 模組：上排四個腳位，大部分模組由左到右是 GND、VCC、SCL、SDA') + '\n\n大部分模組是這個順序，但還是要看板子上的印字。')
ch.rep(13, '![Arduino UNO 的配置](images/12-uno.svg)\n\n- 上排是數位腳位，從右到左是 D0（RX）、D1（TX）、D2 … D13，再過去是 GND、AREF、SDA、SCL。有 ~ 的腳位（3、5、6、9、10、11）可以輸出 PWM。\n- 板上標著 L 的小 LED 接在 D13。\n- 下排左邊是電源區：IOREF、RST、3V3、5V、GND、GND、VIN。\n- 下排右邊是類比輸入 A0–A5，其中 A4 也是 SDA、A5 也是 SCL。\n- 板子左側：上面是 USB-B 接口（方頭），下面是電源孔（7–12V）。')
L2 = ['EN（重置）', 'GPIO36（VP）', 'GPIO39（VN）', 'GPIO34', 'GPIO35', 'GPIO32', 'GPIO33', 'GPIO25', 'GPIO26', 'GPIO27', 'GPIO14', 'GPIO12', 'GPIO13', 'GND', 'VIN']
R2 = ['GPIO23', 'GPIO22 ＝ SCL', 'GPIO1（USB TX，不要用）', 'GPIO3（USB RX，不要用）', 'GPIO21 ＝ SDA', 'GPIO19', 'GPIO18（LED 備用腳）', 'GPIO5', 'GPIO17（TX2）', 'GPIO16（RX2）', 'GPIO4（DHT11 用）', 'GPIO2 ＝ 板上藍色 LED', 'GPIO15', 'GND', '3.3 V 輸出']
ch.rep(14, pinout(L2, R2, top='天線區（朝上）', bottom='[EN]　Micro-USB　[BOOT]', w=560).save('c-esp32', 'ESP32 DevKit V1 三十腳版的腳位：天線朝上時，左排由上到下是 EN、GPIO36、39、34、35、32、33、25、26、27、14、12、13、GND、VIN；右排是 GPIO23、22、1、3、21、19、18、5、17、16、4、2、15、GND、3.3V') +
       '\n\nGPIO34、35、36（VP）、39（VN）只能輸入。')
ch.save()

# ---------------------------------------------------------------- 附錄 E、G（只改文字）
ch = Chapter('electric', 'appendix-E')
ch.sub('**把接線畫成 ASCII 圖，程式印出來，拿給同學或老師看。**', '**把接線畫成電路圖（手繪或用附錄 G 的文字寫法），程式印出來，拿給同學或老師看。**')
ch.save()
ch = Chapter('electric', 'appendix-G')
ch.sub('''本書的電路圖有兩種畫法：

1. **文字示意圖**（ASCII 圖）：用鍵盤打得出來的符號畫，例如 `──[ 220Ω ]──►|── GND`。好處是和接線說明放在一起，一眼看出誰接誰。
2. **麵包板接線圖**：彩色的實物圖，照著插就對了。

但是你以後查資料、看零件說明書、看別人的電路，會遇到**標準電路符號**。下面這張圖把三者對照起來：每格左上是零件名稱，右上是本書 ASCII 圖的寫法，中間是標準符號。''',
       '''本書的電路有兩種圖：

1. **電路圖**：用標準電路符號畫，一眼看出誰接誰。你以後查資料、看零件說明書、看別人的電路，遇到的也是這種符號。
2. **麵包板接線圖**：彩色的實物圖，照著插就對了。

另外還有一種**文字寫法**：用鍵盤打得出來的符號畫，例如 `──[ 220Ω ]──►|── GND`。寫筆記、傳訊息問同學、問 AI 的時候很好用；習題要你「畫出電路圖」時，手繪或用文字寫法都可以。下面這張圖把它們對照起來：每格左上是零件名稱，右上是文字寫法，中間是標準符號。''')
ch.sub('## 怎麼讀本書的 ASCII 圖', '## 文字寫法對照表')
ch.sub('| 本書寫法 | 意思 | 標準符號怎麼畫 | 備註 |', '| 文字寫法 | 意思 | 標準符號怎麼畫 | 備註 |')
ch.sub('本書 ASCII 圖的 `┼` 一律代表相接', '文字寫法的 `┼` 一律代表相接')
ch.sub('| 「線圈」、`[ 1mH ]` | 電感 | 一串半圓 | 本書多用文字標示 |', '| 「線圈」、`[ 1mH ]` | 電感 | 一串半圓 | 線圈、馬達、繼電器都算 |')
ch.sub('看到 `►|`、`+`、`−`、E/B/C 就停下來確認方向。', '看到二極體的三角形、`+`、`−`、E/B/C 就停下來確認方向。')
ch.save()

# ---------------------------------------------------------------- 附錄 D
ch = Chapter('electric', 'appendix-D')
ch.rep(1, '![探棒補償的三種方波：補償正確時角落方正；補償過度時角落有尖角；補償不足時角落圓圓的](images/06-compensation.svg)\n\n圖上的「過補償」就是補償過度（尖角），「欠補償」就是補償不足（圓角）。')
D = Dia(520, 200, 14)
D.box(20, 20, 130, 150, fill='#eaeef2').text(85, 14, '邏輯分析儀', bold=True)
for i, (s, t, c) in enumerate([('CH0', '要看的訊號 1', ORANGE), ('CH1', '要看的訊號 2', BLUE), ('CH2', '', GREY), ('GND', 'GND　← 沒接這條什麼都看不到', INK)]):
    y = 48 + i * 34
    D.dot(126, y, c, 6).text(110, y + 5, s, anchor='end')
    if t:
        D.line([(132, y), (300, y)], c, 2.5).text(308, y + 5, t, c if c != INK else RED, 13, 'start')
D.line([(85, 170), (85, 188)], GREY, 3).text(100, 192, 'USB → 電腦', GREY, 13, 'start').text(410, 14, 'Arduino / ESP32 / 麵包板', bold=True)
ch.rep(2, D.save('d-la', '邏輯分析儀接線：CH0、CH1 接要看的訊號，GND 一定要接到電路的 GND，USB 接電腦'))
ch.save()
