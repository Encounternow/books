#!/usr/bin/env python3
"""《看起來對了》的圖。用法：python3 design/figs/part1.py"""
import sys, pathlib, math, colorsys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / 'tools'))
from figlib import *

setbook('design')
SOFT, SKY, PINK, MINT, LILAC, GREYF = '#fff8c5', '#ddf4ff', '#ffd8d3', '#dafbe1', '#ecdcff', '#f6f8fa'
LINE = '#c9d1d9'


def hsl(h, s, l):
    r, g, b = colorsys.hls_to_rgb(h / 360, l / 100, s / 100)
    return '#%02x%02x%02x' % (round(r * 255), round(g * 255), round(b * 255))


def lin(c):
    c /= 255
    return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4


def lum(hexc):
    r, g, b = (int(hexc[i:i + 2], 16) for i in (1, 3, 5))
    return 0.2126 * lin(r) + 0.7152 * lin(g) + 0.0722 * lin(b)


def ratio(a, b):
    la, lb = sorted([lum(a), lum(b)], reverse=True)
    return (la + 0.05) / (lb + 0.05)


def deut(hexc):
    """模擬綠色弱（Machado 2009，嚴重度 1.0），在線性 RGB 裡做"""
    r, g, b = (lin(int(hexc[i:i + 2], 16)) for i in (1, 3, 5))
    m = [(0.367322, 0.860646, -0.227968), (0.280085, 0.672501, 0.047413), (-0.011820, 0.042940, 0.968881)]
    out = []
    for row in m:
        v = max(0, min(1, row[0] * r + row[1] * g + row[2] * b))
        v = 12.92 * v if v <= 0.0031308 else 1.055 * v ** (1 / 2.4) - 0.055
        out.append(round(max(0, min(1, v)) * 255))
    return '#%02x%02x%02x' % tuple(out)


def bars(D, x, y, w, n, gap=12, h=5, c=LINE, last=0.6):
    """幾行灰色的橫條，代表內文"""
    for i in range(n):
        D.raw(f'<rect x="{x}" y="{y + i * gap}" width="{w * (last if i == n - 1 else 1):.1f}" height="{h}" rx="2" fill="{c}"/>')
    return D


def frame(D, x, y, w, h, title='', fill='#fff'):
    D.box(x, y, w, h, '', fill=fill, r=6, sw=1.5, c='#8b949e')
    if title:
        D.text(x + w / 2, y - 8, title, INK, 13, bold=True)
    return D


# ---------------------------------------------------------------- 第 1 章
D = Dia(540, 280, 12)
for i, (ti, note, kind) in enumerate([('只有一塊平板', '沒地方抓，只能推。\n不用想。', 0), ('直的把手', '看起來可以握住，\n手自然就拉。', 1), ('把手，但其實要推', '形狀說「拉」，功能是「推」：\n只好貼一張字。', 2)]):
    x = 30 + i * 176
    D.box(x, 20, 120, 170, '', fill=SOFT, r=3)
    if kind == 0:
        D.box(x + 86, 80, 22, 50, '', fill='#c9d1d9', r=2, sw=1.5)
    else:
        D.line([(x + 98, 76), (x + 98, 134)], INK, 6)
    if kind == 2:
        D.box(x + 30, 60, 44, 26, '推', fill='#fff', c=RED, fs=14, bold=True, r=3)
    D.text(x + 60, 212, ti, INK, 13, bold=True)
    for k, ln in enumerate(note.split('\n')):
        D.text(x + 60, 232 + k * 16, ln, GREY, 11)
D.text(270, 274, '需要貼字說明的門，就是設計沒有做好的門', RED, 12, bold=True)
D.save('01-doors', '三扇門的比較：只有平板的門只能推，直的把手讓人自然去拉，這兩種都不用想；第三扇有把手卻要用推的，形狀和功能不合，只好貼字說明')

D = Dia(540, 250, 12)
def stove(x0, title, knobs, note):
    D.text(x0 + 110, 18, title, INK, 13, bold=True)
    D.box(x0, 28, 220, 150, '', fill=GREYF, r=6, sw=1.5)
    bs = [(x0 + 60, 70), (x0 + 160, 70), (x0 + 60, 132), (x0 + 160, 132)]
    cols = [RED, BLUE, GREEN, ORANGE]
    for (bx, by), c in zip(bs, cols):
        D.circle(bx, by, 22, c, '#fff', 3)
    for (kx, ky), c in zip(knobs, cols):
        D.circle(kx, ky, 9, c, c, 1)
    for k, ln in enumerate(note.split('\n')):
        D.text(x0 + 110, 236 + k * 15, ln, GREY, 11)
stove(20, '旋鈕排成一排', [(60, 200), (100, 200), (140, 200), (180, 200)], '哪一個管哪一口？要看標示、要記')
stove(300, '旋鈕照爐口的位置排', [(388, 188), (432, 188), (388, 207), (432, 207)], '左上的旋鈕管左上的爐口：不用想')
D.save('01-stove', '瓦斯爐旋鈕的兩種排法：四個旋鈕排成一排時看不出哪個管哪個爐口；照爐口的相對位置排成兩排兩列，一看就知道，這叫對應')

