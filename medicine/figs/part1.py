#!/usr/bin/env python3
"""《醫生怎麼想》的圖。用法：python3 medicine/figs/part1.py"""
import sys, pathlib, math, random
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / 'tools'))
from figlib import *

setbook('medicine')
SOFT, SKY, PINK, MINT, LILAC, GREYF = '#fff8c5', '#ddf4ff', '#ffd8d3', '#dafbe1', '#ecdcff', '#f6f8fa'

# ---------------------------------------------------------------- 第 1 章
flowv('01-process', '看診的流程：先聽病人說哪裡不舒服，再問問題、檢查身體，列出幾種可能的原因，用檢查排除或支持，下診斷並治療，之後追蹤有沒有好起來',
      ['聽：病人說哪裡不舒服（症狀）', '問：什麼時候開始？怎樣會更嚴重？', '看、聽、摸、量（徵象）', '列出幾種可能的原因', '用檢查排除一些、支持一些', '下診斷，開始治療', '追蹤：有沒有好起來？'],
      back=(6, 3, '沒有好轉\n回頭重想'), w=500, bh=38, gap=16)

D = Dia(540, 290, 13)
names = '甲乙丙丁戊己庚辛'
keep2, keep3 = '甲丙戊庚', '丙'
for row, (y, keep, lab) in enumerate([(34, names, '一開始：很多種可能'), (130, keep2, '問診之後：有些對不上，劃掉'), (226, keep3, '檢查之後：只剩一個最符合')]):
    D.text(14, y - 10, lab, GREY, 12, 'start')
    for i, ch in enumerate(names):
        x = 18 + i * 64
        on = ch in keep
        D.box(x, y, 52, 40, '原因' + ch, c=(INK if on else '#c9d1d9'), fill=([SOFT, SKY, MINT][row] if on else '#fff'), fs=12, tc=(INK if on else '#c9d1d9'))
        if not on:
            D.line([(x + 6, y + 34), (x + 46, y + 6)], '#c9d1d9', 2)
for y in (78, 174):
    D.line([(270, y + 2), (270, y + 26)], INK, 2, arrow='end')
D.text(282, 96, '問問題', BLUE, 12, 'start').text(282, 192, '做檢查', BLUE, 12, 'start')
D.text(270, 284, '診斷不是「猜中」，是把不符合的一個一個排除', INK, 12)
D.save('01-funnel', '鑑別診斷像漏斗：一開始列出八種可能的原因，問診之後劃掉四種，做檢查之後只剩下一種最符合的')

# ---------------------------------------------------------------- 第 2 章
flowh('02-levels', '身體的層次：細胞是最小的活單位，同類的細胞聚成組織，幾種組織組成器官，幾個器官合作成為系統，所有的系統組成人體',
      ['細胞\n最小的單位', '組織\n同類的細胞', '器官\n幾種組織', '系統\n幾個器官', '人體\n所有的系統'], cols=[SOFT, MINT, SKY, LILAC, PINK], fs=12, bh=58)

D = Dia(540, 300, 13)
D.box(190, 120, 160, 60, '體溫\n維持在 37°C 左右', fill=MINT, bold=True)
D.box(20, 20, 150, 46, '太熱（運動、大太陽）', fill=PINK, fs=12)
D.box(20, 234, 150, 46, '流汗\n皮膚的血管擴張', fill=SKY, fs=12)
D.box(370, 20, 150, 46, '太冷（寒流、泡冷水）', fill=SKY, fs=12)
D.box(370, 234, 150, 46, '發抖\n皮膚的血管收縮', fill=PINK, fs=12)
D.line([(95, 66), (95, 232)], RED, 2.2, arrow='end').text(102, 150, '腦發現了', RED, 12, 'start')
D.line([(172, 257), (230, 257), (230, 184)], RED, 2.2, arrow='end').text(180, 220, '熱散掉', RED, 12, 'start')
D.line([(445, 66), (445, 232)], BLUE, 2.2, arrow='end').text(438, 150, '腦發現了', BLUE, 12, 'end')
D.line([(368, 257), (310, 257), (310, 184)], BLUE, 2.2, arrow='end').text(360, 220, '熱留住、多產熱', BLUE, 12, 'end')
D.line([(190, 135), (172, 135), (172, 43)], GREY, 1.6, dash='5 4').line([(350, 135), (368, 135), (368, 43)], GREY, 1.6, dash='5 4')
D.text(270, 104, '偏離了就往回修', INK, 12)
D.save('02-feedback', '體溫的恆定：太熱時腦讓身體流汗、皮膚血管擴張把熱散掉；太冷時發抖、皮膚血管收縮把熱留住，兩邊都把體溫拉回攝氏三十七度左右')

