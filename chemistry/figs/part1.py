#!/usr/bin/env python3
"""《廚房裡的化學》的圖。用法：python3 chemistry/figs/part1.py [--apply]"""
import sys, pathlib, math, random
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / 'tools'))
from figlib import *

WATER, SOFT, WOOD = '#b6e3ff', '#fff8c5', '#e8d3a2'
random.seed(7)


def flow(name, steps, back, back_text, alt):
    D = Dia(520, 120, 15)
    n = len(steps)
    w = (500 - (n - 1) * 18) / n
    for i, s in enumerate(steps):
        D.box(10 + i * (w + 18), 20, w, 40, s, fill=SOFT, bold=True)
        if i < n - 1:
            D.line([(10 + i * (w + 18) + w, 40), (10 + (i + 1) * (w + 18), 40)], INK, 2, arrow='end')
    a, b = back
    xa, xb = 10 + a * (w + 18) + w / 2, 10 + b * (w + 18) + w / 2
    D.line([(xa, 60), (xa, 92), (xb, 92), (xb, 62)], RED, 2, arrow='end').text((xa + xb) / 2, 110, back_text, RED, 14)
    return D.save(name, alt)


def beaker(D, x, y, w, h, level=0.75, fill=WATER):
    D.raw(f'<rect x="{x+2}" y="{y + h*(1-level)}" width="{w-4}" height="{h*level-2}" fill="{fill}"/>')
    D.line([(x, y), (x, y + h), (x + w, y + h), (x + w, y)], INK, 2.5)
    return D


# ---------------------------------------------------------------- 第 1 章
ch = Chapter('chemistry', '01-物質與變化')
D = Dia(520, 190, 14)
for i, (name, sub) in enumerate((('固體（冰）', '排整齊、只在原地抖'), ('液體（水）', '擠在一起但會滑動'), ('氣體（水蒸氣）', '距離很遠、到處亂飛'))):
    x0 = 20 + i * 170
    D.box(x0, 30, 140, 120, r=8, fill='#f6f8fa', sw=1.5).text(x0 + 70, 20, name, bold=True).text(x0 + 70, 174, sub, GREY, 13)
    if i == 0:
        pts = [(x0 + 34 + c * 24, 66 + r * 24) for r in range(4) for c in range(4)]
    elif i == 1:
        pts = [(x0 + 22 + c * 23 + random.uniform(-5, 5), 94 + r * 22 + random.uniform(-4, 4)) for r in range(3) for c in range(5)]
    else:
        pts = [(x0 + random.uniform(18, 122), random.uniform(44, 136)) for _ in range(6)]
    for x, y in pts:
        D.circle(x, y, 9, fill='#54aeff', c=BLUE, sw=1.5)
ch.rep(1, D.save('01-states', '三種狀態的粒子：固體排得整整齊齊只在原地抖動；液體擠在一起但可以滑動；氣體離得很遠、到處亂飛') + '\n\n' + LAB('states'))
D = Dia(520, 210, 15)
for i, s in enumerate(('固體', '液體', '氣體')):
    D.box(20 + i * 200, 70, 80, 44, s, fill=SOFT, bold=True)
for i, (a, b) in enumerate((('融化（熔化）', '凝固'), ('汽化（蒸發／沸騰）', '凝結'))):
    x0 = 100 + i * 200
    D.arrow(x0 + 6, 82, x0 + 114, 82, RED, 2.5, a, dy=-10, fs=13).arrow(x0 + 114, 102, x0 + 6, 102, BLUE, 2.5, b, dy=20, fs=13)
D.line([(60, 70), (60, 30), (460, 30), (460, 68)], RED, 2, arrow='end').text(260, 22, '昇華', RED, 13)
D.line([(460, 114), (460, 180), (60, 180), (60, 116)], BLUE, 2, arrow='end').text(260, 200, '凝華', BLUE, 13)
ch.rep(2, D.save('01-changes', '狀態變化的六個名字：固體變液體是融化，反過來是凝固；液體變氣體是汽化，反過來是凝結；固體直接變氣體是昇華，反過來是凝華') +
       '\n\n紅色箭頭是要吸熱的變化，藍色箭頭是會放熱的變化。')
p = Plot([('溫度（°C）', (-20, 115), [(-10, '−10'), (0, '0'), (50, '50'), (100, '100')])], xr=(0, 10), ph=170, w=480, xl='持續加熱的時間')
p.curve(0, [(0, -10), (1.2, 0), (3.6, 0), (6.6, 100), (10, 100)], RED)
p.note(0, 1.3, 14, '融化平台（冰水混合）', BLUE).note(0, 6.8, 106, '沸騰平台', BLUE).note(0, 0.2, -17, '冰', GREY).note(0, 4.6, 40, '水', GREY, 'end')
ch.rep(3, p.save('01-heating', '把冰一直加熱的溫度曲線：溫度先升到 0 度，停在 0 度一段時間（融化平台），再升到 100 度，又停住（沸騰平台）'))
ch.save()