# ---------------------------------------------------------------- 第 2 章
D = Dia(540, 300, 12)
frame(D, 20, 30, 230, 250, '每一行都一樣大')
for i, ln in enumerate(['社區園遊會', '5 月 18 日星期六上午 9 點到下午 4 點', '地點：中央公園大草坪', '美食攤位、闖關遊戲、二手市集', '歡迎全家一起來', '主辦：里辦公處']):
    D.text(36, 70 + i * 30, ln, INK, 12, 'start')
frame(D, 290, 30, 230, 250, '有大有小')
D.text(306, 86, '社區園遊會', INK, 32, 'start', True)
D.text(306, 126, '5 月 18 日（六）', RED, 20, 'start', True)
D.text(306, 150, '上午 9 點到下午 4 點', INK, 14, 'start')
D.text(306, 182, '中央公園大草坪', INK, 15, 'start', True)
D.text(306, 222, '美食攤位、闖關遊戲、二手市集', GREY, 11, 'start').text(306, 240, '歡迎全家一起來', GREY, 11, 'start').text(306, 266, '主辦：里辦公處', GREY, 10, 'start')
for n, (x, y) in enumerate([(498, 76), (498, 120), (498, 177), (498, 230)]):
    D.circle(x, y, 10, BLUE, '#fff', 1.5).text(x, y + 4, str(n + 1), BLUE, 11, bold=True)
D.text(135, 296, '不知道要先看哪裡', GREY, 11).text(405, 296, '眼睛照 1、2、3、4 的順序走', BLUE, 11)
D.save('02-hier', '同一張海報的兩種做法：左邊每一行字都一樣大，看不出重點；右邊標題最大、日期其次、地點再其次、細節最小，眼睛自然照重要的順序看')

D = Dia(540, 246, 12)
for i, (ti, path, note) in enumerate([('字多的頁面：像 F', [(40, 46), (220, 46), (40, 46), (40, 86), (170, 86), (40, 86), (40, 190)], '先橫著掃第一行，往下、再掃短一點，\n之後只沿著左邊往下看'), ('字少的頁面：像 Z', [(40, 46), (220, 46), (40, 186), (220, 186)], '左上 → 右上 → 左下 → 右下')]):
    x0 = 20 + i * 270
    frame(D, x0, 26, 230, 176, ti)
    if i == 0:
        for r in range(7):
            bars(D, x0 + 16, 44 + r * 22, 198 * (1 if r < 2 else 0.9), 1)
    else:
        D.box(x0 + 16, 40, 60, 18, '', fill=LINE, r=3, sw=0).box(x0 + 150, 40, 64, 18, '', fill=LINE, r=3, sw=0)
        D.box(x0 + 40, 80, 150, 70, '', fill='#eaeef2', r=4, sw=0)
        D.box(x0 + 16, 172, 90, 18, '', fill=LINE, r=3, sw=0).box(x0 + 150, 168, 64, 26, '', fill='#ffb3ac', r=5, sw=0)
    D.line([(x0 - 20 + px, py) for px, py in path], RED, 2.5, arrow='end')
    for k, ln in enumerate(note.split('\n')):
        D.text(x0 + 115, 222 + k * 15, ln, GREY, 11)
D.save('02-scan', '眼睛掃過版面的兩種常見路線：字多的頁面像英文字母 F，先橫掃上面再沿左邊往下；字少的頁面像 Z，從左上到右上、斜到左下、再到右下')

# ---------------------------------------------------------------- 第 3 章
D = Dia(540, 280, 12)
frame(D, 20, 30, 230, 232, '間隔都一樣')
frame(D, 290, 30, 230, 232, '標籤靠近自己的格子')
labs = ['姓名', '電話', '地址']
for i, s in enumerate(labs):
    y = 48 + i * 70
    D.text(36, y + 12, s, INK, 13, 'start').box(36, y + 35, 198, 24, '', fill=GREYF, r=4, sw=1.2, c='#8b949e')
    y2 = 46 + i * 72
    D.text(306, y2 + 12, s, INK, 13, 'start', True).box(306, y2 + 18, 198, 24, '', fill=GREYF, r=4, sw=1.2, c='#8b949e')
D.text(135, 276, '「電話」是上面那格還是下面那格的？', RED, 11).text(405, 276, '一看就知道誰跟誰一組', GREEN, 11)
D.save('03-prox', '表單的兩種排法：左邊標籤和上下兩個格子的距離一樣，分不出它屬於哪一格；右邊標籤緊貼自己的格子、組和組之間拉開，一看就知道誰和誰一組')

D = Dia(540, 250, 12)
frame(D, 20, 30, 230, 200, '各放各的')
frame(D, 290, 30, 230, 200, '靠同一條線')
offs = [18, 40, 8, 54, 26]
for i in range(5):
    y = 50 + i * 34
    w = [120, 150, 90, 130, 100][i]
    D.box(20 + 16 + offs[i], y, w, 20, '', fill=LINE if i else '#8b949e', r=3, sw=0)
    D.box(290 + 24, y, w, 20, '', fill=LINE if i else '#8b949e', r=3, sw=0)