# ---------------------------------------------------------------- 第 3 章
D = Dia(540, 330, 13)
D.box(130, 70, 120, 70, '右心房', fill=SKY)
D.box(130, 160, 120, 100, '右心室', fill=SKY)
D.box(290, 70, 120, 70, '左心房', fill=PINK)
D.box(290, 160, 120, 100, '左心室\n（壁最厚）', fill=PINK)
D.line([(190, 140), (190, 160)], BLUE, 3, arrow='end').line([(350, 140), (350, 160)], RED, 3, arrow='end')
D.text(124, 155, '瓣膜', GREY, 11, 'end').text(416, 155, '瓣膜', GREY, 11, 'start')
D.box(240, 8, 60, 30, '肺', fill=MINT, fs=13, bold=True)
D.line([(20, 105), (128, 105)], BLUE, 3, arrow='end').text(20, 92, '從全身回來', BLUE, 12, 'start').text(20, 124, '（氧用掉了）', BLUE, 11, 'start')
D.line([(250, 210), (270, 210), (270, 41)], BLUE, 3, arrow='end').text(232, 44, '打到肺', BLUE, 12, 'end').text(232, 60, '（去換氣）', BLUE, 11, 'end')
D.line([(300, 23), (350, 23), (350, 68)], RED, 3, arrow='end').text(362, 28, '從肺回來', RED, 12, 'start').text(362, 44, '（帶滿了氧）', RED, 11, 'start')
D.line([(370, 260), (370, 290), (520, 290)], RED, 3, arrow='end').text(446, 282, '打到全身', RED, 12)
D.text(270, 318, '圖的左邊是身體的右邊，就像你面對面看著一個人', GREY, 11)
D.save('03-heart', '心臟的四個腔室：從全身回來的缺氧血進右心房、右心室，被打到肺；從肺回來的帶氧血進左心房、左心室，再被打到全身')

D = Dia(540, 330, 13)
D.box(215, 20, 110, 44, '肺', fill=MINT, bold=True)
D.box(170, 262, 200, 48, '全身的器官和肌肉', fill=SOFT, bold=True)
D.box(215, 130, 55, 60, '右邊', fill=SKY, fs=12)
D.box(270, 130, 55, 60, '左邊', fill=PINK, fs=12)
D.text(270, 122, '心臟', INK, 13, bold=True)
# 左側藍：身體 → 右心 → 肺
D.line([(170, 286), (110, 286), (110, 160), (213, 160)], BLUE, 4, arrow='end')
D.line([(230, 130), (230, 100), (150, 100), (150, 42), (213, 42)], BLUE, 4, arrow='end')
# 右側紅：肺 → 左心 → 身體
D.line([(325, 42), (390, 42), (390, 100), (310, 100), (310, 128)], RED, 4, arrow='end')
D.line([(325, 160), (430, 160), (430, 286), (372, 286)], RED, 4, arrow='end')
D.text(96, 220, '缺氧的血', BLUE, 12, 'end').text(96, 238, '（顏色暗紅）', BLUE, 11, 'end')
D.text(444, 220, '帶氧的血', RED, 12, 'start').text(444, 238, '（顏色鮮紅）', RED, 11, 'start')
D.text(136, 76, '小圈：去肺換氣', GREY, 11, 'end').text(404, 76, '', GREY, 11)
D.text(444, 110, '大圈：送到全身', GREY, 11, 'start')
D.save('03-circuit', '血液循環有兩圈：小圈從心臟右邊到肺換氣再回心臟左邊，大圈從心臟左邊把帶氧的血送到全身再回到心臟右邊')

