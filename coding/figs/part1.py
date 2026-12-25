#!/usr/bin/env python3
"""《第一行程式》的圖。用法：python3 coding/figs/part1.py"""
import sys, pathlib, math
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / 'tools'))
from figlib import *

setbook('coding')
SOFT, SKY, PINK, MINT, LILAC, GREYF = '#fff8c5', '#ddf4ff', '#ffd8d3', '#dafbe1', '#ecdcff', '#f6f8fa'
MONO = "ui-monospace,Menlo,Consolas,monospace"


def cells(D, x, y, vals, cw=44, ch=38, fill='#fff', hi=None, fs=15, idx=None, c=INK):
    """畫一排格子（清單）。hi = {第幾格: 顏色}；idx = 上面要不要標索引（從多少開始）"""
    hi = hi or {}
    for i, v in enumerate(vals):
        D.box(x + i * cw, y, cw, ch, str(v), c=c, fill=hi.get(i, fill), r=3, fs=fs, sw=1.5, bold=True)
        if idx is not None:
            D.text(x + i * cw + cw / 2, y - 7, str(idx + i), GREY, fs - 3)
    return D


def diamond(D, cx, cy, w, h, text, fill=SKY, fs=None):
    D.path(f'M{cx} {cy - h/2}L{cx + w/2} {cy}L{cx} {cy + h/2}L{cx - w/2} {cy}z', INK, 2, fill)
    n = len(text.split('\n')); fs = fs or D.fs
    D.text(cx, cy + fs * 0.36 - (n - 1) * fs * 0.65, text, fs=fs, bold=True)
    return D


def code(D, x, y, lines, fs=13, c=INK, lh=20):
    for i, ln in enumerate(lines):
        D.raw(f'<text x="{x}" y="{y + i*lh}" font-size="{fs}" font-family="{MONO}" fill="{c}" xml:space="preserve">{esc(ln)}</text>')
    return D


# ---------------------------------------------------------------- 第 1 章
D = Dia(540, 232, 13)
for i, (t, c) in enumerate([('輸入', MINT), ('處理', SOFT), ('輸出', SKY)]):
    D.box(90 + i * 160, 14, 110, 44, t, fill=c, fs=16, bold=True)
    if i < 2: D.arrow(202 + i * 160, 36, 248 + i * 160, 36)
rows = [('計算機', '你按 12 × 3 ＝', '算出乘積', '螢幕顯示 36'), ('翻譯', '一句英文', '查字、排句子', '一句中文'), ('遊戲', '你按了「跳」', '算角色的新位置', '畫出下一格畫面'), ('導航', '你在哪、要去哪', '找最快的路', '地圖上的路線')]
for r, row in enumerate(rows):
    y = 92 + r * 36
    D.text(6, y, row[0], GREY, 12, 'start')
    for i in range(3):
        D.text(145 + i * 160, y, row[i + 1], fs=13)
    if r < 3: D.line([(6, y + 13), (534, y + 13)], '#d0d7de', 1)
D.text(145, 76, '給它什麼', GREY, 11).text(305, 76, '它做了什麼', GREY, 11).text(465, 76, '你得到什麼', GREY, 11)
D.save('01-ipo', '程式做的事都能拆成三段：輸入、處理、輸出。計算機、翻譯、遊戲、導航各自的三段')

flowv('01-tallest', '找出全班最高的人的演算法：先讓第一位當目前最高，再一個一個比，比完站著的就是最高',
      ['① 請第一位同學站出來，當「目前最高」', '② 請下一位同學走過來', '③ 他比「目前最高」的人高嗎？\n是 → 換他站著；不是 → 不變', '④ 後面還有人嗎？', '⑤ 沒有人了：站著的就是全班最高'],
      back=(3, 1, '還有\n回到 ②'), w=500, bh=48, gap=16, fs=13, fill=SOFT)