D.line([(314, 36), (314, 224)], RED, 1.5, dash='5 4')
D.text(135, 246, '每個東西有自己的左邊界：亂', GREY, 11).text(405, 246, '看不見的一條線，把它們串起來', RED, 11)
D.save('03-align', '對齊的效果：左邊五個方塊各有各的左邊界，看起來零亂；右邊全部靠齊同一條看不見的直線，就顯得整齊、有關聯')

# ---------------------------------------------------------------- 第 4 章
D = Dia(540, 250, 12)
frame(D, 20, 30, 230, 196, '差一點點：像是弄錯')
frame(D, 290, 30, 230, 196, '差很多：一看就是故意的')
D.text(36, 70, '本週特價', INK, 15, 'start').text(36, 94, '全麥吐司買二送一，只到星期五', '#57606a', 13, 'start')
D.text(36, 150, '營業時間', '#6e7781', 14, 'start').text(36, 172, '每天早上七點到晚上八點', '#8b949e', 13, 'start')
D.text(306, 80, '本週特價', INK, 30, 'start', True).text(306, 104, '全麥吐司買二送一，只到星期五', '#57606a', 12, 'start')
D.text(306, 160, '營業時間', INK, 18, 'start', True).text(306, 182, '每天早上七點到晚上八點', '#57606a', 12, 'start')
D.text(135, 244, '15 和 13 級、深灰和灰', GREY, 11).text(405, 244, '大小差兩倍以上，再加粗', GREY, 11)
D.save('04-contrast', '對比要夠大：左邊標題和內文只差一點點大小和顏色，看起來像是排版出錯；右邊標題大兩倍以上又加粗，一看就知道哪個是標題')

D = Dia(540, 260, 12)
frame(D, 20, 30, 230, 212, '每張卡片各做各的')
frame(D, 290, 30, 230, 212, '同一套規則重複三次')
sty = [(2, SKY, 'start', 14, True), (14, SOFT, 'middle', 12, False), (0, PINK, 'end', 16, True)]
for i, (r, col, anc, fs, bd) in enumerate(sty):
    y = 44 + i * 64
    D.box(34, y, 202, 52, '', fill=col, r=r, sw=1.2, c='#8b949e')
    tx = {'start': 46, 'middle': 135, 'end': 224}[anc]
    D.text(tx, y + 22, ['吐司', '可頌', '貝果'][i], INK, fs, anc, bd).text(tx, y + 40, ['每條 60 元', '每個 45 元', '每個 35 元'][i], GREY, 11, anc)
    D.box(304, y, 202, 52, '', fill='#fff', r=8, sw=1.2, c='#8b949e')
    D.box(314, y + 10, 32, 32, '', fill=SOFT, r=6, sw=0)
    D.text(358, y + 22, ['吐司', '可頌', '貝果'][i], INK, 14, 'start', True).text(358, y + 40, ['每條 60 元', '每個 45 元', '每個 35 元'][i], GREY, 11, 'start')
D.text(135, 256, '眼睛每一張都要重新學一次', GREY, 11).text(405, 256, '學會一張，就會看全部', GREEN, 11)
D.save('04-repeat', '重複的效果：左邊三張卡片的圓角、顏色、文字位置都不同，每張都要重新看懂；右邊三張用同一套樣式，看懂一張就懂全部')

# ---------------------------------------------------------------- 第 5 章
D = Dia(540, 250, 12)
def cross(x, kind):
    cx, cy = x + 70, 110
    if kind == 0:      # 明體：橫細直粗，橫畫尾端有三角形
        D.raw(f'<rect x="{cx - 52}" y="{cy - 3}" width="104" height="6" fill="{INK}"/>')
        D.raw(f'<path d="M{cx + 30} {cy - 3}L{cx + 44} {cy - 14}L{cx + 52} {cy - 3}z" fill="{INK}"/>')
        D.raw(f'<path d="M{cx - 9} {cy - 58}L{cx + 9} {cy - 64}L{cx + 9} {cy + 62}L{cx - 9} {cy + 62}z" fill="{INK}"/>')
    elif kind == 1:    # 黑體：粗細一致
        D.raw(f'<rect x="{cx - 52}" y="{cy - 7}" width="104" height="14" fill="{INK}"/>')
        D.raw(f'<rect x="{cx - 7}" y="{cy - 62}" width="14" height="124" fill="{INK}"/>')
    else:              # 圓體
        D.raw(f'<rect x="{cx - 52}" y="{cy - 7}" width="104" height="14" rx="7" fill="{INK}"/>')
        D.raw(f'<rect x="{cx - 7}" y="{cy - 62}" width="14" height="124" rx="7" fill="{INK}"/>')