# ---------------------------------------------------------------- 第 4 章
D = Dia(540, 300, 13)
def branch(x, y, ang, ln, depth, sw):
    x2, y2 = x + ln * math.cos(ang), y + ln * math.sin(ang)
    D.line([(x, y), (x2, y2)], INK, sw)
    if depth == 0:
        D.circle(x2, y2, 5, RED, PINK, 1.5)
        return
    for da in (-0.5, 0.5):
        branch(x2, y2, ang + da, ln * 0.72, depth - 1, max(1.2, sw * 0.7))
D.line([(140, 14), (140, 70)], INK, 7)
branch(140, 70, math.pi / 2 + 0.75, 46, 3, 5)
branch(140, 70, math.pi / 2 - 0.75, 46, 3, 5)
D.text(152, 30, '氣管', INK, 12, 'start').text(64, 66, '支氣管', INK, 12).text(140, 252, '越分越細，最末端是肺泡', INK, 12)
D.text(140, 272, '（兩邊的肺一共有幾億個）', GREY, 11)
# 放大的肺泡
D.circle(410, 140, 74, INK, '#fff', 2.5)
D.text(410, 110, '肺泡', INK, 13, bold=True).text(410, 128, '裡面是空氣', GREY, 11)
D.path('M330 196Q410 268 490 196', RED, 16).path('M330 196Q410 268 490 196', '#fff', 10)
D.path('M330 196Q360 224 392 233', BLUE, 10).path('M392 233Q452 240 490 196', RED, 10)
D.text(410, 274, '微血管（貼著肺泡的外面）', INK, 12)
D.line([(396, 160), (396, 220)], GREEN, 2.5, arrow='end').text(388, 186, '氧', GREEN, 13, 'end', True)
D.line([(432, 222), (432, 162)], ORANGE, 2.5, arrow='end').text(440, 186, '二氧化碳', ORANGE, 12, 'start', True)
D.line([(204, 190), (330, 150)], GREY, 1.5, dash='4 4', arrow='end').text(268, 150, '放大', GREY, 11)
D.save('04-lungs', '肺的構造：氣管一再分支，越分越細，末端是肺泡；肺泡外面貼著微血管，氧從肺泡進入血液，二氧化碳從血液進入肺泡')

# ---------------------------------------------------------------- 第 5 章
arch('05-tract', '一口飯的旅程：口、食道、胃、小腸、大腸，每一站做的事和停留的時間；肝臟的膽汁和胰臟的消化液在小腸的開頭加入', [
    N('口　　幾十秒', SOFT, br=[('', '牙齒磨碎；唾液開始分解澱粉', GREYF)]),
    N('食道　　幾秒（約 25 公分）', SOFT, br=[('', '肌肉一節一節擠，把食物往下送', GREYF)]),
    N('胃　　2 到 4 小時', PINK, br=[('', '胃酸殺菌；攪拌成糊；開始分解蛋白質', GREYF)]),
    N('小腸　　3 到 6 小時（好幾公尺長）', MINT, br=[('加入', '肝臟做的膽汁：把油打散', SKY), ('加入', '胰臟的消化液：分解三大養分', SKY), ('', '養分在這裡被吸收進血液', GREYF)]),
    N('大腸　　十幾小時到一兩天', LILAC, br=[('', '吸回水分；腸內的細菌分解剩下的東西', GREYF)]),
    N('排出', GREYF),
], w=540, fs=12)

