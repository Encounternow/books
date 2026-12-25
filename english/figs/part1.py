#!/usr/bin/env python3
"""《英文》的圖。用法：python3 english/figs/part1.py [--apply]"""
import sys, pathlib, math
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / 'tools'))
from figlib import *

SOFT, SKY, PINK, MINT = '#fff8c5', '#ddf4ff', '#ffd8d3', '#dafbe1'
B = 'english'

ch = Chapter(B, '01-怎麼學英文')
D = Dia(460, 190, 14)
D.text(190, 22, '輸入（東西進來）', BLUE, bold=True).text(370, 22, '輸出（東西出去）', RED, bold=True).text(60, 76, '聲音', GREY).text(60, 146, '文字', GREY)
for i, (a, b) in enumerate((('聽 listening', '說 speaking'), ('讀 reading', '寫 writing'))):
    y = 40 + i * 70
    D.box(110, y, 160, 56, a, fill=SKY, fs=16, bold=True).box(300, y, 140, 56, b, fill=PINK, fs=16, bold=True).arrow(272, y + 28, 298, y + 28, INK, 2.5)
ch.rep(1, D.save('01-four', '學語言的四件事：聽和讀是輸入，東西進來；說和寫是輸出，東西出去。聽和說是聲音，讀和寫是文字。先有輸入，才有輸出'))
D = Dia(520, 130, 14)
D.text(260, 20, '每天 20 分鐘', bold=True)
for x, w, a, b, col in ((20, 120, '5 分鐘　複習', 'Anki 單字', SOFT), (140, 240, '10 分鐘　輸入', '聽或讀', SKY), (380, 120, '5 分鐘　輸出', '說或寫', PINK)):
    D.box(x, 34, w, 70, r=0, fill=col).text(x + w / 2, 64, a, bold=True).text(x + w / 2, 88, '（' + b + '）', GREY, 12)
ch.rep(2, D.save('01-twenty', '每天 20 分鐘的三段式：前 5 分鐘用 Anki 複習單字，中間 10 分鐘聽或讀當輸入，最後 5 分鐘說或寫當輸出') )
ch.save()

ch = Chapter(B, '03-單字怎麼記')
D = Dia(460, 170, 14)
for x, w, a, b, c, col in ((40, 90, 'un', '字首', '不', PINK), (150, 140, 'help', '字根', '幫助', SOFT), (310, 110, 'ful', '字尾', '充滿……的', SKY)):
    D.box(x, 16, w, 52, a, fill=col, fs=24, bold=True).text(x + w / 2, 90, b, GREY, 12).text(x + w / 2, 110, c, bold=True)
D.text(140, 48, '＋', fs=18).text(300, 48, '＋', fs=18).line([(40, 124), (420, 124)], INK, 1.5).text(230, 152, 'unhelpful ＝ 沒有幫助的', fs=17, bold=True)
ch.rep(1, D.save('03-parts', '把 unhelpful 拆成三塊：字首 un 是不，字根 help 是幫助，字尾 ful 是充滿什麼的，合起來就是沒有幫助的'))
DAYS, KEEP = [0, 1, 2, 3, 7, 14, 30], [100, 60, 45, 38, 28, 22, 20]
P = XY((0, 6.4), (0, 108), 460, 260, xt=list(range(7)), yt=[0, 20, 40, 60, 80, 100], xl='幾天後', yl='記得的比例', fs=12, xf=lambda v: str(DAYS[int(v)]), yf=lambda v: f'{v:g}%')
P.curve([(i, k) for i, k in enumerate(KEEP)], RED, 2.8)
for i, k in enumerate(KEEP):
    P.pt(i, k, '', RED)