for i, (nm, d1, d2) in enumerate([('明體（宋體）', '橫畫細、直畫粗', '筆畫尾端有小三角'), ('黑體', '筆畫粗細一樣', '沒有裝飾'), ('圓體', '粗細一樣', '筆畫兩端是圓的')]):
    x = 30 + i * 170
    D.box(x, 30, 140, 160, '', fill='#fff', r=6, sw=1.2, c='#8b949e')
    cross(x, i)
    D.text(x + 70, 210, nm, INK, 13, bold=True).text(x + 70, 228, d1, GREY, 11).text(x + 70, 243, d2, GREY, 11)
D.text(270, 18, '同一個「十」字，三種字體的筆畫', INK, 12)
D.save('05-fonts', '三種中文字體的筆畫特徵：明體的橫畫細直畫粗、橫畫尾端有小三角形；黑體的筆畫粗細一致沒有裝飾；圓體的筆畫兩端是圓的')

D = Dia(540, 290, 12)
txt = ['設計不是把東西弄得漂亮，', '而是讓人不用想就知道怎麼', '看、怎麼用。好的設計常常', '讓人感覺不到它的存在。']
frame(D, 20, 30, 240, 108, '行距太擠')
for i, ln in enumerate(txt):
    D.text(32, 56 + i * 14, ln, INK, 13, 'start')
frame(D, 280, 30, 240, 108, '行距大約是字的 1.7 倍')
for i, ln in enumerate(txt):
    D.text(292, 56 + i * 22, ln, INK, 13, 'start')
D.text(20, 172, '一行太長：眼睛回到下一行的開頭時容易看錯行', INK, 12, 'start', True)
bars(D, 20, 184, 500, 4, gap=13, h=6)
D.text(20, 252, '一行 25 到 35 個中文字左右：好找下一行', INK, 12, 'start', True)
bars(D, 20, 262, 250, 3, gap=13, h=6)
D.save('05-spacing', '行距和行長：行距太擠時上下行黏在一起，行距約為字高的一點七倍比較好讀；一行太長時眼睛換行容易看錯，一行二十五到三十五個中文字比較剛好')

# ---------------------------------------------------------------- 第 6 章
D = Dia(540, 300, 12)
cx, cy, r = 150, 150, 110
names = ['紅', '橙', '黃', '黃綠', '綠', '青綠', '青', '藍', '藍紫', '紫', '紫紅', '桃紅']
for i in range(12):
    a0, a1 = math.radians(i * 30 - 105), math.radians(i * 30 - 75)
    D.raw(f'<path d="M{cx} {cy}L{cx + r * math.cos(a0):.1f} {cy + r * math.sin(a0):.1f}A{r} {r} 0 0 1 {cx + r * math.cos(a1):.1f} {cy + r * math.sin(a1):.1f}z" fill="{hsl(i * 30, 85, 55)}" stroke="#fff" stroke-width="2"/>')
    am = math.radians(i * 30 - 90)
    D.text(cx + (r + 16) * math.cos(am), cy + (r + 16) * math.sin(am) + 4, names[i], INK, 11)
D.circle(cx, cy, 34, '#fff', '#fff', 0)
def mark(deg, rr=r - 22):
    a = math.radians(deg - 90)
    return cx + rr * math.cos(a), cy + rr * math.sin(a)
D.line([mark(0), mark(180)], INK, 2.5, arrow='both')
D.box(310, 40, 16, 16, '', fill=hsl(0, 85, 55), r=3, sw=1).box(330, 40, 16, 16, '', fill=hsl(180, 85, 55), r=3, sw=1)
D.text(354, 53, '互補色：正對面', INK, 13, 'start', True).text(310, 74, '對比最強、最搶眼；兩個都大面積會打架', GREY, 11, 'start')
for k, hdeg in enumerate((210, 240, 270)):
    D.box(310 + k * 20, 106, 16, 16, '', fill=hsl(hdeg, 85, 55), r=3, sw=1)
D.text(374, 119, '相近色：相鄰的幾個', INK, 13, 'start', True).text(310, 140, '和諧、安靜；但不容易分出重點', GREY, 11, 'start')
D.box(310, 172, 16, 16, '', fill=hsl(220, 15, 25), r=3, sw=1).box(330, 172, 16, 16, '', fill=hsl(220, 15, 92), r=3, sw=1).box(350, 172, 16, 16, '', fill=hsl(20, 90, 55), r=3, sw=1)
D.text(374, 185, '一個主色配中性色', INK, 13, 'start', True).text(310, 206, '大部分用黑白灰，只在最重要的地方', GREY, 11, 'start').text(310, 222, '用一個鮮豔的顏色——最不會出錯', GREY, 11, 'start')
D.save('06-wheel', '色相環和三種配色方法：色相環上正對面的是互補色，對比最強；相鄰的是相近色，和諧安靜；最不會出錯的是黑白灰加上一個鮮豔的主色')

D = Dia(540, 230, 12)
rows = [('色相：是哪一種顏色', [hsl(h, 85, 55) for h in range(0, 360, 30)]), ('明度：多亮多暗', [hsl(215, 80, l) for l in range(8, 100, 8)]), ('彩度：多鮮豔', [hsl(215, s, 55) for s in range(0, 101, 9)])]
for i, (nm, cols) in enumerate(rows):
    y = 30 + i * 68
    D.text(20, y - 6, nm, INK, 13, 'start', True)
    for k, c in enumerate(cols):
        D.raw(f'<rect x="{20 + k * 41.6:.1f}" y="{y}" width="39" height="34" rx="4" fill="{c}" stroke="#8b949e" stroke-width="0.8"/>')