# ---------------------------------------------------------------- 第 6 章
D = Dia(540, 190, 13)
cx, cy = 90, 96
for a in range(0, 360, 40):
    r = math.radians(a + 10)
    if abs(math.cos(r)) > 0.9 and math.cos(r) > 0:
        continue
    x2, y2 = cx + 46 * math.cos(r), cy + 46 * math.sin(r)
    D.line([(cx + 22 * math.cos(r), cy + 22 * math.sin(r)), (x2, y2)], INK, 2.5)
    D.line([(x2, y2), (x2 + 12 * math.cos(r + 0.6), y2 + 12 * math.sin(r + 0.6))], INK, 1.8).line([(x2, y2), (x2 + 12 * math.cos(r - 0.6), y2 + 12 * math.sin(r - 0.6))], INK, 1.8)
D.circle(cx, cy, 24, INK, SOFT, 2.5).dot(cx, cy, GREY, 6)
D.line([(cx + 24, cy), (430, cy)], INK, 5)
for x in range(150, 420, 56):
    D.box(x, cy - 9, 44, 18, '', c=ORANGE, fill='#ffe8cc', r=9, sw=1.5)
for dy in (-34, 0, 34):
    D.line([(430, cy), (476, cy + dy)], INK, 2.5).circle(482, cy + dy, 6, INK, PINK, 2)
D.text(cx, 28, '樹突：接收訊號', INK, 12).text(cx, 170, '細胞本體', INK, 12)
D.text(290, 62, '軸突：把訊號送到遠處（最長的超過 1 公尺）', INK, 12)
D.text(290, 134, '外面包著一節一節的絕緣層，訊號跳著走，比較快', ORANGE, 11)
D.text(482, 28, '末梢：交給', INK, 12).text(482, 44, '下一個細胞', INK, 12)
D.line([(180, 160), (400, 160)], BLUE, 2, arrow='end').text(290, 180, '訊號只往這個方向走', BLUE, 12)
D.save('06-neuron', '神經元的構造：樹突接收訊號，細胞本體整合，長長的軸突把訊號送到遠處，末梢把訊號交給下一個細胞；訊號只往一個方向走')

D = Dia(540, 250, 13)
D.box(16, 100, 110, 50, '手指的皮膚\n碰到燙的東西', fill=PINK, fs=12)
D.box(210, 100, 120, 50, '脊髓\n（直接下指令）', fill=SOFT, fs=12, bold=True)
D.box(414, 100, 110, 50, '手臂的肌肉\n收縮，手縮回', fill=MINT, fs=12)
D.box(210, 14, 120, 44, '腦', fill=LILAC, bold=True)
D.line([(128, 125), (208, 125)], BLUE, 3, arrow='end').text(168, 116, '感覺神經', BLUE, 12)
D.line([(332, 125), (412, 125)], RED, 3, arrow='end').text(372, 116, '運動神經', RED, 12)
D.line([(270, 98), (270, 60)], GREY, 2, dash='5 4', arrow='end').text(280, 84, '同時也往上報告', GREY, 11, 'start')
D.text(270, 186, '反射：不用等腦決定，脊髓直接叫肌肉動', INK, 13, bold=True)
D.text(270, 208, '手已經縮回來了，「好燙！」的感覺才傳到腦', GREY, 12)
D.text(270, 234, '路線短，所以快：大約只要零點零幾秒', GREY, 12)
D.save('06-reflex', '反射弧：皮膚碰到燙的東西，訊號經感覺神經到脊髓，脊髓直接經運動神經叫肌肉收縮把手縮回，同時才往上報告給腦')