# ---------------------------------------------------------------- 第 2 章
ch = Chapter('chemistry', '02-原子元素與週期表')
D = Dia(460, 240, 14)
D.text(150, 20, '氦原子（He）示意圖', bold=True).circle(150, 130, 86, fill='none', c=GREY, sw=1.5).circle(150, 130, 30, fill='#fff1e5', c=ORANGE)
for x, y, s, c, f in ((138, 120, 'p⁺', RED, '#ffb1a8'), (162, 120, 'n⁰', GREY, '#d0d7de'), (138, 142, 'n⁰', GREY, '#d0d7de'), (162, 142, 'p⁺', RED, '#ffb1a8')):
    D.circle(x, y, 11, fill=f, c=c, sw=1.5).text(x, y + 4, s, fs=10)
for x, y in ((64, 130), (236, 130)):
    D.circle(x, y, 9, fill='#b6e3ff', c=BLUE, sw=1.5).text(x, y + 4, 'e⁻', fs=10)
D.text(150, 182, '原子核', ORANGE, 12)
for i, (s, c) in enumerate((('p⁺ ＝ 質子（2 顆）', RED), ('n⁰ ＝ 中子（2 顆）', GREY), ('e⁻ ＝ 電子（2 顆）', BLUE))):
    D.text(280, 100 + i * 28, s, c, anchor='start')
ch.rep(1, D.save('02-helium', '氦原子示意圖：中間的原子核有兩顆質子和兩顆中子，外面有兩顆電子繞著') + '\n\n' + LAB('atom'))
rows = [(['H'], ['He']), (['Li', 'Be'], ['B', 'C', 'N', 'O', 'F', 'Ne']), (['Na', 'Mg'], ['Al', 'Si', 'P', 'S', 'Cl', 'Ar']), (['K', 'Ca'], ['Ga', 'Ge', 'As', 'Se', 'Br', 'Kr']),
        (['Rb', 'Sr'], ['In', 'Sn', 'Sb', 'Te', 'I', 'Xe']), (['Cs', 'Ba'], ['Tl', 'Pb', 'Bi', 'Po', 'At', 'Rn'])]
nums = [([1], [2]), ([3, 4], [5, 6, 7, 8, 9, 10]), ([11, 12], [13, 14, 15, 16, 17, 18]), ([19, 20], [31, 32, 33, 34, 35, 36]), ([37, 38], [49, 50, 51, 52, 53, 54]), ([55, 56], [81, 82, 83, 84, 85, 86])]
nonmetal = {'H', 'He', 'C', 'N', 'O', 'F', 'Ne', 'P', 'S', 'Cl', 'Ar', 'Se', 'Br', 'Kr', 'I', 'Xe', 'Rn'}
semi = {'B', 'Si', 'Ge', 'As', 'Sb', 'Te', 'Po', 'At'}
D = Dia(520, 330, 13)
cw, chh, x0, y0 = 44, 40, 34, 40
for g, x in ((1, 0), (2, 1), (13, 5), (14, 6), (15, 7), (16, 8), (17, 9), (18, 10)):
    D.text(x0 + x * cw + cw / 2, 30, str(g), GREY, 12)
D.text(14, 30, '族', GREY, 12)
for r, ((la, ra), (ln, rn)) in enumerate(zip(rows, nums)):
    D.text(16, y0 + r * chh + 26, str(r + 1), GREY, 12)
    cells = [(i, s, n) for i, (s, n) in enumerate(zip(la, ln))]
    cells += [((10 if len(ra) == 1 else 5 + i), s, n) for i, (s, n) in enumerate(zip(ra, rn))]
    for cx, s, n in cells:
        f = '#dafbe1' if s in nonmetal else ('#fff8c5' if s in semi else '#ddf4ff')
        D.box(x0 + cx * cw, y0 + r * chh, cw - 3, chh - 3, r=4, fill=f, sw=1.2).text(x0 + cx * cw + cw / 2 - 1, y0 + r * chh + 18, s, bold=True).text(x0 + cx * cw + cw / 2 - 1, y0 + r * chh + 32, str(n), GREY, 10)
    if r >= 3:
        D.box(x0 + 2 * cw, y0 + r * chh, 3 * cw - 3, chh - 3, r=4, fill='#eaeef2', sw=1.2, c=GREY)
        D.text(x0 + 3.5 * cw - 1, y0 + r * chh + 23, ['過渡金屬', '（Ag 在這）', '（Au 在這）'][r - 3], GREY, 11)
D.text(x0 + 3.5 * cw, y0 + 3 * chh - 8, '3–12 族：Cr Fe Ni Cu Zn', GREY, 10)
for i, (f, s) in enumerate((('#ddf4ff', '金屬'), ('#fff8c5', '階梯線附近（類金屬）'), ('#dafbe1', '非金屬'))):
    D.box(40 + i * 150, 296, 16, 16, r=3, fill=f, sw=1).text(62 + i * 150, 309, s, anchor='start', fs=12)
ch.rep(2, D.save('02-periodic', '簡化的週期表：橫列是週期 1 到 6，直行是第 1、2 族和第 13 到 18 族，中間是過渡金屬。左邊和中間大多是金屬，右上角是非金屬，兩者之間有一條階梯狀的分界') +
       '\n\n每一格上面是元素符號，下面是原子序。第 4 週期中間的過渡金屬有 Cr、Fe、Ni、Cu、Zn，Ag 在第 5 週期，Au 在第 6 週期。')
ch.save()

# ---------------------------------------------------------------- 第 3 章
ch = Chapter('chemistry', '03-分子與化學式')


