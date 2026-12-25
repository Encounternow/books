// 《AI 原理》的互動元件。底層在 theme/lab-core.js。
(function () {
  var L = Lab, h = L.h, s = L.s;
  var RED = '#e5534b', GRN = '#3fa55b', BLU = '#2f81f7', YEL = '#e5a50a', PUR = '#8e6fd8';
  function clear(e) { while (e.firstChild) e.removeChild(e.firstChild); }
  function neg(v) { return (v < 0 ? '−' : '') + Math.abs(+v.toFixed(2)); }

  // ---- 第 2 章：最近鄰 ----
  L.def('knn', function (root) {
    L.title(root, '新同學像誰？看最近的 k 個鄰居');
    var P = [[0, 8, 0], [1, 7, 0], [2, 6, 0], [3, 6, 0], [1, 5, 0], [5, 5, 2], [3, 4, 0], [5, 4, 2], [1, 3, 1], [2, 3, 1], [4, 3, 2], [2, 2, 1], [3, 2, 1], [4, 2, 2], [6, 2, 2], [2, 1, 1], [3, 1, 2], [5, 1, 2], [6, 1, 2], [7, 0, 2]], NM = ['國文', '數學', '體育'], COL = [BLU, GRN, RED], fig = root.appendChild(L.svg(480, 290)), out;
    function X(v) { return 50 + v * 52; } function Y(v) { return 250 - v * 27; }
    function upd() {
      clear(fig);
      var k = K.get(), q = [QX.get(), QY.get()], d = P.map(function (p, i) { return [Math.sqrt((p[0] - q[0]) * (p[0] - q[0]) + (p[1] - q[1]) * (p[1] - q[1])), i]; }).sort(function (a, b) { return a[0] - b[0]; }), near = d.slice(0, k), vote = [0, 0, 0];
      L.add(fig, [L.wire([[X(0) - 20, Y(0)], [X(7) + 20, Y(0)]], 'ax'), L.wire([[X(0), Y(0) + 10], [X(0), Y(8) - 10]], 'ax'), L.txt(X(7) + 20, Y(0) + 28, '每週運動天數', 'end', 'sm'), L.txt(X(0) + 6, Y(8) - 6, '每週閱讀小時', 'start', 'sm')]);
      for (var i = 0; i <= 7; i++) fig.appendChild(L.txt(X(i), Y(0) + 16, String(i), 'middle', 'sm'));
      near.forEach(function (e) { vote[P[e[1]][2]]++; fig.appendChild(L.wire([[X(q[0]), Y(q[1])], [X(P[e[1]][0]), Y(P[e[1]][1])]], 'g')); });
      P.forEach(function (p, i) { var inn = near.some(function (e) { return e[1] === i; }); L.add(fig, [s('circle', { cx: X(p[0]), cy: Y(p[1]), r: 11, fill: COL[p[2]], opacity: inn ? 1 : .35 }), L.txt(X(p[0]), Y(p[1]) + 4, NM[p[2]].charAt(0), 'middle', 'sm')]); });
      L.add(fig, [s('circle', { cx: X(q[0]), cy: Y(q[1]), r: 12, fill: 'none', stroke: 'currentColor', 'stroke-width': 3 }), L.txt(X(q[0]), Y(q[1]) + 5, '？', 'middle', 'sm b')]);
      var best = 0; vote.forEach(function (v, i) { if (v > vote[best]) best = i; }); var tie = vote.filter(function (v) { return v === vote[best]; }).length > 1;
      out.innerHTML = '新同學每週運動 ' + q[0] + ' 天、閱讀 ' + q[1] + ' 小時。最近的 <b>' + k + '</b> 個鄰居：國文 ' + vote[0] + ' 票、數學 ' + vote[1] + ' 票、體育 ' + vote[2] + ' 票 → ' + (tie ? '<span class="warn">平手</span>，要另外訂規則（例如選最近的那一個）。' : '預測 <b>' + NM[best] + '</b>。') +
        (k === 1 ? 'k ＝ 1 只聽最近的一個人：如果那個人剛好是特例，就會被帶歪。' : k >= 15 ? 'k 太大，幾乎是全班投票：不管新同學站哪裡，答案都是人數最多的那一類。' : '') + '這個方法沒有「訓練」，它只是把所有資料記下來，要預測時再去量距離。k 選奇數比較不會平手。';
    }
    var K = L.slider(root, 'k（看幾個鄰居）', 1, 19, 2, 3, String, upd), QX = L.slider(root, '新同學：運動天數', 0, 7, 0.5, 4, String, upd), QY = L.slider(root, '新同學：閱讀小時', 0, 8, 0.5, 4, String, upd);
    out = L.out(root); upd();
  });

  // ---- 第 4 章：矩陣是搬家的機器 ----
  L.def('matrix', function (root) {
    L.title(root, '改四個數字，看正方形被搬成什麼樣');
    var fig = root.appendChild(L.svg(480, 280)), out, S = [], PRE = [['拉寬', [2, 0, 0, 1]], ['推斜', [1, 1, 0, 1]], ['轉 90°', [0, -1, 1, 0]], ['上下翻', [1, 0, 0, -1]], ['壓扁', [1, 2, 0.5, 1]], ['不動', [1, 0, 0, 1]]];
    function upd() {
      clear(fig);
      var a = S[0].get(), b = S[1].get(), c = S[2].get(), d = S[3].get(), u = 44, ox = 240, oy = 150, T = function (x, y) { return [ox + (a * x + b * y) * u, oy - (c * x + d * y) * u]; }, det = a * d - b * c;
      for (var i = -5; i <= 5; i++) { fig.appendChild(L.wire([[ox + i * u, oy - 3 * u], [ox + i * u, oy + 3 * u]], 'g')); if (Math.abs(i) <= 3) fig.appendChild(L.wire([[ox - 5 * u, oy - i * u], [ox + 5 * u, oy - i * u]], 'g')); }
      L.add(fig, [L.wire([[ox - 5 * u, oy], [ox + 5 * u, oy]], 'ax'), L.wire([[ox, oy + 3 * u], [ox, oy - 3 * u]], 'ax'), s('polygon', { points: L.pts([[ox, oy], [ox + u, oy], [ox + u, oy - u], [ox, oy - u]]), fill: 'none', stroke: '#888', 'stroke-width': 2, 'stroke-dasharray': '5 4' }),
        s('polygon', { points: L.pts([T(0, 0), T(1, 0), T(1, 1), T(0, 1)]), fill: RED, opacity: .35, stroke: RED, 'stroke-width': 2.5 }), L.wire([T(0, 0), T(1, 0)], 'c1'), L.wire([T(0, 0), T(0, 1)], 'c3')]);
      out.innerHTML = 'M ＝ [[' + neg(a) + ', ' + neg(b) + '], [' + neg(c) + ', ' + neg(d) + ']]。藍色箭頭是 (1, 0) 被搬到的地方 → (' + neg(a) + ', ' + neg(c) + ')，剛好是矩陣的<b>第一欄</b>；綠色是 (0, 1) 被搬到 (' + neg(b) + ', ' + neg(d) + ')，是<b>第二欄</b>。所以讀矩陣的方法是：每一欄告訴你一根座標軸被搬去哪。紅色面積是原本的 <b>' + neg(Math.abs(det)) + '</b> 倍' + (Math.abs(det) < 0.01 ? '：<span class="warn">正方形被壓成一條線，資訊丟掉了，沒辦法搬回來。</span>' : det < 0 ? '，而且被翻了面（像照鏡子）。' : '。') + '神經網路的每一層，就是用一個很大的矩陣把資料搬家，再過一個彎一下的函數。';
    }
    [['a', 2], ['b', 0], ['c', 0], ['d', 1]].forEach(function (q) { S.push(L.slider(root, q[0], -2, 2, 0.5, q[1], neg, upd)); });
    L.pick(root, PRE.map(function (p) { return p[0]; }), 0, function (i) { PRE[i][1].forEach(function (v, j) { S[j].set(v); }); upd(); });
    out = L.out(root); upd();
  });

  // ---- 第 5 章：梯度下降 ----
  L.def('gd', function (root) {
    L.title(root, '學習率決定每一步跨多大');
    var c = L.chart(480, 260, { xr: [-3, 9], yr: [0, 40], xt: [-2, 0, 3, 6, 8].map(function (v) { return [v, neg(v)]; }), yt: [0, 10, 20, 30, 40].map(function (v) { return [v, String(v)]; }), xl: 'w', yl: '損失 L = (w − 3)² + 1' }), out, ws;
    root.appendChild(c.el);
    function f(w) { return (w - 3) * (w - 3) + 1; }
    function draw() {
      c.clear(); c.fn(f, 'c1'); c.line(ws.map(function (w) { return [w, f(w)]; }), 'c2'); ws.forEach(function (w, i) { if (w >= -3 && w <= 9) c.dot(w, Math.min(40, f(w)), i === ws.length - 1 ? 'd2' : 'd4'); });
      var w = ws[ws.length - 1], lr = A.get(), g = 2 * (w - 3);
      out.innerHTML = '走了 ' + (ws.length - 1) + ' 步，現在 w ＝ <b>' + (Math.abs(w) > 1e4 ? '爆掉了' : neg(w)) + '</b>，損失 ' + (f(w) > 1e6 ? '非常大' : neg(f(w))) + '。這裡的斜率是 2 × (w − 3) ＝ ' + (Math.abs(g) > 1e4 ? '很大' : neg(g)) + '，下一步：w − ' + lr + ' × 斜率。' +
        (lr < 0.1 ? '學習率很小：方向是對的，可是每步只挪一點點，要走很久。' : lr <= 0.6 ? '<span class="ok">學習率剛好：</span>穩穩地往谷底 w ＝ 3 靠近，而且越靠近步子越小（因為斜率變小了）。' : lr < 1 ? '學習率偏大：每一步都跨過谷底到對面，左右來回，但還是慢慢收斂。' : lr === 1 ? '<span class="warn">剛好 1：</span>永遠在兩個點之間來回跳，不會進步。' : '<span class="warn">學習率太大：每一步都跨得比上一步還遠，損失越來越大，這叫發散。</span>') + '按「走一步」多按幾次看看。';
    }
    var A = L.slider(root, '學習率', 0.02, 1.1, 0.02, 0.3, function (v) { return v.toFixed(2); }, function () { ws = [0]; draw(); });
    L.button(root, '走一步', function () { var w = ws[ws.length - 1]; if (ws.length < 40 && Math.abs(w) < 1e6) ws.push(w - A.get() * 2 * (w - 3)); draw(); });
    L.button(root, '走 10 步', function () { for (var i = 0; i < 10; i++) { var w = ws[ws.length - 1]; if (ws.length < 40 && Math.abs(w) < 1e6) ws.push(w - A.get() * 2 * (w - 3)); } draw(); });
    L.button(root, '從 w = 0 重來', function () { ws = [0]; draw(); });
    out = L.out(root); ws = [0]; draw();
  });

  // ---- 第 6 章：一個神經元 ----
  L.def('neuron', function (root) {
    L.title(root, '調權重，把四個點分成兩邊');
    var fig = root.appendChild(L.svg(480, 250)), out, target = 0, T = [['AND', [0, 0, 0, 1]], ['OR', [0, 1, 1, 1]], ['XOR', [0, 1, 1, 0]]], PT = [[0, 0], [0, 1], [1, 0], [1, 1]];
    function X(v) { return 150 + v * 150; } function Y(v) { return 190 - v * 130; }
    function upd() {
      clear(fig);
      var w1 = W1.get(), w2 = W2.get(), b = B.get(), ok = 0, pts = [];
      for (var gx = -0.4; gx <= 1.45; gx += 0.1) for (var gy = -0.3; gy <= 1.35; gy += 0.1) fig.appendChild(s('rect', { x: X(gx) - 7.5, y: Y(gy) - 6.5, width: 15, height: 13, fill: w1 * gx + w2 * gy + b > 0 ? GRN : RED, opacity: .13 }));
      PT.forEach(function (p, i) { var o = w1 * p[0] + w2 * p[1] + b > 0 ? 1 : 0, want = T[target][1][i]; if (o === want) ok++; L.add(fig, [s('circle', { cx: X(p[0]), cy: Y(p[1]), r: 12, fill: want ? '#111' : '#fff', stroke: o === want ? GRN : RED, 'stroke-width': 4 }), L.txt(X(p[0]) + 18, Y(p[1]) - 12, '(' + p[0] + ',' + p[1] + ')', 'start', 'sm')]); });
      L.add(fig, [L.txt(240, 246, '綠底：輸出 1　紅底：輸出 0　● 該是 1　○ 該是 0　外框綠 ＝ 答對', 'middle', 'sm')]);
      out.innerHTML = 'z ＝ ' + neg(w1) + '·x₁ ＋ ' + neg(w2) + '·x₂ ＋ (' + neg(b) + ')，z > 0 就輸出 1。目標是 <b>' + T[target][0] + '</b>：四個點答對 <b>' + ok + '</b> 個。' + (ok === 4 ? '<span class="ok">全對！</span>分界線就是 z ＝ 0 那條直線。' : target === 2 ? '<span class="warn">XOR 怎麼調都最多對 3 個。</span>兩個黑點在對角，一條直線不可能把它們和白點分開。這就是為什麼需要兩層以上的網路（第 7 章）。' : '提示：w₁ 和 w₂ 決定線的方向，b 決定線往哪邊平移。AND 試試 w₁ ＝ 1、w₂ ＝ 1、b ＝ −1.5。');
    }
    L.pick(root, T.map(function (t) { return t[0]; }), 0, function (i) { target = i; upd(); });
    var W1 = L.slider(root, 'w₁', -3, 3, 0.5, 2, neg, upd), W2 = L.slider(root, 'w₂', -3, 3, 0.5, 1, neg, upd), B = L.slider(root, 'b', -4, 4, 0.5, -2, neg, upd);
    out = L.out(root); upd();
  });

  // ---- 第 11 章：溫度 ----
  L.def('temp', function (root) {
    L.title(root, '溫度：同一張機率表，抽出來的字差很多');
    var W = ['河邊', '森林', '山坡', '學校', '月球'], LOGIT = [2.4, 1.3, 0.6, -0.4, -2], fig = root.appendChild(L.svg(480, 170)), out, last = [];
    function probs() { var t = A.get(), e = LOGIT.map(function (z) { return Math.exp(z / t); }), sum = e.reduce(function (a, b) { return a + b; }, 0); return e.map(function (v) { return v / sum; }); }
    function draw() {
      clear(fig);
      var p = probs();
      p.forEach(function (v, i) { L.add(fig, [L.txt(56, 24 + i * 30, W[i], 'end', 'sm b'), s('rect', { x: 64, y: 8 + i * 30, width: Math.max(2, v * 340), height: 22, rx: 3, fill: i === 4 ? RED : BLU, opacity: .8 }), L.txt(72 + v * 340, 24 + i * 30, (v * 100).toFixed(v < 0.01 ? 2 : 0) + '%', 'start', 'sm')]); });
      out.innerHTML = '「小狐狸每天去＿＿」，溫度 <b>' + A.get().toFixed(1) + '</b>。' + (last.length ? '抽 20 次：<b>' + last.join('、') + '</b>。' : '按「抽 20 次」看看。') + '<br>' + (A.get() <= 0.3 ? '溫度很低：機率幾乎全部集中在最高的那個字，每次都一樣。適合要正確、要穩定的工作。' : A.get() <= 1.2 ? '中等溫度：大部分是合理的字，偶爾換一個，讀起來比較自然。' : '<span class="warn">溫度很高：機率被拉平，連「月球」這種很不合理的字也常被抽到。</span>有創意，但也容易胡說。') + '溫度沒有改變模型知道什麼，只改變它「敢不敢選機率低的字」。同一個問題每次答案不同，就是因為這一步是用抽的。';
    }
    var A = L.slider(root, '溫度', 0.1, 3, 0.1, 1, function (v) { return v.toFixed(1); }, function () { last = []; draw(); });
    L.button(root, '抽 20 次', function () { var p = probs(); last = []; for (var k = 0; k < 20; k++) { var r = Math.random(), i = 0; while (r > p[i] && i < 4) { r -= p[i]; i++; } last.push(W[i]); } draw(); });
    out = L.out(root); draw();
  });
})();