# ---------------------------------------------------------------- 第 7 章
D = Dia(540, 300, 13)
D.line([(150, 30), (150, 210)], '#8b949e', 16).line([(150, 210), (470, 210)], '#8b949e', 14)
D.text(120, 60, '上臂的', INK, 12, 'end').text(120, 76, '骨頭', INK, 12, 'end')
D.path('M150 46Q196 110 186 204', RED, 12)
D.text(206, 110, '二頭肌', RED, 13, 'start', True).text(206, 128, '（收縮時往上拉）', RED, 11, 'start')
D.path('M138 226L150 210L162 226z', INK, 2, SOFT).text(150, 246, '手肘', INK, 12).text(150, 262, '（支點）', GREY, 11)
D.arrow(186, 204, 186, 150, RED, 3)
D.box(448, 222, 44, 34, '重物', fill=SOFT, fs=12)
D.arrow(470, 258, 470, 290, BLUE, 3, '往下的重量', dx=-10, dy=6, fs=12, anchor='end')
D.line([(150, 276), (186, 276)], GREY, 1.5, arrow='both').text(168, 292, '約 4 公分', GREY, 11)
D.line([(150, 184), (150, 184)], GREY, 1)
D.line([(194, 232), (438, 232)], GREY, 1.5, arrow='both').text(328, 248, '手肘到手掌約 35 公分', GREY, 11)
D.text(340, 60, '肌肉接在離手肘很近的地方：', INK, 12).text(340, 78, '力氣吃虧（要出好幾倍的力），', INK, 12).text(340, 96, '但手掌可以動得又快又遠', INK, 12)
D.save('07-arm', '前臂是一支槓桿：手肘是支點，二頭肌接在離手肘大約四公分的地方往上拉，重物在三十五公分外的手掌上，所以肌肉要出好幾倍的力')

# ---------------------------------------------------------------- 第 8 章
D = Dia(540, 290, 13)
D.circle(150, 140, 110, INK, SOFT, 2.5).circle(120, 120, 26, GREY, '#e6dcb8', 1.5)
D.text(160, 186, '人體的細胞', INK, 13, bold=True).text(160, 204, '大約 20 微米', GREY, 12)
D.circle(330, 100, 38, RED, PINK, 2.5).circle(330, 100, 16, RED, '#ffc1ba', 1)
D.text(330, 158, '紅血球', RED, 13, bold=True).text(330, 174, '大約 7 微米', GREY, 12)
D.box(430, 90, 22, 11, '', c=GREEN, fill=MINT, r=5, sw=2)
D.text(441, 126, '細菌', GREEN, 13, bold=True).text(441, 142, '1 到 2 微米', GREY, 12)
D.dot(441, 214, PURPLE, 1.2)
D.line([(480, 236), (446, 217)], PURPLE, 1.5, arrow='end')
D.text(441, 254, '病毒：大約 0.1 微米', PURPLE, 13, bold=True).text(441, 270, '（在這張圖上只是一個小點）', GREY, 11)
D.line([(40, 274), (95, 274)], INK, 2).line([(40, 269), (40, 279)], INK, 2).line([(95, 269), (95, 279)], INK, 2).text(104, 278, '10 微米（1 毫米的百分之一）', INK, 11, 'start')
D.save('08-scale', '大小的比較：人體細胞大約二十微米，紅血球七微米，細菌一到二微米，病毒只有零點一微米左右，在同一張圖上只是一個小點')

arch('08-defense', '身體的三道防線：第一道是皮膚和黏膜把病菌擋在外面，第二道是白血球吞噬和發炎，第三道是專門對付這一種病菌的抗體和記憶細胞', [
    N('第一道：擋在外面', SOFT, br=[('', '皮膚、鼻毛和黏液、眼淚、胃酸', GREYF)], e='病菌闖進來了', bold=True),
    N('第二道：先擋再說（幾分鐘到幾小時）', PINK, br=[('', '白血球把入侵者吞掉；傷口紅腫熱痛（發炎）；發燒', GREYF)], e='還是擋不住', bold=True),
    N('第三道：專門對付這一種（要好幾天）', SKY, br=[('', '認出這種病菌的特徵，大量製造抗體', GREYF), ('', '留下記憶細胞：下次再來，很快就能反應', MINT)], bold=True),
], w=540, fs=12)

# ---------------------------------------------------------------- 第 9 章
P = XY((0, 70), (0, 10), 540, 280, xt=[0, 10, 20, 30, 40, 50, 60, 70], yt=[], xl='天數', yl='血液裡抗體的量', fs=12)
def ab(x):
    if x < 16:
        return 2.2 * math.exp(-((x - 16) / 7) ** 2)
    if x < 40:
        return 0.3 + 1.9 * math.exp(-((x - 16) / 7) ** 2)
    if x < 47:
        s = (x - 40) / 7
        return 0.3 + 8.7 * s * s * (3 - 2 * s)
    return 6 + 3 * math.exp(-((x - 47) / 14) ** 2)