def atom(D, x, y, s, r=18):
    f, c = {'O': ('#ffb1a8', RED), 'H': ('#f6f8fa', GREY), 'C': ('#57606a', INK), 'Na': ('#d8b9ff', PURPLE), 'Cl': ('#aceebb', GREEN)}[s.rstrip('⁺⁻')]
    D.circle(x, y, r, fill=f, c=c).text(x, y + 5, s, '#fff' if s == 'C' else INK, 13, bold=True)
D = Dia(520, 170, 14)
D.text(80, 20, 'O₂ 氧分子', bold=True).text(250, 20, 'H₂O 水分子', bold=True).text(430, 20, 'CO₂ 二氧化碳分子', bold=True)
D.line([(60, 76), (100, 76)], INK, 3).line([(60, 84), (100, 84)], INK, 3); atom(D, 55, 80, 'O'); atom(D, 105, 80, 'O')
D.line([(250, 70), (220, 116)], INK, 3).line([(250, 70), (280, 116)], INK, 3); atom(D, 250, 70, 'O'); atom(D, 220, 118, 'H', 13); atom(D, 280, 118, 'H', 13)
for y in (76, 84):
    D.line([(380, y), (480, y)], INK, 3)
atom(D, 380, 80, 'O'); atom(D, 430, 80, 'C'); atom(D, 480, 80, 'O')
ch.rep(1, D.save('03-molecules', '三種分子：氧分子是兩顆氧原子接在一起；水分子是一顆氧原子接兩顆氫原子，呈 V 字形；二氧化碳分子是一顆碳原子在中間、兩邊各接一顆氧原子，排成一直線') + '\n\n' + LAB('formula'))
D = Dia(520, 240, 14)
D.box(215, 10, 90, 36, '物質', fill=SOFT, bold=True).box(90, 86, 90, 36, '純物質', fill='#ddf4ff', bold=True).box(340, 86, 90, 36, '混合物', fill='#dafbe1', bold=True)
D.box(20, 166, 90, 36, '元素', fill='#ddf4ff', bold=True).box(160, 166, 90, 36, '化合物', fill='#ddf4ff', bold=True)
D.line([(260, 46), (135, 84)], INK, 2).line([(260, 46), (385, 84)], INK, 2).line([(135, 122), (65, 164)], INK, 2).line([(135, 122), (205, 164)], INK, 2)
D.text(385, 140, '例：鹽水、空氣、沙拉', GREY, 12).text(385, 158, '（第 4 章）', GREY, 12)
D.text(65, 220, '一種原子：O₂、Fe', GREY, 12).text(230, 220, '兩種以上原子，比例固定：', GREY, 12).text(230, 236, 'H₂O、NaCl、CO₂', GREY, 12)
ch.rep(2, D.save('03-classify', '物質的分類：物質分成純物質和混合物；純物質再分成元素（只有一種原子）和化合物（兩種以上原子，比例固定）'))
D = Dia(360, 250, 13)
for r in range(4):
    for c in range(5):
        atom(D, 60 + c * 60, 40 + r * 50, 'Na⁺' if (r + c) % 2 == 0 else 'Cl⁻', 20)
D.text(180, 240, '上下左右都是異性相吸，整塊都是這樣排', GREY, 13)
ch.rep(3, D.save('03-nacl', '氯化鈉晶體一層的排列：鈉離子和氯離子像棋盤一樣交錯，每個離子的上下左右都是帶相反電的離子') + '\n\n排到你看得見為止，就是一顆鹽的結晶。')
ch.save()

# ---------------------------------------------------------------- 第 4 章
ch = Chapter('chemistry', '04-混合物與分離')
D = Dia(520, 200, 14)
D.text(130, 20, '均勻混合物（鹽水）', bold=True).text(390, 20, '不均勻混合物（沙水）', bold=True)
beaker(D, 70, 40, 120, 120); beaker(D, 330, 40, 120, 120)
for _ in range(40):
    D.dot(random.uniform(78, 182), random.uniform(76, 154), GREY, 2)
D.raw(f'<rect x="332" y="134" width="116" height="24" fill="{WOOD}"/>')
for _ in range(50):
    D.dot(random.uniform(336, 444), random.uniform(138, 156), '#7a4a21', 2)
D.text(130, 184, '每一匙都一樣鹹', GREY, 13).text(390, 184, '上層幾乎是水，沙沉在底', GREY, 13)
ch.rep(1, D.save('04-mixtures', '均勻混合物像鹽水，溶質平均散在整杯水裡；不均勻混合物像沙水，沙沉在杯底，上下不一樣') + '\n\n' + LAB('separate'))
D = Dia(520, 170, 14)
D.text(130, 20, '慢慢蒸發', bold=True).text(390, 20, '快速煮乾', bold=True).box(60, 36, 140, 90, r=6, fill='#f6f8fa').box(320, 36, 140, 90, r=6, fill='#f6f8fa')
for x, y in ((84, 56), (134, 66), (104, 92), (160, 90)):
    D.box(x, y, 22, 22, r=1, fill='#fff', sw=2)
for _ in range(120):
    D.dot(random.uniform(330, 450), random.uniform(46, 116), GREY, 1.6)
