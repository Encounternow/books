// 《產品分析》的互動元件。底層在 theme/lab-core.js。
(function () {
  var L = Lab, h = L.h, s = L.s;
  var RED = '#e5534b', GRN = '#3fa55b', BLU = '#2f81f7', YEL = '#e5a50a';
  function clear(e) { while (e.firstChild) e.removeChild(e.firstChild); }
  function pc(v) { return (v * 100).toFixed(1) + '%'; }

  // ---- 第 6 章：改哪一步最划算 ----
  L.def('funnel', function (root) {
    L.title(root, '把某一步的轉換率拉高，最後多幾個人付款？');
    var NM = ['註冊', '做出貼圖', '開始結帳', '付款'], BASE = [23.7, 54.7, 26.8, 44.6], fig = root.appendChild(L.svg(480, 170)), out, S = [];
    function upd() {
      clear(fig);
      var n = 3487, v = [n], b = [n];
      S.forEach(function (sl, i) { v.push(v[i] * sl.get() / 100); b.push(b[i] * BASE[i] / 100); });
      ['來訪'].concat(NM).forEach(function (t, i) { L.add(fig, [L.txt(76, 24 + i * 32, t, 'end', 'sm b'), s('rect', { x: 84, y: 8 + i * 32, width: Math.max(2, b[i] / n * 300), height: 22, rx: 3, fill: '#999', opacity: .3 }), s('rect', { x: 84, y: 8 + i * 32, width: Math.max(2, v[i] / n * 300), height: 22, rx: 3, fill: BLU, opacity: .8 }), L.txt(92 + Math.max(v[i], b[i]) / n * 300, 24 + i * 32, String(Math.round(v[i])), 'start', 'sm b')]); });
      var d = v[4] - b[4];
      out.innerHTML = '3,487 位訪客，最後付款 <b>' + Math.round(v[4]) + '</b> 人（原本 54 人，' + (Math.abs(d) < 0.5 ? '沒有變' : (d > 0 ? '多 ' : '少 ') + Math.abs(Math.round(d)) + ' 人') + '），整體轉換率 ' + pc(v[4] / n) + '。灰色是原本的長度。<br>試試看：每一步都只加 5 個百分點，哪一步對結果影響最大？答案是原本<b>轉換率最低</b>的那一步（23.7% → 28.7% 是多了 21%；54.7% → 59.7% 只多 9%）。因為整體轉換率是每一步<b>相乘</b>，所以要看的是「比例上進步多少」。再加上前面的步驟人最多、最容易收集到足夠的資料，所以通常從漏斗最寬又掉最多的地方下手。';
    }
    NM.forEach(function (t, i) { S.push(L.slider(root, t + '這一步的轉換率', 5, 90, 0.1, BASE[i], function (x) { return x.toFixed(1) + '%'; }, upd)); });
    L.button(root, '回到原本的數字', function () { S.forEach(function (sl, i) { sl.set(BASE[i]); }); upd(); });
    out = L.out(root); upd();
  });

  // ---- 第 11 章：是不是運氣 ----
  L.def('abtest', function (root) {
    L.title(root, '兩組明明一樣，結果也會不一樣');
    var NS = [50, 200, 1000, 5000, 20000], fig = root.appendChild(L.svg(480, 200)), out, diffs = [];
    function sim(n, p) { var k = 0; for (var i = 0; i < n; i++) if (Math.random() < p) k++; return k / n; }
    function run(k) { var n = NS[A.get()], lift = B.get() / 100; for (var i = 0; i < k; i++) diffs.push((sim(n, 0.24 + lift) - sim(n, 0.24)) * 100); draw(); }
    function draw() {
      clear(fig);
      var n = NS[A.get()], lift = B.get(), cnt = [], i;
      for (i = 0; i < 41; i++) cnt[i] = 0;
      diffs.forEach(function (d) { cnt[Math.max(0, Math.min(40, Math.round(d + 20)))]++; });
      var mx = Math.max.apply(null, cnt) || 1, w = 440 / 41, wrong = diffs.filter(function (d) { return d <= 0; }).length;
      cnt.forEach(function (c, j) { if (c) fig.appendChild(s('rect', { x: 20 + j * w + 1, y: 170 - c / mx * 140, width: w - 2, height: c / mx * 140, fill: j - 20 <= 0 ? RED : GRN, opacity: .75 })); });
      L.add(fig, [L.wire([[20, 170], [460, 170]], 'ax'), L.wire([[20 + 20.5 * w, 20], [20 + 20.5 * w, 170]], 'g dash')]);
      [-20, -10, 0, 10, 20].forEach(function (v) { fig.appendChild(L.txt(20 + (v + 20.5) * w, 188, (v > 0 ? '+' : v < 0 ? '−' : '') + Math.abs(v), 'middle', 'sm')); });
      fig.appendChild(L.txt(460, 14, 'B 組註冊率 − A 組註冊率（百分點）', 'end', 'sm'));
      out.innerHTML = '每組 <b>' + n + '</b> 人；A 組真正的註冊率 24%，B 組真正是 ' + (24 + lift) + '%（' + (lift === 0 ? '<b>其實完全一樣</b>' : '真的好 ' + lift + ' 個百分點') + '）。' + (diffs.length ? '做了 <b>' + diffs.length + '</b> 次實驗，其中 ' + wrong + ' 次（' + (wrong / diffs.length * 100).toFixed(0) + '%）看起來「B 沒有比較好」（紅色）。這些實驗量到的差距從 ' + Math.min.apply(null, diffs).toFixed(1) + ' 到 +' + Math.max.apply(null, diffs).toFixed(1) + ' 個百分點都有。' : '按「做 1 次實驗」看看。') +
        (lift === 0 ? '兩組一模一樣，還是常常量到幾個百分點的差距；人數越少，這個「運氣造成的差距」越大。所以看到 B 比 A 高 3%，先別高興。' : n < 1000 ? '<span class="warn">人數太少：</span>真正有進步，卻有不少次實驗看不出來，甚至看起來變差。' : '<span class="ok">人數夠多，長條擠在真正的差距附近，幾乎每次都看得出 B 比較好。</span>') + '要偵測的差距越小，需要的人數越多。';
    }
    var A = L.slider(root, '每組幾個人', 0, 4, 1, 1, function (v) { return NS[v] + ' 人'; }, function () { diffs = []; draw(); }), B = L.slider(root, 'B 組真正好多少', 0, 6, 1, 0, function (v) { return v + ' 個百分點'; }, function () { diffs = []; draw(); });
    L.button(root, '做 1 次實驗', function () { run(1); }); L.button(root, '做 200 次', function () { run(200); }); L.button(root, '清空', function () { diffs = []; draw(); });
    out = L.out(root); run(200);
  });

  // ---- 第 13 章：LTV 和 CAC ----
  L.def('ltv', function (root) {
    L.title(root, '一個客人值多少，找一個客人花多少');
    var fig = root.appendChild(L.svg(480, 110)), out;
    function upd() {
      clear(fig);
      var price = P.get(), churn = C.get() / 100, cac = K.get(), margin = 0.7, months = 1 / churn, ltv = price * margin / churn, ratio = ltv / cac, pay = cac / (price * margin), sc = 420 / Math.max(ltv, cac, 1);
      L.add(fig, [L.txt(10, 22, 'LTV', 'start', 'sm b'), s('rect', { x: 50, y: 8, width: ltv * sc, height: 24, rx: 4, fill: GRN, opacity: .8 }), L.txt(10, 62, 'CAC', 'start', 'sm b'), s('rect', { x: 50, y: 48, width: cac * sc, height: 24, rx: 4, fill: RED, opacity: .8 }), L.txt(50, 100, 'LTV ' + Math.round(ltv) + ' 元　CAC ' + cac + ' 元', 'start', 'sm')]);
      out.innerHTML = '月繳 ' + price + ' 元、毛利率 70%、每月流失 <b>' + C.get() + '%</b> → 平均訂 ' + months.toFixed(1) + ' 個月，<b>LTV ≈ ' + Math.round(ltv) + ' 元</b>。找一個付費客人花 <b>' + cac + ' 元</b>。LTV ÷ CAC ＝ <b>' + ratio.toFixed(1) + '</b>，回本要 ' + pay.toFixed(1) + ' 個月。' +
        (ratio < 1 ? '<span class="warn">小於 1：每多一個客人就多賠一點，廣告打越多虧越多。</span>' : ratio < 3 ? '大於 1 但不到 3：有賺，可是扣掉薪水、房租這些就不太夠。' : '<span class="ok">3 以上，一般認為是健康的。</span>') + (pay > months ? '<span class="warn">回本期比客人平均留下的時間還長：錢還沒賺回來，人就走了。</span>' : '') +
        '注意流失率在分母：從 10% 降到 5%，LTV 直接變兩倍。所以留住人常常比找新人划算。';
    }
    var P = L.slider(root, '月費', 49, 399, 10, 149, function (v) { return v + ' 元'; }, upd), C = L.slider(root, '每月流失率', 2, 40, 1, 10, function (v) { return v + '%'; }, upd), K = L.slider(root, 'CAC（找一個付費客人的花費）', 100, 5000, 100, 3000, function (v) { return v + ' 元'; }, upd);
    out = L.out(root); upd();
  });
})();