P.fn(ab, BLUE, 0, 70, sw=3)
P.seg((0, 0), (0, 9.4), RED, 1.6, '5 4').seg((40, 0), (40, 9.4), RED, 1.6, '5 4')
P.lab(1, 9.3, '第一次遇到', RED, fs=12, bold=True).lab(41, 9.3, '第二次遇到同一種', RED, fs=12, bold=True)
P.lab(8, 4.2, '慢（要一兩週）', INK, fs=12).lab(8, 3.3, '量也少', INK, fs=12)
P.lab(50, 4.6, '快（幾天）、量多、', INK, fs=12).lab(50, 3.7, '維持得久', INK, fs=12)
P.save('09-memory', '免疫記憶：第一次遇到某種病菌時，抗體要一兩週才出現而且量少；第二次遇到同一種時，幾天內就大量出現並且維持很久')

D = Dia(540, 210, 12)
random.seed(4)
def cloud(x0, kinds):
    pts = []
    for kind in kinds:
        for _ in range(400):
            x, y = x0 + 14 + random.random() * 92, 50 + random.random() * 92
            if all((x - a) ** 2 + (y - b) ** 2 > 190 for a, b, _k in pts):
                pts.append((x, y, kind)); break
    return pts
panels = [('一群細菌', ['n'] * 20 + ['r'] * 2, '極少數碰巧耐藥'), ('用了抗生素', ['x'] * 20 + ['r'] * 2, '不耐藥的被殺死'), ('只剩耐藥的', ['r'] * 2, '沒有對手搶養分'), ('繁殖之後', ['r'] * 22, '整群都耐藥了')]
for i, (ti, kinds, sub) in enumerate(panels):
    x0 = 10 + i * 133
    D.box(x0, 40, 120, 112, '', fill='#fff')
    D.text(x0 + 60, 28, ti, INK, 13, bold=True).text(x0 + 60, 172, sub, GREY, 11)
    for x, y, k in cloud(x0, kinds):
        if k == 'n':
            D.circle(x, y, 5.5, BLUE, SKY, 1.5)
        elif k == 'r':
            D.circle(x, y, 5.5, RED, '#ff9492', 1.5)
        else:
            D.line([(x - 4, y - 4), (x + 4, y + 4)], '#c9d1d9', 1.5).line([(x - 4, y + 4), (x + 4, y - 4)], '#c9d1d9', 1.5)
    if i < 3:
        D.line([(x0 + 122, 96), (x0 + 131, 96)], INK, 2, arrow='end')
D.circle(170, 196, 5.5, BLUE, SKY, 1.5).text(182, 200, '一般的細菌', INK, 11, 'start').circle(300, 196, 5.5, RED, '#ff9492', 1.5).text(312, 200, '耐藥的細菌', INK, 11, 'start')
D.save('09-resist', '抗藥性怎麼來的：一群細菌裡有極少數碰巧耐藥，用了抗生素後不耐藥的被殺死，剩下耐藥的沒有對手，繁殖之後整群都耐藥')

# ---------------------------------------------------------------- 第 10 章
P = XY((-3.6, 3.6), (0, 0.46), 540, 260, xt=[], yt=[], xl='檢查的數值（低 → 高）', yl='人數', fs=12, yaxis=False)
g = lambda x: math.exp(-x * x / 2) / math.sqrt(2 * math.pi)
P.fill(g, -1.96, 1.96, MINT).fill(g, -3.6, -1.96, PINK).fill(g, 1.96, 3.6, PINK).fn(g, INK, sw=2.5)
P.seg((-1.96, 0), (-1.96, 0.3), GREEN, 1.8, '5 4').seg((1.96, 0), (1.96, 0.3), GREEN, 1.8, '5 4')
P.lab(0, 0.19, '中間的 95%', GREEN, 'middle', fs=13, bold=True).lab(0, 0.14, '＝「參考範圍」', GREEN, 'middle', fs=12)
P.lab(-2.1, 0.34, '下限', GREEN, 'middle', fs=12).lab(2.1, 0.34, '上限', GREEN, 'middle', fs=12)
P.lab(-3.5, 0.1, '最低的 2.5%', RED, fs=12).lab(3.5, 0.1, '最高的 2.5%', RED, 'end', fs=12)
P.lab(0, 0.42, '一大群健康的人量出來的結果', INK, 'middle', fs=12)
P.save('10-range', '參考範圍的由來：一大群健康的人量同一個數值，結果呈中間多兩邊少的分布，取中間百分之九十五當作參考範圍，所以有百分之五的健康人會落在範圍外')