P.lab(1.3, 78, '第一天掉得最快', GREY, fs=12).lab(3.6, 36, '後面慢慢變平', GREY, fs=12)
ch.rep(2, P.save('03-forget', '遺忘曲線：剛學完記得 100%，一天後掉到 60% 左右，三天後不到四成，一週後剩不到三成，之後慢慢變平，一個月後大約剩兩成'))
P = XY((0, 31), (0, 112), 500, 250, xt=[0, 1, 3, 7, 14, 30], yt=[60, 100], xl='第幾天', yl='記得程度', fs=12, yf=lambda v: f'{v:g}%')
rev = [0, 1, 3, 7, 14, 30]
for a, b in zip(rev, rev[1:]):
    tau = (b - a) / 0.51
    P.fn(lambda t, a=a, tau=tau: 100 * math.exp(-(t - a) / tau), RED, a, b, sw=2.5).seg((b, 100 * math.exp(-0.51)), (b, 100), GREEN, 2, '4 3')
for t in rev:
    P.pt(t, 100, '', GREEN, r=5)
P.seg((0, 60), (31, 60), GREY, 1.2, '3 4').lab(15.5, 104, '每個綠點複習一次，拉回 100%', GREEN, fs=12).lab(15, 40, '每次複習後，忘記的速度都變慢，間隔可以拉長', GREY, 'middle', fs=12)
ch.rep(3, P.save('03-spaced', '間隔複習：在第 1、3、7、14、30 天各複習一次。每次複習都把記憶拉回 100%，而且之後掉下來的速度越來越慢，所以兩次複習的間隔可以越拉越長') + '\n\n' + LAB('forgetting'))
D = Dia(460, 250, 14)
D.box(20, 10, 420, 80, r=10, fill='#fffdf5').text(36, 32, '正面', GREY, 12, 'start').text(230, 54, 'Can I ______ your pen?', fs=18, bold=True).text(230, 78, '（借）', GREY)
D.box(20, 100, 420, 140, r=10, fill=SKY).text(36, 122, '背面', GREY, 12, 'start').text(230, 142, 'borrow', RED, 20, bold=True).text(230, 168, 'Can I borrow your pen?', fs=15).text(230, 190, '我可以借你的筆嗎？', GREY, 13).text(230, 212, '借「進來」；借出去是 lend', fs=12).text(230, 230, '搭配：borrow money / borrow from', fs=12)
ch.rep(4, D.save('03-card', '一張好的單字卡。正面是挖空的句子 Can I 空格 your pen，加中文提示「借」。背面是答案 borrow、完整句子、中文翻譯、用法提醒（借進來是 borrow，借出去是 lend）和常見搭配'))
ch.save()

def chunks(D, y, parts, x0=20, gap=10, fs=17):
    x = x0
    for txt, lab, col in parts:
        w = len(txt) * fs * 0.56 + 22
        D.box(x, y, w, 40, txt, fill=col, fs=fs, bold=True)
        if lab:
            D.text(x + w / 2, y + 60, lab, GREY, 12)
        x += w + gap
    return x

ch = Chapter(B, '04-句子的骨架')
ch.sub('用 ASCII 畫出來：', '畫出來是這樣：')
D = Dia(560, 120, 14)
chunks(D, 14, [('My little brother', '主詞（骨頭）', SKY), ('eats', '動詞（骨頭）', PINK), ('two eggs', '受詞（肉）', SOFT), ('every morning.', '時間（肉）', MINT)])
D.text(280, 108, '骨頭不能少；肉可以加、可以拿掉', GREY, 12)
ch.rep(1, D.save('04-bones', '句子 My little brother eats two eggs every morning 拆成四塊：My little brother 是主詞，eats 是動詞，這兩塊是骨頭；two eggs 是受詞，every morning 是時間，這兩塊是肉'))
D = Dia(560, 240, 13)
D.text(20, 34, '中文', GREY, 13, 'start').text(20, 126, '英文', GREY, 13, 'start')
x = 70
for t, l, c in (('我', 'S', SKY), ('昨天', '時間', MINT), ('在學校', '地點', MINT), ('看到', 'V', PINK), ('他', 'O', SOFT)):
    w = len(t) * 20 + 26
    D.box(x, 10, w, 38, t, fill=c, fs=16, bold=True).text(x + w / 2, 66, l, GREY, 12); x += w + 10
