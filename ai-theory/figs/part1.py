#!/usr/bin/env python3
"""《AI 原理》的圖。用法：python3 ai-theory/figs/part1.py [--apply]"""
import sys, pathlib, math
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / 'tools'))
from figlib import *

SOFT, SKY, PINK, MINT, LILAC, GREYF = '#fff8c5', '#ddf4ff', '#ffd8d3', '#dafbe1', '#ecdcff', '#f6f8fa'
B = 'ai-theory'
PTS = [(0, 8, '國'), (1, 7, '國'), (2, 6, '國'), (3, 6, '國'), (1, 5, '國'), (5, 5, '體'), (3, 4, '國'), (4, 4, '？'), (5, 4, '體'), (1, 3, '數'), (2, 3, '數'), (4, 3, '體'), (2, 2, '數'), (3, 2, '數'), (4, 2, '體'), (6, 2, '體'), (2, 1, '數'), (3, 1, '體'), (5, 1, '體'), (6, 1, '體'), (7, 0, '體')]
KC = {'國': BLUE, '數': GREEN, '體': RED, '？': INK}

ch = Chapter(B, '01-機器怎麼學')
D = Dia(520, 200, 13)
D.box(150, 10, 220, 36, '訓練資料（特徵 + 標籤）', fill=SOFT).arrow(260, 48, 260, 84, INK, 2.2, '學（調參數）', dx=50, dy=4).box(200, 86, 120, 44, '模型', fill=SKY, fs=16, bold=True)
D.box(20, 150, 110, 36, '新的特徵', fill=GREYF).arrow(132, 168, 198, 168, INK, 2.2).box(200, 150, 120, 36, '模型', fill=SKY, bold=True).arrow(322, 168, 388, 168, INK, 2.2).box(390, 150, 110, 36, '預測', fill=MINT, bold=True).line([(260, 130), (260, 148)], GREY, 1.6, '4 3')
ch.rep(1, D.save('01-learn', '機器學習的流程：上半是訓練，把有特徵和標籤的訓練資料餵給模型，模型靠調參數來學。下半是使用，把新的特徵交給學好的模型，模型給出預測'))
ch.save()

ch = Chapter(B, '02-最近鄰與決策樹')
P = XY((-0.6, 7.8), (-0.6, 8.8), 440, 330, xt=list(range(8)), yt=list(range(9)), xl='每週運動天數', yl='每週閱讀小時', fs=12)
for x, y, c in PTS:
    P.circle(P.X(x), P.Y(y), 12, KC[c], '#fff' if c == '？' else {'國': SKY, '數': MINT, '體': PINK}[c], 2).text(P.X(x), P.Y(y) + 5, c, KC[c], 12, bold=True)
ch.rep(1, P.save('02-scatter', '20 位同學的散布圖，橫軸是每週運動天數，縱軸是每週閱讀小時。國文社的人在左上，閱讀多、運動少；數學社的人在左下；體育社的人在右邊和下面，運動多。中間運動 4 天、閱讀 4 小時的位置有一個問號，是要預測的新同學') + '\n\n' + LAB('knn'))
D = Dia(480, 230, 13)
D.box(150, 10, 180, 40, '每週運動 ≥ 4 天？', fill=SOFT, bold=True).line([(200, 50), (110, 98)], INK, 2, arrow='end').line([(280, 50), (350, 98)], INK, 2, arrow='end').text(140, 70, '是', GREEN, bold=True).text(330, 70, '否', RED, bold=True)
D.box(60, 100, 100, 40, '體育', fill=PINK, fs=15, bold=True).box(260, 100, 190, 40, '每週閱讀 ≥ 4 小時？', fill=SOFT, bold=True).line([(320, 140), (270, 180)], INK, 2, arrow='end').line([(390, 140), (420, 180)], INK, 2, arrow='end').text(282, 158, '是', GREEN, bold=True).text(418, 158, '否', RED, bold=True)
D.box(210, 182, 100, 40, '國文', fill=SKY, fs=15, bold=True).box(370, 182, 100, 40, '數學', fill=MINT, fs=15, bold=True)
ch.rep(4, D.save('02-tree', '一棵兩層的決策樹：先問每週運動是否大於等於 4 天，是就預測體育；否的話再問每週閱讀是否大於等於 4 小時，是就預測國文，否就預測數學'))
P = XY((0, 3), (60, 104), 420, 260, xt=[], yt=[70, 80, 90, 100], xl='', yl='準確率', fs=12, yf=lambda v: f'{v:g}%')
tr, te = [70, 95, 100], [70, 90, 80]
P.curve([(i + 0.5, v) for i, v in enumerate(tr)], BLUE, 2.5).curve([(i + 0.5, v) for i, v in enumerate(te)], RED, 2.5)
for i, (a, b_) in enumerate(zip(tr, te)):
    P.pt(i + 0.5, a, f'{a}%', BLUE, dx=0, dy=-10, anchor='middle').pt(i + 0.5, b_, f'{b_}%' if b_ != a else '', RED, dx=0, dy=20, anchor='middle', hollow=True, r=5.5)
    P.text(P.X(i + 0.5), P.Y(60) + 18, ['1 層', '2 層', '不限深度'][i], fs=12)
