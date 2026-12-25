#!/usr/bin/env python3
"""《產品分析》的圖。用法：python3 analytics/figs/part1.py [--apply]"""
import sys, pathlib, math, re
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / 'tools'))
from figlib import *

SOFT, SKY, PINK, MINT, LILAC, GREYF = '#fff8c5', '#ddf4ff', '#ffd8d3', '#dafbe1', '#ecdcff', '#f6f8fa'
B = 'analytics'
MONO = 'font-family="ui-monospace,Menlo,monospace"'

ch = Chapter(B, '00-前言')
D = Dia(540, 220, 13)
for i, (t, lines, c) in enumerate((('A 試算表路線', ['下載練習資料集（虛構網站「貼圖工坊」8 週紀錄）', '用 Google 試算表手算趨勢、漏斗、分群、留存', '不需要申請任何新帳號'], MINT), ('B PostHog 路線', ['家長申請 PostHog 免費帳號', '架一個自己的練習網站「貼圖工坊 mini」', '也可以把練習資料集匯入 PostHog，用真的工具分析'], SKY))):
    y = 8 + i * 108
    D.box(10, y, 520, 98, r=10, fill=c).text(30, y + 24, t, anchor='start', bold=True, fs=15)
    for j, ln in enumerate(lines):
        D.text(30, y + 46 + j * 20, '· ' + ln, anchor='start')
ch.rep(1, D.save('00-routes', '兩條動手做的路線。A 試算表路線：下載練習資料集，用 Google 試算表手算趨勢、漏斗、分群、留存，不需要申請任何新帳號。B PostHog 路線：家長申請 PostHog 免費帳號，架一個自己的練習網站，也可以把練習資料集匯入 PostHog 用真的工具分析'))
ch.rep(2, flowv('00-map', '全書地圖分六部：第一部觀念，第 1 到 4 章；第二部三個核心加留存，第 5 到 8 章；第三部看得更細，第 9、10 章；第四部動手改，第 11、12 章；第五部理論與第二套工具，第 13 到 17 章；第六部總結，第 18 章專題', ['第一部　觀念：1 行銷與旅程　2 事件與人　3 架設實驗站　4 Web analytics', '第二部　三個核心＋留存：5 Trends　6 Funnel　7 Cohort　8 Retention', '第三部　看得更細：9 Paths、Lifecycle、Stickiness　10 錄影、熱點圖', '第四部　動手改：11 A/B 測試　12 問卷與 AI', '第五部　理論與第二套工具：13 指標　14 歸因　15 埋點　16 GA4　17 隱私', '第六部　總結：18 專題'], w=600, bh=36, gap=14, fs=12))
ch.save()

FUN = [('來訪（$pageview）', 3487), ('註冊（signed_up）', 825), ('做出貼圖', 451), ('開始結帳', 121), ('付款', 54)]
ch = Chapter(B, '01-行銷與使用者旅程')
ch.rep(4, hbars('01-funnel', '漏斗：獲取 3487 位訪客，啟用 451 人做出第一張貼圖，營收 54 人付款，一層比一層窄很多', ['獲取：訪客', '啟用：做出第一張貼圖', '營收：付款'], [3487, 451, 54], unit=' 人', w=520, vf=lambda v: f'{v:,}') + '\n\n（留存與推薦另外看，因為它們跟時間有關。）')
ch.save()

ch = Chapter(B, '02-事件屬性與人')
D = Dia(540, 130, 13)
D.box(10, 16, 200, 36, '電腦瀏覽器 019a…f10', fill=GREYF).box(10, 78, 200, 36, '手機瀏覽器 019b…3c2', fill=GREYF)
D.line([(210, 34), (240, 34), (240, 65)], INK, 1.8).line([(210, 96), (240, 96), (240, 65)], INK, 1.8).arrow(240, 65, 398, 65, INK, 2.2).box(250, 46, 130, 24, "identify('kid-8x2k')", fill=SOFT, fs=11, r=4).box(400, 42, 130, 46, '一個「人」', fill=MINT, fs=15, bold=True)
ch.rep(3, D.save('02-identify', '同一個人在電腦瀏覽器和手機瀏覽器各有一個不同的 distinct_id；兩邊都呼叫 identify 並帶上同一個代號之後，PostHog 就把它們合併成一個人'))
ch.save()