D.text(130, 146, '大方塊晶體：離子有時間排隊', GREY, 13).text(390, 146, '細粉末：來不及排隊', GREY, 13)
ch.rep(2, D.save('04-crystals', '慢慢蒸發會長出大顆的方塊晶體；快速煮乾只會得到細細的粉末'))
D = Dia(460, 280, 13)
D.box(150, 20, 80, 230, r=2, fill='#fffdf5').raw(f'<rect x="130" y="224" width="120" height="40" fill="{WATER}" opacity=".8"/>')
D.line([(150, 204), (230, 204)], GREY, 1.5, dash='4 3').dot(190, 198, INK, 4)
for y, c, s in ((60, '#f2cc60', '跑最遠的色素（最溶於水）'), (110, '#54aeff', ''), (160, '#8250df', '跑最慢的色素（最黏紙）')):
    D.raw(f'<ellipse cx="190" cy="{y}" rx="22" ry="9" fill="{c}" opacity=".85"/>')
    if s:
        D.text(246, y + 5, '← ' + s, anchor='start')
D.text(246, 32, '← 水的前緣（最高）', GREY, anchor='start').text(246, 202, '← 原本的墨水點和鉛筆畫的起跑線', GREY, anchor='start').text(260, 248, '← 水面（要低於起跑線！）', BLUE, anchor='start')
ch.rep(3, D.save('04-chroma', '濾紙色層分析：紙條下緣泡在水裡，水往上爬的時候把墨水裡的色素帶開，最溶於水的跑最遠，最黏紙的跑最慢'))
ch.save()

# ---------------------------------------------------------------- 第 5 章
ch = Chapter('chemistry', '05-溶液與濃度')
p = Plot([('溶解度（g／100 g 水）', (0, 520), [(0, '0'), (100, '100'), (200, '200'), (300, '300'), (400, '400'), (500, '500')])], xr=(0, 105), ph=180, w=480, xl='', xt=[(t, f'{t}°C') for t in (0, 20, 40, 60, 80, 100)])
sugar = [(0, 179), (20, 204), (40, 238), (60, 287), (80, 362), (100, 487)]
salt = [(0, 35.7), (20, 36.0), (40, 36.6), (60, 37.3), (80, 38.4), (100, 39.2)]
p.curve(0, sugar, RED).dots(0, sugar, RED).curve(0, salt, BLUE).dots(0, salt, BLUE).note(0, 70, 380, '糖', RED, 'end', 15).note(0, 70, 62, '鹽', BLUE, 'end', 15)
ch.rep(1, p.save('05-solubility', '糖和鹽的溶解度曲線：糖的溶解度從 0 度的 179 克一路升到 100 度的 487 克；鹽的溶解度幾乎是一條貼著 36 克的水平線') + '\n\n' + LAB('conc'))
ch.save()

# ---------------------------------------------------------------- 第 6 章
PH = ['#d1242f', '#e0452f', '#ee6a4a', '#f08ea0', '#d977b8', '#b565c9', '#9a5fd0', '#7a4fc4', '#5b5fd6', '#3f7fd9', '#2f9bb3', '#2da77a', '#59b548', '#a2c034', '#d6c426']
ch = Chapter('chemistry', '06-酸與鹼')
D = Dia(520, 190, 12)
for i in range(15):
    D.raw(f'<rect x="{20 + i*32}" y="40" width="32" height="34" fill="{PH[i]}"/>').text(36 + i * 32, 62, str(i), '#fff', 14, bold=True)
D.box(20, 40, 480, 34, r=0, fill='none', sw=1.5)
D.line([(20, 24), (236, 24)], RED, 1.5, arrow='both').text(128, 16, '酸性（越小越酸）', RED, 13).line([(276, 24), (500, 24)], BLUE, 1.5, arrow='both').text(388, 16, '鹼性（越大越鹼）', BLUE, 13).text(260, 16, '中性', bold=True)
for v, s in ((1, '胃液'), (2, '檸檬'), (3, '醋'), (5, '咖啡'), (6.5, '牛奶'), (7, '純水'), (8.5, '小蘇打水'), (10, '肥皂水'), (13.5, '疏通劑')):
    x = 36 + v * 32
    odd = s in ('檸檬', '牛奶', '小蘇打水')
    D.line([(x, 76), (x, 108 if odd else 90)], GREY, 1).text(x, 122 if odd else 104, s)
D.text(260, 160, '顏色是紫高麗菜指示劑大致的樣子；汽水大約在 3，蛋白大約在 8', GREY, 12)
ch.rep(1, D.save('06-ph', 'pH 尺：0 到 14，7 是中性，越小越酸、越大越鹼。胃液約 1、檸檬約 2、醋約 3、咖啡約 5、牛奶約 6.5、純水 7、小蘇打水約 8.5、肥皂水約 9 到 10、水管疏通劑約 13 到 14') + '\n\n' + LAB('ph'))
ch.save()

