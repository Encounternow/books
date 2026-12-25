#!/usr/bin/env python3
"""《訊息怎麼到那裡》的圖。用法：python3 network/figs/part1.py"""
import sys, pathlib, math
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / 'tools'))
from figlib import *

setbook('network')
SOFT, SKY, PINK, MINT, LILAC, GREYF = '#fff8c5', '#ddf4ff', '#ffd8d3', '#dafbe1', '#ecdcff', '#f6f8fa'
MONO = "ui-monospace,Menlo,Consolas,monospace"


def mono(D, x, y, s, fs=13, c=INK, anchor='middle', bold=False):
    b = ' font-weight="700"' if bold else ''
    D.raw(f'<text x="{x}" y="{y}" font-size="{fs}" font-family="{MONO}" text-anchor="{anchor}" fill="{c}"{b} xml:space="preserve">{esc(s)}</text>')
    return D


def pc(D, x, y, label='', fill=SKY, w=56, h=40, fs=12):
    """一台電腦（螢幕＋底座），(x, y) 是螢幕左上角"""
    D.box(x, y, w, h, '', fill=fill, r=5)
    D.line([(x + w / 2 - 10, y + h + 8), (x + w / 2 + 10, y + h + 8)], INK, 3).line([(x + w / 2, y + h), (x + w / 2, y + h + 8)], INK, 2)
    if label: D.text(x + w / 2, y + h + 26, label, fs=fs)
    return D


def phone(D, x, y, label='', fill=MINT, fs=12):
    D.box(x, y, 26, 44, '', fill=fill, r=5).line([(x + 9, y + 38), (x + 17, y + 38)], INK, 2)
    if label: D.text(x + 13, y + 62, label, fs=fs)
    return D


def router(D, x, y, label='', fill=SOFT, w=70, h=30, fs=12):
    D.box(x, y, w, h, label, fill=fill, r=15, fs=fs, bold=True)
    return D


def cloud(D, cx, cy, s='網際網路', fs=13, sc=1.0):
    r = 22 * sc
    for dx, dy, rr in [(-32, 6, 0.9), (-10, -10, 1.15), (18, -6, 1.0), (36, 8, 0.8), (4, 12, 1.1)]:
        D.raw(f'<circle cx="{cx + dx*sc}" cy="{cy + dy*sc}" r="{r*rr}" fill="{GREYF}" stroke="{GREY}" stroke-width="1.5"/>')
    for dx, dy, rr in [(-32, 6, 0.9), (-10, -10, 1.15), (18, -6, 1.0), (36, 8, 0.8), (4, 12, 1.1)]:
        D.raw(f'<circle cx="{cx + dx*sc}" cy="{cy + dy*sc}" r="{r*rr - 1.5}" fill="{GREYF}"/>')
    D.text(cx, cy + 8 * sc, s, fs=fs, bold=True)
    return D


# ---------------------------------------------------------------- 第 1 章
D = Dia(540, 210, 13)
for r, (ok, a, b, res) in enumerate([(True, '閃 2 下 ＝「吃飯了」', '閃 2 下 ＝「吃飯了」', '收到：吃飯了 ✔'), (False, '閃 2 下 ＝「吃飯了」', '閃 2 下 ＝「有危險」', '收到：有危險 ✘')]):
    y = 14 + r * 100
    D.box(10, y, 180, 78, '', fill=MINT if ok else PINK).text(100, y + 22, '傳的人的約定', GREY, 12).text(100, y + 50, a, fs=13, bold=True)
    D.box(350, y, 180, 78, '', fill=MINT if ok else PINK).text(440, y + 22, '收的人的約定', GREY, 12).text(440, y + 50, b, fs=13, bold=True)
    D.arrow(196, y + 30, 344, y + 30, ORANGE, 2.5, '手電筒閃 2 下', dy=-8, fs=12)
    D.text(270, y + 62, res, GREEN if ok else RED, 13, bold=True)
D.save('01-protocol', '兩邊的約定一樣，閃兩下就能正確傳達吃飯了；約定不一樣，同樣的閃兩下會被理解成別的意思')

arch('01-layers', '網路的四層分工：應用、傳輸、網路、連結，每一層只管自己的事，各自在哪幾章',
     [N('應用：要傳什麼？網頁、訊息、影片（第 7、8、11、12 章）', SOFT, bold=True), N('傳輸：切成小包、編號、確認有沒有收到（第 2、6 章）', MINT),
      N('網路：寫上位址，一站一站轉送到目的地（第 3、5 章）', SKY), N('連結：用電、光或無線電把位元送到「下一站」（第 1、4、9、10 章）', LILAC)], w=500, mw=430)

