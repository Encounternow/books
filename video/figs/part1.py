#!/usr/bin/env python3
"""《影片》的圖。用法：python3 video/figs/part1.py [--apply]"""
import sys, pathlib, math, random
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / 'tools'))
from figlib import *

SOFT, SKY, PINK, MINT, LILAC, GREYF = '#fff8c5', '#ddf4ff', '#ffd8d3', '#dafbe1', '#ecdcff', '#f6f8fa'
B = 'video'

def face(D, x, y, c=INK):
    D.circle(x, y, 22, fill=SOFT).circle(x + 6, y - 5, 2.5, fill=INK).line([(x + 4, y + 9), (x + 14, y + 8)], INK, 2).line([(x + 30, y), (x + 70, y)], c, 2.5, arrow='end')

ch = Chapter(B, '07-景別與角度')
D = Dia(540, 190, 13)
for i, (t, fx, col, note) in enumerate((('好：他看向右邊，右邊有空間', 80, GREEN, '視線前面留白'), ('不好：臉貼著他看的那一邊', 190, RED, '看起來像撞牆'))):
    x = 10 + i * 270
    D.text(x + 125, 20, t, col, bold=True).box(x, 32, 250, 140, r=0, fill=SKY if i == 0 else PINK, sw=2.5)
    face(D, x + fx - (0 if i == 0 else 20), 102, col)
    D.text(x + (180 if i == 0 else 60), 150, note, GREY, 11)
ch.rep(1, D.save('07-leadroom', '視線空間的兩個畫面。好的：人在畫面左邊、看向右邊，右邊留了很多空間。不好的：人在畫面右邊、也看向右邊，臉幾乎貼著畫面邊緣，看起來像撞牆') + '\n\n' + LAB('leadroom'))
ch.save()

ch = Chapter(B, '17-調色')
random.seed(4)
P = XY((0, 100), (0, 100), 460, 260, xt=[], yt=[0, 50, 100], xl='畫面的左 → 右', yl='亮度', fs=12)
for x in range(2, 100, 2):
    base = 55 + 25 * math.sin(x / 16) + (30 if 18 < x < 34 else 0) - (40 if 60 < x < 70 else 0)
    for k in range(14):
        y = max(0, min(100, base + random.gauss(0, 14)))
        P.dot(P.X(x), P.Y(y), '#3fb950', 1.8)
P.seg((0, 100), (100, 100), RED, 1.2, '4 3').seg((0, 0), (100, 0), RED, 1.2, '4 3')
for x, y, t, c in ((36, 97, '← 碰到頂：死白', RED), (72, 12, '← 碰到底：死黑', RED), (2, 40, '臉通常在中間偏上', INK)):
    P.box(P.X(x), P.Y(y), tw(t, 11) + 10, 18, t, fill='#fff', sw=0, fs=11, tc=c, r=3)
ch.rep(2, P.save('17-waveform', '波形圖：橫軸對應畫面的左到右，縱軸是亮度，底部是黑、頂部是白。綠點是畫面上每一直行的像素亮度。有一段綠點擠在最上面碰到頂，那裡是死白；有一段掉到最下面碰到底，那裡是死黑；臉的亮度通常落在中間偏上'))
ch.save()

def ui(name, alt, rows, w=540):
    hh = sum(r[0] for r in rows) + 20
    D = Dia(w, hh, 12)
    y = 10
    for rh, cells in rows:
        x = 10
        for cw, t, c in cells:
            D.box(x, y, cw * (w - 20), rh, t, r=3, fill=c, fs=12)
            x += cw * (w - 20)
        y += rh
    return D.save(name, alt)

ch = Chapter(B, '21-DaVinci-Resolve')
ch.rep(1, ui('21-edit', 'DaVinci Resolve 的 Edit 頁版面：最上面一排由左到右是 Media Pool、Source Viewer、Timeline Viewer、Inspector；中間一條是工具列，有選取、修剪、刀片、吸附、連結；下面是時間軸，由上到下是 V2、V1 兩條影像軌和 A1、A2 兩條聲音軌，A2 放音樂；最底下是切換頁面的按鈕 Media、Cut、Edit、Color、Deliver', [(70, [(0.2, 'Media Pool\n素材', SOFT), (0.3, 'Source Viewer\n看素材', GREYF), (0.3, 'Timeline Viewer\n看時間軸', GREYF), (0.2, 'Inspector\n調參數', SKY)]), (28, [(1, '工具列：A 選取　T 修剪　B 刀片　…　snap 吸附　link 連結', MINT)]), (26, [(0.1, 'V2', GREYF), (0.9, '', '#fff')]), (26, [(0.1, 'V1', GREYF), (0.2, 'clip', '#b6e3ff'), (0.2, 'clip', '#b6e3ff'), (0.35, 'clip', '#b6e3ff'), (0.15, '', '#fff')]), (26, [(0.1, 'A1', GREYF), (0.2, 'clip', '#aceebb'), (0.2, 'clip', '#aceebb'), (0.35, 'clip', '#aceebb'), (0.15, '', '#fff')]), (26, [(0.1, 'A2', GREYF), (0.75, 'music', '#d2a8ff'), (0.15, '', '#fff')]), (28, [(1, 'Media　Cut　【Edit】　…　Color　Deliver', SOFT)])]))
ch.rep(2, ui('21-color', 'DaVinci Resolve 的 Color 頁版面：最上面一排是 Gallery、Viewer、Nodes；中間一條是每個鏡頭一張的縮圖；最下面一排是 Color Wheels，包含 Lift、Gamma、Gain，旁邊是 Curves 和 Windows，最右邊是 Scopes', [(80, [(0.2, 'Gallery\n存下來的樣子', SOFT), (0.5, 'Viewer\n看畫面', GREYF), (0.3, 'Nodes\n節點', SKY)]), (30, [(1, '縮圖列：每個鏡頭一張', MINT)]), (70, [(0.45, 'Color Wheels\nLift　Gamma　Gain', PINK), (0.25, 'Curves\nWindows', LILAC), (0.3, 'Scopes\n示波器', GREYF)])]))
ch.save()