x = 70
for t, l, c in (('I', 'S', SKY), ('saw', 'V', PINK), ('him', 'O', SOFT), ('at school', '地點', MINT), ('yesterday.', '時間', MINT)):
    w = len(t) * 10 + 28
    D.box(x, 102, w, 38, t, fill=c, fs=16, bold=True).text(x + w / 2, 158, l, GREY, 12); x += w + 10
D.line([(70, 172), (226, 172)], BLUE, 2).text(148, 190, '骨架先講完', BLUE, 12).line([(236, 172), (486, 172)], GREEN, 2).text(360, 190, '肉放後面', GREEN, 12)
D.text(70, 226, '或：Yesterday, I saw him at school.', anchor='start', fs=14)
ch.rep(2, D.save('04-order', '中文和英文的語序比較。中文說「我 昨天 在學校 看到 他」，時間和地點在動詞前面。英文說 I saw him at school yesterday，先把主詞、動詞、受詞這個骨架講完，地點和時間放在後面；也可以把 Yesterday 搬到句首') + '\n\n' + LAB('order'))
ch.save()

ch = Chapter(B, '05-名詞冠詞與數')
ch.sub('**ASCII 判斷流程**：', '**判斷流程**：')
ch.rep(1, decide('05-countable', '名詞單複數的判斷流程：先問可不可數。不可數就不加 s、不用 a 或 an。可數再問是不是一個以上：只有一個是單數，前面加 a、an 或 the；兩個以上要變成複數', [('這個名詞可數嗎？', '不可數', '不加 s，不用 a/an\n（water, rice, homework）', '可數'), ('是一個，還是兩個以上？', '一個', '單數，前面加 a/an 或 the', '兩個以上')], '複數：照下面的規則變化') + '''

| 字尾 | 怎麼變 |
|---|---|
| s / x / sh / ch | 加 es |
| 子音 + y | 去 y 加 ies |
| f / fe | 多半改 ves |
| 不規則 | 查表（children, men, feet…） |
| 其他 | 加 s |

''' + LAB('plural'))
ch.rep(2, decide('05-article', '選冠詞的流程：先問是不是專有名詞、三餐、運動或固定片語，是的話不用冠詞。不是的話，問對方知不知道是哪一個，知道就用 the。不知道的話，問是不是可數單數，是就用 a 或 an。都不是，也就是複數或不可數，就不用冠詞或用 some', [('專有名詞／三餐／運動／固定片語？', '是', '不用冠詞（Taiwan, breakfast,\nbasketball, go to school）'), ('對方知道是「哪一個」嗎？', '是', 'the'), ('名詞是可數單數嗎？', '是', 'a / an（看後面的聲音）')], '複數或不可數 → 不用冠詞，或用 some', qw=270))
ch.save()

ch = Chapter(B, '06-動詞與時態一')
D = Dia(540, 190, 13)
D.box(150, 10, 240, 38, '現在簡單式的主詞是誰？', fill=SOFT, bold=True)
D.line([(270, 48), (270, 62), (135, 62), (135, 78)], INK, 2, arrow='end').line([(270, 62), (405, 62), (405, 78)], INK, 2, arrow='end')
D.box(20, 80, 230, 44, 'I / you / we / they\n複數名詞', fill=SKY).box(290, 80, 230, 44, 'he / she / it\n單數名詞', fill=PINK)
D.arrow(135, 124, 135, 142, INK, 2).arrow(405, 124, 405, 142, INK, 2).box(20, 144, 230, 40, '動詞原形：I play. They play.', fill=MINT).box(290, 144, 230, 40, '動詞 + s / es：He plays.', fill=MINT)
ch.rep(1, D.save('06-third', '現在簡單式的動詞怎麼變：主詞是 I、you、we、they 或複數名詞，用動詞原形，例如 I play、They play；主詞是 he、she、it 或單數名詞，動詞要加 s 或 es，例如 He plays') + '\n\n' + LAB('verbs'))
ch.save()

