#!/usr/bin/env python3
"""《攝影》的圖。用法：python3 photo/figs/part1.py [--apply]"""
import sys, pathlib, math
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / 'tools'))
from figlib import *

SOFT, SKY, PINK, MINT, LILAC, GREYF = '#fff8c5', '#ddf4ff', '#ffd8d3', '#dafbe1', '#ecdcff', '#f6f8fa'
B = 'photo'

ch = Chapter(B, '01-攝影是什麼')
ch.rep(1, arch('01-camera', '相機的構造：光先進鏡頭，鏡頭把光聚在一起，決定拍得多寬；再過光圈，一個可以變大變小的洞，決定讓多少光通過；再過快門，一扇會開關的門，決定讓光進來多久；光落在感光元件上，變成電的訊號；最後處理器把訊號變成一張照片，存進記憶卡', [N('光', SOFT, bold=True), N('鏡頭：把光聚在一起，決定拍得多寬', SKY), N('光圈：一個可以變大變小的洞，決定讓多少光通過', SKY), N('快門：一扇會開關的門，決定讓光進來多久', SKY), N('感光元件：把光變成電的訊號', MINT), N('處理器：把訊號變成一張照片，存進記憶卡', GREYF)], w=460))
ch.save()

ch = Chapter(B, '02-曝光')
ch.sub('### 怎麼決定', LAB('exposure') + '\n\n### 怎麼決定')
ch.save()

ch = Chapter(B, '03-測光與直方圖')
P = XY((0, 255), (0, 1.15), 460, 230, xt=[], yt=[], xl='', yl='數量', fs=12, grid=False)
h = lambda x: math.exp(-((x - 120) / 48) ** 2 / 2)
P.fill(h, 0, 255, '#8b949e').fn(h, INK, 0, 255, sw=1.5)
P.defs += '<linearGradient id="bw"><stop offset="0" stop-color="#000"/><stop offset="1" stop-color="#fff"/></linearGradient>'
P.raw(f'<rect x="{P.X(0)}" y="{P.Y(0) + 6}" width="{P.X(255) - P.X(0)}" height="10" fill="url(#bw)" stroke="#24292f"/>')
P.text(P.X(0), P.Y(0) + 32, '黑', fs=12).text(P.X(127), P.Y(0) + 32, '中間', fs=12).text(P.X(255), P.Y(0) + 32, '白', fs=12)
ch.rep(1, P.save('03-histogram', '直方圖：橫軸是亮度，最左邊是純黑，最右邊是純白；縱軸是這個亮度的像素有多少。這一張的山在中間，兩邊都沒有碰到邊緣，表示曝光正常') + '\n\n' + LAB('histogram'))
ch.save()

ch = Chapter(B, '09-構圖')
D = Dia(420, 290, 13)
D.box(30, 20, 360, 240, r=0, fill=GREYF, sw=2.5)
for i in (1, 2):
    D.line([(30 + i * 120, 20), (30 + i * 120, 260)], GREY, 1.5).line([(30, 20 + i * 80), (390, 20 + i * 80)], GREY, 1.5)
for i in (1, 2):
    for j in (1, 2):
        D.circle(30 + i * 120, 20 + j * 80, 9, RED, '#fff', 3)
D.text(210, 282, '四個紅圈是交叉點：把主角放在其中一個上面', RED, 12)
ch.rep(1, D.save('09-thirds', '三分法的格線：兩條橫線、兩條直線把畫面分成九格，四個交叉點用紅圈標出來，主角適合放在其中一個交叉點上') + '\n\n' + LAB('thirds'))
ch.save()

ch = Chapter(B, '16-近拍與商品')
D = Dia(480, 300, 13)
D.box(120, 10, 240, 26, '窗戶（沒有陽光直射）', fill=SKY, bold=True)
for x in (170, 240, 310):
    D.line([(x, 38), (x, 118)], '#f2cc60', 3, arrow='end')
D.text(372, 80, '光從這裡來', ORANGE, 12, 'start').box(150, 122, 180, 56, r=6, fill=GREYF).text(240, 142, '背景紙', GREY, 11).circle(240, 158, 14, fill=PINK).text(240, 196, '被拍的東西', bold=True)
for x in (190, 240, 290):
    D.line([(x, 248), (x, 206)], '#f2cc60', 2, '5 4', arrow='end')
D.box(140, 250, 200, 22, '白色的板子（立在窗戶的對面）', fill='#fff', fs=12).text(352, 232, '光被彈回來，', GREY, 12, 'start').text(352, 248, '補亮暗的那一面', GREY, 12, 'start')
D.box(20, 134, 70, 36, '相機', fill=SOFT, bold=True).arrow(92, 152, 146, 152, INK, 2.2).text(60, 190, '在側面，和光的', GREY, 11).text(60, 204, '方向約成直角', GREY, 11)
ch.rep(1, D.save('16-window', '窗光拍商品的配置，從上面看：窗戶在上方，沒有陽光直射，光從這裡往下照；被拍的東西放在中間的背景紙上；窗戶對面立一塊白色的板子，把光彈回來補亮暗的那一面；相機在側面，和光的方向大約成直角'))
ch.save()

ch = Chapter(B, '17-後製')
P = XY((0, 1), (0, 1), 330, 310, xt=[0, 1], yt=[0, 1], xl='原本的亮度', yl='調整後的亮度', fs=12, xf=lambda v: '暗' if v == 0 else '亮', yf=lambda v: '暗' if v == 0 else '亮')
P.seg((0, 0), (1, 1), GREY, 2, '6 4').fn(lambda x: x + 0.16 * math.sin(2 * math.pi * (x - 0.5)) * -1 if False else (0.5 + 0.5 * math.tanh(3.2 * (x - 0.5)) / math.tanh(1.6)), BLUE, 0, 1)
P.lab(0.52, 0.42, '虛線：沒有改變', GREY, fs=11).lab(0.05, 0.86, 'S 形：亮的更亮、暗的更暗', BLUE, fs=11)
ch.rep(1, P.save('17-curve', '曲線工具：橫軸是原本的亮度，縱軸是調整後的亮度。虛線是一條 45 度的斜直線，表示沒有改變；藍色的 S 形曲線把亮的地方拉得更亮、暗的地方壓得更暗，對比變強') + '\n\n' + LAB('curve'))
ch.save()

ch = Chapter(B, '18-整理備份輸出')
ch.rep(1, flowv('18-workflow', '拍完之後的固定流程：匯入，把檔案從記憶卡複製到電腦；備份，立刻複製第二份到另一個地方；確認兩份都完整，才把記憶卡格式化；挑選，刪掉廢片、標出好的；加上關鍵字和說明；處理選出來的那些；最後輸出、分享', ['拍完', '匯入：把檔案從記憶卡複製到電腦', '備份：立刻複製第二份到另一個地方', '確認兩份都完整，才把記憶卡格式化', '挑選：刪掉廢片，標出好的', '加上關鍵字和說明', '處理選出來的那些', '輸出、分享'], w=420, bh=32, gap=12, fs=13))
ch.save()