# ---------------------------------------------------------------- 第 2 章
D = Dia(540, 250, 12)
D.text(135, 18, '電路交換：整條線被占住', bold=True, fs=13).text(405, 18, '封包交換：大家輪流用', bold=True, fs=13)
D.line([(270, 30), (270, 240)], GREY, 1, dash='4 4')
for i, (c, n) in enumerate([(RED, 'A'), (BLUE, 'B'), (GREEN, 'C')]):
    y = 56 + i * 56
    D.circle(30, y, 13, c=c, fill='#fff').text(30, y + 5, n, c, 13, bold=True)
    D.circle(240, y, 13, c=c, fill='#fff').text(240, y + 5, n + "'", c, 13, bold=True)
    D.line([(43, y), (90, 112)], c if i == 0 else GREY, 2.5 if i == 0 else 1.5, dash=None if i == 0 else '4 3')
    D.line([(180, 112), (227, y)], c if i == 0 else GREY, 2.5 if i == 0 else 1.5, dash=None if i == 0 else '4 3')
D.line([(90, 112), (180, 112)], RED, 6)
D.text(135, 102, 'A 專用', RED, 11, bold=True).text(135, 206, 'B 和 C 只能等 A 講完', GREY, 12).text(135, 224, '就算 A 沒在講話，線也是占著的', GREY, 12)
for i, (c, n) in enumerate([(RED, 'A'), (BLUE, 'B'), (GREEN, 'C')]):
    y = 56 + i * 56
    D.circle(300, y, 13, c=c, fill='#fff').text(300, y + 5, n, c, 13, bold=True)
    D.circle(510, y, 13, c=c, fill='#fff').text(510, y + 5, n + "'", c, 13, bold=True)
    D.line([(313, y), (360, 112)], c, 2).line([(450, 112), (497, y)], c, 2)
D.line([(360, 112), (450, 112)], INK, 2)
for k, c in enumerate([RED, BLUE, RED, GREEN, BLUE, GREEN, RED]):
    D.box(364 + k * 12, 105, 10, 14, '', c=c, fill=c, r=2, sw=1)
D.text(405, 206, '每個人的資料切成小包', GREY, 12).text(405, 224, '混在同一條線上，誰有東西誰就送', GREY, 12)
D.save('02-switching', '電路交換讓 A 獨占整條線，B 和 C 只能等；封包交換把每個人的資料切成小包，混在同一條線上輪流送')

D = Dia(540, 150, 12)
D.box(10, 34, 300, 70, '', fill=SOFT).box(310, 34, 220, 70, '', fill=SKY)
D.text(160, 24, '標頭（寫在信封上的字）', bold=True, fs=13).text(420, 24, '內容（信封裡的東西）', bold=True, fs=13)
for i, (t, v) in enumerate([('從哪裡來', '192.0.2.10'), ('要去哪裡', '203.0.113.5'), ('第幾包', '3／共 8'), ('檢查碼', 'A7')]):
    x = 16 + i * 74
    D.box(x, 42, 70, 54, '', fill='#fff', r=4, sw=1.2).text(x + 35, 60, t, GREY, 11)
    mono(D, x + 35, 84, v, 10 if i < 2 else 12, bold=True)
mono(D, 420, 66, '…的時候記得帶', 13)
mono(D, 420, 88, '傘，氣象說下午…', 13)
D.text(270, 128, '路上的每一台機器只看標頭，不用打開內容', GREY, 12)
D.save('02-packet', '一個封包分成標頭和內容：標頭寫著從哪裡來、要去哪裡、第幾包、檢查碼；內容是訊息的其中一小段')

# ---------------------------------------------------------------- 第 3 章
D = Dia(540, 190, 12)
vals = [192, 168, 1, 25]
for i, v in enumerate(vals):
    x = 70 + i * 106
    D.box(x, 40, 86, 46, str(v), fill=SKY if i < 3 else SOFT, fs=22, bold=True)
    mono(D, x + 43, 106, format(v, '08b'), 12, GREY)
    if i < 3: D.text(x + 96, 72, '.', fs=24, bold=True)
D.line([(70, 126), (368, 126)], BLUE, 3).text(219, 146, '網路部分：哪一條街（同一個網路的機器，這三段都一樣）', BLUE, 12)
D.line([(388, 126), (474, 126)], ORANGE, 3).text(431, 168, '主機部分：', ORANGE, 12).text(431, 184, '這條街上的第幾號', ORANGE, 12)
D.text(270, 22, '一個 IPv4 位址：四個 0 到 255 的數，用點隔開', bold=True, fs=13)
D.save('03-ipv4', 'IPv4 位址 192.168.1.25 由四個 0 到 255 的數組成，每個數是 8 個位元；前三段是網路部分，最後一段是主機部分')

