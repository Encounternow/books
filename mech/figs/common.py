"""《動手玩機構》畫圖用的小零件：齒輪、桿、關節、固定端。"""
import sys, pathlib, math
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / 'tools'))
from figlib import *

STEEL, SOFT, WOOD, SKY, PLA = '#d0d7de', '#fff8c5', '#e8d3a2', '#ddf4ff', '#ffd8a8'


def gear(D, cx, cy, r, n, fill=STEEL, label='', c=INK, hub=True, rot=0.0):
    """齒輪：節圓半徑 r、n 齒"""
    pts, h = [], max(2.5, min(r * 0.16, math.pi * r / n * 0.55))
    for i in range(n):
        for f, rr in ((0.0, r - h), (0.2, r + h), (0.5, r + h), (0.7, r - h)):
            a = rot + (i + f) / n * 2 * math.pi
            pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    D.path('M' + 'L'.join(f'{x:.1f} {y:.1f}' for x, y in pts) + 'z', c, 1.8, fill)
    if hub:
        D.circle(cx, cy, max(3, r * 0.12), c, '#fff', 1.5)
    if label:
        D.text(cx, cy + r * 0.45 + 5 if hub else cy + 5, label, fs=13, bold=True)
    return D


def spin(D, cx, cy, r, cw=True, c=RED):
    """轉向箭頭：畫在齒輪外面的一段弧"""
    a0, a1 = (-2.3, -0.9) if cw else (-0.85, -2.25)
    p = [(cx + r * math.cos(a0 + (a1 - a0) * i / 12), cy + r * math.sin(a0 + (a1 - a0) * i / 12)) for i in range(13)]
    return D.line(p, c, 2.2, arrow='end')


def ground(D, x, y, w=36):
    D.line([(x - w / 2, y), (x + w / 2, y)], INK, 2.5)
    for i in range(int(w // 7) + 1):
        D.line([(x - w / 2 + i * 7, y), (x - w / 2 + i * 7 - 6, y + 8)], INK, 1.2)
    return D


def joint(D, x, y, name='', dx=0, dy=-12, r=6):
    D.circle(x, y, r, INK, '#fff', 2.2)
    if name:
        D.text(x + dx, y + dy, name, bold=True)
    return D


def bar(D, a, b, c='#7a4a21', w=7):
    return D.raw(f'<line x1="{a[0]}" y1="{a[1]}" x2="{b[0]}" y2="{b[1]}" stroke="{c}" stroke-width="{w}" stroke-linecap="round"/>')


def flowloop(name, steps, back, back_text, alt, sub=None):
    D = Dia(520, 130 if sub else 120, 14)
    n = len(steps)
    w = (500 - (n - 1) * 18) / n
    for i, s in enumerate(steps):
        D.box(10 + i * (w + 18), 20, w, 44 if sub else 40, s + ('\n' + sub[i] if sub else ''), fill=SOFT, bold=not sub, fs=13 if sub else 14)
        if i < n - 1:
            D.line([(10 + i * (w + 18) + w, 40), (10 + (i + 1) * (w + 18), 40)], INK, 2, arrow='end')
    a, b = back
    xa, xb, y0 = 10 + a * (w + 18) + w / 2, 10 + b * (w + 18) + w / 2, 64 if sub else 60
    D.line([(xa, y0), (xa, y0 + 32), (xb, y0 + 32), (xb, y0 + 2)], RED, 2, arrow='end').text((xa + xb) / 2, y0 + 50, back_text, RED, 13)
    return D.save(name, alt)
