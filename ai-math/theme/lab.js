// 《AI 的數學》的互動元件。底層在 theme/lab-core.js。
(function () {
  var L = Lab;
  // ---- 第 4 章：只有一個權重的預測 ----
  L.def('oneweight', function (root) {
    L.title(root, '調一個數字，讓線穿過所有的點');
    var D = [[10, 6.3], [20, 11.6], [30, 18.5], [40, 23.8], [50, 30.4]], c = L.chart(480, 270, { xr: [0, 56], yr: [0, 40], xt: [0, 10, 20, 30, 40, 50].map(function (v) { return [v, String(v)]; }), yt: [0, 10, 20, 30, 40].map(function (v) { return [v, String(v)]; }), xl: '步數', yl: '距離（公尺）' }), out;
    root.appendChild(c.el);
    function loss(w) { var t = 0; D.forEach(function (d) { t += (d[1] - w * d[0]) * (d[1] - w * d[0]); }); return t / D.length; }
    function upd() {
      c.clear();
      var w = A.get(), best = 0.6, bl = 1e9;
      for (var k = 30; k <= 90; k++) if (loss(k / 100) < bl) { bl = loss(k / 100); best = k / 100; }
      D.forEach(function (d) { c.line([[d[0], d[1]], [d[0], w * d[0]]], 'c2'); });
      c.line([[0, 0], [56, w * 56]], 'c1'); D.forEach(function (d) { c.dot(d[0], d[1], 'd1'); });
      out.innerHTML = '預測的距離 ＝ <b>' + w.toFixed(2) + '</b> × 步數。這個數字就是「一步大約幾公尺」，也就是權重。紅色短線是每一筆的誤差（實際 − 預測）；誤差平方的平均（損失）＝ <b>' + loss(w).toFixed(2) + '</b>。' + (Math.abs(w - best) < 0.006 ? '<span class="ok">這就是損失最小的權重。</span>量出來的資料不會剛剛好落在線上，所以損失不會是 0，只能找最小的。' : w > best ? '線太陡：預測的都比實際遠。把權重調小。' : '線太平：預測的都比實際近。把權重調大。') + '機器「學習」做的就是這件事：自己一點一點調這個數字，直到損失不再變小。只是它一次調的不是一個數字，是幾億個。';
    }
    var A = L.slider(root, '權重（一步幾公尺）', 0.3, 0.9, 0.01, 0.4, function (v) { return v.toFixed(2); }, upd);
    out = L.out(root); upd();
  });
})();
