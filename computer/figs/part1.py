#!/usr/bin/env python3
"""《電腦裡面在做什麼》的圖。用法：python3 computer/figs/part1.py"""
import sys, pathlib, math
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / 'tools'))
from figlib import *

setbook('computer')
SOFT, SKY, PINK, MINT, LILAC, GREYF = '#fff8c5', '#ddf4ff', '#ffd8d3', '#dafbe1', '#ecdcff', '#f6f8fa'


def gate(D, kind, x, y, w=54, h=40, fill=SKY):
    """畫一個邏輯閘，左上角 (x, y)。回傳 (上輸入, 下輸入, 輸出) 三個接點"""
    m = y + h / 2
    if kind == 'NOT':
        D.path(f'M{x} {y + 4}L{x + w - 12} {m}L{x} {y + h - 4}z', INK, 2, fill).circle(x + w - 7, m, 5, fill='#fff', sw=2)
        return (x, m), (x, m), (x + w - 2, m)
    bub = kind in ('NAND', 'NOR'); base = kind.replace('N', '', 1) if bub else kind
    ww = w - (10 if bub else 0)
    if base == 'AND':
        D.path(f'M{x} {y}H{x + ww - h/2}A{h/2} {h/2} 0 0 1 {x + ww - h/2} {y + h}H{x}z', INK, 2, fill)
    else:
        D.path(f'M{x} {y}Q{x + ww*0.55} {y} {x + ww} {m}Q{x + ww*0.55} {y + h} {x} {y + h}Q{x + 12} {m} {x} {y}z', INK, 2, fill)
        if base == 'XOR':
            D.path(f'M{x - 7} {y}Q{x + 5} {m} {x - 7} {y + h}', INK, 2)
    if bub:
        D.circle(x + ww + 5, m, 5, fill='#fff', sw=2)
    dx = 0 if base == 'AND' else 5
    return (x + dx, y + h * 0.28), (x + dx, y + h * 0.72), (x + w, m)


def bits(D, x, y, s, cw=26, fill='#fff', hi=None, fs=14):
    """畫一排位元格子"""
    for i, ch in enumerate(s):
        D.box(x + i * cw, y, cw, cw, ch, fill=(hi if hi and ch == '1' else fill), r=3, fs=fs, sw=1.5, bold=True)


# ---------------------------------------------------------------- 第 1 章
arch('01-layers', '電腦是一層一層疊起來的', [N('你看到的：App、遊戲、網頁（第 12 章）', SOFT, bold=True), N('作業系統：管理所有程式和硬體（第 11 章）', GREYF), N('機器語言：處理器看得懂的指令（第 8 章）', LILAC), N('處理器和記憶體（第 6、7、9 章）', SKY), N('邏輯閘：做判斷、做加法（第 4、5 章）', MINT), N('開關：開或關，1 或 0（第 1 到 3 章）', PINK, bold=True)], w=440, mw=330)
D = Dia(540, 230, 13)
D.text(135, 18, '如果用十種電壓代表 0 到 9', bold=True).text(405, 18, '只用兩種：高和低', bold=True)
for i in range(10):
    y = 200 - i * 17
    D.line([(40, y), (200, y)], '#d0d7de', 1).text(34, y + 4, str(i), GREY, 11, 'end')
D.line([(40, 30), (40, 204)], INK, 1.5).text(120, 222, '每一格只差 0.5 V', GREY, 11)
import random; random.seed(4)
pts = [(50 + k * 5, 200 - 6 * 17 + random.gauss(0, 7)) for k in range(30)]
D.line(pts, RED, 2).text(206, 200 - 6 * 17 + 4, '是 6？', RED, 11, 'start').text(206, 200 - 5 * 17 + 6, '還是 5、7？', RED, 11, 'start')
D.box(310, 34, 190, 56, fill=MINT, sw=0, r=0).box(310, 146, 190, 56, fill=PINK, sw=0, r=0).line([(310, 30), (310, 204)], INK, 1.5)
D.text(304, 66, '高', anchor='end', bold=True).text(304, 178, '低', anchor='end', bold=True).text(405, 123, '中間空著，不算數', GREY, 11)
pts = [(318 + k * 6, 60 + random.gauss(0, 7)) for k in range(14)] + [(402 + k * 6, 174 + random.gauss(0, 7)) for k in range(16)]
D.line(pts, BLUE, 2).text(350, 50, '1', BLUE, 15, bold=True).text(450, 166, '0', BLUE, 15, bold=True).text(405, 222, '抖一點點也不會認錯', GREEN, 11)
D.save('01-noise', '用兩種電壓比用十種電壓不怕雜訊')