P.lab(0.15, 99, '訓練資料', BLUE, bold=True).lab(1.7, 76, '沒看過的人', RED, bold=True)
ch.rep(5, P.save('02-depth', '樹的深度和準確率：1 層的樹，訓練資料和沒看過的人都是 70%；2 層，訓練 95%、沒看過的人 90%；不限深度，訓練資料到 100%，但沒看過的人反而掉到 80%。兩條線在右邊分開，就是過擬合'))
ch.save()

ch = Chapter(B, '03-線性迴歸與損失')
ch.rep(3, vbars('03-loss', '不同的 k 算出來的損失：k 等於 6.0 時損失 958，6.2 時 426，6.4 時 128，6.5 時 67，6.6 時最小 63，6.8 時又升到 232。像一個碗，碗底在 6.6 附近', ['6.0', '6.2', '6.4', '6.5', '6.6', '6.8'], [958, 426, 128, 67, 63, 232], w=420, yl='損失', xl='k', colors=['#54aeff'] * 4 + ['#7ee787', '#54aeff']))
ch.save()

def squares(name, alt, M, title):
    P = Plane((-1.5, 2.6), (-0.6, 1.8), u=50, fs=12)
    sq = [(0, 0), (1, 0), (1, 1), (0, 1)]
    P.poly(sq, GREY, 'none', 1.5)
    P.poly([(M[0][0] * x + M[0][1] * y, M[1][0] * x + M[1][1] * y) for x, y in sq], RED, '#ffd8d3aa', 2.5)
    p = P.P(-1.4, 1.75); P.text(p[0], p[1] + 4, title, fs=12, anchor='start', bold=True)
    return P.save(name, alt)

ch = Chapter(B, '04-向量與矩陣')
P = Plane((0, 5.4), (0, 5.6), u=40, fs=12)
P.seg((0, 0), (3, 5), RED, 3, arrow='end').pt(3, 5, '(3, 5)', RED, dx=10, dy=4)
ch.rep(2, P.save('04-vector', '二維向量 3 逗號 5 畫在座標平面上，是一支從原點出發、指到 3 逗號 5 的箭'))
keep = lambda k: ch.blocks[k] if hasattr(ch, 'blocks') else ''
ch.rep(13, '(0,0) → (0,0)　(1,0) → (2,0)　(1,1) → (2,1)　(0,1) → (0,1)\n\n' + squares('04-stretch', '灰色虛框是變形前的正方形，紅色是變形後：被橫向拉成兩倍寬的長方形，高度不變', [[2, 0], [0, 1]], '灰：變形前　紅：變形後'))
ch.rep(14, '(0,0) → (0,0)　(1,0) → (1,0)　(1,1) → (2,1)　(0,1) → (1,1)\n\n' + squares('04-shear', '灰色虛框是變形前的正方形，紅色是變形後：底邊不動，上面的邊往右推了 1 格，變成平行四邊形', [[1, 1], [0, 1]], '灰：變形前　紅：變形後'))
ch.rep(15, '(0,0) → (0,0)　(1,0) → (0,1)　(1,1) → (−1,1)　(0,1) → (−1,0)\n\n' + squares('04-rotate', '灰色虛框是變形前的正方形，紅色是變形後：整個正方形繞原點逆時針轉了 90 度，跑到 y 軸左邊', [[0, -1], [1, 0]], '灰：變形前　紅：變形後') + '\n\n' + LAB('matrix'))
ch.save()

