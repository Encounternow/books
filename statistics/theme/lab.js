// 《統計》的互動元件。底層在 theme/lab-core.js。
(function () {
  var L = Lab, h = L.h, s = L.s;
  var RED = '#e5534b', GRN = '#3fa55b', BLU = '#2f81f7', YEL = '#e5a50a';
  function clear(e) { while (e.firstChild) e.removeChild(e.firstChild); }
  function mean(a) { return a.reduce(function (x, y) { return x + y; }, 0) / a.length; }
  function median(a) { var b = a.slice().sort(function (x, y) { return x - y; }), n = b.length; return n % 2 ? b[(n - 1) / 2] : (b[n / 2 - 1] + b[n / 2]) / 2; }
  function gauss() { var u = 0; for (var i = 0; i < 6; i++) u += Math.random(); return (u - 3) / Math.sqrt(0.5); }
  // 在 svg 上畫一排長條：vals 的高度、x 從 x0 到 x1、底在 yb、最高 hmax
  function bars(fig, vals, x0, x1, yb, hmax, col, gap, top) {
    var mx = top || Math.max.apply(null, vals) || 1, w = (x1 - x0) / vals.length;
    vals.forEach(function (v, i) { if (v > 0) fig.appendChild(s('rect', { x: x0 + i * w + (gap || 0), y: yb - v / mx * hmax, width: Math.max(1, w - 2 * (gap || 0)), height: v / mx * hmax, fill: typeof col === 'function' ? col(i) : col, opacity: .8 })); });
    fig.appendChild(L.wire([[x0, yb], [x1, yb]], 'ax'));
  }

  // ---- 第 3 章：組距 ----
  L.def('binwidth', function (root) {
    L.title(root, '同一份資料，組距不同，形狀就不同');
    var D = [143, 146, 147, 148, 149, 150, 151, 152, 153, 154, 155, 156, 157, 158, 159, 160, 161, 163, 164, 167], WS = [1, 2, 5, 10, 15, 30], fig = root.appendChild(L.svg(480, 220)), out;
    function upd() {
      clear(fig);
      var w = WS[A.get()], n = Math.ceil(30 / w), c = [];
      for (var i = 0; i < n; i++) c[i] = 0;
      D.forEach(function (v) { c[Math.min(n - 1, Math.floor((v - 140) / w))]++; });
      bars(fig, c, 40, 460, 180, 150, BLU, n > 20 ? 0.5 : 1.5);
      for (i = 140; i <= 170; i += 5) fig.appendChild(L.txt(40 + (i - 140) / 30 * 420, 198, String(i), 'middle', 'sm'));
      c.forEach(function (v, i) { if (v && n <= 15) fig.appendChild(L.txt(40 + (i + 0.5) * 420 / n, 176 - v / Math.max.apply(null, c) * 150, String(v), 'middle', 'sm b')); });
      fig.appendChild(L.txt(460, 216, '身高（cm）', 'end', 'sm'));
      out.innerHTML = '20 個人的身高，每 <b>' + w + ' 公分</b>一組，分成 ' + n + ' 組。' + (w <= 2 ? '<span class="warn">切太細：</span>每組只有 0 到 2 個人，高高低低像梳子，看不出整體形狀。' : w === 5 ? '<span class="ok">剛好：</span>看得出中間多、兩邊少。' : w === 10 ? '有點粗：只剩三根，還看得出中間最多。' : '<span class="warn">切太粗：</span>幾乎所有人都擠在一兩根裡，什麼都看不出來。') + '資料一個數字都沒改，改的只有組距。一般 5 到 10 組最好讀。';
    }
    var A = L.slider(root, '組距', 0, 5, 1, 2, function (v) { return WS[v] + ' cm'; }, upd);
    out = L.out(root); upd();
  });

  // ---- 第 5 章：離群值、平均數和中位數 ----
  L.def('outlier', function (root) {
    L.title(root, '把最後一個人拉遠，誰跟著跑？');
    var B = [3200, 4500, 5000, 5600, 6200, 6800, 7500, 8100], fig = root.appendChild(L.svg(480, 150)), out;
    function upd() {
      clear(fig);
      var d = B.concat([A.get()]), m = mean(d), md = median(d), X = function (v) { return 30 + (v - 2000) / 38000 * 430; }, b = d.slice().sort(function (x, y) { return x - y; });
      fig.appendChild(L.wire([[30, 100], [460, 100]], 'ax'));
      for (var t = 5000; t <= 40000; t += 5000) { fig.appendChild(L.wire([[X(t), 96], [X(t), 104]], 'ax')); fig.appendChild(L.txt(X(t), 120, t / 1000 + 'k', 'middle', 'sm')); }
      d.forEach(function (v, i) { fig.appendChild(s('circle', { cx: X(v), cy: 100, r: 6, fill: i === 8 ? YEL : BLU, opacity: .8 })); });
      L.add(fig, [L.wire([[X(m), 40], [X(m), 96]], 'c2'), L.txt(X(m), 34, '平均 ' + Math.round(m), m > md ? 'start' : 'end', 'sm t2 b'), L.wire([[X(md), 62], [X(md), 96]], 'c3'), L.txt(X(md), 56, '中位數 ' + md, m > md ? 'end' : 'start', 'sm t3 b'), L.txt(460, 142, '每天步數', 'end', 'sm')]);
      var q1 = (b[1] + b[2]) / 2, q3 = (b[6] + b[7]) / 2, lim = q3 + 1.5 * (q3 - q1);
      out.innerHTML = '九個人的步數，黃點是可以拉的那一個：<b>' + A.get() + '</b> 步。平均數 <b>' + Math.round(m) + '</b>，中位數 <b>' + md + '</b>。' + (A.get() > lim ? '<span class="warn">黃點已經是離群值</span>（超過 Q3 ＋ 1.5 × 四分位距 ＝ ' + Math.round(lim) + '）。平均被它一路拉過去，中位數幾乎沒動。這種時候用中位數描述「一般人」比較準。' : '黃點還在大家附近，平均和中位數差不多。') + '平均數要用到每個數字的大小，所以怕極端值；中位數只看排在中間的是誰。';
    }
    var A = L.slider(root, '第九個人的步數', 3000, 40000, 500, 9000, String, upd);
    out = L.out(root); upd();
  });

  // ---- 第 6 章：截斷的 Y 軸 ----
  L.def('truncate', function (root) {
    L.title(root, 'Y 軸從哪裡開始，差距看起來就不一樣');
    var fig = root.appendChild(L.svg(480, 240)), out;
    function upd() {
      clear(fig);
      var y0 = A.get(), Y = function (v) { return 200 - (v - y0) / (100 - y0) * 170; };
      fig.appendChild(L.wire([[80, 30], [80, 200], [420, 200]], 'ax'));
      for (var i = 0; i <= 4; i++) { var v = y0 + (100 - y0) * i / 4; fig.appendChild(L.wire([[80, Y(v)], [420, Y(v)]], 'g')); fig.appendChild(L.txt(72, Y(v) + 5, (+v.toFixed(1)) + '%', 'end', 'sm')); }
      [[92, 'A 牌', BLU, 150], [95, 'B 牌', RED, 290]].forEach(function (q) { L.add(fig, [s('rect', { x: q[3], y: Y(q[0]), width: 70, height: 200 - Y(q[0]), fill: q[2], opacity: .8 }), L.txt(q[3] + 35, Y(q[0]) - 6, q[0] + '%', 'middle', 'b'), L.txt(q[3] + 35, 220, q[1], 'middle')]); });
      var ratio = (95 - y0) / (92 - y0);
      out.innerHTML = 'Y 軸從 <b>' + y0 + '%</b> 開始。真正的數字一直是 92% 和 95%，只差 3 個百分點（B 是 A 的 1.03 倍）；可是圖上 B 的長條是 A 的 <b>' + (ratio > 50 ? '幾十' : ratio.toFixed(1)) + ' 倍</b>高。' + (y0 === 0 ? '<span class="ok">從 0 開始，長條的高度比才等於數字的比。</span>' : y0 >= 88 ? '<span class="warn">差一點點被畫成差好幾倍。</span>看長條圖先看 Y 軸的起點。' : '起點越高，差距被放得越大。') + '折線圖可以不從 0 開始（看的是變化），長條圖不行（看的是高度）。';
    }
    var A = L.slider(root, 'Y 軸起點', 0, 91, 1, 90, function (v) { return v + '%'; }, upd);
    out = L.out(root); upd();
  });

  // ---- 第 7 章：大數法則 ----
  L.def('coin', function (root) {
    L.title(root, '擲越多次，正面比例越靠近 0.5');
    var c = L.chart(480, 240, { xr: [0, 4], yr: [0, 1], xt: [[0, '1'], [1, '10'], [2, '100'], [3, '1000'], [4, '1 萬']], yt: [[0, '0'], [0.25, '0.25'], [0.5, '0.5'], [0.75, '0.75'], [1, '1']], xl: '擲的次數', yl: '正面比例' }), out, n, hd, path;
    root.appendChild(c.el);
    function reset() { n = 0; hd = 0; path = []; draw(); }
    function flip(k) { for (var i = 0; i < k && n < 10000; i++) { n++; if (Math.random() < 0.5) hd++; if (n < 50 || n % Math.ceil(n / 60) === 0 || i === k - 1) path.push([Math.log(n) / Math.LN10, hd / n]); } draw(); }
    function draw() {
      c.clear(); c.line([[0, 0.5], [4, 0.5]], 'c3 dash'); if (path.length > 1) c.line(path, 'c1'); if (n) c.dot(Math.log(n) / Math.LN10, hd / n, 'd2');
      out.innerHTML = n === 0 ? '還沒擲。按下面的按鈕。' : '擲了 <b>' + n + '</b> 次：正面 ' + hd + '、反面 ' + (n - hd) + '，正面比例 <b>' + (hd / n).toFixed(3) + '</b>。正反面的次數差 ' + Math.abs(2 * hd - n) + ' 次。' +
        (n < 30 ? '次數少的時候，比例跳來跳去，0.3 或 0.7 都很常見。' : n < 1000 ? '曲線開始往 0.5 靠。' : '<span class="ok">比例很貼近 0.5 了。</span>注意「次數差」並沒有變成 0，常常還越來越大；它只是被越來越大的總次數稀釋掉。') + (n >= 10000 ? '（最多 1 萬次，按重來再玩。）' : '');
    }
    L.button(root, '擲 1 次', function () { flip(1); }); L.button(root, '擲 10 次', function () { flip(10); }); L.button(root, '擲 1000 次', function () { flip(1000); }); L.button(root, '重來', reset);
    out = L.out(root); reset();
  });

  // ---- 第 8 章：二項分布變成鐘形 ----
  L.def('binom', function (root) {
    L.title(root, '硬幣越多枚，山越像鐘');
    var fig = root.appendChild(L.svg(480, 220)), out;
    function upd() {
      clear(fig);
      var n = A.get(), p = [], c = 1;
      for (var k = 0; k <= n; k++) { p.push(c / Math.pow(2, n)); c = c * (n - k) / (k + 1); }
      bars(fig, p, 30, 460, 180, 150, function (i) { return Math.abs(i - n / 2) <= Math.sqrt(n) / 2 ? BLU : '#8cb9f5'; }, n > 30 ? 0.5 : 2);
      [0, Math.round(n / 2), n].forEach(function (k) { fig.appendChild(L.txt(30 + (k + 0.5) * 430 / (n + 1), 198, String(k), 'middle', 'sm')); });
      fig.appendChild(L.txt(460, 216, '正面個數', 'end', 'sm'));
      var sd = Math.sqrt(n) / 2, lo = Math.ceil(n / 2 - sd), hi = Math.floor(n / 2 + sd), in1 = 0; for (k = lo; k <= hi; k++) in1 += p[k];
      out.innerHTML = '一次擲 <b>' + n + '</b> 枚硬幣，每根長條是「剛好出現幾個正面」的機率。最可能的是 ' + (n % 2 ? (n - 1) / 2 + ' 或 ' + (n + 1) / 2 : n / 2) + ' 個（機率 ' + (Math.max.apply(null, p) * 100).toFixed(1) + '%）。平均 ' + n / 2 + '，標準差 ' + sd.toFixed(2) + '；深色的長條（平均 ± 1 個標準差以內）加起來是 ' + (in1 * 100).toFixed(0) + '%。' +
        (n <= 3 ? '枚數少，形狀是一格一格的階梯。' : n < 20 ? '開始像一座山。' : '<span class="ok">已經很像常態分布的鐘形。</span>') + '全部都是正面或全部都是反面的機率是 ' + (p[0] * 100 < 0.01 ? '不到 0.01%' : (p[0] * 100).toFixed(2) + '%') + '。';
    }
    var A = L.slider(root, '幾枚硬幣', 1, 60, 1, 5, function (v) { return v + ' 枚'; }, upd);
    out = L.out(root); upd();
  });

  // ---- 第 9 章：中央極限定理 ----
  L.def('clt', function (root) {
    L.title(root, '一顆骰子是平的，很多顆的平均是鐘形');
    var NS = [1, 2, 5, 10, 30], fig = root.appendChild(L.svg(480, 220)), out, cnt, tot, sum, sq;
    function reset() { cnt = []; for (var i = 0; i < 51; i++) cnt[i] = 0; tot = 0; sum = 0; sq = 0; draw(); }
    function go(k) { var n = NS[A.get()]; for (var i = 0; i < k; i++) { var t = 0; for (var j = 0; j < n; j++) t += 1 + Math.floor(Math.random() * 6); var m = t / n; cnt[Math.round((m - 1) * 10)]++; tot++; sum += m; sq += m * m; } draw(); }
    function draw() {
      clear(fig); bars(fig, cnt, 30, 460, 180, 150, BLU, 0.6);
      for (var v = 1; v <= 6; v++) fig.appendChild(L.txt(30 + ((v - 1) * 10 + 0.5) * 430 / 51, 198, String(v), 'middle', 'sm'));
      fig.appendChild(L.txt(460, 216, '這一次的平均', 'end', 'sm'));
      var n = NS[A.get()], sd = tot > 1 ? Math.sqrt(Math.max(0, sq / tot - sum / tot * sum / tot)) : 0;
      out.innerHTML = tot === 0 ? '每次擲 <b>' + n + '</b> 顆骰子，算平均，記一筆。按按鈕開始。' : '每次擲 <b>' + n + '</b> 顆算平均，做了 <b>' + tot + '</b> 次。這些平均的平均 ＝ ' + (sum / tot).toFixed(2) + '（理論 3.5），標準差 ＝ <b>' + sd.toFixed(2) + '</b>（理論 1.71 ÷ √' + n + ' ＝ ' + (1.71 / Math.sqrt(n)).toFixed(2) + '）。' +
        (n === 1 ? '只擲一顆：1 到 6 差不多一樣高，是平的。' : n === 2 ? '兩顆平均：變成三角形，3.5 最高。' : n <= 10 ? '已經是鐘形了。' : '又瘦又高的鐘形，幾乎都擠在 3.5 附近。') + '顆數變 4 倍，寬度才縮成一半。';
    }
    var A = L.slider(root, '每次擲幾顆', 0, 4, 1, 0, function (v) { return NS[v] + ' 顆'; }, function () { reset(); go(1000); });
    L.button(root, '做 10 次', function () { go(10); }); L.button(root, '做 1000 次', function () { go(1000); }); L.button(root, '清空', reset);
    out = L.out(root); reset(); go(1000);
  });

  // ---- 第 9 章：信賴區間 ----
  L.def('ci', function (root) {
    L.title(root, '95% 信賴區間：100 條裡大約 95 條包住');
    var fig = root.appendChild(L.svg(480, 330)), out, all = 0, hit = 0;
    function go() {
      clear(fig);
      var n = [5, 20, 80][A.get()], X = function (v) { return 240 + (v - 100) * 4; }, miss = 0;
      fig.appendChild(L.wire([[240, 8], [240, 322]], 'c3 dash'));
      for (var i = 0; i < 30; i++) {
        var t = 0; for (var j = 0; j < n; j++) t += 100 + 31 * gauss();
        var m = t / n, hw = 1.96 * 31 / Math.sqrt(n), ok = Math.abs(m - 100) <= hw, y = 16 + i * 10.3;
        L.add(fig, [L.wire([[Math.max(4, X(m - hw)), y], [Math.min(476, X(m + hw)), y]], ok ? 'c1' : 'c2'), s('circle', { cx: X(m), cy: y, r: 3, fill: ok ? BLU : RED })]);
        if (!ok) miss++; all++; if (ok) hit++;
      }
      out.innerHTML = '每條線是一次抽樣（抽 ' + n + ' 個）算出來的區間，綠色虛線是真正的平均 100 元。這 30 條裡有 <b>' + miss + '</b> 條沒包住（紅色）。到目前一共抽了 ' + all + ' 次，包住 ' + hit + ' 次，比例 <b>' + (hit / all * 100).toFixed(1) + '%</b>。' +
        '每一條的位置都不一樣，因為每次抽到的人不一樣；「95%」說的是這個方法長期下來的命中率，不是某一條區間有 95% 的機率。樣本越大，區間越窄：抽 ' + n + ' 個時半寬大約 ' + (1.96 * 31 / Math.sqrt(n)).toFixed(1) + ' 元。';
    }
    var A = L.slider(root, '每次抽幾個', 0, 2, 1, 1, function (v) { return [5, 20, 80][v] + ' 個'; }, function () { all = 0; hit = 0; go(); });
    L.button(root, '再抽 30 次', go);
    out = L.out(root); go();
  });

  // ---- 第 10 章：相關係數 ----
  L.def('corr', function (root) {
    L.title(root, 'r 的大小，對應點有多貼近一條直線');
    var Z = [], fig = root.appendChild(L.svg(480, 260)), out;
    for (var i = 0; i < 60; i++) Z.push([gauss(), gauss()]);
    function upd() {
      clear(fig);
      var r = A.get(), sx = 0, sy = 0, sxy = 0, sxx = 0, syy = 0, P = Z.map(function (z) { return [z[0], r * z[0] + Math.sqrt(1 - r * r) * z[1]]; });
      fig.appendChild(L.wire([[40, 20], [40, 240], [460, 240]], 'ax'));
      P.forEach(function (p) { sx += p[0]; sy += p[1]; });
      var mx = sx / 60, my = sy / 60; P.forEach(function (p) { sxy += (p[0] - mx) * (p[1] - my); sxx += (p[0] - mx) * (p[0] - mx); syy += (p[1] - my) * (p[1] - my); });
      P.forEach(function (p) { fig.appendChild(s('circle', { cx: Math.max(44, Math.min(456, 250 + p[0] * 62)), cy: Math.max(24, Math.min(236, 130 - p[1] * 34)), r: 4.5, fill: BLU, opacity: .75 })); });
      var rr = sxy / Math.sqrt(sxx * syy), a = Math.abs(r);
      out.innerHTML = '設定的 r ＝ <b>' + (r < 0 ? '−' : '') + a.toFixed(2) + '</b>；這 60 個點實際算出來是 ' + (rr < 0 ? '−' : '') + Math.abs(rr).toFixed(2) + '。' + (a >= 0.99 ? '全部排在一條直線上。' : a >= 0.7 ? '強相關：看得出明顯的方向。' : a >= 0.3 ? '中等：有方向，但散得很開。' : '弱或沒有相關：一團圓圓的雲，看不出方向。') + (r > 0.05 ? '往右上：一個大，另一個也傾向大。' : r < -0.05 ? '往右下：一個大，另一個傾向小。' : '') +
        '正負號只管方向，貼不貼近直線看絕對值。r 再高，也只說「一起變」，沒有說誰造成誰。';
    }
    var A = L.slider(root, '相關係數 r', -1, 1, 0.05, 0.7, function (v) { return (v < 0 ? '−' : '') + Math.abs(v).toFixed(2); }, upd);
    out = L.out(root); upd();
  });

  // ---- 第 11 章：自己找最貼的直線 ----
  L.def('fitline', function (root) {
    L.title(root, '自己調一條線，把誤差壓到最小');
    var xs = [1, 2, 2, 3, 4, 5, 5, 6, 7, 8], ys = [58, 55, 68, 62, 70, 65, 80, 78, 85, 82], c = L.chart(480, 270, { xr: [0, 9], yr: [45, 95], xt: [0, 2, 4, 6, 8].map(function (v) { return [v, String(v)]; }), yt: [50, 60, 70, 80, 90].map(function (v) { return [v, String(v)]; }), xl: '每天讀書時數', yl: '分數' }), out;
    root.appendChild(c.el);
    function sse(a, b) { var t = 0; xs.forEach(function (x, i) { var e = ys[i] - (a + b * x); t += e * e; }); return t; }
    function upd() {
      c.clear();
      var a = A.get(), b = B.get(), best = sse(53.2, 3.97), cur = sse(a, b);
      xs.forEach(function (x, i) { c.line([[x, ys[i]], [x, a + b * x]], 'c2'); });
      c.line([[0, a], [9, a + b * 9]], 'c1'); xs.forEach(function (x, i) { c.dot(x, ys[i], 'd1'); });
      out.innerHTML = '你的線：預測分數 ＝ <b>' + a + ' ＋ ' + b.toFixed(1) + ' × 時數</b>。紅色短線是每個人「實際 − 預測」的誤差（殘差）。誤差平方加起來 ＝ <b>' + Math.round(cur) + '</b>；最好的線（53.2 ＋ 3.97x）是 ' + Math.round(best) + '。' +
        (cur < best * 1.03 ? '<span class="ok">幾乎就是最好的那條了。</span>' : cur < best * 1.5 ? '很接近了，再微調看看。' : '還差得遠：先調斜率讓線和點群同一個方向，再調截距上下移。') + '「最小平方法」就是在找這個數字最小的那條線。平方的用意是讓大誤差被罰得更重，而且正負不會互相抵掉。';
    }
    var A = L.slider(root, '截距', 30, 75, 1, 60, String, upd), B = L.slider(root, '斜率', 0, 8, 0.1, 2, function (v) { return v.toFixed(1); }, upd);
    out = L.out(root); upd();
  });

  // ---- 第 12 章：洗牌檢定 ----
  L.def('perm', function (root) {
    L.title(root, '把標籤洗掉重貼：隨便分會差到 8 分嗎？');
    var S = [82, 75, 90, 68, 88, 79, 85, 73, 70, 78, 65, 84, 72, 60, 76, 71], fig = root.appendChild(L.svg(480, 220)), out, cnt, tot, big, last;
    function reset() { cnt = []; for (var i = 0; i < 41; i++) cnt[i] = 0; tot = 0; big = 0; last = null; draw(); }
    function go(k) {
      for (var t = 0; t < k; t++) {
        var a = S.slice(); for (var i = 15; i > 0; i--) { var j = Math.floor(Math.random() * (i + 1)), x = a[i]; a[i] = a[j]; a[j] = x; }
        var d = (a.slice(0, 8).reduce(function (p, q) { return p + q; }, 0) - a.slice(8).reduce(function (p, q) { return p + q; }, 0)) / 8;
        cnt[Math.max(0, Math.min(40, Math.round(d + 20)))]++; tot++; if (d >= 8) big++; last = d;
      }
      draw();
    }
    function draw() {
      clear(fig); bars(fig, cnt, 30, 460, 180, 150, function (i) { return i - 20 >= 8 ? RED : BLU; }, 1);
      [-16, -8, 0, 8, 16].forEach(function (v) { fig.appendChild(L.txt(30 + (v + 20.5) * 430 / 41, 198, (v < 0 ? '−' : '') + Math.abs(v), 'middle', 'sm')); });
      L.add(fig, [L.wire([[30 + 28 * 430 / 41, 20], [30 + 28 * 430 / 41, 180]], 'c2 dash'), L.txt(30 + 28.4 * 430 / 41, 30, '實際差 8 分', 'start', 'sm t2'), L.txt(460, 216, '新 A 組平均 − 新 B 組平均', 'end', 'sm')]);
      out.innerHTML = tot === 0 ? '原本 A 組平均 80、B 組平均 72，差 8 分。把 16 個分數洗勻、隨便分成兩組，看看會差多少。' : '洗了 <b>' + tot + '</b> 次' + (last !== null ? '（最後一次差 ' + (last < 0 ? '−' : '') + Math.abs(last).toFixed(2) + ' 分）' : '') + '。差距 ≥ 8 分的有 ' + big + ' 次（紅色），佔 <b>' + (big / tot * 100).toFixed(1) + '%</b>。' +
        (tot < 200 ? '次數還少，多洗幾次比例才會穩。' : big / tot < 0.05 ? '<span class="ok">不到 5%：</span>「隨便分」很少差到這麼多，所以 8 分不太像是碰巧。這個比例就是 p 值的想法。' : '超過 5%：隨便分也常常差到這麼多，8 分還不足以說有差別。') + '注意這只說「不太像巧合」，沒有證明巧克力一定有效。';
    }
    L.button(root, '洗 1 次', function () { go(1); }); L.button(root, '洗 100 次', function () { go(100); }); L.button(root, '洗 5000 次', function () { go(5000); }); L.button(root, '重來', reset);
    out = L.out(root); reset();
  });
})();