# ---------------------------------------------------------------- 第 2 章
D = Dia(540, 250, 13)
D.text(10, 20, '十進位的 2025：每往左一位，值是 10 倍', anchor='start', bold=True)
for i, (d, pv) in enumerate(zip('2025', ('千 1000', '百 100', '十 10', '個 1'))):
    D.box(60 + i * 90, 32, 70, 34, d, fill=SOFT, fs=18, bold=True).text(95 + i * 90, 84, pv, GREY, 11)
D.text(450, 54, '＝ 2025', bold=True, fs=14)
D.text(10, 132, '二進位的 1101：每往左一位，值是 2 倍', anchor='start', bold=True)
for i, (d, pv) in enumerate(zip('1101', ('8', '4', '2', '1'))):
    D.box(60 + i * 90, 144, 70, 34, d, fill=SKY if d == '1' else '#fff', fs=18, bold=True).text(95 + i * 90, 196, '這一位值 ' + pv, GREY, 11)
    D.text(95 + i * 90, 216, ('算 ' + pv) if d == '1' else '不算', GREEN if d == '1' else RED, 12, bold=True)
D.text(450, 166, '＝ 13', bold=True, fs=14).text(270, 242, '8 ＋ 4 ＋ 1 ＝ 13', bold=True)
D.save('02-place', '十進位和二進位的位值')
D = Dia(540, 150, 13)
D.text(270, 18, '一個位元組（8 位元）拆成兩半，每一半剛好是一個十六進位數字', bold=True, fs=12)
bits(D, 90, 40, '1010', 34, hi=SKY, fs=16); bits(D, 300, 40, '1111', 34, hi=PINK, fs=16)
D.text(158, 100, '8 ＋ 2 ＝ 10 → A', BLUE, 13, bold=True).text(368, 100, '8 ＋ 4 ＋ 2 ＋ 1 ＝ 15 → F', RED, 13, bold=True)
D.text(270, 136, '10101111 ＝ AF（十六進位）＝ 175（十進位）', bold=True)
D.save('02-hex', '四個位元對應一個十六進位數字')

# ---------------------------------------------------------------- 第 3 章
D = Dia(540, 150, 13)
for i, (ch, n, b) in enumerate((('H', 72, '01001000'), ('i', 105, '01101001'), ('!', 33, '00100001'))):
    x = 20 + i * 178
    D.box(x + 55, 10, 50, 40, ch, fill=SOFT, fs=22, bold=True).line([(x + 80, 52), (x + 80, 70)], INK, 1.5, arrow='end').text(x + 80, 88, f'編號 {n}', fs=13, bold=True).line([(x + 80, 94), (x + 80, 108)], INK, 1.5, arrow='end')
    bits(D, x + 4, 112, b, 19, hi=SKY, fs=12)
D.save('03-text', '文字變成數字，數字變成位元')
HEART = ['01100110', '11111111', '11111111', '11111111', '01111110', '00111100', '00011000', '00000000']
D = Dia(540, 230, 12)
for r, row in enumerate(HEART):
    for c, v in enumerate(row):
        D.box(30 + c * 24, 20 + r * 24, 24, 24, fill=RED if v == '1' else '#fff', r=0, sw=1)
        D.text(300 + c * 20, 37 + r * 24, v, RED if v == '1' else GREY, 13, bold=v == '1')