D = Dia(540, 240, 12)
D.box(10, 16, 250, 212, '', fill=GREYF).text(135, 36, '家裡（私有位址，只在家裡有效）', bold=True, fs=12)
pc(D, 30, 54, '', SKY); mono(D, 58, 120, '.10', 12, bold=True)
phone(D, 122, 52, ''); mono(D, 135, 120, '.11', 12, bold=True)
pc(D, 184, 54, '', SKY); mono(D, 212, 120, '.12', 12, bold=True)
router(D, 93, 150, '路由器', w=84)
for x in (58, 135, 212): D.line([(x, 126), (135, 148)], GREY, 1.5)
mono(D, 135, 198, '路由器對內是 192.168.1.1', 10)
D.text(135, 216, '三台裝置：192.168.1.10、.11、.12', GREY, 11)
D.line([(177, 165), (330, 165), (330, 112)], INK, 2.5)
mono(D, 400, 186, '對外 203.0.113.7', 12, ORANGE, bold=True)
D.text(400, 206, '全家共用這一個公開位址', ORANGE, 12)
cloud(D, 430, 70)
D.line([(330, 112), (384, 86)], INK, 2.5)
D.text(430, 130, '外面的世界只看得到 203.0.113.7', GREY, 11)
D.save('03-nat', '家裡的三台裝置各有一個 192.168.1 開頭的私有位址，透過路由器共用一個公開位址 203.0.113.7 連到網際網路')

# ---------------------------------------------------------------- 第 4 章
D = Dia(540, 250, 12)
D.text(40, 30, '電信公司', GREY, 12).line([(10, 60), (84, 60)], ORANGE, 4).text(46, 78, '光纖或電話線', ORANGE, 11)
D.box(86, 40, 80, 40, '數據機', fill=PINK, bold=True)
D.text(126, 98, '把光或電話線的', GREY, 11).text(126, 113, '訊號轉成網路線', GREY, 11)
D.line([(166, 60), (206, 60)], INK, 3)
D.box(208, 34, 110, 52, '路由器', fill=SOFT, bold=True, fs=14)
D.text(263, 104, '家的大門：', GREY, 11).text(263, 119, '分配位址、指路', GREY, 11)
for k in range(3):
    D.path(f'M{318 + 8 + k*8} {44 - k*5}q10 {16 + k*5} 0 {32 + k*10}', BLUE, 2)
D.text(380, 30, 'Wi-Fi（無線）', BLUE, 12, bold=True)
phone(D, 400, 44, '手機'); D.box(448, 46, 62, 40, '', fill=MINT, r=4).line([(440, 90), (518, 90)], INK, 3).text(479, 108, '筆電', fs=12)
D.line([(216, 86), (216, 150), (240, 150), (240, 170)], INK, 3).line([(310, 86), (310, 150), (380, 150), (380, 170)], INK, 3)
D.text(150, 140, '網路線（有線）', INK, 12, bold=True)
pc(D, 212, 172, '桌機'); D.box(346, 172, 70, 44, '', fill=SKY, r=4).text(381, 236, '電視', fs=12)
D.save('04-home', '家裡的網路：電信公司的線進到數據機，再接路由器；路由器用 Wi-Fi 連手機和筆電，用網路線連桌機和電視')

D = Dia(540, 220, 12)
D.box(180, 20, 180, 56, '交換器', fill=SOFT, bold=True, fs=15)
names = ['A', 'B', 'C', 'D']; macs = ['…:1A', '…:2B', '…:3C', '…:4D']
for i in range(4):
    x = 198 + i * 48
    D.box(x - 12, 62, 24, 16, str(i + 1), fill='#fff', r=3, fs=11, sw=1.2)
    px = 60 + i * 140
    D.line([(x, 78), (px, 130)], INK, 2)
    pc(D, px - 28, 132, '', SKY)
    D.text(px, 158, names[i], fs=14, bold=True)
    mono(D, px, 196, 'MAC ' + macs[i], 10, GREY)
D.box(398, 6, 132, 84, '', fill='#fff', r=4, sw=1.2).text(464, 22, '交換器的筆記', bold=True, fs=12)
for i in range(4):
    mono(D, 412, 40 + i * 14, f'{macs[i]}  → {i + 1} 號孔', 11, anchor='start')
D.text(90, 40, '看到 A 要給 C 的資料', GREY, 12).text(90, 58, '只從 3 號孔送出去', GREY, 12)
D.save('04-switch', '交換器有四個孔各接一台電腦，它記住每個孔接的是哪個 MAC 位址，所以 A 給 C 的資料只會從 3 號孔送出')

