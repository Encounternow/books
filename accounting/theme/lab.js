// 《會計》的互動元件。底層在 theme/lab-core.js。
(function () {
  var L = Lab, h = L.h, s = L.s;
  var RED = '#e5534b', GRN = '#3fa55b', BLU = '#2f81f7', YEL = '#e5a50a';
  function clear(e) { while (e.firstChild) e.removeChild(e.firstChild); }
  function m(v) { return (v < 0 ? '−' : '') + L.num(Math.abs(Math.round(v)), 0); }

  // ---- 第 2 章：會計方程式永遠平衡 ----
  L.def('equation', function (root) {
    L.title(root, '每做一筆交易，兩邊還是一樣高');
    var T = [['老闆投入 50,000', 50000, 0, 50000, '現金多了，權益也多了（自己的錢）'], ['向銀行借 20,000', 20000, 20000, 0, '現金多了，負債也多了（別人的錢）'], ['付現買電腦 12,000', 0, 0, 0, '現金變成電腦：資產內部換來換去，總額不變'],
      ['賒帳進貨 5,000', 5000, 5000, 0, '存貨多了，還沒付錢，負債也多了'], ['賣出商品，淨賺 3,000', 3000, 0, 3000, '收到的現金比賣掉的存貨多，多的是權益'], ['付水電費 1,000', -1000, 0, -1000, '現金少了，沒換到東西，權益少了'],
      ['還銀行 5,000', -5000, -5000, 0, '現金少了，負債也少了'], ['老闆提取 2,000', -2000, 0, -2000, '現金少了，權益少了']];
    var A = 0, Lb = 0, E = 0, fig = root.appendChild(L.svg(480, 190)), out, last = '';
    function draw() {
      clear(fig);
      var sc = 150 / 80000, hA = Math.max(0, A) * sc, hL = Math.max(0, Lb) * sc, hE = Math.max(0, E) * sc;
      L.add(fig, [L.wire([[60, 170], [420, 170]], 'ax'), s('rect', { x: 100, y: 170 - hA, width: 110, height: hA, fill: BLU, opacity: .75 }), s('rect', { x: 270, y: 170 - hL, width: 110, height: hL, fill: RED, opacity: .75 }), s('rect', { x: 270, y: 170 - hL - hE, width: 110, height: hE, fill: GRN, opacity: .75 }),
        L.txt(155, 186, '資產 ' + m(A), 'middle', 'sm b'), L.txt(325, 186, '負債 ' + m(Lb) + ' ＋ 權益 ' + m(E), 'middle', 'sm b'), L.txt(240, 100, '＝', 'middle', 'big')]);
      if (hL > 16) fig.appendChild(L.txt(325, 170 - hL / 2 + 5, '負債', 'middle', 'sm')); if (hE > 16) fig.appendChild(L.txt(325, 170 - hL - hE / 2 + 5, '權益', 'middle', 'sm'));
      out.innerHTML = (last ? last + '<br>' : '按下面任何一筆交易。') + '現在：資產 <b>' + m(A) + '</b> ＝ 負債 ' + m(Lb) + ' ＋ 權益 ' + m(E) + ' ＝ <b>' + m(Lb + E) + '</b>。' + (A === Lb + E ? '<span class="ok">平衡。</span>' : '') + (last ? '每一筆交易至少動到兩個地方，而且動完兩邊還是相等；這就是複式記帳的由來。' : '');
    }
    T.forEach(function (t) { L.button(root, t[0], function () { if (A + t[1] < 0 || Lb + t[2] < 0) { last = '<span class="warn">' + t[0] + '：錢不夠或沒有東西可以還，先做別的。</span>'; draw(); return; } A += t[1]; Lb += t[2]; E += t[3]; last = '<b>' + t[0] + '</b>：' + t[4] + '。'; draw(); }); });
    L.button(root, '歸零', function () { A = Lb = E = 0; last = ''; draw(); });
    out = L.out(root); draw();
  });

  // ---- 第 4 章：記借還是記貸 ----
  L.def('dc', function (root) {
    L.title(root, '這個科目變多或變少，記哪一邊？');
    var K = [['資產', 0, '現金、存貨、電腦'], ['費用', 0, '租金、水電、薪水'], ['業主提取', 0, '老闆拿錢回家'], ['負債', 1, '銀行借款、應付帳款'], ['權益', 1, '業主資本'], ['收入', 1, '銷貨收入']], k = 0, up = 0, fig = root.appendChild(L.svg(480, 130)), out;
    function upd() {
      clear(fig);
      var home = K[k][1], side = up === 0 ? home : 1 - home;
      L.add(fig, [L.wire([[60, 34], [420, 34]], 'w'), L.wire([[240, 34], [240, 120]], 'w'), L.txt(240, 22, K[k][0], 'middle', 'b'), L.txt(150, 54, '借方（左）', 'middle', 'sm'), L.txt(330, 54, '貸方（右）', 'middle', 'sm'),
        s('rect', { x: side === 0 ? 70 : 250, y: 64, width: 160, height: 44, rx: 8, fill: up === 0 ? GRN : YEL, opacity: .8 }), L.txt(side === 0 ? 150 : 330, 92, (up === 0 ? '增加 ↑' : '減少 ↓') + ' 記這裡', 'middle', 'b')]);
      out.innerHTML = '<b>' + K[k][0] + '</b>（' + K[k][2] + '）' + (up === 0 ? '增加' : '減少') + ' → 記在<b>' + (side === 0 ? '借方（左邊）' : '貸方（右邊）') + '</b>。' + K[k][0] + '的「家」在' + (home === 0 ? '借方' : '貸方') + '：增加記在家那一邊，減少記在另一邊。' +
        (home === 0 ? '資產、費用、提取這三類的家都在左邊。' : '負債、權益、收入這三類的家都在右邊。') + '借和貸只是「左」和「右」的名字，沒有好壞的意思；現金增加記借方，並不是跟誰借錢。';
    }
    L.pick(root, K.map(function (q) { return q[0]; }), 0, function (i) { k = i; upd(); }); L.pick(root, ['增加', '減少'], 0, function (i) { up = i; upd(); });
    out = L.out(root); upd();
  });

  // ---- 第 7 章：預付費用怎麼攤 ----
  L.def('prepaid', function (root) {
    L.title(root, '一次付三個月租金，費用怎麼認？');
    var fig = root.appendChild(L.svg(480, 150)), out;
    function upd() {
      clear(fig);
      var n = A.get(), used = Math.min(3, n) * 8000, left = 24000 - used;
      for (var i = 0; i < 3; i++) L.add(fig, [s('rect', { x: 40 + i * 136, y: 30, width: 126, height: 70, rx: 6, fill: i < n ? RED : BLU, opacity: i < n ? .55 : .7 }), L.txt(103 + i * 136, 60, ['10 月', '11 月', '12 月'][i], 'middle', 'b'), L.txt(103 + i * 136, 82, i < n ? '已用掉 → 費用' : '還沒用 → 資產', 'middle', 'sm')]);
      fig.appendChild(L.txt(240, 130, '10/1 一次付了 24,000（每格 8,000）', 'middle', 'sm'));
      out.innerHTML = '過了 <b>' + n + ' 個月</b>：預付租金（資產）剩 <b>' + m(left) + '</b>，累計認列租金費用 <b>' + m(used) + '</b>。' + (n === 0 ? '剛付錢的那一天，一毛都還沒用掉，24,000 全部是資產：你買到的是「未來三個月可以用店面的權利」。' : n < 3 ? '每個月底做一筆調整分錄：借 租金費用 8,000、貸 預付租金 8,000。' : '三個月的權利都用完，資產歸零。') +
        '如果付錢那天就把 24,000 全算成 10 月的費用，10 月會看起來大虧、11 和 12 月看起來特別賺，三個月的損益表都不準。費用要跟著「用掉」的那個月走，不是跟著「付錢」的那一天。';
    }
    var A = L.slider(root, '過了幾個月', 0, 3, 1, 1, function (v) { return v + ' 個月'; }, upd);
    out = L.out(root); upd();
  });

  // ---- 第 9 章：損益表三層樓 ----
  L.def('income', function (root) {
    L.title(root, '錢在哪一層被花掉？');
    var fig = root.appendChild(L.svg(480, 190)), out;
    function upd() {
      clear(fig);
      var r = R.get(), c = Math.round(r * C.get() / 100), o = O.get(), i = 100, g = r - c, op = g - o, n = op - i, sc = 330 / 60000;
      [['銷貨收入', r, BLU], ['毛利', g, GRN], ['營業利益', op, YEL], ['淨利', n, n >= 0 ? GRN : RED]].forEach(function (z, k) {
        var w = Math.abs(z[1]) * sc;
        L.add(fig, [L.txt(84, 30 + k * 44, z[0], 'end', 'sm b'), s('rect', { x: 92, y: 12 + k * 44, width: Math.max(2, w), height: 30, rx: 4, fill: z[1] < 0 ? RED : z[2], opacity: .75 }), L.txt(100 + Math.max(2, w), 32 + k * 44, m(z[1]), 'start', 'sm b')]);
      });
      out.innerHTML = '收入 ' + m(r) + ' − 銷貨成本 ' + m(c) + ' ＝ 毛利 <b>' + m(g) + '</b>（毛利率 ' + (g / r * 100).toFixed(0) + '%）；再 − 營業費用 ' + m(o) + ' ＝ 營業利益 <b>' + m(op) + '</b>；再 − 利息 ' + i + ' ＝ 淨利 <b>' + m(n) + '</b>（淨利率 ' + (n / r * 100).toFixed(1) + '%）。' +
        (g <= 0 ? '<span class="warn">毛利就是負的：賣一件虧一件，賣越多虧越多，問題在進貨價或售價。</span>' : op < 0 ? '<span class="warn">毛利是正的，但被營業費用吃光：</span>東西本身有賺，是租金、薪水這些開銷太重，或是賣得不夠多。' : n < 0 ? '本業有賺，被利息吃掉。' : '<span class="ok">每一層都是正的。</span>') + '同樣是「虧錢」，虧在哪一層，要修的地方完全不同。';
    }
    var R = L.slider(root, '銷貨收入', 10000, 60000, 1000, 30000, m, upd), C = L.slider(root, '成本佔收入的比例', 30, 110, 5, 60, function (v) { return v + '%'; }, upd), O = L.slider(root, '營業費用（租金、水電、折舊…）', 2000, 20000, 500, 10900, m, upd);
    out = L.out(root); upd();
  });

  // ---- 第 12 章：損益兩平 ----
  L.def('breakeven', function (root) {
    L.title(root, '售價、成本改一下，兩平點跑去哪？');
    var c = L.chart(480, 260, { xr: [0, 2000], yr: [0, 12], xt: [0, 400, 800, 1200, 1600, 2000].map(function (v) { return [v, String(v)]; }), yt: [0, 2, 4, 6, 8, 10, 12].map(function (v) { return [v, String(v)]; }), xl: '杯數', yl: '金額（萬元）' }), out;
    root.appendChild(c.el);
    function upd() {
      c.clear();
      var p = P.get(), v = V.get(), f = F.get(), mg = p - v, be = mg > 0 ? f * 10000 / mg : Infinity;
      c.line([[0, 0], [2000, p * 0.2]], 'c3'); c.line([[0, f], [2000, f + v * 0.2]], 'c2'); c.line([[0, f], [2000, f]], 'g dash'); if (be <= 2000) c.dot(be, p * be / 10000, 'd4');
      out.innerHTML = '售價 ' + p + ' 元、每杯變動成本 ' + v + ' 元 → 每杯<b>邊際貢獻 ' + mg + ' 元</b>；固定成本 ' + f + ' 萬。' + (mg <= 0 ? '<span class="warn">售價不比變動成本高，賣越多賠越多，沒有兩平點。</span>' : '兩平點 ＝ ' + m(f * 10000) + ' ÷ ' + mg + ' ＝ <b>' + m(Math.ceil(be)) + ' 杯</b>' + (be > 2000 ? '（超出圖的範圍）' : '') + '，那時營業額 ' + m(Math.ceil(be) * p) + ' 元。賣 1,200 杯的利潤是 ' + m(1200 * mg - f * 10000) + ' 元。') +
        '綠線是總收入，紅線是總成本，灰色虛線是固定成本。售價每多 1 元，兩條線的夾角就大一點，兩平點往左移很多；這就是為什麼殺價競爭很危險。';
    }
    var P = L.slider(root, '售價', 25, 80, 1, 50, function (v) { return v + ' 元'; }, upd), V = L.slider(root, '每杯變動成本', 10, 60, 1, 25, function (v) { return v + ' 元'; }, upd), F = L.slider(root, '每月固定成本', 0.5, 5, 0.1, 2, function (v) { return v.toFixed(1) + ' 萬'; }, upd);
    out = L.out(root); upd();
  });
})();