D.line([(232, 116), (284, 116)], INK, 2, arrow='both').text(126, 226, '你看到的：8 × 8 個小方格', fs=12).text(378, 226, '電腦存的：64 個位元', fs=12)
D.save('03-pixels', '一張黑白小圖就是一排排的 0 和 1')
D = Dia(540, 170, 13)
for i, (nm, v, c) in enumerate((('紅 R', 255, '#ff0000'), ('綠 G', 165, '#00a500'), ('藍 B', 0, '#0000ff'))):
    y = 22 + i * 44
    D.text(14, y + 16, nm, anchor='start', bold=True).box(70, y, 256, 22, fill='#f6f8fa', r=3, sw=1).box(70, y, max(v, 2), 22, fill=c, r=3, sw=0).text(336, y + 16, str(v), anchor='start', bold=True)
D.line([(380, 82), (420, 82)], INK, 2, arrow='end').box(430, 42, 90, 80, fill='#ffa500', r=8).text(475, 142, '橘色', bold=True).text(200, 160, '每個顏色 0 到 255（一個位元組），三個合起來是一個像素', GREY, 11)
D.save('03-rgb', '一個像素的顏色是紅綠藍三個數字')
P = XY((0, 16), (-1.7, 1.6), 500, 250, xt=[], yt=[], xl='時間', yl='', fs=12, grid=False)
f = lambda x: math.sin(x * 0.55) * 0.9 + math.sin(x * 1.4) * 0.25
P.fn(f, GREY, 0, 16, sw=2)
for k in range(17):
    P.seg((k, 0), (k, f(k)), BLUE, 1.5).pt(k, f(k), '', BLUE, r=4)
P.lab(2.5, 1.38, '灰線：真正的聲音（連續的）', GREY, fs=12).lab(2.5, -1.55, '藍點：每隔固定時間量一次，記下一個數字', BLUE, fs=12, bold=True)
P.save('03-sample', '聲音的取樣')

# ---------------------------------------------------------------- 第 4 章
D = Dia(560, 250, 12)
def tt(x, y, head, rows):
    cw = 30
    for j, hh in enumerate(head):
        D.box(x + j * cw, y, cw, 20, hh, fill=GREYF, r=0, sw=1, fs=11, bold=True)
    for i, r in enumerate(rows):
        for j, v in enumerate(r):
            last = j == len(r) - 1
            D.box(x + j * cw, y + 20 + i * 20, cw, 20, v, fill=(MINT if v == '1' else '#fff') if last else '#fff', r=0, sw=1, fs=12, bold=last)
for i, (k, nm, rows) in enumerate((('AND', 'AND（而且）', ('000', '010', '100', '111')), ('OR', 'OR（或者）', ('000', '011', '101', '111')), ('XOR', 'XOR（不一樣）', ('000', '011', '101', '110')))):
    x = 22 + i * 150
    D.text(x + 55, 18, nm, bold=True, fs=13)
    a, b, o = gate(D, k, x + 28, 34)
    D.line([(x + 8, a[1]), a], INK, 2).line([(x + 8, b[1]), b], INK, 2).line([o, (x + 104, o[1])], INK, 2).text(x + 2, a[1] + 4, 'A', fs=11).text(x + 2, b[1] + 4, 'B', fs=11).text(x + 110, o[1] + 4, 'Y', fs=11)
    tt(x + 10, 96, 'ABY', rows)
x = 472
D.text(x + 40, 18, 'NOT（相反）', bold=True, fs=13)
a, b, o = gate(D, 'NOT', x + 14, 34)
D.line([(x, a[1]), a], INK, 2).line([o, (x + 82, o[1])], INK, 2).text(x - 6, a[1] + 4, 'A', fs=11).text(x + 86, o[1] + 4, 'Y', fs=11)
tt(x + 10, 96, 'AY', ('01', '10'))
D.text(280, 216, '表格每一列是一種輸入的組合，最右邊是輸出。這種表叫真值表。', GREY, 12).text(280, 238, 'AND：兩個都是 1 才是 1　OR：有一個是 1 就是 1　XOR：兩個不一樣才是 1', fs=12)
D.save('04-gates', '四種基本邏輯閘和它們的真值表')
D = Dia(540, 210, 13)
def lamp(x, y, on=False):
    D.circle(x, y, 13, fill=YEL if on else '#fff').line([(x - 8, y - 8), (x + 8, y + 8)], INK, 1.5).line([(x - 8, y + 8), (x + 8, y - 8)], INK, 1.5)
