#!/usr/bin/env python3
"""《經濟》的圖。用法：python3 economics/figs/part1.py [--apply]"""
import sys, pathlib, math
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / 'tools'))
from figlib import *

SOFT, SKY, PINK, MINT = '#fff8c5', '#ddf4ff', '#ffd8d3', '#dafbe1'

ch = Chapter('economics', '00-前言')
D = Dia(560, 330, 12)
def b(x, y, s, fill=SOFT, w=150):
    D.box(x, y, w, 38, s, fill=fill)
def ar(x1, y1, x2, y2):
    D.line([(x1, y1), (x2, y2)], INK, 1.8, arrow='end')
b(20, 10, '1 稀少與選擇\n為什麼要選', MINT); b(205, 10, '2 需求\n買的人怎麼想', SKY); b(390, 10, '3 供給\n賣的人怎麼想', SKY)
ar(170, 29, 203, 29); D.line([(280, 48), (280, 62), (465, 62), (465, 48)], INK, 1.8).line([(372, 62), (372, 62)], INK, 1.8); ar(372, 62, 372, 76 + 0); D.text(476, 70, '兩邊合起來', GREY, 11, 'start')
b(297, 78, '4 市場價格', PINK); ar(295, 97, 172, 97); b(20, 78, '5 彈性', PINK)
ar(372, 116, 372, 140); b(297, 142, '6 成本'); ar(295, 161, 172, 161); b(20, 142, '7 競爭與市場結構')
ar(372, 180, 372, 204); b(390, 206, '8 貨幣', SKY); ar(388, 225, 357, 225); b(205, 206, '9 通膨', SKY); ar(203, 225, 172, 225); b(20, 206, '10 GDP', SKY)
D.line([(465, 244), (465, 258)], INK, 1.8); ar(465, 258, 465, 272 - 2); b(390, 272, '11 政府與稅', MINT); ar(388, 291, 357, 291); b(205, 272, '12 貿易與匯率', MINT); ar(203, 291, 172, 291); b(20, 272, '13 理財 → 14 專題', MINT)
ch.rep(1, D.save('00-map', '各章的關係：第 1 章稀少與選擇是起點，分出第 2 章需求和第 3 章供給，兩邊合起來是第 4 章市場價格，再到第 5 章彈性；接著第 6 章成本、第 7 章競爭與市場結構；然後是第 8 章貨幣、第 9 章通膨、第 10 章 GDP；最後是第 11 章政府與稅、第 12 章貿易與匯率、第 13 章理財和第 14 章專題'))
ch.save()

def market(xr, yr, xt, yt, xl='數量（杯）', yl='價格（元）', w=440, h=280):
    return XY(xr, yr, w, h, xt=xt, yt=yt, xl=xl, yl=yl, fs=12)

ch = Chapter('economics', '02-需求')
P1, Q1, Q2 = [70, 60, 50, 40, 30], [3, 9, 15, 22, 29], [7, 14, 21, 29, 36]
P = market((0, 34), (20, 76), [5, 10, 15, 20, 25, 30], P1, '數量（杯／週）', '價格（元／杯）')
P.curve(list(zip(Q1, P1)), BLUE)
for q, p in zip(Q1, P1):
    P.pt(q, p, f'{q} 杯', BLUE, bold=False)
P.lab(24, 62, '價格越低，想買的越多', GREY, fs=12)
ch.rep(1, P.save('02-demand', '市場需求曲線：價格 70 元時只有 3 杯，60 元 9 杯，50 元 15 杯，40 元 22 杯，30 元 29 杯。點連起來是一條從左上往右下的線'))
P = market((0, 40), (20, 76), [5, 10, 15, 20, 25, 30, 35], P1, '數量（杯／週）', '價格（元／杯）')
P.curve(list(zip(Q1, P1)), BLUE).curve(list(zip(Q2, P1)), RED)
for q, q2, p in zip(Q1, Q2, P1):
    P.pt(q, p, '', BLUE).pt(q2, p, '', RED, hollow=True, r=5).seg((q + 1, p), (q2 - 1.2, p), GREY, 1.2, arrow='end')
P.lab(1, 26, '原本的需求', BLUE, fs=12, bold=True).lab(26, 68, '天氣變熱後（整條往右搬）', RED, 'middle', fs=12, bold=True)
ch.rep(2, P.save('02-shift', '需求曲線往右移：天氣變熱之後，每一個價格下想買的杯數都變多，整條線往右搬') )
ch.save()

