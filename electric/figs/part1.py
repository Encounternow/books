#!/usr/bin/env python3
"""《動手玩電》前言、第 1–3 章的圖。用法：python3 electric/figs/part1.py [--apply]"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / 'tools'))
from figlib import *

# ---------------------------------------------------------------- 前言
ch = Chapter('electric', '00-前言')
ch.rep(1, sch('00-notation', lambda d: chain(d, 'Arduino D9', R('220Ω'), LED(), 'GND'), '電路圖範例：Arduino D9 經過 220Ω 電阻和 LED 接到 GND'))
ch.sub('本書的電路圖用文字符號畫，看起來像這樣：', '本書的電路圖用標準的電路符號畫，看起來像這樣：')
ch.sub('`──` 是導線，`[ 220Ω ]` 是電阻，`►|` 是 LED 或二極體（箭頭方向是電流可以流的方向），`GND` 是接地（電路的「零點」）。每個實驗的文字圖下面還會有一張彩色的**麵包板接線圖**，照著插就可以。這些符號和正式的電路符號怎麼對照，請看**附錄 G**。',
       '直線是導線，鋸齒是電阻，三角形加一條線是 LED 或二極體（三角形尖的方向是電流可以流的方向），`GND` 是接地（電路的「零點」）。每個實驗的電路圖下面還會有一張彩色的**麵包板接線圖**，照著插就可以。每個符號代表什麼零件，請看**附錄 G**。\n\n有黃色邊條、寫著「動手試」的方塊是**互動圖**：拉滑桿、按按鈕，圖和數字會跟著變。先猜結果再動手，比直接看答案記得久。')
p = Plot([('', (0, 6), [(0, '0V'), (5, '5V')])], xr=(0, 10), ph=90, w=440)
p.curve(0, [(0, 0), (1, 0)] + square(1, 10, 3.6, phase=1)).save('00-square', '示波器看到的方波：電壓在 0V 和 5V 之間來回跳')
ch.rep(2, '![示波器看到的方波：電壓在 0V 和 5V 之間來回跳](images/00-square.svg)')
bits = [1, 0, 0, 0, 0, 1, 0, 0, 1, 0, 1, 1]          # 閒置、起始、H=0x48 由低位先送 0,0,0,1,0,0,1,0、停止、閒置
p = Plot([('CH0（TX）', (0, 1.5), [(0, '0'), (1, '1')])], xr=(0, 12), ph=60, w=520, xl='時間')
pts = []
for i, b in enumerate(bits):
    pts += [(i, b), (i + 1, b)]
p.curve(0, pts)
for i, s in enumerate(['', '起始', '0', '0', '0', '1', '0', '0', '1', '0', '停止', '']):
    p.note(0, i + 0.5, 1.22, s, GREY, 'middle')
p.save('00-uart', "邏輯分析儀看到的 UART 波形：起始位元、八個資料位元 00010010（低位先送）、停止位元，解出來是字母 H")
ch.rep(3, "![邏輯分析儀看到的 UART 波形，解出來是字母 H](images/00-uart.svg)\n\n這八個位元是低位先送：0、0、0、1、0、0、1、0，倒過來讀是 0100 1000，也就是字母 `H`。")
ch.save()

# ---------------------------------------------------------------- 第 1 章
ch = Chapter('electric', '01-電是什麼')
ch.rep(1, LAB('loop'))
ch.rep(2, LAB('breadboard') + '\n\n**不確定哪些孔相連？用三用電表量就知道。** 把旋鈕轉到蜂鳴檔（有喇叭圖案的那一檔），兩支測棒各碰一個孔裡的金屬。測棒太粗插不進孔裡，就在兩個孔各插一條杜邦線，測棒碰線露出來的金屬頭。**嗶一聲就是相連，沒聲音就是不相連。** 每一塊麵包板的電源軌不一定一樣（有的整條相通，有的在中間斷開），所以新的板子先量一次最保險。上面的互動圖切到「用三用電表量兩個孔」可以先練習；蜂鳴檔的完整步驟在本章後面「用儀器看看」。')


def f(d):
    b = d.add(elm.Battery().up().reverse().length(3).label('9V', loc='bot'))
    d.add(R('1kΩ').right().length(2.4)); a = d.add(elm.Dot())
    d.add(elm.LED().right().length(3).label('LED', loc='bot')); k = d.add(elm.Dot())
    d.add(elm.Line().right().length(0.8)); d.add(elm.Line().down().toy(b.start)); d.add(elm.Line().left().tox(b.start))
    # 電表畫在 LED 上方，兩條測棒線各自接到 LED 的一端
    d.add(elm.Line().at(a.start).up().length(1.7).color(RED)); d.add(elm.MeterV().right().tox(k.start).label('三用電表（V⎓ 20 檔）'))
    d.add(elm.Line().down().toy(k.start))
    tag(d, a.start.x - 0.25, a.start.y + 1.4, '紅棒', RED, 14, 'right'); tag(d, k.start.x + 0.25, k.start.y + 1.4, '黑棒', INK, 14)
ch.rep(3, '**量電壓：電表「跨」在兩點之間，不用拆電路。**\n\n' + sch('01-volt', f, '量電壓：三用電表跨在 LED 的兩端，紅棒在電阻那一側，黑棒在另一側', unit=2.4) + '\n\n這樣量的是 LED 兩端的電壓。')


def f(d):
    b = d.add(elm.Battery().up().reverse().label('9V', loc='bot'))
    d.add(R('1kΩ').right()); MET('A', '三用電表 A⎓ 20m（mA 孔）')(d); d.add(LED().right())
    d.add(elm.Line().down().toy(b.start)); d.add(elm.Line().left().tox(b.start))
ch.rep(4, '**量電流：電表「串」在電路中間，所有電流都要流過電表。**\n\n' + sch('01-amp', f, '量電流：把電阻和 LED 之間切開，三用電表補在中間', unit=2.2) + '\n\n電阻和 LED 之間切開，電表補上去。')

D = Dia(520, 170)
D.box(40, 50, 150, 44, 'AA（1.5V）', r=6).box(190, 62, 10, 20, r=2, fill=INK)
D.text(28, 78, '＋', anchor='end').text(214, 78, '－', anchor='start')
D.text(115, 28, '3 號電池（單顆）', bold=True)
D.line([(55, 135), (55, 98)], RED, 2, arrow='end').text(55, 155, '紅棒', RED)
D.line([(195, 135), (195, 98)], INK, 2, arrow='end').text(195, 155, '黑棒')
D.text(390, 28, '9V 電池（接上電池扣）', bold=True)
D.box(330, 44, 120, 50, '9V', r=6)
D.line([(365, 94), (365, 112)], RED, 3).line([(415, 94), (415, 112)], INK, 3)
D.text(365, 128, '紅線＝＋', RED, 13).text(415, 128, '黑線＝－', INK, 13, 'start') if False else None
D.text(352, 126, '紅線＋', RED, 13, 'end').text(428, 126, '黑線－', INK, 13, 'start')
D.line([(365, 160), (365, 116)], RED, 2, arrow='end').text(352, 160, '紅棒', RED, anchor='end')
D.line([(415, 160), (415, 116)], INK, 2, arrow='end').text(428, 160, '黑棒', anchor='start')
ch.rep(5, D.save('01-battery', '量電池電壓：紅棒碰正極、黑棒碰負極。3 號電池凸起那端是正極；9V 電池扣紅線是正、黑線是負'))
ch.rep(6, sch('01-led', lambda d: chain(d, '9V 電池扣紅線', R('1kΩ'), LED('LED\n長腳　短腳'), '9V 電池扣黑線'), '電路圖：9V 電池紅線、1kΩ 電阻、LED、9V 電池黑線串成一圈'))
ch.rep(7, sch('01-led-amp', lambda d: chain(d, '電池扣紅線', R('1kΩ'), MET('A', '三用電表 A⎓ 20m'), LED(), '電池扣黑線'),
                  '電路圖：電阻和 LED 之間串進三用電表量電流'))
ch.sub('用 ASCII 畫出電路圖', '畫出電路圖（手繪，或用附錄 G 的文字寫法）')
ch.rep(8, sch('01-button', lambda d: chain(d, '9V 紅線', BTN(), R('1kΩ'), LED(), '9V 黑線'), '電路圖：按鈕、1kΩ 電阻、LED 串聯'))
ch.save()

# ---------------------------------------------------------------- 第 2 章
ch = Chapter('electric', '02-電阻與歐姆定律')
ch.rep(1, LAB('colorcode'))
D = Dia(260, 130, 22)
D.path('M130 8L244 122H16z', INK, 2.5, '#fff8c5').line([(73, 65), (187, 65)], INK, 2.5).line([(130, 65), (130, 122)], INK, 2.5)
D.text(130, 52, 'V', bold=True).text(92, 104, 'I', bold=True).text(168, 104, 'R', bold=True)
ch.rep(2, D.save('02-triangle', '歐姆定律三角形：V 在上面，I 和 R 並排在下面') +
       '\n\n遮住你想求的那一個，剩下的兩個怎麼擺，就怎麼算：\n\n- 求 V：V ＝ I × R（遮住 V，剩下 I 和 R 並排 → 相乘）\n- 求 I：I ＝ V ÷ R（遮住 I，剩下 V 在 R 上面 → 相除）\n- 求 R：R ＝ V ÷ I（遮住 R，剩下 V 在 I 上面 → 相除）\n\n' + LAB('ohm'))
ch.rep(3, '電阻插在麵包板上，兩隻腳跨不同列：')
ch.rep(4, sch('02-led-r', lambda d: chain(d, 'Arduino 5V', R('R'), LED('LED\n長腳　短腳'), 'Arduino GND'), '電路圖：Arduino 5V、電阻 R、LED、Arduino GND 串聯'))
ch.rep(5, sch('02-amp', lambda d: chain(d, '電源＋', R('1kΩ'), MET('A', '電表 A⎓ 20m'), '電源－'),
                  '電路圖：電源正極、1kΩ 電阻、三用電表（電流檔）、電源負極串聯'))
ch.save()

# ---------------------------------------------------------------- 第 3 章
ch = Chapter('electric', '03-串聯與並聯')


def f(d):
    es = chain(d, '＋', R('R1'), R('R2'), '－')
    d.add(elm.Arrow().at((es[1].start.x, es[1].start.y - 0.6)).right().tox(es[2].end).color(RED).label('I', loc='bot', color=RED))
ch.rep(1, '**串聯：**\n\n' + sch('03-series', f, '串聯：R1 和 R2 頭尾相接，同一個電流流過兩顆電阻') + '\n\n同一個電流 I 流過 R1 和 R2。')
ch.rep(2, '**並聯：**\n\n' + sch('03-parallel', lambda d: par(d, '＋', [[R('R1')], [R('R2')]], '－'), '並聯：R1 和 R2 的兩端分別接在一起') +
       '\n\nR1 和 R2 的兩端都接在同樣的兩個點上，電壓相同。\n\n' + LAB('serpar'))


def f(d):
    o = par(d, 'I總', [[R('330Ω'), LED('紅', RED)], [R('330Ω'), LED('綠', GREEN)]], 'I總 ＝ I1 ＋ I2 ＝ 17.5 mA', gap=2.0)
    tag(d, o[0][0].start.x, o[0][0].start.y - 0.55, 'I1 ＝ 9 mA', RED); tag(d, o[1][0].start.x, o[1][0].start.y - 0.55, 'I2 ＝ 8.5 mA', GREEN)
ch.rep(3, sch('03-kcl', f, '兩條並聯支路：紅光 LED 那條流 9 mA，綠光 LED 那條流 8.5 mA，合起來 17.5 mA'))


def f(d):
    T(d, '5V'); d.add(R('R1 = 1kΩ').right()); n = d.add(elm.Dot()); d.add(R('R2 = 4.7kΩ').right()); T(d, 'GND', 'right')
    d.add(elm.Line().at(n.start).down().length(0.8)); T(d, '這一點的電壓？', 'bot', color=RED)
ch.rep(4, sch('03-div-q', f, '5V 經過 1kΩ 和 4.7kΩ 串聯到 GND，問中間那一點的電壓'))


def divider(top, r1, r2, out, gnd='GND'):
    def f(d):
        T(d, top, 'top'); d.add(R(r1).down()); n = d.add(elm.Dot()); d.add(R(r2).down()); d.add(elm.Ground())
        d.add(elm.Line().at(n.start).right().length(1.2)); T(d, out, 'right')
    return f
ch.rep(5, sch('03-divider', divider('V_in', 'R1', 'R2', 'V_out'), '分壓電路：V_in 經過 R1、R2 串聯到 GND，V_out 從兩顆電阻中間拉出來') + '\n\n' + LAB('divider'))


def f(d):
    p = d.add(elm.Potentiometer().right().length(3))
    d.add(elm.Dot(open=True).at(p.start).label('腳 1', loc='left')); d.add(elm.Dot(open=True).at(p.end).label('腳 3', loc='right'))
    d.add(elm.Line().at(p.tap).up().length(0.6)); d.add(elm.Dot(open=True).label('腳 2（中間腳）', loc='top'))
ch.rep(6, sch('03-pot', f, '可變電阻的符號：腳 1 到腳 3 是一條固定的電阻，腳 2 是在上面滑動的接點') +
       '\n\n- 腳 1 到腳 3：固定 10kΩ。\n- 腳 2（中間腳）：滑動接點，轉旋鈕時它在電阻條上滑動。')


def f(d):
    T(d, 'Arduino 5V'); d.add(R('R1 = 10kΩ').right()); n = d.add(elm.Dot()); d.add(R('R2 = 10kΩ').right()); T(d, 'Arduino GND', 'right')
    d.add(elm.Line().at(n.start).down().length(0.8)); T(d, 'V_out（量這裡對 GND 的電壓）', 'bot', color=RED)
ch.rep(7, sch('03-div-fixed', f, '兩顆 10kΩ 串聯在 Arduino 5V 和 GND 之間，V_out 在中間'))


def f(d):
    T(d, 'Arduino 5V', 'top'); p = d.add(elm.Potentiometer().down().length(3).flip()); tag(d, p.start.x - 0.5, p.start.y - 1.5, '10kΩ 可變電阻', align='right', fs=14); d.add(elm.Ground().label('Arduino GND', loc='right', ofst=(0.5, -0.1)))
    d.add(elm.Line().at(p.tap).right().length(1)); T(d, '腳 2 → V_out（量這裡）', 'right', color=RED)
ch.rep(8, sch('03-div-pot', f, '可變電阻腳 1 接 5V、腳 3 接 GND，中間腳 2 是 V_out'))
ch.rep(9, sch('03-par-led', lambda d: par(d, 'Arduino 5V', [[R('330Ω'), LED('紅', RED)], [R('330Ω'), LED('綠', GREEN)]], 'Arduino GND', gap=2.0),
                  '正確接法：紅光和綠光 LED 各自串一顆 330Ω，再並聯到 5V 和 GND'))
ch.rep(10, sch('03-ser-led', lambda d: chain(d, '9V 紅線', R('330Ω'), LED('紅', RED), LED('綠', GREEN), LED('藍', BLUE), '9V 黑線'),
                   '9V 經過 330Ω 和紅、綠、藍三顆 LED 串聯') + '\n\n每顆 LED 的長腳都朝向電阻那一側。')
ch.rep(11, '| 位置 | 對 GND 的電壓 | 和前一點的差 |\n|---|---|---|\n| 電池正極 | 9.0V | — |\n| 電阻後 | 4.2V | 掉了 4.8V（電阻吃掉的） |\n| 紅 LED 後 | 2.2V | 掉了 2.0V（紅 LED 吃掉的） |\n| 綠 LED 後 | 0.0V | 掉了 2.2V（綠 LED 吃掉的）＝ GND |')
p = Plot([('', (0, 5.6), [(0, '0V'), (2.5, '2.5V'), (5, '5V')])], xr=(0, 10), ph=120, w=440)
p.curve(0, [(0, 5), (10, 5)], BLUE).curve(0, [(0, 2.5), (10, 2.5)], GREEN)
p.note(0, 5.2, 4.3, '← 轉到一端', BLUE).note(0, 5.2, 1.8, '← 轉到中間', GREEN)
ch.rep(12, p.save('03-dc-line', '示波器上是一條水平線：可變電阻轉到一端時在 5V，轉到中間時在 2.5V'))


def f(d):
    T(d, '9V 紅線'); p = d.add(elm.Potentiometer().right().length(2.6).label('可變電阻\n腳 1　　　腳 3（不接）', loc='bot', fontsize=13))
    d.add(elm.Line().at(p.tap).up().length(0.5)); d.add(elm.Line().right().length(1.6).label('腳 2', loc='top'))
    d.add(R('330Ω').right()); d.add(LED('紅', RED).right()); T(d, '9V 黑線', 'right')
ch.sub('畫出 ASCII 電路圖，說明可變電阻的哪兩隻腳要用', '畫出電路圖（手繪，或用附錄 G 的文字寫法），說明可變電阻的哪兩隻腳要用')
ch.rep(13, sch('03-pot-dim', f, '9V 紅線接可變電阻腳 1，腳 2 出來串 330Ω 和紅光 LED 回到 9V 黑線，腳 3 不接'))
ch.save()