# ---------------------------------------------------------------- 第 5 章
D = Dia(540, 190, 12)
pc(D, 10, 60, '你', MINT)
xs = [110, 210, 310, 410]
for i, x in enumerate(xs):
    router(D, x - 6, 66, f'路由器 {i + 1}', w=76, fs=11)
D.box(482, 56, 50, 50, '網站', fill=SOFT, bold=True)
pts = [66] + [x - 6 for x in xs] + [482]
ends = [104] + [x + 70 for x in xs]
for i in range(5):
    D.line([(ends[i] if i else 68, 81), (pts[i + 1] - 2, 81)], ORANGE, 2.5, arrow='end')
D.text(270, 30, '封包像接力賽：每一棒只負責交給下一棒', bold=True, fs=13)
for i, t in enumerate(['家裡的', '電信公司的', '跨國的', '對方機房的']):
    D.text(xs[i] + 32, 116, t, GREY, 11)
D.text(270, 150, '每一台路由器都只做一件事：看封包上的「要去哪裡」，', GREY, 12).text(270, 168, '查自己的表，決定往哪一條線送。沒有任何一台知道完整的路線。', GREY, 12)
D.save('05-hops', '封包從你的電腦出發，經過家裡的、電信公司的、跨國的、對方機房的路由器，一站一站接力送到網站')

D = Dia(540, 250, 12)
P = {'A': (60, 60), 'B': (200, 34), 'C': (340, 60), 'D': (130, 180), 'E': (290, 190), 'F': (470, 130)}
E = [('A', 'B'), ('B', 'C'), ('C', 'F'), ('A', 'D'), ('D', 'E'), ('E', 'F'), ('B', 'E'), ('C', 'E')]
for a, b in E:
    cut = (a, b) == ('B', 'C')
    D.line([P[a], P[b]], RED if cut else GREY, 2, dash='5 4' if cut else None)
for a, b in [('A', 'D'), ('D', 'E'), ('E', 'F')]:
    D.line([P[a], P[b]], GREEN, 5)
D.text(270, 34, '✘ 這條線斷了', RED, 12, bold=True)
for k, (x, y) in P.items():
    D.circle(x, y, 20, fill=SOFT if k in 'AF' else '#fff').text(x, y + 5, k, fs=15, bold=True)
D.text(60, 100, '出發', GREY, 12).text(470, 170, '目的地', GREY, 12)
D.text(250, 228, '路不只一條。一條斷了，路由器會自動改走別條（綠色）', GREEN, 12, bold=True)
D.save('05-mesh', '網路像一張網：從 A 到 F 有好幾條路，B 到 C 的線斷了，封包會自動改走 A、D、E、F 這條路')

# ---------------------------------------------------------------- 第 6 章
def timeline(name, alt, title, left, right, msgs, h=None, notes=()):
    D = Dia(540, h or (70 + len(msgs) * 44), 12)
    D.text(270, 18, title, bold=True, fs=13)
    D.box(60, 30, 100, 28, left, fill=MINT, bold=True).box(380, 30, 100, 28, right, fill=SOFT, bold=True)
    H = D.h
    D.line([(110, 58), (110, H - 8)], GREY, 2).line([(430, 58), (430, H - 8)], GREY, 2)
    for i, m in enumerate(msgs):
        y = 80 + i * 44
        d, text, c = m[0], m[1], m[2]
        lost = len(m) > 3 and m[3]
        if d == '>':
            D.line([(114, y), (270 if lost else 426, y + 14)], c, 2.5, arrow=None if lost else 'end')
        elif d == '<':
            D.line([(426, y), (270 if lost else 114, y + 14)], c, 2.5, arrow=None if lost else 'end')
        if lost: D.text(280 if d == '>' else 260, y + 20, '✘', RED, 16, bold=True)
        if d in '<>': D.text(270, y - 4, text, c, 12, bold=True)
        else: D.text(102 if d == 'L' else 438, y + 8, text, c, 11, 'end' if d == 'L' else 'start')
    for x, y, t, c in notes: D.text(x, y, t, c, 11)
    return D.save(name, alt)

timeline('06-handshake', 'TCP 的三向交握：你的電腦說我想連線，伺服器回答好而且我也準備好了，你的電腦再回答收到，連線才算建立',
         '開始傳資料之前，先打三聲招呼', '你的電腦', '伺服器',
         [('>', '① 我想跟你連線，可以嗎？', BLUE), ('<', '② 可以。我也準備好了，你聽得到嗎？', ORANGE), ('>', '③ 聽得到。那我開始傳了', BLUE)])