ch = Chapter('economics', '03-供給')
SP, S1, S2 = [10, 20, 30, 40, 50], [0, 20, 30, 40, 50], [0, 0, 20, 30, 40]
P = market((0, 56), (0, 56), [10, 20, 30, 40, 50], SP, yl='價格（元／杯）')
P.curve(list(zip(S1, SP)), GREEN)
for q, p in zip(S1, SP):
    P.pt(q, p, f'{q} 杯', GREEN, dx=8, dy=14, bold=False)
P.lab(4, 46, '價格越高，願意賣的越多', GREY, fs=12)
ch.rep(1, P.save('03-supply', '供給曲線：價格 10 元時 0 杯，20 元 20 杯，30 元 30 杯，40 元 40 杯，50 元 50 杯。點連起來是一條從左下往右上的線'))
P = market((0, 56), (0, 56), [10, 20, 30, 40, 50], SP, yl='價格（元／杯）')
P.curve(list(zip(S1, SP)), GREEN).curve(list(zip(S2, SP)), RED)
for q, q2, p in zip(S1, S2, SP):
    P.pt(q, p, '', GREEN).pt(q2, p, '', RED, hollow=True, r=5)
    if q != q2:
        P.seg((q - 1.5, p), (q2 + 1.8, p), GREY, 1.2, arrow='end')
P.lab(38, 28, '原本的供給', GREEN, fs=12, bold=True).lab(2, 48, '檸檬漲價後（整條往左搬）', RED, fs=12, bold=True)
ch.rep(2, P.save('03-shift', '供給曲線往左移：檸檬漲價之後，每一個價格下願意賣的杯數都變少，整條線往左搬。10 元時兩條線都是 0 杯'))
ch.save()

ch = Chapter('economics', '04-市場價格怎麼決定')
P = market((0, 112), (5, 34), [20, 40, 60, 80, 100], [10, 15, 20, 25, 30])
P.seg((20, 30), (100, 10), BLUE, 2.8).seg((20, 10), (100, 30), GREEN, 2.8).seg((0, 20), (60, 20), GREY, 1.3, '5 4').seg((60, 5), (60, 20), GREY, 1.3, '5 4')
P.pt(60, 20, '均衡：20 元、60 杯', RED, dx=14, dy=5, r=6).lab(22, 31.2, '需求 D', BLUE, bold=True).lab(92, 31.2, '供給 S', GREEN, bold=True)
ch.rep(1, P.save('04-equilibrium', '供需圖：需求線從左上往右下，供給線從左下往右上，兩條線交叉在價格 20 元、數量 60 杯的地方，這一點叫均衡') + '\n\n' + LAB('market'))
ch.sub('### 從超市貨架讀市場', LAB('shift') + '\n\n### 從超市貨架讀市場')
ch.save()

ch = Chapter('economics', '05-彈性')
out = []
for nm, lab, q1, q2, note, alt in (('elastic', '有彈性（線比較平）', 20, 80, '價格動一點，數量動很多', '有彈性的需求線比較平：價格降一點點，數量就增加很多'), ('inelastic', '無彈性（線比較陡）', 44, 56, '價格動很多，數量動一點', '無彈性的需求線比較陡：價格降很多，數量只增加一點點')):
    P = XY((0, 100), (0, 100), 250, 230, xt=[], yt=[], xl='數量', yl='價格', fs=12, left=30, right=24, top=40)
    P.seg((q1, 85), (q2, 20), BLUE, 3).text(125, 14, lab, fs=13, bold=True).text(140, 56, note, GREY, 11)
    out.append(P.save('05-' + nm, alt))
ch.rep(2, '\n'.join(out))
ch.sub('### 供給也有彈性', LAB('elastic') + '\n\n### 供給也有彈性')
ch.save()

ch = Chapter('economics', '06-生產與成本')
qs = [10, 25, 50, 100, 200, 400]
P = XY((0, 420), (0, 125), 460, 280, xt=[10, 50, 100, 200, 400], yt=[15, 35, 55, 115], xl='杯數', yl='平均成本（元／杯）', fs=12)
P.seg((0, 15), (415, 15), GREEN, 1.6, '6 4').fn(lambda q: 1000 / q + 15, BLUE, 8.5, 415)
for q in qs:
    P.pt(q, 1000 / q + 15, f'{1000/q+15:g}', BLUE, dx=8, dy=-6, bold=False)
