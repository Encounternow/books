// 《數學》第一本的互動元件。底層在 theme/lab-core.js。
(function () {
  var L = Lab, h = L.h, s = L.s, num = L.num;
  var RED = '#e5534b', GRN = '#3fa55b', BLU = '#2f81f7', YEL = '#e5a50a', PUR = '#8e6fd8';
  function clear(e) { while (e.firstChild) e.removeChild(e.firstChild); }
  function neg(v) { return v < 0 ? '−' + (-v) : String(v); }
  function par(v) { return v < 0 ? '(−' + (-v) + ')' : String(v); }
  function gcd(a, b) { while (b) { var t = a % b; a = b; b = t; } return a; }
  function plane(fig, x0, y0, u, xr, yr) {
    for (var i = xr[0]; i <= xr[1]; i++) fig.appendChild(L.wire([[x0 + i * u, y0 - yr[0] * u], [x0 + i * u, y0 - yr[1] * u]], 'g'));
    for (i = yr[0]; i <= yr[1]; i++) fig.appendChild(L.wire([[x0 + xr[0] * u, y0 - i * u], [x0 + xr[1] * u, y0 - i * u]], 'g'));
    fig.appendChild(L.wire([[x0 + xr[0] * u, y0], [x0 + xr[1] * u, y0]], 'ax')); fig.appendChild(L.wire([[x0, y0 - yr[0] * u], [x0, y0 - yr[1] * u]], 'ax'));
    for (i = xr[0]; i <= xr[1]; i++) if (i) fig.appendChild(L.txt(x0 + i * u, y0 + 16, neg(i), 'middle', 'sm'));
    for (i = yr[0]; i <= yr[1]; i++) if (i) fig.appendChild(L.txt(x0 - 6, y0 - i * u + 5, neg(i), 'end', 'sm'));
  }

  // ---- 第 1 章：在數線上加減 ----
  L.def('numline', function (root) {
    L.title(root, '加正數往右走，加負數往左走');
    var fig = root.appendChild(L.svg(480, 120)), out;
    function upd() {
      clear(fig);
      var a = p.get(), b = q.get(), r = a + b, X = function (v) { return 240 + v * 13; };
      fig.appendChild(L.wire([[20, 80], [460, 80]]));
      for (var i = -16; i <= 16; i++) { fig.appendChild(L.wire([[X(i), 74], [X(i), 86]], i % 4 ? 'g' : 'w')); if (i % 4 === 0) fig.appendChild(L.txt(X(i), 106, neg(i), 'middle', 'sm')); }
      if (b !== 0) L.add(fig, [L.wire([[X(a), 50], [X(r), 50]], b > 0 ? 'c3' : 'c2'), s('polygon', { points: L.pts([[X(r), 50], [X(r) - (b > 0 ? 10 : -10), 44], [X(r) - (b > 0 ? 10 : -10), 56]]), fill: b > 0 ? GRN : RED })]);
      L.add(fig, [s('circle', { cx: X(a), cy: 80, r: 7, fill: BLU }), s('circle', { cx: X(r), cy: 80, r: 7, fill: RED, opacity: .8 }), L.txt(X(a), 30, '起點 ' + neg(a), 'middle', 't1 b'), L.txt(X(r), 68, '', 'middle')]);
      out.innerHTML = neg(a) + ' ＋ ' + par(b) + '：從 ' + neg(a) + ' 出發，' + (b === 0 ? '不動' : '往' + (b > 0 ? '右' : '左') + '走 ' + Math.abs(b) + ' 格') + '，停在 <b>' + neg(r) + '</b>。' +
        (b < 0 ? '加一個負數，就是往左走；所以 ' + neg(a) + ' ＋ ' + par(b) + ' 和 ' + neg(a) + ' − ' + (-b) + ' 是同一件事。' : b > 0 ? '加正數往右走，數字變大。' : '加 0 等於沒動。') + (a < 0 && r > 0 || a > 0 && r < 0 ? '這次跨過了 0。' : '');
    }
    var p = L.slider(root, '起點', -8, 8, 1, 3, neg, upd), q = L.slider(root, '加上', -8, 8, 1, -5, neg, upd);
    out = L.out(root); upd();
  });

  // ---- 第 2 章：分數乘法 ----
  L.def('fracmul', function (root) {
    L.title(root, '分數乘分數，就是「取一部分的一部分」');
    var fig = root.appendChild(L.svg(480, 220)), out;
    function upd() {
      clear(fig);
      var b = bb.get(), a = Math.min(aa.get(), b), d = dd.get(), c = Math.min(cc.get(), d), W = 300, H = 180, cw = W / b, rh = H / d;
      for (var r = 0; r < d; r++) for (var k = 0; k < b; k++) fig.appendChild(s('rect', { x: 90 + k * cw, y: 20 + r * rh, width: cw, height: rh, fill: k < a && r < c ? PUR : k < a ? BLU : r < c ? RED : 'none', opacity: k < a && r < c ? .75 : .28, stroke: 'currentColor', 'stroke-width': 1.2 }));
      var g = gcd(a * c, b * d);
      out.innerHTML = '直的切 ' + b + ' 份取 ' + a + ' 份（藍），橫的切 ' + d + ' 份取 ' + c + ' 份（紅）。整個長方形被切成 ' + b + ' × ' + d + ' ＝ ' + (b * d) + ' 格，兩種顏色重疊的紫色有 ' + a + ' × ' + c + ' ＝ ' + (a * c) + ' 格。所以 ' + a + '/' + b + ' × ' + c + '/' + d + ' ＝ <b>' + (a * c) + '/' + (b * d) + '</b>' +
        (g > 1 ? '，約分後是 <b>' + (a * c / g) + (b * d / g > 1 ? '/' + (b * d / g) : '') + '</b>' : '') + '。分子乘分子、分母乘分母，就是在數這些格子。' + (a < b || c < d ? '乘上一個比 1 小的分數，結果會變小。' : '');
    }
    var aa = L.slider(root, '第一個分數的分子', 1, 6, 1, 3, String, upd), bb = L.slider(root, '第一個分數的分母', 2, 6, 1, 4, String, upd), cc = L.slider(root, '第二個分數的分子', 1, 6, 1, 2, String, upd), dd = L.slider(root, '第二個分數的分母', 2, 6, 1, 3, String, upd);
    out = L.out(root); upd();
  });

  // ---- 第 5 章：天平解方程式 ----
  L.def('balance', function (root) {
    L.title(root, '兩邊做一樣的事，天平才會平');
    var A = 3, B = 1, X = 5, st = 0, out, big = h('p', { style: 'font-size:1.5em;font-weight:700;text-align:center;margin:8px 0' }), log = h('ol', { style: 'margin:4px 0 4px 1.2em' }), b1, b2;
    function show() {
      var C = A * X + B;
      big.textContent = st === 0 ? A + 'x ＋ ' + B + ' ＝ ' + C : st === 1 ? A + 'x ＝ ' + (C - B) : 'x ＝ ' + X;
      b1.disabled = st !== 0; b2.disabled = st !== 1; b1.style.opacity = st !== 0 ? .4 : 1; b2.style.opacity = st !== 1 ? .4 : 1;
      b1.textContent = '兩邊都減 ' + B; b2.textContent = '兩邊都除以 ' + A;
      out.innerHTML = st === 0 ? '左盤有 ' + A + ' 個信封（每個裝 x 枚）加 ' + B + ' 枚硬幣，右盤有 ' + C + ' 枚。目標是讓左邊只剩一個 x。先把多出來的 ' + B + ' 枚拿掉。' : st === 1 ? '左邊剩 ' + A + ' 個信封，右邊剩 ' + (C - B) + ' 枚。把兩邊都平分成 ' + A + ' 份。' :
        '<span class="ok">解出來了：x ＝ ' + X + '。</span>驗算：' + A + ' × ' + X + ' ＋ ' + B + ' ＝ ' + C + ' ✓。每一步都對兩邊做一樣的事，所以天平一直是平的。';
    }
    root.appendChild(big);
    b1 = L.button(root, '', function () { st = 1; log.appendChild(h('li', { text: '兩邊都減 ' + B + ' → ' + A + 'x ＝ ' + (A * X) })); show(); });
    b2 = L.button(root, '', function () { st = 2; log.appendChild(h('li', { text: '兩邊都除以 ' + A + ' → x ＝ ' + X })); show(); });
    L.button(root, '換一題', function () { A = 2 + Math.floor(Math.random() * 5); B = 1 + Math.floor(Math.random() * 9); X = 1 + Math.floor(Math.random() * 9); st = 0; clear(log); show(); });
    root.appendChild(log); out = L.out(root); show();
  });

  // ---- 第 6 章：斜率和截距 ----
  L.def('line', function (root) {
    L.title(root, '改斜率和截距，看直線怎麼動');
    var fig = root.appendChild(L.svg(480, 330)), out;
    function upd() {
      clear(fig);
      var m = a.get(), b = c.get(), x0 = 240, y0 = 170, u = 30;
      plane(fig, x0, y0, u, [-7, 7], [-5, 5]);
      var p = [], cl = function (x) { return [x0 + x * u, y0 - (m * x + b) * u]; };
      for (var x = -7; x <= 7; x += 0.5) { var y = m * x + b; if (y >= -5.2 && y <= 5.2) p.push(cl(x)); }
      if (p.length > 1) fig.appendChild(L.wire(p, 'c1'));
      if (Math.abs(b) <= 5) fig.appendChild(s('circle', { cx: x0, cy: y0 - b * u, r: 6, fill: RED }));
      if (m !== 0 && Math.abs(b + m) <= 5 && Math.abs(b) <= 5) L.add(fig, [L.wire([[x0, y0 - b * u], [x0 + u, y0 - b * u], [x0 + u, y0 - (b + m) * u]], 'c2 dash'), L.txt(x0 + u + 6, y0 - (b + m / 2) * u + 5, (m > 0 ? '上 ' : '下 ') + Math.abs(m), 'start', 'sm t2')]);
      var eq = 'y ＝ ' + (m === 0 ? '' : (m === 1 ? '' : m === -1 ? '−' : neg(m)) + 'x') + (b === 0 ? (m === 0 ? '0' : '') : (m === 0 ? neg(b) : (b > 0 ? ' ＋ ' + b : ' − ' + (-b))));
      out.innerHTML = '<b>' + eq + '</b>。斜率 ' + neg(m) + '：每往右 1 格，' + (m === 0 ? '高度不變，是一條水平線' : '就往' + (m > 0 ? '上' : '下') + ' ' + Math.abs(m) + ' 格') + '。截距 ' + neg(b) + '：直線在 y 軸上穿過 (0, ' + neg(b) + ')（紅點）。' +
        (m > 0 ? '斜率是正的，往右上走；數字越大越陡。' : m < 0 ? '斜率是負的，往右下走。' : '') + '改截距只會讓整條線上下平移，不會變斜。';
    }
    var a = L.slider(root, '斜率 m', -3, 3, 0.5, 2, neg, upd), c = L.slider(root, '截距 b', -4, 4, 1, 1, neg, upd);
    out = L.out(root); upd();
  });

  // ---- 第 7 章：三角形內角和 ----
  L.def('tri', function (root) {
    L.title(root, '怎麼拉，三個角加起來都是 180°');
    var fig = root.appendChild(L.svg(480, 296)), out;
    function arc(cx, cy, r, a0, a1, col) { var p = [[cx, cy]]; for (var i = 0; i <= 20; i++) { var t = a0 + (a1 - a0) * i / 20; p.push([cx + r * Math.cos(t), cy - r * Math.sin(t)]); } return s('polygon', { points: L.pts(p), fill: col, opacity: .55 }); }
    function upd() {
      clear(fig);
      var B = a.get(), C = Math.min(c.get(), 170 - B), A = 180 - B - C, rb = B * Math.PI / 180, rc = C * Math.PI / 180, bx = 90, cx = 390, by = 190, t = (cx - bx) * Math.sin(rc) / Math.sin(rb + rc), ax = bx + t * Math.cos(rb), ay = by - t * Math.sin(rb);
      var sc = ay < 20 ? (by - 20) / (by - ay) : 1; ax = bx + (ax - bx) * sc; ay = by - (by - ay) * sc; var cx2 = bx + (cx - bx) * sc;
      L.add(fig, [arc(bx, by, 34, 0, rb, BLU), arc(cx2, by, 34, Math.PI - rc, Math.PI, RED), arc(ax, ay, 30, Math.PI + rb, 2 * Math.PI - rc, GRN), s('polygon', { points: L.pts([[bx, by], [cx2, by], [ax, ay]]), 'class': 'w' }),
        L.txt(bx - 8, by + 18, 'B ' + B + '°', 'middle', 't1 b'), L.txt(cx2 + 8, by + 18, 'C ' + C + '°', 'middle', 't2 b'), L.txt(ax, ay - 8, 'A ' + A + '°', 'middle', 't3 b'),
        L.wire([[120, 264], [360, 264]], 'w'), arc(240, 264, 44, 0, rc, RED), arc(240, 264, 44, rc, rc + A * Math.PI / 180, GRN), arc(240, 264, 44, Math.PI - rb, Math.PI, BLU), L.txt(240, 284, '三個角拼在一起 ＝ 一條直線', 'middle', 'sm')]);
      out.innerHTML = '∠B ＝ ' + B + '°、∠C ＝ ' + C + '°，剩下的 ∠A 一定是 180 − ' + B + ' − ' + C + ' ＝ <b>' + A + '°</b>。下面把三個角剪下來拼在一起，永遠剛好鋪滿半圈。' +
        (A === 90 || B === 90 || C === 90 ? '有一個角是 90°：直角三角形。' : A > 90 || B > 90 || C > 90 ? '有一個角超過 90°：鈍角三角形。一個三角形最多只能有一個鈍角，因為兩個就超過 180° 了。' : '三個角都小於 90°：銳角三角形。');
    }
    var a = L.slider(root, '∠B', 20, 130, 5, 60, function (x) { return x + '°'; }, upd), c = L.slider(root, '∠C', 20, 130, 5, 50, function (x) { return x + '°'; }, upd);
    out = L.out(root); upd();
  });

  // ---- 第 8 章：圓面積 ----
  L.def('circle', function (root) {
    L.title(root, '切得越細，越像長方形');
    var NS = [4, 8, 16, 32, 64], fig = root.appendChild(L.svg(480, 190)), out;
    function upd() {
      clear(fig);
      var n = NS[a.get()], r = 60, cx = 80, cy = 95, w = Math.PI * r / (n / 2), hw = r * Math.sin(Math.PI / n), hh = r * Math.cos(Math.PI / n), x0 = 190;
      for (var i = 0; i < n; i++) {
        var a0 = i / n * 2 * Math.PI, a1 = (i + 1) / n * 2 * Math.PI;
        fig.appendChild(s('path', { d: 'M' + cx + ' ' + cy + 'L' + (cx + r * Math.cos(a0)) + ' ' + (cy + r * Math.sin(a0)) + 'A' + r + ' ' + r + ' 0 0 1 ' + (cx + r * Math.cos(a1)) + ' ' + (cy + r * Math.sin(a1)) + 'z', fill: i % 2 ? BLU : RED, opacity: .55, stroke: 'currentColor', 'stroke-width': .6 }));
        var k = Math.floor(i / 2), sx = (Math.PI * r) / (n / 2) * 1.18, up = i % 2 === 0, bx = x0 + k * sx + (up ? 0 : sx / 2);
        fig.appendChild(s('polygon', { points: up ? L.pts([[bx, 125], [bx + sx, 125], [bx + sx / 2, 125 - r]]) : L.pts([[bx, 125 - r], [bx + sx, 125 - r], [bx + sx / 2, 125]]), fill: up ? RED : BLU, opacity: .55, stroke: 'currentColor', 'stroke-width': .6 }));
      }
      L.add(fig, [L.wire([[x0, 142], [x0 + Math.PI * r * 1.18, 142]], 'w hot'), L.txt(x0 + Math.PI * r * 0.59, 162, '底 ≈ 半個圓周 ＝ πr', 'middle', 'sm t2'), L.txt(x0, 56, '高 ≈ 半徑 r', 'start', 'sm t1')]);
      out.innerHTML = '把圓切成 <b>' + n + '</b> 片，一正一反排成一排。' + (n <= 8 ? '片數少的時候，上下邊還是波浪形，不太像。' : n <= 16 ? '邊緣的波浪變小了，開始像平行四邊形。' : '<span class="ok">幾乎就是一個長方形：</span>底是半個圓周 πr，高是半徑 r。') + '面積 ＝ 底 × 高 ＝ πr × r ＝ <b>πr²</b>。圓沒有變大也沒有變小，只是換個排法。';
    }
    var a = L.slider(root, '切成幾片', 0, 4, 1, 1, function (x) { return NS[x] + ' 片'; }, upd);
    out = L.out(root); upd();
  });

  // ---- 第 9 章：畢氏定理 ----
  L.def('pythag', function (root) {
    L.title(root, '改兩股的長度，看斜邊上的正方形');
    var fig = root.appendChild(L.svg(480, 330)), out;
    function upd() {
      clear(fig);
      var a = p.get(), b = q.get(), c = Math.sqrt(a * a + b * b), u = Math.min(15, 250 / (a + b + Math.max(a, b))), ox = 190 + (a - b) * u * 0.3, oy = 60 + (b + Math.min(a, b) * 0.2) * u + 60;
      oy = 40 + (b + a) * u; ox = 40 + (a + b) * u;
      var A = [ox - a * u, oy], B = [ox, oy - b * u];
      L.add(fig, [s('rect', { x: ox - a * u, y: oy, width: a * u, height: a * u, fill: RED, opacity: .4, stroke: 'currentColor', 'stroke-width': 1.5 }), s('rect', { x: ox, y: oy - b * u, width: b * u, height: b * u, fill: BLU, opacity: .4, stroke: 'currentColor', 'stroke-width': 1.5 }),
        s('polygon', { points: L.pts([A, B, [B[0] - b * u, B[1] - a * u], [A[0] - b * u, A[1] - a * u]]), fill: PUR, opacity: .45, stroke: 'currentColor', 'stroke-width': 1.5 }), s('polygon', { points: L.pts([[ox, oy], A, B]), fill: YEL, opacity: .8, stroke: 'currentColor', 'stroke-width': 2 }),
        L.txt(ox - a * u / 2, oy + a * u / 2 + 6, String(a * a), 'middle', 'b'), L.txt(ox + b * u / 2, oy - b * u / 2 + 6, String(b * b), 'middle', 'b'), L.txt((A[0] + B[0]) / 2 - b * u / 2, (A[1] + B[1]) / 2 - a * u / 2 + 6, String(a * a + b * b), 'middle', 'b')]);
      var whole = Math.abs(c - Math.round(c)) < 1e-9;
      out.innerHTML = '兩股 a ＝ ' + a + '、b ＝ ' + b + '：a² ＋ b² ＝ ' + (a * a) + ' ＋ ' + (b * b) + ' ＝ <b>' + (a * a + b * b) + '</b>，這就是斜邊上那個正方形的面積。斜邊 c ＝ √' + (a * a + b * b) + ' ' + (whole ? '＝ <b>' + Math.round(c) + '</b>。<span class="ok">剛好是整數！</span>(' + Math.min(a, b) + ', ' + Math.max(a, b) + ', ' + Math.round(c) + ') 是一組畢氏數。' : '≈ <b>' + c.toFixed(2) + '</b>，不是整數。大部分的直角三角形斜邊都不是整數。') + '試試看 3 和 4、5 和 12、6 和 8。';
    }
    var p = L.slider(root, '股 a', 1, 12, 1, 3, String, upd), q = L.slider(root, '股 b', 1, 12, 1, 4, String, upd);
    out = L.out(root); upd();
  });

  // ---- 第 10 章：擲兩顆骰子 ----
  L.def('dice', function (root) {
    L.title(root, '擲很多次，哪個點數和最常出現');
    var cnt = [], n = 0, fig = root.appendChild(L.svg(480, 230)), out, last = '';
    function reset() { cnt = []; for (var i = 0; i <= 12; i++) cnt[i] = 0; n = 0; last = ''; }
    function roll(k) { for (var i = 0; i < k; i++) { var a = 1 + Math.floor(Math.random() * 6), b = 1 + Math.floor(Math.random() * 6); cnt[a + b]++; n++; last = a + ' 和 ' + b; } draw(); }
    function draw() {
      clear(fig);
      var mx = Math.max(1, Math.max.apply(null, cnt), n / 6 * 1.15);
      fig.appendChild(L.wire([[30, 190], [460, 190]], 'ax'));
      for (var sum = 2; sum <= 12; sum++) {
        var x = 40 + (sum - 2) * 38, hgt = cnt[sum] / mx * 160, th = (6 - Math.abs(7 - sum)) / 36 * n / mx * 160;
        L.add(fig, [s('rect', { x: x, y: 190 - hgt, width: 28, height: hgt, fill: sum === 7 ? YEL : BLU, opacity: .8 }), L.wire([[x - 3, 190 - th], [x + 31, 190 - th]], 'c2'), L.txt(x + 14, 208, String(sum), 'middle', 'sm b'), cnt[sum] ? L.txt(x + 14, 186 - hgt, String(cnt[sum]), 'middle', 'sm') : null]);
      }
      fig.appendChild(L.txt(458, 226, '點數和　　紅線 ＝ 理論上該有的次數', 'end', 'sm'));
      out.innerHTML = n === 0 ? '還沒擲。先猜：2 到 12 這十一種點數和，哪一個最常出現？' : '擲了 <b>' + n + '</b> 次' + (last ? '（最後一次是 ' + last + '）' : '') + '。和是 7 的出現 ' + cnt[7] + ' 次，佔 <b>' + (cnt[7] / n * 100).toFixed(1) + '%</b>；理論值是 6/36 ≈ 16.7%。' +
        (n < 50 ? '次數還少，長條高高低低，和紅線差很多是正常的。' : n < 1000 ? '次數變多，形狀開始像一座山：中間高、兩邊低。' : '<span class="ok">擲得夠多，長條幾乎貼著紅線。</span>機率說的不是下一次會擲出什麼，而是擲很多次以後的比例。');
    }
    L.button(root, '擲 1 次', function () { roll(1); }); L.button(root, '擲 10 次', function () { roll(10); }); L.button(root, '擲 1000 次', function () { roll(1000); }); L.button(root, '重來', function () { reset(); draw(); });
    out = L.out(root); reset(); draw();
  });
})();