ch = Chapter(B, '03-架設你的實驗站')
D = Dia(560, 200, 13)
D.box(10, 30, 230, 110, r=10, fill=SKY).text(125, 22, '你的瀏覽器', bold=True).text(125, 58, '貼圖工坊 mini 網頁', bold=True).text(125, 86, 'array.js（PostHog 官方程式）', fs=12).text(125, 108, 'ph.js（你的金鑰）', fs=12)
D.box(330, 30, 220, 110, r=10, fill=MINT).text(440, 22, 'PostHog 雲端', bold=True).text(440, 58, '收資料、存起來', bold=True).text(440, 82, 'Activity：即時事件', fs=12).text(440, 102, 'People：每個人', fs=12).text(440, 122, 'Insight：各種圖表', fs=12)
D.arrow(242, 85, 328, 85, RED, 3, '事件').arrow(125, 176, 125, 144, GREY, 1.8).text(125, 192, '你在網頁上按按鈕', GREY, 12).arrow(440, 176, 440, 144, GREY, 1.8).text(440, 192, '你在 PostHog 看結果', GREY, 12)
ch.rep(1, D.save('03-arch', '實驗站的架構：左邊是你的瀏覽器裡的貼圖工坊 mini 網頁，裡面載入 PostHog 官方的 array.js 和放你金鑰的 ph.js。你在網頁上按按鈕，就有事件送到右邊的 PostHog 雲端；雲端收資料、存起來，你可以在 Activity 看即時事件、在 People 看每個人、在 Insight 做各種圖表'))
ch.save()

ch = Chapter(B, '05-Insight與Trends')
D = Dia(540, 290, 13)
D.box(10, 10, 520, 270, r=10, fill='#fffdf5')
for i, (a, b) in enumerate((('① 事件（Series）', 'sticker_generated'), ('② 計算方式', 'Total count ▾ ／ Unique users ▾'), ('③ 時間粒度', '每天 ▾ ／ 每週 ／ 每月'), ('④ 日期範圍', '過去 8 週 ▾'))):
    D.text(28, 36 + i * 26, a, anchor='start', bold=True).box(200, 20 + i * 26, 310, 22, b, r=4, fill='#fff', sw=1, fs=12)
pts = [(60, 250), (110, 240), (160, 215), (210, 222), (260, 190), (310, 205), (360, 170), (410, 160), (470, 158)]
D.line([(50, 136), (50, 262), (510, 262)], INK, 1.8).line(pts, BLUE, 3).text(506, 276, '時間', GREY, 11, 'end')
ch.rep(1, D.save('05-trends', 'Trends 圖的四個設定：一，事件，例如 sticker_generated；二，計算方式，總次數或不重複人數；三，時間粒度，每天、每週或每月；四，日期範圍，例如過去 8 週。下面是一條隨時間起伏、整體往上的折線'))
D = Dia(540, 220, 13)
for x, t in ((10, '本週訪客（數字）'), (186, '本週註冊（數字）'), (362, '本週營收（數字）')):
    D.box(x, 10, 168, 50, t, fill=SOFT)
D.box(10, 68, 520, 60, '每週註冊數，依來源拆開（折線）', fill=SKY).box(10, 136, 290, 70, '結帳成功率，依裝置拆開（折線）', fill=SKY).box(308, 136, 222, 70, '每週做貼圖的人數（長條）', fill=MINT)
ch.rep(3, D.save('05-dashboard', '每週一看板的版面：最上面一排三個數字，本週訪客、本週註冊、本週營收；第二排是一張寬的折線圖，每週註冊數依來源拆開；第三排左邊是結帳成功率依裝置拆開的折線圖，右邊是每週做貼圖人數的長條圖'))
ch.save()

