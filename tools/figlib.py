#!/usr/bin/env python3
"""書架共用的畫圖工具：把電路圖、波形圖、示波器畫面、方塊圖畫成 SVG。

每本書的 figs/*.py 會用到這裡的東西：
  Chapter   讀章節、把第 k 個沒有語言標記的 ``` 區塊換成圖或互動元件
  sch       電路圖（用 schemdraw 畫標準符號）
  Plot      座標圖／波形圖
  Scope     示波器畫面（10×8 格）
  Dia       自由畫：方塊、箭頭、文字
需要：pip install schemdraw
"""
import re, math, subprocess, pathlib, html
import schemdraw, schemdraw.elements as elm, schemdraw.logic as logic

schemdraw.use('svg')
ROOT = pathlib.Path(__file__).resolve().parent.parent
FONT = "-apple-system,'PingFang TC','Noto Sans TC','Microsoft JhengHei',sans-serif"
INK, RED, BLUE, GREEN, ORANGE, GREY, YEL, PURPLE = ('#1f2328', '#d1242f', '#0969da', '#1a7f37',
                                                    '#bc4c00', '#6e7781', '#bf8700', '#8250df')
esc = html.escape


def tw(s, fs):
    """估計文字寬度：全形字算 1 個字高，其他算 0.58"""
    return sum(fs if ord(c) > 0x2E7F else fs * 0.58 for c in s)


# ---------------------------------------------------------------- 章節替換
GRID_H = re.compile(r'^\s+a\s+b\s+c\s+d\s+e\s*$')
GRID_R = re.compile(r'^\s*(\d+|⋮)\s+(\S.*)$')


class Chapter:
    def __init__(self, book, stem):
        self.book, self.stem = book, stem
        self.path = ROOT / book / 'src' / (stem + '.md')
        self.img = ROOT / book / 'src' / 'images'
        self.img.mkdir(exist_ok=True)
        # 永遠從「還沒換圖」的版本開始，重跑幾次結果都一樣
        base = subprocess.run(['git', '-C', str(ROOT), 'show', f'{BASE}:{book}/src/{stem}.md'],
                              capture_output=True, text=True, check=True).stdout
        self.L = base.split('\n')
        self.bs = []
        i = 0
        while i < len(self.L):
            m = re.match(r'^(\s*)```(\w*)\s*$', self.L[i])
            if m:
                j = i + 1
                while not re.match(r'^\s*```\s*$', self.L[j]):
                    j += 1
                if m.group(2) in ('', 'text'):
                    self.bs.append((i, j))
                i = j
            i += 1
        self.reps = {}
        self.subs = []
        global CUR
        CUR = self

    def block(self, k):
        i, j = self.bs[k - 1]
        return self.L[i + 1:j]

    def rep(self, k, md, rest=True):
        """把第 k 個區塊換成 md；rest=True 時，區塊後半的麵包板格子與說明自動轉成表格和條列"""
        top, tail = split(self.block(k))
        extra = convert_rest(tail) if (rest and tail) else ''
        self.reps[k] = (md.strip('\n') + ('\n\n' + extra if extra else '')).strip('\n')

    def after(self, k, md):
        """在第 k 個區塊後面加東西（區塊本身不動，或已經 rep 過）"""
        i, j = self.bs[k - 1]
        cur = self.reps.get(k)
        if cur is None:
            cur = '\n'.join(self.L[i:j + 1])
        self.reps[k] = cur + '\n\n' + md.strip('\n')

    def sub(self, old, new):
        """改正文裡的一句話（必須剛好出現一次）"""
        self.subs.append((old, new))

    def save(self):
        out, pos = [], 0
        for k, (i, j) in enumerate(self.bs, 1):
            if k in self.reps:
                out += self.L[pos:i] + self.reps[k].split('\n')
                pos = j + 1
        out += self.L[pos:]
        t = '\n'.join(out)
        for a, b in self.subs:
            assert t.count(a) == 1, (self.stem, a, t.count(a))
            t = t.replace(a, b)
        import sys
        if '--apply' in sys.argv:      # 不加 --apply 只重畫圖，不動章節文字
            self.path.write_text(t, encoding='utf8')
        print(f'{self.stem}: 換了 {len(self.reps)}/{len(self.bs)} 個區塊' + ('' if '--apply' in sys.argv else '（只重畫圖）'))


BASE = '8c2e509'   # 換圖之前的最後一個 commit：圖的產生程式永遠從這一版的文字開始換
CUR = None


class _Book:
    """新寫的書沒有舊章節要換圖，只要知道圖存在哪"""
    def __init__(self, book):
        self.book = book
        self.img = ROOT / book / 'src' / 'images'
        self.img.mkdir(parents=True, exist_ok=True)


def setbook(book):
    """figs 腳本開頭呼叫一次：之後 save() 的圖都存到 <book>/src/images/"""
    global CUR
    CUR = _Book(book)


def split(lines):
    for n, l in enumerate(lines):
        if re.match(r'^\s*麵包板', l) or GRID_H.match(l) or re.match(r'^\s*說明：', l) or re.match(r'^\s*[＋+]軌', l):
            top = lines[:n]
            while top and not top[-1].strip():
                top.pop()
            return top, lines[n:]
    return lines, []


def convert_rest(lines):
    """麵包板文字格子 → Markdown 表格；• 說明 → 條列；其他行 → 段落"""
    out, rows, bul = [], [], []

    def flush_rows():
        if rows:
            if all(r.rstrip().endswith('|  |') for r in rows):      # 沒有任何說明就不要那一欄
                out.append('| 列 | a | b | c | d | e |\n|:-:|:-:|:-:|:-:|:-:|:-:|\n' + '\n'.join(r.rstrip()[:-4].rstrip() + ' |' for r in rows))
            else:
                out.append('| 列 | a | b | c | d | e | 說明 |\n|:-:|:-:|:-:|:-:|:-:|:-:|---|\n' + '\n'.join(rows))
            rows.clear()

    def flush_bul():
        if bul:
            out.append('\n'.join('- ' + b for b in bul))
            bul.clear()
    for l in lines:
        s = l.strip()
        if not s:
            continue
        if GRID_H.match(l):
            flush_bul()
            continue
        m = GRID_R.match(l)
        if m:
            flush_bul()
            body, _, note = m.group(2).partition('←')
            cells = body.split()
            if m.group(1) == '⋮':
                rows.append('| ⋮ |  |  |  |  |  | ' + note.strip() + ' |')
                continue
            if len(cells) == 5:
                cells = ['' if c == '○' else ('↕' if c == '│' else c) for c in cells]
                rows.append(f'| {m.group(1)} | ' + ' | '.join(cells) + f' | {note.strip()} |')
                continue
            raise ValueError('看不懂的麵包板列：' + l)
        flush_rows()
        if s.startswith('•'):
            bul.append(s[1:].strip())
        elif bul and l.startswith('     '):
            bul[-1] += s
        elif re.match(r'^[＋+－-]軌', s):
            name, _, note = s.partition('←')
            bul.append(name.split()[0] + '：' + note.strip())
        elif s == '說明：':
            flush_bul()
        else:
            flush_bul()
            out.append(s)
    flush_rows()
    flush_bul()
    return '\n\n'.join(out)