ch = Chapter(B, '05-梯度下降')
L_ = lambda w: (w - 3) ** 2 + 1
P = XY((-0.3, 6.4), (0, 11), 440, 270, xt=list(range(7)), yt=[1, 2, 5, 10], xl='w', yl='L', fs=12)
P.fn(L_, BLUE, 0, 6)
for w in range(7):
    P.pt(w, L_(w), '', BLUE)
P.pt(3, 1, '谷底 (3, 1)', GREEN, dx=0, dy=-14, anchor='middle')
ch.rep(2, P.save('05-bowl', '損失函數的圖：w 等於 0 和 6 時損失是 10，1 和 5 時是 5，2 和 4 時是 2，w 等於 3 時最低，損失是 1。形狀像一個碗，谷底在 3'))
ch.sub('### 二維：兩個參數一起下山', LAB('gd') + '\n\n### 二維：兩個參數一起下山')
ch.save()

ch = Chapter(B, '06-神經元與感知器')
D = Dia(560, 170, 13)
for i, (x_, w_) in enumerate((('x₁', 'w₁ = 3'), ('x₂', 'w₂ = 2'), ('x₃', 'w₃ = 1'))):
    y = 30 + i * 50
    D.circle(40, y, 18, fill=SOFT).text(40, y + 5, x_, bold=True).line([(58, y), (198, 84)], INK, 1.8, arrow='end').text(120, y + (84 - y) * 0.44 + (-8, -8, 18)[i], w_, BLUE, 12)
D.circle(230, 84, 32, fill=SKY).text(230, 80, 'Σ 加總', bold=True, fs=12).text(230, 96, '+ b', fs=12).arrow(264, 84, 304, 84, INK, 2, 'z').box(306, 62, 90, 44, '階梯', fill=LILAC, bold=True).arrow(398, 84, 438, 84, INK, 2).box(440, 62, 110, 44, '輸出 0 或 1', fill=MINT, bold=True)
ch.rep(3, D.save('06-neuron', '一個神經元：三個輸入 x1、x2、x3 各乘上自己的權重 3、2、1，加總之後再加上偏差 b，得到 z；z 經過階梯函數，輸出 0 或 1'))
def pts4(name, alt, lab, line=None, note=''):
    P = XY((-0.4, 1.9), (-0.4, 1.5), 330, 250, xt=[0, 1], yt=[0, 1], xl='x₁', yl='x₂', fs=12, grid=False)
    if line:
        P.seg(*line, GREEN, 2.5)
    for (x, y), v in lab.items():
        P.pt(x, y, '', INK, r=9, hollow=not v)
    P.lab(1.25, 1.35, '● 輸出 1', fs=12).lab(1.25, 1.15, '○ 輸出 0', fs=12)
    if note:
        P.lab(0.76, 0.66, note, GREEN, fs=11)
    return P.save(name, alt)
ch.rep(6, pts4('06-and', '四個點畫在平面上：只有 1 逗號 1 是實心，輸出 1，另外三個點是空心，輸出 0。一條斜的分界線 2 x1 加 x2 等於 2 把實心點和其他點分在兩邊', {(0, 0): 0, (0, 1): 0, (1, 0): 0, (1, 1): 1}, ((0.3, 1.4), (1.2, -0.4)), '分界線：2x₁ + x₂ = 2') + '\n\n' + LAB('neuron'))
ch.rep(7, pts4('06-xor', 'XOR 的四個點：0 逗號 1 和 1 逗號 0 是實心，輸出 1；0 逗號 0 和 1 逗號 1 是空心，輸出 0。實心和空心在對角線上交錯，畫不出一條直線把它們分開', {(0, 0): 0, (0, 1): 1, (1, 0): 1, (1, 1): 0}))
P = XY((-4.4, 4.4), (0, 1.12), 440, 220, xt=[-4, -2, 0, 2, 4], yt=[0.5, 1], xl='z', yl='σ(z)', fs=12)
P.fn(lambda z: 1 / (1 + math.exp(-z))).pt(0, 0.5, '(0, 0.5)', RED, dx=10, dy=14)
ch.rep(8, P.save('06-sigmoid', 'sigmoid 函數的圖：一條平滑的 S 形曲線，z 很負的時候貼近 0，z 等於 0 時是 0.5，z 很大的時候貼近 1'))
P = XY((-4.4, 4.4), (0, 4.4), 440, 220, xt=[-4, -2, 0, 2, 4], yt=[2, 4], xl='z', yl='ReLU', fs=12)
P.curve([(-4.4, 0), (0, 0), (4.4, 4.4)], BLUE, 3).lab(-3.8, 0.4, '負的一律變 0', GREY, fs=12).lab(2.7, 1.4, '正的原樣通過', GREY, fs=12)
ch.rep(9, P.save('06-relu', 'ReLU 函數的圖：z 小於 0 的時候輸出一律是 0，是一條貼著橫軸的水平線；z 大於 0 的時候輸出等於 z，是一條斜率 1 的直線'))
ch.save()