def sw(x, y, lab):
    D.dot(x, y, INK, 3).dot(x + 36, y, INK, 3).line([(x, y), (x + 32, y - 14)], INK, 2.5).text(x + 18, y + 18, lab, fs=12, bold=True)
D.text(135, 18, '串聯：兩個都要關上，燈才亮', bold=True).text(135, 36, '→ AND', GREEN, 13, bold=True)
D.box(14, 96, 30, 44, '電\n池', fill=SOFT, fs=11)
D.line([(29, 96), (29, 70), (60, 70)], INK, 2); sw(60, 70, 'A'); D.line([(96, 70), (130, 70)], INK, 2); sw(130, 70, 'B'); D.line([(166, 70), (230, 70), (230, 105)], INK, 2); lamp(230, 118); D.line([(230, 131), (230, 170), (29, 170), (29, 140)], INK, 2)
D.text(405, 18, '並聯：關上任何一個，燈就亮', bold=True).text(405, 36, '→ OR', GREEN, 13, bold=True)
D.box(284, 96, 30, 44, '電\n池', fill=SOFT, fs=11)
D.line([(299, 96), (299, 80), (340, 80)], INK, 2).line([(340, 60), (340, 100)], INK, 2).line([(340, 60), (372, 60)], INK, 2).line([(340, 100), (372, 100)], INK, 2); sw(372, 60, 'A'); sw(372, 100, 'B')
D.line([(408, 60), (440, 60), (440, 100), (408, 100)], INK, 2).line([(440, 80), (500, 80), (500, 105)], INK, 2); lamp(500, 118); D.line([(500, 131), (500, 170), (299, 170), (299, 140)], INK, 2)
D.text(270, 200, '開關關上（通電）當作 1，燈亮當作 1', GREY, 12)
D.save('04-switch', '用開關做 AND 和 OR')

# ---------------------------------------------------------------- 第 5 章
D = Dia(540, 190, 14)
D.text(120, 20, '十進位：滿 10 進 1', bold=True).text(400, 20, '二進位：滿 2 進 1', bold=True)
for x0, top, a, b, s, c in ((60, '', ' 47', ' 38', ' 85', '1 '), (330, '', ' 0110', ' 0111', ' 1101', '11  ')):
    cw = 24
    for i, ch in enumerate(c):
        D.text(x0 + (i + 1) * cw, 52, ch, RED, 12, bold=True)
    for r, row in enumerate((a, b)):
        for i, ch in enumerate(row):
            D.text(x0 + i * cw, 78 + r * 28, ch, fs=18, bold=True)
    D.text(x0 - 22, 106, '＋', fs=18, bold=True).line([(x0 - 34, 118), (x0 + len(a) * cw - 4, 118)], INK, 2)
    for i, ch in enumerate(s):
        D.text(x0 + i * cw, 144, ch, BLUE, 18, bold=True)
D.text(108, 174, '7 ＋ 8 ＝ 15：寫 5 進 1', GREY, 11).text(400, 174, '6 ＋ 7 ＝ 13　　紅色小字是進位', GREY, 11)
D.save('05-column', '直式加法：十進位和二進位')
D = Dia(540, 200, 13)
D.text(20, 62, 'A', bold=True, fs=15).text(20, 132, 'B', bold=True, fs=15)
D.line([(34, 58), (230, 58)], INK, 2).line([(34, 128), (150, 128), (150, 74), (230, 74)], INK, 2)
a, b, o = gate(D, 'XOR', 232, 46, fill=LILAC)
D.line([o, (360, o[1])], INK, 2).text(368, o[1] + 5, '和（Sum）', anchor='start', bold=True, c=BLUE, fs=13).text(368, o[1] + 23, '這一位寫什麼', GREY, 11, 'start')
D.dot(100, 58, INK, 3.5).dot(150, 128, INK, 3.5).line([(100, 58), (100, 152), (230, 152)], INK, 2).line([(150, 128), (150, 168), (230, 168)], INK, 2)
a, b, o = gate(D, 'AND', 232, 140, fill=MINT)
D.line([o, (360, o[1])], INK, 2).text(368, o[1] + 5, '進位（Carry）', anchor='start', bold=True, c=RED, fs=13).text(368, o[1] + 23, '要不要往左進 1', GREY, 11, 'start')
D.text(260, 24, 'XOR：兩個不一樣 → 和是 1', GREY, 11).text(260, 196, 'AND：兩個都是 1 → 進位', GREY, 11)
D.save('05-half', '半加器：一個 XOR 加一個 AND')
D = Dia(560, 210, 12)
A, B, S = '0110', '0111', '1101'; C = ['0', '1', '1', '0', '0']   # C[i]：進到第 i 位的進位（i=0 最右）
for i in range(4):
    x = 430 - i * 120
    D.box(x, 70, 84, 64, '全加器', fill=SKY, bold=True, fs=13)
    D.line([(x + 24, 40), (x + 24, 68)], INK, 2, arrow='end').line([(x + 60, 40), (x + 60, 68)], INK, 2, arrow='end').text(x + 24, 32, 'A=' + A[3 - i], fs=12).text(x + 60, 32, 'B=' + B[3 - i], fs=12)
    D.line([(x + 42, 136), (x + 42, 164)], INK, 2, arrow='end').box(x + 26, 166, 32, 26, S[3 - i], fill=LILAC, fs=15, bold=True)
    if i < 3:
        D.line([(x - 2, 102), (x - 34, 102)], RED, 2.5, arrow='end').text(x - 18, 94, C[i + 1], RED, 13, bold=True)
