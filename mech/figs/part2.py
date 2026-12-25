#!/usr/bin/env python3
"""《動手玩機構》第 8–13 章與附錄的圖。用法：python3 mech/figs/part2.py [--apply]"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from common import *


def fusion_ui():
    D = Dia(520, 300, 12)
    D.box(10, 10, 500, 280, r=6, fill='#f6f8fa')
    D.box(10, 10, 500, 44, r=6, fill='#d0d7de').text(20, 28, '工具列：實體｜曲面｜網格｜鈑金｜公用程式', anchor='start', bold=True).text(20, 46, '建立 ▾　修改 ▾　組合 ▾　構造 ▾　檢查 ▾　插入 ▾', GREY, 11, 'start')
    D.box(10, 54, 120, 190, r=0, fill='#fff').text(20, 74, '瀏覽器', anchor='start', bold=True)
    for i, s in enumerate(['▸ 文件設定', '▸ 原點', '▸ 本體', '▸ 草圖']):
        D.text(22, 98 + i * 22, s, GREY, 12, 'start')
    D.text(300, 150, '畫布（3D 視圖）', GREY, 15).box(438, 66, 56, 46, '上\n前　右', fill='#fff', r=4, fs=11).text(466, 128, '視角方塊', GREY, 11)
    D.line([(170, 220), (170, 180)], BLUE, 2, arrow='end').line([(170, 220), (210, 220)], RED, 2, arrow='end').line([(170, 220), (196, 200)], GREEN, 2, arrow='end').text(170, 174, 'Z', BLUE).text(218, 224, 'X', RED).text(204, 198, 'Y', GREEN)
    D.box(10, 244, 500, 46, r=6, fill='#d0d7de').text(20, 262, '時間軸：每個操作一格，可以回去改', anchor='start', bold=True)
    for i, s in enumerate(['草圖1', '拉伸1', '草圖2', '切除1', '圓角1']):
        D.box(20 + i * 60, 268, 54, 18, s, fill='#fff', r=3, fs=11, sw=1)
    return D


# ---------------------------------------------------------------- 第 8 章
ch = Chapter('mech', '08-Fusion360入門')
ch.rep(1, fusion_ui().save('08-ui', 'Fusion 360 的畫面：最上面是工具列，左邊是瀏覽器，中間是 3D 畫布（右上角有視角方塊），最下面是時間軸'))
D = Dia(460, 264, 13)
o = (200, 160)
D.path(f'M{o[0]} {o[1]}l150 0l-70 60l-150 0z', GREY, 1, '#dafbe1').path(f'M{o[0]} {o[1]}l0 -120l150 0l0 120z', GREY, 1, '#ddf4ff').path(f'M{o[0]} {o[1]}l0 -120l-70 60l0 120z', GREY, 1, '#fff8c5')
D.line([o, (o[0], 20)], BLUE, 3, arrow='end').line([o, (o[0] + 170, o[1])], GREEN, 3, arrow='end').line([o, (o[0] - 86, o[1] + 74)], RED, 3, arrow='end')
D.text(o[0] + 10, 22, 'Z（往上）', BLUE, anchor='start', bold=True).text(o[0] + 176, o[1] + 5, 'Y（往後）', GREEN, anchor='start', bold=True).text(o[0] - 94, o[1] + 90, 'X（往右）', RED, bold=True)
D.text(278, 100, 'YZ 平面', BLUE).text(278, 118, '（側面，像一面牆）', GREY, 11).text(240, 196, 'XY 平面（地板，列印板）', GREEN).text(150, 120, 'XZ', '#bf8700').text(150, 138, '（正面）', GREY, 11)
ch.rep(2, D.save('08-axes', '三條軸和三個平面：X 往右、Y 往後、Z 往上。XY 平面是地板，也就是列印板；XZ 平面是正面的牆；YZ 平面是側面的牆'))
D = Dia(520, 150, 13)
for i, t in enumerate(('① 選平面', '② 畫草圖', '③ 給尺寸', '④ 拉伸')):
    D.text(65 + i * 130, 20, t, bold=True)
    if i < 3:
        D.arrow(118 + i * 130, 80, 142 + i * 130, 80, INK, 2.5)
D.path('M20 100l60 0l30 -40l-60 0z', GREY, 1.5, '#dafbe1').text(65, 86, 'XY', GREY)
D.box(165, 50, 60, 50, r=0, fill='none', c=BLUE, sw=2.5).text(195, 124, '藍線：還沒定', BLUE, 12)
D.box(295, 50, 60, 50, r=0, fill='none', sw=2.5).text(325, 44, '60').text(362, 80, '25', anchor='start').text(325, 124, '黑線：定了', GREY, 12)
D.path('M425 110h60v-40h-60zM425 70l20 -24h60l-20 24M485 110l20 -24v-40', INK, 2, '#ffd8a8').text(455, 134, '變成立體', GREY, 12)
ch.rep(3, D.save('08-steps', '建模的四個步驟：選一個平面、在上面畫草圖、標上尺寸讓藍線變黑線、把草圖拉伸成立體'))
D = Dia(520, 180, 13)
def ab(x, y, kind):
    A = f'M{x} {y}h60v60h-60z'
    B = f'M{x+30} {y+30}h60v60h-60z'
    if kind == 0:
        D.path(A, INK, 2, '#ddf4ff').path(B, INK, 2, '#ffd8a8').text(x + 12, y + 18, 'A').text(x + 78, y + 82, 'B')
    elif kind == 1:
        D.path(f'M{x} {y}h60v30h30v60h-60v-30h-30z', INK, 2, '#dafbe1')
    elif kind == 2:
        D.path(f'M{x} {y}h60v30h-30v30h-30z', INK, 2, '#ddf4ff')
    else:
        D.path(A, GREY, 1, 'none', '4 3').path(B, GREY, 1, 'none', '4 3').path(f'M{x+30} {y+30}h30v30h-30z', INK, 2, '#d8b9ff')
for i, (t, s) in enumerate((('原本', 'A 和 B 重疊'), ('接合（Join）', 'A ＋ B 黏成一塊'), ('切除（Cut）', 'A 挖掉 B 的形狀'), ('相交（Intersect）', '只留重疊的部分'))):
    ab(24 + i * 128, 44, i); D.text(69 + i * 128, 24, t, bold=True).text(69 + i * 128, 164, s, GREY, 12)
ch.rep(4, D.save('08-boolean', '兩個實體重疊時的三種處理：接合是把 A 和 B 黏成一塊；切除是從 A 挖掉 B 的形狀；相交是只留下兩個重疊的部分'))
D = Dia(520, 160, 13)
for i, (t, s) in enumerate((('原來的邊', ''), ('圓角（Fillet）', '邊變成圓弧'), ('倒角（Chamfer）', '邊切成 45° 斜面'), ('抽殼（Shell）', '實心變成空心盒'))):
    x = 30 + i * 126
    D.text(x + 40, 22, t, bold=True).text(x + 40, 140, s, GREY, 12)
    if i == 0:
        D.box(x, 44, 80, 70, r=0, fill=PLA)
    elif i == 1:
        D.box(x, 44, 80, 70, r=18, fill=PLA)
    elif i == 2:
        D.path(f'M{x+16} 44h48l16 16v38l-16 16h-48l-16 -16v-38z', INK, 2, PLA)
    else:
        D.box(x, 44, 80, 70, r=0, fill=PLA).path(f'M{x+10} 44h60v60h-60z', INK, 1.5, '#fff').text(x + 40, 80, '空的', GREY, 12)
ch.rep(5, D.save('08-modify', '三種修飾：圓角把邊變成圓弧；倒角把邊切成 45 度斜面；抽殼把實心的塊挖成薄壁的空盒'))
D = Dia(520, 240, 12)
D.text(120, 18, '側視（從右邊看）', bold=True).text(400, 18, '俯視（從上面看）', bold=True)
D.box(40, 180, 180, 14, r=0, fill=PLA).box(40, 158, 12, 22, r=0, fill=PLA).line([(150, 180), (176, 40)], '#57606a', 8).line([(66, 176), (150, 56)], BLUE, 5)
D.text(100, 60, '手機', BLUE, bold=True).text(186, 60, '背板（80 高）', anchor='start').text(16, 150, '前唇', anchor='start').text(16, 166, '10 高', anchor='start').text(226, 192, '底座 6 厚', anchor='start')
D.line([(40, 212), (220, 212)], GREY, 1.5, arrow='both').text(130, 228, '90', GREY)
D.box(320, 40, 160, 160, r=4, fill=PLA).box(320, 176, 160, 24, r=0, fill='#f0a860')
for i, (y, s) in enumerate(((60, '槽 3（65）'), (100, '槽 2（50）'), (140, '槽 1（35）'))):
    D.box(340, y, 120, 8, r=2, fill='#fff', sw=1.5).text(400, y + 26, s, GREY)
D.text(400, 193, '前唇', '#fff').line([(320, 216), (480, 216)], GREY, 1.5, arrow='both').text(400, 232, '80', GREY)
ch.rep(6, D.save('08-stand', '手機架：側視圖是一塊底座，前面有一道擋住手機的前唇，背板斜插在底座的槽裡；俯視圖可以看到底座上三條不同位置的插槽'))
ch.save()

# ---------------------------------------------------------------- 第 9 章
ch = Chapter('mech', '09-Fusion360參數化與裝配')
D = Dia(520, 210, 13)
items = [('水平', lambda x, y: D.line([(x - 30, y), (x + 30, y)], INK, 3)), ('垂直', lambda x, y: D.line([(x, y - 26), (x, y + 26)], INK, 3)),
         ('相切', lambda x, y: D.line([(x - 34, y - 18), (x + 10, y - 18)], INK, 3).circle(x + 10, y, 18, fill='none', sw=3)),
         ('相等', lambda x, y: D.line([(x - 34, y - 8), (x - 4, y - 8)], INK, 3).line([(x + 4, y + 8), (x + 34, y + 8)], INK, 3)),
         ('同心', lambda x, y: D.circle(x, y, 22, fill='none', sw=3).circle(x, y, 10, fill='none', sw=3)), ('重合', lambda x, y: D.line([(x - 30, y), (x + 30, y)], INK, 3).dot(x, y, RED, 6))]
subs = ['', '', '線剛好擦過圓', '兩條線一樣長', '兩個圓同圓心', '點黏在線上']
for i, (name, draw) in enumerate(items):
    x, y = 90 + (i % 3) * 170, 40 + (i // 3) * 104
    draw(x, y); D.text(x, y + 44, name, bold=True)
    if subs[i]:
        D.text(x, y + 60, subs[i], GREY, 11)
ch.rep(1, D.save('09-constraints', '六種常用的草圖約束：水平、垂直、相切（線剛好擦過圓）、相等（兩條線一樣長）、同心（兩個圓同圓心）、重合（點黏在線上）'))
D = Dia(520, 200, 13)
D.text(130, 20, '草圖（XZ 平面）', bold=True).text(390, 20, '旋轉 360° 之後', bold=True)
D.line([(80, 34), (80, 176)], RED, 1.5, dash='7 4 2 4').text(74, 110, '軸線', RED, anchor='end')
D.path('M80 60h40v50h36v50h-76z', INK, 2, PLA).text(180, 186, '只畫右半邊，左邊靠著軸線', GREY, 12)
D.path('M350 60h80v50h36v50h-152v-50h36z', INK, 2, PLA).raw('<ellipse cx="390" cy="60" rx="40" ry="8" fill="#ffe8cc" stroke="#1f2328" stroke-width="2"/>')
D.text(476, 88, '← 輪轂', anchor='start', fs=12).text(476, 140, '← 輪盤', anchor='start', fs=12).arrow(210, 110, 290, 110, INK, 2.5)
ch.rep(2, D.save('09-revolve', '旋轉：只畫半邊的輪廓和一條軸線，讓輪廓繞軸線轉一圈，就得到左右對稱的立體，例如輪子'))
D = Dia(520, 150, 13)
D.text(60, 20, '斷面（一個圓）', bold=True).text(230, 20, '路徑（一條曲線）', bold=True).text(420, 20, '掃掠結果', bold=True)
D.circle(60, 80, 16, fill=PLA).text(130, 86, '＋', fs=20).path('M180 120V70a30 30 0 0 1 30 -30h70', BLUE, 2.5).arrow(310, 80, 346, 80, INK, 2.5)
D.path('M380 124V70a30 30 0 0 1 30 -30h70', '#f0a860', 16).path('M380 124V70a30 30 0 0 1 30 -30h70', '#ffe8cc', 8).text(430, 140, '像一根彎管', GREY, 12)
ch.rep(3, D.save('09-sweep', '掃掠：畫一個斷面（例如圓）和一條路徑，讓斷面沿著路徑走，就得到彎管這種形狀'))
D = Dia(500, 230, 13)
gear(D, 170, 100, 80, 20, STEEL); gear(D, 290, 100, 40, 10, SOFT, rot=math.pi / 10)
D.circle(170, 100, 80, RED, 'none', 1.2).circle(290, 100, 40, RED, 'none', 1.2)
D.text(170, 76, '20 齒', bold=True).text(170, 134, 'd ＝ 40').text(290, 82, '10 齒', bold=True).text(290, 126, 'd ＝ 20', fs=12)
D.line([(170, 196), (290, 196)], BLUE, 1.5, arrow='both').text(230, 216, '中心距 a ＝ 20 ＋ 10 ＝ 30', BLUE, bold=True).line([(170, 100), (170, 196)], BLUE, 1, dash='3 3').line([(290, 100), (290, 196)], BLUE, 1, dash='3 3')
D.text(400, 60, '紅色的圓是節圓，', RED, 12, 'start').text(400, 78, '兩個節圓剛好相切', RED, 12, 'start')
ch.rep(4, D.save('09-pitch', '兩個互咬的齒輪：模數 2，20 齒的節圓直徑 40、10 齒的節圓直徑 20，兩個節圓剛好相切，所以中心距是半徑相加 20 加 10 等於 30'))
ch.save()

# ---------------------------------------------------------------- 第 10 章
ch = Chapter('mech', '10-為列印而設計')
def layers(D, x, y, w, h, n, vertical=False, c='#f0a860'):
    for i in range(n):
        if vertical:
            D.box(x + i * w / n, y, w / n - 1, h, r=1, fill=c, sw=0.6)
        else:
            D.box(x, y + i * h / n, w, h / n - 1, r=1, fill=c, sw=0.6)
D = Dia(520, 230, 13)
D.text(130, 18, '掛鉤站著印', bold=True).text(130, 36, '層線水平，橫過鉤子根部', GREY, 12).text(390, 18, '掛鉤躺著印', bold=True).text(390, 36, '層線沿著鉤子的輪廓走', GREY, 12)
layers(D, 60, 110, 140, 70, 7); layers(D, 60, 60, 44, 50, 5)
D.arrow(140, 70, 140, 104, RED, 3).text(150, 78, '耳機往下拉', RED, anchor='start').text(150, 96, '層被撕開 → 斷', RED, anchor='start', bold=True)
layers(D, 330, 60, 140, 120, 14, vertical=True)
D.path('M330 60h140v120h-140zM374 60v50h96', INK, 0.1).text(480, 120, '', GREY)
D.line([(40, 184), (220, 184)], INK, 3).line([(310, 184), (490, 184)], INK, 3).text(130, 204, '列印板', GREY, 12).text(400, 204, '每一條線都從頭連到尾 → 拉不斷', GREEN, bold=True)
ch.rep(4, D.save('10-orientation', '同一個掛鉤兩種擺法：站著印，層線橫過鉤子的根部，耳機往下拉時層和層之間被撕開；躺著印，每一層都沿著鉤子的輪廓連續走，不容易斷'))
D = Dia(500, 160, 13)
D.text(120, 20, '沒有倒角', bold=True).text(370, 20, '底邊倒角 0.5 mm', bold=True)
D.path('M70 40V106L56 120H184L170 106V40', INK, 2.5, PLA).path('M320 40V106L332 120H408L420 106V40', INK, 2.5, PLA)
D.line([(40, 122), (200, 122)], INK, 3).line([(290, 122), (450, 122)], INK, 3).text(120, 146, '第一層被壓寬（大象腳）', RED, 12).text(370, 146, '壓寬的部分剛好補回來，底邊是直的', GREEN, 12)
ch.rep(5, D.save('10-elephant', '大象腳：第一層被噴嘴壓扁往外擠，底邊凸出一圈；事先在底邊做 0.5 毫米的倒角，擠出來的部分剛好補回來'))
D = Dia(520, 190, 13)
D.text(110, 20, '正圓孔（躺著印）', bold=True).text(340, 20, '淚滴孔', bold=True)
D.box(50, 36, 120, 120, r=4, fill=PLA).circle(110, 100, 34, fill='#fff').dot(110, 100, INK, 3).text(180, 60, '← 頂部懸空，', RED, anchor='start', fs=12).text(180, 76, '　會垂下來', RED, anchor='start', fs=12)
D.box(280, 36, 120, 120, r=4, fill=PLA).path('M340 52L364 76A34 34 0 1 1 316 76z', INK, 2, '#fff').dot(340, 100, INK, 3).text(410, 60, '← 尖頂，', GREEN, anchor='start', fs=12).text(410, 76, '　兩邊各 45°', GREEN, anchor='start', fs=12)
ch.rep(6, D.save('10-teardrop', '水平方向的孔：正圓孔的頂部是懸空的，會垂下來；淚滴孔把頂部改成兩邊各 45 度的尖頂，不用支撐也印得出來') +
       '\n\nFusion 360 畫法：圓，加上圓心正上方 r × 1.41 處的一個點，再從那個點畫兩條和圓相切的線，把圓頂的弧修剪掉。')
D = Dia(460, 190, 13)
D.text(110, 20, '有懸空的凸耳', bold=True).text(340, 20, '下面加 45° 倒角', bold=True)
D.path('M60 40h40v40h70v40h-70v50h-40z', INK, 2, PLA).path('M290 40h40v40h70v40h-30l-40 40v10h-40z', INK, 2, PLA)
D.text(140, 140, '↑ 下面是空的', RED, 12).text(340, 182, '45° 斜面一層一層撐上去', GREEN, 12)
ch.rep(7, D.save('10-chamfer', '水平伸出去的凸耳下面是懸空的；在下面加一個 45 度的斜面，每一層都只比下一層多伸出一點點，就不需要支撐') + '\n\n' + LAB('overhang'))
D = Dia(520, 200, 12)
D.text(140, 18, '俯視', bold=True).text(410, 18, '後牆（從後面看）', bold=True)
D.box(30, 34, 220, 110, r=3, fill=PLA).box(38, 42, 98, 94, r=2, fill='#fff').box(144, 42, 98, 94, r=2, fill='#fff').text(87, 86, '格 1').text(87, 104, '47', GREY).text(193, 86, '格 2').text(193, 104, '47', GREY)
D.line([(30, 160), (250, 160)], GREY, 1.5, arrow='both').text(140, 176, '100', GREY).line([(264, 34), (264, 144)], GREY, 1.5, arrow='both').text(272, 94, '60', GREY, anchor='start')
D.box(320, 40, 180, 90, r=3, fill=PLA).path('M410 62L424 76A20 20 0 1 1 396 76z', INK, 2, '#fff').text(410, 150, '淚滴孔，尖頂朝上', GREY)
D.text(140, 194, '前牆頂部正中間有一個 Ø 16 的半圓手指缺口', GREY)
ch.rep(8, D.save('10-box', '桌上收納盒：俯視是 100 乘 60 的盒子，中間一道隔板分成兩格，每格寬 47；後牆上有一個尖頂朝上的淚滴形掛孔'))
D = Dia(520, 260, 12)
D.text(90, 18, 'L 形角鐵（側視）', bold=True).path('M40 30h14v70h56v14h-70z', INK, 2, PLA).text(28, 70, '50', GREY, anchor='end').text(84, 130, '50', GREY).text(118, 110, '厚 4', GREY, anchor='start').text(150, 60, '兩腳各 50 mm，厚 4 mm，', GREY, anchor='start').text(150, 78, '寬 20 mm（往紙面裡面）', GREY, anchor='start')
for i, (t, sub1, sub2) in enumerate((('方向 A：側躺', '高 20 mm ＝ 100 層', '零懸空'), ('方向 B：一腳平放', '高 50 mm ＝ 250 層', '零懸空'), ('方向 C：角朝上', '高約 35 mm', '兩腳剛好 45°'))):
    x = 30 + i * 170
    D.text(x + 70, 160, t, bold=True).line([(x, 224), (x + 140, 224)], INK, 3).text(x + 70, 240, sub1, GREY).text(x + 70, 256, sub2, GREY)
D.path('M40 204h14v6h56v14h-70z', INK, 2, PLA).text(100, 196, '（L 的 20 mm 寬面朝下）', GREY, 11) if False else None
D.path('M60 180h80v14h-66v30h-14z', INK, 2, PLA).path('M250 174h14v36h50v14h-64z', INK, 2, PLA).path('M440 180l40 40l-8 4l-32 -32l-32 32l-8 -4z', INK, 2, PLA)
ch.rep(9, D.save('10-bracket', 'L 形角鐵的三種列印方向：A 側躺，高度最矮、沒有懸空；B 一腳平放一腳站立，沒有懸空但比較高；C 把直角朝上，兩腳都剛好 45 度，底面只有兩條邊貼著列印板'))
ch.save()

# ---------------------------------------------------------------- 第 11 章
ch = Chapter('mech', '11-切片與列印')
D = Dia(520, 170, 13)
D.text(70, 20, '3D 模型', bold=True).text(250, 20, '切片', bold=True).text(420, 20, 'G-code（節錄）', bold=True)
D.path('M30 130h80v-50l-40 -40l-40 40z', INK, 2, PLA).arrow(128, 90, 170, 90, INK, 2.5).arrow(320, 90, 350, 90, INK, 2.5)
for i in range(9):
    w = 80 if i < 5 else 80 - (i - 4) * 18
    D.box(250 - w / 2, 122 - i * 10, w, 7, r=1, fill='#f0a860', sw=0.8)
D.text(250, 150, '每一層一片', GREY, 12)
for i, s in enumerate(['G1 X10 Y10 E0.5', 'G1 X30 Y10 E1.2', 'G1 X30 Y30 E1.9', 'M104 S220', '…']):
    D.raw(f'<text x="362" y="{52 + i*20}" font-size="12" font-family="ui-monospace,Menlo,monospace" fill="{INK}">{s}</text>')
D.text(446, 112, '← 噴嘴 220°C', GREY, 11, 'start')
ch.rep(1, D.save('11-slice', '切片軟體做的事：把 3D 模型切成一層一層的薄片，再把每一層要走的路徑寫成 G-code 指令'))
D = Dia(480, 200, 13)
D.box(40, 20, 300, 150, r=4, fill='#f0a860').box(52, 32, 276, 126, r=3, fill='#ffd8a8').box(64, 44, 252, 102, r=2, fill='#fff')
for i in range(-6, 14):
    D.line([(64 + max(0, i * 20), 44 + max(0, -i * 20)), (min(316, 64 + i * 20 + 102), min(146, 44 + (316 - 64 - i * 20)))], '#f0a860', 1.5) if False else None
for i in range(0, 13):
    x = 64 + i * 21
    D.line([(x, 44), (min(316, x + 102), 44 + min(102, 316 - x))], '#f0a860', 1.5).line([(x, 146), (min(316, x + 102), 146 - min(102, 316 - x))], '#f0a860', 1.5)
D.text(350, 30, '← 外壁第 1 圈', anchor='start').text(350, 52, '← 外壁第 2 圈', anchor='start').text(350, 100, '← 填充（例如 15%）', anchor='start').text(190, 190, '零件的一層剖面（俯視）', GREY)
ch.rep(2, D.save('11-infill', '零件一層的剖面：最外面是兩圈實心的外壁，裡面不是實心的，只用稀疏的格子狀填充撐住'))
D = Dia(520, 200, 13)
D.text(130, 20, '一般支撐（Normal）', bold=True).text(390, 20, '樹狀支撐（Tree）', bold=True)
D.box(50, 40, 160, 40, '模型', fill=PLA).box(310, 40, 160, 40, '模型', fill=PLA).line([(30, 160), (230, 160)], INK, 3).line([(290, 160), (490, 160)], INK, 3)
for i in range(6):
    D.line([(64 + i * 26, 82), (64 + i * 26, 158)], BLUE, 3)
for x in (330, 360, 390, 420, 450):
    D.line([(x, 82), (390, 128)], BLUE, 2.5)
D.line([(390, 128), (390, 158)], BLUE, 5).text(130, 182, '一排柱子，拆下來留一大片痕跡', GREY, 12).text(390, 182, '像樹枝，接觸點少、省料、好拆', GREY, 12)
ch.rep(3, D.save('11-support', '兩種支撐：一般支撐是一整排柱子頂住模型，拆下來會留一大片痕跡；樹狀支撐像樹枝從一根主幹分叉出去，接觸點少、省料、比較好拆'))
D = Dia(520, 150, 13)
for i, (t, s1, s2, c) in enumerate((('噴嘴太高', '線是圓的、', '沒黏住', RED), ('剛剛好', '線扁平、', '彼此剛好貼合', GREEN), ('噴嘴太低', '料被刮掉、', '噴嘴可能堵', RED))):
    x = 30 + i * 170
    D.text(x + 65, 20, t, c, bold=True).line([(x, 80), (x + 130, 80)], INK, 3).text(x + 65, 108, s1, GREY, 12).text(x + 65, 126, s2, GREY, 12)
    for k in range(5):
        if i == 0:
            D.circle(x + 20 + k * 24, 68, 8, fill='#f0a860', sw=1)
        elif i == 1:
            D.box(x + 6 + k * 24, 68, 24, 11, r=5, fill='#f0a860', sw=1)
        else:
            D.box(x + 6 + k * 24, 75, 24, 4, r=1, fill='#f0a860', sw=0.6)
ch.rep(4, D.save('11-first-layer', '第一層的三種情況：噴嘴太高，擠出來的線還是圓的，沒有黏住；剛剛好，線被壓扁，一條貼著一條；噴嘴太低，料被刮掉，噴嘴可能堵住'))
ch.save()

# ---------------------------------------------------------------- 第 12 章
ch = Chapter('mech', '12-會動的3D列印')
D = Dia(520, 230, 13)
D.text(260, 18, '一體成型的鉸鏈（沿著轉軸切開看）', bold=True)
for i, (s, f) in enumerate((('盒', PLA), ('蓋', '#c8e1ff'), ('盒', PLA), ('蓋', '#c8e1ff'), ('盒', PLA))):
    D.box(60 + i * 84, 40, 64, 40, s, fill=f)
    if i < 4:
        D.line([(126 + i * 84, 96), (142 + i * 84, 96)], RED, 1.5, arrow='both')
D.text(260, 116, '每一節之間留 0.4 mm 的水平間隙', RED, 12)
D.box(170, 136, 180, 70, r=6, fill='#c8e1ff').box(186, 152, 148, 38, r=19, fill='#fff').box(194, 158, 132, 26, '銷', r=13, fill=PLA)
D.text(360, 150, '← 外筒（蓋子的）', anchor='start', fs=12).text(360, 176, '← 銷（盒子的），外徑比筒的', anchor='start', fs=12).text(360, 192, '　內徑小 0.8 mm', anchor='start', fs=12).text(160, 176, '每一節裡面：', anchor='end')
ch.rep(1, D.save('12-hinge', '一體成型的鉸鏈：盒子和蓋子的節一段一段交錯排列，節和節之間留 0.4 毫米的間隙；每一節裡面是銷套在筒裡，銷的外徑比筒的內徑小 0.8 毫米'))
D = Dia(420, 130, 13)
D.circle(80, 60, 30, fill=PLA).path('M250 22L276 48A30 30 0 1 1 224 48z', INK, 2, PLA)
D.text(80, 114, '正圓：上方懸空，會黏住', RED, 12).text(250, 114, '水滴：上方 45°，不用支撐', GREEN, 12)
ch.rep(2, D.save('12-pin', '銷的斷面：正圓的上半部是懸空的，印的時候會和外筒黏在一起；改成水滴形，上方是 45 度的尖頂，就不用支撐'))
D = Dia(500, 150, 13)
D.box(20, 60, 60, 60, r=4, fill=PLA).path('M80 78H380V60h18l14 18v14H80z', INK, 2, PLA)
D.text(230, 72, '樑：厚 t、長 L', GREY).text(400, 46, '鉤子：斜面進、直角擋', anchor='end', fs=12)
D.text(250, 134, '建議：t ＝ 1.0–1.5 mm，L ≥ 8 × t，鉤子高 0.8–1.0 mm', GREY, 12)
ch.rep(3, D.save('12-snap', '塑膠卡扣的側視圖：一根薄薄的樑，末端有一個鉤子，鉤子一面是斜面（方便推進去），另一面是直角（擋住不退出來）'))
D = Dia(520, 210, 12)
D.text(140, 18, 'SG90 俯視（含耳朵）', bold=True).text(410, 18, '側視', bold=True)
D.box(30, 60, 220, 50, r=3, fill='#3b82f6').box(64, 60, 152, 50, r=0, fill='#2563eb', sw=1).circle(46, 85, 5, fill='#fff').circle(234, 85, 5, fill='#fff').circle(100, 85, 12, fill='#fff')
D.text(140, 90, '本體', '#fff').text(20, 50, '耳朵', anchor='start').line([(64, 126), (216, 126)], GREY, 1.5, arrow='both').text(140, 142, '本體長約 23', GREY).line([(30, 156), (250, 156)], GREY, 1.5, arrow='both').text(140, 172, '含耳朵約 32.5', GREY)
D.box(350, 70, 110, 100, r=3, fill='#3b82f6').box(334, 90, 142, 8, r=0, fill='#2563eb', sw=1).box(376, 44, 36, 26, r=3, fill='#fff').text(420, 60, '← 齒輪箱和輸出軸', anchor='start', fs=11)
D.line([(488, 70), (488, 170)], GREY, 1.5, arrow='both').text(410, 186, '本體高約 22.5', GREY, 11)
D.text(260, 200, '本體寬約 12.5；耳朵孔距約 28、孔徑約 2（用自己的游標卡尺再量一次）', GREY, 11)
ch.rep(4, D.save('12-sg90', 'SG90 伺服馬達的外型：俯視是長方形本體，兩端各有一片帶孔的耳朵，本體長約 23 毫米、含耳朵約 32.5 毫米；側視可以看到上面凸出來的齒輪箱和輸出軸，本體高約 22.5 毫米') +
       '\n\n輸出軸不在本體正中間，而是偏向其中一端。設計安裝座之前，請用游標卡尺量你手上那一顆。')
D = Dia(520, 210, 13)
gear(D, 250, 70, 34, 12, SOFT, 'A'); gear(D, 250, 138, 34, 12, '#c8e1ff', 'B', rot=math.pi / 12)
bar(D, (250, 70), (60, 50)); bar(D, (250, 138), (60, 158))
spin(D, 250, 70, 46, True); 
D.text(60, 36, '指 A', bold=True).text(60, 182, '指 B', bold=True).text(310, 60, '← 伺服舵臂帶動齒輪 A', anchor='start').text(310, 146, '← 齒輪 B 跟著轉（方向相反）', anchor='start')
D.text(260, 200, '伺服轉 30° → 齒輪 A 轉 30° → 齒輪 B 反向轉 30° → 兩指同時合起來', GREY, 12)
ch.rep(5, D.save('12-gripper', '手爪的俯視圖：兩個互咬的齒輪各接一根手指。伺服馬達帶動齒輪 A，齒輪 B 跟著反方向轉，兩根手指就同時張開或合起來'))
ch.save()

# ---------------------------------------------------------------- 第 13 章
ch = Chapter('mech', '13-專題')
ch.rep(1, flowloop('13-flow', ['問題', '量測', '設計', '製作', '測試', '報告'], (4, 2), '測試不過就回頭改設計：第 1 輪 → 第 2 輪 → 第 3 輪', '做專題的流程：問題、量測、設計、製作、測試、報告；測試不過就回到設計，一輪一輪改'))
ch.rep(2, '| 零件 | 腳位 | 接到 |\n|---|---|---|\n| 電位器 1（底座） | 左腳／中腳／右腳 | 5V／A0／GND |\n| 電位器 2（手臂） | 左腳／中腳／右腳 | 5V／A1／GND |\n| SG90 #1（底座旋轉） | 橘（訊號）／紅（5V）／棕（GND） | D9／電池盒 ＋／電池盒 － |\n| SG90 #2（手臂上下） | 橘（訊號）／紅（5V）／棕（GND） | D10／電池盒 ＋／電池盒 － |\n\n- **電池盒 － 一定要接到 Arduino GND（共地）。**\n- Arduino 由 USB 供電。')
ch.save()

# ---------------------------------------------------------------- 附錄
ch = Chapter('mech', 'appendix-C')
ch.rep(1, '![Fusion 360 的畫面：最上面是工具列，左邊是瀏覽器，中間是 3D 畫布，最下面是時間軸](images/08-ui.svg)')
D = Dia(520, 110, 13)
D.line([(40, 24), (480, 24)], INK, 2, arrow='both').text(40, 16, '可以改', GREEN, anchor='start', bold=True).text(480, 16, '只能印', RED, anchor='end', bold=True)
for i, (a, b) in enumerate((('F3D', '時間軸'), ('STEP', '幾何'), ('3MF', '網格＋設定'), ('STL', '網格'))):
    D.box(30 + i * 122, 44, 96, 50, a + '\n（' + b + '）', fill=SOFT, bold=False)
ch.rep(2, D.save('c-formats', '四種檔案格式由左到右越來越難修改：F3D 保留完整時間軸，STEP 只有幾何形狀，3MF 是網格加上列印設定，STL 只有網格'))
ch.save()
ch = Chapter('mech', 'appendix-D')
ch.rep(1, '![兩級齒輪組：每一級 3 倍，合起來 9 倍](images/02-compound.svg)')
ch.save()
