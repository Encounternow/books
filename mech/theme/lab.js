// 《動手玩機構》的互動元件。底層在 theme/lab-core.js。
(function () {
  var L = Lab, h = L.h, s = L.s, num = L.num;
  var RED = '#e5534b', GRN = '#3fa55b', BLU = '#2f81f7', YEL = '#e5a50a', ORG = '#d98a2b', STEEL = '#b9c2cc';
  function clear(e) { while (e.firstChild) e.removeChild(e.firstChild); }
  function gearPath(cx, cy, r, n, rot) {
    var hh = Math.max(2.5, Math.min(r * 0.16, Math.PI * r / n * 0.55)), p = [];
    for (var i = 0; i < n; i++) [[0, r - hh], [0.2, r + hh], [0.5, r + hh], [0.7, r - hh]].forEach(function (q) { var a = rot + (i + q[0]) / n * 2 * Math.PI; p.push([cx + q[1] * Math.cos(a), cy + q[1] * Math.sin(a)]); });
    return L.pts(p);
  }
  function live(root, fn) { (function tick() { if (!document.body.contains(root)) return; fn(); requestAnimationFrame(tick); })(); }

  // ---- 第 2 章：齒輪比 ----
  L.def('gears', function (root) {
    L.title(root, '改齒數，看哪一個轉得快');
    var fig = root.appendChild(L.svg(480, 220)), out, th = 0, ga = s('polygon', { fill: '#f6e3a1', stroke: 'currentColor', 'stroke-width': 1.6 }), gb = s('polygon', { fill: STEEL, stroke: 'currentColor', 'stroke-width': 1.6 }), ma = s('circle', { r: 5, fill: RED }), mb = s('circle', { r: 5, fill: RED });
    L.add(fig, [ga, gb, ma, mb]);
    var ta = fig.appendChild(L.txt(0, 0, '', 'middle', 'b')), tb = fig.appendChild(L.txt(0, 0, '', 'middle', 'b'));
    function geo() { var A = a.get(), B = b.get(), k = Math.min(2.6, 190 / (A + B)), ra = A * k, rb = B * k, xa = 240 - (ra + rb) / 2 - (rb - ra) / 2 + (rb - ra) / 2; xa = 240 - rb; return { A: A, B: B, ra: ra, rb: rb, xa: 240 - rb, xb: 240 + ra }; }
    function upd() {
      var g = geo();
      out.innerHTML = '齒輪比 ＝ 從動齒數 ÷ 主動齒數 ＝ ' + g.B + ' ÷ ' + g.A + ' ＝ <b>' + num(g.B / g.A, 3) + '</b>。主動輪（黃）每分鐘轉 60 圈時，從動輪（灰）轉 <b>' + num(60 * g.A / g.B, 3) + ' 圈</b>，方向相反。' +
        (g.B > g.A ? '<span class="ok">減速：</span>轉得比較慢，但力氣（扭力）變成 ' + num(g.B / g.A, 3) + ' 倍。' : g.B < g.A ? '<span class="warn">增速：</span>轉得比較快，但力氣只剩 ' + num(g.B / g.A, 2) + ' 倍。' : '兩個一樣大：速度和力氣都不變，只有方向反過來。') + '紅點幫你數圈數。';
    }
    var a = L.slider(root, '主動輪齒數', 8, 40, 1, 12, function (x) { return x + ' 齒'; }, upd), b = L.slider(root, '從動輪齒數', 8, 60, 1, 36, function (x) { return x + ' 齒'; }, upd);
    out = L.out(root); upd();
    live(root, function () {
      var g = geo(); th += 0.02;
      var tb_ = Math.PI - th * g.A / g.B + Math.PI / g.B;
      ga.setAttribute('points', gearPath(g.xa, 110, g.ra, g.A, th)); gb.setAttribute('points', gearPath(g.xb, 110, g.rb, g.B, tb_));
      ma.setAttribute('cx', g.xa + g.ra * 0.6 * Math.cos(th)); ma.setAttribute('cy', 110 + g.ra * 0.6 * Math.sin(th)); mb.setAttribute('cx', g.xb + g.rb * 0.6 * Math.cos(tb_)); mb.setAttribute('cy', 110 + g.rb * 0.6 * Math.sin(tb_));
      ta.setAttribute('x', g.xa); ta.setAttribute('y', 214); ta.textContent = '主動 ' + g.A; tb.setAttribute('x', g.xb); tb.setAttribute('y', 214); tb.textContent = '從動 ' + g.B;
    });
  });

  // ---- 第 3 章：四連桿 ----
  L.def('fourbar', function (root) {
    L.title(root, '改桿長，看曲柄能不能轉一整圈');
    var fig = root.appendChild(L.svg(480, 250)), out, th = 0.6, dir = 1, D = 200, Ax = 110, Ay = 190, g = s('g'), trail = s('polyline', { 'class': 'g' });
    L.add(fig, [L.wire([[Ax - 20, Ay + 12], [Ax + 20, Ay + 12]]), L.wire([[Ax + D - 20, Ay + 12], [Ax + D + 20, Ay + 12]]), L.wire([[Ax, Ay], [Ax + D, Ay]], 'g dash'), trail, g]);
    function solve(t) {
      var A = a.get(), B = b.get(), C = c.get(), bx = Ax + A * Math.cos(t), by = Ay - A * Math.sin(t), dx = Ax + D - bx, dy = Ay - by, d = Math.sqrt(dx * dx + dy * dy);
      if (d > B + C || d < Math.abs(B - C) || d === 0) return null;
      var k = (B * B - C * C + d * d) / (2 * d), hh = Math.sqrt(Math.max(0, B * B - k * k)), mx = bx + k * dx / d, my = by + k * dy / d;
      return { b: [bx, by], c: [mx + hh * dy / d, my - hh * dx / d] };
    }
    function grashof() { var v = [a.get(), b.get(), c.get(), D].sort(function (x, y) { return x - y; }); return v[0] + v[3] <= v[1] + v[2] && v[0] === a.get(); }
    function upd() {
      var full = grashof(), v = [a.get(), b.get(), c.get(), D].sort(function (x, y) { return x - y; });
      out.innerHTML = '曲柄 ' + a.get() + '、連桿 ' + b.get() + '、搖桿 ' + c.get() + '、固定桿 ' + D + '。最短 ＋ 最長 ＝ ' + (v[0] + v[3]) + '，另外兩根相加 ＝ ' + (v[1] + v[2]) + '。' +
        (full ? '<span class="ok">曲柄可以轉一整圈，</span>搖桿來回擺。條件是：最短的那根是曲柄，而且「最短＋最長」不超過另外兩根的和。' : '<span class="warn">曲柄轉不了一整圈，</span>會卡住再彈回來。把曲柄縮短，或讓「最短＋最長」不超過另外兩根的和。');
    }
    var a = L.slider(root, '曲柄 AB', 30, 120, 5, 50, String, upd), b = L.slider(root, '連桿 BC', 80, 240, 5, 190, String, upd), c = L.slider(root, '搖桿 CD', 50, 180, 5, 110, String, upd);
    out = L.out(root); upd();
    live(root, function () {
      var p = solve(th + 0.03 * dir);
      if (!p) { dir = -dir; p = solve(th + 0.03 * dir); if (!p) { p = solve(th); if (!p) { th = 0.6; p = solve(th); if (!p) return; } } else th += 0.03 * dir; } else th += 0.03 * dir;
      clear(g);
      L.add(g, [s('line', { x1: Ax, y1: Ay, x2: p.b[0], y2: p.b[1], stroke: RED, 'stroke-width': 7, 'stroke-linecap': 'round' }), s('line', { x1: p.b[0], y1: p.b[1], x2: p.c[0], y2: p.c[1], stroke: BLU, 'stroke-width': 7, 'stroke-linecap': 'round' }),
        s('line', { x1: Ax + D, y1: Ay, x2: p.c[0], y2: p.c[1], stroke: GRN, 'stroke-width': 7, 'stroke-linecap': 'round' })]);
      [[Ax, Ay, 'A'], [p.b[0], p.b[1], 'B'], [p.c[0], p.c[1], 'C'], [Ax + D, Ay, 'D']].forEach(function (q) { g.appendChild(s('circle', { cx: q[0], cy: q[1], r: 6, 'class': 'box' })); g.appendChild(L.txt(q[0], q[1] - 12, q[2], 'middle', 'sm b')); });
    });
  });

  // ---- 第 3 章：凸輪 ----
  L.def('cam', function (root) {
    L.title(root, '轉凸輪，看從動件升多高');
    var fig = root.appendChild(L.svg(480, 250)), out;
    function R(t) { return 20 + 10 * Math.pow((1 + Math.cos(t)) / 2, 4); }
    function upd() {
      clear(fig);
      var deg = a.get(), rot = deg * Math.PI / 180, cx = 130, cy = 170, k = 2.2, p = [], lift = R(rot) - 20, top = cy - R(rot) * k, q = [];
      for (var i = 0; i < 72; i++) { var t = i / 72 * 2 * Math.PI, r = R(t) * k; p.push([cx + r * Math.sin(t - rot), cy - r * Math.cos(t - rot)]); }
      for (i = 0; i <= 72; i++) q.push([260 + i * 2.7, 200 - (R(i / 72 * 2 * Math.PI) - 20) * 10]);
      L.add(fig, [s('polygon', { points: L.pts(p), fill: STEEL, stroke: 'currentColor', 'stroke-width': 2 }), s('circle', { cx: cx, cy: cy, r: 5, 'class': 'f' }), s('rect', { x: cx - 22, y: top - 16, width: 44, height: 16, rx: 3, fill: '#f6e3a1', stroke: 'currentColor', 'stroke-width': 2 }),
        L.wire([[cx, top - 16], [cx, top - 70]]), L.txt(cx - 34, top - 30, '升 ' + lift.toFixed(1) + ' mm', 'end', 'b t2'),
        L.wire([[260, 200], [455, 200]], 'ax'), L.wire([[260, 200], [260, 90]], 'ax'), L.wire(q, 'c1'), s('circle', { cx: 260 + deg / 5 * 2.7, cy: 200 - lift * 10, r: 6, 'class': 'd2' }),
        L.txt(260, 218, '0°', 'middle', 'sm'), L.txt(455, 218, '360°', 'middle', 'sm'), L.txt(262, 84, '升程（mm）', 'start', 'sm'), L.txt(252, 104, '10', 'end', 'sm')]);
      out.innerHTML = '凸輪轉到 <b>' + deg + '°</b>：頂住從動件的那一點離軸心 ' + R(rot).toFixed(1) + ' mm，從動件比最低點高 <b>' + lift.toFixed(1) + ' mm</b>。右邊的曲線是轉一整圈的升程：凸輪的形狀決定從動件什麼時候升、升多快、停多久。這顆凸輪大部分時間停在最低，只有尖端轉過來時才頂一下。';
    }
    var a = L.slider(root, '凸輪轉角', 0, 360, 5, 0, function (x) { return x + '°'; }, upd);
    out = L.out(root); upd();
  });

  // ---- 第 4 章：皮帶輪 ----
  L.def('belt', function (root) {
    L.title(root, '改輪子的直徑，看轉速怎麼變');
    var fig = root.appendChild(L.svg(480, 190)), out;
    function upd() {
      clear(fig);
      var d1 = a.get(), d2 = b.get(), r1 = d1 * 0.7, r2 = d2 * 0.7, x1 = 110, x2 = 350, y = 95, k = Math.asin((r2 - r1) / (x2 - x1));
      [1, -1].forEach(function (g) { fig.appendChild(s('line', { x1: x1 - r1 * Math.sin(k), y1: y - g * r1 * Math.cos(k), x2: x2 - r2 * Math.sin(k), y2: y - g * r2 * Math.cos(k), stroke: 'currentColor', 'stroke-width': 4 })); });
      L.add(fig, [s('circle', { cx: x1, cy: y, r: r1, fill: '#f6e3a1', stroke: 'currentColor', 'stroke-width': 2 }), s('circle', { cx: x2, cy: y, r: r2, fill: STEEL, stroke: 'currentColor', 'stroke-width': 2 }),
        L.txt(x1, 182, '驅動輪 ' + d1 + ' mm', 'middle', 'sm b'), L.txt(x2, 182, '從動輪 ' + d2 + ' mm', 'middle', 'sm b')]);
      out.innerHTML = '皮帶上每一點跑得一樣快，所以輪子越大，轉一圈要越久。速比 ＝ ' + d2 + ' ÷ ' + d1 + ' ＝ <b>' + num(d2 / d1, 3) + '</b>：驅動輪每分鐘 300 圈時，從動輪每分鐘 <b>' + num(300 * d1 / d2, 3) + ' 圈</b>，而且<b>轉向相同</b>（齒輪是相反）。' +
        (d2 > d1 ? '這是減速，力氣變大。' : d2 < d1 ? '這是增速，力氣變小。' : '一樣大，只是把轉動搬到另一根軸上。');
    }
    var a = L.slider(root, '驅動輪直徑', 10, 60, 2, 20, function (x) { return x + ' mm'; }, upd), b = L.slider(root, '從動輪直徑', 10, 100, 2, 60, function (x) { return x + ' mm'; }, upd);
    out = L.out(root); upd();
  });

  // ---- 第 5 章：加一根對角線 ----
  L.def('truss', function (root) {
    L.title(root, '推一下四邊形，再加一根斜桿試試');
    var fig = root.appendChild(L.svg(480, 190)), out, diag = 0;
    function upd() {
      clear(fig);
      var F = f.get(), sh = diag ? 0 : F * 9, hgt = Math.sqrt(100 * 100 - Math.min(99, sh) * Math.min(99, sh)), P = [[170, 160], [170 + sh, 160 - hgt], [290 + sh, 160 - hgt], [290, 160]];
      for (var i = 0; i < 4; i++) fig.appendChild(s('line', { x1: P[i][0], y1: P[i][1], x2: P[(i + 1) % 4][0], y2: P[(i + 1) % 4][1], stroke: '#9a6a3a', 'stroke-width': 8, 'stroke-linecap': 'round' }));
      if (diag) fig.appendChild(s('line', { x1: P[0][0], y1: P[0][1], x2: P[2][0], y2: P[2][1], stroke: RED, 'stroke-width': 7, 'stroke-linecap': 'round' }));
      P.forEach(function (p) { fig.appendChild(s('circle', { cx: p[0], cy: p[1], r: 6, 'class': 'box' })); });
      if (F > 0) L.add(fig, [s('line', { x1: P[1][0] - 20 - F * 6, y1: P[1][1], x2: P[1][0] - 12, y2: P[1][1], stroke: BLU, 'stroke-width': 5 }), s('polygon', { points: L.pts([[P[1][0] - 8, P[1][1]], [P[1][0] - 20, P[1][1] - 7], [P[1][0] - 20, P[1][1] + 7]]), fill: BLU })]);
      out.innerHTML = diag ? '<span class="ok">加了斜桿：</span>四邊形被切成兩個三角形。三角形三個邊的長度一固定，形狀就只有一種，所以怎麼推都不動。這根斜桿現在是被<b>拉</b>住的；從另一邊推，它就變成被壓。' :
        F === 0 ? '還沒推。四根桿用圖釘釘住四個角，每個角都可以轉。' : '<span class="warn">一推就歪：</span>四個邊的長度都沒變，但角度可以自由變，正方形變成平行四邊形。推得越用力，歪得越多，完全沒有東西在擋。';
    }
    L.pick(root, ['只有四根桿', '加一根對角線'], 0, function (i) { diag = i; upd(); });
    var f = L.slider(root, '從左上角往右推', 0, 10, 1, 4, function (x) { return String(x); }, upd);
    out = L.out(root); upd();
  });

  // ---- 第 7 章：配合 ----
  L.def('fit', function (root) {
    L.title(root, '孔差 0.1 mm，手感差很多');
    var fig = root.appendChild(L.svg(480, 170)), out;
    function upd() {
      clear(fig);
      var hole = a.get(), d = Math.round((hole - 5) * 100) / 100, k = 24;
      L.add(fig, [s('rect', { x: 150, y: 10, width: 180, height: 150, rx: 6, fill: '#ffd8a8', stroke: 'currentColor', 'stroke-width': 2 }), s('circle', { cx: 240, cy: 85, r: hole * k / 2 + (d < 0 ? 0 : 0), fill: 'var(--bg,#fff)', stroke: 'currentColor', 'stroke-width': 2 }),
        s('circle', { cx: 240, cy: 85, r: 5 * k / 2, fill: STEEL, stroke: d < 0 ? RED : 'currentColor', 'stroke-width': d < 0 ? 4 : 2, opacity: .92 }), L.txt(240, 91, '軸 5.0', 'middle', 'sm b'), L.txt(346, 60, '孔 ' + hole.toFixed(2), 'start', 'b'), L.txt(346, 86, (d >= 0 ? '大 ' : '小 ') + Math.abs(d).toFixed(2) + ' mm', 'start', d < 0 ? 't2' : 't3')]);
      out.innerHTML = '孔實際 ' + hole.toFixed(2) + ' mm，比軸' + (d >= 0 ? '大' : '小') + ' <b>' + Math.abs(d).toFixed(2) + ' mm</b>（圖上的縫放大了很多倍）。' +
        (d < 0 ? '<span class="warn">孔比軸小：</span>硬壓會把列印件撐裂，或根本塞不進去。' : d <= 0.1 ? '<b>緊配：</b>壓進去就不動，適合不想再拆的地方。' : d <= 0.2 ? '<b>過渡：</b>手推得進去、不會晃。' : d <= 0.3 ? '<span class="ok">轉得很順：</span>可以當軸承用。' : d <= 0.5 ? '<b>滑動：</b>適合會反覆拆的蓋子。' : '<span class="warn">太鬆：</span>會晃、會歪，軸在裡面喀啦喀啦響。') +
        '這些是「印出來實際量到」的差。3D 列印的孔通常會縮 0.2–0.4 mm，畫圖時要先補回來。';
    }
    var a = L.slider(root, '孔的實際直徑', 4.8, 5.8, 0.05, 5.3, function (x) { return x.toFixed(2) + ' mm'; }, upd);
    out = L.out(root); upd();
  });

  // ---- 第 7 章：讀游標卡尺 ----
  L.def('vernier', function (root) {
    L.title(root, '練習讀游標卡尺');
    var wrap = root.appendChild(h('div', { 'class': 'lab-scroll' })), fig = wrap.appendChild(L.svg(700, 190)), out, show = 0, val = 12.14, btn;
    function upd() {
      clear(fig);
      var mm = 26, base = Math.floor(val) - 2, x0 = 30, k = Math.round((val - Math.floor(val)) / 0.02);
      fig.appendChild(s('rect', { x: 10, y: 20, width: 680, height: 60, rx: 4, fill: STEEL, stroke: 'currentColor', 'stroke-width': 1.5 }));
      for (var i = 0; i <= 24; i++) { var x = x0 + i * mm; fig.appendChild(L.wire([[x, 80], [x, (base + i) % 5 ? 62 : 54]], 'w')); if ((base + i) % 5 === 0 || i === 0) fig.appendChild(L.txt(x, 44, String(base + i), 'middle', 'sm b')); }
      var vx = x0 + (val - base) * mm;
      fig.appendChild(s('rect', { x: vx - 12, y: 80, width: 50 * 0.98 * mm / 5 + 24, height: 70, rx: 4, fill: 'var(--bg,#fff)', stroke: 'currentColor', 'stroke-width': 1.5 }));
      for (i = 0; i <= 10; i++) {
        var xx = vx + i * 0.98 * mm, hit = show && i === k % 50 && k <= 10;
        fig.appendChild(L.wire([[xx, 80], [xx, 108]], hit ? 'w hot' : 'w')); fig.appendChild(L.txt(xx, 126, String(i), 'middle', hit ? 'sm b t2' : 'sm'));
      }
      fig.appendChild(L.txt(vx + 5 * 0.98 * mm, 146, '游標（每一條 ＝ 0.02 mm）', 'middle', 'sm')); fig.appendChild(L.txt(20, 14, '主尺（mm）', 'start', 'sm'));
      btn.textContent = show ? '藏起答案' : '看答案';
      out.innerHTML = show ? '游標的 0 在主尺 <b>' + Math.floor(val) + '</b> 的右邊，整數是 ' + Math.floor(val) + '。游標第 <b>' + k + '</b> 條線和主尺的線對齊（紅色那條），小數 ＝ ' + k + ' × 0.02 ＝ ' + (k * 0.02).toFixed(2) + '。讀數 ＝ <b>' + val.toFixed(2) + ' mm</b>。' :
        '先自己讀：① 游標的 0 在主尺哪個數字的右邊？② 游標哪一條線和主尺的線對得最齊？讀好了再按「看答案」。';
    }
    L.button(root, '換一題', function () { val = Math.round((8 + Math.random() * 20) * 1) + Math.floor(Math.random() * 11) * 0.02; val = Math.round(val * 100) / 100; show = 0; upd(); });
    btn = L.button(root, '看答案', function () { show = 1 - show; upd(); });
    out = L.out(root); upd();
    root.appendChild(h('p', { 'class': 'lab-note', text: '這裡只出小數在 0.00 到 0.20 之間的題目，所以游標只畫前 11 條線。真的卡尺游標有 50 條，讀法一樣。' }));
  });

  // ---- 第 10 章：懸空角度 ----
  L.def('overhang', function (root) {
    L.title(root, '牆斜到幾度會印壞');
    var fig = root.appendChild(L.svg(480, 210)), out;
    function upd() {
      clear(fig);
      var deg = a.get(), off = 0.2 * Math.tan(deg * Math.PI / 180), ov = 1 - off / 0.4, n = 12, dx = Math.min(30, off * 60), bad = ov < 0.15, col = ov >= 0.5 ? '#f0a860' : ov >= 0.15 ? YEL : RED;
      for (var i = 0; i < n; i++) fig.appendChild(s('rect', { x: 120 + (deg >= 89 ? (i ? 200 : 0) : i * dx), y: 180 - (deg >= 89 ? (i ? 1 : 0) * 12 : i * 12) - 12, width: deg >= 89 && i ? 0 : 60, height: 11, rx: 4, fill: i ? col : '#f0a860', stroke: 'currentColor', 'stroke-width': 0.8 }));
      if (deg >= 89) fig.appendChild(s('rect', { x: 180, y: 156, width: 200, height: 11, rx: 4, fill: RED, stroke: 'currentColor', 'stroke-width': 0.8, 'stroke-dasharray': '4 3' }));
      L.add(fig, [L.wire([[60, 182], [440, 182]]), L.wire([[120, 180], [120, 30]], 'g dash'), L.txt(120, 22, '垂直線', 'middle', 'sm'), L.txt(440, 200, '列印板', 'end', 'sm')]);
      out.innerHTML = '和垂直線夾 <b>' + deg + '°</b>：層高 0.2 mm 時，每一層比下一層多伸出 ' + (deg >= 89 ? '一整條' : num(off, 2) + ' mm') + '，新的線有 <b>' + (ov > 0 ? Math.round(ov * 100) + '%' : '0%') + '</b> 壓在舊的線上（線寬 0.4 mm）。' +
        (deg === 0 ? '垂直的牆，完美。' : ov >= 0.5 ? '<span class="ok">不用支撐。</span>' + (deg === 45 ? '45° 是安全的極限，底面會略粗。' : '') : !bad ? '<span class="warn">開始下垂、捲邊。</span>可以印，但底面會醜，最好改設計或加支撐。' : '<span class="warn">幾乎沒有東西可以壓，會失敗，</span>擠出來的料掛在半空中變成鬍子。要加支撐，或改用倒角、淚滴孔把懸空設計掉。');
    }
    var a = L.slider(root, '和垂直線的夾角', 0, 90, 5, 45, function (x) { return x + '°'; }, upd);
    out = L.out(root); upd();
  });
})();