D.line([(550, 102), (516, 102)], RED, 2, arrow='end').text(536, 94, '0', RED, 12).line([(68, 102), (36, 102)], RED, 2, arrow='end').text(52, 94, '0', RED, 12)
D.text(280, 14, '0110 ＋ 0111 ＝ 1101（6 ＋ 7 ＝ 13）：進位像漣漪一樣從右邊傳到左邊', bold=True).text(240, 206, '第 3 位　　　　　　第 2 位　　　　　　第 1 位　　　　　　第 0 位', GREY, 11)
D.save('05-ripple', '四個全加器串成四位元加法器')

# ---------------------------------------------------------------- 第 6 章
D = Dia(520, 220, 13)
a1, b1, o1 = gate(D, 'NOR', 220, 40, fill=SOFT); a2, b2, o2 = gate(D, 'NOR', 220, 140, fill=SOFT)
D.line([(120, a1[1]), a1], INK, 2).text(112, a1[1] + 5, 'R（清除）', anchor='end', bold=True).line([(120, b2[1]), b2], INK, 2).text(112, b2[1] + 5, 'S（設定）', anchor='end', bold=True)
D.line([o1, (400, o1[1])], INK, 2).text(408, o1[1] + 5, 'Q（記住的值）', anchor='start', bold=True, c=BLUE).line([o2, (400, o2[1])], INK, 2).text(408, o2[1] + 5, 'Q 的相反', anchor='start', c=GREY)
D.dot(320, o1[1], RED, 3.5).dot(350, o2[1], RED, 3.5)
D.line([(320, o1[1]), (320, 100), (190, 122), (190, a2[1]), a2], RED, 2).line([(350, o2[1]), (350, 122), (176, 100), (176, b1[1]), b1], RED, 2)
D.text(260, 212, '紅線：每個閘的輸出繞回去當另一個閘的輸入，值就被「鎖」在圈子裡', RED, 12)
D.save('06-latch', '用兩個 NOR 閘做的 SR 鎖存器')
D = Dia(540, 230, 12)
def wave(y, segs, c, lab):
    D.text(56, y - 6, lab, anchor='end', bold=True, fs=12); pts = []; x = 70
    for v, n in segs:
        yy = y - 22 * v
        pts += [(x, yy), (x + n * 30, yy)]; x += n * 30
    D.line(pts, c, 2.5)
wave(50, [(0, 1), (1, 1)] * 7 + [(0, 1)], INK, '時脈')
wave(110, [(0, 1.6), (1, 4.7), (0, 3.4), (1, 2.6), (0, 2.7)], BLUE, '輸入 D')
wave(180, [(0, 3), (1, 6), (0, 4), (1, 2)], RED, '輸出 Q')
for k in range(7):
    x = 100 + k * 60
    D.line([(x, 20), (x, 192)], GREEN, 1, '4 4').path(f'M{x - 5} {40}l5 -9l5 9z', GREEN, 1, GREEN)