timeline('06-retransmit', '第 2 個封包在路上不見了，傳的一方等不到確認，過一段時間就自動重傳一次，直到收到確認為止',
         '封包不見了怎麼辦：等不到回音就重傳', '傳的一方', '收的一方',
         [('>', '第 1 包', BLUE), ('<', '收到 1 了', GREEN), ('>', '第 2 包', BLUE, True), ('L', '等……沒有回音', RED), ('>', '第 2 包（重傳）', BLUE), ('<', '收到 2 了', GREEN)])

# ---------------------------------------------------------------- 第 7 章
D = Dia(540, 250, 12)
D.box(235, 10, 70, 30, '根 .', fill=PINK, bold=True)
tl = ['tw', 'jp', 'com', 'org']
for i, t in enumerate(tl):
    x = 70 + i * 130
    D.box(x - 30, 76, 60, 30, t, fill=SOFT, bold=True).line([(270, 40), (x, 76)], GREY, 1.5)
for i, t in enumerate(['edu', 'com', 'gov']):
    x = 30 + i * 62
    D.box(x - 24, 140, 48, 28, t, fill=SKY, fs=12).line([(70, 106), (x, 140)], GREY, 1.5)
D.box(280, 140, 100, 28, 'example', fill=SKY, fs=12).line([(330, 106), (330, 140)], GREY, 1.5)
D.box(410, 140, 100, 28, 'example', fill=SKY, fs=12).line([(460, 106), (460, 140)], GREY, 1.5)
D.box(292, 200, 76, 28, 'www', fill=MINT, fs=12).line([(330, 168), (330, 200)], GREY, 1.5)
mono(D, 440, 220, 'www.example.com', 13, BLUE, bold=True)
D.line([(372, 214), (382, 214)], BLUE, 2)
D.text(450, 26, '從右邊讀起：', GREY, 12, 'middle').text(450, 44, 'com → example → www', GREY, 12)
D.text(92, 190, '.tw 底下再分', GREY, 11).text(92, 206, '學校、公司、政府', GREY, 11)
D.save('07-tree', '網域名稱是一棵倒過來的樹：最上面是根，下面是 tw、jp、com、org，再下面是各個網域，www.example.com 要從右邊讀起')

D = Dia(540, 300, 12)
pc(D, 14, 120, '你的電腦', MINT)
D.box(140, 112, 110, 60, '查號台\n（DNS 解析器）', fill=SOFT, bold=True)
srv = [('根伺服器', PINK, 30), ('.com 的伺服器', SKY, 122), ('example.com\n的伺服器', LILAC, 214)]
for t, c, y in srv:
    D.box(380, y, 150, 56, t, fill=c, bold=True)
D.arrow(72, 132, 138, 132, BLUE, 2, '① www.example.com 在哪？', dy=-22, fs=11)
D.arrow(138, 156, 72, 156, GREEN, 2, '⑧ 在 203.0.113.5', dx=-30, dy=50, fs=11)
D.line([(250, 122), (378, 52)], BLUE, 2, arrow='end').text(300, 66, '② 問', BLUE, 11)
D.line([(378, 70), (252, 132)], ORANGE, 2, arrow='end').text(338, 112, '③ 我不知道，去問 .com', ORANGE, 11, 'start')
D.line([(252, 142), (378, 142)], BLUE, 2, arrow='end').text(312, 138, '④ 問', BLUE, 11)
D.line([(378, 162), (252, 154)], ORANGE, 2, arrow='end').text(316, 180, '⑤ 去問 example.com', ORANGE, 11)
D.line([(250, 166), (378, 234)], BLUE, 2, arrow='end').text(296, 222, '⑥ 問', BLUE, 11)
D.line([(378, 252), (240, 174)], GREEN, 2, arrow='end').text(300, 262, '⑦ 在 203.0.113.5', GREEN, 11, bold=True)
D.text(195, 196, '查到之後會記住', GREY, 11).text(195, 212, '一陣子（快取）', GREY, 11)
D.save('07-steps', '查詢 www.example.com 的過程：你的電腦問解析器，解析器依序問根伺服器、.com 的伺服器、example.com 的伺服器，最後把位址帶回來')

# ---------------------------------------------------------------- 第 8 章
D = Dia(540, 170, 12)
parts = [('https', '協定', RED, 5), ('://', '', GREY, 3), ('www.example.com', '主機名稱', BLUE, 15), ('/books/list.html', '路徑', GREEN, 16), ('?page=2', '查詢', PURPLE, 7)]
x = 22; cw = 10.8
notes = {'協定': '用哪一種規則溝通', '主機名稱': '要找哪一台伺服器', '路徑': '要那台伺服器上的哪個東西', '查詢': '附帶的條件'}
for s, lab, c, n in parts:
    w = n * cw
    mono(D, x, 50, s, 18, c, 'start', True)
    if lab:
        D.line([(x, 58), (x + w - 3, 58)], c, 2.5)
        D.text(x + w / 2, 78, lab, c, 13, bold=True)
        D.text(x + w / 2, 96 if lab != '路徑' else 96, notes[lab], GREY, 11)
    x += w