def LAB(name, **kw):
    """互動元件的掛載點（theme/lab.js 會把它畫出來）"""
    attrs = ''.join(f' data-{k}="{esc(str(v))}"' for k, v in kw.items())
    return f'<div class="lab" data-lab="{name}"{attrs}></div>'


def _write(name, svg, alt):
    (CUR.img / f'{name}.svg').write_text(svg, encoding='utf8')
    return f'![{alt}](images/{name}.svg)'


# ---------------------------------------------------------------- 電路圖（schemdraw）
def _fix(svg, scale=1.0):
    """schemdraw 不會量中文字寬：重新算外框，換字型和墨色"""
    m = re.search(r'viewBox="([-\d.e]+) ([-\d.e]+) ([-\d.e]+) ([-\d.e]+)"', svg)
    x0, y0, w, h = map(float, m.groups())
    x1, y1 = x0 + w, y0 + h
    for t in re.finditer(r'<text x="([-\d.e]+)" y="([-\d.e]+)"([^>]*)>(.*?)</text>', svg, flags=re.S):
        x, y, at, body = float(t.group(1)), float(t.group(2)), t.group(3), t.group(4)
        fs = float(re.search(r'font-size="([\d.]+)"', at).group(1))
        anc = re.search(r'text-anchor="(\w+)"', at).group(1)
        lines = re.findall(r'<tspan[^>]*>(.*?)</tspan>', body) or [body]
        wd = max(tw(html.unescape(s), fs) for s in lines)
        lx = x - wd if anc == 'end' else (x - wd / 2 if anc == 'middle' else x)
        x0, x1 = min(x0, lx - 4), max(x1, lx + wd + 4)
        y0, y1 = min(y0, y - fs * 0.8), max(y1, y + fs * (len(lines) + 0.6))
    x0 -= 8; y0 -= 8; x1 += 8; y1 += 8
    w, h = x1 - x0, y1 - y0
    svg = re.sub(r'<svg[^>]*>', f'<svg xmlns="http://www.w3.org/2000/svg" width="{w*scale:.0f}" height="{h*scale:.0f}" '
                 f'viewBox="{x0:.1f} {y0:.1f} {w:.1f} {h:.1f}" font-family="{FONT}">', svg, count=1)
    svg = svg.replace('font-family="sans"', '').replace('stroke:black', f'stroke:{INK}')
    svg = svg.replace('fill="black"', f'fill="{INK}"').replace('fill:black', f'fill:{INK}')
    return svg


def sch(name, build, alt='', unit=2.0, fs=15, scale=1.0):
    d = schemdraw.Drawing(show=False)
    d.config(unit=unit, fontsize=fs, lw=2)
    build(d)
    return _write(name, _fix(d.get_imagedata('svg').decode(), scale), alt)


def _el(e, l, **k):
    """零件加標籤；標籤比零件長就把零件拉長（1 單位大約 36px）"""
    e = e.label(l, **k)
    need = max(tw(x, 15) for x in str(l).split('\n')) / 36 + 0.5
    return e.length(need) if need > 2.0 else e


def R(l='', **k): return _el(elm.Resistor(), l, **k)
def LED(l='LED', color=None, loc='bot'):
    e = _el(elm.LED(), l, loc=loc)
    return e.fill(color) if color else e
def Di(l='', loc='bot'): return _el(elm.Diode(), l, loc=loc)
def C(l='', **k): return _el(elm.Capacitor(), l, **k)
def CP(l='', **k): return _el(elm.Capacitor(polar=True), l, **k)
def BTN(l='按鈕'): return _el(elm.Button(), l)
def SW(l='開關'): return _el(elm.Switch(), l)
def BAT(l=''): return _el(elm.Battery(), l)
def CELL(l=''): return _el(elm.BatteryCell(), l)
def IND(l=''): return _el(elm.Inductor2(), l)
def MOT(l=''): return _el(elm.Motor(), l)
def POT(l=''): return _el(elm.Potentiometer(), l)
def LDR(l='LDR'): return _el(elm.Photoresistor(), l)
def VM(l=''): return elm.MeterV().label(l)
def AM(l=''): return elm.MeterA().label(l)
def BUZ(l='蜂鳴器'): return _el(elm.Speaker(), l)
def W(n=None):
    e = elm.Line()
    return e.length(n) if n else e


def T(d, text, loc='left', at=None, **k):
    """端點：空心圓加文字"""
    e = elm.Dot(open=True).label(text, loc=loc, **k)
    return d.add(e.at(at) if at is not None else e)


def chain(d, *items, direction='right'):
    """一條直線的電路：字串是端點或節點的名字，其餘是零件"""
    out = []
    n = len(items)
    for i, it in enumerate(items):
        if isinstance(it, str):
            loc = 'left' if i == 0 else ('right' if i == n - 1 else 'top')
            if direction == 'down':
                loc = 'top' if i == 0 else ('bot' if i == n - 1 else 'right')
            out.append(T(d, it, loc))
        elif callable(it) and not isinstance(it, elm.Element):
            out.append(it(d))
        else:
            out.append(d.add(getattr(it, direction)()))
    return out


def MET(kind, name):
    """串在線上的電表（kind：'A' 或 'V'），兩端標紅棒、黑棒。給 chain() 用"""
    def f(d):
        L = max(2.6, tw(name, 15) / 36 + 0.6)
        e = d.add((elm.MeterA() if kind == 'A' else elm.MeterV()).right().length(L).label(name))
        d.add(elm.Label().at((e.start.x + 0.5, e.start.y - 0.25)).label('紅棒', loc='bot', color=RED, fontsize=13))
        d.add(elm.Label().at((e.end.x - 0.5, e.end.y - 0.25)).label('黑棒', loc='bot', fontsize=13))
        return e
    return f


def note(d, x, y, text, color=INK, fs=13, loc='bot'):
    return d.add(elm.Label().at((x, y)).label(text, loc=loc, color=color, fontsize=fs))