D.text(270, 216, '綠色虛線：時脈由低變高的那一瞬間。只有這一刻，Q 才會去看 D 是多少，然後記住。', GREEN, 12)
D.save('06-clock', '時脈和 D 正反器')

# ---------------------------------------------------------------- 第 7、8 章
D = Dia(560, 300, 12)
D.box(20, 20, 150, 250, fill=GREYF, r=8).text(95, 40, '記憶體（16 格）', bold=True, fs=13)
for i in range(6):
    D.box(34, 52 + i * 26, 30, 22, str(i) if i < 5 else '⋮', fill='#fff', r=2, sw=1, fs=11).box(66, 52 + i * 26, 90, 22, ['0001 1110', '0011 1111', '0111 0000', '0000 0000', '…', ''][i], fill='#fff', r=2, sw=1, fs=11)
D.box(34, 216, 30, 22, '14', fill='#fff', r=2, sw=1, fs=11).box(66, 216, 90, 22, '0000 0010', fill=SOFT, r=2, sw=1, fs=11).box(34, 240, 30, 22, '15', fill='#fff', r=2, sw=1, fs=11).box(66, 240, 90, 22, '0000 0011', fill=SOFT, r=2, sw=1, fs=11)
D.box(250, 20, 290, 250, fill='#fff', r=8).text(395, 40, '處理器', bold=True, fs=13)
D.box(270, 56, 120, 44, '程式計數器 PC\n下一個要做第幾格', fill=SKY, fs=11).box(410, 56, 114, 44, '指令暫存器 IR\n正在做的指令', fill=LILAC, fs=11)
D.box(270, 124, 120, 44, '累加器 A\n正在算的數', fill=MINT, fs=11).box(410, 124, 114, 44, '運算器\n加、減、比較', fill=SOFT, fs=11)
D.box(270, 196, 254, 50, '控制器：看 IR 裡的指令，決定哪些線路要接通', fill=PINK, fs=12, bold=True)
D.line([(172, 78), (248, 78)], INK, 2.5, arrow='both').text(210, 70, '位址', fs=11).line([(172, 146), (248, 146)], INK, 2.5, arrow='both').text(210, 138, '資料', fs=11)
D.line([(392, 146), (408, 146)], INK, 2, arrow='both').text(280, 290, '處理器每次向記憶體要一格（位址），拿到裡面的 8 個位元（資料）', GREY, 12)
D.save('07-cpu', '迷你電腦 M8 的構造')
D = Dia(560, 250, 13)
D.box(170, 14, 220, 60, '① 取指\n照 PC 去記憶體拿一格，放進 IR', fill=SKY, fs=12)
D.box(340, 150, 206, 70, '② 解碼\n前 4 位元是什麼指令？\n後 4 位元是哪一格？', fill=LILAC, fs=12)
D.box(14, 150, 206, 70, '③ 執行\n照指令做，然後 PC 加 1\n（跳躍指令則直接改 PC）', fill=MINT, fs=12)
D.line([(392, 50), (450, 50), (450, 146)], INK, 2.5, arrow='end').line([(338, 185), (224, 185)], INK, 2.5, arrow='end').line([(110, 148), (110, 50), (166, 50)], INK, 2.5, arrow='end')
D.text(280, 120, '一直繞圈', GREY, 12).text(280, 242, '碰到 HALT 才停', RED, 12, bold=True)
D.save('07-cycle', '取指、解碼、執行的循環')
D = Dia(540, 150, 13)
bits(D, 110, 40, '0011', 40, hi=LILAC, fs=18); bits(D, 290, 40, '1111', 40, hi=SOFT, fs=18)
D.text(190, 30, '前 4 位元：做什麼', bold=True, c=PURPLE).text(370, 30, '後 4 位元：對哪一格', bold=True, c=ORANGE)
D.text(190, 104, '0011 ＝ 3 號指令 ADD', fs=13).text(370, 104, '1111 ＝ 第 15 格', fs=13).text(270, 136, '合起來：「把第 15 格的數加到 A」', bold=True, fs=14)
D.save('08-instr', 'M8 的一道指令怎麼讀')