D.text(20, 122 + 34 + 12 - 68 + 0, '', GREY, 10)
D.text(20, 80, '', GREY, 10)
D.text(270, 222, '任何一個顏色都可以用這三個數字說清楚', GREY, 11)
D.save('06-hsl', '顏色的三個性質：色相是哪一種顏色，例如紅橙黃綠藍紫；明度是多亮多暗；彩度是多鮮豔，彩度最低就是灰色')

D = Dia(540, 250, 12)
D.text(20, 20, '白底上的字（後面的數字是對比度，越大越清楚）', INK, 12, 'start', True)
samples = [('#000000', '黑'), ('#595959', '深灰'), ('#767676', '中灰'), ('#aaaaaa', '淺灰'), ('#d4a000', '土黃'), ('#ffd400', '鮮黃')]
for i, (c, nm) in enumerate(samples):
    y = 34 + i * 34
    rt = ratio(c, '#ffffff')
    D.box(20, y, 300, 28, '', fill='#fff', r=4, sw=1, c=LINE)
    D.text(32, y + 19, f'看得清楚嗎？這是{nm}的字', c, 14, 'start')
    ok = rt >= 4.5
    D.text(336, y + 19, f'{rt:.1f}：1', INK, 13, 'start', True)
    D.text(410, y + 19, '✓ 內文可以用' if ok else ('△ 只能當大標題' if rt >= 3 else '✗ 太淡'), GREEN if ok else (ORANGE if rt >= 3 else RED), 12, 'start', True)
D.text(20, 246, '一般大小的字，對比度至少要 4.5：1', RED, 12, 'start', True)
D.save('06-contrast', '白底上六種顏色的字和它們的對比度：黑色是二十一比一，深灰七比一，中灰四點五比一剛好及格，淺灰和黃色對比太低看不清楚')

# ---------------------------------------------------------------- 第 7 章
D = Dia(540, 270, 12)
frame(D, 20, 30, 230, 220, '塞滿')
D.box(22, 32, 226, 60, '', fill='#eaeef2', r=0, sw=0)
D.text(24, 108, '小安的麵包店', INK, 16, 'start', True)
bars(D, 24, 116, 222, 6, gap=10, h=6)
D.box(24, 180, 108, 30, '', fill='#ffb3ac', r=0, sw=0).box(136, 180, 110, 30, '', fill=SKY, r=0, sw=0)
bars(D, 24, 218, 222, 3, gap=10, h=6)
frame(D, 290, 30, 230, 220, '留了邊、分了段')
D.box(310, 50, 190, 54, '', fill='#eaeef2', r=6, sw=0)
D.text(310, 132, '小安的麵包店', INK, 16, 'start', True)
bars(D, 310, 146, 190, 3, gap=13, h=6)
D.box(310, 204, 90, 28, '', fill='#ffb3ac', r=6, sw=0)
D.text(135, 266, '每樣東西都貼著邊、貼著彼此', GREY, 11).text(405, 266, '空白把內容分成幾塊，眼睛可以休息', GREEN, 11)
D.save('07-space', '留白的效果：左邊的版面每樣東西都貼著邊緣和彼此，顯得擁擠；右邊四周留了邊界、段落之間留了空間，內容分成清楚的幾塊')

D = Dia(540, 250, 12)
frame(D, 20, 30, 230, 200, '看不見的格線：4 欄')
for k in range(4):
    D.raw(f'<rect x="{36 + k * 52}" y="38" width="42" height="184" fill="#ffd8d3" opacity="0.55"/>')
D.box(36, 46, 198, 30, '', fill='#8b949e', r=3, sw=0)
D.box(36, 86, 94, 60, '', fill=LINE, r=3, sw=0).box(140, 86, 94, 60, '', fill=LINE, r=3, sw=0)
D.box(36, 156, 42, 56, '', fill=LINE, r=3, sw=0).box(88, 156, 146, 56, '', fill=LINE, r=3, sw=0)
frame(D, 290, 30, 230, 200, '三分法')
for k in (1, 2):
    D.line([(290 + k * 230 / 3, 30), (290 + k * 230 / 3, 230)], RED, 1.2, dash='5 4').line([(290, 30 + k * 200 / 3), (520, 30 + k * 200 / 3)], RED, 1.2, dash='5 4')
D.circle(290 + 2 * 230 / 3, 30 + 200 / 3, 16, INK, SOFT, 2)
D.raw(f'<path d="M290 190Q360 150 420 180T520 170L520 230L290 230z" fill="{MINT}" stroke="{INK}" stroke-width="1.5"/>')
D.text(135, 246, '每一塊的寬度都是「幾欄」', GREY, 11).text(405, 246, '主角放在線的交叉點，不放正中央', GREY, 11)
D.save('07-grid', '兩種安排版面的工具：格線把頁面分成等寬的幾欄，每個區塊的寬度都佔整數欄；三分法把畫面橫豎各分三等份，主角放在線的交叉點上')