D.text(270, 22, '一個網址的各個部分', bold=True, fs=13)
D.text(270, 136, '瀏覽器先用「主機名稱」去問 DNS 得到 IP 位址，連上那台伺服器，', GREY, 12).text(270, 154, '再用「協定」規定的方式，跟它要「路徑」上的東西', GREY, 12)
D.save('08-url', '網址的結構：https 是協定，www.example.com 是主機名稱，/books/list.html 是路徑，?page=2 是查詢')

D = Dia(540, 230, 12)
pc(D, 14, 80, '瀏覽器', MINT)
D.box(452, 70, 76, 70, '伺服器', fill=SOFT, bold=True)
D.box(110, 20, 300, 74, '', fill=SKY, r=6)
D.text(260, 12, '請求（request）', BLUE, 12, bold=True)
for i, s in enumerate(['GET /books/list.html HTTP/1.1', 'Host: www.example.com', 'Accept-Language: zh-TW']):
    mono(D, 122, 42 + i * 18, s, 12, anchor='start')
D.line([(74, 92), (108, 70)], BLUE, 2).line([(412, 60), (450, 92)], BLUE, 2.5, arrow='end')
D.box(110, 124, 300, 92, '', fill=MINT, r=6)
D.text(260, 116, '回應（response）', GREEN, 12, bold=True)
for i, s in enumerate(['HTTP/1.1 200 OK', 'Content-Type: text/html', '', '<html><h1>書單</h1>…']):
    mono(D, 122, 146 + i * 18, s, 12, anchor='start', bold=(i == 0))
D.line([(450, 124), (412, 160)], GREEN, 2).line([(108, 168), (74, 124)], GREEN, 2.5, arrow='end')
D.save('08-http', 'HTTP 的一來一回：瀏覽器送出請求說要 /books/list.html，伺服器回應 200 OK 並且把網頁的內容送回來')

# ---------------------------------------------------------------- 第 9 章
D = Dia(540, 170, 12)
D.box(40, 50, 460, 50, '', fill='#eaf6ff', r=4)
D.line([(40, 50), (500, 50)], BLUE, 4).line([(40, 100), (500, 100)], BLUE, 4)
pts = [(40, 78)]
x = 40; up = True
while x < 500:
    x += 46; pts.append((min(x, 500), 54 if up else 96)); up = not up
D.line(pts, RED, 2.5, arrow='end')
D.text(20, 80, '光', RED, 13, bold=True)
D.text(270, 30, '光纖：一根比頭髮略粗的玻璃絲', bold=True, fs=13)
D.text(270, 126, '光在玻璃絲裡碰到邊緣就被反射回來，一路彈著前進，不會漏出去', GREY, 12)
D.text(270, 148, '速度大約每秒 20 萬公里（真空中光速的三分之二）', GREY, 12)
D.save('09-fiber', '光纖是一根細玻璃絲，光在裡面碰到邊緣就反射回來，一路彈著往前跑，速度大約每秒二十萬公里')

D = Dia(540, 220, 12)
D.text(135, 18, '頻寬：水管有多粗', BLUE, 13, bold=True).text(405, 18, '延遲：水管有多長', ORANGE, 13, bold=True)
D.line([(270, 30), (270, 210)], GREY, 1, dash='4 4')
D.box(40, 44, 190, 16, '', fill=SKY, r=8).text(135, 80, '細：一秒流過去的水少', fs=12)
D.box(40, 104, 190, 50, '', fill=SKY, r=14).text(135, 174, '粗：一秒流過去的水多', fs=12)
D.text(135, 200, '決定「下載大檔案要多久」', GREY, 12)
D.box(340, 52, 130, 22, '', fill=SOFT, r=11).text(405, 94, '短：一開水龍頭水就到', fs=12)
D.box(290, 120, 240, 22, '', fill=SOFT, r=11).text(405, 162, '長：開了要等一下水才到', fs=12)
D.text(405, 200, '決定「按下去到有反應要多久」', GREY, 12)
D.save('09-bw-lat', '頻寬像水管的粗細，決定一秒能送多少資料；延遲像水管的長度，決定資料從出發到抵達要等多久')

# ---------------------------------------------------------------- 第 10 章
D = Dia(540, 200, 11)
D.text(270, 18, '無線電波的頻率：誰用哪一段', bold=True, fs=13)
bands = [('AM\n廣播', 40, PINK), ('FM\n廣播', 46, PINK), ('電視', 40, PINK), ('行動網路\n4G／5G', 96, SKY), ('Wi-Fi\n2.4 GHz', 56, MINT), ('Wi-Fi\n5、6 GHz', 62, MINT), ('衛星\n雷達', 56, LILAC), ('紅外線\n可見光', 70, SOFT)]
x = 20
for t, w, c in bands:
    D.box(x, 50, w, 50, t, fill=c, r=3, fs=11, sw=1.2); x += w + 4