# ---------------------------------------------------------------- 第 9 章
D = Dia(540, 270, 12)
L = [('暫存器', '不到 1 奈秒', PINK, 170), ('快取', '1 到 10 奈秒', SOFT, 240), ('主記憶體 RAM', '約 100 奈秒', MINT, 310), ('固態硬碟 SSD', '約 0.1 毫秒', SKY, 380), ('傳統硬碟 HDD', '約 10 毫秒', LILAC, 450)]
for i, (nm, t, c, w) in enumerate(L):
    D.box(300 - w / 2, 26 + i * 44, w, 36, nm + '　' + t, fill=c, bold=True, fs=12)
D.line([(34, 36), (34, 236)], GREY, 2, arrow='end').text(34, 22, '快、貴、小', RED, 12, bold=True).text(40, 254, '慢、便宜、大', BLUE, 12, bold=True)
D.text(320, 262, '關機後：RAM 以上全部消失，SSD 和硬碟留著', GREY, 12)
D.save('09-pyramid', '記憶體的階層')
D = Dia(540, 170, 12)
D.text(270, 16, '記憶體像一長排有編號的信箱：編號叫位址，裡面放一個位元組', bold=True)
for i in range(10):
    x = 30 + i * 48
    D.box(x, 50, 44, 44, ['72', '105', '33', '0', '255', '18', '7', '200', '64', '…'][i], fill=SOFT if i < 3 else '#fff', fs=14, bold=i < 3).text(x + 22, 112, ['1000', '1001', '1002', '1003', '1004', '1005', '1006', '1007', '1008', ''][i], GREY, 11)
D.line([(30, 124), (170, 124)], BLUE, 2).text(100, 142, '這三格連起來是「Hi!」', BLUE, 12, bold=True).text(400, 142, '位址只是門牌，不是內容', GREY, 12)
D.save('09-address', '記憶體的位址和內容')

# ---------------------------------------------------------------- 第 10 章
flowv('10-keypress', '按下一個鍵到螢幕出現字', ['① 按下 A 鍵：鍵盤裡的一個開關接通', '② 鍵盤裡的小晶片送出這個鍵的編號', '③ 處理器被「中斷」：先放下手邊的事', '④ 作業系統查出這是哪個字', '⑤ 文字 App 把字加進文件', '⑥ 顯示卡算出每個像素該是什麼顏色', '⑦ 螢幕上對應的點亮起來'], w=420, bh=32, gap=12, fs=13, fill=SKY)
D = Dia(540, 200, 12)
D.box(20, 20, 110, 50, '處理器', fill=SKY, bold=True, fs=13).box(160, 20, 110, 50, '記憶體', fill=MINT, bold=True, fs=13).box(300, 20, 100, 50, '儲存裝置', fill=LILAC, fs=12).box(420, 20, 100, 50, '顯示卡', fill=SOFT, fs=12)
D.box(20, 96, 500, 26, '匯流排：大家共用的一組線路（位址、資料、控制訊號）', fill=GREYF, bold=True, fs=12)
for x in (75, 215, 350, 470):
    D.line([(x, 72), (x, 94)], INK, 2.5, arrow='both')
for i, (nm, x) in enumerate((('鍵盤', 60), ('滑鼠', 170), ('網路', 280), ('喇叭', 390), ('USB', 480))):
    D.box(x - 40, 150, 80, 34, nm, fill='#fff', fs=12).line([(x, 124), (x, 148)], INK, 2, arrow='both')
D.save('10-bus', '匯流排把所有零件連在一起')

# ---------------------------------------------------------------- 第 11 章
D = Dia(540, 200, 12)
D.text(270, 16, '一顆處理器核心，三個程式輪流用：每人 10 毫秒', bold=True, fs=13)
names = [('音樂', BLUE, SKY), ('瀏覽器', GREEN, MINT), ('聊天', ORANGE, SOFT)]
for r, (nm, c, f) in enumerate(names):
    D.text(64, 58 + r * 36, nm, anchor='end', bold=True, c=c)
    D.line([(72, 54 + r * 36), (520, 54 + r * 36)], '#d0d7de', 1)