# ---------------------------------------------------------------- 第 8 章
D = Dia(540, 200, 12)
def icon(x, kind):
    cx, cy = x + 50, 80
    D.box(x, 30, 100, 100, '', fill='#fff', r=14, sw=1.5, c='#8b949e')
    if kind == 0:      # 家
        D.path(f'M{cx - 30} {cy + 2}L{cx} {cy - 28}L{cx + 30} {cy + 2}', INK, 6).path(f'M{cx - 20} {cy - 4}L{cx - 20} {cy + 28}L{cx + 20} {cy + 28}L{cx + 20} {cy - 4}', INK, 6)
    elif kind == 1:    # 放大鏡
        D.circle(cx - 6, cy - 6, 20, INK, 'none', 6).line([(cx + 9, cy + 9), (cx + 28, cy + 28)], INK, 7)
    elif kind == 2:    # 信封
        D.box(cx - 30, cy - 20, 60, 40, '', fill='none', r=4, sw=6).path(f'M{cx - 28} {cy - 16}L{cx} {cy + 6}L{cx + 28} {cy - 16}', INK, 6)
    else:              # 垃圾桶
        D.line([(cx - 28, cy - 18), (cx + 28, cy - 18)], INK, 6).line([(cx - 9, cy - 28), (cx + 9, cy - 28)], INK, 6)
        D.path(f'M{cx - 21} {cy - 14}L{cx - 16} {cy + 28}L{cx + 16} {cy + 28}L{cx + 21} {cy - 14}', INK, 6)
for i, nm in enumerate(['首頁', '搜尋', '訊息', '刪除']):
    x = 30 + i * 127
    icon(x, i)
    D.text(x + 50, 152, nm, INK, 13, bold=True)
D.text(270, 186, '形狀簡單、線條一樣粗、縮得很小也認得；不確定大家看不看得懂時，下面加字', GREY, 11)
D.save('08-icons', '四個圖示的例子：房子代表首頁、放大鏡代表搜尋、信封代表訊息、垃圾桶代表刪除；好的圖示形狀簡單、線條粗細一致，並且在下面加上文字')

D = Dia(540, 270, 12)
def chart(x0, title, base, note, col):
    D.text(x0 + 115, 20, title, INK, 13, bold=True)
    top, bot = 40, 210
    D.line([(x0 + 40, top), (x0 + 40, bot), (x0 + 220, bot)], GREY, 1.5)
    sc = (bot - top) / (100 - base)
    for v in ([90, 92, 94, 96, 98, 100] if base else [0, 20, 40, 60, 80, 100]):
        y = bot - (v - base) * sc
        D.text(x0 + 34, y + 4, str(v), GREY, 10, 'end').line([(x0 + 40, y), (x0 + 220, y)], '#eceff2', 1)
    for k, (nm, v) in enumerate([('甲牌', 92), ('乙牌', 96)]):
        y = bot - (v - base) * sc
        D.raw(f'<rect x="{x0 + 70 + k * 76}" y="{y:.1f}" width="50" height="{bot - y:.1f}" fill="{[col, "#54aeff"][k]}" stroke="{INK}" stroke-width="1"/>')
        D.text(x0 + 95 + k * 76, y - 6, str(v), INK, 12, bold=True).text(x0 + 95 + k * 76, bot + 16, nm, INK, 12)
    for k, ln in enumerate(note.split('\n')):
        D.text(x0 + 115, 244 + k * 15, ln, RED if base else GREEN, 11, bold=True)
chart(20, '縱軸從 90 開始', 90, '乙牌的長條是甲牌的 3 倍高\n其實只多了 4%', '#ff9492')
chart(290, '縱軸從 0 開始', 0, '兩根幾乎一樣高\n這才是實際的差距', '#ff9492')
D.save('08-axis', '同一組數字的兩種長條圖：縱軸從九十開始時，九十六的長條是九十二的三倍高，誇大了差距；縱軸從零開始時兩根幾乎一樣高，才是實際的比例')

# ---------------------------------------------------------------- 第 9 章
D = Dia(540, 180, 12)
sts = [('平常', '#0969da', '#fff', 0, '送出'), ('手指或游標在上面', '#0550ae', '#fff', 0, '送出'), ('按下去', '#033d8b', '#fff', 2, '送出'), ('不能按', '#d0d7de', '#8b949e', 0, '送出'), ('處理中', '#0969da', '#fff', 0, '處理中…')]
for i, (nm, bg, fg, dy, lab) in enumerate(sts):
    x = 14 + i * 105
    if i == 1:
        D.raw(f'<rect x="{x - 3}" y="{47}" width="96" height="46" rx="11" fill="none" stroke="#54aeff" stroke-width="3"/>')
    if dy == 0 and i != 3:
        D.raw(f'<rect x="{x}" y="{54}" width="90" height="40" rx="8" fill="#000" opacity="0.18"/>')
    D.raw(f'<rect x="{x}" y="{50 + dy * 2}" width="90" height="40" rx="8" fill="{bg}"/>')
    D.text(x + 45, 75 + dy * 2, lab, fg, 14, bold=True)
    D.text(x + 45, 124, nm, INK, 12, bold=True)