# ---------------------------------------------------------------- 第 2 章
D = Dia(540, 150, 13)
D.box(20, 30, 190, 96, '', fill=GREYF)
code(D, 34, 56, ['print("你好")', 'age = 12', 'print(age + 1)'], 13)
D.text(115, 20, '你寫的程式（文字檔）', bold=True)
D.arrow(214, 78, 262, 78)
D.box(266, 44, 110, 68, 'Python\n直譯器', fill=SOFT, bold=True)
D.text(321, 132, '一次讀一行，照著做', GREY, 12)
D.arrow(380, 78, 428, 78)
D.box(432, 30, 96, 96, '', fill='#1f2328')
code(D, 444, 62, ['你好', '13'], 14, '#7ee787', 24)
D.text(480, 20, '結果', bold=True)
D.save('02-interp', '你寫的程式是一個文字檔，Python 直譯器從第一行開始一次讀一行、照著做，結果顯示在畫面上')

D = Dia(540, 170, 13)
for i, (nm, v, c) in enumerate([('age', '12', SOFT), ('name', '"小安"', MINT), ('height', '148.5', SKY)]):
    x = 40 + i * 175
    D.box(x, 62, 120, 70, v, fill=c, fs=18, bold=True)
    D.path(f'M{x + 20} {62}L{x + 30} {30}L{x + 100} {30}L{x + 100} {54}L{x + 36} {54}z', INK, 1.8, '#fff')
    D.raw(f'<text x="{x + 66}" y="47" font-size="14" font-family="{MONO}" text-anchor="middle" fill="{INK}" font-weight="700">{nm}</text>')
D.text(270, 158, '變數 ＝ 一個貼了名字的盒子。名字在標籤上，值在盒子裡。', GREY, 12)
D.save('02-box', '三個變數畫成三個貼了名牌的盒子：age 裡面是 12，name 裡面是小安，height 裡面是 148.5')

D = Dia(540, 190, 13)
D.raw(f'<text x="270" y="24" font-size="17" font-family="{MONO}" text-anchor="middle" fill="{INK}" font-weight="700">x = x + 1</text>')
D.box(30, 56, 140, 100, '', fill=GREYF).text(100, 76, '① 先看右邊', bold=True).text(100, 100, 'x 現在是 5', fs=13).text(100, 124, '5 ＋ 1 ＝ 6', fs=15, bold=True)
D.arrow(176, 106, 214, 106)
D.box(220, 56, 140, 100, '', fill=GREYF).text(290, 76, '② 再做等號', bold=True).text(290, 100, '把 6 放進 x', fs=13).text(290, 124, '舊的 5 被蓋掉', RED, 13)
D.arrow(366, 106, 404, 106)
D.box(410, 56, 110, 100, '', fill=SOFT).text(465, 76, '結果', bold=True)
D.raw(f'<text x="465" y="120" font-size="20" font-family="{MONO}" text-anchor="middle" fill="{INK}" font-weight="700">x → 6</text>')
D.text(270, 180, '「＝」不是「等於」，是「把右邊算出來的結果，放進左邊的盒子」', GREY, 12)
D.save('02-assign', 'x = x + 1 分兩步：先算右邊，x 是 5 所以 5 加 1 得 6；再把 6 放進 x，原來的 5 被蓋掉')

# ---------------------------------------------------------------- 第 3 章
D = Dia(540, 176, 13)
for i, (t, en, ex, use, c) in enumerate([('整數', 'int', '42　-7　0', '個數、次數', SOFT), ('浮點數', 'float', '3.14　-0.5　2.0', '有小數的量', SKY), ('字串', 'str', '"你好"　"12"', '文字', MINT), ('布林', 'bool', 'True　False', '是或不是', PINK)]):
    x = 10 + i * 132
    D.box(x, 12, 124, 150, '', fill=c)
    D.text(x + 62, 38, t, fs=16, bold=True)
    D.raw(f'<text x="{x + 62}" y="62" font-size="14" font-family="{MONO}" text-anchor="middle" fill="{BLUE}" font-weight="700">{en}</text>')
    D.line([(x + 14, 74), (x + 110, 74)], GREY, 1)
    D.raw(f'<text x="{x + 62}" y="100" font-size="12" font-family="{MONO}" text-anchor="middle" fill="{INK}">{esc(ex)}</text>')
    D.text(x + 62, 138, use, GREY, 12)