D.line([(20, 124), (520, 124)], INK, 2, arrow='end')
D.text(20, 144, '頻率低', GREY, 12, 'start').text(520, 144, '頻率高', GREY, 12, 'end')
D.text(120, 170, '傳得遠、能繞過障礙', BLUE, 12, bold=True).text(120, 188, '但一秒能載的資料少', BLUE, 12)
D.text(410, 170, '一秒能載的資料多', ORANGE, 12, bold=True).text(410, 188, '但傳不遠、容易被牆擋住', ORANGE, 12)
D.save('10-spectrum', '無線電波依頻率由低到高：廣播、電視、行動網路、Wi-Fi、衛星；頻率低的傳得遠但載的資料少，頻率高的相反')

D = Dia(540, 240, 12)
def hexa(cx, cy, r, fill):
    pts = ' '.join(f'{cx + r*math.cos(math.radians(60*k)):.1f},{cy + r*math.sin(math.radians(60*k)):.1f}' for k in range(6))
    D.raw(f'<polygon points="{pts}" fill="{fill}" stroke="{GREY}" stroke-width="1.5"/>')
r = 58; cs = [(110, 80, SKY), (110 + 1.5 * r, 80 + r * 0.866, MINT), (110 + 3 * r, 80, SOFT), (110, 80 + 1.732 * r, SOFT), (110 + 3 * r, 80 + 1.732 * r, SKY)]
for cx, cy, c in cs:
    hexa(cx, cy, r, c)
    D.line([(cx, cy + 12), (cx, cy - 14)], INK, 3).line([(cx - 8, cy + 12), (cx, cy - 6), (cx + 8, cy + 12)], INK, 2)
    for k in (1, 2): D.path(f'M{cx - 5*k - 3} {cy - 14 - 3*k}q{5*k + 3} {-6*k} {10*k + 6} 0', BLUE, 1.5)
D.line([(120, 130), (190, 136)], RED, 3, arrow='end')
phone(D, 96, 108, '')
D.text(420, 60, '每一格是一個', GREY, 12).text(420, 78, '基地台負責的範圍', GREY, 12)
D.text(430, 140, '你移動到隔壁那一格，', RED, 12).text(430, 158, '手機會自動換成', RED, 12).text(430, 176, '跟隔壁的基地台連線', RED, 12)
D.save('10-cells', '行動網路把地面分成一格一格，每格有一座基地台；手機從一格移動到隔壁，會自動換成跟隔壁的基地台連線')

# ---------------------------------------------------------------- 第 11 章
D = Dia(540, 250, 12)
D.text(135, 18, '對稱加密：同一把鑰匙', bold=True, fs=13).text(405, 18, '公開金鑰加密：一對鑰匙', bold=True, fs=13)
D.line([(270, 30), (270, 240)], GREY, 1, dash='4 4')
def key(x, y, c):
    D.circle(x, y, 9, c=c, fill='#fff', sw=3).line([(x + 9, y), (x + 34, y)], c, 3).line([(x + 26, y), (x + 26, y + 8)], c, 3).line([(x + 33, y), (x + 33, y + 6)], c, 3)
def lock(x, y, c, open_=False):
    D.box(x, y, 30, 24, '', fill=c, r=4)
    D.path(f'M{x + 6} {y}v-8a9 9 0 0 1 18 0' + ('' if open_ else 'v8'), INK, 3)
D.box(20, 44, 90, 34, '上鎖', fill=SOFT).box(160, 44, 90, 34, '開鎖', fill=SOFT)
key(46, 104, ORANGE); key(186, 104, ORANGE)
D.text(135, 136, '鎖和開用同一把', fs=12).text(135, 164, '很快；但這把鑰匙', GREY, 12).text(135, 182, '要怎麼安全地交給對方？', RED, 12, bold=True)
D.box(290, 44, 100, 34, '上鎖', fill=SOFT).box(430, 44, 100, 34, '開鎖', fill=SOFT)
lock(325, 92, MINT, True); key(462, 104, PURPLE)
D.text(340, 136, '公鑰（鎖頭）', GREEN, 12, bold=True).text(340, 154, '可以給任何人', GREEN, 12)
D.text(480, 136, '私鑰', PURPLE, 12, bold=True).text(480, 154, '只有自己有', PURPLE, 12)
D.text(405, 188, '任何人都能用公鑰把東西鎖起來', fs=12).text(405, 206, '但只有私鑰打得開', fs=12).text(405, 230, '不用事先偷偷交換鑰匙', BLUE, 12, bold=True)
D.save('11-keys', '對稱加密上鎖和開鎖用同一把鑰匙；公開金鑰加密用一對鑰匙，公鑰像鎖頭可以給任何人，只有自己的私鑰打得開')