D.text(59, 142, '看得出可以按', GREY, 10).text(164, 142, '「我在這裡」', GREY, 10).text(269, 142, '「按到了」', GREY, 10).text(374, 142, '看得出不能按', GREY, 10).text(479, 142, '「收到了，等一下」', GREY, 10)
D.text(270, 172, '同一顆按鈕的五種狀態：每一種都在回答使用者心裡的一個問題', INK, 12)
D.save('09-states', '按鈕的五種狀態：平常的樣子看得出可以按，手指或游標移上去時有外框，按下去時顏色變深往下沉，不能按時變灰，處理中時顯示正在處理')

D = Dia(540, 230, 12)
for i, (ti, d, w, note, col) in enumerate([('又大又近：快', 110, 70, '手指隨便一點就中', GREEN), ('又小又遠：慢，而且容易點錯', 400, 18, '要先移過去、再慢下來瞄準', RED)]):
    y = 60 + i * 100
    D.text(20, y - 26, ti, col, 13, 'start', True)
    D.circle(40, y, 8, INK, INK, 1).text(40, y + 26, '手指', GREY, 10)
    D.box(40 + d - w / 2, y - w / 2 if w > 30 else y - 9, w, w if w > 30 else 18, '', fill=SKY, c=BLUE, r=5)
    D.line([(52, y), (40 + d - w / 2 - 4, y)], GREY, 1.5, dash='5 4', arrow='end')
    D.text(40 + d + w / 2 + 10 if i == 0 else 300, y + 4 if i == 0 else y + 30, note, GREY, 11, 'start')
D.text(270, 222, '按到一個目標要多久，看兩件事：有多遠、有多大', INK, 12, bold=True)
D.save('09-fitts', '點擊目標的快慢：又大又近的按鈕很快就點得到；又小又遠的按鈕要移動很遠再慢下來瞄準，比較慢也容易點錯')

# ---------------------------------------------------------------- 第 10 章
P = XY((0, 15), (0, 100), 540, 280, xt=[0, 1, 2, 3, 4, 5, 6, 8, 10, 12, 15], yt=[0, 25, 50, 75, 100], xl='找幾個人來試用', yl='找到的問題（%）', fs=12)
f = lambda n: 100 * (1 - 0.69 ** n)
P.fn(f, BLUE, 0, 15, sw=3)
for n in (1, 3, 5, 10):
    P.pt(n, f(n), c=RED, r=4)
P.lab(1.3, f(1) - 4, '1 個人：31%', RED, fs=12).lab(3.3, f(3) - 5, '3 個人：67%', RED, fs=12).lab(5.3, f(5) - 6, '5 個人：84%', RED, fs=12, bold=True).lab(10, f(10) - 9, '10 個人：98%', RED, 'middle', fs=12)
P.lab(7.5, 40, '前幾個人找到的最多；', INK, fs=12).lab(7.5, 32, '後面的人大多在重複前面發現過的', INK, fs=12)
P.save('10-users', '試用人數和找到的問題：一個人大約找到百分之三十一，三個人百分之六十七，五個人百分之八十四，十個人百分之九十八；前幾個人的收穫最大')

# ---------------------------------------------------------------- 第 11 章
D = Dia(540, 230, 12)
cols = [('紅', '#d1242f'), ('綠', '#1a7f37'), ('橘', '#e16f24'), ('藍', '#0969da'), ('黃', '#d4a72c'), ('紫', '#8250df')]
D.text(20, 22, '一般色覺的人看到的', INK, 13, 'start', True)
D.text(20, 124, '綠色弱的人看到的（電腦模擬）', INK, 13, 'start', True)
for i, (nm, c) in enumerate(cols):
    x = 20 + i * 86
    D.raw(f'<rect x="{x}" y="34" width="74" height="50" rx="6" fill="{c}"/>').text(x + 37, 100, nm, INK, 12)
    D.raw(f'<rect x="{x}" y="136" width="74" height="50" rx="6" fill="{deut(c)}"/>')
D.text(270, 212, '紅、綠、橘變得很像；藍和黃還是分得很清楚', RED, 12, bold=True)
D.save('11-cb', '六種顏色在一般色覺和綠色弱的人眼中的比較：紅色、綠色、橘色在綠色弱的人看來都變成相近的土黃褐色，很難分辨；藍色和黃色仍然清楚')

D = Dia(540, 200, 12)
frame(D, 20, 30, 230, 150, '只靠顏色')
frame(D, 290, 30, 230, 150, '顏色 ＋ 形狀 ＋ 文字')
for i, (nm, c, sym, word) in enumerate([('數學作業', '#1a7f37', '✓', '已交'), ('國語作業', '#d1242f', '✗', '未交'), ('自然作業', '#1a7f37', '✓', '已交')]):
    y = 62 + i * 38
    D.text(40, y + 5, nm, INK, 13, 'start').circle(220, y, 9, c, c, 1)
    D.text(310, y + 5, nm, INK, 13, 'start')
    D.box(440, y - 12, 66, 24, sym + ' ' + word, fill='#fff', c=c, r=12, sw=2, fs=12, tc=c, bold=True)