D.save('03-types', '四種最常用的資料型別：整數 int、浮點數 float、字串 str、布林 bool，各自的例子和用途')

D = Dia(540, 170, 13)
D.text(270, 20, '17 顆糖，每袋裝 5 顆', bold=True)
k = 0
for b in range(3):
    x = 30 + b * 130
    D.box(x, 40, 112, 64, '', fill=SOFT, r=14)
    for j in range(5):
        D.circle(x + 18 + j * 19, 72, 8, fill='#ffb454', sw=1.5)
    D.text(x + 56, 122, f'第 {b + 1} 袋', GREY, 12)
for j in range(2):
    D.circle(440 + j * 24, 72, 8, fill='#ff7b72', sw=1.5)
D.text(452, 122, '剩下的', RED, 12)
D.raw(f'<text x="186" y="154" font-size="15" font-family="{MONO}" text-anchor="middle" fill="{INK}" font-weight="700">17 // 5 → 3</text>')
D.raw(f'<text x="452" y="154" font-size="15" font-family="{MONO}" text-anchor="middle" fill="{RED}" font-weight="700">17 % 5 → 2</text>')
D.save('03-divmod', '17 顆糖每袋裝 5 顆：可以裝滿 3 袋，這是 17 // 5；剩下 2 顆，這是 17 % 5')

# ---------------------------------------------------------------- 第 4 章
D = Dia(540, 300, 13)
D.box(200, 8, 140, 34, '讀進分數 score', fill=GREYF)
D.line([(270, 42), (270, 62)], arrow='end')
diamond(D, 270, 100, 190, 76, 'score >= 60 ？')
D.line([(175, 100), (110, 100), (110, 160)], GREEN, 2, arrow='end').text(140, 92, '是（True）', GREEN, 12)
D.line([(365, 100), (430, 100), (430, 160)], RED, 2, arrow='end').text(402, 92, '不是（False）', RED, 12)
D.box(40, 162, 140, 40, '印出「及格」', fill=MINT)
D.box(360, 162, 140, 40, '印出「再加油」', fill=PINK)
D.line([(110, 202), (110, 236), (262, 236)], arrow='end')
D.line([(430, 202), (430, 236), (278, 236)], arrow='end')
D.line([(270, 236), (270, 256)], arrow='end')
D.box(190, 258, 160, 34, '繼續做後面的事', fill=GREYF)
D.save('04-if', 'if 和 else 的流程圖：分數大於等於 60 就走左邊印出及格，不然走右邊印出再加油，兩條路最後會合')

decide('04-elif', '用一連串 if、elif 把分數分成五個等第：從最高的條件開始一個一個問，第一個答「是」的就是答案',
       [('score >= 90 ？', '是', '優'), ('score >= 80 ？', '是', '甲'), ('score >= 70 ？', '是', '乙'), ('score >= 60 ？', '是', '丙')], '以上都不是（else）：丁', w=460, qw=210)

# ---------------------------------------------------------------- 第 5 章
D = Dia(540, 270, 13)
D.box(200, 8, 140, 34, '迴圈開始之前', fill=GREYF)
D.line([(270, 42), (270, 60)], arrow='end')
diamond(D, 270, 98, 200, 76, '條件成立嗎？')
D.line([(270, 136), (270, 164)], GREEN, 2, arrow='end').text(280, 154, '成立', GREEN, 12, 'start')
D.box(180, 166, 180, 44, '做一次迴圈裡的事\n（要讓條件有機會改變）', fill=MINT, fs=12)
D.line([(180, 188), (90, 188), (90, 98), (166, 98)], GREEN, 2, arrow='end').text(84, 146, '回去\n再問一次', GREEN, 12, 'end')
D.line([(370, 98), (450, 98), (450, 226)], RED, 2, arrow='end').text(410, 90, '不成立', RED, 12)
D.box(370, 228, 160, 34, '離開迴圈，往下走', fill=PINK)
D.save('05-while', 'while 迴圈的流程圖：先問條件，成立就做一次裡面的事再回去問，不成立就離開迴圈')