ch = Chapter(B, '07-神經網路與反向傳播')
D = Dia(540, 190, 13)
D.text(50, 20, '輸入層', GREY, 12).text(230, 20, '隱藏層', GREY, 12).text(400, 20, '輸出層', GREY, 12)
for i, t in enumerate(('x₁', 'x₂')):
    D.circle(50, 70 + i * 70, 20, fill=SOFT).text(50, 75 + i * 70, t, bold=True)
for j, t in enumerate(('h₁ OR', 'h₂ NAND')):
    D.box(180, 50 + j * 70, 100, 40, t, fill=SKY, bold=True)
    for i in range(2):
        D.line([(70, 70 + i * 70), (178, 70 + j * 70)], INK, 1.6, arrow='end')
    D.line([(280, 70 + j * 70), (358, 105)], INK, 1.6, arrow='end')
D.box(360, 85, 90, 40, 'y AND', fill=LILAC, bold=True).arrow(452, 105, 500, 105, INK, 2).text(516, 110, '輸出')
ch.rep(2, D.save('07-xor-net', '解 XOR 的兩層網路：輸入層有 x1、x2 兩個輸入；隱藏層有兩個神經元，h1 做 OR、h2 做 NAND，每個都接到兩個輸入；輸出層的神經元 y 對 h1 和 h2 做 AND，得到最後的輸出'))
ch.save()

ch = Chapter(B, '08-訓練一個真的模型')
tr, va = [92, 94, 96, 96, 98, 98, 100, 100, 100, 100], [91, 93, 93, 94, 95, 96, 96, 95, 95, 95]
P = XY((0.5, 10.6), (89, 101.5), 480, 270, xt=list(range(1, 11)), yt=[92, 96, 100], xl='epoch', yl='準確率（示意）', fs=12, yf=lambda v: f'{v:g}%')
P.curve([(i + 1, v) for i, v in enumerate(tr)], BLUE, 2.5).curve([(i + 1, v) for i, v in enumerate(va)], RED, 2.5)
for i, (a, b_) in enumerate(zip(tr, va)):
    P.pt(i + 1, a, '', BLUE).pt(i + 1, b_, '', RED, hollow=True)
P.lab(8.2, 100.6, '訓練集', BLUE, bold=True).lab(8.2, 93.8, '驗證集', RED, bold=True).seg((7, 89), (7, 101), GREY, 1.3, '4 4').lab(7.1, 90, '從這裡開始分開：過擬合', GREY, fs=11)
ch.rep(2, P.save('08-overfit', '訓練集和驗證集的準確率隨 epoch 變化：前幾個 epoch 兩條線一起上升；後來訓練集一路升到 100%，驗證集卻停在 96% 左右，甚至稍微往下。兩條線分開的地方就是過擬合開始的地方'))
ch.save()

