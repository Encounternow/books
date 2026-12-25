// 《經濟》的互動元件。底層在 theme/lab-core.js。
(function () {
  var L = Lab, h = L.h, s = L.s;
  var RED = '#e5534b', GRN = '#3fa55b', BLU = '#2f81f7', YEL = '#e5a50a';
  function clear(e) { while (e.firstChild) e.removeChild(e.firstChild); }
  function tk(a, f) { return a.map(function (v) { return [v, f ? f(v) : String(v)]; }); }
  function money(v) { return L.num(Math.round(v), 0); }

  // ---- 第 4 章：短缺與過剩 ----
  L.def('market', function (root) {
    L.title(root, '把價格定在別的地方，會怎樣？');
    var c = L.chart(480, 270, { xr: [0, 120], yr: [5, 35], xt: tk([0, 20, 40, 60, 80, 100, 120]), yt: tk([10, 15, 20, 25, 30]), xl: '數量（杯）', yl: '價格（元）' }), out;
    root.appendChild(c.el);
    function upd() {
      c.clear();
      var p = A.get(), qd = 140 - 4 * p, qs = 4 * p - 20;
      c.line([[20, 30], [100, 10]], 'c1'); c.line([[20, 10], [100, 30]], 'c3'); c.line([[0, p], [120, p]], 'g dash');
      if (qd !== qs) c.layer.appendChild(s('rect', { x: c.X(Math.min(qd, qs)), y: c.Y(p) - 5, width: Math.abs(c.X(qd) - c.X(qs)), height: 10, fill: qd > qs ? RED : YEL, opacity: .6 }));
      c.dot(qd, p, 'd1'); c.dot(qs, p, 'd3'); c.text(22, 31.5, '需求', 'start', 'sm t1 b'); c.text(98, 31.5, '供給', 'end', 'sm t3 b');
      out.innerHTML = '價格定 <b>' + p + ' 元</b>：想買的有 ' + qd + ' 杯（藍點），願意賣的有 ' + qs + ' 杯（綠點）。' + (qd > qs ? '<span class="warn">短缺 ' + (qd - qs) + ' 杯。</span>有人買不到、開始排隊，老闆發現漲價也賣得掉，價格會被往上推。' : qd < qs ? '<span class="warn">過剩 ' + (qs - qd) + ' 杯。</span>賣不完只好降價促銷，價格會被往下拉。' : '<span class="ok">剛好一樣多：均衡。</span>沒有人買不到，也沒有東西剩下，價格沒有理由再動。') + '不管從哪一邊開始，價格都會被推回 20 元。';
    }
    var A = L.slider(root, '價格', 10, 30, 1, 14, function (v) { return v + ' 元'; }, upd);
    out = L.out(root); upd();
  });

  // ---- 第 4 章：供需移動 ----
  L.def('shift', function (root) {
    L.title(root, '需求或供給變了，價格和數量往哪走？');
    var c = L.chart(480, 270, { xr: [0, 120], yr: [5, 35], xt: tk([0, 20, 40, 60, 80, 100, 120]), yt: tk([10, 15, 20, 25, 30]), xl: '數量（杯）', yl: '價格（元）' }), out;
    root.appendChild(c.el);
    function upd() {
      c.clear();
      var d = D.get(), sp = S.get(), p = 20 + (d - sp) / 8, q = 60 + (d + sp) / 2;
      c.line([[20, 30], [100, 10]], 'g dash'); c.line([[20, 10], [100, 30]], 'g dash');
      c.line([[20 + d, 30], [100 + d, 10]], 'c1'); c.line([[20 + sp, 10], [100 + sp, 30]], 'c3'); c.dot(60, 20, 'd4'); c.dot(q, p, 'd2');
      function w(v, a, b) { return v > 0.01 ? a : v < -0.01 ? b : '不變'; }
      out.innerHTML = '需求' + (d ? '往' + (d > 0 ? '右（變多）' : '左（變少）') + ' ' + Math.abs(d) : '不動') + '，供給' + (sp ? '往' + (sp > 0 ? '右（變多）' : '左（變少）') + ' ' + Math.abs(sp) : '不動') + '。新的均衡（紅點）：價格 <b>' + p.toFixed(1) + ' 元</b>（' + w(p - 20, '漲', '跌') + '），數量 <b>' + q.toFixed(0) + ' 杯</b>（' + w(q - 60, '增加', '減少') + '）。' +
        (d && !sp ? '只有需求動：價格和數量<b>同方向</b>。例如天氣熱，冷飲又貴又賣得多。' : !d && sp ? '只有供給動：價格和數量<b>反方向</b>。例如颱風後菜變少，又貴又買得少。' : d && sp ? '兩邊都動：其中一個的方向要看誰動得多，所以新聞常常只能確定價格或數量其中一個。' : '把滑桿拉開試試。灰色虛線是原本的位置。');
    }
    var D = L.slider(root, '需求（右：更多人想買）', -30, 30, 5, 20, function (v) { return (v > 0 ? '＋' : v < 0 ? '−' : '') + Math.abs(v); }, upd), S = L.slider(root, '供給（右：更多人想賣）', -30, 30, 5, 0, function (v) { return (v > 0 ? '＋' : v < 0 ? '−' : '') + Math.abs(v); }, upd);
    out = L.out(root); upd();
  });

  // ---- 第 5 章：彈性和總收入 ----
  L.def('elastic', function (root) {
    L.title(root, '漲價，總收入會變多還是變少？');
    var fig = root.appendChild(L.svg(480, 170)), out;
    function upd() {
      clear(fig);
      var e = E.get(), up = P.get(), p0 = 50, q0 = 100, p1 = p0 * (1 + up / 100), q1 = Math.max(0, q0 * (1 - e * up / 100)), r0 = p0 * q0, r1 = p1 * q1, sc = 300 / 9000;
      [[r0, '漲價前', BLU, 40, p0, q0], [r1, '漲價後', r1 >= r0 ? GRN : RED, 100, p1, q1]].forEach(function (z) {
        L.add(fig, [s('rect', { x: 110, y: z[3], width: Math.min(350, z[0] * sc), height: 38, fill: z[2], opacity: .8 }), L.txt(100, z[3] + 24, z[1], 'end', 'b'), L.txt(118, z[3] + 24, z[4].toFixed(1) + ' 元 × ' + Math.round(z[5]) + ' 杯 ＝ ' + money(z[0]) + ' 元', 'start', 'sm b')]);
      });
      fig.appendChild(L.txt(110, 26, '總收入 ＝ 價格 × 數量', 'start', 'sm'));
      out.innerHTML = '彈性 <b>' + e.toFixed(1) + '</b>，漲價 <b>' + up + '%</b> → 數量少 ' + (e * up).toFixed(0) + '%。總收入從 ' + money(r0) + ' 變成 <b>' + money(r1) + '</b>（' + (r1 >= r0 ? '＋' : '−') + Math.abs((r1 / r0 - 1) * 100).toFixed(1) + '%）。' +
        (e < 1 ? '<span class="ok">彈性小於 1（無彈性）：</span>客人跑掉的比例比漲價的比例小，漲價反而賺更多。水、電、藥品這類東西就是這樣。' : e > 1 ? '<span class="warn">彈性大於 1（有彈性）：</span>客人跑得比漲的還多，漲價反而少賺。有很多替代品的東西就是這樣，這種店該做的是降價促銷。' : '彈性剛好 1：漲價多賺的和客人跑掉少賺的幾乎抵掉。');
    }
    var E = L.slider(root, '需求的價格彈性', 0.2, 3, 0.1, 2, function (v) { return v.toFixed(1); }, upd), P = L.slider(root, '漲價幾 %', 0, 30, 5, 10, function (v) { return v + '%'; }, upd);
    out = L.out(root); upd();
  });

  // ---- 第 6 章：損益兩平 ----
  L.def('breakeven', function (root) {
    L.title(root, '要賣幾杯才不虧？');
    var c = L.chart(480, 260, { xr: [0, 200], yr: [0, 8000], xt: tk([0, 50, 100, 150, 200]), yt: tk([0, 2000, 4000, 6000, 8000]), xl: '杯數', yl: '元' }), out;
    root.appendChild(c.el);
    function upd() {
      c.clear();
      var p = P.get(), v = V.get(), f = F.get(), m = p - v, be = m > 0 ? f / m : Infinity;
      c.line([[0, 0], [200, p * 200]], 'c3'); c.line([[0, f], [200, f + v * 200]], 'c2'); c.line([[0, f], [200, f]], 'g dash');
      if (be <= 200) c.dot(be, p * be, 'd4'); c.text(196, Math.min(7600, p * 200) , '收入', 'end', 'sm t3 b'); c.text(196, Math.min(7000, f + v * 200) - 6, '總成本', 'end', 'sm t2 b');
      out.innerHTML = '一杯賣 ' + p + ' 元、材料 ' + v + ' 元，每杯貢獻 <b>' + m + ' 元</b>去填 ' + money(f) + ' 元的固定成本。' + (m <= 0 ? '<span class="warn">售價沒有比材料貴：賣越多虧越多，永遠回不了本。</span>' : '損益兩平 ＝ ' + money(f) + ' ÷ ' + m + ' ＝ <b>' + Math.ceil(be) + ' 杯</b>' + (be > 200 ? '（超出圖的範圍了）' : '（兩條線交叉的地方）') + '。賣 100 杯的話' + (100 * m - f >= 0 ? '賺 ' : '虧 ') + money(Math.abs(100 * m - f)) + ' 元。') +
        '漲價、壓低材料成本、省固定成本，三招都能讓兩平點往左移；調調看哪一招最有效。';
    }
    var P = L.slider(root, '售價', 15, 60, 1, 35, function (v) { return v + ' 元'; }, upd), V = L.slider(root, '每杯材料（變動成本）', 5, 40, 1, 15, function (v) { return v + ' 元'; }, upd), F = L.slider(root, '固定成本（攤位、設備）', 0, 3000, 100, 1000, function (v) { return money(v) + ' 元'; }, upd);
    out = L.out(root); upd();
  });

  // ---- 第 8 章：複利 ----
  L.def('compound', function (root) {
    L.title(root, '利率和時間，哪一個比較厲害？');
    var c = L.chart(480, 260, { xr: [0, 40], yr: [0, 20000], xt: tk([0, 10, 20, 30, 40]), yt: tk([0, 5000, 10000, 15000, 20000], money), xl: '年數', yl: '金額（元）', ml: 56 }), out;
    root.appendChild(c.el);
    function upd() {
      c.clear();
      var r = R.get() / 100, y = Y.get(), f = function (t) { return 1000 * Math.pow(1 + r, t); }, v = f(y), simple = 1000 * (1 + r * y), dbl = r > 0 ? Math.log(2) / Math.log(1 + r) : Infinity;
      c.fn(function (t) { return 1000 * (1 + r * t); }, 'g dash'); c.fn(f, 'c1'); c.dot(y, Math.min(20000, v), 'd2');
      out.innerHTML = '1,000 元、年利率 <b>' + R.get() + '%</b>、放 <b>' + y + ' 年</b> → <b>' + money(v) + ' 元</b>。如果利息不滾進本金（單利，灰色虛線）只有 ' + money(simple) + ' 元，差的 ' + money(v - simple) + ' 元是「利息生的利息」。' +
        (r > 0 ? '這個利率大約 ' + dbl.toFixed(1) + ' 年翻一倍（72 ÷ ' + R.get() + ' ≈ ' + (72 / R.get()).toFixed(0) + '）。' : '利率 0，錢不會變多。') + (v > 20000 ? '已經衝出圖外了。' : '') + '曲線前面很平、後面才變陡，所以複利最需要的是時間：早 10 年開始，比多 1% 利率還有用。借錢的時候這條曲線是站在銀行那邊的。';
    }
    var R = L.slider(root, '年利率', 0, 12, 0.5, 5, function (v) { return v + '%'; }, upd), Y = L.slider(root, '放幾年', 1, 40, 1, 30, function (v) { return v + ' 年'; }, upd);
    out = L.out(root); upd();
  });

  // ---- 第 9 章：通膨吃掉購買力 ----
  L.def('inflation', function (root) {
    L.title(root, '同樣 1,000 元，幾年後還能買多少？');
    var c = L.chart(480, 240, { xr: [0, 40], yr: [0, 1000], xt: tk([0, 10, 20, 30, 40]), yt: tk([0, 250, 500, 750, 1000]), xl: '幾年後', yl: '還買得到的東西（以今天的錢算）' }), out;
    root.appendChild(c.el);
    function upd() {
      c.clear();
      var r = R.get() / 100, y = Y.get(), f = function (t) { return 1000 / Math.pow(1 + r, t); }, v = f(y), half = r > 0 ? Math.log(2) / Math.log(1 + r) : Infinity;
      c.line([[0, 500], [40, 500]], 'g dash'); c.fn(f, 'c2'); c.dot(y, v, 'd2');
      out.innerHTML = '每年物價漲 <b>' + R.get() + '%</b>，<b>' + y + ' 年後</b>，放在抽屜的 1,000 元只買得到今天 <b>' + Math.round(v) + ' 元</b>的東西。反過來說，今天 100 元的便當到時候要 ' + Math.round(100 * Math.pow(1 + r, y)) + ' 元。' +
        (r > 0 ? '購買力大約 ' + half.toFixed(0) + ' 年剩一半。' : '物價不動，錢就不會變薄。') + '鈔票上的數字沒有變，變的是它換得到的東西。所以看存款利率要先扣掉通膨：利率 1.5%、通膨 2%，實際上每年少 0.5%。';
    }
    var R = L.slider(root, '每年通膨率', 0, 10, 0.5, 2, function (v) { return v + '%'; }, upd), Y = L.slider(root, '幾年後', 1, 40, 1, 20, function (v) { return v + ' 年'; }, upd);
    out = L.out(root); upd();
  });

  // ---- 第 11 章：累進稅 ----
  L.def('tax', function (root) {
    L.title(root, '所得多一點，稅怎麼算？');
    var fig = root.appendChild(L.svg(480, 150)), out;
    function upd() {
      clear(fig);
      var inc = A.get(), parts = [[Math.min(inc, 50), 5, GRN], [Math.max(0, Math.min(inc, 120) - 50), 12, YEL], [Math.max(0, inc - 120), 20, RED]], tax = 0, x = 20, sc = 440 / 200, txt = [];
      parts.forEach(function (q) {
        if (q[0] > 0) { L.add(fig, [s('rect', { x: x, y: 40, width: q[0] * sc, height: 46, fill: q[2], opacity: .7, stroke: 'currentColor', 'stroke-width': 1 }), q[0] * sc > 44 ? L.txt(x + q[0] * sc / 2, 60, q[0] + ' 萬', 'middle', 'sm b') : null, q[0] * sc > 44 ? L.txt(x + q[0] * sc / 2, 78, '× ' + q[1] + '%', 'middle', 'sm') : null]); txt.push(q[0] + ' 萬 × ' + q[1] + '% ＝ ' + (q[0] * q[1] / 100).toFixed(2) + ' 萬'); }
        x += q[0] * sc; tax += q[0] * q[1] / 100;
      });
      [0, 50, 120, 200].forEach(function (v) { fig.appendChild(L.wire([[20 + v * sc, 90], [20 + v * sc, 100]], 'ax')); fig.appendChild(L.txt(20 + v * sc, 116, v + ' 萬', 'middle', 'sm')); });
      fig.appendChild(L.txt(20, 26, '課稅所得切成三段，每一段用自己的稅率', 'start', 'sm'));
      var mr = inc > 120 ? 20 : inc > 50 ? 12 : 5;
      out.innerHTML = '課稅所得 <b>' + inc + ' 萬</b>：' + txt.join('，') + '。一共 <b>' + tax.toFixed(2) + ' 萬</b>。平均稅率 ' + (tax / inc * 100).toFixed(1) + '%，邊際稅率（下一塊錢的稅率）' + mr + '%。' +
        '很多人以為「跨到下一級，全部所得都用高稅率」，所以加薪反而虧。不是的：只有<b>超過的那一段</b>才用高稅率，所以賺越多、拿到手的一定越多。把滑桿從 50 拉到 51 看看：稅只多 0.12 萬，不是多 3 萬。';
    }
    var A = L.slider(root, '課稅所得', 10, 200, 1, 150, function (v) { return v + ' 萬'; }, upd);
    out = L.out(root); upd();
  });
})();