D = Dia(540, 196, 13)
def nline(y, lo, hi, on, label, note):
    D.raw(f'<text x="14" y="{y - 26}" font-size="14" font-family="{MONO}" fill="{INK}" font-weight="700">{esc(label)}</text>')
    for v in range(lo, hi + 1):
        x = 40 + (v - lo) * 50
        o = v in on
        D.circle(x, y, 15, c=BLUE if o else GREY, fill=SKY if o else '#fff', sw=2 if o else 1.2)
        D.text(x, y + 5, str(v), INK if o else GREY, 14, bold=o)
    D.text(40 + (hi - lo) * 50 + 30, y + 5, note, RED, 12, 'start')
nline(58, 0, 5, [0, 1, 2, 3, 4], 'range(5)', '← 不包含 5')
nline(150, 0, 8, [2, 4, 6], 'range(2, 8, 2)', '← 不包含 8')
D.save('05-range', 'range(5) 產生 0、1、2、3、4，不包含 5；range(2, 8, 2) 從 2 開始每次加 2，產生 2、4、6，不包含 8')

# ---------------------------------------------------------------- 第 6 章
D = Dia(540, 190, 13)
D.box(20, 50, 110, 34, '寬 ＝ 4', fill=MINT).box(20, 102, 110, 34, '長 ＝ 6', fill=MINT)
D.text(75, 36, '引數（丟進去的值）', GREY, 12)
D.line([(132, 67), (196, 86)], arrow='end').line([(132, 119), (196, 100)], arrow='end')
D.box(200, 34, 170, 120, '', fill=SOFT, r=14)
D.raw(f'<text x="285" y="62" font-size="14" font-family="{MONO}" text-anchor="middle" fill="{INK}" font-weight="700">area(w, h)</text>')
D.text(285, 92, 'w 接到 4，h 接到 6', fs=12).text(285, 116, '算 w × h', fs=14, bold=True).text(285, 140, '把結果交出去', GREY, 12)
D.arrow(374, 93, 430, 93)
D.box(434, 74, 86, 38, '24', fill=SKY, fs=18, bold=True)
D.text(477, 60, '回傳值', GREY, 12)
D.text(270, 180, '函式 ＝ 一台有名字的機器：丟東西進去，它做事，吐出結果', GREY, 12)
D.save('06-machine', '函式像一台機器：把寬 4 和長 6 丟進 area 函式，它算出 4 乘 6，把 24 當作回傳值交出來')

D = Dia(540, 250, 13)
D.box(14, 14, 236, 222, '', fill=GREYF).text(132, 36, '主程式的桌面', bold=True)
code(D, 28, 66, ['price = 100', 'total = add_tax(price)', 'print(total)'], 12)
D.box(28, 136, 96, 40, 'price　100', fill=SOFT, fs=13).box(134, 136, 104, 40, 'total　105', fill=SOFT, fs=13)
D.text(132, 204, '這裡看不到 tax 和 result', RED, 12)
D.box(290, 14, 236, 222, '', fill='#fff', c=BLUE).text(408, 36, 'add_tax 的桌面（呼叫時才有）', BLUE, 13, bold=True)
code(D, 304, 66, ['def add_tax(n):', '    tax = n * 0.05', '    result = n + tax', '    return result'], 12)
D.box(304, 150, 62, 40, 'n　100', fill=SKY, fs=12).box(372, 150, 62, 40, 'tax　5', fill=SKY, fs=12).box(440, 150, 76, 40, 'result 105', fill=SKY, fs=12)
D.text(408, 216, '回傳之後，這張桌面就收掉了', GREY, 12)
D.line([(252, 100), (288, 100)], GREEN, 2.5, arrow='end').text(270, 92, '100', GREEN, 12, bold=True)
D.line([(288, 170), (252, 170)], ORANGE, 2.5, arrow='end').text(270, 162, '105', ORANGE, 12, bold=True)
D.save('06-scope', '主程式和函式各有自己的桌面：呼叫 add_tax 時把 100 傳過去，函式在自己的桌面上用 n、tax、result 算，回傳 105 之後桌面收掉')

