#!/usr/bin/env python3
"""《自己做聲音》的圖。用法：python3 synth/figs/part1.py"""
import sys, pathlib, math
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / 'tools'))
from figlib import *

setbook('synth')
SOFT, SKY, PINK, MINT, LILAC, GREYF = '#fff8c5', '#ddf4ff', '#ffd8d3', '#dafbe1', '#ecdcff', '#f6f8fa'
LINE = '#c9d1d9'
WH = [0, 2, 4, 5, 7, 9, 11]; NM = ['C', 'D', 'E', 'F', 'G', 'A', 'B']; SOL = ['Do', 'Re', 'Mi', 'Fa', 'Sol', 'La', 'Si']

def kb(D, x, y, ww, h, m0, nw, marks=None, names=False, fs=11):
    """鋼琴鍵盤：從 MIDI m0（必須是白鍵）起畫 nw 個白鍵。marks = {midi: (顏色, 字)}。回傳 {midi: 鍵的中心 x}"""
    marks = marks or {}; pos = {}; m = m0; whites = []
    while len(whites) < nw:
        if m % 12 in WH: whites.append(m)
        m += 1
    for i, mm in enumerate(whites):
        c = marks.get(mm)
        D.box(x + i * ww, y, ww, h, '', INK, c[0] if c else '#fff', r=2, sw=1.4); pos[mm] = x + i * ww + ww / 2
        if c and c[1]: D.text(pos[mm], y + h - 10, c[1], INK, fs, 'middle', True)
        elif names: D.text(pos[mm], y + h - 10, NM[WH.index(mm % 12)], GREY, fs)
    for i, mm in enumerate(whites[:-1]):
        if whites[i + 1] - mm == 2:
            b = mm + 1; c = marks.get(b); bx = x + (i + 1) * ww - ww * 0.3
            D.box(bx, y, ww * 0.6, h * 0.62, '', INK, c[0] if c else '#24292f', r=2, sw=1.2); pos[b] = bx + ww * 0.3
            if c and c[1]: D.text(pos[b], y + h * 0.62 - 8, c[1], INK, fs - 1, 'middle', True)
    return pos

def staff(D, x, y, w, gap=10, clef=True):
    for i in range(5): D.line([(x, y + i * gap), (x + w, y + i * gap)], INK, 1.2)
    if clef:
        s = gap / 10.0; ox, oy = x + 6, y
        P = lambda a, b: f'{ox + a * s:.1f} {oy + b * s:.1f}'
        D.path(f'M {P(13,30)} C {P(13,24)} {P(21,23)} {P(22,31)} C {P(23,39)} {P(13,43)} {P(8,39)} C {P(1,33)} {P(4,21)} {P(11,13)} C {P(18,5)} {P(21,-5)} {P(17,-13)} C {P(15,-16)} {P(12,-12)} {P(11,-5)} L {P(16,47)} C {P(17,55)} {P(9,57)} {P(7,52)}', INK, 2.2 * s)
        D.dot(ox + 8 * s, oy + 51 * s, INK, 2.4 * s)