D = Dia(540, 300, 12)
D.box(200, 12, 140, 40, '1000 個人來檢查', fill=SOFT, bold=True, fs=13)
D.box(60, 96, 150, 44, '真的有病：10 人', fill=PINK, fs=13)
D.box(330, 96, 150, 44, '沒有病：990 人', fill=MINT, fs=13)
D.line([(240, 52), (150, 94)], INK, 2, arrow='end').line([(300, 52), (400, 94)], INK, 2, arrow='end')
D.text(176, 70, '100 人裡 1 人有', GREY, 11, 'end')
D.box(14, 196, 110, 50, '驗出陽性\n9 人', fill=PINK, c=RED, fs=12, bold=True)
D.box(140, 196, 110, 50, '漏掉（陰性）\n1 人', fill=GREYF, fs=12)
D.box(290, 196, 110, 50, '誤報陽性\n99 人', fill=PINK, c=RED, fs=12, bold=True)
D.box(416, 196, 110, 50, '正確陰性\n891 人', fill=GREYF, fs=12)
D.line([(110, 140), (72, 194)], INK, 2, arrow='end').line([(160, 140), (192, 194)], INK, 2, arrow='end')
D.line([(380, 140), (348, 194)], INK, 2, arrow='end').line([(430, 140), (468, 194)], INK, 2, arrow='end')
D.text(70, 172, '抓到 90%', GREY, 11, 'end').text(350, 172, '誤報 10%', GREY, 11, 'end')
D.path('M69 250Q69 272 200 272Q345 272 345 250', RED, 2)
D.text(270, 292, '驗出陽性的共 9 + 99 = 108 人，其中真的有病的只有 9 人（大約 8%）', RED, 12, bold=True)
D.save('10-screen', '一千人做檢查的結果：十個真的有病的人裡驗出九個陽性，九百九十個沒病的人裡有九十九個被誤報陽性，所以陽性的一百零八人中只有九人真的有病')

# ---------------------------------------------------------------- 第 11 章
D = Dia(540, 320, 13)
D.box(170, 10, 200, 40, '一群願意參加的病人', fill=SOFT, bold=True)
D.box(170, 76, 200, 40, '用抽籤決定誰在哪一組', fill=LILAC)
D.line([(270, 50), (270, 74)], INK, 2, arrow='end')
D.box(40, 150, 190, 54, '甲組：吃新藥', fill=SKY, bold=True)
D.box(310, 150, 190, 54, '乙組：吃安慰劑\n（外觀一樣，沒有藥效）', fill=GREYF, fs=12)
D.line([(230, 116), (140, 148)], INK, 2, arrow='end').line([(310, 116), (400, 148)], INK, 2, arrow='end')
D.box(110, 232, 320, 34, '病人和醫生都不知道誰吃的是哪一種（雙盲）', fill='#fff', c=ORANGE, fs=12)
D.line([(135, 204), (135, 230)], GREY, 1.5).line([(405, 204), (405, 230)], GREY, 1.5)
D.box(150, 280, 240, 34, '過一段時間，比較兩組好轉的比例', fill=MINT, bold=True, fs=12)
D.line([(270, 266), (270, 278)], INK, 2, arrow='end')
D.text(14, 100, '抽籤讓兩組', GREY, 11, 'start').text(14, 116, '各方面都差不多', GREY, 11, 'start')
D.save('11-rct', '隨機對照試驗：把病人用抽籤分成兩組，一組吃新藥、一組吃外觀相同的安慰劑，病人和醫生都不知道誰是哪一組，最後比較兩組好轉的比例')