def par(d, left, branches, right, gap=1.5, lead=0.7):
    """並聯：branches 是幾條支路，每條是零件的清單。回傳每條支路的零件"""
    if left is not None:
        T(d, left, 'left')
    d.add(elm.Line().right().length(lead))
    a = d.here
    n = len(branches)
    out, ends = [], []
    for i, br in enumerate(branches):
        y = a.y + ((n - 1) / 2 - i) * gap
        d.add(elm.Line().at(a).to((a.x, y)))
        out.append([d.add(it.right()) for it in br])
        ends.append(d.here)
    x = max(e.x for e in ends)
    for e in ends:
        if e.x < x:
            d.add(elm.Line().at(e).to((x, e.y)))
        d.add(elm.Line().at((x, e.y)).to((x, a.y)))
    d.add(elm.Dot().at(a)); d.add(elm.Dot().at((x, a.y)))
    d.add(elm.Line().at((x, a.y)).right().length(lead))
    if right is not None:
        T(d, right, 'right')
    return out


def tag(d, x, y, text, color=INK, fs=13, align='left'):
    """放在指定位置的文字，垂直置中在 y；align 決定文字往哪邊長（left：從 x 往右）"""
    return d.add(elm.Label().at((x, y - 0.3)).label(text, halign=align, valign='center', color=color, fontsize=fs))


def lowside(d, pin, rb, load='負載', q='2N2222', vcc='+5V', motor=False, diode=None, fet=False, pulldown=None, gnd='GND', led=None, pre=None):
    """低邊開關：腳位 → 基極電阻 → 電晶體，負載接在集極和電源之間。回傳 dict（Q、負載、各節點）"""
    Q = d.add((elm.NFet() if fet else elm.BjtNpn(circle=True)).label(q, loc='right', ofst=0.15))
    ctrl, top, bot = (Q.gate, Q.drain, Q.source) if fet else (Q.base, Q.collector, Q.emitter)
    o = {'Q': Q}
    gy = bot.y - (2.6 if pulldown else 0.8)
    d.add(elm.Line().at(bot).to((bot.x, gy))); o['gnd'] = (bot.x, gy)
    d.add(elm.Ground().at((bot.x, gy)))
    for n, ln in enumerate(gnd.split('\n')):
        tag(d, bot.x + 0.45, gy - 0.3 - n * 0.45, ln, fs=14)
    at = ctrl
    if pulldown:
        nx = ctrl.x - 2.0                      # 下拉電阻離電晶體遠一點，才看得出是另一條路
        d.add(elm.Line().at(ctrl).to((nx, ctrl.y))); d.add(elm.Dot().at((nx, ctrl.y))); at = (nx, ctrl.y)
        d.add(elm.Resistor().at((nx, ctrl.y)).to((nx, gy)))
        tag(d, nx - 0.4, (ctrl.y + gy) / 2, pulldown, fs=14, align='right')
        d.add(elm.Line().at((nx, gy)).to((bot.x, gy))); d.add(elm.Dot().at((bot.x, gy)))
    o['rb'] = d.add(elm.Resistor().at(at).left().length(2.2).label(rb))
    if pre is not None:
        d.add(pre.left())
    o['pin'] = d.here; T(d, pin, 'left')
    c = (top.x, top.y + 1.0)
    d.add(elm.Line().at(top).to(c)); o['c'] = c
    if led:
        L = d.add(elm.LED().at(c).up().reverse().length(2.0)); tag(d, c[0] + 0.5, c[1] + 1.0, led, fs=14)
        o['load'] = L
        r_ = d.add(elm.Resistor().up().length(2.0)); tag(d, c[0] + 0.5, c[1] + 3.0, load, fs=14)
    else:
        o['load'] = d.add((elm.Motor() if motor else elm.RBox()).at(c).up().length(2.2))
        tag(d, c[0] - 0.75, c[1] + 1.1, load, fs=15, align='right')
    t = (d.here.x, d.here.y); o['t'] = t
    if diode:
        d.add(elm.Dot().at(c)); d.add(elm.Dot().at(t))
        dx = c[0] + 1.9
        d.add(elm.Line().at(c).to((dx, c[1]))); d.add(elm.Diode().at((dx, c[1])).to((dx, t[1]))); d.add(elm.Line().at((dx, t[1])).to(t))
        lines = diode.split('\n')
        for n, ln in enumerate(lines):
            tag(d, dx + 0.45, (c[1] + t[1]) / 2 + (len(lines) - 1) * 0.22 - n * 0.45, ln, fs=13)
    d.add(elm.Line().at(t).up().length(0.5)); d.add(elm.Vdd().label(vcc))
    return o


def probe(d, at, text, dx=-1.6, dy=0.0, color=ORANGE):
    """示波器探棒：箭頭指著一個點，文字在箭頭尾巴那一側"""
    d.add(elm.Arrow().at((at[0] + dx, at[1] + dy)).to(at).color(color))
    tag(d, at[0] + dx + (-0.12 if dx < 0 else 0.12), at[1] + dy, text, color, 13, 'right' if dx < 0 else 'left')


def loop(d, bat, *items, w=None):
    """電池在左邊、零件排在上面的一圈迴路。回傳 (電池, [零件…])"""
    b = d.add(elm.Battery().up().reverse().label(bat, loc='bot'))
    es = [d.add(it.right()) for it in items]
    d.add(elm.Line().down().toy(b.start))
    d.add(elm.Line().left().tox(b.start))
    return b, es