# ---------------------------------------------------------------- 第 7 章
D = Dia(540, 150, 13)
D.raw(f'<text x="270" y="22" font-size="14" font-family="{MONO}" text-anchor="middle" fill="{INK}" font-weight="700">scores = [85, 92, 78, 60, 95]</text>')
x0 = 120
D.text(x0 - 12, 55, '從前面數', BLUE, 12, 'end').text(x0 - 12, 126, '從後面數', ORANGE, 12, 'end')
for i, v in enumerate([85, 92, 78, 60, 95]):
    D.box(x0 + i * 64, 66, 64, 40, str(v), fill=SOFT, r=3, fs=17, sw=1.5, bold=True)
    D.text(x0 + i * 64 + 32, 55, str(i), BLUE, 14, bold=True)
    D.text(x0 + i * 64 + 32, 126, str(i - 5), ORANGE, 14, bold=True)
D.text(x0 + 5 * 64 + 10, 55, '← 從 0 開始', BLUE, 12, 'start')
D.save('07-index', '清單 scores 有五格，索引從 0 開始：第一格是 0，最後一格是 4；也可以從後面數，最後一格是負 1')

D = Dia(540, 170, 13)
D.raw(f'<text x="270" y="22" font-size="14" font-family="{MONO}" text-anchor="middle" fill="{INK}" font-weight="700">days[1:4]　→　["二", "三", "四"]</text>')
x0 = 110
for i, v in enumerate(['一', '二', '三', '四', '五']):
    D.box(x0 + i * 64, 70, 64, 40, v, fill=MINT if 1 <= i < 4 else '#fff', r=3, fs=17, sw=1.5, bold=True)
for i in range(6):
    x = x0 + i * 64; cut = i in (1, 4)
    D.line([(x, 56), (x, 124)], RED if cut else GREY, 3 if cut else 1, dash=None if cut else '3 3')
    D.text(x, 48, str(i), RED if cut else GREY, 14, bold=cut)
D.text(270, 150, '把數字想成格子之間的「縫」：從第 1 條縫切到第 4 條縫，中間有 4 − 1 ＝ 3 格', GREY, 12)
D.save('07-slice', '切片 days[1:4]：把索引想成格子之間的縫，從第 1 條縫切到第 4 條縫，拿到中間三格：二、三、四')

# ---------------------------------------------------------------- 第 8 章
D = Dia(540, 214, 12)
for i, (t, when, ex, sym, c) in enumerate([('語法錯誤', '還沒開始跑就被擋下', 'print("你好"', '少了右括號', PINK), ('執行時錯誤', '跑到那一行才停下來', '10 / 0', '不能除以 0', SOFT), ('邏輯錯誤', '跑得完，但答案是錯的', 'avg = a + b / 2', '少了括號，算錯了', SKY)]):
    x = 8 + i * 178
    D.box(x, 10, 168, 194, '', fill=c)
    D.text(x + 84, 36, t, fs=16, bold=True).text(x + 84, 60, when, GREY, 12)
    D.box(x + 10, 76, 148, 36, '', fill='#fff', r=4, sw=1)
    D.raw(f'<text x="{x + 84}" y="99" font-size="12" font-family="{MONO}" text-anchor="middle" fill="{INK}">{esc(ex)}</text>')
    D.text(x + 84, 134, sym, RED, 12)
    D.text(x + 84, 166, ['Python 會告訴你\n在哪一行', 'Python 會告訴你\n在哪一行、什麼原因', 'Python 不會說話\n只能自己找'][i], fs=12, bold=(i == 2))
D.save('08-errors', '三種錯誤：語法錯誤還沒跑就被擋下，執行時錯誤跑到那一行才停，邏輯錯誤跑得完但答案錯而且 Python 不會提醒')