for k in range(12):
    r = k % 3; nm, c, f = names[r]
    D.box(72 + k * 37, 42 + r * 36, 37, 24, fill=c, r=2, sw=0)
D.line([(72, 156), (520, 156)], INK, 1.5, arrow='end').text(296, 174, '時間（每一格 10 毫秒）', fs=11)
D.text(270, 194, '一秒鐘輪 33 圈：人感覺不到停頓，以為三個程式「同時」在跑', GREY, 12)
D.save('11-sched', '作業系統讓程式輪流使用處理器')
arch('11-os', '作業系統夾在程式和硬體中間', [N('程式：瀏覽器、遊戲、音樂、你寫的程式', SOFT, bold=True, e='提出要求：「幫我開這個檔案」'), N('作業系統：分配處理器時間、記憶體；管理檔案、裝置、權限', SKY, bold=True, e='用驅動程式指揮硬體'), N('硬體：處理器、記憶體、硬碟、螢幕、鍵盤、網路', MINT, bold=True)], w=540, mw=430)

# ---------------------------------------------------------------- 第 12 章
D = Dia(560, 250, 12)
D.text(280, 16, '同一件事，三種寫法', bold=True, fs=14)
D.box(14, 34, 160, 150, fill=SOFT, r=8).text(94, 54, '高階語言（給人看）', bold=True).text(94, 96, 'total = price + tax', fs=13, bold=True).text(94, 150, '一行，像數學式', GREY, 11)
D.box(200, 34, 160, 150, fill=LILAC, r=8).text(280, 54, '組合語言', bold=True)
for i, l in enumerate(('LOAD 14', 'ADD 15', 'STORE 13')):
    D.text(280, 86 + i * 22, l, fs=13, bold=True)
D.text(280, 166, '三道指令，一道做一件小事', GREY, 11)
D.box(386, 34, 160, 150, fill=SKY, r=8).text(466, 54, '機器語言（給處理器）', bold=True)
for i, l in enumerate(('0001 1110', '0011 1111', '0010 1101')):
    D.text(466, 86 + i * 22, l, fs=13, bold=True)
D.text(466, 166, '只有 0 和 1', GREY, 11)
D.line([(176, 108), (198, 108)], INK, 2.5, arrow='end').line([(362, 108), (384, 108)], INK, 2.5, arrow='end')
D.text(187, 204, '編譯器', bold=True, c=RED).text(373, 204, '組譯器', bold=True, c=RED).text(280, 236, '翻譯的工作也是程式做的：編譯器把人寫的程式翻成機器碼', GREY, 12)
D.save('12-compile', '從高階語言到機器語言')

# ---------------------------------------------------------------- 第 13 章
D = Dia(540, 280, 12)
data = [(1971, 2300, '2300 個'), (1985, 275000, '27 萬'), (1993, 3100000, '310 萬'), (2000, 42000000, '4200 萬'), (2010, 1170000000, '約 12 億'), (2020, 16000000000, '約 160 億')]
X = lambda yr: 70 + (yr - 1970) * 8.6; Y = lambda n: 240 - (math.log10(n) - 3) * 26
for e, lab in ((3, '一千'), (4, '一萬'), (5, '十萬'), (6, '一百萬'), (7, '一千萬'), (8, '一億'), (9, '十億'), (10, '一百億'), (11, '一千億')):
    y = 240 - (e - 3) * 26
    D.line([(70, y), (520, y)], '#d0d7de', 1).text(64, y + 4, lab, GREY, 10, 'end')
for yr in range(1970, 2021, 10):
    D.text(X(yr), 258, str(yr), GREY, 11)
D.line([(X(d[0]), Y(d[1])) for d in data], BLUE, 2.5)
for yr, n, lab in data:
    D.dot(X(yr), Y(n), BLUE, 4.5).text(X(yr) + (10 if yr == 1971 else -6), Y(n) + (16 if yr == 1971 else -10), lab, fs=11, anchor='start' if yr == 1971 else 'end', bold=True)
D.text(300, 276, '一顆處理器晶片裡的電晶體數目。縱軸每往上一格是 10 倍。', GREY, 12)
D.save('13-moore', '處理器裡的電晶體數目五十年來的成長')
print('figs ok')