ch = Chapter(B, '09-看圖的AI')
D = Dia(480, 190, 14)
G = [[1, 1, 0, 0], [2, 2, 0, 0], [3, 3, 0, 0], [3, 3, 0, 0]]
D.text(100, 18, '特徵圖（4×4）', bold=True).text(370, 18, '2×2 最大池化後（2×2）', bold=True)
for r in range(4):
    for c in range(4):
        D.box(20 + c * 40, 28 + r * 38, 40, 38, str(G[r][c]), r=0, fill=[[SKY, SOFT], [MINT, PINK]][r // 2][c // 2], bold=G[r][c] == max(G[r // 2 * 2][c // 2 * 2], G[r // 2 * 2 + 1][c // 2 * 2]) and G[r][c] > 0)
D.arrow(200, 104, 280, 104, INK, 2.5, '每塊留最大的', fs=11)
for r in range(2):
    for c in range(2):
        D.box(310 + c * 54, 52 + r * 54, 54, 54, str([[2, 0], [3, 0]][r][c]), r=0, fill=[[SKY, SOFT], [MINT, PINK]][r][c], fs=18, bold=True)
ch.rep(5, D.save('09-pool', '最大池化：把 4 乘 4 的特徵圖切成四個 2 乘 2 的小塊，每一塊只留最大的那個數。左上那一塊 1、1、2、2 留 2，右上全是 0 留 0，左下全是 3 留 3，右下全是 0 留 0，得到 2 乘 2 的結果'))
ch.rep(6, arch('09-cnn', '一個小型卷積網路：輸入是 28 乘 28 的圖片。第一個卷積層有 8 片 3 乘 3 的濾鏡，接 ReLU 和 2 乘 2 最大池化；卷積後是 8 張 26 乘 26 的特徵圖，抓各種方向的邊，池化後變成 8 張 13 乘 13。第二個卷積層有 16 片濾鏡，卷積後是 16 張 11 乘 11，抓邊的組合，像角、弧、圈，池化後變成 16 張 5 乘 5。攤平成 400 個數字，接全連接層 400 到 10 和 softmax，輸出是 0 到 9 各自的機率', [N('28×28 圖片', SOFT), N('卷積層 1：8 片 3×3 濾鏡 → ReLU → 最大池化 2×2', SKY, bold=True, e='卷積後 8 張 26×26（各種方向的邊）；池化後 8 張 13×13'), N('卷積層 2：16 片 3×3 濾鏡 → ReLU → 最大池化 2×2', SKY, bold=True, e='卷積後 16 張 11×11（角、弧、圈）；池化後 16 張 5×5'), N('攤平：16 × 5 × 5 = 400 個數字', GREYF), N('全連接層 400 → 10，softmax', LILAC), N('「是 0～9 的機率」', MINT)], w=520))
D = Dia(560, 190, 13)
D.text(120, 18, '別人的大模型', bold=True).text(440, 18, '你的任務', bold=True)
D.box(30, 30, 180, 70, '卷積層 1～N\n（看邊、形狀）', fill=SKY).box(350, 30, 180, 70, '卷積層 1～N', fill=SKY).arrow(212, 65, 348, 65, INK, 2.2, '原封不動').text(440, 118, '凍結，不訓練', GREY, 11)
D.box(30, 130, 180, 44, '認 1000 種物品', fill=GREYF).box(350, 130, 180, 44, '認我家 3 隻貓', fill=PINK, bold=True).arrow(212, 152, 348, 152, RED, 2.2, '換掉').text(440, 188, '只訓練這一層', RED, 11)
ch.rep(7, D.save('09-transfer', '遷移學習：左邊是別人訓練好的大模型，前面的卷積層會看邊和形狀，最後一層認 1000 種物品。右邊是你的任務：前面的卷積層原封不動搬過來並凍結、不訓練；只把最後一層換成認我家 3 隻貓，而且只訓練這一層'))
ch.save()

ch = Chapter(B, '10-文字怎麼變數字')
D = Dia(480, 270, 13)
D.line([(60, 230), (440, 230)], INK, 2, arrow='end').line([(60, 230), (60, 20)], INK, 2, arrow='end').text(440, 250, '大人軸', GREY, 12, 'end').text(70, 24, '男性軸', GREY, 12, 'start')
W = {'王子': (150, 70), '國王': (360, 70), '公主': (150, 180), '女王': (360, 180)}
for a, b_ in (('王子', '公主'), ('國王', '女王')):
    D.line([(W[a][0], W[a][1] + 12), (W[b_][0], W[b_][1] - 14)], RED, 2.5, arrow='end')
for a, b_ in (('王子', '國王'), ('公主', '女王')):
    D.line([(W[a][0] + 14, W[a][1]), (W[b_][0] - 16, W[b_][1])], BLUE, 2, '6 4', arrow='end')
for k, (x, y) in W.items():
    D.dot(x, y, INK, 7).text(x - 14 if x < 200 else x + 14, y + 5, k, anchor='end' if x < 200 else 'start', bold=True, fs=15)
D.text(255, 130, '「男 → 女」是同一個箭頭', RED, 12).text(255, 62, '「小孩 → 大人」', BLUE, 12)
ch.rep(1, D.save('10-analogy', '四個詞畫在兩條軸上：橫軸是大人軸，縱軸是男性軸。王子在左上，國王在右上，公主在左下，女王在右下。從王子到公主、從國王到女王是同一個往下的箭頭，代表男變女；從王子到國王、從公主到女王是同一個往右的箭頭，代表小孩變大人'))
ch.save()

ch = Chapter(B, '11-語言模型與Transformer')
D = Dia(540, 250, 13)
D.text(60, 54, '「他」的分數', GREY, 12).text(60, 122, 'softmax 權重', GREY, 12)
for i, (t, s_, w_) in enumerate((('小兔子', 2, 0.66), ('小狐狸', 1, 0.24), ('回家', 0.1, 0.10))):
    x = 190 + i * 120
    D.box(x - 45, 8, 90, 28, t, fill=SOFT, bold=True).text(x, 54, f'{s_:g}', fs=15).box(x - 40, 132 - w_ * 60, 80, w_ * 60, r=3, fill='#54aeff', sw=0).text(x, 126 - w_ * 60, f'{w_:.2f}', bold=True).line([(x, 136), (x, 160), (310, 160)], INK, 1.6)
D.text(450, 74, '← 查詢 · 鑰匙', GREY, 11, 'start').arrow(310, 160, 310, 186, INK, 2).text(430, 176, '加權混合內容向量', GREY, 12).box(170, 190, 280, 44, '「他」的新向量（主要是小兔子）', fill=MINT, bold=True)
ch.rep(3, D.save('11-attention', '注意力的計算：「他」對小兔子、小狐狸、回家三個詞的分數分別是 2、1、0.1；經過 softmax 變成加起來是 1 的權重 0.66、0.24、0.10；用這些權重把三個詞的內容向量加權混合，得到「他」的新向量，裡面主要是小兔子的資訊'))
ch.rep(4, arch('11-transformer', 'Transformer 的結構：輸入的 token 是小、狐、狸、每、天、去，每個 token 各走一條路一起往下。先查詞向量表並加上位置編碼，告訴模型每個字排第幾個。第 1 層先做多頭注意力，每個字看前面所有的字，混合上下文；再過前饋網路，每個字各自過一個兩層網路。第 2 層是同樣的結構、不同的權重，這樣疊 N 層。最後只取最後一個位置「去」的向量，做矩陣乘法和 softmax，得到下一個 token 的機率表，例如河邊 0.6、森林 0.2、山坡 0.1', [N('輸入 token：小、狐、狸、每、天、去', SOFT, e='每個 token 各走一條路，一起往下'), N('詞向量表（第 10 章）＋ 位置編碼\n告訴模型每個字排第幾個', GREYF), N('第 1 層\n多頭注意力：每個字看前面所有的字 → 混合上下文\n前饋網路：每個字各自過一個兩層網路（第 7 章）', SKY, bold=True), N('第 2 層 … 第 N 層（同樣的結構，不同的權重）', SKY, e='只取最後一個位置（「去」）的向量'), N('矩陣乘法 → softmax', LILAC), N('「下一個 token」的機率表\n河邊 0.6　森林 0.2　山坡 0.1 ……', MINT)], w=500))
ch.sub('### 幻覺從哪裡來', LAB('temp') + '\n\n### 幻覺從哪裡來')
ch.save()

ch = Chapter(B, '12-訓練ChatGPT這類模型')
D = Dia(560, 190, 13)
for i, (t, a, b_, r1, r2, c) in enumerate((('階段 1　預訓練', '讀海量文字', '學會「接話」', '什麼都會接', '但不聽指令', SOFT), ('階段 2　微調', '看「問答範例」', '學會「怎麼回答」', '會像助理一樣答', '但品質不穩', SKY), ('階段 3　人類回饋', '人幫回答排序', '學會「怎樣算好」', '答得有禮貌、會拒絕、', '較少胡說', MINT))):
    x = 10 + i * 185
    D.box(x, 10, 170, 80, r=8, fill=c).text(x + 85, 32, t, bold=True).text(x + 85, 54, a, fs=12).text(x + 85, 74, b_, fs=12).arrow(x + 85, 92, x + 85, 118, INK, 2).text(x + 85, 140, r1, fs=12).text(x + 85, 158, r2, GREY if i < 2 else INK, 12)
    if i < 2:
        D.line([(x + 172, 50), (x + 183, 50)], INK, 2, arrow='end')
ch.rep(1, D.save('12-stages', '訓練聊天模型的三個階段。階段 1 預訓練：讀海量文字，學會接話，結果是什麼都會接，但不聽指令。階段 2 微調：看問答範例，學會怎麼回答，結果是會像助理一樣答，但品質不穩。階段 3 人類回饋：人幫回答排序，學會怎樣算好，結果是答得有禮貌、會拒絕、較少胡說'))
D = Dia(560, 270, 13)
D.box(10, 10, 70, 34, '問題', fill=SOFT).arrow(82, 27, 118, 27, INK, 2).box(120, 10, 110, 34, '聊天模型', fill=SKY, bold=True).arrow(232, 27, 268, 27, INK, 2).box(270, 10, 180, 34, '回答 1、2、3、4', fill=GREYF)
D.arrow(360, 46, 360, 66, INK, 2).box(260, 68, 200, 34, '人類排序：3 > 1 > 4 > 2', fill=PINK).arrow(360, 104, 360, 124, INK, 2).box(280, 126, 160, 34, '獎勵模型學分數', fill=LILAC, bold=True)
D.box(10, 196, 170, 40, '聊天模型產生新回答', fill=SKY).arrow(182, 216, 218, 216, INK, 2).box(220, 196, 130, 40, '獎勵模型打分', fill=LILAC).arrow(352, 216, 388, 216, INK, 2).box(390, 196, 160, 40, '分高的接法被強化', fill=MINT)
D.line([(360, 160), (360, 178), (285, 178), (285, 194)], INK, 1.8, arrow='end').line([(470, 236), (470, 250), (95, 250), (95, 239)], RED, 1.8, '5 4', arrow='end').text(282, 265, '一直重複', RED, 12)
ch.rep(3, D.save('12-rlhf', '人類回饋的訓練迴圈：聊天模型對一個問題產生 1、2、3、4 四個回答，人類排序成 3 大於 1 大於 4 大於 2；獎勵模型從這些排序學會打分數。之後聊天模型產生新回答，交給獎勵模型打分，分數高的接法被強化，然後一直重複'))
ch.rep(4, arch('12-rag', 'RAG 的流程：使用者提出問題；把問題變成向量；在資料庫裡找最相似的幾段文字；把這些資料和問題組成前文，寫成「以下是相關資料，請根據資料回答」；語言模型接話，得到回答', [N('使用者問題', SOFT), N('把問題變成向量（第 10 章的 embedding）', SKY), N('在資料庫裡找最相似的幾段文字（第 10 章的相似度搜尋）', PINK), N('前文 = 「以下是相關資料：…… 請根據資料回答：問題」', GREYF), N('語言模型接話 → 回答', MINT, bold=True)], w=500))
ch.save()

ch = Chapter(B, '13-AI的限制與安全')
ch.rep(1, arch('13-adv', '製造對抗樣本：原圖 x 交給模型，模型說是 9，信心 0.79。接著算損失對每個像素的斜率，把每個像素朝斜率的正負號方向只動 0.15，得到對抗樣本；再交給同一個模型，它卻說是 3，信心 0.24', [N('原圖 x', SOFT, br=[('模型', '「9」信心 0.79', MINT)], e='算「損失對每個像素的斜率」'), N('x + 0.15 × 斜率的正負號\n（每個像素只動 0.15）', GREYF), N('對抗樣本', PINK, bold=True, br=[('模型', '「3」信心 0.24', PINK)])], w=520))
ch.save()