ch = Chapter(B, '06-Funnel漏斗')
D = Dia(560, 250, 13)
D.text(10, 20, '步驟', GREY, 12, 'start').text(380, 20, '人數', GREY, 12, 'end').text(468, 20, '這一步轉換率', GREY, 12, 'end').text(550, 20, '整體', GREY, 12, 'end')
for i, (t, v) in enumerate(FUN):
    y = 32 + i * 43
    D.box(10, y, max(3, 300 * v / 3487), 22, r=3, fill='#54aeff', sw=0).text(10, y + 38, f'{i+1} {t}', anchor='start', fs=12).text(380, y + 17, f'{v:,}', anchor='end', bold=True)
    D.text(468, y + 17, '—' if i == 0 else f'{v / FUN[i-1][1] * 100:.1f}%', RED if i in (1, 3) else INK, anchor='end').text(550, y + 17, f'{v / 3487 * 100:.3g}%', anchor='end')
ch.rep(1, D.save('06-funnel', '五步漏斗：來訪 3487 人；註冊 825 人，這一步轉換率 23.7%；做出貼圖 451 人，54.7%；開始結帳 121 人，26.8%；付款 54 人，44.6%。整體轉換率從 100% 一路掉到 1.55%，長條一根比一根短') + '\n\n' + LAB('funnel'))
ch.save()

ch = Chapter(B, '08-Retention留存')
rows = [[c.strip() for c in ln.strip('|\n').split('|')] for ln in open('analytics/src/08-Retention留存.md', encoding='utf8') if re.match(r'\| 第 \d 週 \|', ln)]
avg = []
for k in range(8):
    num = den = 0
    for r in rows:
        if 2 + k < len(r) and r[2 + k].endswith('%'):
            num += int(r[1]) * float(r[2 + k][:-1]); den += int(r[1])
    if den:
        avg.append((k, num / den, den))
P = XY((0, 7.6), (0, 108), 480, 260, xt=list(range(8)), yt=[0, 25, 50, 100], xl='加入後第幾週', yl='留存率', fs=12, yf=lambda v: f'{v:g}%')
P.curve([(k, v) for k, v, _ in avg], BLUE, 2.8)
for k, v, n in avg:
    P.pt(k, v, f'{v:.0f}%' if k else '', BLUE, dx=0, dy=-10, anchor='middle', bold=False)
P.lab(avg[-1][0] - 0.1, avg[-1][1] + 22, f'只剩 {avg[-1][2]} 人，不太準', GREY, 'end', fs=11)
ch.rep(2, P.save('08-curve', '留存曲線：第 0 週是 100%，第 1 週掉到四成左右，之後慢慢往下，到第 5、6 週大約剩兩成。最後一個點只有一個分群 35 個人，不太準'))
out = []
for nm, lab, f, note, alt in (('a', 'A 一路往下到 0', lambda x: 100 * math.exp(-x / 1.4), '所有人最後都走了', '留存曲線 A：一路往下掉到 0，所有人最後都走了'), ('b', 'B 下降後變平', lambda x: 30 + 70 * math.exp(-x / 0.9), '有一群人留下來了', '留存曲線 B：一開始下降，然後變平，有一群人留下來了'), ('c', 'C 先降後升（微笑）', lambda x: 30 + 70 * math.exp(-x / 0.8) + 4.5 * max(0, x - 3) ** 1.6, '走掉的人又回來了', '留存曲線 C：先下降，後來又往上升，像微笑，走掉的人又回來了')):
    P = XY((0, 7), (0, 108), 180, 170, xt=[], yt=[0, 100], xl='', yl='', fs=11, left=40, right=12, top=30, bottom=30, yf=lambda v: f'{v:g}%', grid=False)
    P.fn(f, BLUE, 0, 6.8).text(90, 14, lab, fs=12, bold=True).text(100, 164, note, GREY, 11)
    out.append(P.save('08-shape-' + nm, alt))
ch.rep(3, '\n'.join(out))
ch.save()

ch = Chapter(B, '09-Paths與Lifecycle')
D = Dia(560, 330, 12)
def band(x1, y1, x2, y2, w, c):
    D.raw(f'<path d="M{x1} {y1}C{(x1+x2)/2} {y1} {(x1+x2)/2} {y2} {x2} {y2}" fill="none" stroke="{c}" stroke-width="{max(1.5, w):.1f}" opacity=".55"/>')
