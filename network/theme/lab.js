// 《訊息怎麼到那裡》的互動元件。底層在 theme/lab-core.js。
(function () {
  var L = Lab, h = L.h, s = L.s;
  var RED = '#e5534b', GRN = '#3fa55b', BLU = '#2f81f7', YEL = '#e5a50a', GRY = '#8b949e';
  function clear(e) { while (e.firstChild) e.removeChild(e.firstChild); }
  var MONO = 'font-family:ui-monospace,Menlo,Consolas,monospace;';
  var TERM = MONO + 'font-size:min(.86em,3.5vw);line-height:1.5;margin:.4em 0;padding:.5em .7em;border-radius:8px;background:#1f2328;color:#e6edf3;white-space:pre-wrap;word-break:break-all;';
  function f1(v) { var t = v >= 100 ? String(Math.round(v)) : v >= 10 ? v.toFixed(1) : v.toFixed(2); return t.indexOf('.') >= 0 ? t.replace(/\.?0+$/, '') : t; }
  function dur(sec) {
    if (sec < 0.001) return f1(sec * 1e6) + ' 微秒';
    if (sec < 1) return f1(sec * 1000) + ' 毫秒';
    if (sec < 60) return f1(sec) + ' 秒';
    if (sec < 3600) return f1(sec / 60) + ' 分鐘';
    return f1(sec / 3600) + ' 小時';
  }

  // ---- 第 1 章：約定 ----
  L.def('protocol', function (root) {
    L.title(root, '兩個人用手電筒傳話：約定一樣才聽得懂');
    var MSG = ['回家', '吃飯了', '有危險'], BOOK = [[1, 2, 3], [3, 1, 2]], BN = ['約定甲', '約定乙'], m = 1, a = 0, b = 0, fig, out;
    function decode(book, n) { for (var i = 0; i < 3; i++) if (BOOK[book][i] === n) return MSG[i]; }
    function upd() {
      var n = BOOK[a][m], got = decode(b, n); clear(fig);
      L.add(fig, [L.txt(70, 22, '傳的人：' + BN[a], 'middle', 'sm b'), L.txt(410, 22, '收的人：' + BN[b], 'middle', 'sm b'), L.txt(70, 52, '想說「' + MSG[m] + '」', 'middle', ''), s('text', { x: 410, y: 52, 'text-anchor': 'middle', fill: got === MSG[m] ? GRN : RED, 'class': 'b', text: '以為是「' + got + '」' })]);
      for (var i = 0; i < n; i++) fig.appendChild(s('circle', { cx: 240 - (n - 1) * 22 + i * 44, cy: 44, r: 14, fill: YEL, stroke: 'currentColor' }));
      fig.appendChild(L.txt(240, 82, '手電筒閃 ' + n + ' 下', 'middle', 'sm'));
      out.innerHTML = '<b>' + BN[0] + '</b>：1 下＝回家、2 下＝吃飯了、3 下＝有危險。<b>' + BN[1] + '</b>：1 下＝吃飯了、2 下＝有危險、3 下＝回家。<br>' + (a === b ? '<span class="ok">兩邊用同一套約定，訊息正確送到。</span>' : '<span class="warn">兩邊的約定不一樣。</span>光確實閃了 ' + n + ' 下、對方也確實看到了 ' + n + ' 下——傳輸本身沒有任何錯誤，但意思完全不對。') + ' 這種「事先講好、兩邊都照做的規則」就叫<b>協定</b>。網路上的每一種溝通，背後都有一份協定。';
    }
    L.pick(root, ['想說：回家', '想說：吃飯了', '想說：有危險'], 1, function (i) { m = i; upd(); });
    L.pick(root, ['傳的人用約定甲', '傳的人用約定乙'], 0, function (i) { a = i; upd(); });
    L.pick(root, ['收的人用約定甲', '收的人用約定乙'], 0, function (i) { b = i; upd(); });
    fig = root.appendChild(L.svg(480, 92)); out = L.out(root); upd();
  });

  // ---- 第 2 章：切成封包 ----
  L.def('packets', function (root) {
    L.title(root, '把一則訊息切成封包');
    var H = 40, fig = root.appendChild(L.svg(480, 150)), out, shuf = false, lost = false;
    function upd() {
      var len = A.get(), size = B.get(), n = Math.ceil(len / size), total = len + n * H, order = [], i;
      for (i = 0; i < n; i++) order.push(i);
      if (shuf) order.sort(function (p, q) { return ((p * 7 + 3) % n - (q * 7 + 3) % n) || (p - q); });
      var miss = lost && n > 1 ? Math.floor(n / 2) : -1;
      clear(fig);
      var per = Math.min(n, 12), cw = Math.min(38, 460 / per), rows = Math.ceil(n / 12);
      order.forEach(function (v, k) {
        var x = 10 + (k % 12) * cw, y = 10 + Math.floor(k / 12) * 34, gone = v === miss;
        L.add(fig, [s('rect', { x: x, y: y, width: cw - 4, height: 26, rx: 4, fill: gone ? 'none' : BLU, 'fill-opacity': 0.8, stroke: gone ? RED : 'none', 'stroke-dasharray': gone ? '4 3' : null }), s('text', { x: x + (cw - 4) / 2, y: y + 18, 'text-anchor': 'middle', 'class': 'sm b', fill: gone ? RED : '#fff', text: String(v + 1) })]);
      });
      out.innerHTML = '訊息長 <b>' + len + '</b> 個位元組，每包最多裝 <b>' + size + '</b>，要切成 <b>' + n + '</b> 包（' + len + ' ÷ ' + size + '，無條件進位）。每一包前面要加 ' + H + ' 個位元組的標頭（位址、編號、檢查碼），所以實際送出 ' + len + ' ＋ ' + n + ' × ' + H + ' ＝ <b>' + total + '</b> 個位元組，其中 <b>' + Math.round(n * H / total * 100) + '%</b> 是標頭。' + (size <= 40 ? '<span class="warn">包切得太小，信封比信還重。</span>' : size >= 1000 && n <= 2 ? '包很大的時候標頭占的比例低，但萬一這一包壞了，整包都要重傳。' : '') + (shuf ? '<br><span class="warn">封包走不同的路，到的順序亂了。</span>沒關係：每一包都有編號，收的那一邊照編號排回去就好。' : '') + (miss >= 0 ? '<br><span class="warn">第 ' + (miss + 1) + ' 包在路上不見了。</span>收的那一邊看編號就知道缺哪一包，只要請對方<b>重傳那一包</b>，其他 ' + (n - 1) + ' 包不用重來。' : '');
    }
    var A = L.slider(root, '訊息長度', 100, 6000, 100, 1500, function (v) { return v + ' 位元組'; }, upd), B = L.slider(root, '每包最多裝', 20, 1500, 20, 500, function (v) { return v + ' 位元組'; }, upd);
    L.button(root, '打亂順序', function () { shuf = !shuf; upd(); }); L.button(root, '弄丟一包', function () { lost = !lost; upd(); });
    out = L.out(root); upd();
  });

  // ---- 第 3 章：是不是同一個網路 ----
  L.def('ipaddr', function (root) {
    L.title(root, '這兩個位址在不在同一個網路裡？');
    var box = root.appendChild(h('div', { style: 'text-align:center;margin:.5em 0;line-height:2;' + MONO + 'font-size:min(1.15em,5vw)' })), out, k = 3;
    function show(lab, p, same) {
      var d = h('div', {}, h('span', { style: 'font-family:inherit;font-size:.75em;opacity:.75;margin-right:.6em', text: lab }));
      p.forEach(function (v, i) { d.appendChild(h('span', { style: 'padding:.1em .25em;border-radius:5px;font-weight:700;' + (i < k ? 'background:' + (same ? GRN : RED) + ';color:#fff' : 'border:1.5px solid ' + YEL), text: String(v) })); if (i < 3) d.appendChild(h('span', { text: '.' })); });
      return d;
    }
    function upd() {
      var a = [192, 168, 1, A.get()], b = [192, 168, B3.get(), B4.get()], same = true;
      for (var i = 0; i < k; i++) if (a[i] !== b[i]) same = false;
      clear(box); box.appendChild(show('我', a, same)); box.appendChild(show('對方', b, same));
      out.innerHTML = '網路部分是前 <b>' + k + '</b> 段（塗色的）。' + (same ? '<span class="ok">兩個位址的網路部分一樣，在同一個網路裡。</span>我可以<b>直接</b>把資料送給對方，不用經過路由器。' : '<span class="warn">網路部分不一樣，不在同一個網路裡。</span>我沒辦法直接送，要把資料交給<b>路由器</b>，請它幫忙轉出去。') + ' 這個網路裡主機部分有 ' + (4 - k) + ' 段，最多可以編 ' + (k === 3 ? '256' : '65,536') + ' 個號碼' + (k === 3 ? '（實際能給裝置用的是 254 個，頭尾兩個有特別用途）。' : '。') + (a[2] === b[2] && a[3] === b[3] ? '<span class="warn">兩台的位址完全一樣！同一個網路裡不能有兩台用同一個位址，會打架。</span>' : '');
    }
    var A = L.slider(root, '我的最後一段', 1, 254, 1, 25, String, upd), B3 = L.slider(root, '對方的第三段', 0, 3, 1, 1, String, upd), B4 = L.slider(root, '對方的最後一段', 1, 254, 1, 80, String, upd);
    L.pick(root, ['網路部分是前 3 段', '網路部分是前 2 段'], 0, function (i) { k = 3 - i; upd(); });
    out = L.out(root); upd();
  });

  // ---- 第 4 章：交換器的筆記 ----
  L.def('switch', function (root) {
    L.title(root, '交換器怎麼學會誰在哪個孔');
    var N = ['A', 'B', 'C', 'D'], known = {}, last = null, fig = root.appendChild(L.svg(480, 190)), out;
    function upd() {
      clear(fig);
      fig.appendChild(s('rect', { x: 160, y: 14, width: 160, height: 40, rx: 8, fill: 'none', stroke: 'currentColor', 'stroke-width': 2 }));
      fig.appendChild(L.txt(240, 40, '交換器', 'middle', 'b'));
      N.forEach(function (n, i) {
        var px = 60 + i * 120, sx = 184 + i * 38, on = last && (last.from === i || last.to.indexOf(i) >= 0);
        L.add(fig, [s('line', { x1: sx, y1: 54, x2: px, y2: 110, stroke: on ? (last.from === i ? BLU : last.flood ? YEL : GRN) : GRY, 'stroke-width': on ? 4 : 1.5 }),
          s('rect', { x: px - 26, y: 110, width: 52, height: 34, rx: 5, fill: last && last.dst === i ? GRN : 'none', 'fill-opacity': 0.35, stroke: 'currentColor', 'stroke-width': 1.5 }), L.txt(px, 133, n, 'middle', 'b'), L.txt(px, 162, (i + 1) + ' 號孔', 'middle', 'sm'),
          L.txt(px, 180, known[i] ? '✔ 已記住' : '還不知道', 'middle', 'sm')]);
      });
      var cnt = Object.keys(known).length;
      out.innerHTML = (last ? '<b>' + N[last.from] + ' 傳給 ' + N[last.dst] + '</b>：交換器從 ' + (last.from + 1) + ' 號孔收到這筆資料，' + (last.learned ? '先記下「<b>' + N[last.from] + ' 在 ' + (last.from + 1) + ' 號孔</b>」；' : '（' + N[last.from] + ' 在哪它早就知道了）') + (last.flood ? '<span class="warn">但它還不知道 ' + N[last.dst] + ' 在哪個孔，只好從其他每一個孔都送一份</span>（黃線）。不是 ' + N[last.dst] + ' 的電腦收到後會直接丟掉。' : '<span class="ok">它知道 ' + N[last.dst] + ' 在 ' + (last.dst + 1) + ' 號孔，只從那個孔送出去</span>（綠線）。其他電腦完全不會收到。') : '交換器剛插上電，筆記是空的。按下面的按鈕讓電腦互相傳資料。') + '<br>筆記裡現在記了 <b>' + cnt + '</b> 台。交換器不用人設定——<b>它是靠「看誰從哪個孔講話」自己學會的。</b>';
    }
    function send(a, b) { return function () { var learned = !known[a]; known[a] = true; var flood = !known[b], to = []; if (flood) { for (var i = 0; i < 4; i++) if (i !== a) to.push(i); } else to = [b]; last = { from: a, dst: b, to: to, flood: flood, learned: learned }; upd(); }; }
    L.button(root, 'A → C', send(0, 2)); L.button(root, 'C → A', send(2, 0)); L.button(root, 'B → D', send(1, 3)); L.button(root, 'D → A', send(3, 0)); L.button(root, 'A → B', send(0, 1));
    L.button(root, '拔掉電源（清空筆記）', function () { known = {}; last = null; upd(); });
    out = L.out(root); upd();
  });

  // ---- 第 5 章：找路 ----
  L.def('route', function (root) {
    L.title(root, '線斷了，封包怎麼改道？');
    var P = { A: [50, 60], B: [180, 30], C: [320, 60], D: [120, 170], E: [280, 180], F: [440, 120] };
    var E = [['A', 'B', 2], ['B', 'C', 2], ['C', 'F', 2], ['A', 'D', 3], ['D', 'E', 3], ['E', 'F', 3], ['B', 'E', 2], ['C', 'E', 2]];
    var CUT = [[], ['B-C'], ['C-F'], ['A-B'], ['A-B', 'E-F'], ['C-F', 'E-F']], which = 0, fig, out;
    function path(cut) {
      var dist = {}, prev = {}, done = {}, k;
      for (k in P) dist[k] = 1e9; dist.A = 0;
      for (var it = 0; it < 6; it++) {
        var u = null; for (k in P) if (!done[k] && (u === null || dist[k] < dist[u])) u = k;
        if (dist[u] >= 1e9) break; done[u] = 1;
        E.forEach(function (e) { if (cut.indexOf(e[0] + '-' + e[1]) >= 0) return; var v = e[0] === u ? e[1] : e[1] === u ? e[0] : null; if (v && dist[u] + e[2] < dist[v]) { dist[v] = dist[u] + e[2]; prev[v] = u; } });
      }
      if (dist.F >= 1e9) return null;
      var p = ['F']; while (p[0] !== 'A') p.unshift(prev[p[0]]);
      return { p: p, d: dist.F };
    }
    function upd() {
      var cut = CUT[which], r = path(cut); clear(fig);
      E.forEach(function (e) {
        var a = P[e[0]], b = P[e[1]], isCut = cut.indexOf(e[0] + '-' + e[1]) >= 0, on = false;
        if (r) for (var i = 0; i < r.p.length - 1; i++) if ((r.p[i] === e[0] && r.p[i + 1] === e[1]) || (r.p[i] === e[1] && r.p[i + 1] === e[0])) on = true;
        L.add(fig, [s('line', { x1: a[0], y1: a[1], x2: b[0], y2: b[1], stroke: isCut ? RED : on ? GRN : GRY, 'stroke-width': on ? 5 : 2, 'stroke-dasharray': isCut ? '5 5' : null }),
          s('text', { x: (a[0] + b[0]) / 2 + 8, y: (a[1] + b[1]) / 2 - 6, 'text-anchor': 'middle', 'class': 'sm', fill: isCut ? RED : 'currentColor', text: isCut ? '✘' : e[2] + ' ms' })]);
      });
      for (var k in P) L.add(fig, [s('circle', { cx: P[k][0], cy: P[k][1], r: 17, fill: k === 'A' || k === 'F' ? YEL : '#fff', stroke: '#333', 'stroke-width': 2 }), s('text', { x: P[k][0], y: P[k][1] + 5, 'text-anchor': 'middle', 'class': 'b', fill: '#000', text: k })]);
      out.innerHTML = '封包要從 <b>A</b> 到 <b>F</b>。線上的數字是走那一段要花的時間（毫秒）。' + (r ? '現在最快的路是 <b>' + r.p.join(' → ') + '</b>，一共 <b>' + r.d + ' 毫秒</b>，經過 ' + (r.p.length - 2) + ' 台中間的路由器。' : '<span class="warn">所有通往 F 的路都斷了，封包到不了。</span>F 等於從網路上消失了——這就是為什麼重要的地方一定要有兩條以上不同的路。') + (cut.length && r ? '<span class="ok">線斷了，但封包自己繞過去了</span>，只是慢了 ' + (r.d - 6) + ' 毫秒。傳資料的人和收資料的人完全不需要知道哪裡斷了。' : '') + ' 路由器之間會不停地互相通報「我這邊到哪裡要多久」，所以有線斷掉，幾秒到幾十秒之內大家就會改用新的路。';
    }
    L.pick(root, ['都沒斷', 'B–C 斷', 'C–F 斷', 'A–B 斷', 'A–B 和 E–F 都斷', 'C–F 和 E–F 都斷'], 0, function (i) { which = i; upd(); });
    fig = root.appendChild(L.svg(480, 210)); out = L.out(root); upd();
  });

  // ---- 第 6 章：掉包和重傳 ----
  L.def('tcp', function (root) {
    L.title(root, '路上會掉包，怎麼保證全部送到？');
    var seed = 1, fig = root.appendChild(L.svg(480, 120)), out;
    function upd() {
      var p = P.get() / 100, n = N.get(), st = seed * 7919 + 13, tries = [], total = 0;
      function rnd() { st = (st * 48271) % 2147483647; return st / 2147483647; }
      rnd(); rnd();
      for (var i = 0; i < n; i++) { var t = 1; while (rnd() < p && t < 30) t++; tries.push(t); total += t; }
      clear(fig);
      var cw = 460 / n;
      tries.forEach(function (t, i) {
        for (var k = 0; k < Math.min(t, 5); k++) fig.appendChild(s('rect', { x: 10 + i * cw + 1, y: 78 - k * 17, width: cw - 3, height: 14, rx: 3, fill: k === t - 1 ? GRN : RED, 'fill-opacity': k === t - 1 ? 1 : 0.6 }));
        fig.appendChild(L.txt(10 + i * cw + cw / 2, 108, String(i + 1), 'middle', 'sm'));
        if (t > 5) fig.appendChild(L.txt(10 + i * cw + cw / 2, 8, '+' + (t - 5), 'middle', 'sm'));
      });
      out.innerHTML = '要送 <b>' + n + '</b> 包，每一次傳送有 <b>' + P.get() + '%</b> 的機會在路上不見。每一格是一次傳送：<span class="warn">紅色＝不見了</span>，等不到確認所以重傳；<span class="ok">綠色＝對方收到並回了確認</span>。<br>這一次總共傳了 <b>' + total + '</b> 次才把 ' + n + ' 包全部送到，多花了 ' + Math.round((total - n) / n * 100) + '% 的力氣。' + (p === 0 ? '完全不掉包的時候，每包傳一次就好。' : '平均來說，掉包率 ' + P.get() + '% 時每包要傳 1 ÷ (1 − ' + p.toFixed(2) + ') ＝ <b>' + (1 / (1 - p)).toFixed(2) + '</b> 次。') + (p >= 0.3 ? '<span class="warn">掉包率這麼高，網路會慢到很難用</span>——這就是 Wi-Fi 訊號很差時的感覺。' : '') + ' 重點是：<b>不管掉多少包，最後收到的資料一包都不會少。</b>可靠是靠「一直重傳到確認為止」換來的，代價是時間。';
    }
    var P = L.slider(root, '掉包率', 0, 60, 5, 20, function (v) { return v + '%'; }, upd), N = L.slider(root, '要送幾包', 5, 20, 1, 12, String, upd);
    L.button(root, '再試一次（換一批運氣）', function () { seed++; upd(); });
    out = L.out(root); upd();
  });

  // ---- 第 7 章：DNS ----
  L.def('dns', function (root) {
    L.title(root, '查一個網址，要問幾個人？');
    var STEPS = [['你的電腦', '先翻自己的筆記（快取）：最近查過 www.example.com 嗎？', 0], ['你的電腦 → 解析器', '沒有。問電信公司的 DNS 解析器：「www.example.com 的位址是多少？」', 1], ['解析器 → 根伺服器', '解析器也不知道，去問根伺服器。根伺服器回答：「我不知道，但 .com 的事要問這幾台。」', 1], ['解析器 → .com 的伺服器', '再問 .com 的伺服器。它回答：「example.com 的事要問這一台。」', 1], ['解析器 → example.com 的伺服器', '再問 example.com 自己的伺服器。它回答：「www 是 203.0.113.5。」', 1], ['解析器 → 你的電腦', '解析器把答案帶回來，自己也記一份。', 0], ['你的電腦', '拿到 203.0.113.5，寫進筆記，開始連線。', 0]];
    var cached = 0, k = 0, list = root.appendChild(h('ol', { style: 'margin:.5em 0;padding-left:1.6em;line-height:1.6' })), out;
    function steps() { return cached ? [['你的電腦', '先翻自己的筆記（快取）：最近查過 www.example.com 嗎？', 0], ['你的電腦', '有！筆記上寫著 203.0.113.5。直接開始連線，一個人都不用問。', 0]] : STEPS; }
    function upd() {
      var st = steps(), q = 0; clear(list);
      st.forEach(function (x, i) { if (i <= k) q += x[2]; list.appendChild(h('li', { style: i > k ? 'opacity:.25' : i === k ? 'font-weight:700' : '' }, h('span', { style: 'color:' + BLU, text: x[0] + '：' }), i <= k ? x[1] : '……')); });
      out.innerHTML = '第 ' + (k + 1) + ' 步／共 ' + st.length + ' 步。到目前為止在網路上問了 <b>' + q + '</b> 次。' + (k === st.length - 1 ? (cached ? '<span class="ok">有快取的時候，查詢幾乎不花時間。</span>你每天連的網站大部分都是從快取拿到答案的。筆記不會永遠留著：每筆答案都有「保存期限」，過期了就要重新問，這樣網站搬家時大家才會拿到新的位址。' : '<span class="ok">查到了。</span>一共問了 4 次：解析器 1 次，解析器再替你問了 3 層。注意每一層都<b>只知道下一層該問誰</b>，沒有任何一台機器記得全世界所有的網址。按上面的「剛查過」看看第二次會怎樣。') : '按「下一步」。');
    }
    L.pick(root, ['第一次查', '剛查過（有快取）'], 0, function (i) { cached = i; k = 0; upd(); });
    L.button(root, '下一步 ▶', function () { if (k < steps().length - 1) k++; upd(); }); L.button(root, '重來', function () { k = 0; upd(); });
    out = L.out(root); upd();
  });

  // ---- 第 8 章：HTTP ----
  L.def('http', function (root) {
    L.title(root, '跟伺服器要不同的東西，它怎麼回答？');
    var R = [['/', 200, 'OK', '<html>…首頁的內容…</html>', '要的東西存在，伺服器把它送回來。這是最常見的回答。'], ['/books/list.html', 200, 'OK', '<html>…書單…</html>', '同樣是成功。路徑不同，拿到的內容就不同。'], ['/old-page', 301, 'Moved Permanently', 'Location: /new-page', '這一頁<b>搬家了</b>，伺服器告訴你新的位置。瀏覽器會自動再發一次請求去新的地方，你通常不會察覺。'], ['/members-only', 403, 'Forbidden', '（沒有內容）', '這個東西存在，但<b>你沒有權限看</b>。'], ['/no-such-page', 404, 'Not Found', '<html>…找不到這個網頁…</html>', '伺服器有收到請求，也有回答，但它那裡<b>沒有這個東西</b>。通常是網址打錯，或者那一頁被刪掉了。'], ['/report', 500, 'Internal Server Error', '（沒有內容）', '<b>伺服器自己出問題了</b>（多半是它的程式有蟲）。這不是你的錯，只能等對方修好。']];
    var k = 0, req = root.appendChild(h('pre', { style: TERM })), res = root.appendChild(h('pre', { style: TERM })), out;
    function upd() {
      var r = R[k], col = r[1] < 300 ? '#7ee787' : r[1] < 400 ? '#79c0ff' : r[1] < 500 ? '#ffa657' : '#ff7b72';
      req.textContent = '瀏覽器送出 ▶\nGET ' + r[0] + ' HTTP/1.1\nHost: www.example.com';
      clear(res); res.appendChild(h('span', { text: '◀ 伺服器回答\n' })); res.appendChild(h('span', { style: 'color:' + col + ';font-weight:700', text: 'HTTP/1.1 ' + r[1] + ' ' + r[2] })); res.appendChild(h('span', { text: '\n' + r[3] }));
      out.innerHTML = '狀態碼 <b>' + r[1] + '</b>：' + r[4] + '<br>狀態碼的第一個數字就說明了大概：<b>2</b> 開頭＝成功；<b>3</b> 開頭＝去別的地方找；<b>4</b> 開頭＝<b>你這邊</b>要的東西有問題；<b>5</b> 開頭＝<b>伺服器那邊</b>出問題。';
    }
    L.pick(root, R.map(function (r) { return r[0]; }), 0, function (i) { k = i; upd(); });
    out = L.out(root); upd();
  });

  // ---- 第 9 章：延遲和頻寬 ----
  L.def('latency', function (root) {
    L.title(root, '遠近和粗細，哪一個決定快慢？');
    var SZ = [[0.001, '一則文字訊息（1 KB）'], [0.1, '一個簡單的網頁（100 KB）'], [3, '一張照片（3 MB）'], [50, '一首歌的無損檔（50 MB）'], [1000, '一部高畫質電影（1 GB）'], [50000, '一款大型遊戲（50 GB）']], fig = root.appendChild(L.svg(480, 70)), out;
    function upd() {
      var d = D.get(), bw = B.get(), sz = SZ[S.get()], lat = d / 200000, rt = 2 * lat, xfer = sz[0] * 8 / bw, total = rt + xfer, w1 = Math.max(2, 440 * rt / total), w2 = Math.max(2, 440 - w1);
      clear(fig);
      L.add(fig, [s('rect', { x: 20, y: 24, width: w1, height: 24, fill: YEL }), s('rect', { x: 20 + w1, y: 24, width: w2, height: 24, fill: BLU }), L.txt(20, 16, '等訊號來回（延遲）', 'start', 'sm'), L.txt(460, 16, '把資料流完（頻寬）', 'end', 'sm'), L.txt(20, 64, dur(rt), 'start', 'sm b'), L.txt(460, 64, dur(xfer), 'end', 'sm b')]);
      out.innerHTML = '距離 <b>' + d + ' 公里</b>：光在光纖裡每秒跑 20 萬公里，單程 ' + dur(lat) + '，一來一回 <b>' + dur(rt) + '</b>。<br>' + sz[1] + '，頻寬 <b>' + bw + ' Mbps</b>：' + f1(sz[0] * 8) + ' Mb ÷ ' + bw + ' ＝ <b>' + dur(xfer) + '</b>。<br>' + (rt > xfer * 3 ? '<span class="warn">這裡幾乎全是在等訊號來回。</span>資料很小的時候，頻寬再大也沒用——要快只能<b>縮短距離</b>。打遊戲、視訊「卡卡的」就是這種情況。' : xfer > rt * 3 ? '<span class="warn">這裡幾乎全是在等資料流完。</span>資料很大的時候，距離遠近差別不大——要快就要<b>加大頻寬</b>。' : '兩個因素差不多重要。') + '（真實的網路還要加上每一台路由器處理的時間，而且線路不會走直線，實際的延遲通常是這裡算的 1.5 到 2 倍以上。）';
    }
    var D = L.slider(root, '距離', 10, 15000, 10, 2100, function (v) { return v + ' 公里'; }, upd), B = L.slider(root, '頻寬', 1, 1000, 1, 100, function (v) { return v + ' Mbps'; }, upd), S = L.slider(root, '要傳的東西', 0, 5, 1, 1, function (v) { return SZ[v][1].split('（')[0]; }, upd);
    out = L.out(root); upd();
  });

  // ---- 第 10 章：Wi-Fi 訊號 ----
  L.def('wifi', function (root) {
    L.title(root, '離路由器越遠、隔越多牆，訊號剩多少？');
    var fig = root.appendChild(L.svg(480, 110)), out;
    function upd() {
      var d = D.get(), w = W.get(), ratio = 1 / (d * d) / Math.pow(4, w), bars = ratio > 1 / 30 ? 4 : ratio > 1 / 300 ? 3 : ratio > 1 / 3000 ? 2 : ratio > 1 / 30000 ? 1 : 0;
      clear(fig);
      L.add(fig, [s('rect', { x: 20, y: 50, width: 30, height: 20, rx: 4, fill: YEL }), L.txt(35, 90, '路由器', 'middle', 'sm')]);
      var px = 60 + (d - 1) * 380 / 29 + 20;
      for (var i = 0; i < w; i++) fig.appendChild(s('rect', { x: 60 + (i + 1) * (px - 60) / (w + 1) - 3, y: 20, width: 6, height: 70, fill: GRY }));
      for (var k = 0; k < 4; k++) fig.appendChild(s('rect', { x: px - 14 + k * 8, y: 66 - k * 8, width: 6, height: 8 + k * 8, fill: k < bars ? GRN : 'none', stroke: 'currentColor', 'stroke-opacity': 0.5 }));
      fig.appendChild(L.txt(px, 100, bars === 0 ? '連不上' : bars + ' 格', 'middle', 'sm b'));
      out.innerHTML = '距離 <b>' + d + ' 公尺</b>，中間隔 <b>' + w + ' 道牆</b>。和站在 1 公尺的地方比：距離讓訊號變成 1 ÷ (' + d + ' × ' + d + ') ＝ <b>' + d * d + ' 分之 1</b>' + (w ? '；每道牆再擋掉四分之三，' + w + ' 道牆變成 <b>' + Math.pow(4, w) + ' 分之 1</b>；合起來只剩 <b>' + (d * d * Math.pow(4, w)).toLocaleString('en-US') + ' 分之 1</b>' : '') + '。' + (bars >= 3 ? '<span class="ok">訊號夠強。</span>' : bars >= 1 ? '<span class="warn">訊號偏弱：</span>資料常常要重傳，速度會掉很多。' : '<span class="warn">太弱了，連不上。</span>') + ' 無線電波往四面八方散開，<b>距離變 2 倍，強度剩 4 分之 1</b>（距離 3 倍剩 9 分之 1）。聽起來剩很少，但手機的天線非常靈敏，剩幾萬分之一還收得到。（這是簡化的算法：每道牆擋多少要看材質，水泥牆和金屬擋得多，木板和玻璃擋得少。）';
    }
    var D = L.slider(root, '距離', 1, 30, 1, 5, function (v) { return v + ' 公尺'; }, upd), W = L.slider(root, '隔幾道牆', 0, 4, 1, 1, String, upd);
    out = L.out(root); upd();
  });

  // ---- 第 11 章：在公開場合商量出祕密 ----
  L.def('dh', function (root) {
    L.title(root, '兩個人在大庭廣眾下喊話，卻能商量出只有彼此知道的數字');
    var Pm = 23, G = 5, tb = root.appendChild(h('div', { style: 'margin:.5em 0' })), out;
    function pw(b, e) { var r = 1; for (var i = 0; i < e; i++) r = (r * b) % Pm; return r; }
    function row(who, txt, pub) { return h('div', { style: 'display:flex;gap:.6em;padding:.35em .2em;border-bottom:1px solid rgba(128,128,128,.3);align-items:baseline' }, h('b', { style: 'min-width:3.2em;color:' + (pub ? RED : BLU), text: who }), h('span', { html: txt })); }
    function upd() {
      var a = A.get(), b = B.get(), pa = pw(G, a), pb = pw(G, b), ka = pw(pb, a), kb = pw(pa, b); clear(tb);
      tb.appendChild(row('公開', '大家講好兩個數：<b>5</b> 和 <b>23</b>。所有人都聽得到。', true));
      tb.appendChild(row('小安', '偷偷選一個數 <b>' + a + '</b>（不說出來）。算 5 自己乘 ' + a + ' 次，除以 23 的餘數 ＝ <b>' + pa + '</b>。'));
      tb.appendChild(row('阿哲', '偷偷選一個數 <b>' + b + '</b>（不說出來）。算 5 自己乘 ' + b + ' 次，除以 23 的餘數 ＝ <b>' + pb + '</b>。'));
      tb.appendChild(row('公開', '小安大聲說「<b>' + pa + '</b>」，阿哲大聲說「<b>' + pb + '</b>」。所有人都聽得到。', true));
      tb.appendChild(row('小安', '拿阿哲的 ' + pb + '，自己乘 ' + a + ' 次，除以 23 的餘數 ＝ <b style="color:' + GRN + '">' + ka + '</b>。'));
      tb.appendChild(row('阿哲', '拿小安的 ' + pa + '，自己乘 ' + b + ' 次，除以 23 的餘數 ＝ <b style="color:' + GRN + '">' + kb + '</b>。'));
      out.innerHTML = '<span class="ok">兩個人算出同一個數：' + ka + '。</span>這就是他們的共用鑰匙。旁邊偷聽的人只聽到 5、23、' + pa + '、' + pb + ' 這四個數，沒聽到 ' + a + ' 和 ' + b + '。要從「5 乘幾次除以 23 餘 ' + pa + '」反推出是幾次，只能一個一個試。<br>這裡的數字很小，試 22 次以內一定試得出來。真正的網路用的數字有<b>好幾百位數</b>，一個一個試，用全世界的電腦試到太陽熄滅都試不完——但小安和阿哲各自只要算一下就好。' + (ka === 1 ? '<span class="warn">（這一組剛好算出 1，是很差的鑰匙；實際的系統會避開這種情況。）</span>' : '') + ' 這個方法叫<b>金鑰交換</b>，每一次你連上 https 的網站，瀏覽器都在做類似的事。';
    }
    var A = L.slider(root, '小安偷偷選的數', 2, 20, 1, 6, String, upd), B = L.slider(root, '阿哲偷偷選的數', 2, 20, 1, 15, String, upd);
    out = L.out(root); upd();
  });

  // ---- 第 12 章：打開一個網頁要多久 ----
  L.def('journey', function (root) {
    L.title(root, '打開一個網頁，時間花在哪裡？');
    var far = 1, cdn = 0, cache = 0, fig = root.appendChild(L.svg(480, 150)), out, COL = [YEL, BLU, '#8e6fd8', GRN, RED];
    function upd() {
      var files = F.get(), rtt = (far && !cdn) ? 180 : 10, st = [['查 DNS', cache ? 0 : 30], ['TCP 打招呼', rtt], ['建立加密', rtt], ['要第一頁', rtt + 50], ['要其他 ' + files + ' 個檔案', Math.ceil(files / 6) * rtt]], total = 0, x = 20;
      st.forEach(function (q) { total += q[1]; });
      clear(fig);
      st.forEach(function (q, i) {
        var w = 440 * q[1] / Math.max(total, 1);
        if (q[1] > 0) fig.appendChild(s('rect', { x: x, y: 12, width: Math.max(w, 1), height: 26, fill: COL[i] }));
        L.add(fig, [s('rect', { x: 20, y: 54 + i * 19, width: 12, height: 12, fill: COL[i] }), L.txt(38, 65 + i * 19, q[0], 'start', 'sm'), L.txt(460, 65 + i * 19, q[1] + ' 毫秒', 'end', 'sm b')]);
        x += w;
      });
      out.innerHTML = '伺服器在<b>' + (far ? '美國東岸' : '台灣') + '</b>' + (cdn ? '，但有用<b>內容傳遞網路</b>（附近就有副本）' : '') + '。訊號一來一回大約 <b>' + rtt + ' 毫秒</b>。<br>全部加起來大約 <b>' + (total >= 1000 ? (total / 1000).toFixed(1) + ' 秒' : total + ' 毫秒') + '</b>。' + (rtt > 100 ? '<span class="warn">每一個步驟都要等訊號飛越太平洋再飛回來。</span>連線還沒開始傳任何內容，光是打招呼和建立加密就花了 ' + (2 * rtt) + ' 毫秒。' : '<span class="ok">伺服器（或它的副本）就在附近，每一趟來回都很短。</span>') + ' 「其他檔案」是網頁裡的圖片、字型、程式；瀏覽器一次大約同時要 6 個，所以 ' + files + ' 個檔案要 ' + Math.ceil(files / 6) + ' 輪。<b>網頁慢，多半不是因為「網路不夠粗」，而是「來回的次數太多、每一趟太遠」。</b>（數字是簡化的估計，用來看比例。）';
    }
    L.pick(root, ['伺服器在台灣', '伺服器在美國東岸'], 1, function (i) { far = i; upd(); });
    L.pick(root, ['沒有 CDN', '有 CDN'], 0, function (i) { cdn = i; upd(); });
    L.pick(root, ['DNS 要重新查', 'DNS 有快取'], 0, function (i) { cache = i; upd(); });
    var F = L.slider(root, '網頁裡還有幾個檔案', 0, 90, 6, 30, String, upd);
    out = L.out(root); upd();
  });
})();
