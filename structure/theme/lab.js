// 《為什麼不會倒》的互動元件。底層在 theme/lab-core.js。
(function () {
  var L = Lab, h = L.h, s = L.s;
  var RED = '#e5534b', GRN = '#3fa55b', BLU = '#2f81f7', YEL = '#e5a50a';
  function clear(e) { while (e.firstChild) e.removeChild(e.firstChild); }
  function n1(x) { return x >= 100 ? String(Math.round(x)) : x >= 10 ? x.toFixed(1).replace(/\.0$/, '') : x.toFixed(2).replace(/0$/, '').replace(/\.0?$/, ''); }
  function arrow(fig, x1, y1, x2, y2, col, w) { var dx = x2 - x1, dy = y2 - y1, n = Math.sqrt(dx * dx + dy * dy) || 1, ux = dx / n, uy = dy / n, a = 9; fig.appendChild(s('line', { x1: x1, y1: y1, x2: x2 - ux * a, y2: y2 - uy * a, stroke: col, 'stroke-width': w || 3 })); fig.appendChild(s('polygon', { points: L.pts([[x2, y2], [x2 - ux * a * 1.4 - uy * a * .6, y2 - uy * a * 1.4 + ux * a * .6], [x2 - ux * a * 1.4 + uy * a * .6, y2 - uy * a * 1.4 - ux * a * .6]]), fill: col })); }
  function tri(fig, x, y) { fig.appendChild(s('polygon', { points: L.pts([[x, y], [x - 11, y + 16], [x + 11, y + 16]]), fill: 'none', stroke: 'currentColor', 'stroke-width': 2 })); }

  // ---- 第 1 章：兩個支點各撐多少 ----
  L.def('reaction', function (root) {
    L.title(root, '人站在哪裡，兩邊各撐多少？');
    var fig = root.appendChild(L.svg(480, 190)), out;
    function upd() {
      clear(fig);
      var x = A.get(), W = B.get(), Ll = 4, RL = W * (1 - x / Ll), RR = W * x / Ll, X = function (m) { return 60 + m * 90; };
      fig.appendChild(s('rect', { x: 50, y: 90, width: 380, height: 12, fill: YEL, stroke: 'currentColor' })); tri(fig, X(0), 102); tri(fig, X(4), 102);
      L.add(fig, [s('circle', { cx: X(x), cy: 52, r: 9, fill: 'currentColor' }), L.wire([[X(x), 61], [X(x), 88]], 'w')]);
      arrow(fig, X(x) + 16, 30, X(x) + 16, 30 + 14 + W * .3, RED); fig.appendChild(L.txt(X(x) + 24, 44, W + ' 公斤', 'start', 'sm b'));
      if (RL > .5) arrow(fig, X(0), 124 + 12 + RL * .45, X(0), 124, BLU); if (RR > .5) arrow(fig, X(4), 124 + 12 + RR * .45, X(4), 124, BLU);
      L.add(fig, [L.txt(X(0), 182, '左邊撐 ' + n1(RL), 'middle', 'sm b'), L.txt(X(4), 182, '右邊撐 ' + n1(RR), 'middle', 'sm b')]);
      out.innerHTML = '梁長 4 公尺，' + W + ' 公斤的人站在離左邊 <b>' + x.toFixed(1) + ' 公尺</b>的地方。<br>右邊撐的 ＝ 重量 × 離左邊的距離 ÷ 梁長 ＝ ' + W + ' × ' + x.toFixed(1) + ' ÷ 4 ＝ <b>' + n1(RR) + ' 公斤</b>；左邊撐剩下的 <b>' + n1(RL) + ' 公斤</b>。兩個加起來永遠等於 ' + W + '。' + (x === 2 ? '站在正中間，兩邊各撐一半。' : x === 0 || x === 4 ? '站在支點正上方，全部由那一邊撐，另一邊完全沒事。' : '<b>離誰近，誰就撐得多。</b>') + '這是用力矩算出來的：把左邊支點當翹翹板的支點，人的力矩（重量 × 距離）要等於右邊支撐力的力矩（支撐力 × 梁長）。';
    }
    var A = L.slider(root, '站的位置（離左邊）', 0, 4, 0.1, 1, function (v) { return v.toFixed(1) + ' 公尺'; }, upd), B = L.slider(root, '重量', 20, 100, 5, 60, function (v) { return v + ' 公斤'; }, upd);
    out = L.out(root); upd();
  });

  // ---- 第 2 章：同樣的重量，不同的面積 ----
  L.def('stress', function (root) {
    L.title(root, '重量一樣重要，還是面積比較重要？');
    var C = [['大象的腳', 5000, 5000, '5 公噸的大象，四隻腳共約 5000 平方公分'], ['平底鞋', 60, 300, '60 公斤的人，兩隻鞋底共約 300 平方公分'], ['細跟高跟鞋', 60, 2, '同一個人，重心落在兩個各 1 平方公分的鞋跟上'], ['雪鞋', 60, 3000, '同一個人，踩在兩片很大的雪鞋上'], ['圖釘的尖端', 2, 0.01, '手指只用 2 公斤的力按，針尖只有 0.01 平方公分']], k = 1, fig = root.appendChild(L.svg(480, 150)), out;
    function upd() {
      clear(fig);
      var mx = 0; C.forEach(function (c) { mx = Math.max(mx, Math.log(c[1] / c[2] * 100) / Math.LN10); });
      C.forEach(function (c, i) { var p = c[1] / c[2], w = Math.max(4, 300 * (Math.log(p * 100) / Math.LN10) / mx); L.add(fig, [L.txt(112, 22 + i * 28, c[0], 'end', 'sm' + (i === k ? ' b' : '')), s('rect', { x: 120, y: 9 + i * 28, width: w, height: 18, fill: i === k ? RED : '#9aa', opacity: i === k ? 1 : .5 }), L.txt(126 + w, 22 + i * 28, n1(p), 'start', 'sm' + (i === k ? ' b' : ''))]); });
      var c = C[k], p = c[1] / c[2];
      out.innerHTML = '<b>' + c[0] + '</b>：' + c[3] + '。<br>壓力 ＝ 重量 ÷ 面積 ＝ ' + c[1] + ' ÷ ' + c[2] + ' ＝ 每平方公分 <b>' + n1(p) + ' 公斤</b>。' + (k === 0 ? '大象雖然重，但腳底很大，壓力只比你穿平底鞋大幾倍。' : k === 2 ? '<span class="warn">是大象的 30 倍。</span>高跟鞋會在木地板上留下凹痕，大象反而不會。' : k === 3 ? '面積變成十倍，壓力只剩十分之一，所以不會陷進雪裡。地基用的是同一招。' : k === 4 ? '<span class="warn">力氣很小，但面積小到極點</span>，壓力大到足以刺進木頭。' : '') + '（長條的長度經過壓縮，才畫得下相差兩萬倍的數字；請看右邊的數值。）材料會不會壞，看的不是總共多重，而是<b>每一小塊面積分到多少</b>——這個量叫應力。';
    }
    L.pick(root, C.map(function (c) { return c[0]; }), 1, function (i) { k = i; upd(); });
    out = L.out(root); upd();
  });

  // ---- 第 3 章：四種材料 ----
  L.def('material', function (root) {
    L.title(root, '一根 10 × 10 公分的柱子，撐得住多少？');
    var M = [['混凝土', 300, 30, 2400, '很耐壓，一拉就裂。便宜、可以灌成任何形狀。'], ['鋼', 3500, 3500, 7850, '拉和壓都很強，而且是韌的。缺點是重、貴、怕火也怕生鏽。'], ['木頭（順著紋路）', 400, 800, 500, '很輕，以重量來說非常強。怕火、怕蟲、怕潮濕；橫著紋路很弱。'], ['花崗岩', 1300, 70, 2700, '極耐壓，耐久。但很脆、很重，幾乎不能受拉。']], k = 0, fig = root.appendChild(L.svg(480, 110)), out;
    function upd() {
      clear(fig);
      var m = M[k], tc = m[1] / 9.8 * 1, tt = m[2] / 9.8, mx = 360;   // kN → 公噸
      [[tc, '受壓', RED, 22], [tt, '受拉', BLU, 66]].forEach(function (b) { var w = Math.max(3, 330 * b[0] / mx); L.add(fig, [L.txt(54, b[3] + 16, b[1], 'end', 'sm b'), s('rect', { x: 62, y: b[3], width: w, height: 24, fill: b[2] }), L.txt(68 + w, b[3] + 17, n1(b[0]) + ' 公噸', 'start', 'sm b')]); });
      var hh = m[1] * 1000 / 0.01 / (m[3] * 9.8);
      out.innerHTML = '<b>' + m[0] + '</b>：' + m[4] + '<br>同樣 10 × 10 公分的斷面，壓到壞大約要 <b>' + n1(tc) + ' 公噸</b>，拉到壞大約要 <b>' + n1(tt) + ' 公噸</b>' + (tc > tt * 3 ? '——<span class="warn">拉的能力只有壓的 ' + Math.round(tt / tc * 100) + '%</span>。這種材料只能用在受壓的地方（柱、牆、拱）。' : tt > tc * 1.5 ? '——拉比壓還強。' : '——拉和壓一樣強，所以它可以做梁、做鋼索、做任何東西。') + '每立方公尺重 ' + m[3] + ' 公斤。如果用它疊一根實心的柱子，要疊到大約 <b>' + Math.round(hh / 100) * 100 + ' 公尺</b>高，底部才會被自己的重量壓壞。（數字是典型值，實際會因等級和品質差很多。）';
    }
    L.pick(root, M.map(function (m) { return m[0]; }), 0, function (i) { k = i; upd(); });
    out = L.out(root); upd();
  });

  // ---- 第 4 章：梁 ----
  L.def('beam', function (root) {
    L.title(root, '一塊木板當橋，60 公斤的人站在中間');
    var fig = root.appendChild(L.svg(480, 190)), out;
    function upd() {
      clear(fig);
      var Lm = A.get(), hc = B.get(), bc = C.get(), P = 600, Lmm = Lm * 1000, hh = hc * 10, bb = bc * 10, I = bb * hh * hh * hh / 12, d = P * Lmm * Lmm * Lmm / (48 * 10000 * I), sg = (P * Lmm / 4) / (bb * hh * hh / 6), broke = sg > 40, x0 = 240 - Lm * 45, x1 = 240 + Lm * 45, dd = Math.min(70, d * 0.5 + (d > 0.5 ? 3 : 0)), p = [];
      for (var i = 0; i <= 20; i++) { var t = i / 20; p.push([x0 + (x1 - x0) * t, 70 + dd * 4 * t * (1 - t)]); }
      fig.appendChild(s('polyline', { points: L.pts(p), fill: 'none', stroke: broke ? RED : '#b8860b', 'stroke-width': Math.max(3, hc * 1.2), 'stroke-linejoin': 'round' })); tri(fig, x0, 70 + Math.max(3, hc * 1.2) / 2); tri(fig, x1, 70 + Math.max(3, hc * 1.2) / 2);
      L.add(fig, [s('circle', { cx: 240, cy: 36 + dd, r: 8, fill: 'currentColor' }), L.wire([[240, 44 + dd], [240, 64 + dd]], 'w'), s('rect', { x: 420 - bc * 1.2, y: 150 - hc * 2.4, width: bc * 2.4, height: hc * 2.4, fill: '#deb887', stroke: 'currentColor' }), L.txt(420, 170, '斷面', 'middle', 'sm'), L.txt(60, 170, '（下垂畫得比實際誇張）', 'start', 'sm')]);
      out.innerHTML = '跨度 ' + Lm.toFixed(1) + ' 公尺，木板高 ' + hc + ' 公分、寬 ' + bc + ' 公分。中間下垂 <b>' + (d >= 100 ? Math.round(d) : d.toFixed(1)) + ' 毫米</b>；最吃力的地方應力是每平方公分 ' + Math.round(sg * 10.2) + ' 公斤（木頭大約到 400 會斷）。' + (broke ? '<span class="warn">斷了！</span>' : d > Lmm / 100 ? '<span class="warn">沒斷，但軟得像跳水板</span>，走在上面會怕。' : '<span class="ok">又穩又安全。</span>') + '<br>試三件事：①跨度加倍 → 下垂變 <b>8 倍</b>。②高度加倍 → 下垂剩 <b>8 分之 1</b>。③寬度加倍 → 下垂只剩 <b>一半</b>。同樣多的木頭，加在高度上比加在寬度上有效得多——所以梁都是「立著放」的。';
    }
    var A = L.slider(root, '跨度', 1, 4, 0.5, 2, function (v) { return v.toFixed(1) + ' 公尺'; }, upd), B = L.slider(root, '高度（厚度）', 2, 20, 1, 3, function (v) { return v + ' 公分'; }, upd), C = L.slider(root, '寬度', 2, 30, 1, 20, function (v) { return v + ' 公分'; }, upd);
    out = L.out(root); upd();
  });

  // ---- 第 5 章：柱 ----
  L.def('column', function (root) {
    L.title(root, '一根方形木柱，最多能撐多重？');
    var fig = root.appendChild(L.svg(480, 210)), out;
    function upd() {
      clear(fig);
      var Lm = A.get(), bc = B.get(), bb = bc * 10, crush = 30 * bb * bb / 9.8, buck = Math.PI * Math.PI * 10000 * (bb * bb * bb * bb / 12) / (Lm * 1000 * Lm * 1000) / 9.8, cap = Math.min(crush, buck), bk = buck < crush, H = Lm * 38, y0 = 190 - H, w = Math.max(3, bc * 1.6), p = [];
      for (var i = 0; i <= 20; i++) { var t = i / 20; p.push([120 + (bk ? 22 * Math.sin(Math.PI * t) : 0), y0 + H * t]); }
      fig.appendChild(L.wire([[40, 190], [200, 190]], 'ax')); fig.appendChild(s('polyline', { points: L.pts(p), fill: 'none', stroke: '#b8860b', 'stroke-width': w })); arrow(fig, 120, y0 - 34, 120, y0 - 4, RED);
      [[crush, '被壓碎要 ', 60], [buck, '挫屈（彎掉）要 ', 120]].forEach(function (b) { var ww = Math.max(3, Math.min(210, 210 * b[0] / 5000)), win = b[0] === cap; L.add(fig, [L.txt(250, b[2] - 8, b[1] + Math.round(b[0]) + ' 公斤', 'start', 'sm' + (win ? ' b' : '')), s('rect', { x: 250, y: b[2], width: ww, height: 20, fill: win ? RED : '#9aa' })]); });
      out.innerHTML = '長 ' + Lm.toFixed(2).replace(/0$/, '') + ' 公尺、邊長 ' + bc + ' 公分的木柱。兩種壞法誰先發生，就由誰決定：<b>' + (bk ? '挫屈' : '壓碎') + '</b>先到，最多撐 <b>' + Math.round(cap) + ' 公斤</b>。' + (bk ? '<span class="warn">材料本身還很有餘裕（壓碎要 ' + Math.round(crush) + ' 公斤），但柱子太細長，先往旁邊彎掉了。</span>' : '<span class="ok">柱子夠粗短，可以把材料的強度用到底。</span>') + '<br>試試看：長度加倍，挫屈的極限剩 <b>4 分之 1</b>；邊長加倍，挫屈的極限變 <b>16 倍</b>（壓碎的極限只變 4 倍）。所以細長的柱子最怕的不是「材料不夠強」，而是「不夠粗」。';
    }
    var A = L.slider(root, '長度', 0.5, 4, 0.25, 2, function (v) { return v.toFixed(2).replace(/0$/, '') + ' 公尺'; }, upd), B = L.slider(root, '邊長', 2, 10, 0.5, 4, function (v) { return v + ' 公分'; }, upd);
    out = L.out(root); upd();
  });

  // ---- 第 6 章：桁架 ----
  function solve(A, b) { var n = b.length, i, j, k; for (i = 0; i < n; i++) { var mx = i; for (j = i + 1; j < n; j++) if (Math.abs(A[j][i]) > Math.abs(A[mx][i])) mx = j; var t = A[i]; A[i] = A[mx]; A[mx] = t; var tb = b[i]; b[i] = b[mx]; b[mx] = tb; for (j = i + 1; j < n; j++) { var f = A[j][i] / A[i][i]; for (k = i; k < n; k++) A[j][k] -= f * A[i][k]; b[j] -= f * b[i]; } } var x = []; for (i = n - 1; i >= 0; i--) { var sm = b[i]; for (k = i + 1; k < n; k++) sm -= A[i][k] * x[k]; x[i] = sm / A[i][i]; } return x; }
  L.def('truss', function (root) {
    L.title(root, '重量放在哪裡，哪幾根桿子最吃力？');
    var fig = root.appendChild(L.svg(480, 230)), out, N = [[0, 0], [2, 0], [4, 0], [6, 0], [8, 0], [1, 1.732], [3, 1.732], [5, 1.732], [7, 1.732]], M = [[0, 1], [1, 2], [2, 3], [3, 4], [5, 6], [6, 7], [7, 8], [0, 5], [5, 1], [1, 6], [6, 2], [2, 7], [7, 3], [3, 8], [8, 4]];
    function upd() {
      clear(fig);
      var at = A.get(), W = B.get(), n = 18, Am = [], bv = [], i;
      for (i = 0; i < n; i++) { Am.push(new Array(n).fill(0)); bv.push(0); }
      M.forEach(function (m, j) { var a = N[m[0]], b = N[m[1]], dx = b[0] - a[0], dy = b[1] - a[1], l = Math.sqrt(dx * dx + dy * dy); Am[m[0] * 2][j] += dx / l; Am[m[0] * 2 + 1][j] += dy / l; Am[m[1] * 2][j] -= dx / l; Am[m[1] * 2 + 1][j] -= dy / l; });
      Am[0][15] = 1; Am[1][16] = 1; Am[9][17] = 1; bv[at * 2 + 1] = W;       // 節點 at 受到往下的 W：ΣFy = 0 → 桿力 + 反力 = W
      var x = solve(Am, bv), X = function (p) { return 50 + p[0] * 47.5; }, Y = function (p) { return 150 - p[1] * 55; }, mxF = 0; for (i = 0; i < 15; i++) mxF = Math.max(mxF, Math.abs(x[i]));
      M.forEach(function (m, j) { var f = x[j], a = N[m[0]], b = N[m[1]], zero = Math.abs(f) < W * 0.01; fig.appendChild(s('line', { x1: X(a), y1: Y(a), x2: X(b), y2: Y(b), stroke: zero ? '#999' : f > 0 ? BLU : RED, 'stroke-width': zero ? 1.5 : 2 + 7 * Math.abs(f) / mxF, 'stroke-linecap': 'round' })); if (!zero) fig.appendChild(L.txt((X(a) + X(b)) / 2, (Y(a) + Y(b)) / 2 + (a[1] === b[1] ? (a[1] > 0 ? -8 : 16) : 4), Math.round(Math.abs(f)), 'middle', 'sm b')); });
      N.forEach(function (p) { fig.appendChild(s('circle', { cx: X(p), cy: Y(p), r: 4.5, fill: '#fff', stroke: 'currentColor', 'stroke-width': 1.5 })); });
      tri(fig, X(N[0]), 155); tri(fig, X(N[4]), 155); arrow(fig, X(N[at]), 158, X(N[at]), 200, 'currentColor'); fig.appendChild(L.txt(X(N[at]) + 8, 196, W + ' 公斤', 'start', 'sm b'));
      L.add(fig, [L.txt(X(N[0]), 190, '撐 ' + Math.round(x[16]), 'middle', 'sm'), L.txt(X(N[4]), 190, '撐 ' + Math.round(x[17]), 'middle', 'sm'), L.txt(240, 224, '紅 ＝ 受壓　藍 ＝ 受拉　線越粗 ＝ 力越大　數字是公斤', 'middle', 'sm')]);
      var mc = 0, mt = 0; for (i = 0; i < 15; i++) { if (x[i] < 0) mc = Math.max(mc, -x[i]); else mt = Math.max(mt, x[i]); }
      out.innerHTML = W + ' 公斤掛在下面第 ' + at + ' 個接點。最大的壓力 <b>' + Math.round(mc) + ' 公斤</b>（紅色最粗的那根），最大的拉力 <b>' + Math.round(mt) + ' 公斤</b>（藍色最粗的那根）。' + (at === 2 ? '掛在正中間時，上面那排（上弦）全部受壓、下面那排（下弦）全部受拉，中間的桿子受力最大——和一根實心的梁「上面壓、下面拉」完全一樣。' : '重量偏一邊時，靠近的那個支點撐得多，那一側的斜桿也比較吃力。') + '注意：每一根桿子只有「被拉」或「被壓」，沒有被彎。這就是桁架省材料的原因——第 4 章說過，彎是最浪費材料的受力方式。';
    }
    var A = L.slider(root, '重量掛在第幾個接點', 1, 3, 1, 2, String, upd), B = L.slider(root, '重量', 50, 500, 50, 100, function (v) { return v + ' 公斤'; }, upd);
    out = L.out(root); upd();
  });

  // ---- 第 7、8 章：拱的推力、主纜的拉力（同一條式子）----
  function hforce(kind) {
    return function (root) {
      var arch = kind === 'arch'; L.title(root, arch ? '拱越扁，往外推得越兇' : '主纜垂得越少，拉得越緊');
      var fig = root.appendChild(L.svg(480, 220)), out;
      function upd() {
        clear(fig);
        var Lm = A.get(), hm = B.get(), W = 1000, H = W * Lm / (8 * hm), V = W / 2, T = Math.sqrt(H * H + V * V), sc = 380 / 200, x0 = 240 - Lm * sc / 2, x1 = 240 + Lm * sc / 2, hh = hm * sc, base = arch ? 180 : 50, p = [];
        for (var i = 0; i <= 30; i++) { var t = i / 30; p.push([x0 + (x1 - x0) * t, arch ? base - hh * 4 * t * (1 - t) : base + hh * 4 * t * (1 - t)]); }
        fig.appendChild(s('polyline', { points: L.pts(p), fill: 'none', stroke: arch ? '#888' : RED, 'stroke-width': arch ? 10 : 4 }));
        var al = Math.min(90, 14 + H / 40);
        if (arch) { fig.appendChild(L.wire([[20, base], [460, base]], 'ax')); arrow(fig, x0, base + 14, x0 - al, base + 14, RED); arrow(fig, x1, base + 14, x1 + al, base + 14, RED); fig.appendChild(L.txt(240, base + 34, '兩腳各往外推 ' + Math.round(H) + ' 公噸', 'middle', 'sm b')); }
        else { L.add(fig, [s('rect', { x: x0 - 5, y: base, width: 10, height: 150, fill: '#888' }), s('rect', { x: x1 - 5, y: base, width: 10, height: 150, fill: '#888' }), s('rect', { x: x0 - 30, y: 165, width: x1 - x0 + 60, height: 7, fill: 'currentColor' })]); arrow(fig, x0, base - 10, x0 - al, base - 10, RED); arrow(fig, x1, base - 10, x1 + al, base - 10, RED); fig.appendChild(L.txt(240, 26, '塔頂被主纜往中間拉 ' + Math.round(H) + ' 公噸（要靠另一邊的纜和錨碇拉回去）', 'middle', 'sm b')); }
        out.innerHTML = '跨度 ' + Lm + ' 公尺、' + (arch ? '拱高' : '垂度') + ' ' + hm + ' 公尺，橋面連車總重 1000 公噸。<br>水平力 ＝ 總重 × 跨度 ÷（8 × ' + (arch ? '拱高' : '垂度') + '）＝ 1000 × ' + Lm + ' ÷（8 × ' + hm + '）＝ <b>' + Math.round(H) + ' 公噸</b>。' + (arch ? '每隻腳除了往下壓 500 公噸，還往外推 ' + Math.round(H) + ' 公噸。' : '加上垂直方向各分擔 500 公噸，主纜在塔頂的拉力大約是 <b>' + Math.round(T) + ' 公噸</b>。') + (H > 1500 ? '<span class="warn">' + (arch ? '拱太扁了，兩岸要有非常堅固的岩盤或橋台才頂得住。' : '纜拉得太平，拉力大得嚇人。把一條繩子拉到「完全水平」是不可能的。') + '</span>' : H < 400 ? (arch ? '拱很高，推力小，但橋面會很陡或要蓋很高的橋墩。' : '垂得很深，纜很輕鬆，但塔要蓋得很高。') : '') + (arch ? '高度減半，推力就加倍。' : '垂度減半，拉力就加倍。實際的懸索橋，垂度大約是跨度的十分之一左右。');
      }
      var A = L.slider(root, '跨度', 40, 200, 10, 100, function (v) { return v + ' 公尺'; }, upd), B = L.slider(root, arch ? '拱高' : '垂度', 4, 60, 2, 20, function (v) { return v + ' 公尺'; }, upd);
      out = L.out(root); upd();
    };
  }
  L.def('arch', hforce('arch'));
  L.def('cable', hforce('cable'));

  // ---- 第 9 章：地基 ----
  L.def('footing', function (root) {
    L.title(root, '這塊地撐得住這棟房子嗎？');
    var S = [['軟黏土', 5], ['砂土', 20], ['緊密的礫石', 40], ['岩盤', 100]], k = 0, fig = root.appendChild(L.svg(480, 120)), out;
    function upd() {
      clear(fig);
      var n = A.get(), area = B.get(), W = n * 100, p = W / area, cap = S[k][1], mx = 120;
      [[p, '房子給土的壓力', p > cap ? RED : GRN, 20], [cap, '這種土撐得住', '#9aa', 70]].forEach(function (b) { var w = Math.max(3, Math.min(330, 330 * b[0] / mx)); L.add(fig, [L.txt(20, b[3] - 5, b[1], 'start', 'sm b'), s('rect', { x: 20, y: b[3], width: w, height: 22, fill: b[2] }), L.txt(26 + w, b[3] + 16, n1(b[0]) + ' 公噸／平方公尺', 'start', 'sm b')]); });
      out.innerHTML = n + ' 層樓、每層約 100 公噸（含樓板、牆、家具和人），總重 <b>' + W + ' 公噸</b>。基礎的底面積 ' + area + ' 平方公尺。<br>壓力 ＝ ' + W + ' ÷ ' + area + ' ＝ 每平方公尺 <b>' + n1(p) + ' 公噸</b>；' + S[k][0] + '大約撐得住 ' + cap + '。' + (p > cap ? '<span class="warn">超過了，房子會下陷。</span>辦法有三個：把基礎的面積加大到至少 <b>' + Math.ceil(W / cap) + ' 平方公尺</b>；或用樁穿過這層土，站到底下比較硬的地層；或減輕房子。' : '<span class="ok">撐得住</span>，還剩 ' + Math.round((1 - p / cap) * 100) + '% 的餘裕。') + '（數字是大略的典型值；真的工程要先鑽探、取土樣做試驗，而且會留很大的安全係數。）';
    }
    L.pick(root, S.map(function (x) { return x[0]; }), 0, function (i) { k = i; upd(); });
    var A = L.slider(root, '樓層數', 1, 20, 1, 5, function (v) { return v + ' 層'; }, upd), B = L.slider(root, '基礎的底面積', 20, 300, 10, 100, function (v) { return v + ' 平方公尺'; }, upd);
    out = L.out(root); upd();
  });

  // ---- 第 10 章：共振 ----
  L.def('quake', function (root) {
    L.title(root, '同一場地震，哪一棟樓搖得最厲害？');
    var c = L.chart(480, 230, { xr: [1, 50], yr: [0, 11], xt: [[1, '1'], [10, '10'], [20, '20'], [30, '30'], [40, '40'], [50, '50']], yt: [[0, '0'], [1, '1 倍'], [5, '5 倍'], [10, '10 倍']], xl: '樓層數', yl: '樓頂搖晃被放大幾倍' }), out, dk = 0;
    root.appendChild(c.el);
    function amp(N, Tg, z) { var r = 0.1 * N / Tg; return 1 / Math.sqrt((1 - r * r) * (1 - r * r) + 4 * z * z * r * r); }
    function upd() {
      c.clear();
      var Tg = A.get(), N = B.get(), z = dk ? 0.2 : 0.05, p = [];
      for (var n = 1; n <= 50; n += 0.25) p.push([n, Math.min(11, amp(n, Tg, z))]);
      c.line([[1, 1], [50, 1]], 'g dash'); c.line(p, 'c1'); c.dot(N, Math.min(11, amp(N, Tg, z)), 'd2');
      var a = amp(N, Tg, z), worst = Math.round(Tg / 0.1);
      out.innerHTML = '地面每 <b>' + Tg.toFixed(1) + ' 秒</b>來回搖一次。' + N + ' 層樓自己的搖晃週期大約是 0.1 × ' + N + ' ＝ <b>' + (0.1 * N).toFixed(1) + ' 秒</b>。樓頂的搖晃是地面的 <b>' + a.toFixed(1) + ' 倍</b>。' + (a > 3 ? '<span class="warn">樓的週期和地面的週期很接近——共振。</span>每一次地面推它，都剛好推在它正要盪回來的時候，越盪越大。' : a < 0.7 ? '<span class="ok">樓的節奏比地面慢很多</span>，地面在底下快速來回，樓頂幾乎跟不上，反而搖得比地面小。' : (a > 1.3 ? '兩個節奏有點接近，搖晃被放大了一些，但還沒到共振。' : '兩個節奏差得夠遠，沒有被明顯放大。')) + '這一場地震裡最危險的是 <b>' + Math.min(50, Math.max(1, worst)) + ' 層左右</b>的樓（曲線的尖峰）。' + (dk ? '加了阻尼器之後，尖峰被削掉一大半——阻尼不能改變樓的節奏，但能把每一次盪的能量吃掉。' : '切到「加阻尼器」看尖峰的變化。') + '這就是為什麼同一場地震，有時倒的是中等高度的樓，旁邊更高和更矮的反而沒事。';
    }
    L.pick(root, ['一般的樓', '加阻尼器'], 0, function (i) { dk = i; upd(); });
    var A = L.slider(root, '地面搖晃的週期', 0.2, 4, 0.1, 1, function (v) { return v.toFixed(1) + ' 秒'; }, upd), B = L.slider(root, '樓層數', 1, 50, 1, 10, function (v) { return v + ' 層'; }, upd);
    out = L.out(root); upd();
  });

  // ---- 第 11 章：風壓 ----
  L.def('wind', function (root) {
    L.title(root, '風速加倍，推力變幾倍？');
    var c = L.chart(480, 220, { xr: [0, 70], yr: [0, 320], xt: [[0, '0'], [17, '17'], [33, '33'], [51, '51'], [70, '70']], yt: [[0, '0'], [100, '100'], [200, '200'], [300, '300']], xl: '風速（公尺／秒）', yl: '每平方公尺的推力（公斤）' }), out;
    root.appendChild(c.el);
    function q(v) { return 0.613 * v * v / 9.8; }
    function upd() {
      c.clear(); c.fn(q, 'c1', 70);
      var v = A.get(), p = q(v); c.dot(v, p, 'd2'); c.line([[v, 0], [v, p]], 'g dash');
      var cls = v < 17.2 ? '還不到颱風' : v < 32.7 ? '輕度颱風的風速' : v < 51 ? '中度颱風的風速' : '強烈颱風的風速';
      out.innerHTML = '風速每秒 <b>' + v + ' 公尺</b>（時速 ' + Math.round(v * 3.6) + ' 公里，' + cls + '）。正面迎風的牆，每平方公尺被推 <b>' + n1(p) + ' 公斤</b>。一面 10 公尺寬、3 公尺高的牆（30 平方公尺），總共被推 <b>' + Math.round(p * 30) + ' 公斤</b>' + (p * 30 > 1000 ? '，也就是 ' + (p * 30 / 1000).toFixed(1) + ' 公噸' : '') + '。<br>風速 20 的時候是 ' + n1(q(20)) + '，40 的時候是 ' + n1(q(40)) + '：<b>風速 2 倍，推力 4 倍</b>（風速 × 風速）。所以颱風從中度變強烈，風速只多了幾成，破壞力卻差很多。高樓還要再吃虧一次：離地越高，風越大。';
    }
    var A = L.slider(root, '風速', 5, 70, 1, 30, function (v) { return v + ' 公尺／秒'; }, upd);
    out = L.out(root); upd();
  });

  // ---- 第 12 章：安全係數 ----
  L.def('safety', function (root) {
    L.title(root, '留多少餘裕才夠？');
    var fig = root.appendChild(L.svg(480, 120)), out;
    function upd() {
      clear(fig);
      var sf = A.get(), ex = B.get(), wk = C.get(), load = 100 * (1 + ex / 100), cap = 100 * sf * (1 - wk / 100), ok = cap >= load, mx = 320;
      [[load, '實際的載重', ok ? GRN : RED, 20], [cap, '實際撐得住的', '#9aa', 70]].forEach(function (b) { var w = Math.max(3, Math.min(400, 400 * b[0] / mx)); L.add(fig, [L.txt(20, b[3] - 5, b[1], 'start', 'sm b'), s('rect', { x: 20, y: b[3], width: w, height: 22, fill: b[2] }), L.txt(26 + w, b[3] + 16, Math.round(b[0]), 'start', 'sm b')]); });
      fig.appendChild(L.wire([[20 + 400 * 100 / mx, 12], [20 + 400 * 100 / mx, 100]], 'g dash'));
      out.innerHTML = '設計時預期的載重當作 100。安全係數 <b>' + sf.toFixed(1) + '</b>，表示照「撐得住 ' + Math.round(100 * sf) + '」去設計。<br>結果實際上：載重比預期多了 ' + ex + '%（變成 ' + Math.round(load) + '），材料和施工比預期差了 ' + wk + '%（只撐得住 ' + Math.round(cap) + '）。' + (ok ? '<span class="ok">還撐得住</span>，剩下 ' + Math.round((cap / load - 1) * 100) + '% 的餘裕。' : '<span class="warn">撐不住了。</span>') + (sf < 1.3 ? '安全係數接近 1，等於賭「每件事都剛好和預期一樣」。' : sf > 2.6 ? '很安全，但多用的材料就是多花的錢和多出來的重量。' : '') + '安全係數不是「浪費」，它是用來蓋住所有我們<b>不知道</b>的事：比預期多的人、有瑕疵的材料、沒做好的施工、沒算到的情況。';
    }
    var A = L.slider(root, '安全係數', 1, 3, 0.1, 1.5, function (v) { return v.toFixed(1); }, upd), B = L.slider(root, '實際載重比預期多', 0, 150, 5, 30, function (v) { return v + '%'; }, upd), C = L.slider(root, '材料和施工比預期差', 0, 40, 5, 10, function (v) { return v + '%'; }, upd);
    out = L.out(root); upd();
  });
})();