D.text(60, 16, '第 1 頁（進站）', bold=True).text(290, 16, '第 2 頁', bold=True).text(490, 16, '第 3 頁', bold=True)
sc = 60 / 2703
D.box(10, 60, 100, 70, '/\n2,703', fill=SKY, bold=True).box(10, 230, 100, 40, '/gallery\n944', fill=SKY, bold=True)
y = 34
for t, v, c in (('沒有下一頁', 1013, '#8b949e'), ('/gallery', 1002, BLUE), ('/pricing', 473, GREEN), ('/editor', 215, ORANGE)):
    hh = max(16, v * sc * 1.6)
    band(110, 95, 230, y + hh / 2, v * sc, c); D.box(232, y, 120, hh, f'{t}  {v:,}', r=4, fill='#fff', sw=1, fs=11)
    if t == '/gallery':
        gy = y + hh / 2
    y += hh + 8
yy = 40
for t, v, c in (('沒有下一頁', 616, '#8b949e'), ('/pricing', 324, GREEN), ('/editor', 62, ORANGE)):
    hh = max(16, v * sc * 1.6)
    band(352, gy, 440, yy + hh / 2, v * sc, c); D.box(442, yy, 110, hh, f'{t}  {v}', r=4, fill='#fff', sw=1, fs=11); yy += hh + 8
y = 216
for t, v, c in (('沒有下一頁', 399, '#8b949e'), ('/', 365, BLUE), ('/pricing', 159, GREEN), ('/editor', 21, ORANGE)):
    hh = max(16, v * sc * 1.6)
    band(110, 250, 230, y + hh / 2, v * sc, c); D.box(232, y, 120, hh, f'{t}  {v}', r=4, fill='#fff', sw=1, fs=11); y += hh + 8
ch.rep(1, D.save('09-paths', '路徑圖：帶子越粗代表走的人越多。從首頁進站的 2703 人裡，1013 人沒有下一頁，1002 人去了 /gallery，473 人去了 /pricing，215 人去了 /editor；去了 /gallery 的人裡，616 人就離開了，324 人接著去 /pricing，62 人去 /editor。從 /gallery 進站的 944 人裡，399 人沒有下一頁，365 人去首頁，159 人去 /pricing，21 人去 /editor'))
LC = [(35, 0, 0, 0), (51, 9, 0, 26), (43, 29, 7, 31), (45, 35, 14, 44), (90, 37, 12, 57), (63, 53, 31, 86), (56, 54, 38, 93), (68, 47, 51, 101)]
P = XY((0, 8), (-110, 180), 520, 300, xt=[], yt=[-100, -50, 50, 100, 150], xl='', yl='人數', fs=12)
cols = ['#54aeff', '#7ee787', '#f2cc60', '#8b949e']
for i, (a, b_, c, d) in enumerate(LC):
    y0 = 0
    for v, col in zip((a, b_, c), cols):
        if v:
            P.bar(i + 0.2, i + 0.8, y0 + v, col, INK, y0)
        y0 += v
    if d:
        P.bar(i + 0.2, i + 0.8, -d, cols[3], INK, 0)
    P.lab(i + 0.5, y0 + 6, str(y0), anchor='middle', fs=11, bold=True).text(P.X(i + 0.5), P.Y(-110) + 14, f'第 {i+1} 週', GREY, 11)
for j, (t, col) in enumerate((('新的', cols[0]), ('回流的', cols[1]), ('復活的', cols[2]), ('沉睡的（往下畫）', cols[3]))):
    P.box(P.X(0.2), P.Y(175) + j * 20, 14, 14, r=2, fill=col, sw=1).text(P.X(0.2) + 20, P.Y(175) + j * 20 + 12, t, fs=11, anchor='start')
ch.rep(2, P.save('09-lifecycle', '生命週期圖：每週一根柱子，零以上是活躍的人，分成新的、回流的、復活的三段疊起來；零以下是沉睡的人。8 週裡活躍人數從 35 長到 166，其中復活的越來越多；沉睡的也從 0 增加到 101'))
ch.save()

ch = Chapter(B, '10-操作錄影與熱點圖')
D = Dia(560, 200, 12)
D.box(10, 30, 200, 120, r=8, fill=PINK).text(110, 20, '真正的螢幕錄影', bold=True, fs=13)
for i, t in enumerate(('每秒 30 張截圖', '檔案很大', '什麼都錄得到', '（包括其他視窗）')):
    D.text(110, 62 + i * 22, t)
