#!/usr/bin/env python3
"""《AI 的數學》的圖。用法：python3 ai-math/figs/part1.py [--apply]"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / 'tools'))
from figlib import *

ch = Chapter('ai-math', '04-一條線的預測')
P = XY((0, 56), (0, 34), 440, 280, xt=[10, 20, 30, 40, 50], yt=[6, 12, 18, 24, 30], xl='步數', yl='距離（公尺）', fs=12)
for x in (10, 20, 30, 40, 50):
    P.pt(x, x * 0.6, f'({x}, {x * 0.6:g})', BLUE, dx=-8, dy=-8, anchor='end', bold=False)
ch.rep(4, P.save('04-points', '五筆資料畫在方格紙上，橫軸是步數，縱軸是距離：10 步 6 公尺、20 步 12 公尺、30 步 18 公尺、40 步 24 公尺、50 步 30 公尺，五個點排成一條斜線') + '\n\n' + LAB('oneweight'))
ch.save()