ch = Chapter(B, '07-動詞與時態二')
D = Dia(560, 190, 13)
D.line([(30, 50), (530, 50)], INK, 2.5, arrow='both')
for x, t, col, rows in ((110, '過去', BLUE, ('yesterday', 'last week', 'two days ago', 'went / ate / was')), (280, '現在', GREEN, ('now', 'today', 'right now', 'go / eat / am')), (450, '未來', RED, ('tomorrow', 'next week', 'in two days', 'will go / am going to go'))):
    D.dot(x, 50, col, 7).text(x, 30, t, col, 15, bold=True)
    for i, r in enumerate(rows):
        D.text(x, 82 + i * 24, r, INK if i < 3 else col, 13, bold=i == 3)
ch.rep(1, D.save('07-timeline', '時間線：左邊是過去，常搭配 yesterday、last week、two days ago，動詞用 went、ate、was；中間是現在，搭配 now、today、right now，動詞用 go、eat、am；右邊是未來，搭配 tomorrow、next week、in two days，動詞用 will go 或 am going to go'))
D = Dia(540, 200, 13)
for y, t, note, col, link in ((40, '過去簡單式', '「那時候發生了」，和現在沒有連著', BLUE, False), (130, '現在完成式', '「從那時到現在：已經／曾經／還沒」', RED, True)):
    D.text(20, y + 5, t, col, 14, 'start', True).line([(150, y), (500, y)], '#d0d7de', 2).dot(220, y, col, 8).line([(500, y - 12), (500, y + 12)], INK, 2.5).text(500, y - 20, '現在', GREY, 12).text(220, y - 16, '過去某個時間', GREY, 12)
    if link:
        D.line([(220, y), (500, y)], col, 5)
    D.text(360, y + 30, note, col, 13)
ch.rep(2, D.save('07-perfect', '過去簡單式和現在完成式的差別：過去簡單式只是過去的一個點，那時候發生了，和現在沒有連著；現在完成式是從過去那個點一直連到現在的一條線，表示已經、曾經或還沒'))
ch.save()

ch = Chapter(B, '08-疑問句否定句與助動詞')
D = Dia(540, 230, 13)
D.box(170, 10, 200, 38, '找出句子裡的「幫手」', fill=SOFT, bold=True)
for x, t, s, col in ((20, 'be 動詞', 'am / is / are', SKY), (195, '情態助動詞', 'can / should / must', SKY), (370, '只有一般動詞', '請 do / does / did 來幫', PINK)):
    D.line([(270, 48), (270, 62), (x + 75, 62), (x + 75, 78)], INK, 1.8, arrow='end').box(x, 80, 150, 54, t + '\n' + s, fill=col).line([(x + 75, 134), (x + 75, 152), (270, 152)], INK, 1.8)
D.line([(270, 152), (270, 168)], INK, 1.8, arrow='end').box(120, 170, 300, 50, '問句：幫手搬到句首\n否定：幫手後面加 not', fill=MINT, bold=True)
ch.rep(3, D.save('08-helper', '造問句和否定句的方法：先找出句子裡的幫手。有 be 動詞就用 be 動詞，有 can、should、must 就用它們，只有一般動詞就請 do、does、did 來幫。問句把幫手搬到句首，否定句在幫手後面加 not') + '\n\n' + LAB('helper'))
ch.save()