# ---------------------------------------------------------------- 第 7 章
ch = Chapter('chemistry', '07-化學反應與質量守恆')
D = Dia(520, 90, 15)
D.box(30, 16, 180, 56, '反應物（Reactants）\n反應前有的東西', fill='#ddf4ff', fs=14).box(310, 16, 180, 56, '生成物（Products）\n反應後出現的東西', fill='#dafbe1', fs=14).arrow(218, 44, 302, 44, INK, 3, '變成', dy=-10)
ch.rep(1, D.save('07-reaction', '反應物是反應前有的東西，經過化學反應變成生成物'))
D = Dia(520, 110, 13)
xs = [(10, 78, 'NaHCO₃', '小蘇打', '#ddf4ff'), (112, 84, 'CH₃COOH', '醋酸', '#ddf4ff'), (240, 96, 'CH₃COONa', '醋酸鈉', '#dafbe1'), (360, 56, 'H₂O', '水', '#dafbe1'), (440, 56, 'CO₂', '二氧化碳', '#dafbe1')]
for x, w, f, n, c in xs:
    D.box(x, 30, w, 40, f, fill=c, bold=True).text(x + w / 2, 90, n, GREY)
D.text(100, 55, '＋', fs=16).text(348, 55, '＋', fs=16).text(428, 55, '＋', fs=16).arrow(202, 50, 234, 50, INK, 2.5).text(90, 18, '反應前', GREY).text(380, 18, '反應後', GREY)
ch.rep(2, D.save('07-equation', '小蘇打加醋酸，變成醋酸鈉、水和二氧化碳') +
       '\n\n| 原子 | 反應前 | 反應後 |\n|:-:|---|---|\n| Na | 1 個 | 1 個 |\n| H | 1 ＋ 4 ＝ 5 個 | 3 ＋ 2 ＝ 5 個 |\n| C | 1 ＋ 2 ＝ 3 個 | 2 ＋ 1 ＝ 3 個 |\n| O | 3 ＋ 2 ＝ 5 個 | 2 ＋ 1 ＋ 2 ＝ 5 個 |\n\n' + LAB('balance'))
D = Dia(520, 210, 14)
D.text(130, 20, '開放的杯子', bold=True).text(390, 20, '密閉的袋子', bold=True)
beaker(D, 85, 70, 90, 80, 0.5); D.text(130, 132, '醋＋小蘇打', fs=12)
for x in (110, 130, 150):
    D.arrow(x, 62, x, 36, GREY, 2)
D.text(184, 50, 'CO₂ 跑掉了', GREY, 13, 'start')
D.box(330, 60, 120, 90, r=20, fill='#f6f8fa').text(390, 92, 'CO₂ 留著', GREY, 13).text(390, 132, '醋＋小蘇打', fs=12)
for x in (60, 320):
    D.line([(x, 160), (x + 140, 160)], INK, 4)
D.text(130, 190, '反應後「變輕」', RED).text(390, 190, '反應前 ＝ 反應後（重量不變）', GREEN)
ch.rep(3, D.save('07-conservation', '在開放的杯子裡反應，二氧化碳跑掉，秤起來變輕；在密閉的袋子裡反應，二氧化碳留在袋子裡，重量不變'))
ch.save()

# ---------------------------------------------------------------- 第 8 章
ch = Chapter('chemistry', '08-反應速率')
D = Dia(520, 170, 13)
D.text(260, 20, '想讓反應變快，有四個旋鈕可以轉', fs=15, bold=True)
for i, (a, b, c) in enumerate((('溫度 ↑', '分子跑得快，', '撞得又猛又頻繁'), ('濃度 ↑', '分子擠得密，', '撞得更頻繁'), ('表面積 ↑', '能撞到的面', '變多了'), ('加催化劑', '降低成功的', '門檻'))):
    D.box(8 + i * 128, 40, 120, 110, r=10, fill=SOFT).text(68 + i * 128, 70, a, fs=16, bold=True).text(68 + i * 128, 104, b).text(68 + i * 128, 124, c)
ch.rep(1, D.save('08-knobs', '讓反應變快的四個方法：提高溫度、提高濃度、增加表面積、加催化劑') + '\n\n' + LAB('rate'))
D = Dia(500, 240, 13)
D.line([(40, 20), (40, 210), (480, 210)], GREY, 1.5).text(34, 16, '能量', GREY, anchor='start').text(480, 230, '反應進行的方向 →', GREY, anchor='end')
D.path('M50 150H130C190 150 200 40 250 40S310 190 370 190H470', RED, 3).path('M130 150C190 150 205 100 250 100S310 190 370 190', GREEN, 3, dash='7 5')
D.text(60, 140, '反應物', bold=True, anchor='start').text(470, 180, '生成物', bold=True, anchor='end').text(270, 40, '沒有催化劑（紅線）：要翻過高山', RED, anchor='start').text(270, 62, '有催化劑（綠色虛線）：門檻變低', GREEN, anchor='start')
ch.rep(2, D.save('08-barrier', '反應的能量門檻：沒有催化劑時要翻過一座高山；有催化劑時改走比較低的路，起點和終點都沒變'))
pts = [(0, 0), (30, 1.6), (60, 2.4), (90, 2.8), (120, 3.0), (180, 3.2), (240, 3.2)]
p = Plot([('減少的重量（克）', (0, 3.6), [(0, '0'), (1.6, '1.6'), (2.4, '2.4'), (3.2, '3.2')])], xr=(0, 250), ph=160, w=480, xl='時間（秒）', xt=[(t, str(t)) for t in range(0, 241, 30)])
p.curve(0, pts).dots(0, pts)
ch.rep(3, p.save('08-mass-loss', '減少的重量隨時間的變化：前 30 秒掉最快，之後越來越慢，180 秒以後停在 3.2 克不再變'))
ch.save()