P.lab(250, 24, '每杯的變動成本 15 元', GREEN, fs=12).lab(120, 80, '賣越多，1,000 元固定成本', GREY, fs=12).lab(120, 68, '被越多杯分攤', GREY, fs=12)
ch.rep(2, P.save('06-avgcost', '平均成本曲線：只賣 10 杯時每杯平均 115 元，25 杯 55 元，50 杯 35 元，100 杯 25 元，200 杯 20 元，400 杯 17.5 元。曲線越來越平，最後貼近每杯的變動成本 15 元'))
P = XY((0, 160), (-1300, 2300), 460, 280, xt=[25, 50, 75, 100, 150], yt=[-1000, -500, 500, 1000, 2000], xl='杯數', yl='利潤（元）', fs=12)
P.fill(lambda q: 20 * q - 1000, 0, 50, PINK).fill(lambda q: 20 * q - 1000, 50, 155, MINT).seg((0, -1000), (155, 2100), BLUE, 2.8)
for q in (0, 25, 50, 75, 100, 150):
    P.pt(q, 20 * q - 1000, '', BLUE)
P.pt(50, 0, '損益兩平：50 杯', RED, dx=-8, dy=-12, anchor='end', r=6).lab(10, -300, '虧', RED, bold=True).lab(110, 500, '賺', GREEN, bold=True)
ch.rep(4, P.save('06-breakeven', '利潤對杯數的圖：0 杯時虧 1000 元，每多賣一杯多 20 元，賣到 50 杯剛好是 0，這一點叫損益兩平；之後才開始賺，100 杯賺 1000 元，150 杯賺 2000 元') + '\n\n' + LAB('breakeven'))
ch.save()

ch = Chapter('economics', '08-貨幣與銀行')
D = Dia(500, 110, 13)
D.box(20, 30, 120, 50, '你\n（存款人）', fill=SKY).box(190, 30, 120, 50, '銀行', fill=SOFT, bold=True).box(360, 30, 120, 50, '借款人', fill=MINT)
D.arrow(142, 46, 188, 46, BLUE, 2.5).arrow(188, 66, 142, 66, RED, 2.5).arrow(312, 46, 358, 46, BLUE, 2.5).arrow(358, 66, 312, 66, RED, 2.5)
D.text(165, 22, '存 100 萬', BLUE, 12).text(165, 98, '拿 1.5% 利息', RED, 12).text(335, 22, '借 100 萬', BLUE, 12).text(335, 98, '付 3% 利息', RED, 12)
ch.rep(1, D.save('08-bank', '銀行的角色：存款人把 100 萬存進銀行，拿 1.5% 的利息；銀行把這 100 萬借給借款人，收 3% 的利息。中間的差額就是銀行的收入'))
P = XY((0, 31), (0, 19000), 460, 290, xt=[0, 5, 10, 15, 20, 25, 30], yt=[1000, 6000, 10000, 14000, 18000], xl='年數', yl='金額（元）', fs=12, left=58)
for r, c in ((0.10, RED), (0.05, BLUE), (0.01, GREEN)):
    P.fn(lambda t, r=r: 1000 * (1 + r) ** t, c, 0, 30)
    P.pt(30, 1000 * (1 + r) ** 30, f'{int(r*100)}%：{round(1000*(1+r)**30):,}', c, dx=-8, dy=-8 if r > 0.02 else -10, anchor='end')
ch.rep(2, P.save('08-compound', '1000 元放 30 年的複利曲線：年利率 1% 幾乎是平的，最後約 1348 元；5% 慢慢往上彎，最後約 4322 元；10% 後段越來越陡，最後約 17449 元') + '\n\n' + LAB('compound'))
ch.save()

ch = Chapter('economics', '09-物價與通貨膨脹')
D = Dia(540, 260, 12)
for x, col, t, act, a, b_, res in ((20, PINK, '物價漲太快', '央行「升息」（提高利率）', '借錢變貴 → 大家少借少花', '存錢變划算 → 大家多存', '需求減少 → 物價降溫（煞車）'), (285, SKY, '景氣太冷、物價不漲', '央行「降息」（降低利率）', '借錢變便宜 → 大家多借多花', '存錢沒賺頭 → 大家拿出來用', '需求增加 → 景氣回溫（油門）')):
    D.box(x, 10, 235, 34, t, fill=col, bold=True).arrow(x + 117, 44, x + 117, 62, INK, 2).box(x, 64, 235, 34, act, fill=SOFT, bold=True).arrow(x + 117, 98, x + 117, 116, INK, 2)
    D.box(x, 118, 235, 70, a + '\n' + b_, fill='#fff').arrow(x + 117, 188, x + 117, 206, INK, 2).box(x, 208, 235, 38, res, fill=MINT, bold=True)