ch = Chapter(B, '10-介系詞與連接詞')
D = Dia(500, 250, 13)
D.box(20, 10, 460, 230, r=14, fill=SKY).text(40, 36, 'in：大範圍', BLUE, 16, 'start', True).text(40, 58, '年、月、季節、早上／下午／晚上', anchor='start')
D.box(70, 74, 390, 150, r=12, fill=SOFT).text(90, 100, 'on：中範圍', ORANGE, 16, 'start', True).text(90, 122, '星期幾、日期、特定的一天', anchor='start')
D.box(130, 138, 300, 70, r=10, fill=PINK).text(150, 164, 'at：精確的點', RED, 16, 'start', True).text(150, 188, '幾點、night', anchor='start')
ch.rep(2, D.save('10-inonat', '時間介系詞 in、on、at 的範圍：最外圈 in 用在大範圍，年、月、季節、早上下午晚上；中間 on 用在中範圍，星期幾、日期、特定的一天；最裡面 at 用在精確的點，幾點、night') + '\n\n' + LAB('inonat'))
D = Dia(520, 330, 13)
D.circle(336, 112, 14, fill='#8b949e', c='#57606a')                                  # behind：先畫，讓箱子蓋住一半
D.box(170, 110, 160, 110, r=6, fill=SOFT, sw=2.5).text(184, 130, 'box', GREY, 12, 'start')
D.text(358, 104, 'behind', GREY, anchor='start', bold=True).text(358, 122, '（在後面，被擋住）', GREY, 12, 'start')
D.circle(250, 160, 13, fill=RED, c=RED).text(250, 196, 'in（在裡面）', RED, bold=True)
D.circle(250, 96, 13, fill=BLUE, c=BLUE).text(150, 92, 'on（在上面，有接觸）', BLUE, anchor='end', bold=True)
D.circle(250, 36, 13, fill=PURPLE, c=PURPLE).text(272, 41, 'above（在上方，沒接觸）', PURPLE, anchor='start', bold=True)
D.circle(250, 262, 13, fill=GREEN, c=GREEN).text(272, 267, 'under（在下面）', GREEN, anchor='start', bold=True)
D.circle(140, 170, 13, fill=ORANGE, c=ORANGE).text(120, 166, 'next to', ORANGE, anchor='end', bold=True).text(120, 184, '（在旁邊）', ORANGE, 12, 'end')
D.circle(196, 226, 14, fill='#d2a8ff', c=PURPLE).text(176, 258, 'in front of', PURPLE, anchor='end', bold=True).text(176, 276, '（在前面，擋住箱子一角）', PURPLE, 12, 'end')
ch.rep(3, D.save('10-places', '位置介系詞：以一個箱子為準。球在箱子裡面是 in，放在箱子上面有接觸是 on，在上方沒碰到是 above，在箱子下面是 under，在旁邊是 next to，在後面是 behind，在前面是 in front of') + '\n\n' + LAB('prep'))
ch.sub('像下面的 ASCII 圖那樣', '像下面的圖那樣')
D = Dia(460, 330, 13)
D.box(20, 10, 420, 300, r=0, fill='#fffdf5', sw=3)
D.line([(40, 10), (130, 10)], '#54aeff', 7).text(85, 30, 'window', BLUE, 12)
for x, y, w, hh, t, col in ((40, 60, 100, 80, 'bed', SKY), (270, 60, 140, 70, 'desk', SOFT), (40, 190, 140, 50, 'bookshelf', MINT), (300, 240, 100, 70, 'closet', PINK)):
    D.box(x, y, w, hh, t, r=3, fill=col)
D.circle(380, 80, 10, fill='#f2cc60').text(380, 106, 'lamp', GREY, 11).box(320, 140, 40, 30, 'chair', r=3, fill='#fff', fs=11).circle(250, 220, 12, fill='#d0d7de').text(250, 248, 'bin', GREY, 11)
D.line([(150, 310), (230, 310)], '#fff', 6).path('M150 310A80 80 0 0 1 230 310', BLUE, 1.2, dash='4 3').text(190, 326, 'door', BLUE, 12)
ch.rep(8, D.save('10-room', '房間平面圖範例：左上有窗戶 window，窗戶下面是床 bed；右上是書桌 desk，桌上有檯燈 lamp，桌子前面有椅子 chair；左下是書櫃 bookshelf；右下角是衣櫃 closet，旁邊有垃圾桶 bin；門 door 在下面的牆上'))
ch.save()