D.box(240, 30, 310, 160, r=8, fill=MINT).text(395, 20, 'PostHog 的操作錄影', bold=True, fs=13)
for i, t in enumerate(('一開始：整個網頁的結構（HTML）', '之後：只記「哪裡變了」', '　0.5 秒：滑鼠移到 (320, 180)', '　1.2 秒：點了「產生貼圖」按鈕', '　1.3 秒：貼圖區的文字變成「嗨」', '播放時：用這些紀錄把網頁「重建」出來')):
    D.text(256, 54 + i * 22, t, anchor='start')
ch.rep(1, D.save('10-replay', '兩種錄影的差別。真正的螢幕錄影每秒 30 張截圖，檔案很大，什麼都錄得到，包括其他視窗。PostHog 的操作錄影一開始記下整個網頁的結構，之後只記哪裡變了，例如滑鼠移到哪裡、點了哪個按鈕、哪段文字改變；播放時用這些紀錄把網頁重建出來'))
D = Dia(560, 250, 12)
D.box(10, 10, 540, 230, r=8, fill='#fffdf5').line([(336, 10), (336, 240)], INK, 1.5).line([(10, 190), (336, 190)], INK, 1.5).text(172, 100, '（重建出來的網頁畫面）', GREY, 13).text(350, 30, '事件列表', anchor='start', bold=True)
for i, (t, e, warn) in enumerate((('00:02', '$pageview /', 0), ('00:15', 'signed_up', 0), ('00:21', '$pageview /editor', 0), ('00:40', 'sticker_generated', 0), ('00:52', '$rageclick', 1), ('00:58', '$pageview /pricing', 0))):
    D.raw(f'<text x="350" y="{56 + i * 26}" font-size="12" {MONO} fill="{RED if warn else INK}">{t}  {e}{"  ⚠" if warn else ""}</text>')
D.line([(50, 212), (300, 212)], '#d0d7de', 5).line([(50, 212), (130, 212)], BLUE, 5).circle(130, 212, 7, fill=BLUE, c=BLUE).path('M220 200l8 10h-16z', RED, 1, RED).text(30, 217, '▶', fs=14).text(326, 216, '01:30', GREY, 10, 'end').text(50, 232, '1x　2x　4x　　☑ 跳過閒置', GREY, 11, 'start')
ch.rep(2, D.save('10-player', '錄影播放器的版面：左上是重建出來的網頁畫面；左下是時間軸，有播放鍵、進度條、速度選擇 1x、2x、4x 和跳過閒置的選項，進度條上的紅色標記是出問題的地方；右邊是事件列表，依時間列出 pageview、signed_up、sticker_generated 等事件，其中 rageclick 用紅色標出警告'))
D = Dia(460, 250, 13)
secs = [('三秒做出你的專屬貼圖\n[ 暱稱 ] [ 開始使用 ]', 100, '#ff7b72'), ('大家做的貼圖', 72, '#ffa657'), ('更多範例……', 41, '#f2cc60'), ('到底了！看看價格', 18, '#a5d6ff')]
D.text(150, 16, '首頁的捲動圖（示意）', bold=True)
for i, (t, pc, c) in enumerate(secs):
    y = 26 + i * 54
    D.box(20, y, 260, 54, t, r=0, fill=c, fs=12).text(296, y + 14, f'{pc}% 的人看到這裡', anchor='start', bold=True).line([(284, y + 1), (292, y + 1)], INK, 1.5)
ch.rep(3, D.save('10-scroll', '首頁的捲動圖：最上面的標題和註冊區 100% 的人都看到；往下到「大家做的貼圖」剩 72%；「更多範例」剩 41%；捲到最底下「看看價格」的只有 18%。顏色從上面的紅色往下變成藍色，代表看到的人越來越少'))
ch.save()