# ---------------------------------------------------------------- 第 9 章
ch = Chapter('chemistry', '09-氧化還原與燃燒')
D = Dia(440, 250, 14)
D.path('M220 40L360 200H80z', ORANGE, 4, '#fff1e5').text(220, 150, '火', RED, 34, bold=True)
D.text(220, 26, '燃料（可以燒的東西）', bold=True).text(70, 228, '氧氣（空氣）', bold=True).text(370, 228, '溫度（達到燃點）', bold=True)
ch.rep(1, D.save('09-triangle', '燃燒三角形：燃料、氧氣、足夠的溫度，三樣同時有，火才燒得起來') + '\n\n' + LAB('fire'))
D = Dia(520, 260, 13)
D.raw('<ellipse cx="260" cy="150" rx="150" ry="70" fill="#fff8c5" stroke="#bf8700" stroke-width="2.5"/>').text(260, 150, '檸檬汁', GREY, 14).text(260, 168, '（酸，導電的液體）', GREY, 12)
D.box(170, 70, 18, 110, r=2, fill='#d0d7de').box(332, 70, 18, 110, r=2, fill='#f0883e').text(160, 96, '鋅', anchor='end', bold=True).text(360, 96, '銅', anchor='start', bold=True)
D.line([(179, 70), (179, 30), (341, 30), (341, 68)], RED, 2.5, arrow='end').text(260, 22, '電線：電子沿這裡跑 →', RED)
D.text(20, 236, '鋅被氧化（負極，給電子）', anchor='start', bold=True).text(20, 254, 'Zn → Zn²⁺ ＋ 2e⁻', anchor='start').text(500, 236, '銅表面（正極，收電子）', anchor='end', bold=True).text(500, 254, '2H⁺ ＋ 2e⁻ → H₂↑', anchor='end')
ch.rep(2, D.save('09-lemon', '檸檬電池：鋅片和銅片插在檸檬裡，用電線接起來。鋅被氧化放出電子，電子沿著電線跑到銅片，在銅的表面交給氫離子'))
ch.save()

# ---------------------------------------------------------------- 第 10 章
ch = Chapter('chemistry', '10-熱與化學能')
D = Dia(520, 230, 13)
for i, (title, a, b, lab, sub1, sub2, c) in enumerate((('放熱反應', 60, 140, '放出的熱', '生成物的能量比較低，', '多出來的變成熱跑出去', RED), ('吸熱反應', 140, 60, '吸收的熱', '生成物的能量比較高，', '差額要從周圍吸進來', BLUE))):
    x0 = 20 + i * 260
    D.line([(x0 + 20, 30), (x0 + 20, 170), (x0 + 230, 170)], GREY, 1.5).text(x0 + 24, 24, '能量', GREY, anchor='start').text(x0 + 125, 20, title, bold=True, fs=15)
    D.line([(x0 + 30, a), (x0 + 100, a)], INK, 3).line([(x0 + 150, b), (x0 + 220, b)], INK, 3).path(f'M{x0+100} {a}C{x0+125} {a} {x0+125} {b} {x0+150} {b}', INK, 2, dash='4 4')
    D.text(x0 + 65, a - 8, '反應物').text(x0 + 185, b - 8, '生成物').line([(x0 + 125, a), (x0 + 125, b)], c, 2, arrow='end').text(x0 + 134, (a + b) / 2 + 4, lab, c, anchor='start', bold=True)
    D.text(x0 + 125, 196, sub1, GREY).text(x0 + 125, 214, sub2, GREY)
ch.rep(1, D.save('10-energy', '放熱反應的生成物能量比反應物低，多出來的能量變成熱放出去；吸熱反應的生成物能量比反應物高，要從周圍吸收熱') + '\n\n' + LAB('calorie'))
xs = ['0', '2', '4', '6', '8', '10', '12', '14', '16', '20', '30', '60']
ys = [25, 25, 30, 35, 40, 45, 50, 55, 55, 55, 55, 55]
p = Plot([('溫度（°C）', (20, 60), [(25, '25'), (30, '30'), (35, '35'), (40, '40'), (45, '45'), (50, '50'), (55, '55')])], xr=(-0.4, 11.6), ph=170, w=480, xl='時間（分鐘，後面幾格的間隔比較大）', xt=[(i, s) for i, s in enumerate(xs)])
p.curve(0, list(enumerate(ys)), RED).dots(0, list(enumerate(ys)), RED)
ch.rep(2, p.save('10-warmer', '暖暖包的溫度曲線示意：前兩分鐘幾乎沒變，接著每兩分鐘升高大約 5 度，14 分鐘左右到 55 度以後就維持在那裡'))
ch.save()

# ---------------------------------------------------------------- 第 11 章
ch = Chapter('chemistry', '11-碳與有機化合物')