def note(D, x, y0, step, gap=10, kind='q', col=INK, label=None, stem=True):
    """step：C4=0, D4=1 …；kind: w 全音符, h 二分, q 四分, e 八分"""
    y = y0 + 5 * gap - step * gap / 2
    if step <= 0 or step >= 12:
        for st in ([0] if step <= 0 else [12]):
            yy = y0 + 5 * gap - st * gap / 2; D.line([(x - gap * 0.95, yy), (x + gap * 0.95, yy)], INK, 1.2)
    hollow = kind in 'wh'
    D.raw(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{gap*0.62:.1f}" ry="{gap*0.44:.1f}" transform="rotate(-20 {x:.1f} {y:.1f})" fill="{"#fff" if hollow else col}" stroke="{col}" stroke-width="{1.8 if hollow else 1}"/>')
    if kind != 'w' and stem:
        up = step < 6; sx = x + gap * 0.58 if up else x - gap * 0.58; ey = y - gap * 3.2 if up else y + gap * 3.2
        D.line([(sx, y), (sx, ey)], col, 1.5)
        if kind == 'e': D.path(f'M {sx:.1f} {ey:.1f} q {gap*0.9:.1f} {gap*0.5*(1 if up else -1):.1f} {gap*0.7:.1f} {gap*1.6*(1 if up else -1):.1f}', col, 1.6)
    return y

# ---------------------------------------------------------------- 第 1 章
D = Dia(540, 250, 12)
pos = kb(D, 46, 60, 56, 150, 60, 8)
for i, m in enumerate([60, 62, 64, 65, 67, 69, 71, 72]):
    x = pos[m]; k = i % 7
    D.text(x, 176, NM[k], INK, 15, 'middle', True); D.text(x, 194, SOL[k], BLUE, 12); D.text(x, 228, str(k + 1), RED, 14, 'middle', True)
    if i == 7: D.dot(x, 212, RED, 2.2)
for m, t in [(61, 'C♯\nD♭'), (63, 'D♯\nE♭'), (66, 'F♯\nG♭'), (68, 'G♯\nA♭'), (70, 'A♯\nB♭')]:
    D.text(pos[m], 30, t, INK, 11, 'middle', True)
D.text(14, 176, '音名', INK, 11, 'start'); D.text(14, 194, '唱名', BLUE, 11, 'start'); D.text(14, 228, '簡譜', RED, 11, 'start')
D.text(pos[60], 246, '中央 C', GREY, 10.5)
D.save('01-keyboard', '鋼琴鍵盤上的一個八度：七個白鍵是 C D E F G A B，唱名是 Do Re Mi Fa Sol La Si，簡譜寫成 1 到 7；五個黑鍵各有升和降兩個名字；第八個白鍵又回到 C，比原來高八度')

hbars('01-octaves', '同一個音名 A 在不同八度的頻率：A1 是 55 赫茲，A2 是 110，A3 是 220，A4 是 440，A5 是 880，A6 是 1760，每高一個八度頻率變成兩倍', ['A1', 'A2', 'A3', 'A4（標準音）', 'A5', 'A6'], [55, 110, 220, 440, 880, 1760], w=540, unit=' 赫茲', colors=['#c8e4ff', '#a5d4ff', '#80c1ff', '#54aeff', '#2f81f7', '#0969da'], fs=12.5, vmax=2100)

# ---------------------------------------------------------------- 第 2 章
D = Dia(540, 210, 12)
staff(D, 14, 50, 512, 10)
names = ['C', 'D', 'E', 'F', 'G', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'A']
for i in range(13):
    x = 70 + i * 36; note(D, x, 50, i, 10, 'q', INK)
    D.text(x, 136, names[i], INK, 13, 'middle', True); D.text(x, 154, SOL[i % 7], BLUE, 10.5); D.text(x, 186, str(i % 7 + 1), RED, 13, 'middle', True)
    if i >= 7: D.dot(x, 171, RED, 2.2)
D.text(14, 22, '五條線、四個間，一格一個音。線上（由下往上）：E G B D F；間裡：F A C E', INK, 12, 'start', True)
D.text(70, 204, '中央 C：下面加一條短線', GREY, 10.5, 'start'); D.text(526, 204, '高八度：簡譜在數字上面加一點', GREY, 10.5, 'end')
D.save('02-staff', '高音譜號的五線譜和簡譜對照：從中央 C 到高音 A 共十三個音，音越高畫得越上面，每往上一格就是下一個音名；簡譜用 1 到 7 的數字，高八度在數字上面加一個點')

D = Dia(540, 190, 12)
staff(D, 10, 50, 520, 10)
mel = [(0, 'q'), (0, 'q'), (4, 'q'), (4, 'q'), (5, 'q'), (5, 'q'), (4, 'h'), (3, 'q'), (3, 'q'), (2, 'q'), (2, 'q'), (1, 'q'), (1, 'q'), (0, 'h')]
x = 62
for i, (st, k) in enumerate(mel):
    note(D, x, 50, st, 10, k)
    D.text(x, 138, NM[st], INK, 12.5, 'middle', True); D.text(x, 162, str(st + 1), RED, 14, 'middle', True)
    if k == 'h': D.text(x + 18, 162, '–', RED, 14)
    x += 34 if k == 'q' else 50
    if i == 6: D.line([(x - 22, 50), (x - 22, 90)], INK, 1.4)
D.line([(529, 50), (529, 90)], INK, 2.4)
D.text(10, 22, '〈小星星〉的前兩句', INK, 12.5, 'start', True); D.text(10, 138, '音名', INK, 10.5, 'start'); D.text(10, 162, '簡譜', RED, 10.5, 'start')
D.text(270, 184, '空心加符桿是二分音符（兩拍），簡譜在數字後面加一條橫線', GREY, 10.5)
D.save('02-twinkle', '同一段旋律的三種寫法：小星星的前兩句，五線譜上是 C C G G A A G，F F E E D D C；音名寫成字母；簡譜寫成 1 1 5 5 6 6 5，4 4 3 3 2 2 1，兩拍的長音在數字後面加一條橫線')

# ---------------------------------------------------------------- 第 3 章
D = Dia(540, 250, 12)
rows = [('全音符', 4, 'w', 1), ('二分音符', 2, 'h', 2), ('四分音符', 1, 'q', 4), ('八分音符', 0.5, 'e', 8), ('十六分音符', 0.25, 'e', 16)]
cols = [SKY, MINT, SOFT, PINK, LILAC]
for r, (nm_, beats, k, n) in enumerate(rows):
    y = 24 + r * 44; bw = 384 / n
    note(D, 22, y - 24, 4, 8, k)
    if r == 4: D.path(f'M {22+8*0.58:.1f} {y-24+40-16-8*3.2+6:.1f} q 7 4 5.6 12.8', INK, 1.6)
    D.text(40, y + 12, nm_, INK, 12, 'start', True); D.text(40, y + 27, (f'{int(beats)} 拍' if beats >= 1 else ('半拍' if beats == 0.5 else '四分之一拍')), GREY, 11, 'start')
    for i in range(n): D.box(146 + i * bw, y, bw - 2, 30, '', INK, cols[r], r=3, sw=1.1)
for b in range(5): D.line([(146 + b * 96, 14), (146 + b * 96, 244)], GREY, 1, dash='3 4')
for b in range(4): D.text(146 + b * 96 + 48, 246, f'第 {b+1} 拍', GREY, 10.5)
D.save('03-values', '音符的長短一路對半分：一個全音符是 4 拍，等於兩個二分音符，等於四個四分音符，等於八個八分音符，等於十六個十六分音符；符頭空心或實心、有沒有符桿和尾巴，告訴你它有多長')

D = Dia(540, 230, 12.5)
def meter(y, title, beats, note_):
    D.text(14, y + 6, title, INK, 15, 'start', True); D.text(14, y + 26, note_, GREY, 11, 'start')
    n = len(beats); w = 360 / n
    D.box(160, y - 22, 364, 56, '', INK, GREYF, r=6, sw=1.3)
    for i, b in enumerate(beats):
        r = {2: 16, 1: 12, 0: 8}[b]; c = {2: RED, 1: ORANGE, 0: GREY}[b]
        D.circle(162 + w * i + w / 2, y + 6, r, c, c, 1); D.text(162 + w * i + w / 2, y + 10, str(i + 1), '#fff', 11, 'middle', True)
meter(40, '4/4 拍', [2, 0, 1, 0], '強 弱 次強 弱')
meter(112, '3/4 拍', [2, 0, 0], '強 弱 弱（圓舞曲）')
meter(184, '6/8 拍', [2, 0, 0, 1, 0, 0], '兩大拍，每拍分三份')
D.save('03-meter', '三種常見的拍號：四四拍每小節四拍，強弱是強、弱、次強、弱；三四拍每小節三拍，強、弱、弱，像圓舞曲；六八拍每小節六個八分音符，分成兩組，每組三個')

# ---------------------------------------------------------------- 第 4 章
D = Dia(540, 310, 12)
def scale_row(y, title, m0, steps, col):
    D.text(14, y - 28, title, INK, 13, 'start', True)
    ms = [m0]
    for s_ in steps: ms.append(ms[-1] + s_)
    marks = {m: (col, str(i % 7 + 1) if i < 7 else '1') for i, m in enumerate(ms)}
    first_white = m0
    pos = kb(D, 46, y, 56, 84, first_white, 8, marks)
    for i, s_ in enumerate(steps):
        xa, xb = pos[ms[i]], pos[ms[i + 1]]
        D.path(f'M {xa:.1f} {y-4} Q {(xa+xb)/2:.1f} {y-22} {xb:.1f} {y-4}', RED if s_ == 1 else BLUE, 1.8)
        D.text((xa + xb) / 2, y - 16 + 0, '半' if s_ == 1 else '全', RED if s_ == 1 else BLUE, 11.5, 'middle', True)
scale_row(64, 'C 大調：全 全 半 全 全 全 半', 60, [2, 2, 1, 2, 2, 2, 1], SOFT)
scale_row(210, 'A 小調：全 半 全 全 半 全 全（同樣的七個白鍵，從 A 開始）', 57, [2, 1, 2, 2, 1, 2, 2], LILAC)
D.save('04-major', '大調和小調的音階在鍵盤上的樣子：C 大調從 C 開始，相鄰兩個音的距離依序是全、全、半、全、全、全、半；A 小調用同樣的七個白鍵，從 A 開始，距離依序是全、半、全、全、半、全、全')

D = Dia(540, 372, 12)
cx, cy = 270, 176
maj = ['C', 'G', 'D', 'A', 'E', 'B', 'F♯', 'D♭', 'A♭', 'E♭', 'B♭', 'F']
mino = ['Am', 'Em', 'Bm', 'F♯m', 'C♯m', 'G♯m', 'D♯m', 'B♭m', 'Fm', 'Cm', 'Gm', 'Dm']
acc = ['沒有', '1 個♯', '2 個♯', '3 個♯', '4 個♯', '5 個♯', '6 個♯', '5 個♭', '4 個♭', '3 個♭', '2 個♭', '1 個♭']
D.circle(cx, cy, 148, LINE, '#fff', 1.2); D.circle(cx, cy, 100, LINE, '#fff', 1.2); D.circle(cx, cy, 58, LINE, '#fff', 1.2)
for i in range(12):
    a = math.radians(i * 30 - 90)
    D.circle(cx + 124 * math.cos(a), cy + 124 * math.sin(a), 19, INK, SKY if i <= 6 else PINK, 1.4)
    D.text(cx + 124 * math.cos(a), cy + 124 * math.sin(a) + 5, maj[i], INK, 14, 'middle', True)
    D.text(cx + 79 * math.cos(a), cy + 79 * math.sin(a) + 4, mino[i], PURPLE, 11.5, 'middle', True)
    D.text(cx + 172 * math.cos(a) * 1.12, cy + 166 * math.sin(a) + 4, acc[i], GREY, 10.5)
D.text(cx, cy - 6, '外圈：大調', INK, 11.5, 'middle', True); D.text(cx, cy + 12, '內圈：關係小調', PURPLE, 11.5, 'middle', True)
D.text(14, 364, '順時針：每一步高五度，多一個升記號', BLUE, 11.5, 'start', True); D.text(526, 364, '逆時針：多一個降記號', RED, 11.5, 'end', True)
D.save('04-circle', '五度圈：十二個大調排成一圈，從 C 開始順時針每一步高五度、調號多一個升記號，逆時針每一步多一個降記號；內圈是和每個大調用同一組音的關係小調，例如 C 大調對 A 小調')

# ---------------------------------------------------------------- 第 5 章
D = Dia(540, 270, 12)
def triad(y, name, tones, labels, gaps, feel, col):
    D.text(14, y + 20, name, INK, 13.5, 'start', True); D.text(14, y + 38, feel, GREY, 11, 'start')
    for k in range(9):
        on = k in tones
        D.box(150 + k * 34, y, 30, 40, labels[tones.index(k)] if on else '', INK, col if on else '#fff', 12.5, r=4, sw=1.3 if on else 0.8, bold=True)
    for (a, b), g in zip(zip(tones, tones[1:]), gaps):
        xa, xb = 150 + a * 34 + 15, 150 + b * 34 + 15
        D.line([(xa, y + 48), (xb, y + 48)], BLUE, 1.6, arrow='both'); D.text((xa + xb) / 2, y + 62, g, BLUE, 11, 'middle', True)
triad(20, '大三和弦 C', [0, 4, 7], ['C', 'E', 'G'], ['4 個半音', '3 個半音'], '明亮、穩定', SOFT)
triad(86, '小三和弦 Cm', [0, 3, 7], ['C', 'E♭', 'G'], ['3 個半音', '4 個半音'], '暗一點、柔和', LILAC)
triad(152, '減三和弦 Cdim', [0, 3, 6], ['C', 'E♭', 'G♭'], ['3 個半音', '3 個半音'], '緊張、不安', PINK)
triad(218, '增三和弦 Caug', [0, 4, 8], ['C', 'E', 'G♯'], ['4 個半音', '4 個半音'], '懸著、夢幻', MINT)
D.text(470, 14, '一格 ＝ 一個半音', GREY, 10.5)
D.save('05-triads', '四種三和弦的組成：大三和弦是根音往上 4 個半音再 3 個半音，聽起來明亮；小三和弦是 3 再 4，比較暗；減三和弦是 3 再 3，緊張；增三和弦是 4 再 4，懸著不落地')

D = Dia(540, 190, 12)
for j, (title, ms, sub) in enumerate([('原位：C E G', [60, 64, 67], '根音在最下面'), ('第一轉位：E G C', [64, 67, 72], '把 C 搬到上面'), ('第二轉位：G C E', [67, 72, 76], '再把 E 搬到上面')]):
    x0 = 12 + j * 178
    D.text(x0 + 84, 22, title, INK, 12.5, 'middle', True)
    kb(D, x0, 40, 16.8, 96, 60, 10, {m: (SOFT, NM[WH.index(m % 12)]) for m in ms}, fs=10)
    D.text(x0 + 84, 158, sub, GREY, 11)
D.text(270, 182, '三種排法都是 C 和弦：同樣的三個音名，只是誰在最下面不同', INK, 11.5, 'middle', True)
D.save('05-inversion', 'C 和弦的三種排法：原位是 C E G，根音 C 在最下面；第一轉位把 C 搬高八度變成 E G C；第二轉位再把 E 搬高變成 G C E；三種都是同一個和弦')

# ---------------------------------------------------------------- 第 6 章
D = Dia(540, 230, 12)
deg = [('I', 'C', 'C E G', SKY), ('ii', 'Dm', 'D F A', PINK), ('iii', 'Em', 'E G B', PINK), ('IV', 'F', 'F A C', SKY), ('V', 'G', 'G B D', SKY), ('vi', 'Am', 'A C E', PINK), ('vii°', 'Bdim', 'B D F', GREYF)]
for i, (r_, n, t, c) in enumerate(deg):
    x = 14 + i * 74
    D.box(x, 40, 68, 96, '', INK, c, r=8, sw=1.5)
    D.text(x + 34, 64, r_, INK, 17, 'middle', True); D.text(x + 34, 90, n, INK, 15, 'middle', True); D.text(x + 34, 114, t, GREY, 11)
D.text(14, 22, 'C 大調的七個和弦：在每一個音上面隔一個疊兩個', INK, 12.5, 'start', True)
D.box(14, 150, 68, 30, '家', INK, MINT, 12, r=6, sw=1.2, bold=True); D.box(236, 150, 68, 30, '離開', INK, SOFT, 12, r=6, sw=1.2, bold=True); D.box(310, 150, 68, 30, '想回家', INK, '#ffcf9e', 12, r=6, sw=1.2, bold=True)
D.text(14, 208, '大寫羅馬數字：大三和弦；小寫：小三和弦；° ：減三和弦', GREY, 11, 'start')
D.text(14, 224, '最常用的三個：I（主）、IV（下屬）、V（屬）', INK, 11.5, 'start', True)
D.save('06-degrees', 'C 大調音階上的七個和弦和它們的級數：一級 C、四級 F、五級 G 是大三和弦，二級 Dm、三級 Em、六級 Am 是小三和弦，七級是減三和弦；一級像家，四級像離開，五級最想回到一級')

arch('06-progs', '幾種常見的和弦進行，用級數和 C 大調的和弦表示：一四五一；一五六四；六四一五；一六四五；二五一；以及十二小節藍調', [
    N('I – IV – V – I', SKY, bold=True, br=[('C 大調', 'C – F – G – C', GREYF), ('感覺', '出門、走遠、回家：最基本的一句話', SOFT)]),
    N('I – V – vi – IV', SKY, bold=True, br=[('C 大調', 'C – G – Am – F', GREYF), ('感覺', '流行歌裡極常見；可以一直繞下去', SOFT)]),
    N('vi – IV – I – V', LILAC, bold=True, br=[('C 大調', 'Am – F – C – G', GREYF), ('感覺', '同樣四個和弦，從小和弦開始，比較感傷', SOFT)]),
    N('I – vi – IV – V', SKY, bold=True, br=[('C 大調', 'C – Am – F – G', GREYF), ('感覺', '1950 年代的老歌味道', SOFT)]),
    N('ii – V – I', MINT, bold=True, br=[('C 大調', 'Dm – G – C', GREYF), ('感覺', '爵士樂的基本句型：一步一步滑回家', SOFT)]),
], w=540, fs=12)

# ---------------------------------------------------------------- 第 7 章
ode = [4, 4, 5, 7, 7, 5, 4, 2, 0, 0, 2, 4, 4, 2, 2]
P = XY((0, 16), (-1, 9), 540, 250, xt=[1, 4, 8, 12, 15], yt=[0, 2, 4, 5, 7], xl='第幾個音', yl='離 Do 幾個半音', fs=12)
pts = [(i + 1, v) for i, v in enumerate(ode)]
for (a, b), (c, d) in zip(pts, pts[1:]): P.seg((a, b), (c, d), BLUE, 2)
for a, b in pts: P.pt(a, b, '', RED, r=5)
for v, t in [(0, 'Do'), (2, 'Re'), (4, 'Mi'), (5, 'Fa'), (7, 'Sol')]: P.lab(15.4, v, t, GREY, fs=11)
P.lab(1, 8.4, '〈歡樂頌〉的第一句：每一步都只走到隔壁的音（級進），或原地重複', INK, fs=12, bold=True)
P.save('07-contour', '歡樂頌第一句的旋律線：十五個音畫成高低起伏的折線，先往上走到 Sol，再一路往下走到 Do，然後回到 Mi；每一步都只移到相鄰的音或停在原地，沒有任何跳進')

flowh('07-phrase', '一段八小節旋律常見的結構：先有一個兩小節的動機，接著重複它但稍微改變，然後發展、走到最高點，最後回到主音結束；前半像問句，後半像答句', ['動機\n（1–2 小節）\n一個好記的小點子', '重複\n（3–4 小節）\n再說一次，改一點', '發展\n（5–6 小節）\n走遠、到最高點', '結束\n（7–8 小節）\n回到 Do'], fs=11.5, bh=74)

# ---------------------------------------------------------------- 第 8 章
D = Dia(540, 290, 12)
def wavepanel(x, y, title, f, desc, col):
    D.box(x, y, 256, 128, '', LINE, '#fff', r=8, sw=1.2)
    D.text(x + 12, y + 20, title, INK, 13.5, 'start', True); D.text(x + 244, y + 20, desc, GREY, 10.5, 'end')
    D.line([(x + 14, y + 76), (x + 242, y + 76)], LINE, 1)
    pts = [(x + 14 + 228 * i / 400, y + 76 - 36 * f((i / 400 * 2) % 1)) for i in range(401)]
    D.line(pts, col, 2.4)
wavepanel(10, 10, '正弦波', lambda p: math.sin(2 * math.pi * p), '最單純：只有基音', BLUE)
wavepanel(274, 10, '三角波', lambda p: 4 * abs(p - 0.5) - 1 if True else 0, '柔和，像笛子', GREEN)
wavepanel(10, 150, '方波', lambda p: 1 if p < 0.5 else -1, '空心、像電玩、像單簧管', ORANGE)
wavepanel(274, 150, '鋸齒波', lambda p: 1 - 2 * p, '最亮、最滿，像弦樂和銅管', RED)
D.save('08-waves', '合成器最基本的四種波形：正弦波是平滑的波浪，只有基音；三角波是直線的上上下下，聲音柔和；方波在高和低之間瞬間跳動，聲音空心像老電玩；鋸齒波斜斜下降再瞬間跳回，聲音最亮最滿')

D = Dia(540, 250, 12)
def spec(x, y, title, amp, col, note_):
    D.text(x, y + 14, title, INK, 13, 'start', True); D.text(x + 250, y + 14, note_, GREY, 10.5, 'end')
    D.line([(x, y + 100), (x + 250, y + 100)], INK, 1.2)
    for n in range(1, 11):
        a = amp(n); hh = 76 * a
        if a > 0: D.box(x + 8 + (n - 1) * 24, y + 100 - hh, 14, hh, '', col, col, r=1, sw=0.5)
        D.text(x + 15 + (n - 1) * 24, y + 114, str(n), GREY, 10)
spec(14, 4, '正弦波', lambda n: 1 if n == 1 else 0, BLUE, '只有第 1 個')
spec(280, 4, '三角波', lambda n: (1 / n ** 2) if n % 2 else 0, GREEN, '只有奇數，掉得很快')
spec(14, 128, '方波', lambda n: (1 / n) if n % 2 else 0, ORANGE, '只有奇數：1、3、5…')
spec(280, 128, '鋸齒波', lambda n: 1 / n, RED, '每一個都有')
D.save('08-spectra', '四種波形的泛音成分，橫軸是第幾個泛音：正弦波只有第一個；三角波只有奇數的泛音而且越高越弱得很快；方波只有奇數的泛音，強度是幾分之一；鋸齒波每一個泛音都有，所以聲音最亮')

# ---------------------------------------------------------------- 第 9 章
D = Dia(540, 230, 12.5)
bx = [(20, '振盪器', '產生波形\n決定音高', SKY), (160, '濾波器', '削掉一部分泛音\n決定亮暗', SOFT), (300, '放大器', '控制音量\n隨時間變化', MINT), (440, '輸出', '喇叭\n耳機', GREYF)]
for x, t, d, c in bx:
    D.box(x, 40, 84, 70, '', INK, c, r=8, sw=1.6); D.text(x + 42, 64, t, INK, 13.5, 'middle', True); D.text(x + 42, 82, d, INK, 10)
for x in (104, 244, 384): D.arrow(x + 2, 75, x + 54, 75, INK, 2.4)
D.box(160, 160, 84, 44, '包絡', INK, PINK, 13, r=8, sw=1.4, bold=True); D.box(300, 160, 84, 44, '包絡', INK, PINK, 13, r=8, sw=1.4, bold=True); D.box(20, 160, 84, 44, 'LFO', INK, LILAC, 13, r=8, sw=1.4, bold=True)
D.arrow(202, 160, 202, 112, RED, 2, dash=None) if False else D.line([(202, 160), (202, 114)], RED, 2, '5 4', 'end')
D.line([(342, 160), (342, 114)], RED, 2, '5 4', 'end'); D.line([(62, 160), (62, 114)], PURPLE, 2, '5 4', 'end')
D.text(270, 22, '聲音走的路（實線）', INK, 12, 'middle', True); D.text(270, 224, '控制它們的訊號（虛線）：不發出聲音，只負責「轉旋鈕」', GREY, 11)
D.text(482, 140, '鍵盤或編曲器\n告訴振盪器\n彈哪個音', GREY, 10.5)
D.save('09-chain', '減法合成器的訊號流程：振盪器產生波形並決定音高，接到濾波器削掉一部分泛音，再接到放大器控制音量，最後輸出到喇叭；包絡和低頻振盪器不發出聲音，只用來控制濾波器、放大器和音高隨時間變化')

lp = lambda lf, Q: 20 * math.log10(1 / math.sqrt((1 - (10 ** lf / 1000) ** 2) ** 2 + ((10 ** lf / 1000) / Q) ** 2))
P = XY((2, 4), (-36, 18), 540, 260, xt=[2, 2.5, 3, 3.5, 4], yt=[-36, -24, -12, 0, 12], xl='頻率（赫茲，每一格是三倍多）', yl='留下多少（分貝）', fs=12)
P.fill(lambda x: max(-36, lp(x, 0.7)), 2, 4, SKY, g=lambda x: -36)
P.fn(lambda x: max(-36, lp(x, 0.7)), BLUE, sw=2.6); P.fn(lambda x: max(-36, lp(x, 4)), RED, sw=2.2, dash='6 4')
P.seg((3, -36), (3, 16), GREY, 1.4, '4 4')
P.lab(3.04, 15, '截止頻率：1,000 赫茲', INK, fs=12, bold=True); P.lab(2.05, 4, '低的頻率：原樣通過', BLUE, fs=12, bold=True); P.lab(3.3, 5, '高的頻率：越高削得越多', BLUE, fs=12, bold=True)
P.lab(2.05, -16, '共振調高（紅色虛線）：\n截止頻率附近反而被加強', RED, fs=11.5, bold=True)
P.save('09-lowpass', '低通濾波器的作用：低於截止頻率的聲音原樣通過，高於截止頻率的越高被削掉越多；把共振調高，截止頻率附近的聲音反而被加強，形成一個尖峰，聲音會有哇哇的鼻音感')

# ---------------------------------------------------------------- 第 10 章
D = Dia(540, 250, 12.5)
x0, yb, yt = 50, 200, 50; ys = 110
pts = [(x0, yb), (x0 + 70, yt), (x0 + 150, ys), (x0 + 310, ys), (x0 + 440, yb)]
D.raw(f'<path d="M {x0} {yb} L {x0+70} {yt} L {x0+150} {ys} L {x0+310} {ys} L {x0+440} {yb} Z" fill="{SKY}" stroke="none"/>')
D.line(pts, BLUE, 3); D.line([(x0, yb), (x0 + 460, yb)], INK, 1.4, arrow='end'); D.line([(x0, yb), (x0, 30)], INK, 1.4, arrow='end')
D.text(x0 + 464, yb + 16, '時間', INK, 11.5, 'end'); D.text(x0 - 6, 28, '音量', INK, 11.5, 'end')
for xa, xb, t, d in [(x0, x0 + 70, 'A 起音', '多快變大聲'), (x0 + 70, x0 + 150, 'D 衰減', '多快降下來'), (x0 + 150, x0 + 310, 'S 持續', '按著時的音量'), (x0 + 310, x0 + 440, 'R 釋放', '放開後多久消失')]:
    D.line([(xa, yb + 8), (xb, yb + 8)], RED, 1.6, arrow='both'); D.text((xa + xb) / 2, yb + 24, t, RED, 12.5, 'middle', True); D.text((xa + xb) / 2, yb + 40, d, GREY, 10.5)
for x in (x0 + 70, x0 + 150, x0 + 310): D.line([(x, yb), (x, 40)], LINE, 1.2, '4 4')
D.text(x0 + 4, 22, '▼ 按下琴鍵', GREEN, 11.5, 'start', True); D.text(x0 + 310, 22, '▼ 放開琴鍵', GREEN, 11.5, 'middle', True)
D.line([(x0 + 150, ys), (x0 - 2, ys)], GREY, 1, '3 3'); D.text(x0 + 256, ys - 12, '這個高度是 S（是「多大聲」，不是時間）', INK, 10.5)
D.save('10-adsr', '包絡的四個階段：按下琴鍵後，起音 A 是音量從零升到最大要多久，衰減 D 是從最大降到持續音量要多久，持續 S 是按著不放時維持的音量，放開琴鍵後，釋放 R 是音量降回零要多久')

D = Dia(540, 170, 12)
pre = [('撥弦、鋼琴', [(0, 0), (4, 1), (60, 0.25), (100, 0)], '起音快、馬上變小'), ('風琴', [(0, 0), (4, 1), (6, 1), (86, 1), (92, 0)], '一按就滿、一放就停'), ('弦樂、合成墊音', [(0, 0), (40, 1), (50, 0.9), (76, 0.9), (112, 0)], '慢慢進來、慢慢消失'), ('鼓、打擊', [(0, 0), (2, 1), (22, 0), (100, 0)], '極短的一下')]
for i, (t, pts_, d) in enumerate(pre):
    x = 12 + i * 132
    D.box(x, 10, 124, 150, '', LINE, '#fff', r=8, sw=1.2); D.text(x + 62, 30, t, INK, 12.5, 'middle', True)
    D.line([(x + 8, 120), (x + 118, 120)], INK, 1)
    D.line([(x + 8 + a * 0.95, 120 - b * 70) for a, b in pts_], BLUE, 2.6)
    D.text(x + 62, 146, d, GREY, 10.5)
D.save('10-presets', '四種典型的包絡形狀：撥弦和鋼琴起音很快然後馬上變小；風琴一按就是最大聲，一放開就停；弦樂和合成墊音慢慢進來、慢慢消失；鼓和打擊樂器只有極短的一下')

# ---------------------------------------------------------------- 第 11 章
D = Dia(540, 260, 12)
def lforow(y, title, sub, f, col):
    D.text(14, y + 4, title, INK, 13.5, 'start', True); D.text(14, y + 22, sub, GREY, 10.5, 'start')
    D.box(170, y - 30, 356, 64, '', LINE, '#fff', r=6, sw=1.1)
    D.line([(170 + 356 * i / 300, y + 2 - f(i / 300)) for i in range(301)], col, 2.2)
lforow(48, '顫音', 'LFO 控制音高\n音忽高忽低', lambda t: 18 * math.sin(2 * math.pi * 6 * t), BLUE)
lforow(130, '震音', 'LFO 控制音量\n聲音忽大忽小', lambda t: 24 * math.sin(2 * math.pi * 40 * t) * (0.6 + 0.4 * math.sin(2 * math.pi * 5 * t)), GREEN)
lforow(212, '哇哇', 'LFO 控制濾波器\n聲音忽亮忽暗', lambda t: 22 * (2 * ((t * 12) % 1) - 1) * (0.25 + 0.75 * (0.5 + 0.5 * math.sin(2 * math.pi * 2 * t))) , RED)
D.text(348, 12, 'LFO：一秒鐘只振動幾次的振盪器，慢到聽不見，只拿來「搖」別的旋鈕', INK, 10.5)
D.save('11-lfo', '低頻振盪器的三種用法：接到音高，音忽高忽低，叫顫音；接到音量，聲音忽大忽小，叫震音；接到濾波器的截止頻率，聲音忽亮忽暗，像在說哇哇')

D = Dia(540, 230, 12)
def fmrow(y, title, f, col):
    D.text(14, y - 34, title, INK, 12.5, 'start', True)
    D.box(14, y - 26, 512, 64, '', LINE, '#fff', r=6, sw=1.1)
    D.line([(14 + 512 * i / 600, y + 6 - 24 * f(i / 600)) for i in range(601)], col, 2.2)
fmrow(60, '原來的正弦波（載波）', lambda t: math.sin(2 * math.pi * 4 * t), BLUE)
fmrow(170, '用另一個快兩倍的振盪器去搖它的頻率（調變指數 3）：波形變複雜了，多出很多泛音', lambda t: math.sin(2 * math.pi * 4 * t + 3 * math.sin(2 * math.pi * 8 * t)), RED)
D.text(270, 224, '搖得越用力，泛音越多、聲音越亮；兩個振盪器的頻率比決定泛音的排列', GREY, 11)
D.save('11-fm', '頻率調變合成：上面是一個單純的正弦波；下面是用另一個頻率快兩倍的振盪器去快速改變它的頻率之後的波形，變得彎彎曲曲，多出很多泛音，聲音從單純變得明亮而複雜')

# ---------------------------------------------------------------- 第 12 章
D = Dia(540, 280, 11.5)
rowsn = ['A', 'G', 'E', 'D', 'C', 'A']
mel12 = {0: 5, 2: 4, 3: 3, 4: 2, 6: 3, 8: 1, 10: 2, 11: 3, 12: 4, 14: 5}
gx, gy, cw, chh = 62, 30, 29, 22
for r in range(6):
    D.text(gx - 8, gy + r * chh + 15, rowsn[r], INK, 12, 'end', True)
    for c in range(16):
        on = mel12.get(c) == r
        D.box(gx + c * cw, gy + r * chh, cw - 3, chh - 3, '', INK if on else LINE, BLUE if on else ('#fff' if (c // 4) % 2 == 0 else GREYF), r=3, sw=1.2 if on else 0.8)
dr = [('大鼓', [0, 4, 8, 12], RED), ('小鼓', [4, 12], ORANGE), ('鈸', list(range(0, 16, 2)), YEL)]
for r, (n, on, col) in enumerate(dr):
    y = gy + 6 * chh + 12 + r * chh
    D.text(gx - 8, y + 15, n, INK, 11.5, 'end', True)
    for c in range(16):
        D.box(gx + c * cw, y, cw - 3, chh - 3, '', INK if c in on else LINE, col if c in on else ('#fff' if (c // 4) % 2 == 0 else GREYF), r=3, sw=1.2 if c in on else 0.8)
for b in range(4): D.text(gx + b * 4 * cw + 2 * cw - 2, 20, f'第 {b+1} 拍', GREY, 11)
px = gx + 6 * cw - 2
D.line([(px, 24), (px, gy + 9 * chh + 14)], GREEN, 2.4); D.text(px, gy + 9 * chh + 30, '▲ 播放到這一格', GREEN, 11.5, 'middle', True)
D.text(gx, 270, '橫的一格是十六分之一小節；直的一列是一個音高或一種鼓。有顏色的格子，輪到它就發聲', GREY, 10.5, 'start')
D.text(20, gy + 60, '旋\n律', BLUE, 11, 'middle', True); D.text(20, gy + 6 * chh + 36, '鼓', RED, 11, 'middle', True)
D.save('12-grid', '步進編曲器的格子：橫向把一小節切成十六格，縱向上面六列是旋律的音高、下面三列是大鼓、小鼓和鈸；塗上顏色的格子，播放的直線掃到它的時候就發出聲音，到最後一格再從頭開始')

arch('12-midi', 'MIDI 傳的是指令，不是聲音：按下琴鍵時送出一則訊息，內容是按下哪一個音、多用力；接收的樂器或電腦收到後，用自己的音色把聲音做出來；放開琴鍵時再送一則結束的訊息', [
    N('按下鍵盤上的中央 C', SKY, bold=True),
    N('送出一則訊息：「音符開始」', SOFT, br=[('哪一個音', '60 號（中央 C；每個半音加 1，A4 是 69）', GREYF), ('多用力', '力度 100（範圍 0 到 127）', GREYF), ('哪個頻道', '1（最多 16 個頻道，各接一種樂器）', GREYF)]),
    N('接收的樂器或電腦：用「自己的音色」發出這個音', MINT, br=[('所以', '同一份 MIDI，接鋼琴就是鋼琴，接合成器就是合成器', GREYF)]),
    N('放開琴鍵：送出「音符結束」', SOFT),
    N('MIDI 檔裡沒有聲音，只有「什麼時候、哪個音、多用力、多久」', PINK, bold=True),
], w=540, fs=12)

# ---------------------------------------------------------------- 第 13 章
P = XY((0, 2), (-1.8, 1.8), 540, 240, xt=[0, 0.5, 1, 1.5, 2], yt=[-1, 0, 1], xl='時間（兩個週期）', yl='訊號的大小', fs=12)
P.fn(lambda t: 1.6 * math.sin(2 * math.pi * t), GREY, sw=1.6, dash='5 4')
P.fn(lambda t: max(-1, min(1, 1.6 * math.sin(2 * math.pi * t))), RED, sw=3)
P.fn(lambda t: 0.8 * math.sin(2 * math.pi * t), BLUE, sw=2.4)
P.seg((0, 1), (2, 1), INK, 1.2, '3 3'); P.seg((0, -1), (2, -1), INK, 1.2, '3 3')
P.lab(0.52, 1.14, '系統能表示的最大值', INK, fs=11.5); P.lab(0.02, -1.5, '藍：留有餘裕，波形完整', BLUE, fs=12, bold=True); P.lab(1.02, -1.5, '紅：太大聲，頭被削平了（削波）', RED, fs=12, bold=True)
P.save('13-clip', '音量超過上限時的削波失真：藍色的波形留有餘裕，形狀完整；紅色的波形太大，超過系統能表示的最大值的部分被削平，原本圓滑的波峰變成平頂，聽起來是刺耳的爆音')

q = lambda v, n: (math.floor((v + 1) / 2 * n) + 0.5) / n * 2 - 1 if v < 1 else (n - 0.5) / n * 2 - 1
P = XY((0, 1.5), (-1.55, 1.75), 540, 250, xt=[0, 0.5, 1, 1.5], yt=[-1, 0, 1], xl='時間', yl='訊號的大小', fs=12)
P.fn(lambda t: math.sin(2 * math.pi * t), BLUE, sw=2)
P.curve([p for i in range(600) for p in [(1.5 * i / 600, q(math.sin(2 * math.pi * 1.5 * i / 600), 8))]], RED, 2.4)
P.lab(0.02, 1.58, '藍：原來平滑的波形', BLUE, fs=12, bold=True); P.lab(0.62, 1.58, '紅：只有 3 個位元（8 個階梯）', RED, fs=12, bold=True)
P.lab(0.02, -1.38, '位元越少，階梯越粗，多出來的誤差聽起來是沙沙的雜訊', INK, fs=11.5)
P.save('13-bits', '位元深度不夠時的樣子：藍色是原來平滑的波形，紅色是只用 3 個位元、也就是只有 8 個高度可以選的結果，變成一階一階的樓梯；階梯和原來波形之間的誤差，聽起來是沙沙的雜訊')

D = Dia(540, 250, 12)
lx = lambda f: 60 + (math.log10(f) - math.log10(20)) / 3 * 460
for f, t in [(20, '20'), (50, '50'), (100, '100'), (200, '200'), (500, '500'), (1000, '1 千'), (2000, '2 千'), (5000, '5 千'), (10000, '1 萬'), (20000, '2 萬')]:
    D.line([(lx(f), 28), (lx(f), 212)], LINE, 1, '3 4'); D.text(lx(f), 228, t, GREY, 10.5)
D.text(290, 246, '頻率（赫茲）', INK, 11)
for i, (n, a, b, c) in enumerate([('大鼓', 40, 120, RED), ('貝斯', 50, 300, ORANGE), ('和弦', 200, 2500, GREEN), ('主旋律', 400, 5000, BLUE), ('小鼓', 150, 6000, PURPLE), ('鈸', 5000, 16000, YEL)]):
    y = 34 + i * 30
    D.box(lx(a), y, lx(b) - lx(a), 22, '', c, c, r=5, sw=1); D.text(54, y + 16, n, INK, 12, 'end', True)
D.text(lx(20) + 4, 20, '低', INK, 11, 'start', True); D.text(lx(20000) - 4, 20, '高', INK, 11, 'end', True)
D.save('13-bands', '混音時每個聲部佔的頻率範圍：大鼓和貝斯在最低的地方，和弦在中間，主旋律在中間偏高，鈸在最高；大鼓和貝斯重疊在一起，和弦和主旋律也重疊，重疊太多的地方聲音會糊，需要用音量和等化器分開')

# ---------------------------------------------------------------- 第 14 章
flowv('14-plan', '寫一段八小節曲子的步驟：先定速度和調，選一組和弦進行，放上鼓，加上低音，寫旋律，選音色，調整音量，最後多聽幾次、修改', ['定速度和調（例如每分鐘 100 拍、C 大調）', '選一組四個和弦的進行，重複兩次', '放上鼓：大鼓、小鼓、鈸', '加低音：跟著每個和弦的根音', '寫旋律：先兩小節的動機，再重複、發展、結束', '選音色、調音量，不要爆音', '放一天再聽，改掉不喜歡的地方'], back=(6, 4, '不滿意：回去改'), w=440, bh=34, gap=12, fs=12)

D = Dia(540, 200, 12)
tr = [('旋律', BLUE, [0, 0, 1, 1, 1, 1, 1, 1]), ('和弦', GREEN, [0, 0, 0, 0, 1, 1, 1, 1]), ('低音', ORANGE, [0, 1, 1, 1, 1, 1, 1, 1]), ('鼓', RED, [1, 1, 1, 1, 1, 1, 1, 0.5])]
for b in range(8): D.text(86 + b * 55 + 26, 22, str(b + 1), GREY, 11.5)
D.text(14, 22, '小節', GREY, 11, 'start')
for r, (n, c, on) in enumerate(tr):
    y = 34 + r * 36; D.text(70, y + 20, n, INK, 12.5, 'end', True)
    for b in range(8):
        D.box(86 + b * 55, y, 52, 30, '', LINE, '#fff', r=4, sw=0.8)
        if on[b]: D.box(86 + b * 55, y, 52 * on[b], 30, '', c, c, r=4, sw=1)
D.text(270, 192, '不必每個聲部從頭到尾都在：一個一個加進來，最後一小節留一點空，聽起來就有變化', INK, 11.5, 'middle', True)
D.save('14-layers', '八小節的編排示意：鼓從第一小節開始，低音第二小節加入，旋律第三小節加入，和弦第五小節加入，最後一小節鼓只打一半留出空間；聲部一個一個加進來，聽起來有層次和變化')
print('figs ok')