# ---------------------------------------------------------------- 第 9 章
A = [3, 8, 12, 17, 21, 26, 30, 37, 41, 48, 52, 59, 63, 70, 75]
D = Dia(540, 300, 12)
D.text(270, 16, '在 15 個排好的數字裡找 63', bold=True)
lo, hi, r = 0, 14, 0
while lo <= hi:
    mid = (lo + hi) // 2; y = 44 + r * 64
    h_ = {i: GREYF for i in range(15) if i < lo or i > hi}; h_[mid] = '#ffd33d'
    for i, v in enumerate(A):
        dead = i < lo or i > hi
        D.box(14 + i * 34, y, 34, 30, str(v), c=GREY if dead else INK, fill=h_.get(i, '#fff'), r=2, fs=12, sw=1 if dead else 1.5, tc=GREY if dead else INK, bold=(i == mid))
    if A[mid] == 63:
        D.text(14 + mid * 34 + 17, y + 48, f'第 {r + 1} 次：看中間的 {A[mid]}，找到了！', GREEN, 12, 'middle', True); break
    msg = f'第 {r + 1} 次：看中間的 {A[mid]}，' + ('太小 → 左半邊全部不用看' if A[mid] < 63 else '太大 → 右半邊全部不用看')
    D.text(270, y + 48, msg, RED, 12)
    if A[mid] < 63: lo = mid + 1
    else: hi = mid - 1
    r += 1
D.save('09-binary', '二分搜尋找 63：每次看中間那個數，比 63 小就丟掉左半邊，比 63 大就丟掉右半邊，15 個數字四次就找到')

# ---------------------------------------------------------------- 第 10 章
def passes(name, alt, title, rows, w=540):
    D = Dia(w, 34 + len(rows) * 46, 12)
    D.text(w / 2, 18, title, bold=True)
    for r, (vals, hi, note, bar) in enumerate(rows):
        y = 32 + r * 46
        cells(D, 20, y, vals, 44, 34, hi=hi, fs=15)
        if bar is not None:
            D.line([(20 + bar * 44, y - 4), (20 + bar * 44, y + 38)], RED, 3)
        D.text(254, y + 22, note, fs=12, anchor='start')
    return D.save(name, alt)

Y, G = '#ffd33d', MINT
passes('10-selection', '選擇排序的四輪：每一輪從還沒排好的部分找出最小的，換到最前面，紅線左邊是已經排好的',
       '選擇排序：每一輪找出最小的，換到前面',
       [([5, 2, 9, 1, 6], {}, '一開始', 0), ([1, 2, 9, 5, 6], {0: G, 3: Y}, '第 1 輪：最小是 1，和第一格的 5 交換', 1),
        ([1, 2, 9, 5, 6], {0: G, 1: G}, '第 2 輪：剩下的最小是 2，本來就在位置上', 2),
        ([1, 2, 5, 9, 6], {0: G, 1: G, 2: G, 3: Y}, '第 3 輪：剩下的最小是 5，和 9 交換', 3),
        ([1, 2, 5, 6, 9], {0: G, 1: G, 2: G, 3: G, 4: G}, '第 4 輪：剩下的最小是 6，和 9 交換。排好了', 5)])
passes('10-insertion', '插入排序的四步：像整理手上的撲克牌，每次拿下一張牌往左插到該在的位置，紅線左邊是排好的',
       '插入排序：像理牌，一次拿一張插進左邊',
       [([5, 2, 9, 1, 6], {0: G}, '一開始：左邊只有一張，當然是排好的', 1), ([2, 5, 9, 1, 6], {0: Y, 1: G}, '拿 2：比 5 小，插到 5 的左邊', 2),
        ([2, 5, 9, 1, 6], {0: G, 1: G, 2: Y}, '拿 9：比 5 大，不用動', 3),
        ([1, 2, 5, 9, 6], {0: Y, 1: G, 2: G, 3: G}, '拿 1：比誰都小，一路插到最左邊', 4),
        ([1, 2, 5, 6, 9], {0: G, 1: G, 2: G, 3: Y, 4: G}, '拿 6：插到 5 和 9 中間。排好了', 5)])