def alkane(D, x0, n, name):
    for i in range(n):
        x = x0 + i * 44
        D.line([(x, 46), (x, 114)], INK, 2)
        D.text(x, 40, 'H').text(x, 132, 'H').text(x, 86, 'C', bold=True, fs=17)
    D.line([(x0 - 30, 80), (x0 - 12, 80)], INK, 2).line([(x0 + (n - 1) * 44 + 12, 80), (x0 + (n - 1) * 44 + 30, 80)], INK, 2)
    for i in range(n - 1):
        D.line([(x0 + i * 44 + 12, 80), (x0 + (i + 1) * 44 - 12, 80)], INK, 2)
    D.raw(f'<rect x="{x0-9}" y="70" width="{(n-1)*44+18}" height="22" fill="#fff" opacity="0"/>')
    D.text(x0 - 38, 86, 'H').text(x0 + (n - 1) * 44 + 38, 86, 'H')
    for l, s in enumerate(name.split('\n')):
        D.text(x0 + (n - 1) * 22, 160 + l * 18, s, GREY if l else INK, 13, bold=(l == 0))
D = Dia(520, 190, 14)
alkane(D, 60, 1, '甲烷 CH₄\n（天然氣）'); alkane(D, 180, 2, '乙烷 C₂H₆'); alkane(D, 340, 4, '丁烷 C₄H₁₀\n（打火機的瓦斯）')
for x0, n in ((60, 1), (180, 2), (340, 4)):
    for i in range(n):
        D.raw(f'<circle cx="{x0 + i*44}" cy="80" r="11" fill="#fff"/>').text(x0 + i * 44, 86, 'C', bold=True, fs=17)
ch.rep(1, D.save('11-alkanes', '三種烷類的結構：甲烷是一顆碳接四顆氫；乙烷是兩顆碳相連，各接三顆氫；丁烷是四顆碳排成一串，兩端的碳接三顆氫，中間的接兩顆氫') + '\n\n' + LAB('alkane'))
D = Dia(520, 150, 13)
D.text(110, 20, '單體（一顆顆珠子）', bold=True).text(380, 20, '聚合物（串成項鍊）', bold=True)
for i in range(6):
    D.circle(30 + i * 32, 56, 10, fill='#ddf4ff', c=BLUE)
D.arrow(220, 56, 258, 56, INK, 3).line([(280, 56), (490, 56)], BLUE, 2.5)
for i in range(9):
    D.circle(280 + i * 26, 56, 10, fill='#ddf4ff', c=BLUE)
for i, (a, b) in enumerate((('葡萄糖 × 很多', '澱粉 (C₆H₁₀O₅)ₙ'), ('胺基酸 × 很多', '蛋白質'), ('乙烯 × 很多', '聚乙烯（塑膠袋）'))):
    D.text(110, 96 + i * 20, a).text(380, 96 + i * 20, b)
ch.rep(2, D.save('11-polymer', '很多個小分子（單體）一個接一個串起來，就變成聚合物：葡萄糖串成澱粉，胺基酸串成蛋白質，乙烯串成聚乙烯'))
ch.save()

# ---------------------------------------------------------------- 第 12 章
ch = Chapter('chemistry', '12-水與環境化學')
D = Dia(460, 170, 14)
D.line([(180, 60), (140, 122)], INK, 3).line([(180, 60), (220, 122)], INK, 3); atom(D, 180, 60, 'O', 24); atom(D, 140, 124, 'H', 15); atom(D, 220, 124, 'H', 15)
D.text(216, 56, '← 氧這一邊略帶負電（δ⁻）', RED, anchor='start').text(244, 130, '← 氫這一邊略帶正電（δ⁺）', BLUE, anchor='start')
ch.rep(1, D.save('12-water', '水分子：氧原子那一邊略帶負電，兩顆氫原子那一邊略帶正電'))
D = Dia(520, 200, 13)
D.text(20, 20, '全部的水 100%', anchor='start', bold=True).raw(f'<rect x="20" y="30" width="468" height="26" fill="#0969da"/><rect x="488" y="30" width="12" height="26" fill="#54d0ff"/>')
D.text(254, 48, '海水（鹹）97.5%', '#fff', bold=True).text(500, 74, '淡水 2.5%', BLUE, anchor='end', bold=True).line([(488, 56), (20, 100)], GREY, 1, dash='3 3').line([(500, 56), (500, 100)], GREY, 1, dash='3 3')
D.text(20, 96, '把淡水放大來看：', anchor='start', bold=True).raw('<rect x="20" y="104" width="331" height="26" fill="#b6e3ff"/><rect x="351" y="104" width="144" height="26" fill="#7a4a21" opacity=".55"/><rect x="495" y="104" width="5" height="26" fill="#1a7f37"/>')
D.text(185, 122, '冰川與冰帽 約 69%').text(423, 122, '地下水 約 30%', '#fff').text(500, 150, '河流、湖泊 約 1%', GREEN, anchor='end', bold=True)
D.text(20, 184, '我們平常能直接取用的河水和湖水，只佔淡水的大約 1%。', GREY, anchor='start')
ch.rep(2, D.save('12-earth-water', '地球上的水：海水佔 97.5%，淡水只有 2.5%；淡水裡面大約 69% 是冰川和冰帽，30% 是地下水，河流和湖泊只有大約 1%'))
D = Dia(520, 130, 13)
steps = [('水庫原水', ''), ('混凝', '加明礬，小泥沙\n黏成大塊'), ('沉澱', '大顆的絮塊\n沉到池底'), ('過濾', '砂層擋住\n剩下的小顆粒'), ('消毒', '加氯，殺死\n細菌病毒'), ('送到你家', '')]
for i, (a, b) in enumerate(steps):
    D.box(4 + i * 87, 16, 74, 38, a, fill=SOFT, bold=True, fs=13)
    if i < 5:
        D.line([(78 + i * 87, 35), (90 + i * 87, 35)], INK, 2, arrow='end')
    for l, s in enumerate(b.split('\n')):
        D.text(41 + i * 87, 76 + l * 17, s, GREY, 11)