ch = Chapter(B, '11-AB測試')
D = Dia(540, 290, 13)
D.box(200, 8, 140, 34, '所有訪客', fill=SOFT, bold=True).arrow(270, 44, 270, 60, INK, 2).box(160, 62, 220, 34, '隨機分成兩組（像擲硬幣）', fill=GREYF)
D.line([(270, 96), (270, 108), (130, 108), (130, 122)], INK, 1.8, arrow='end').line([(270, 108), (410, 108), (410, 122)], INK, 1.8, arrow='end')
for x, t, s_, btn, c in ((30, 'A 組（50%）', '對照組 control：原本的按鈕', '開始使用', SKY), (310, 'B 組（50%）', '實驗組 test：新的按鈕', '免費做我的第一張貼圖', MINT)):
    D.box(x, 124, 200, 86, r=8, fill=c).text(x + 100, 144, t, bold=True).text(x + 100, 164, s_, GREY, 11).box(x + 20, 174, 160, 26, btn, r=13, fill='#fff', fs=11).text(x + 100, 232, '註冊率 ?%', bold=True)
D.line([(130, 240), (130, 254), (410, 254), (410, 240)], INK, 1.8).arrow(270, 254, 270, 266, INK, 1.8).text(270, 284, '比較，判斷差異是不是運氣', RED, bold=True)
ch.rep(1, D.save('11-ab', 'A/B 測試的基本架構：把所有訪客像擲硬幣一樣隨機分成兩組。A 組是對照組，看到原本的按鈕文字「開始使用」；B 組是實驗組，看到新的按鈕文字「免費做我的第一張貼圖」。各自算出註冊率，再比較，判斷差異是不是運氣'))
ch.sub('### 要多少人才夠？', LAB('abtest') + '\n\n### 要多少人才夠？')
ch.save()

ch = Chapter(B, '12-問卷與AI')
ch.rep(1, flowv('12-relay', '數據和問卷接力：先用數據找出在哪裡掉人；再用問卷問那個地方的人為什麼掉；根據答案提出假設，改成這樣會更好；最後用 A/B 測試驗證是不是真的', ['數據：在哪裡掉人？（第 4～10 章）', '問卷：為什麼掉？（本章）', '假設：改成這樣會更好（第 11 章）', 'A/B 測試：真的嗎？（第 11 章）'], w=420, bh=36, gap=14))
D = Dia(400, 260, 13)
D.box(10, 10, 380, 240, r=12, fill='#fffdf5').text(30, 38, '可以告訴我們為什麼要取消嗎？', anchor='start', bold=True, fs=14)
for i, t in enumerate(('太貴了', '用不到那麼多張', '風格不夠多', '找到其他工具', '有技術問題', '其他：＿＿＿＿＿＿')):
    D.circle(40, 62 + i * 25, 7, fill='#fff').text(56, 67 + i * 25, t, anchor='start')
D.box(190, 210, 80, 30, '送出', r=6, fill='#54aeff', bold=True).box(284, 210, 80, 30, '略過', r=6, fill=GREYF)
ch.rep(2, D.save('12-survey', '取消訂閱時的問卷：問「可以告訴我們為什麼要取消嗎」，選項有太貴了、用不到那麼多張、風格不夠多、找到其他工具、有技術問題、其他，下面有送出和略過兩個按鈕'))
ch.save()

ch = Chapter(B, '13-指標與單位經濟')
D = Dia(560, 270, 13)
D.box(120, 8, 320, 54, '北極星指標：每週做貼圖的人數\n全團隊共同看的一個數字，代表使用者真的得到價值', fill=SOFT, fs=12)
for i, t in enumerate(('新啟用人數', '第 1 週留存率', '復活人數')):
    x = 30 + i * 180
    D.line([(280, 62), (280, 80), (x + 70, 80), (x + 70, 96)], INK, 1.8, arrow='end').box(x, 98, 140, 44, '輸入指標\n' + t, fill=SKY, fs=12)
