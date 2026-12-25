// 《攝影》的互動元件。底層在 theme/lab-core.js。
(function () {
  var L = Lab, h = L.h, s = L.s;
  var RED = '#e5534b', GRN = '#3fa55b', BLU = '#2f81f7', YEL = '#e5a50a';
  function clear(e) { while (e.firstChild) e.removeChild(e.firstChild); }

  // ---- 第 2 章：曝光三角 ----
  L.def('exposure', function (root) {
    L.title(root, '三個設定，一個亮度');
    var FS = [1.4, 2, 2.8, 4, 5.6, 8, 11, 16], SH = [1000, 500, 250, 125, 60, 30, 15, 8], ISO = [100, 200, 400, 800, 1600, 3200, 6400], fig = root.appendChild(L.svg(480, 80)), out;
    function upd() {
      clear(fig);
      var a = A.get(), b = B.get(), c = C.get(), ev = (4 - a) + (b - 3) + (c - 1), x = 240 + Math.max(-3.4, Math.min(3.4, ev)) * 60;      // f/5.6、1/125、ISO 200 當作剛好
      fig.appendChild(L.wire([[40, 40], [440, 40]], 'ax'));
      for (var i = -3; i <= 3; i++) { fig.appendChild(L.wire([[240 + i * 60, 32], [240 + i * 60, 48]], 'ax')); fig.appendChild(L.txt(240 + i * 60, 66, (i > 0 ? '+' : i < 0 ? '−' : '') + Math.abs(i), 'middle', 'sm')); }
      L.add(fig, [s('polygon', { points: L.pts([[x, 30], [x - 9, 12], [x + 9, 12]]), fill: Math.abs(ev) < 0.5 ? GRN : RED }), L.txt(40, 22, '太暗', 'start', 'sm'), L.txt(440, 22, '太亮', 'end', 'sm')]);
      out.innerHTML = '光圈 <b>f/' + FS[a] + '</b>、快門 <b>1/' + SH[b] + ' 秒</b>、感光度 <b>ISO ' + ISO[c] + '</b> → ' + (ev === 0 ? '<span class="ok">剛好。</span>' : '比剛好' + (ev > 0 ? '亮 ' : '暗 ') + Math.abs(ev) + ' 級' + (Math.abs(ev) >= 3 ? '（' + (ev > 0 ? '一片白' : '一片黑') + '）' : '') + '。') + '這裡假設現場的光固定是陰天的戶外。<br>' +
        '光圈 ' + (a <= 2 ? '開很大：背景很模糊，適合人像。' : a >= 6 ? '縮很小：前後都清楚，適合風景。' : '中間：一般用途。') + '快門 ' + (b <= 1 ? '很快：會動的東西被凍住。' : b >= 5 ? '<span class="warn">很慢：手持會晃，要腳架。</span>' : '中等。') + '感光度 ' + (c >= 5 ? '<span class="warn">很高：畫面有明顯的雜訊。</span>' : c <= 1 ? '低：畫質最乾淨。' : '中等。') +
        '<br>三個滑桿每動一格都是「一級」：光變兩倍或一半。把其中一個往亮的方向動一格，另一個往暗的方向動一格，亮度不變，但照片的樣子變了。';
    }
    var A = L.slider(root, '光圈', 0, 7, 1, 4, function (v) { return 'f/' + FS[v]; }, upd), B = L.slider(root, '快門', 0, 7, 1, 3, function (v) { return '1/' + SH[v]; }, upd), C = L.slider(root, '感光度', 0, 6, 1, 1, function (v) { return 'ISO ' + ISO[v]; }, upd);
    out = L.out(root); upd();
  });

  // ---- 第 3 章：直方圖 ----
  L.def('histogram', function (root) {
    L.title(root, '曝光補償一動，整座山跟著搬');
    var fig = root.appendChild(L.svg(480, 190)), out, SC = [[[120, 48, 1]], [[60, 30, 1], [215, 16, .6]], [[40, 18, 1], [70, 30, .5]], [[200, 30, 1], [235, 12, .7]]], sc = 0;
    function upd() {
      clear(fig);
      var ev = A.get(), bins = [], lo = 0, hi = 0, tot = 0, i;
      for (i = 0; i < 64; i++) bins[i] = 0;
      for (var v = 0; v < 256; v += 2) { var w = 0; SC[sc].forEach(function (g) { w += g[2] * Math.exp(-((v - g[0]) / g[1]) * ((v - g[0]) / g[1]) / 2); }); var nv = Math.round(255 * Math.pow(Math.max(0, v / 255), 1) * Math.pow(2, ev)); nv = Math.max(0, Math.min(255, nv)); bins[Math.floor(nv / 4)] += w; tot += w; if (nv === 0) lo += w; if (nv === 255) hi += w; }
      var mx = 0; for (i = 1; i < 63; i++) mx = Math.max(mx, bins[i]); mx = mx || 1;
      bins.forEach(function (b, j) { var hh = Math.min(150, b / mx * 140); fig.appendChild(s('rect', { x: 20 + j * 6.9, y: 160 - hh, width: 6.4, height: hh, fill: (j === 0 && lo / tot > 0.02) || (j === 63 && hi / tot > 0.02) ? RED : '#888' })); });
      L.add(fig, [L.wire([[20, 160], [462, 160]], 'ax'), L.txt(20, 180, '黑', 'start', 'sm'), L.txt(240, 180, '中間', 'middle', 'sm'), L.txt(462, 180, '白', 'end', 'sm')]);
      out.innerHTML = '曝光補償 <b>' + (ev > 0 ? '+' : ev < 0 ? '−' : '') + Math.abs(ev).toFixed(1) + '</b> 級。' + (hi / tot > 0.02 ? '<span class="warn">右邊撞牆（紅色）：有 ' + Math.round(hi / tot * 100) + '% 的地方變成純白，細節救不回來。</span>' : '') + (lo / tot > 0.02 ? '<span class="warn">左邊撞牆（紅色）：有 ' + Math.round(lo / tot * 100) + '% 的地方變成純黑。</span>' : '') + (hi / tot <= 0.02 && lo / tot <= 0.02 ? '<span class="ok">兩邊都沒有撞牆，所有細節都還在。</span>' : '') +
        ['一般的場景：山在中間。', '逆光：一堆很暗、一小堆很亮，中間空空的。相機很難兩邊都顧到，要選保哪一邊。', '夜景：本來就大部分是暗的，山靠左是正常的，不用硬拉到中間。', '雪地：本來就大部分是亮的，山靠右才對；相機常會把它拍成灰的，要加一點曝光補償。'][sc] + '直方圖沒有「標準形狀」，要看的只有：該留細節的地方有沒有撞牆。';
    }
    L.pick(root, ['一般', '逆光', '夜景', '雪地'], 0, function (i) { sc = i; upd(); });
    var A = L.slider(root, '曝光補償', -3, 3, 0.5, 0, function (v) { return (v > 0 ? '+' : v < 0 ? '−' : '') + Math.abs(v).toFixed(1); }, upd);
    out = L.out(root); upd();
  });

  // ---- 第 9 章：三分法 ----
  L.def('thirds', function (root) {
    L.title(root, '把主角和地平線搬一搬');
    var fig = root.appendChild(L.svg(480, 290)), out;
    function upd() {
      clear(fig);
      var px = X.get(), hz = H.get(), W = 440, Ht = 250, x0 = 20, y0 = 10, hy = y0 + Ht * hz / 100, sx = x0 + W * px / 100;
      L.add(fig, [s('rect', { x: x0, y: y0, width: W, height: hy - y0, fill: '#8ecbff' }), s('rect', { x: x0, y: hy, width: W, height: y0 + Ht - hy, fill: '#7fbf7a' }), s('circle', { cx: x0 + W * 0.8, cy: y0 + Math.max(20, (hy - y0) * 0.4), r: 16, fill: '#ffd33d' })]);
      [1, 2].forEach(function (i) { fig.appendChild(L.wire([[x0 + W * i / 3, y0], [x0 + W * i / 3, y0 + Ht]], 'g')); fig.appendChild(L.wire([[x0, y0 + Ht * i / 3], [x0 + W, y0 + Ht * i / 3]], 'g')); });
      var base = Math.max(hy + 10, y0 + Ht * 0.62);
      L.add(fig, [s('rect', { x: sx - 9, y: base - 52, width: 18, height: 52, rx: 7, fill: RED }), s('circle', { cx: sx, cy: base - 64, r: 12, fill: RED }), s('rect', { x: x0, y: y0, width: W, height: Ht, fill: 'none', stroke: 'currentColor', 'stroke-width': 2 })]);
      var dx = Math.min(Math.abs(px - 33.3), Math.abs(px - 66.7)), dh = Math.min(Math.abs(hz - 33.3), Math.abs(hz - 66.7));
      out.innerHTML = '主角在畫面寬度的 ' + px + '% 處，地平線在高度的 ' + hz + '% 處。' + (dx < 5 ? '<span class="ok">主角在三分線上。</span>' : Math.abs(px - 50) < 5 ? '主角在正中間：穩，但比較呆板；對稱的題材（建築、倒影）才適合。' : px < 12 || px > 88 ? '<span class="warn">主角太靠邊，快掉出畫面了。</span>' : '主角不在線上也不在中間，有點尷尬。') + (dh < 5 ? '<span class="ok">地平線在三分線上：</span>' + (hz < 50 ? '地面佔三分之二，強調地面。' : '天空佔三分之二，強調天空。') : Math.abs(hz - 50) < 5 ? '地平線切在正中間：天和地一樣多，畫面被切成兩半。' : '') + '三分法不是規定，是一個好用的起點：先放在線上，再看要不要故意打破。';
    }
    var X = L.slider(root, '主角的左右位置', 5, 95, 1, 50, function (v) { return v + '%'; }, upd), H = L.slider(root, '地平線的高度', 15, 85, 1, 50, function (v) { return v + '%'; }, upd);
    out = L.out(root); upd();
  });

  // ---- 第 17 章：曲線 ----
  L.def('curve', function (root) {
    L.title(root, '把曲線拉成 S，對比就變強');
    var fig = root.appendChild(L.svg(480, 240)), out;
    function f(x, k, b) { var y = k === 0 ? x : 0.5 + 0.5 * Math.tanh(k * (x - 0.5) * 2) / Math.tanh(k); return Math.max(0, Math.min(1, y + b)); }
    function upd() {
      clear(fig);
      var k = A.get(), b = B.get(), p = [], x0 = 20, y0 = 210, S = 190;
      L.add(fig, [s('rect', { x: x0, y: y0 - S, width: S, height: S, fill: 'none', stroke: 'currentColor', 'stroke-width': 1.5 }), L.wire([[x0, y0], [x0 + S, y0 - S]], 'g dash')]);
      for (var i = 0; i <= 50; i++) p.push([x0 + i / 50 * S, y0 - f(i / 50, k, b) * S]);
      fig.appendChild(L.wire(p, 'c1'));
      for (i = 0; i < 11; i++) { var g0 = Math.round(i / 10 * 255), g1 = Math.round(f(i / 10, k, b) * 255); L.add(fig, [s('rect', { x: 240 + i * 21, y: 40, width: 21, height: 50, fill: 'rgb(' + g0 + ',' + g0 + ',' + g0 + ')' }), s('rect', { x: 240 + i * 21, y: 130, width: 21, height: 50, fill: 'rgb(' + g1 + ',' + g1 + ',' + g1 + ')' })]); }
      L.add(fig, [L.txt(240, 32, '原本的灰階', 'start', 'sm b'), L.txt(240, 122, '調整後', 'start', 'sm b'), L.txt(x0 + S / 2, y0 + 20, '原本的亮度 →', 'middle', 'sm')]);
      out.innerHTML = (k === 0 ? '曲線是直的：沒有改對比。' : k > 0 ? '曲線變成 <b>S 形</b>：中間變陡，亮的更亮、暗的更暗，<b>對比變強</b>。' + (k >= 2 ? '<span class="warn">拉太多：最亮和最暗的幾格擠在一起，分不出來了（細節不見）。</span>' : '') : '') + (b > 0.02 ? '整條往上抬：全部變亮，黑的地方變成灰的（霧霧的感覺）。' : b < -0.02 ? '整條往下壓：全部變暗，亮部的細節比較保得住。' : '') + '曲線哪裡比較陡，那一段亮度的差別就被放大；哪裡比較平，那一段就被壓扁。看右邊兩排灰階，比較相鄰兩格的差別。';
    }
    var A = L.slider(root, '對比（S 的彎度）', 0, 3, 0.25, 1, function (v) { return v.toFixed(2); }, upd), B = L.slider(root, '整體亮度', -0.25, 0.25, 0.05, 0, function (v) { return (v > 0 ? '+' : v < 0 ? '−' : '') + Math.abs(v).toFixed(2); }, upd);
    out = L.out(root); upd();
  });
})();