ch.rep(1, D.save('09-rate', '央行的兩個方向。物價漲太快時升息：借錢變貴、存錢變划算，需求減少，物價降溫，像踩煞車。景氣太冷時降息：借錢變便宜、存錢沒賺頭，需求增加，景氣回溫，像踩油門'))
ch.sub('### 名目 vs 實質：你加薪了嗎？', LAB('inflation') + '\n\n### 名目 vs 實質：你加薪了嗎？')
ch.save()

ch = Chapter('economics', '10-GDP與景氣')
P = XY((0, 10), (0, 10), 500, 270, xt=[], yt=[], xl='時間', yl='實質 GDP', fs=12, grid=False)
tr = lambda t: 2 + 0.55 * t
cy = lambda t: tr(t) + 1.5 * math.sin((t - 0.6) * 2 * math.pi / 4.4)
P.fn(tr, GREY, 0.2, 9.8, dash='7 4', sw=1.8).fn(cy, BLUE, 0.2, 9.8, sw=3)
for t, s, dy in ((1.7, '高峰', -12), (3.9, '谷底', 22), (6.1, '高峰', -12), (8.3, '谷底', 22)):
    P.pt(t, cy(t), s, RED, dx=0, dy=dy, anchor='middle')
P.lab(0.5, 1.4, '擴張', GREEN, bold=True).lab(2.9, 5.2, '衰退', ORANGE, bold=True).lab(5.15, 3.9, '擴張', GREEN, bold=True).lab(7.4, 7.7, '衰退', ORANGE, bold=True).lab(5.9, 2.6, '虛線：長期趨勢（慢慢往上）', GREY, fs=12)
ch.rep(2, P.save('10-cycle', '景氣循環：實質 GDP 沿著一條慢慢往上的長期趨勢線上下起伏。從谷底往上叫擴張，到了高峰之後往下叫衰退，再到下一個谷底，一輪一輪重複'))
ch.save()

ch = Chapter('economics', '11-政府與稅')
P = XY((0, 180), (0, 24), 460, 250, xt=[50, 120], yt=[5, 12, 20], xl='課稅所得（萬元）', yl='稅率', fs=12, yf=lambda v: f'{v:g}%')
P.bar(0, 50, 5, MINT, GREEN).bar(50, 120, 12, SOFT, ORANGE).bar(120, 175, 20, PINK, RED)
P.lab(25, 6.2, '5%', GREEN, 'middle', bold=True).lab(85, 13.2, '12%', ORANGE, 'middle', bold=True).lab(147, 21.2, '20%', RED, 'middle', bold=True).lab(4, 22, '只有「超過的部分」才用比較高的稅率', GREY, fs=12)
ch.rep(1, P.save('11-brackets', '累進稅率的階梯：課稅所得 50 萬以下的部分稅率 5%，50 萬到 120 萬的部分 12%，超過 120 萬的部分 20%') + '\n\n' + LAB('tax'))
ch.save()

ch = Chapter('economics', '13-個人理財入門')
D = Dia(520, 250, 13)
D.arrow(20, 40, 108, 40, INK, 2.5, '收入')
for i, (nm, note, col) in enumerate((('支出', '花掉了（吃的、玩的、必要的）', PINK), ('儲蓄', '存在撲滿或銀行，幾乎不會變少', SKY), ('投資', '可能變多，也可能變少', MINT))):
    y = 16 + i * 84
    D.box(110, y, 120, 48, nm, fill=col, fs=16, bold=True).arrow(232, y + 24, 270, y + 24, INK, 2).text(278, y + 29, note, anchor='start')
    if i < 2:
        D.arrow(170, y + 48, 170, y + 82, INK, 2).text(180, y + 70, ['剩下的', '存夠安全墊之後，多出來的一部分'][i], GREY, 12, 'start')
ch.rep(1, D.save('13-buckets', '錢流過的桶子：收入先進支出，花掉吃的、玩的和必要的；剩下的進儲蓄，存在撲滿或銀行；存夠安全墊之後，多出來的一部分才拿去投資，可能變多也可能變少'))
ch.save()
