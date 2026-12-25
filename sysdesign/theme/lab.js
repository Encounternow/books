// 《系統設計》的互動元件。底層在 theme/lab-core.js。
(function () {
  var L = Lab, h = L.h, s = L.s;
  var RED = '#e5534b', GRN = '#3fa55b', BLU = '#2f81f7', YEL = '#e5a50a', PUR = '#8e6fd8';
  function clear(e) { while (e.firstChild) e.removeChild(e.firstChild); }
  function n(v) { return v >= 1e8 ? (v / 1e8).toFixed(v >= 1e9 ? 0 : 1) + ' 億' : v >= 1e4 ? (v / 1e4).toFixed(v >= 1e5 ? 0 : 1) + ' 萬' : String(Math.round(v)); }

  // ---- 第 3 章：估算 ----
  L.def('estimate', function (root) {
    L.title(root, '有多少人用，換算成每秒幾個請求');
    var US = [1000, 1e4, 1e5, 1e6, 1e7], out;
    function upd() {
      var u = US[A.get()], per = B.get(), pk = C.get(), day = u * per, avg = day / 86400, peak = avg * pk, st = day * 1 * 365 / 1e6;
      out.innerHTML = '<b>' + n(u) + '</b> 人，每人每天 ' + per + ' 個請求 → 一天 <b>' + n(day) + '</b> 個。<br>平均 QPS ＝ ' + n(day) + ' ÷ 86,400 ≈ <b>' + (avg < 10 ? avg.toFixed(1) : Math.round(avg)) + '</b>。<br>尖峰是平均的 ' + pk + ' 倍 → 尖峰 QPS ≈ <b>' + (peak < 10 ? peak.toFixed(1) : Math.round(peak)) + '</b>。<br>' +
        '假設一台伺服器撐得住每秒 500 個請求，尖峰要 <b>' + Math.max(1, Math.ceil(peak / 500)) + ' 台</b>（再多留一兩台備用）。如果每個請求留下 1 KB 的資料，一年大約 ' + (st >= 1000 ? (st / 1000).toFixed(1) + ' TB' : st >= 1 ? st.toFixed(0) + ' GB' : (st * 1000).toFixed(0) + ' MB') + '。<br>' +
        (peak < 50 ? '這個量，一台普通的電腦就夠了；先別急著做分散式。' : peak < 2000 ? '幾台伺服器加一個負載平衡器的規模。' : '<span class="warn">每秒上千個請求：</span>要認真想快取、資料庫的讀寫分離和擴充了。') + '系統要照尖峰來準備，不是照平均：午餐通一天的訂單幾乎都擠在中午前一小時。';
    }
    var A = L.slider(root, '使用者', 0, 4, 1, 2, function (v) { return n(US[v]) + ' 人'; }, upd), B = L.slider(root, '每人每天幾個請求', 1, 100, 1, 20, String, upd), C = L.slider(root, '尖峰是平均的幾倍', 1, 30, 1, 10, function (v) { return v + ' 倍'; }, upd);
    out = L.out(root); upd();
  });

  // ---- 第 4 章：負載平衡 ----
  L.def('lb', function (root) {
    L.title(root, '加機器、壞一台，每台要扛多少？');
    var fig = root.appendChild(L.svg(480, 170)), out;
    function upd() {
      clear(fig);
      var k = A.get(), q = B.get(), dead = Math.min(C.get(), k), live = k - dead, cap = 500, per = live ? q / live : Infinity, w = Math.min(60, 420 / k - 8);
      fig.appendChild(L.txt(240, 16, '負載平衡器：每秒 ' + q + ' 個請求', 'middle', 'sm b'));
      for (var i = 0; i < k; i++) {
        var x = 240 - k * (w + 8) / 2 + i * (w + 8), down = i >= live, r = Math.min(1.25, per / cap);
        L.add(fig, [L.wire([[240, 22], [x + w / 2, 50]], down ? 'g dash' : 'g'), s('rect', { x: x, y: 50, width: w, height: 90, rx: 6, fill: 'none', stroke: 'currentColor', 'stroke-width': 1.5, opacity: down ? .3 : 1 }),
          down ? L.txt(x + w / 2, 100, '✕', 'middle', 'b') : s('rect', { x: x + 2, y: 138 - Math.min(86, r * 86 / 1.25), width: w - 4, height: Math.min(86, r * 86 / 1.25), rx: 4, fill: per > cap ? RED : per > cap * 0.7 ? YEL : GRN, opacity: .75 })]);
      }
      fig.appendChild(L.txt(240, 160, '每台最多撐每秒 ' + cap + ' 個', 'middle', 'sm'));
      out.innerHTML = k + ' 台伺服器，壞了 ' + dead + ' 台，剩 <b>' + live + '</b> 台在工作；' + (live ? '每台每秒 <b>' + Math.round(per) + '</b> 個請求（' + Math.round(per / cap * 100) + '%）。' : '') + (!live ? '<span class="warn">全部掛了，網站打不開。</span>' : per > cap ? '<span class="warn">超過負荷：</span>回應變慢、開始出錯；被壓垮的機器再倒下去，剩下的更慘，這叫連鎖故障。' : per > cap * 0.7 ? '快滿了：再壞一台或流量再高一點就會出事。' : '<span class="ok">還有餘裕。</span>') +
        '負載平衡器會定時做健康檢查，壞掉的那台就不再分請求給它。所以台數不能只算「剛好夠」，要多留到「壞一台還撐得住」。';
    }
    var A = L.slider(root, '伺服器幾台', 1, 8, 1, 4, function (v) { return v + ' 台'; }, upd), B = L.slider(root, '每秒請求數', 100, 3000, 100, 1200, String, upd), C = L.slider(root, '壞掉幾台', 0, 3, 1, 0, function (v) { return v + ' 台'; }, upd);
    out = L.out(root); upd();
  });

  // ---- 第 7 章：快取命中率 ----
  L.def('cache', function (root) {
    L.title(root, '命中率高一點，差多少？');
    var fig = root.appendChild(L.svg(480, 120)), out;
    function upd() {
      clear(fig);
      var hit = A.get() / 100, q = 1000, tc = 2, td = 50, avg = hit * tc + (1 - hit) * (tc + td), db = q * (1 - hit);
      L.add(fig, [s('rect', { x: 20, y: 30, width: 440 * hit, height: 40, fill: GRN, opacity: .75 }), s('rect', { x: 20 + 440 * hit, y: 30, width: 440 * (1 - hit), height: 40, fill: RED, opacity: .75 }), L.txt(20, 20, '每秒 1,000 個讀取', 'start', 'sm b'),
        hit > 0.18 ? L.txt(20 + 220 * hit, 56, '快取回答 ' + Math.round(q * hit), 'middle', 'sm b') : null, 1 - hit > 0.18 ? L.txt(20 + 440 * hit + 220 * (1 - hit), 56, '問資料庫 ' + Math.round(db), 'middle', 'sm b') : null, L.txt(20, 96, '綠：2 毫秒　紅：2 ＋ 50 毫秒', 'start', 'sm')]);
      out.innerHTML = '命中率 <b>' + A.get() + '%</b>：資料庫每秒只要處理 <b>' + Math.round(db) + '</b> 個讀取，平均回應時間 <b>' + avg.toFixed(1) + ' 毫秒</b>（沒有快取是 50 毫秒）。' +
        (hit >= 0.99 ? '注意從 99% 掉到 98%，資料庫的量就變兩倍：命中率很高的時候，一點點變化都很有感。' : hit >= 0.9 ? '從 90% 提高到 99%，資料庫的量少 10 倍。' : hit === 0 ? '完全沒命中：多繞一趟快取，比不裝還慢一點。' : '') +
        '所以快取最怕「突然全部失效」：重開機、或一大批資料同時過期，所有請求一起衝向資料庫（快取雪崩）。過期時間加一點亂數、熱門資料提前更新，就是在防這個。';
    }
    var A = L.slider(root, '快取命中率', 0, 100, 1, 90, function (v) { return v + '%'; }, upd);
    out = L.out(root); upd();
  });

  // ---- 第 9 章：佇列 ----
  L.def('queue', function (root) {
    L.title(root, '進來的比處理的快，佇列會怎樣？');
    var c = L.chart(480, 240, { xr: [0, 60], yr: [0, 6000], xt: [0, 15, 30, 45, 60].map(function (v) { return [v, String(v)]; }), yt: [0, 2000, 4000, 6000].map(function (v) { return [v, String(v)]; }), xl: '分鐘', yl: '佇列裡排隊的訊息' }), out;
    root.appendChild(c.el);
    function upd() {
      c.clear();
      var w = B.get(), rate = w * 60, pk = A.get(), p = [], q = 0, mx = 0, clr = null;
      for (var t = 0; t <= 60; t++) { var inn = t >= 10 && t < 25 ? pk : 60; q = Math.max(0, q + inn - rate); mx = Math.max(mx, q); if (t >= 25 && q === 0 && clr === null) clr = t; p.push([t, q]); }
      c.layer.appendChild(s('rect', { x: c.X(10), y: c.Y(6000), width: c.X(25) - c.X(10), height: c.Y(0) - c.Y(6000), fill: YEL, opacity: .15 })); c.line(p, 'c1'); c.text(17.5, 5600, '尖峰 15 分鐘', 'middle', 'sm');
      out.innerHTML = '平常每分鐘進來 60 則，尖峰（第 10–25 分鐘）每分鐘 <b>' + pk + '</b> 則；<b>' + w + '</b> 個工作程式每分鐘處理 ' + rate + ' 則。' + (mx === 0 ? '<span class="ok">處理得比進來的快，佇列一直是空的。</span>' : '佇列最長排到 <b>' + Math.round(mx) + '</b> 則' + (mx > 6000 ? '（超出圖外）' : '') + '，' + (clr !== null ? '尖峰過後第 ' + clr + ' 分鐘消化完；最慢的那封信晚了大約 ' + Math.round(mx / rate) + ' 分鐘。' : '<span class="warn">一小時內都消化不完。</span>')) +
        (rate < 60 ? '<span class="warn">連平常的量都處理不完，佇列會無限變長。</span>' : '') + '佇列的作用是把尖峰「削平」：伺服器不用等寄信，使用者馬上拿到回應；代價是後面的工作會晚一點。只要平均處理速度大於平均進來的速度，佇列遲早會清空。';
    }
    var A = L.slider(root, '尖峰每分鐘進來幾則', 60, 600, 20, 300, String, upd), B = L.slider(root, '工作程式幾個（每個每分鐘 60 則）', 0, 6, 1, 2, function (v) { return v + ' 個'; }, upd);
    out = L.out(root); upd();
  });

  // ---- 第 11 章：幾個九、串聯並聯 ----
  L.def('nines', function (root) {
    L.title(root, '串在一起變差，並在一起變好');
    var AV = [0.9, 0.99, 0.999, 0.9999], out, mode = 0;
    function down(a) { var m = (1 - a) * 365 * 24 * 60; return m >= 1440 ? (m / 1440).toFixed(1) + ' 天' : m >= 60 ? (m / 60).toFixed(1) + ' 小時' : m >= 1 ? m.toFixed(0) + ' 分鐘' : (m * 60).toFixed(0) + ' 秒'; }
    function upd() {
      var a = AV[A.get()], k = K.get(), tot = mode === 0 ? Math.pow(a, k) : 1 - Math.pow(1 - a, k);
      out.innerHTML = '每個零件的可用性 <b>' + (a * 100) + '%</b>（一年停 ' + down(a) + '），' + k + ' 個' + (mode === 0 ? '<b>串聯</b>（每一個都要活著才能動）' : '<b>並聯</b>（只要有一個活著就能動）') + '：<br>整體 ＝ ' + (mode === 0 ? (a * 100) + '% 的 ' + k + ' 次方' : '1 − (1 − ' + a + ') 的 ' + k + ' 次方') + ' ＝ <b>' + (tot * 100).toFixed(tot > 0.99999 ? 6 : 3) + '%</b>，一年大約停 <b>' + down(tot) + '</b>。<br>' +
        (mode === 0 ? (k > 1 ? '<span class="warn">零件越多，整體越差。</span>一個請求經過 DNS、負載平衡、伺服器、快取、資料庫，每一關都是串聯。' : '只有一個零件，整體就等於它自己。') : (k > 1 ? '<span class="ok">多放一份，停機時間少掉好幾個位數。</span>前提是它們不會「一起壞」：放在同一條電源線上的兩台機器，不算真的並聯。' : '只有一個，沒有備援。')) +
        '實際的系統是兩種混在一起：每一關用並聯把自己做穩，再把各關串起來。';
    }
    var A = L.slider(root, '單一零件的可用性', 0, 3, 1, 1, function (v) { return (AV[v] * 100) + '%'; }, upd), K = L.slider(root, '幾個零件', 1, 6, 1, 3, function (v) { return v + ' 個'; }, upd);
    L.pick(root, ['串聯', '並聯'], 0, function (i) { mode = i; upd(); });
    out = L.out(root); upd();
  });
})();
