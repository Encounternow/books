// 《數學 2》的互動元件。底層在 theme/lab-core.js。
(function () {
  var L = Lab, h = L.h, s = L.s;
  var RED = '#e5534b', GRN = '#3fa55b', BLU = '#2f81f7', YEL = '#e5a50a';
  function clear(e) { while (e.firstChild) e.removeChild(e.firstChild); }
  function neg(v) { return v < 0 ? '−' + (-v) : String(v); }
  function tk(a) { return a.map(function (v) { return [v, neg(v)]; }); }
  function fx(v, n) { return neg(+v.toFixed(n === undefined ? 2 : n)); }

  // ---- 第 1 章：平移、伸縮 ----
  L.def('transform', function (root) {
    L.title(root, 'y = a(x − h)² + k：三個數字各管什麼');
    var c = L.chart(480, 300, { xr: [-6, 6], yr: [-6, 10], xt: tk([-6, -4, -2, 0, 2, 4, 6]), yt: tk([-6, -4, -2, 0, 2, 4, 6, 8, 10]) }), out;
    root.appendChild(c.el);
    function upd() {
      c.clear();
      var a = A.get(), hh = H.get(), k = K.get();
      c.line([[-6, 0], [6, 0]], 'ax'); c.line([[0, -6], [0, 10]], 'ax');
      c.fn(function (x) { return x * x; }, 'g dash'); c.fn(function (x) { return a * (x - hh) * (x - hh) + k; }, 'c1'); c.dot(hh, k, 'd2');
      out.innerHTML = '<b>y ＝ ' + (a === 1 ? '' : a === -1 ? '−' : neg(a)) + '(x ' + (hh >= 0 ? '− ' + hh : '＋ ' + (-hh)) + ')² ' + (k >= 0 ? '＋ ' + k : '− ' + (-k)) + '</b>。頂點（紅點）在 (' + neg(hh) + ', ' + neg(k) + ')。' +
        'h 管左右：' + (hh === 0 ? '沒有移' : '往' + (hh > 0 ? '右' : '左') + '移 ' + Math.abs(hh)) + '；k 管上下：' + (k === 0 ? '沒有移' : '往' + (k > 0 ? '上' : '下') + '移 ' + Math.abs(k)) + '；a 管胖瘦和方向：' +
        (a === 0 ? 'a ＝ 0 就不是拋物線了，變成一條水平線。' : (a < 0 ? '負的，開口朝下；' : '') + (Math.abs(a) > 1 ? '比 1 大，變瘦。' : Math.abs(a) < 1 ? '比 1 小，變胖。' : '和 x² 一樣胖。')) + '注意括號裡是「x 減 h」，所以減號反而是往右。虛線是原本的 y ＝ x²。';
    }
    var A = L.slider(root, 'a（胖瘦）', -2, 2, 0.5, 1, neg, upd), H = L.slider(root, 'h（左右）', -4, 4, 1, 2, neg, upd), K = L.slider(root, 'k（上下）', -4, 6, 1, 3, neg, upd);
    out = L.out(root); upd();
  });

  // ---- 第 3 章：指數成長 ----
  L.def('expo', function (root) {
    L.title(root, '每一步乘上同一個倍數');
    var c = L.chart(480, 260, { xr: [0, 20], yr: [0, 1000], xt: tk([0, 5, 10, 15, 20]), yt: tk([0, 250, 500, 750, 1000]), xl: '第幾步' }), out;
    root.appendChild(c.el);
    function upd() {
      c.clear();
      var r = R.get(), p = [], hit = null, half = null;
      for (var n = 0; n <= 20; n++) { var y = 100 * Math.pow(r, n); p.push([n, y]); if (hit === null && y >= 200) hit = n; if (half === null && y <= 50) half = n; }
      c.line([[0, 100], [20, 100]], 'g dash'); c.line(p, 'c1'); p.forEach(function (q) { if (q[1] <= 1000) c.dot(q[0], q[1], 'd1'); });
      out.innerHTML = '從 100 開始，每一步乘 <b>' + r.toFixed(2) + '</b>（' + (r > 1 ? '＋' + Math.round((r - 1) * 100) + '%' : r < 1 ? '−' + Math.round((1 - r) * 100) + '%' : '不變') + '）。20 步之後是 <b>' + L.num(100 * Math.pow(r, 20), 0) + '</b>。' +
        (r > 1 ? (hit !== null ? '大約第 ' + hit + ' 步就變成 2 倍；之後每隔差不多同樣的步數再翻一倍。' : '20 步內還沒翻倍。') + '曲線一開始很平，後來突然變陡，這就是指數成長。' + (100 * Math.pow(r, 20) > 1000 ? '已經衝出圖外了。' : '') :
          r < 1 ? (half !== null ? '大約第 ' + half + ' 步剩一半（半衰期）；' : '') + '越來越接近 0，但永遠不會真的到 0。' : '乘 1 等於沒變，是一條水平線。') + '每步只差一點點的倍數，久了差很多：把 1.10 改成 1.15 看看。';
    }
    var R = L.slider(root, '每步的倍數', 0.7, 1.3, 0.05, 1.1, function (v) { return '× ' + v.toFixed(2); }, upd);
    out = L.out(root); upd();
  });

  // ---- 第 6 章：單位圓畫出 sin、cos ----
  L.def('unitcircle', function (root) {
    L.title(root, '轉動角度，看 sin 和 cos 怎麼變');
    var fig = root.appendChild(L.svg(480, 250)), out;
    function upd() {
      clear(fig);
      var d = A.get(), t = d * Math.PI / 180, cx = 110, cy = 125, r = 90, px = cx + r * Math.cos(t), py = cy - r * Math.sin(t), x0 = 240, w = 220;
      L.add(fig, [L.wire([[10, cy], [215, cy]], 'ax'), L.wire([[cx, 20], [cx, 230]], 'ax'), s('circle', { cx: cx, cy: cy, r: r, fill: 'none', 'class': 'g' }),
        L.wire([[cx, cy], [px, py]], 'w'), L.wire([[px, py], [px, cy]], 'c2'), L.wire([[cx, cy], [px, cy]], 'c1'), s('circle', { cx: px, cy: py, r: 6, fill: YEL }),
        L.wire([[x0, cy], [x0 + w + 10, cy]], 'ax'), L.wire([[x0, 20], [x0, 230]], 'ax')]);
      var p = [], q = [];
      for (var i = 0; i <= 360; i += 4) { p.push([x0 + i / 360 * w, cy - r * Math.sin(i * Math.PI / 180)]); q.push([x0 + i / 360 * w, cy - r * Math.cos(i * Math.PI / 180)]); }
      L.add(fig, [L.wire(q, 'c1 dash'), L.wire(p, 'c2'), L.wire([[px, py], [x0 + d / 360 * w, py]], 'g dash'), s('circle', { cx: x0 + d / 360 * w, cy: py, r: 6, fill: RED }), s('circle', { cx: x0 + d / 360 * w, cy: cy - r * Math.cos(t), r: 5, fill: BLU }),
        L.txt(x0 + 6, 32, 'sin θ（紅）　cos θ（藍虛線）', 'start', 'sm'), L.txt(x0 + w, cy + 16, '360°', 'end', 'sm'), L.txt(x0 + w / 2, cy + 16, '180°', 'middle', 'sm')]);
      var sn = Math.sin(t), cs = Math.cos(t), qd = d % 360;
      out.innerHTML = 'θ ＝ <b>' + d + '°</b>（' + fx(t) + ' 弧度）：cos θ ＝ <b>' + fx(cs, 3) + '</b>（黃點的左右位置），sin θ ＝ <b>' + fx(sn, 3) + '</b>（黃點的高度）。' +
        (qd === 0 || qd === 360 ? '在最右邊：cos 最大 1，sin 是 0。' : qd === 90 ? '在最上面：sin 最大 1，cos 是 0。' : qd === 180 ? '在最左邊：cos 是 −1，sin 回到 0。' : qd === 270 ? '在最下面：sin 最小 −1。' :
          qd < 90 ? '第一象限：兩個都是正的。' : qd < 180 ? '第二象限：往左邊去了，cos 變負，sin 還是正的。' : qd < 270 ? '第三象限：兩個都是負的。' : '第四象限：cos 回到正的，sin 還是負的。') + '黃點繞一圈，右邊的紅點就走完一個完整的波。';
    }
    var A = L.slider(root, '角度 θ', 0, 360, 5, 40, function (v) { return v + '°'; }, upd);
    out = L.out(root); upd();
  });

  // ---- 第 6 章：拍頻 ----
  L.def('beats', function (root) {
    L.title(root, '兩個音差一點點，會聽到一陣一陣的');
    var c = L.chart(480, 220, { xr: [0, 1], yr: [-2.2, 2.2], xt: [[0, '0'], [0.5, '0.5'], [1, '1 秒']], yt: tk([-2, 0, 2]) }), out;
    root.appendChild(c.el);
    function upd() {
      c.clear();
      var f1 = 40, f2 = 40 + D.get(), d = Math.abs(f2 - f1), p = [];
      for (var i = 0; i <= 1200; i++) { var t = i / 1200; p.push([t, Math.sin(2 * Math.PI * f1 * t) + Math.sin(2 * Math.PI * f2 * t)]); }
      c.line(p, 'c1');
      if (d > 0) { c.fn(function (t) { return 2 * Math.abs(Math.cos(Math.PI * d * t)); }, 'c2', 300); c.fn(function (t) { return -2 * Math.abs(Math.cos(Math.PI * d * t)); }, 'c2', 300); }
      out.innerHTML = '第一個音 ' + f1 + ' Hz，第二個音 <b>' + f2 + ' Hz</b>。' + (d === 0 ? '兩個頻率一樣：完全對齊，疊起來就是 2 倍大，穩穩的沒有起伏。調音的時候，聽到這種「不抖」的聲音就是調準了。' :
        '差 ' + d + ' Hz，所以 1 秒內大小聲起伏 <b>' + d + ' 次</b>（紅色的包絡線）。裡面密密的波是平均頻率 ' + (f1 + f2) / 2 + ' Hz。' + (d <= 3 ? '差得越少，起伏越慢，調音師就是聽這個慢慢消失。' : '差太多的時候起伏很快，耳朵聽起來就不是「一陣一陣」，而是兩個不同的音。')) + '（為了看得清楚，這裡用的頻率比真的音叉低很多。）';
    }
    var D = L.slider(root, '兩個音差多少', 0, 8, 1, 2, function (v) { return v + ' Hz'; }, upd);
    out = L.out(root); upd();
  });

  // ---- 第 9 章：割線變切線 ----
  L.def('secant', function (root) {
    L.title(root, '把第二個點拉近，平均速度變成瞬時速度');
    var HS = [1, 0.5, 0.2, 0.1, 0.01, 0.001], c = L.chart(480, 280, { xr: [0, 2.3], yr: [0, 24], xt: tk([0, 0.5, 1, 1.5, 2]), yt: tk([0, 5, 10, 15, 20]), xl: 't（秒）', yl: 's = 4.9t²' }), out;
    root.appendChild(c.el);
    function f(t) { return 4.9 * t * t; }
    function upd() {
      c.clear();
      var hh = HS[A.get()], m = (f(1 + hh) - f(1)) / hh;
      c.fn(f, 'c1'); c.line([[0.3, f(1) + m * (0.3 - 1)], [2.3, f(1) + m * (2.3 - 1)]].map(function (q) { return [q[0], q[1]]; }), 'c2');
      c.line([[0.3, f(1) + 9.8 * (0.3 - 1)], [2.3, f(1) + 9.8 * 1.3]], 'c3 dash'); c.dot(1, f(1), 'd2'); c.dot(1 + hh, f(1 + hh), 'd2');
      out.innerHTML = '第一個點固定在 t ＝ 1，第二個點在 t ＝ 1 ＋ <b>' + hh + '</b>。這段的平均速度（紅色割線的斜率）＝ (' + f(1 + hh).toFixed(4) + ' − 4.9) ÷ ' + hh + ' ＝ <b>' + m.toFixed(4) + '</b> m/s。' +
        (hh >= 0.5 ? '兩點離得遠，割線和曲線差很多。' : hh >= 0.1 ? '靠近了，割線越來越貼著曲線。' : '<span class="ok">幾乎重疊在綠色虛線（切線）上。</span>') + '間隔越小，答案越靠近 <b>9.8</b>：那就是 t ＝ 1 這一瞬間的速度，也就是導數。注意不能直接讓間隔等於 0，那樣會變成 0 ÷ 0。';
    }
    var A = L.slider(root, '兩點的間隔 h', 0, 5, 1, 0, function (v) { return HS[v]; }, upd);
    out = L.out(root); upd();
  });

  // ---- 第 11 章：救生員 ----
  L.def('lifeguard', function (root) {
    L.title(root, '在哪裡下水最快？');
    var fig = root.appendChild(L.svg(480, 170)), c = L.chart(480, 200, { xr: [0, 100], yr: [30, 60], xt: tk([0, 20, 40, 60, 80, 100]), yt: tk([30, 40, 50, 60]), xl: '在沙灘上跑的距離 x（m）', yl: '總時間（秒）' }), out, vr = 5, vs = 2;
    root.appendChild(c.el);
    function T(x) { return x / vr + Math.sqrt(1600 + (100 - x) * (100 - x)) / vs; }
    function upd() {
      clear(fig); c.clear();
      var x = A.get(), X = function (v) { return 430 - v * 3.6; }, best = 0, bt = 1e9;
      for (var i = 0; i <= 1000; i++) { var t = T(i / 10); if (t < bt) { bt = t; best = i / 10; } }
      L.add(fig, [s('rect', { x: 20, y: 10, width: 440, height: 110, fill: BLU, opacity: .15 }), s('rect', { x: 20, y: 120, width: 440, height: 40, fill: YEL, opacity: .25 }), L.wire([[430, 120], [X(x), 120]], 'c1'), L.wire([[X(x), 120], [70, 24]], 'c2'),
        s('circle', { cx: 430, cy: 120, r: 7, fill: BLU }), s('circle', { cx: 70, cy: 24, r: 7, fill: RED }), s('circle', { cx: X(x), cy: 120, r: 5, fill: 'currentColor' }), L.txt(430, 146, '救生員', 'middle', 'sm t1 b'), L.txt(84, 30, '溺水者', 'start', 'sm t2 b')]);
      c.fn(T, 'c1'); c.dot(x, Math.min(60, T(x)), 'd2'); c.dot(best, bt, 'd3');
      var sw = Math.sqrt(1600 + (100 - x) * (100 - x));
      out.innerHTML = '跑 <b>' + x + ' m</b>（' + (x / vr).toFixed(1) + ' 秒）再游 ' + sw.toFixed(1) + ' m（' + (sw / vs).toFixed(1) + ' 秒），一共 <b>' + T(x).toFixed(1) + ' 秒</b>。' +
        (Math.abs(x - best) < 1.5 ? '<span class="ok">這就是最快的走法，' + bt.toFixed(1) + ' 秒。</span>' : '最快是跑 ' + best.toFixed(1) + ' m（綠點），' + bt.toFixed(1) + ' 秒。') + (x === 0 ? '直接跳下去游直線距離最短，可是游得慢，反而最久。' : x === 100 ? '跑到正對面再游，游得最少，但也不是最快。' : '') +
        '跑 5 m/s、游 2 m/s。曲線的谷底就是導數等於 0 的地方，谷底附近很平，差幾公尺幾乎沒差。';
    }
    var A = L.slider(root, '在沙灘上跑多遠', 0, 100, 1, 50, function (v) { return v + ' m'; }, upd);
    out = L.out(root); upd();
  });

  // ---- 第 11 章：牛頓法 ----
  L.def('newton', function (root) {
    L.title(root, '一步一步逼近 √2');
    var c = L.chart(480, 260, { xr: [0.8, 3.2], yr: [-2, 8], xt: tk([1, 1.5, 2, 2.5, 3]), yt: tk([-2, 0, 2, 4, 6, 8]) }), xs, out, tbl = h('table', { 'class': 'lab-tbl' });
    root.appendChild(c.el);
    function f(x) { return x * x - 2; }
    function draw() {
      c.clear(); c.line([[0.8, 0], [3.2, 0]], 'ax'); c.fn(f, 'c1');
      for (var i = 0; i < xs.length - 1; i++) { c.line([[xs[i], 0], [xs[i], f(xs[i])]], 'g dash'); c.line([[xs[i], f(xs[i])], [xs[i + 1], 0]], 'c2'); c.dot(xs[i], f(xs[i]), 'd1'); }
      c.dot(xs[xs.length - 1], 0, 'd2'); c.dot(Math.SQRT2, 0, 'd3');
      var x = xs[xs.length - 1], err = Math.abs(x - Math.SQRT2);
      out.innerHTML = '走了 ' + (xs.length - 1) + ' 步，現在 x ＝ <b>' + x.toFixed(10) + '</b>，和真正的 √2 ＝ 1.4142135624 差 ' + (err < 1e-10 ? '不到 0.0000000001' : err.toFixed(10)) + '。' +
        (xs.length === 1 ? '按「走一步」：在目前的點畫切線，切線碰到 x 軸的地方就是下一個猜測。' : err < 1e-9 ? '<span class="ok">已經準到小數 9 位以上。</span>每走一步，正確的位數大約變兩倍，所以只要四五步。' : '每一步用的公式是 新 x ＝ x − f(x) ÷ f′(x) ＝ x − (x² − 2) ÷ (2x)。') + '路徑：' + xs.map(function (v) { return v.toFixed(4); }).join(' → ');
    }
    L.button(root, '走一步', function () { if (xs.length < 7) { var x = xs[xs.length - 1]; xs.push(x - f(x) / (2 * x)); draw(); } });
    L.button(root, '從 3 重來', function () { xs = [3]; draw(); }); L.button(root, '從 1 重來', function () { xs = [1]; draw(); });
    out = L.out(root); xs = [3]; draw();
  });

  // ---- 第 12 章：黎曼和 ----
  L.def('riemann', function (root) {
    L.title(root, '長方形切得越細，面積越準');
    var NS = [3, 6, 12, 30, 100, 300], c = L.chart(480, 270, { xr: [0, 3], yr: [0, 9.5], xt: tk([0, 1, 2, 3]), yt: tk([0, 3, 6, 9]), yl: 'v = t²' }), out, mode = 0;
    root.appendChild(c.el);
    function upd() {
      c.clear();
      var n = NS[A.get()], w = 3 / n, sum = 0;
      for (var i = 0; i < n; i++) {
        var t = mode === 0 ? (i + 1) * w : mode === 1 ? i * w : (i + 0.5) * w, y = t * t; sum += y * w;
        c.layer.appendChild(s('rect', { x: c.X(i * w), y: c.Y(y), width: c.X(w) - c.X(0), height: c.Y(0) - c.Y(y), fill: BLU, opacity: .35, stroke: n <= 30 ? BLU : 'none', 'stroke-width': 1 }));
      }
      c.fn(function (t) { return t * t; }, 'c2');
      out.innerHTML = '切成 <b>' + n + '</b> 條，每條寬 ' + (+w.toFixed(3)) + '，高度取每段的' + ['右端', '左端', '中點'][mode] + '。長方形面積加起來 ＝ <b>' + sum.toFixed(4) + '</b>；真正的面積是 9，差 ' + Math.abs(sum - 9).toFixed(4) + '。' +
        (mode === 0 ? '取右端：長方形都比曲線高，估出來偏大。' : mode === 1 ? '取左端：長方形都比曲線矮，估出來偏小。' : '取中點：一邊多一邊少，互相抵掉，同樣的條數準很多。') + (n >= 100 ? '<span class="ok">切到這麼細，幾乎看不出鋸齒。</span>' : '') + '條數趨近無限多的時候，和就是定積分。';
    }
    L.pick(root, ['取右端', '取左端', '取中點'], 0, function (i) { mode = i; upd(); });
    var A = L.slider(root, '切成幾條', 0, 5, 1, 0, function (v) { return NS[v] + ' 條'; }, upd);
    out = L.out(root); upd();
  });

  // ---- 第 15 章：無蓋盒子 ----
  L.def('box', function (root) {
    L.title(root, '角落剪多大，盒子裝最多？');
    var fig = root.appendChild(L.svg(480, 190)), c = L.chart(480, 200, { xr: [0, 15], yr: [0, 2200], xt: tk([0, 3, 5, 6, 9, 12, 15]), yt: tk([0, 500, 1000, 1500, 2000]), xl: '剪掉的邊長 x（cm）', yl: '體積（cm³）' }), out;
    root.appendChild(c.el);
    function V(x) { return x * (30 - 2 * x) * (30 - 2 * x); }
    function upd() {
      clear(fig); c.clear();
      var x = A.get(), u = 5, ox = 30, oy = 20, b = 30 - 2 * x;
      fig.appendChild(s('rect', { x: ox, y: oy, width: 150, height: 150, fill: 'none', 'class': 'w' }));
      [[0, 0], [30 - x, 0], [0, 30 - x], [30 - x, 30 - x]].forEach(function (q) { fig.appendChild(s('rect', { x: ox + q[0] * u, y: oy + q[1] * u, width: x * u, height: x * u, fill: RED, opacity: .35 })); });
      fig.appendChild(s('rect', { x: ox + x * u, y: oy + x * u, width: b * u, height: b * u, fill: BLU, opacity: .3 }));
      var bx = 250, by = 150, bw = b * 4.4, bd = b * 1.6, bh = x * 4.4;       // 盒子的斜視圖
      L.add(fig, [s('polygon', { points: L.pts([[bx, by], [bx + bw, by], [bx + bw + bd, by - bd * 0.6], [bx + bd, by - bd * 0.6]]), fill: BLU, opacity: .3, stroke: 'currentColor' }),
        L.wire([[bx, by], [bx, by - bh], [bx + bw, by - bh], [bx + bw, by], [bx, by]], 'w'), L.wire([[bx + bw, by - bh], [bx + bw + bd, by - bh - bd * 0.6], [bx + bw + bd, by - bd * 0.6], [bx + bw, by]], 'w'),
        L.wire([[bx, by - bh], [bx + bd, by - bh - bd * 0.6], [bx + bw + bd, by - bh - bd * 0.6]], 'w'), L.txt(bx + bw / 2, by + 18, '底 ' + b + ' × ' + b, 'middle', 'sm'), L.txt(bx - 6, by - bh / 2 + 4, '高 ' + x, 'end', 'sm')]);
      c.fn(V, 'c1'); c.dot(x, V(x), 'd2'); c.dot(5, 2000, 'd3');
      out.innerHTML = '四個角各剪掉 <b>' + x + ' × ' + x + '</b>：底面 ' + b + ' × ' + b + '、高 ' + x + '，體積 ＝ ' + x + ' × ' + b + '² ＝ <b>' + L.num(V(x), 0) + ' cm³</b>。' +
        (x === 5 ? '<span class="ok">這就是最大值 2000 cm³。</span>剪掉的邊長剛好是紙邊的六分之一。' : x < 5 ? '剪太少：底很大，可是盒子太淺。' : '剪太多：盒子很深，可是底變得很小。') + '對體積微分，令導數等於 0，解出來就是 x ＝ 5（綠點）。';
    }
    var A = L.slider(root, '剪掉的邊長 x', 0.5, 14.5, 0.5, 3, function (v) { return v + ' cm'; }, upd);
    out = L.out(root); upd();
  });

  // ---- 第 16 章：用正弦波疊方波 ----
  L.def('fourier', function (root) {
    L.title(root, '一個一個加上去，疊出方波');
    var c = L.chart(480, 240, { xr: [0, 6.2832], yr: [-1.5, 1.5], xt: [[0, '0'], [3.1416, 'π'], [6.2832, '2π']], yt: tk([-1, 0, 1]) }), out, last = false;
    root.appendChild(c.el);
    function upd() {
      c.clear();
      var n = A.get(), k = 2 * n - 1;
      c.line([[0, 0], [6.2832, 0]], 'g'); c.line([[0, 1], [3.1416, 1], [3.1416, -1], [6.2832, -1]], 'g dash');
      if (last) c.fn(function (x) { return 4 / Math.PI * Math.sin(k * x) / k; }, 'c2', 500);
      c.fn(function (x) { var y = 0; for (var i = 0; i < n; i++) y += Math.sin((2 * i + 1) * x) / (2 * i + 1); return 4 / Math.PI * y; }, 'c1', 600);
      var terms = []; for (var i = 0; i < Math.min(n, 4); i++) terms.push(i === 0 ? 'sin x' : 'sin ' + (2 * i + 1) + 'x/' + (2 * i + 1));
      out.innerHTML = '加了 <b>' + n + '</b> 個正弦波：' + terms.join(' ＋ ') + (n > 4 ? ' ＋ … ＋ sin ' + k + 'x/' + k : '') + '。' + (n === 1 ? '只有一個，就是普通的正弦波。' : n <= 3 ? '頂部開始變平，上面有小駝峰。' : n <= 10 ? '越來越像方波，波紋變細變小。' : '<span class="ok">幾乎就是方波。</span>') +
        (last ? '紅線是最後加上去的那一個：頻率 ' + k + ' 倍、大小只有 1/' + k + '。越後面的越小越密，負責把轉角修尖。' : '') + (n >= 5 ? '轉角旁邊那個小尖角不管加多少個都不會消失，高度大約固定超過 9%，這叫吉布斯現象。' : '') + '只用奇數倍的頻率，是因為方波上下對稱。';
    }
    var A = L.slider(root, '加幾個正弦波', 1, 30, 1, 1, function (v) { return v + ' 個'; }, upd);
    L.pick(root, ['只看總和', '也畫出最後加的那個'], 0, function (i) { last = i === 1; upd(); });
    out = L.out(root); upd();
  });
})();