# ---------------------------------------------------------------- 自由畫
class Dia:
    def __init__(self, w, h, fs=15):
        self.w, self.h, self.fs, self.o = w, h, fs, []
        self.defs = ('<defs>' + ''.join(
            f'<marker id="a{i}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="11" markerHeight="11" markerUnits="userSpaceOnUse" '
            f'orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="{c}"/></marker>'
            for i, c in enumerate(COLS)) + '</defs>')

    def raw(self, s):
        self.o.append(s); return self

    def line(self, pts, c=INK, sw=2, dash=None, arrow=None):
        """arrow: None | 'end' | 'both'"""
        a = ''
        if arrow:
            i = COLS.index(c) if c in COLS else 0
            a = f' marker-end="url(#a{i})"' + (f' marker-start="url(#a{i})"' if arrow == 'both' else '')
        p = ' '.join(f'{x:.1f},{y:.1f}' for x, y in pts)
        d = f' stroke-dasharray="{dash}"' if dash else ''
        return self.raw(f'<polyline points="{p}" fill="none" stroke="{c}" stroke-width="{sw}" '
                        f'stroke-linecap="round" stroke-linejoin="round"{d}{a}/>')

    def path(self, dd, c=INK, sw=2, fill='none', dash=None):
        d = f' stroke-dasharray="{dash}"' if dash else ''
        return self.raw(f'<path d="{dd}" fill="{fill}" stroke="{c}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"{d}/>')

    def text(self, x, y, s, c=INK, fs=None, anchor='middle', bold=False):
        fs = fs or self.fs
        b = ' font-weight="700"' if bold else ''
        for n, ln in enumerate(str(s).split('\n')):
            self.raw(f'<text x="{x:.1f}" y="{y + n*fs*1.3:.1f}" font-size="{fs}" text-anchor="{anchor}" fill="{c}"{b}>{esc(ln)}</text>')
        return self

    def box(self, x, y, w, h, s='', c=INK, fill='#fff', fs=None, r=8, sw=2, tc=None, bold=False):
        self.raw(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{c}" stroke-width="{sw}"/>')
        if s:
            fs = fs or self.fs
            n = len(str(s).split('\n'))
            self.text(x + w / 2, y + h / 2 + fs * 0.36 - (n - 1) * fs * 0.65, s, tc or INK, fs, bold=bold)
        return self

    def arrow(self, x1, y1, x2, y2, c=INK, sw=2.5, label='', dx=0, dy=-8, fs=None, anchor='middle'):
        """力或方向的箭頭，label 放在箭頭中間偏移 (dx, dy)"""
        self.line([(x1, y1), (x2, y2)], c, sw, arrow='end')
        if label:
            self.text((x1 + x2) / 2 + dx, (y1 + y2) / 2 + dy, label, c, fs or self.fs - 1, anchor)
        return self

    def circle(self, x, y, r, c=INK, fill='#fff', sw=2):
        return self.raw(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{c}" stroke-width="{sw}"/>')

    def dot(self, x, y, c=INK, r=4):
        return self.raw(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>')

    def svg(self):
        return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.w}" height="{self.h}" viewBox="0 0 {self.w} {self.h}" '
                f'font-family="{FONT}">{self.defs}' + ''.join(self.o) + '</svg>')

    def save(self, name, alt):
        return _write(name, self.svg(), alt)


COLS = [INK, RED, BLUE, GREEN, ORANGE, GREY, YEL, PURPLE]


# ---------------------------------------------------------------- 座標圖／波形
class Plot(Dia):
    """一張或幾張上下疊的座標圖。每一格用資料座標畫。
    p = Plot([(標題, y 範圍, y 刻度), …], xr=(0,10), xl='時間')"""

    def __init__(self, panels, xr=(0, 10), xl='時間', w=520, ph=120, left=58, right=24, fs=14, xt=None):
        self.panels, self.xr, self.left, self.ph = panels, xr, left, ph
        self.pw = w - left - right
        self.tops = []
        y = 12
        for title, yr, yt in panels:
            if title:
                y += 22
            self.tops.append(y)
            y += ph + 22
        super().__init__(w, y + (34 if xt else 6), fs)
        for n, (title, yr, yt) in enumerate(panels):
            t = self.tops[n]
            if title:
                self.text(left - 44, t - 10, title, fs=fs, anchor='start', bold=True)
            for v, lab in yt:
                yy = self.Y(n, v)
                self.line([(left - 5, yy), (left, yy)], GREY, 1.5)
                self.text(left - 9, yy + fs * 0.35, lab, GREY, fs - 1, 'end')
                if v != yr[0]:
                    self.line([(left, yy), (left + self.pw, yy)], '#d8dee4', 1, dash='3 4')
            self.line([(left, t - 4), (left, t + ph), (left + self.pw + 8, t + ph)], GREY, 1.5)
            self.text(left + self.pw + 10, t + ph + (36 if (xt and n == len(panels) - 1) else 16), xl, GREY, fs - 1, 'end')
        if xt:
            for v, lab in xt:
                xx = self.X(v)
                t = self.tops[-1] + ph
                self.line([(xx, t), (xx, t + 5)], GREY, 1.5)
                self.text(xx, t + 19, lab, GREY, fs - 1)

    def X(self, x):
        return self.left + (x - self.xr[0]) / (self.xr[1] - self.xr[0]) * self.pw

    def Y(self, n, y):
        lo, hi = self.panels[n][1]
        return self.tops[n] + self.ph - (y - lo) / (hi - lo) * self.ph

    def curve(self, n, pts, c=BLUE, sw=2.5, dash=None):
        return self.line([(self.X(x), self.Y(n, y)) for x, y in pts], c, sw, dash)

    def fn(self, n, f, c=BLUE, a=None, b=None, steps=160, sw=2.5):
        a = self.xr[0] if a is None else a
        b = self.xr[1] if b is None else b
        return self.curve(n, [(a + (b - a) * i / steps, f(a + (b - a) * i / steps)) for i in range(steps + 1)], c, sw)

    def note(self, n, x, y, s, c=INK, anchor='start', fs=None):
        return self.text(self.X(x), self.Y(n, y), s, c, fs or self.fs - 1, anchor)

    def dots(self, n, pts, c=BLUE, r=4.5):
        for x, y in pts:
            self.dot(self.X(x), self.Y(n, y), c, r)
        return self

    def span(self, n, x1, x2, y, s, c=INK):
        """◄──► 標一段時間"""
        yy = self.Y(n, y)
        self.line([(self.X(x1) + 1, yy), (self.X(x2) - 1, yy)], c, 1.5, arrow='both')
        if y < 0:      # 畫在 0 以下的時候，字放箭頭右邊，才不會壓到橫軸
            return self.text(self.X(x2) + 8, yy + self.fs * 0.35, s, c, self.fs - 1, 'start')
        return self.text((self.X(x1) + self.X(x2)) / 2, yy + self.fs + 3, s, c, self.fs - 1)

    def mark(self, n, x, y, s, dx=0, dy=-28, c=RED, anchor='middle'):
        """箭頭指著一個點"""
        X, Y = self.X(x), self.Y(n, y)
        self.line([(X + dx, Y + dy), (X + dx * 0.15, Y + dy * 0.15)], c, 1.5, arrow='end')
        return self.text(X + dx, Y + dy - 5 if dy < 0 else Y + dy + self.fs, s, c, self.fs - 1, anchor)


def square(t0, t1, period, hi=5, lo=0, duty=0.5, phase=0, start_hi=None):
    """方波的折線點"""
    pts, t = [], t0
    k = math.floor((t0 - phase) / period)
    while True:
        a = phase + k * period
        b = a + period * duty
        c = a + period
        for (s, e, v) in ((a, b, hi), (b, c, lo)):
            s2, e2 = max(s, t0), min(e, t1)
            if e2 > s2:
                pts += [(s2, v), (e2, v)]
        if c >= t1:
            break
        k += 1
    return pts


# ---------------------------------------------------------------- 示波器畫面
class Scope(Dia):
    """10×8 格的示波器畫面。座標用「格」：x 0–10、y 以畫面中央為 0，往上為正（−4 到 +4）"""

    def __init__(self, header, w=520, div=46, fs=13, footer=None):
        self.div = div
        self.gx = (w - div * 10) / 2
        self.gy = 34
        super().__init__(w, self.gy + div * 8 + 14, fs)
        self.box(self.gx - 8, 6, div * 10 + 16, self.gy + div * 8 + 2, r=10, fill='#0d1117', c='#30363d')
        self.text(self.gx, 25, header, '#e6edf3', fs, 'start')
        for i in range(11):
            self.line([(self.gx + i * div, self.gy), (self.gx + i * div, self.gy + 8 * div)], '#30363d' if i % 5 else '#484f58', 1)
        for j in range(9):
            self.line([(self.gx, self.gy + j * div), (self.gx + 10 * div, self.gy + j * div)], '#30363d' if j != 4 else '#484f58', 1)

    def P(self, x, y):
        return (self.gx + x * self.div, self.gy + (4 - y) * self.div)

    def trace(self, pts, c='#f2cc60', zero=None, label='1'):
        """zero：0V 基準線的 y（格），畫左邊的小三角"""
        self.line([self.P(x, y) for x, y in pts], c, 2.5)
        if zero is not None:
            x, y = self.P(0, zero)
            self.path(f'M{x-14} {y-7}L{x-2} {y}L{x-14} {y+7}z', c, 1, c)
            self.text(x - 22, y + 5, label, c, 13, 'end', True)
        return self

    def fn(self, f, c='#f2cc60', zero=None, label='1', steps=300):
        return self.trace([(10 * i / steps, f(10 * i / steps)) for i in range(steps + 1)], c, zero, label)

    def note(self, x, y, s, c='#e6edf3', anchor='start', fs=None):
        X, Y = self.P(x, y)
        return self.text(X, Y, s, c, fs or self.fs, anchor)

    def span(self, x1, x2, y, s, c='#e6edf3'):
        a, b = self.P(x1, y), self.P(x2, y)
        self.line([(a[0] + 1, a[1]), (b[0] - 1, b[1])], c, 1.5, arrow=None)
        for (px, py), sgn in ((a, 1), (b, -1)):
            self.path(f'M{px} {py}l{6*sgn} -4v8z', c, 1, c)
        return self.text((a[0] + b[0]) / 2, a[1] + self.fs + 4, s, c, self.fs)


# ---------------------------------------------------------------- 數線、坐標平面（數學類的書用）
def numline(D, y, lo, hi, x0=40, x1=None, labels=None, step=1, c=INK, fs=13):
    """畫一條數線，回傳把數字換成 x 座標的函式。labels：{數值: 文字}，不給就標整數"""
    x1 = x1 or D.w - 40
    X = lambda v: x0 + (v - lo) / (hi - lo) * (x1 - x0)
    D.line([(x0 - 22, y), (x1 + 22, y)], c, 2, arrow='both')
    v = lo
    while v <= hi + 1e-9:
        D.line([(X(v), y - 6), (X(v), y + 6)], c, 2)
        s = labels.get(v) if labels is not None else (str(int(v)) if v >= 0 else '−' + str(int(-v)))
        if s:
            D.text(X(v), y + 24, s, c, fs)
        v += step
    return X


class Plane(Dia):
    """坐標平面：Plane(xr=(-3, 4), yr=(-3, 5), u=36)。P(x, y) 把坐標換成畫面位置"""

    def __init__(self, xr, yr, u=36, fs=13, grid=True, xl='x', yl='y', ticks=True, pad=34):
        self.xr, self.yr, self.u, self.pad = xr, yr, u, pad
        super().__init__((xr[1] - xr[0]) * u + pad * 2, (yr[1] - yr[0]) * u + pad * 2, fs)
        if grid:
            for i in range(int(xr[0]), int(xr[1]) + 1):
                self.line([self.P(i, yr[0]), self.P(i, yr[1])], '#e6e9ed', 1)
            for j in range(int(yr[0]), int(yr[1]) + 1):
                self.line([self.P(xr[0], j), self.P(xr[1], j)], '#e6e9ed', 1)
        ox, oy = max(xr[0], min(xr[1], 0)), max(yr[0], min(yr[1], 0))
        self.line([self.P(xr[0] - 0.3, oy), self.P(xr[1] + 0.45, oy)], INK, 1.8, arrow='end')
        self.line([self.P(ox, yr[0] - 0.3), self.P(ox, yr[1] + 0.45)], INK, 1.8, arrow='end')
        a, b = self.P(xr[1] + 0.45, oy), self.P(ox, yr[1] + 0.45)
        self.text(a[0] + 4, a[1] + 16, xl, fs=fs).text(b[0] + 14, b[1] + 6, yl, fs=fs)
        if ticks:
            for i in range(int(xr[0]), int(xr[1]) + 1):
                if i:
                    p = self.P(i, oy); self.line([(p[0], p[1] - 3), (p[0], p[1] + 3)], INK, 1.5).text(p[0], p[1] + 17, str(i) if i > 0 else '−' + str(-i), GREY, fs - 2)
            for j in range(int(yr[0]), int(yr[1]) + 1):
                if j:
                    p = self.P(ox, j); self.line([(p[0] - 3, p[1]), (p[0] + 3, p[1])], INK, 1.5).text(p[0] - 8, p[1] + 4, str(j) if j > 0 else '−' + str(-j), GREY, fs - 2, 'end')
            p = self.P(ox, oy); self.text(p[0] - 8, p[1] + 16, 'O', GREY, fs - 2, 'end')

    def P(self, x, y):
        return (self.pad + (x - self.xr[0]) * self.u, self.pad + (self.yr[1] - y) * self.u)

    def pt(self, x, y, label='', c=RED, dx=8, dy=-8, anchor='start', r=5):
        p = self.P(x, y)
        self.dot(p[0], p[1], c, r)
        if label:
            self.text(p[0] + dx, p[1] + dy, label, c, self.fs, anchor, True)
        return self

    def seg(self, a, b, c=BLUE, sw=2.5, dash=None, arrow=None):
        return self.line([self.P(*a), self.P(*b)], c, sw, dash, arrow)

    def poly(self, pts, c=INK, fill='none', sw=2):
        return self.path('M' + 'L'.join(f'{self.P(x, y)[0]:.1f} {self.P(x, y)[1]:.1f}' for x, y in pts) + 'z', c, sw, fill)


class XY(Dia):
    """函數圖：x、y 各自的比例。XY((-1, 5), (-4, 7), xt=[...], yt=[...])
    fn 畫曲線（超出範圍會被裁掉）、fill 塗面積、pt 標點、lab 寫字、seg 畫線段。"""

    def __init__(self, xr, yr, w=460, h=280, xt=None, yt=None, xl='x', yl='y', fs=13, left=50, right=34, top=26, bottom=38,
                 grid=True, xf=None, yf=None, yaxis=True):
        super().__init__(w, h, fs)
        self.xr, self.yr, self.m = xr, yr, (left, right, top, bottom)
        self.pw, self.phh = w - left - right, h - top - bottom
        self.defs += f'<clipPath id="pa"><rect x="{left}" y="{top - 2}" width="{self.pw}" height="{self.phh + 4}"/></clipPath>'
        fmt = lambda v: (str(int(v)) if float(v).is_integer() else f'{v:g}').replace('-', '−')
        xf, yf = xf or fmt, yf or fmt
        xt = xt if xt is not None else [v for v in range(math.ceil(xr[0]), math.floor(xr[1]) + 1)]
        yt = yt if yt is not None else [v for v in range(math.ceil(yr[0]), math.floor(yr[1]) + 1)]
        self.ay = self.Y(min(max(0, yr[0]), yr[1]))          # x 軸畫在 y = 0（範圍外就貼邊）
        self.ax = self.X(min(max(0, xr[0]), xr[1]))
        if grid:
            for v in xt:
                self.line([(self.X(v), top), (self.X(v), top + self.phh)], '#eceff2', 1)
            for v in yt:
                self.line([(left, self.Y(v)), (left + self.pw, self.Y(v))], '#eceff2', 1)
        self.line([(left - 6, self.ay), (left + self.pw + 14, self.ay)], INK, 1.8, arrow='end')
        if yaxis:
            self.line([(self.ax, top + self.phh + 6), (self.ax, top - 14)], INK, 1.8, arrow='end')
        for v in xt:
            if abs(self.X(v) - self.ax) > 1 or self.ay > top + self.phh - 1:
                self.line([(self.X(v), self.ay - 3), (self.X(v), self.ay + 3)], INK, 1.4)
                self.text(self.X(v), self.ay + 17, xf(v), GREY, fs - 1)
        for v in yt:
            if abs(self.Y(v) - self.ay) > 1 or self.ax < left + 1:
                self.line([(self.ax - 3, self.Y(v)), (self.ax + 3, self.Y(v))], INK, 1.4)
                self.text(self.ax - 7, self.Y(v) + 4, yf(v), GREY, fs - 1, 'end')
        if len(xl) > 1:                                   # 長的軸名放在刻度數字下面中間，才不會蓋到最後一個數字
            self.text(left + self.pw / 2, h - 5, xl, fs=fs)
        else:
            self.text(left + self.pw + 16, self.ay + 18, xl, fs=fs, anchor='end')
        self.text((self.ax if yaxis else left) + 8, top - 10, yl, fs=fs, anchor='start')

    def X(self, x):
        return self.m[0] + (x - self.xr[0]) / (self.xr[1] - self.xr[0]) * self.pw

    def Y(self, y):
        return self.m[2] + (self.yr[1] - y) / (self.yr[1] - self.yr[0]) * self.phh

    def _d(self, pts):
        return 'M' + 'L'.join(f'{self.X(x):.1f} {self.Y(y):.1f}' for x, y in pts)

    def curve(self, pts, c=BLUE, sw=2.5, dash=None):
        da = f' stroke-dasharray="{dash}"' if dash else ''
        return self.raw(f'<path d="{self._d(pts)}" fill="none" stroke="{c}" stroke-width="{sw}" stroke-linejoin="round" clip-path="url(#pa)"{da}/>')

    def fn(self, f, c=BLUE, a=None, b=None, steps=200, sw=2.5, dash=None):
        a, b = self.xr[0] if a is None else a, self.xr[1] if b is None else b
        lo, hi = self.yr[0] - (self.yr[1] - self.yr[0]), self.yr[1] + (self.yr[1] - self.yr[0])
        run = []
        for i in range(steps + 1):
            x = a + (b - a) * i / steps
            try:
                y = f(x)
            except (ZeroDivisionError, ValueError, OverflowError):
                y = None
            if y is None or not (lo <= y <= hi):
                if len(run) > 1:
                    self.curve(run, c, sw, dash)
                run = []
            else:
                run.append((x, y))
        if len(run) > 1:
            self.curve(run, c, sw, dash)
        return self

    def fill(self, f, a, b, c='#ddf4ff', g=lambda x: 0, steps=80, op=1):
        up = [(a + (b - a) * i / steps, f(a + (b - a) * i / steps)) for i in range(steps + 1)]
        dn = [(x, g(x)) for x, _ in reversed(up)]
        return self.raw(f'<path d="{self._d(up + dn)}z" fill="{c}" opacity="{op}" stroke="none" clip-path="url(#pa)"/>')

    def bar(self, x1, x2, y, c='#ddf4ff', stroke=BLUE, y0=0):
        t, b = min(self.Y(y), self.Y(y0)), max(self.Y(y), self.Y(y0))
        return self.raw(f'<rect x="{self.X(x1):.1f}" y="{t:.1f}" width="{self.X(x2) - self.X(x1):.1f}" height="{b - t:.1f}" fill="{c}" stroke="{stroke}" stroke-width="1.5"/>')

    def pt(self, x, y, label='', c=RED, dx=8, dy=-8, anchor='start', r=4.5, hollow=False, bold=True):
        if hollow:
            self.circle(self.X(x), self.Y(y), r, c, '#fff', 2)
        else:
            self.dot(self.X(x), self.Y(y), c, r)
        if label:
            self.text(self.X(x) + dx, self.Y(y) + dy, label, c, self.fs, anchor, bold)
        return self

    def lab(self, x, y, s, c=INK, anchor='start', dx=0, dy=0, fs=None, bold=False):
        return self.text(self.X(x) + dx, self.Y(y) + dy, s, c, fs or self.fs, anchor, bold)

    def seg(self, a, b, c=GREY, sw=1.8, dash=None, arrow=None):
        return self.line([(self.X(a[0]), self.Y(a[1])), (self.X(b[0]), self.Y(b[1]))], c, sw, dash, arrow)


# ---------------------------------------------------------------- 統計圖：長條、直方、圓餅、樹狀、流程
PAL = ['#54aeff', '#f2cc60', '#7ee787', '#ff9492', '#d2a8ff', '#ffb77c', '#76e3ea', '#c9d1d9']


def vbars(name, alt, labels, vals, w=460, h=250, yl='', xl='', color='#54aeff', ymax=None, yt=None, hist=False, colors=None,
          show=True, fs=13, y0=0, vf=None, save=True):
    """直的長條圖。hist=True 時長條相連，labels 是組界（比 vals 多一個）"""
    n = len(vals)
    ymax = ymax or max(vals) * 1.15
    vf = vf or (lambda v: f'{v:g}')
    P = XY((0, n), (y0, ymax), w, h, xt=[], yt=yt if yt is not None else [], xl=xl, yl=yl, fs=fs, bottom=46 if len(xl) > 1 else 30)
    for i, v in enumerate(vals):
        a, b = (i, i + 1) if hist else (i + 0.18, i + 0.82)
        P.bar(a, b, v, (colors[i] if colors else color), '#1f6feb' if not colors else INK, y0)
        if show and v > y0:
            P.text((P.X(a) + P.X(b)) / 2, P.Y(v) - 6, vf(v), fs=fs - 1, bold=True)
    for i, s in enumerate(labels):
        P.text(P.X(i if hist else i + 0.5), P.Y(y0) + 17, str(s), GREY if hist else INK, fs - 1)
    return P.save(name, alt) if save else P


def hbars(name, alt, labels, vals, w=440, unit='', color='#54aeff', title='', fs=14, colors=None, vmax=None, vf=None):
    """橫的長條圖，每列一個類別"""
    lw = max(len(str(s)) for s in labels) * fs + 16
    top = 34 if title else 12
    D = Dia(w, top + len(vals) * 34 + 8, fs)
    vmax = vmax or max(vals)
    if title:
        D.text(12, 22, title, anchor='start', bold=True)
    for i, (s, v) in enumerate(zip(labels, vals)):
        y = top + i * 34
        bw = (w - lw - 70) * v / vmax
        D.text(lw - 8, y + 20, str(s), anchor='end').box(lw, y + 4, max(bw, 1), 24, r=3, fill=(colors[i] if colors else color), sw=0)
        D.text(lw + bw + 8, y + 21, (vf(v) if vf else f'{v:g}') + unit, anchor='start', bold=True)
    D.line([(lw, top), (lw, top + len(vals) * 34)], INK, 2)
    return D.save(name, alt)


def pie(D, cx, cy, r, parts, ry=None, start=-90, labels=True, fs=12, depth=0):
    """在 Dia 上畫圓餅。parts = [(名稱, 比例, 顏色)]；ry 給了就壓扁成橢圓（3D 假象），depth 是厚度"""
    ry = ry or r
    tot = sum(p[1] for p in parts)
    if depth:
        D.raw(f'<path d="M{cx - r} {cy}v{depth}A{r} {ry} 0 0 0 {cx + r} {cy + depth}v{-depth}" fill="#8b949e" stroke="{INK}" stroke-width="1.5"/>')
    a = math.radians(start)
    for nm, v, col in parts:
        b = a + v / tot * 2 * math.pi
        big = 1 if b - a > math.pi else 0
        D.raw(f'<path d="M{cx} {cy}L{cx + r*math.cos(a):.1f} {cy + ry*math.sin(a):.1f}A{r} {ry} 0 {big} 1 {cx + r*math.cos(b):.1f} {cy + ry*math.sin(b):.1f}z" fill="{col}" stroke="{INK}" stroke-width="1.5"/>')
        if labels:
            m = (a + b) / 2
            D.text(cx + r * 0.62 * math.cos(m), cy + ry * 0.62 * math.sin(m) + 4, nm, fs=fs)
        a = b
    return D


def tree2(name, alt, h1, h2, first, second, results, w=540, fs=13):
    """兩層的機率樹。first = [(名稱, 機率)]×2；second = [[(名稱, 機率)]×2]×2；results = [(結果, 算式)]×4"""
    D = Dia(w, 250, fs)
    D.text(150, 20, h1, GREY, fs - 1).text(290, 20, h2, GREY, fs - 1).text(380, 20, '結果', GREY, fs - 1, 'start').text(w - 10, 20, '機率', GREY, fs - 1, 'end')
    D.box(14, 116, 52, 30, '開始', fill='#fff8c5')
    for i, (nm, p) in enumerate(first):
        y1 = 80 + i * 110
        D.line([(66, 131), (130, y1)], INK, 1.8).box(130, y1 - 15, 44, 30, nm, fill=PAL[i]).text(92, (131 + y1) / 2 + (-8 if i == 0 else 20), p, BLUE, fs - 1)
        for j, (nm2, p2) in enumerate(second[i]):
            y2 = y1 - 27 + j * 54
            k = i * 2 + j
            D.line([(174, y1), (268, y2)], INK, 1.8).box(268, y2 - 14, 44, 28, nm2, fill=PAL[j] if len(set(n for n, _ in second[i])) > 1 else PAL[j])
            D.text(222, (y1 + y2) / 2 + (-7 if j == 0 else 17), p2, BLUE, fs - 1).line([(312, y2), (370, y2)], GREY, 1.2, '4 3')
            D.text(380, y2 + 5, results[k][0], anchor='start', bold=True).text(w - 10, y2 + 5, results[k][1], anchor='end')
    return D


def flowv(name, alt, steps, back=None, w=420, fill='#fff8c5', bh=40, gap=18, fs=14):
    """由上往下的流程。back = (從第幾步, 回到第幾步, 文字)"""
    D = Dia(w, 12 + len(steps) * (bh + gap) + (10 if back else 0), fs)
    bw = w - (150 if back else 40)
    for i, s in enumerate(steps):
        y = 10 + i * (bh + gap)
        D.box(20, y, bw, bh, s, fill=fill)
        if i < len(steps) - 1:
            D.line([(20 + bw / 2, y + bh), (20 + bw / 2, y + bh + gap)], INK, 2, arrow='end')
    if back:
        a, b, t = back
        ya, yb = 10 + a * (bh + gap) + bh / 2, 10 + b * (bh + gap) + bh / 2
        D.line([(20 + bw, ya), (20 + bw + 36, ya), (20 + bw + 36, yb), (20 + bw + 4, yb)], RED, 2, arrow='end')
        for k, ln in enumerate(t.split('\n')):
            D.text(20 + bw + 44, (ya + yb) / 2 + k * 17, ln, RED, fs - 2, 'start')
    return D.save(name, alt)


def normal(P, mu=0, sd=1, c=BLUE):
    return P.fn(lambda x: math.exp(-((x - mu) / sd) ** 2 / 2), c)


def flowh(name, alt, steps, w=540, fill='#fff8c5', bh=54, fs=13, back=None, cols=None):
    """由左到右的流程。steps = ['標題\\n說明', ...]；back = (從第幾格, 回到第幾格, 文字)"""
    n = len(steps)
    gap = 26
    bw = (w - 20 - gap * (n - 1)) / n
    D = Dia(w, bh + 24 + (44 if back else 0), fs)
    for i, s in enumerate(steps):
        x = 10 + i * (bw + gap)
        D.box(x, 12, bw, bh, s, fill=(cols[i] if cols else fill))
        if i < n - 1:
            D.line([(x + bw + 2, 12 + bh / 2), (x + bw + gap - 2, 12 + bh / 2)], INK, 2, arrow='end')
    if back:
        a, b, t = back
        xa, xb = 10 + a * (bw + gap) + bw / 2, 10 + b * (bw + gap) + bw / 2
        D.line([(xa, 12 + bh), (xa, 12 + bh + 22), (xb, 12 + bh + 22), (xb, 12 + bh + 3)], RED, 2, arrow='end').text((xa + xb) / 2, 12 + bh + 42, t, RED, fs - 1)
    return D.save(name, alt)


def taccount(D, x, y, w, title, left, right, lh='借方（左）', rh='貸方（右）', foot='', fs=13, fill='#fff'):
    """T 字帳。left / right = [(日期或說明, 金額字串)]"""
    rows = max(len(left), len(right))
    hgt = 58 + rows * 22 + (26 if foot else 6)
    D.box(x, y, w, hgt, r=6, fill=fill, sw=1.2, c='#d0d7de')
    D.text(x + w / 2, y + 20, title, fs=fs + 1, bold=True).line([(x + 8, y + 28), (x + w - 8, y + 28)], INK, 2.5).line([(x + w / 2, y + 28), (x + w / 2, y + 58 + rows * 22)], INK, 2.5)
    D.text(x + w / 4, y + 46, lh, GREY, fs - 1).text(x + 3 * w / 4, y + 46, rh, GREY, fs - 1)
    for side, items in ((0, left), (1, right)):
        for i, (a, b) in enumerate(items):
            yy = y + 70 + i * 22
            x0 = x + side * w / 2
            D.text(x0 + 12, yy, a, GREY, fs - 1, 'start').text(x0 + w / 2 - 12, yy, b, anchor='end', bold=a in ('合計', '餘額'))
    if foot:
        D.text(x + w / 2, y + hgt - 8, foot, RED, fs, bold=True)
    return hgt


def decide(name, alt, steps, final, w=560, qw=250, fs=13, down='否', side='是'):
    """一連串判斷題：每題往右是一個答案，往下是下一題。
    steps = [(問題, 往右的字, 右邊的答案)] 或再加第四項 (往下的字)；final = 最後落到的結論"""
    bh, gap = 44, 30
    ag = max(46, max(len(st[1] or side) for st in steps) * fs + 14)          # 往右的箭頭要比上面的字長
    D = Dia(w, 12 + len(steps) * (bh + gap) + 60, fs)
    for i, st in enumerate(steps):
        q, sl, ans = st[0], st[1], st[2]
        dl = st[3] if len(st) > 3 else down
        y = 10 + i * (bh + gap)
        D.box(10, y, qw, bh, q, fill='#ddf4ff')
        D.arrow(qw + 12, y + bh / 2, qw + 12 + ag, y + bh / 2, GREEN, 2, sl or side, dy=-7, fs=fs - 1)
        D.box(qw + 14 + ag, y, w - qw - 24 - ag, bh, ans, fill='#dafbe1', fs=fs - 1)
        D.line([(10 + qw / 2, y + bh), (10 + qw / 2, y + bh + gap)], INK, 2, arrow='end').text(20 + qw / 2, y + bh + gap / 2 + 5, dl, GREY, fs - 1, 'start')
    y = 10 + len(steps) * (bh + gap)
    D.box(10, y, w - 20, 50, final, fill='#fff8c5')
    return D.save(name, alt)


# ---------------------------------------------------------------- 架構圖：一條由上往下的主線，旁邊可以分支
def N(t, c='#ddf4ff', br=None, e='', row=None, bold=False):
    """arch() 的一個節點。br = [(箭頭上的字, 目標的字[, 顏色])]；e = 往下那條線旁邊的字；row = 一排並列的小方塊"""
    return dict(t=t, c=c, br=br or [], e=e, row=row, bold=bold)


def tw(s, fs):
    """估一段字畫出來多寬：全形字算一個字寬，英數算半個多一點"""
    return max(sum(1.0 if ord(ch) > 0x2e7f else 0.58 for ch in ln) for ln in str(s).split('\n')) * fs


def arch(name, alt, nodes, w=540, mw=None, fs=13, title=None, save=True):
    has_br = any(n['br'] for n in nodes)
    lw = max([tw(b[0], fs - 2) for n in nodes for b in n['br']] + [0]) + 34
    mw = mw or (min(250, w - 40 - lw - 150) if has_br else w - 40)
    mw = max([mw] + [tw(n['t'], fs) + 24 for n in nodes if not n['row']])       # 字放不下就把方塊加寬
    bx = 20 + mw + lw
    bw = max([w - bx - 10] + [tw(b[1], fs - 1) + 22 for n in nodes for b in n['br']]) if has_br else 0
    w = max(w, bx + bw + 10) if has_br else max(w, mw + 40)
    w = max([w] + [28 + mw / 2 + tw(n['e'], fs - 2) + 12 for n in nodes if n['e']])      # 線旁邊的字也要放得下
    if title:
        w = max(w, 30 + tw(title, fs + 1) * 1.06)
    lay, y = [], (34 if title else 10)
    for n in nodes:
        nh = max(40, len(n['t'].split('\n')) * (fs + 5) + 16)
        bhs = [max(34, len(b[1].split('\n')) * (fs + 3) + 14) for b in n['br']]
        rowh = max(nh, sum(bhs) + 8 * max(0, len(bhs) - 1))
        lay.append((y, nh, bhs, rowh))
        y += rowh + (34 if n['e'] else 24)
    D = Dia(w, y - 14, fs)
    if title:
        D.text(20, 22, title, anchor='start', bold=True, fs=fs + 1)
    for i, (n, (y, nh, bhs, rowh)) in enumerate(zip(nodes, lay)):
        if n['row']:
            k = len(n['row'])
            cw = (mw - 8 * (k - 1)) / k
            for j, s in enumerate(n['row']):
                D.box(20 + j * (cw + 8), y, cw, nh, s, fill=n['c'], fs=fs - 1)
        else:
            D.box(20, y, mw, nh, n['t'], fill=n['c'], bold=n['bold'])
        by = y
        for b, bh in zip(n['br'], bhs):
            cy, ty = y + nh / 2, by + bh / 2
            if abs(cy - ty) < 1:
                D.line([(20 + mw, cy), (bx - 2, ty)], INK, 1.8, arrow='end')
            else:
                D.line([(20 + mw, cy), (20 + mw + 14, cy), (20 + mw + 14, ty), (bx - 2, ty)], INK, 1.8, arrow='end')
            if b[0]:
                D.text(20 + mw + 20, ty - 6, b[0], GREY, fs - 2, 'start')
            D.box(bx, by, bw, bh, b[1], fill=b[2] if len(b) > 2 else '#fff8c5', fs=fs - 1)
            by += bh + 8
        if i < len(nodes) - 1:
            ny = lay[i + 1][0]
            D.line([(20 + mw / 2, y + nh), (20 + mw / 2, ny)], INK, 2, arrow='end')
            if n['e']:
                D.text(28 + mw / 2, max(y + nh + 16, (y + rowh + ny) / 2 + 4), n['e'], GREY, fs - 2, 'start')
    return D.save(name, alt) if save else D