# ---------------------------------------------------------------- 第 12 章
D = Dia(540, 330, 12)
random.seed(11)
for i in range(6):
    D.line([(30 + i * 96, 20), (30 + i * 96, 300)], '#d0d7de', 7)
for j in range(5):
    D.line([(30, 20 + j * 70), (510, 20 + j * 70)], '#d0d7de', 7)
pumps = [('甲', 126, 90), ('乙', 318, 160), ('丙', 414, 300), ('丁', 30, 230), ('戊', 510, 90)]
def pt_on_street():
    if random.random() < 0.5:
        return 30 + random.randrange(6) * 96 + random.uniform(-9, 9), random.uniform(24, 296)
    return random.uniform(34, 506), 20 + random.randrange(5) * 70 + random.uniform(-9, 9)
n = 0
while n < 64:
    x, y = pt_on_street()
    d = math.hypot(x - 318, y - 160)
    if random.random() < math.exp(-(d / 62) ** 2) * 1.0 + 0.006:
        D.dot(x, y, INK, 3.2); n += 1
for nm, x, y in pumps:
    D.box(x - 12, y - 12, 24, 24, nm, c=BLUE, fill=SKY, fs=12, r=4, bold=True)
D.dot(60, 322, INK, 3.2).text(70, 326, '一個點是一位病人的住處', INK, 11, 'start').box(250, 314, 14, 14, '', c=BLUE, fill=SKY, r=3).text(270, 326, '公用的抽水井', INK, 11, 'start')
D.text(430, 326, '（示意圖，不是真實的地圖）', GREY, 10)
D.save('12-map', '把病人的住處畫在地圖上的示意圖：黑點集中在乙號抽水井的周圍，離其他的井越遠的地方病人越少，線索指向乙號井的水')

P = XY((0, 100), (0, 100), 540, 270, xt=[], yt=[], xl='時間', yl='每天新增的病人', fs=12)
a = lambda x: 92 * math.exp(-((x - 30) / 11) ** 2)
b = lambda x: 36 * math.exp(-((x - 52) / 24) ** 2)
P.fill(a, 0, 100, PINK, op=0.7).fill(b, 0, 100, SKY, op=0.8).fn(a, RED, sw=2.5).fn(b, BLUE, sw=2.5)
P.seg((0, 44), (100, 44), INK, 1.8, '7 5').lab(99, 47, '醫院照顧得來的人數', INK, 'end', fs=12)
P.lab(42, 86, '什麼都不做：又快又高', RED, fs=12, bold=True).lab(42, 78, '超過的部分，醫院收不下', RED, fs=11)
P.lab(76, 32, '大家洗手、戴口罩、', BLUE, fs=12, bold=True).lab(76, 25, '生病在家休息：', BLUE, fs=12, bold=True).lab(76, 18, '比較慢、比較低', BLUE, fs=12, bold=True)
P.save('12-curve', '流行曲線：什麼都不做時病人在短時間內暴增，超過醫院照顧得來的人數；大家一起減少傳染時，高峰比較晚、比較低，留在醫院的能力以內')

# ---------------------------------------------------------------- 第 13 章
flowv('13-method', '研究的步驟：提出一個可以量的問題，先猜答案，設計公平的比較，動手量並記錄，整理數字，寫下結論和限制，再提出下一個問題',
      ['提出一個「量得出來」的問題', '先猜：我認為會怎樣？為什麼？', '設計：比什麼？其他條件怎麼保持一樣？', '動手量，當場記下來', '整理數字：平均、畫圖', '結論：數字支持我的猜測嗎？有什麼限制？'],
      back=(5, 0, '新的問題'), w=520, bh=38, gap=16)
print('figs ok')