def burger(name, alt, top, mids, bot, tnote, mnote, bnote):
    D = Dia(540, 60 + len(mids) * 28 + 110, 13)
    D.raw(f'<path d="M30 56Q30 12 190 12Q350 12 350 56z" fill="#f2cc60" stroke="{INK}" stroke-width="2"/>').text(190, 42, top, bold=True).text(366, 40, '← ' + tnote, GREY, 12, 'start')
    y = 62
    D.box(30, y, 320, len(mids) * 28 + 8, r=6, fill='#ffb8b0')
    for i, m in enumerate(mids):
        D.text(190, y + 22 + i * 28, m)
    D.text(366, y + len(mids) * 14 + 8, '← ' + mnote, GREY, 12, 'start')
    y += len(mids) * 28 + 14
    D.box(30, y, 320, 40, bot, r=14, fill='#f2cc60', bold=True).text(366, y + 25, '← ' + bnote, GREY, 12, 'start')
    D.h = y + 52
    return D.save(name, alt)

ch = Chapter(B, '11-閱讀')
D = Dia(540, 170, 13)
D.box(20, 10, 340, 150, r=8, fill='#fffdf5').box(30, 20, 320, 32, '主題句：My family has a cat.', fill=SOFT, bold=True).text(372, 41, '← 這段要講什麼', RED, 12, 'start')
for i, s in enumerate(('Her name is Mochi.', 'She is three years old…', 'We got her from…')):
    D.box(30, 58 + i * 34, 320, 28, '支持句：' + s, fill='#fff', sw=1).text(372, 77 + i * 34, '← 細節', GREY, 12, 'start')
ch.rep(1, D.save('11-paragraph', '一個英文段落的結構：第一句是主題句 My family has a cat，告訴你這段要講什麼；後面三句是支持句，補充細節，例如貓的名字、年紀、從哪裡來'))
ch.save()

ch = Chapter(B, '13-寫作')
ch.rep(1, burger('13-burger', '段落像一個漢堡：上層麵包是主題句，一句話說這段要講什麼；中間的肉和菜是三到五句支持句，放例子、理由或細節；下層麵包是結尾句，收回主題，加一點感想', '主題句：這段要講什麼（1 句）', ['支持句 1：例子、理由或細節', '支持句 2：例子、理由或細節', '支持句 3：例子、理由或細節'], '結尾句：收回主題，加一點感想', '上層麵包', '肉和菜（3–5 句）', '下層麵包'))
ch.save()

ch = Chapter(B, '14-專題')
D = Dia(520, 250, 13)
D.box(10, 10, 500, 230, r=8, fill='#fffdf5').text(26, 36, '主題：Kitchen 廚房', anchor='start', bold=True).text(494, 36, '第 3 頁', GREY, 12, 'end').line([(10, 48), (510, 48)], INK, 1.5).line([(150, 48), (150, 200)], INK, 1.5).line([(10, 200), (510, 200)], INK, 1.5)
D.text(80, 116, '（畫圖或', GREY).text(80, 136, '貼貼紙）', GREY)
for i, s in enumerate(('單字：fridge', '詞性：n.　　中文：冰箱', '發音提示：FRIJ，一個音節', '例句：The milk is in the fridge.', '中文：牛奶在冰箱裡。', '搭配：open the fridge')):
    D.text(166, 72 + i * 23, s, anchor='start', bold=i == 0)
D.text(260, 226, '複習打勾：□ 第 1 天　□ 第 3 天　□ 第 7 天　□ 第 14 天', fs=12)
ch.rep(1, D.save('14-page', '圖解字典一格的範本：上面寫主題和頁碼；左邊畫圖或貼貼紙；右邊依序寫單字、詞性和中文、發音提示、例句、例句的中文、常見搭配；最下面一排是複習打勾的格子，第 1、3、7、14 天'))
ch.save()