ch.rep(3, D.save('12-treatment', '淨水場的步驟：水庫原水先混凝（加明礬讓小泥沙黏成大塊），再沉澱、過濾、消毒（加氯殺死細菌病毒），最後用水管送到家裡'))
D = Dia(520, 100, 13)
for i, (ph, col, name) in enumerate((('2', '#d1242f', '紅'), ('3–4', '#f08ea0', '粉紅'), ('5–6', '#b565c9', '紫紅'), ('7', '#7a4fc4', '紫'), ('8', '#5b5fd6', '藍紫'), ('9–10', '#2f9bb3', '藍綠'), ('11–12', '#59b548', '綠'))):
    D.box(10 + i * 72, 34, 66, 34, name, fill=col, tc='#fff', bold=True, sw=1).text(43 + i * 72, 24, 'pH ' + ph, fs=12)
D.text(260, 90, '紫高麗菜指示劑的顏色（實際顏色會因為濃度和菜的品種有一點差別）', GREY, 12)
ch.rep(4, D.save('12-indicator', '紫高麗菜指示劑的色階：pH 2 是紅色，3 到 4 粉紅，5 到 6 紫紅，7 紫色，8 藍紫，9 到 10 藍綠，11 到 12 綠色'))
ch.save()

# ---------------------------------------------------------------- 第 13 章
ch = Chapter('chemistry', '13-生活中的化學品')
D = Dia(520, 250, 13)
D.circle(60, 40, 9, fill='#54aeff', c=BLUE).path('M69 40q8 -8 16 0t16 0t16 0t16 0', ORANGE, 2.5).text(60, 66, '親水頭', BLUE).text(60, 82, '（喜歡水）', GREY, 11).text(120, 66, '疏水尾', ORANGE).text(120, 82, '（喜歡油）', GREY, 11)
cx, cy = 330, 130
D.circle(cx, cy, 40, fill='#fff1e5', c=ORANGE).text(cx, cy + 5, '油滴', bold=True)
for k in range(12):
    a = k * math.pi / 6
    D.line([(cx + 30 * math.cos(a), cy + 30 * math.sin(a)), (cx + 74 * math.cos(a), cy + 74 * math.sin(a))], ORANGE, 2.5).circle(cx + 82 * math.cos(a), cy + 82 * math.sin(a), 8, fill='#54aeff', c=BLUE)
D.text(cx, 240, '尾巴全插進油裡，頭全朝外對著水 → 整團油滴被水帶走', GREY).text(cx, 22, '在油滴周圍排好隊的樣子（微胞）', bold=True)
ch.rep(1, D.save('13-micelle', '界面活性劑分子有一個喜歡水的頭和一條喜歡油的尾巴。它們圍住油滴，尾巴插進油裡、頭朝外對著水，形成微胞，油滴就能被水帶走'))
ch.sub('| 雙氧水 + 醋（裝在同一個密閉瓶） | 過氧乙酸 | 強烈刺激眼睛與皮膚 |', '| 雙氧水 + 醋（裝在同一個密閉瓶） | 過氧乙酸 | 強烈刺激眼睛與皮膚 |\n\n' + LAB('mixwarn'))
ch.save()

# ---------------------------------------------------------------- 第 14 章
ch = Chapter('chemistry', '14-專題')
ch.rep(1, flow('14-flow', ['問題', '假設', '設計', '動手', '記錄', '分析', '報告'], (4, 2), '數據怪怪的就回頭改設計', '研究的七個步驟：問題、假設、設計、動手、記錄、分析、報告；數據怪怪的就回頭改設計'))
p = Plot([('分數', (0, 5.5), [(i, str(i)) for i in range(6)])], xr=(0.5, 7.5), ph=160, w=460, xl='天數', xt=[(i, str(i)) for i in range(1, 8)])
series = {'D': ([1, 2, 3, 4, 5, 5, 5], RED), 'C': ([0, 1, 2, 3, 4, 4, 4], ORANGE), 'B': ([0, 0, 1, 2, 2, 3, 3], GREEN), 'F': ([0, 0, 0, 1, 2, 3, 3], BLUE), 'G': ([0, 0, 0, 0, 1, 1, 2], PURPLE), 'A': ([0, 0, 0, 0, 0, 0, 0], GREY)}
for k, (ys, c) in series.items():
    pts = [(i + 1, y) for i, y in enumerate(ys)]
    p.curve(0, pts, c, 2).dots(0, pts, c, 3.5).note(0, 7.12, ys[-1] - 0.12 + (0.25 if k in 'CF' else 0) - (0.3 if k == 'B' else 0), k, c, 'start', 13)
ch.rep(2, p.save('14-lines', '折線圖示意：橫軸是天數，縱軸是分數，每一組一條線；有的組很快升到 5 分，有的一直是 0 分') + '\n\n這是示意，請畫你自己的。')
ch.save()