D.text(280, 162, '各小組每天能推動的數字', GREY, 12).box(60, 190, 440, 60, '護欄指標：付款率、手機結帳成功率、退款與客訴數\n不能因為追前面的數字而變差', fill=PINK, fs=12)
ch.rep(1, D.save('13-layers', '指標的三層：最上面是北極星指標，每週做貼圖的人數，是全團隊共同看的一個數字；下面是三個輸入指標，新啟用人數、第 1 週留存率、復活人數，是各小組每天能推動的數字；旁邊還有護欄指標，付款率、手機結帳成功率、退款與客訴數，不能因為追前面的數字而變差'))
ch.rep(4, arch('13-tree', '指標樹：每週做貼圖的人數 166，拆成三塊。新的 68 人，等於訪客乘註冊率乘啟用率，訪客由行銷負責，註冊率由首頁與註冊流程負責，啟用率由新手體驗負責。回流的 47 人，等於上週活躍乘隔週回來的比例，由產品負責。復活的 51 人，等於以前活躍最近沒來的人乘喚回比例，由行銷負責', [N('每週做貼圖的人數（166）', SOFT, bold=True, br=[('', '新的（68）＝ 訪客 × 註冊率 × 啟用率\n訪客：行銷負責（管道、UTM、內容）\n註冊率：首頁與註冊流程負責\n啟用率：新手體驗負責', SKY), ('', '回流的（47）＝ 上週活躍 × 隔週回來的比例\n產品負責（新風格、提醒、讓人想再來的理由）', MINT), ('', '復活的（51）＝ 以前活躍、最近沒來的人 × 喚回比例\n行銷負責（喚回信、節日主題）', '#fff1a8')])], w=620, mw=200))
ch.sub('### CAC：找一個客人要花多少錢', LAB('ltv') + '\n\n### CAC：找一個客人要花多少錢')
ch.save()

ch = Chapter(B, '16-GoogleAnalytics4')
levels = [('Google 帳號（家長的）', GREYF), ('GA 帳戶（Account）：例如「我家」', SOFT), ('資源（Property）：例如「貼圖工坊 mini」　← 報表、設定都在這一層', MINT), ('資料串流（Data stream）：網站一個、App 一個', SKY), ('評估 ID（Measurement ID）：G-XXXXXXXXXX', PINK)]
D = Dia(560, 250, 12)
for i, (t, c) in enumerate(levels):
    D.box(10 + i * 20, 10 + i * 34, 540 - i * 40, 230 - i * 44, r=10, fill=c).text(26 + i * 20, 32 + i * 34, t, anchor='start', bold=i == 2)
ch.rep(1, D.save('16-ga4', 'GA4 的結構一層包一層：最外面是家長的 Google 帳號，裡面是 GA 帳戶，再裡面是資源，報表和設定都在這一層；資源裡面有資料串流，網站一個、App 一個；每個資料串流有一個評估 ID'))
ch.save()

ch = Chapter(B, '17-隱私法規與工具選擇')
D = Dia(580, 300, 12)
D.box(200, 8, 180, 34, '你主要想回答什麼？', fill=SOFT, bold=True)
cols = [(10, '「人從哪裡來、\n廣告有沒有效」', '有投 Google 廣告？', [('是', 'GA4（必要）'), ('否', 'GA4 或 Plausible\n（重隱私、想簡單）')]), (200, '「使用者做了什麼、卡在哪、\n會不會回來、誰會付錢」', '想要錄影、A/B 測試、\n問卷都在同一處？', [('是', 'PostHog'), ('否', 'Mixpanel / Amplitude')]), (390, '「網站有沒有壞、\n快不快」', '', [('', '系統監控工具\nGrafana、Datadog…')])]
for x, q, sub, ans in cols:
    D.line([(290, 42), (290, 54), (x + 90, 54), (x + 90, 66)], INK, 1.6, arrow='end').box(x, 68, 180, 48, q, fill=SKY)
    y = 124
    if sub:
        D.box(x, y, 180, 40, sub, fill=GREYF, fs=11); y += 48
    for lab, a in ans:
        D.box(x + 28, y, 152, 40, a, fill=MINT, fs=11).text(x + 14, y + 25, lab, RED, 12, bold=True); y += 46
ch.rep(1, D.save('17-choose', '選工具的流程：先問你主要想回答什麼。想知道人從哪裡來、廣告有沒有效：有投 Google 廣告就一定要 GA4，沒有的話用 GA4 或重隱私又簡單的 Plausible。想知道使用者做了什麼、卡在哪、會不會回來、誰會付錢：想要錄影、A/B 測試、問卷都在同一處就用 PostHog，否則用 Mixpanel 或 Amplitude。想知道網站有沒有壞、快不快：用系統監控工具，例如 Grafana、Datadog、Sentry'))
ch.save()