flowv('11-https', '瀏覽器和網站建立 HTTPS 連線的五個步驟：打招呼、伺服器出示憑證、瀏覽器檢查憑證、雙方商量出共用的鑰匙、之後的內容都加密',
      ['① 瀏覽器：你好，我想用加密的方式連線', '② 伺服器：這是我的憑證（上面有我的名字和公鑰）', '③ 瀏覽器檢查：憑證是可信任的機構簽發的嗎？\n名字和網址一樣嗎？過期了嗎？', '④ 雙方商量出一把只有彼此知道的鑰匙', '⑤ 之後所有的內容都用這把鑰匙加密 🔒'], w=460, bh=46, gap=14, fs=13, fill=MINT)

# ---------------------------------------------------------------- 第 12 章
D = Dia(540, 262, 12)
D.box(230, 14, 80, 44, '原始\n伺服器', fill=PINK, bold=True)
edge = [(90, 140, '台北的副本'), (270, 150, '東京的副本'), (450, 140, '法蘭克福的副本')]
for x, y, t in edge:
    D.box(x - 50, y - 18, 100, 36, t, fill=SOFT, fs=12).line([(270, 58), (x, y - 18)], GREY, 1.5, dash='5 4')
    phone(D, x - 13, y + 44, '')
    D.line([(x, y + 42), (x, y + 20)], GREEN, 2.5, arrow='end')
D.text(90, 250, '台灣的使用者', fs=11).text(270, 256, '日本的使用者', fs=11).text(450, 250, '德國的使用者', fs=11)
D.text(450, 30, '原始伺服器在很遠的地方；', GREY, 12).text(450, 48, '內容事先複製到各地的機房', GREY, 12)
D.text(90, 40, '每個人從離自己', GREEN, 12, bold=True).text(90, 58, '最近的副本拿', GREEN, 12, bold=True)
D.save('12-cdn', '內容傳遞網路把原始伺服器的內容事先複製到台北、東京、法蘭克福等地，每個使用者從離自己最近的副本拿')

D = Dia(540, 170, 12)
phone(D, 26, 50, '小安的手機')
D.box(110, 44, 110, 56, '小安的\n郵件伺服器', fill=SOFT, bold=True)
D.box(320, 44, 110, 56, '阿哲的\n郵件伺服器', fill=SKY, bold=True)
phone(D, 488, 50, '阿哲的手機')
D.arrow(56, 72, 108, 72, BLUE, 2.5, '① 寄出', dy=-10, fs=11)
D.arrow(222, 72, 318, 72, BLUE, 2.5, '③ 轉送', dy=-10, fs=11)
D.arrow(486, 72, 432, 72, GREEN, 2.5, '④ 來拿信', dy=-10, fs=11)
D.box(215, 122, 110, 32, 'DNS', fill=PINK, bold=True)
D.line([(165, 100), (232, 122)], ORANGE, 2, arrow='end')
D.text(120, 136, '② 先問：收 example.org', ORANGE, 11).text(120, 152, '的信的是哪一台？', ORANGE, 11)
D.text(450, 136, '信先放在伺服器上，', GREY, 11).text(450, 152, '阿哲上線時才來拿', GREY, 11)
D.save('12-email', '一封電子郵件的路：小安的手機交給自己的郵件伺服器，它問 DNS 找到阿哲的郵件伺服器並轉送過去，阿哲的手機上線時再來拿')

# ---------------------------------------------------------------- 第 13 章
flowv('13-journey', '打開一個網頁的完整過程：輸入網址、DNS 查位址、TCP 三向交握、建立加密、送出 HTTP 請求、伺服器回應、瀏覽器畫出網頁',
      ['① 你輸入網址，按下 Enter', '② DNS：把名字換成 IP 位址（第 7 章）', '③ TCP：和那個位址打三聲招呼，建立連線（第 6 章）', '④ 加密：檢查憑證，商量出鑰匙（第 11 章）', '⑤ HTTP：送出請求「給我這一頁」（第 8 章）', '⑥ 伺服器回應；內容切成封包，一站一站送回來（第 2、5 章）', '⑦ 瀏覽器把封包拼回去，畫出網頁；\n發現還需要圖片，回到 ⑤ 再要'], back=(6, 4, '每張圖\n都要再\n要一次'), w=540, bh=40, gap=12, fs=12, fill=SKY)
print('figs ok')