# ---------------------------------------------------------------- 第 11 章
P = XY((0, 40), (0, 160), 500, 300, xt=[0, 10, 20, 30, 40], yt=[0, 40, 80, 120, 160], xl='資料有幾筆（n）', yl='要做幾步', fs=12)
P.fn(lambda n: n * n, RED, 0, 12.6).fn(lambda n: n * math.log2(n) if n > 1 else 0, ORANGE, 1, 32.2).fn(lambda n: n, BLUE, 0, 40).fn(lambda n: math.log2(n) if n >= 1 else 0, GREEN, 1, 40)
P.lab(13.2, 120, 'n × n（選擇排序）', RED, bold=True).lab(29, 150, 'n × log n（合併排序）', ORANGE, anchor='end', bold=True)
P.lab(39.5, 47, 'n（線性搜尋）', BLUE, anchor='end', bold=True).lab(39.5, 11, 'log n（二分搜尋）', GREEN, anchor='end', bold=True)
P.save('11-growth', '四種成長方式的比較圖：n 乘 n 的曲線衝得最快，n 乘 log n 其次，n 是一條斜直線，log n 幾乎貼著地面')

# ---------------------------------------------------------------- 第 12 章
D = Dia(540, 256, 12)
D.text(140, 18, '往下：一層一層問', BLUE, 13, bold=True).text(400, 18, '往上：一層一層回答', ORANGE, 13, bold=True)
calls = ['factorial(4)', '4 × factorial(3)', '3 × factorial(2)', '2 × factorial(1)']
rets = ['24', '6', '2', '1']
for i in range(4):
    y = 34 + i * 54; x = 20 + i * 14
    D.box(x, y, 210, 36, '', fill=SKY)
    D.raw(f'<text x="{x + 105}" y="{y + 23}" font-size="13" font-family="{MONO}" text-anchor="middle" fill="{INK}">{calls[i]}</text>')
    if i < 3: D.line([(x + 105, y + 36), (x + 119, y + 54)], BLUE, 2, arrow='end')
    D.box(300 + (3 - i) * 0 + 10, y, 210, 36, ['4 × 6 ＝ 24', '3 × 2 ＝ 6', '2 × 1 ＝ 2', 'factorial(1) 直接回答 1'][i], fill=SOFT if i < 3 else MINT, fs=13, bold=True)
    if i < 3: D.line([(415, y + 54), (415, y + 38)], ORANGE, 2, arrow='end')
D.line([(276, 214), (306, 214)], GREEN, 2.5, arrow='end')
D.text(270, 248, '最底下那一層不再往下問（終止條件），答案才有辦法一層一層傳回來', GREY, 12)
D.save('12-fact', '算 factorial(4) 的過程：往下一層一層呼叫到 factorial(1)，它直接回答 1，再往上一層一層乘回來得到 24')

D = Dia(540, 300, 12)
def pegs(ox, oy, state, title, w=160):
    D.text(ox + w / 2, oy - 8, title, fs=12, bold=True)
    D.line([(ox, oy + 70), (ox + w, oy + 70)], INK, 3)
    for p in range(3):
        px = ox + 28 + p * 52
        D.line([(px, oy + 8), (px, oy + 70)], GREY, 3)
        D.text(px, oy + 86, 'ABC'[p], GREY, 12)
        for k, d in enumerate(state[p]):
            ww = 14 + d * 11
            D.box(px - ww / 2, oy + 58 - k * 13, ww, 12, '', fill=[None, '#ff7b72', '#ffd33d', '#54aeff'][d], r=3, sw=1.2)
pegs(20, 28, [[3, 2, 1], [], []], '一開始')
pegs(200, 28, [[3], [2, 1], []], '① 上面 2 片搬到 B')
pegs(380, 28, [[], [2, 1], [3]], '② 最大那片搬到 C')
pegs(200, 180, [[], [], [3, 2, 1]], '③ 那 2 片從 B 搬到 C')
D.arrow(184, 70, 198, 70).arrow(364, 70, 378, 70)
D.line([(460, 126), (460, 150), (370, 222)], INK, 2.5, arrow='end')
D.text(20, 210, '「搬 2 片」怎麼做？', BLUE, 12, 'start', True).text(20, 230, '用同樣的三步：', BLUE, 12, 'start').text(20, 250, '搬 1 片、搬大的、', BLUE, 12, 'start').text(20, 270, '再搬 1 片。', BLUE, 12, 'start')
D.save('12-hanoi', '河內塔搬 3 片的想法：先把上面 2 片搬到 B，再把最大那片搬到 C，最後把那 2 片從 B 搬到 C；搬 2 片又用同樣三步')