D.text(135, 196, '分不出紅綠的人：三個點看起來一樣', RED, 11).text(405, 196, '少了顏色，還是看得懂', GREEN, 11)
D.save('11-cue', '表示狀態的兩種做法：左邊只用紅點和綠點，分不出紅綠的人看不出差別；右邊除了顏色還加上打勾打叉的符號和已交未交的文字，沒有顏色也看得懂')

# ---------------------------------------------------------------- 第 12 章
flowh('12-process', '設計的流程：先了解使用的人，定義要解決的問題，想出很多點子，做出粗略的原型，找人測試；發現問題就回頭修改，一圈一圈地做',
      ['了解\n誰在用？\n遇到什麼困難？', '定義\n到底要解決\n哪一個問題？', '發想\n先求多，\n再挑', '原型\n用最快的方法\n做出來', '測試\n找人來用，\n只看不教'],
      cols=[SKY, LILAC, SOFT, MINT, PINK], fs=11, bh=70, back=(4, 0, '發現問題 → 回到前面任何一步，再來一圈'))

D = Dia(540, 240, 12)
def phone(x, title, kind):
    D.text(x + 70, 20, title, INK, 13, bold=True)
    if kind == 0:
        D.path(f'M{x + 12} {34}Q{x + 8} {110} {x + 14} {206}Q{x + 70} {212} {x + 128} {204}Q{x + 132} {110} {x + 126} {32}Q{x + 70} {28} {x + 12} {34}z', INK, 1.8, '#fff')
        D.path(f'M{x + 24} {52}Q{x + 60} {48} {x + 96} {53}', INK, 2.5)
        for k in range(3):
            y = 76 + k * 38
            D.path(f'M{x + 24} {y}L{x + 114} {y - 2}L{x + 116} {y + 26}L{x + 23} {y + 28}z', INK, 1.5)
            D.path(f'M{x + 32} {y + 10}Q{x + 60} {y + 6} {x + 84} {y + 11}', GREY, 1.5)
    else:
        D.box(x + 10, 30, 120, 178, '', fill='#fff', r=12, sw=2)
        if kind == 1:
            D.box(x + 22, 44, 70, 12, '', fill='#8b949e', r=3, sw=0)
            for k in range(3):
                y = 68 + k * 40
                D.box(x + 22, y, 96, 32, '', fill='#eaeef2', r=4, sw=0).box(x + 28, y + 6, 20, 20, '', fill=LINE, r=3, sw=0)
                bars(D, x + 54, y + 9, 56, 2, gap=9, h=4, c='#8b949e')
        else:
            D.text(x + 22, 55, '我的借書', INK, 13, 'start', True)
            for k, (nm, due, c) in enumerate([('昆蟲圖鑑', '還有 5 天', '#1a7f37'), ('太空探險', '明天到期', '#bc4c00'), ('怪獸故事', '已經逾期', '#d1242f')]):
                y = 68 + k * 40
                D.box(x + 22, y, 96, 32, '', fill='#fff', r=6, sw=1.2, c=LINE).box(x + 28, y + 6, 20, 20, '', fill=[MINT, SOFT, PINK][k], r=3, sw=0)
                D.text(x + 54, y + 14, nm, INK, 10, 'start', True).text(x + 54, y + 26, due, c, 9, 'start')
            D.raw(f'<rect x="{x + 22}" y="188" width="96" height="14" rx="7" fill="#0969da"/>')
phone(20, '草圖：紙和筆，幾分鐘', 0)
phone(200, '線框：只有方塊和位置', 1)
phone(380, '完成稿：字、顏色、細節', 2)
D.line([(164, 120), (194, 120)], INK, 2, arrow='end').line([(344, 120), (374, 120)], INK, 2, arrow='end')
D.text(270, 232, '越左邊越便宜、越敢改。先在左邊把大方向試對，再往右做', GREY, 11)
D.save('12-fidelity', '原型的三種精細程度：紙筆畫的草圖幾分鐘就能做、最敢改；線框圖只有方塊和位置；完成稿有文字、顏色和細節；應該先用便宜的方式把方向試對')

# ---------------------------------------------------------------- 第 13 章
flowv('13-method', '設計專題的步驟：先弄清楚是給誰用的、要達到什麼，畫很多個草圖，挑一個做成原型，找三到五個人試用，記下他們卡住的地方，修改後再試',
      ['給誰用？他要完成什麼事？', '畫草圖：至少 6 個不同的做法', '挑一個，做成可以試的原型', '找 3 到 5 個人試用：只看、不教', '記下每個人卡住的地方', '修改，寫下改了什麼、為什麼'],
      back=(5, 3, '再試一輪'), w=500, bh=36, gap=14)
print('figs ok')