D = Dia(540, 346, 12)
def groups(y, gs, fill, cw=30):
    n = sum(len(g) for g in gs); gap = (540 - n * cw) / (len(gs) + 1); x = gap
    for g in gs:
        cells(D, x, y, g, cw, 28, fill=fill, fs=13); x += len(g) * cw + gap
D.text(8, 22, '切', BLUE, 13, 'start', True).text(8, 234, '合', ORANGE, 13, 'start', True)
groups(8, [[5, 2, 9, 1, 6, 3, 8, 4]], '#fff')
groups(54, [[5, 2, 9, 1], [6, 3, 8, 4]], SKY)
groups(100, [[5, 2], [9, 1], [6, 3], [8, 4]], SKY)
groups(146, [[5], [2], [9], [1], [6], [3], [8], [4]], GREYF)
D.text(270, 194, '↑ 每堆只剩一個：一個數字一定是「排好的」', GREY, 12)
D.line([(30, 204), (510, 204)], GREY, 1, dash='4 4')
groups(216, [[2, 5], [1, 9], [3, 6], [4, 8]], SOFT)
groups(262, [[1, 2, 5, 9], [3, 4, 6, 8]], SOFT)
groups(308, [[1, 2, 3, 4, 5, 6, 8, 9]], MINT)
D.save('12-merge', '合併排序：先把八個數字一路對半切到每堆只剩一個，再兩堆兩堆合併成排好的，最後合成一整排排好的')

# ---------------------------------------------------------------- 第 13 章
D = Dia(540, 214, 12)
def mini(ox, live, centre, after, title, note, col):
    D.text(ox + 48, 18, title, fs=12, bold=True)
    for r in range(3):
        for c in range(3):
            on = (r, c) in live or ((r, c) == (1, 1) and centre)
            D.box(ox + 6 + c * 28, 30 + r * 28, 28, 28, '', fill='#1f2328' if on else '#fff', r=2, sw=1, c=GREY)
    D.path(f'M{ox + 34} {58}h28v28h-28z', RED, 2.5)
    D.line([(ox + 48, 120), (ox + 48, 138)], arrow='end')
    D.box(ox + 30, 142, 36, 36, '', fill='#1f2328' if after else '#fff', r=2, sw=2, c=col)
    D.text(ox + 48, 198, note, col, 12, bold=True)
mini(20, [(0, 0)], True, False, '活的，1 個鄰居', '太孤單 → 死', RED)
mini(150, [(0, 0), (1, 2)], True, True, '活的，2 或 3 個', '剛好 → 活著', GREEN)
mini(280, [(0, 0), (0, 1), (1, 0), (2, 2)], True, False, '活的，4 個以上', '太擠 → 死', RED)
mini(410, [(0, 1), (1, 0), (2, 2)], False, True, '空的，剛好 3 個', '誕生', BLUE)
D.save('13-life', '生命遊戲的規則：活的格子有 2 或 3 個鄰居就活著，少於 2 個或多於 3 個就死；空的格子剛好有 3 個鄰居就誕生')

D = Dia(540, 150, 12)
al = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
D.text(6, 44, '明文', GREY, 12, 'start').text(6, 104, '密文', RED, 12, 'start')
for i in range(13):
    x = 44 + i * 37
    D.box(x, 26, 32, 28, al[i], fill='#fff', r=3, fs=14, sw=1.2, bold=True)
    D.box(x, 86, 32, 28, al[(i + 3) % 26], fill=PINK, r=3, fs=14, sw=1.2, bold=True)
    D.line([(x + 16, 56), (x + 16, 84)], GREY, 1.5, arrow='end')
D.text(270, 138, '位移 3：每個字母換成它後面第 3 個。X、Y、Z 會繞回 A、B、C（圖只畫了前 13 個）', GREY, 12)
D.save('13-caesar', '凱薩密碼位移 3 的對照：A 換成 D，B 換成 E，每個字母都換成後面第三個，到字母表尾巴會繞回開頭')
print('figs ok')
