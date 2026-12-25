// 《飛起來》的互動元件。底層在 theme/lab-core.js。
(function () {
  var L = Lab, h = L.h, s = L.s;
  var RED = '#e5534b', GRN = '#3fa55b', BLU = '#2f81f7', YEL = '#e5a50a', GRY = '#8b949e', ORG = '#d9822b';
  function clear(e) { while (e.firstChild) e.removeChild(e.firstChild); }
  function f1(v) { var t = Math.abs(v) >= 100 ? String(Math.round(v)) : Math.abs(v) >= 10 ? v.toFixed(1) : v.toFixed(2); return t.indexOf('.') >= 0 ? t.replace(/\.?0+$/, '') : t; }
  function arrow(x1, y1, x2, y2, col, w) {
    var a = Math.atan2(y2 - y1, x2 - x1), hl = 10;
    if (Math.abs(x2 - x1) + Math.abs(y2 - y1) < 3) return s('g');
    return s('g', {}, s('line', { x1: x1, y1: y1, x2: x2, y2: y2, stroke: col, 'stroke-width': w || 4, 'stroke-linecap': 'round' }),
      s('polygon', { points: L.pts([[x2 + hl * Math.cos(a), y2 + hl * Math.sin(a)], [x2 + hl * 0.6 * Math.cos(a + 2.2), y2 + hl * 0.6 * Math.sin(a + 2.2)], [x2 + hl * 0.6 * Math.cos(a - 2.2), y2 + hl * 0.6 * Math.sin(a - 2.2)]]), fill: col }));
  }
  function planeSide(cx, cy, sc, rot, fill) {
    return s('g', { transform: 'translate(' + cx + ',' + cy + ') rotate(' + (rot || 0) + ') scale(' + (sc || 1) + ')' },
      s('path', { d: 'M-70 0Q-70 -10 -40 -11L40 -11Q70 -8 78 2Q70 10 40 10L-50 10Q-70 8 -70 0z', fill: fill || '#cfe8ff', stroke: '#333', 'stroke-width': 2 }),
      s('path', { d: 'M-66 -8L-82 -34L-62 -34L-44 -11z', fill: fill || '#cfe8ff', stroke: '#333', 'stroke-width': 2 }),
      s('path', { d: 'M-12 2L22 2L4 16L-30 16z', fill: '#eee', stroke: '#333', 'stroke-width': 2 }));
  }

  // ---- 第 1 章：四種力 ----
  L.def('forces', function (root) {
    L.title(root, '調整四種力，看飛機會怎麼動');
    var fig = root.appendChild(L.svg(480, 220)), out;
    function upd() {
      var Lf = A.get(), W = 100, T = B.get(), Dg = C.get(), v = Lf - W, hz = T - Dg; clear(fig);
      L.add(fig, [planeSide(240, 110, 1, 0), arrow(240, 96, 240, 96 - Lf * 0.7, BLU), arrow(240, 122, 240, 122 + W * 0.7, RED), arrow(320, 110, 320 + T * 1.1, 110, GRN), arrow(168, 110, 168 - Dg * 1.1, 110, ORG),
        L.txt(276, 40, '升力 ' + Lf, 'start', 'sm b'), L.txt(276, 190, '重力 100', 'start', 'sm b'), L.txt(430, 96, '推力 ' + T, 'middle', 'sm b'), L.txt(60, 96, '阻力 ' + Dg, 'middle', 'sm b')]);
      out.innerHTML = '上下：升力 ' + Lf + '、重力 100，' + (v === 0 ? '<span class="ok">剛好抵消，高度不變。</span>' : v > 0 ? '升力多了 ' + v + '，<b>飛機會越來越快地往上</b>。' : '升力少了 ' + (-v) + '，<b>飛機會越來越快地往下掉</b>。') + '<br>前後：推力 ' + T + '、阻力 ' + Dg + '，' + (hz === 0 ? '<span class="ok">剛好抵消，速度不變。</span>' : hz > 0 ? '推力多了 ' + hz + '，<b>飛機會加速</b>。' : '阻力多了 ' + (-hz) + '，<b>飛機會減速</b>。') + (v === 0 && hz === 0 ? '<br>四種力兩兩抵消——飛機<b>不是靜止</b>，而是保持原來的速度和高度一直飛。這叫等速平飛，是客機巡航時的狀態。' : '<br>注意：力不平衡的時候，改變的是「速度」。只要差距還在，速度就會一直變。') + '（重力固定是 100；實際上速度一變，升力和阻力也會跟著變，第 3、4 章會講。）';
    }
    var A = L.slider(root, '升力', 40, 160, 5, 100, String, upd), B = L.slider(root, '推力', 0, 80, 5, 40, String, upd), C = L.slider(root, '阻力', 0, 80, 5, 40, String, upd);
    out = L.out(root); upd();
  });

  // ---- 第 2 章：高度和空氣 ----
  L.def('air', function (root) {
    L.title(root, '往上爬，空氣剩多少？');
    var T = [[0, 1013, 1.225, 15], [1000, 899, 1.112, 8.5], [2000, 795, 1.007, 2], [3000, 701, 0.909, -4.5], [4000, 617, 0.819, -11], [5000, 540, 0.736, -17.5], [6000, 472, 0.660, -24], [7000, 411, 0.590, -30.5], [8000, 356, 0.525, -37], [9000, 307, 0.466, -43.5], [10000, 264, 0.413, -50], [11000, 226, 0.364, -56.5], [12000, 193, 0.311, -56.5]];
    var fig = root.appendChild(L.svg(480, 90)), out;
    function at(hh) { for (var i = 0; i < T.length - 1; i++) if (hh <= T[i + 1][0]) { var a = T[i], b = T[i + 1], k = (hh - a[0]) / (b[0] - a[0]); return [a[1] + (b[1] - a[1]) * k, a[2] + (b[2] - a[2]) * k, a[3] + (b[3] - a[3]) * k]; } return T[T.length - 1].slice(1); }
    function upd() {
      var hh = H.get(), r = at(hh), pc = r[0] / 1013 * 100, dc = r[1] / 1.225 * 100; clear(fig);
      L.add(fig, [L.txt(20, 16, '氣壓', 'start', 'sm b'), s('rect', { x: 20, y: 22, width: 440, height: 18, fill: 'none', stroke: 'currentColor', 'stroke-opacity': 0.4 }), s('rect', { x: 20, y: 22, width: 4.4 * pc, height: 18, fill: BLU }), L.txt(460, 16, Math.round(pc) + '%', 'end', 'sm b'),
        L.txt(20, 58, '空氣密度', 'start', 'sm b'), s('rect', { x: 20, y: 64, width: 440, height: 18, fill: 'none', stroke: 'currentColor', 'stroke-opacity': 0.4 }), s('rect', { x: 20, y: 64, width: 4.4 * dc, height: 18, fill: GRN }), L.txt(460, 58, Math.round(dc) + '%', 'end', 'sm b')]);
      var where = hh < 300 ? '平地' : hh < 2500 ? '中等高度的山區' : hh < 4200 ? '台灣的高山（玉山 3952 公尺）' : hh < 8000 ? '喜馬拉雅山的基地營以上；小型無人機多半上不來' : hh < 9500 ? '聖母峰頂（8849 公尺）附近' : '噴射客機巡航的高度';
      out.innerHTML = '高度 <b>' + hh + ' 公尺</b>（' + where + '）。氣壓大約 <b>' + Math.round(r[0]) + ' 百帕</b>，是海平面的 ' + Math.round(pc) + '%；每立方公尺的空氣重 <b>' + r[1].toFixed(2) + ' 公斤</b>，是海平面的 ' + Math.round(dc) + '%；氣溫大約 <b>' + f1(r[2]) + '°C</b>。' + (dc < 50 ? '<span class="warn">空氣不到平地的一半。</span>機翼和螺旋槳能推的空氣變少，要飛得更快（或轉得更快）才撐得住同樣的重量；人不戴氧氣面罩也撐不久。' : dc < 80 ? '空氣明顯變稀：同一架無人機在這裡懸停，馬達要轉得比平地快，電也用得比較快。' : '和平地差不多。') + '（這是「標準大氣」的平均值，實際會隨天氣變化。）';
    }
    var H = L.slider(root, '高度', 0, 12000, 100, 0, function (v) { return v + ' 公尺'; }, upd);
    out = L.out(root); upd();
  });

  // ---- 第 3 章：升力 ----
  L.def('lift', function (root) {
    L.title(root, '速度、攻角、機翼面積：哪一個最能增加升力？');
    var fig = root.appendChild(L.svg(480, 150)), out, W = 600;
    function cl(a) { return a <= 15 ? 0.2 + 0.09 * a : Math.max(0.5, 1.55 - 0.12 * (a - 15)); }
    function upd() {
      var v = V.get(), a = A.get(), S = Sl.get(), lift = 0.5 * 1.225 * v * v * S * cl(a) / 9.8, stall = a > 15; clear(fig);
      var g = s('g', { transform: 'rotate(' + (-a) + ' 150 80)' }, s('path', { d: 'M90 80Q100 60 140 60Q190 64 220 82Q170 86 110 88Q88 88 90 80z', fill: stall ? '#ffd8d3' : '#fff8c5', stroke: '#333', 'stroke-width': 2 }));
      fig.appendChild(g);
      for (var i = 0; i < 3; i++) fig.appendChild(arrow(10, 60 + i * 20, 10 + v * 1.2, 60 + i * 20, BLU, 2.5));
      var hgt = Math.min(110, lift / W * 60);
      L.add(fig, [arrow(150, 62, 150, 62 - Math.min(52, hgt * 0.5), GRN), s('rect', { x: 330, y: 130 - hgt, width: 40, height: hgt, fill: lift >= W ? GRN : RED }), s('rect', { x: 400, y: 70, width: 40, height: 60, fill: GRY }), L.txt(350, 146, '升力', 'middle', 'sm b'), L.txt(420, 146, '重量', 'middle', 'sm b'), s('line', { x1: 320, y1: 70, x2: 450, y2: 70, stroke: 'currentColor', 'stroke-dasharray': '4 3' })]);
      if (stall) fig.appendChild(L.txt(150, 130, '失速！', 'middle', 'b'));
      out.innerHTML = '這架小飛機連人重 <b>' + W + ' 公斤</b>。速度每秒 ' + v + ' 公尺（時速 ' + Math.round(v * 3.6) + ' 公里）、攻角 ' + a + '°、機翼面積 ' + S + ' 平方公尺 → 升力大約 <b>' + Math.round(lift) + ' 公斤重</b>。' + (lift >= W * 1.03 ? '<span class="ok">升力大於重量，會往上爬。</span>' : lift >= W * 0.97 ? '<span class="ok">升力剛好等於重量，可以平飛。</span>' : '<span class="warn">升力不夠，會往下掉。</span>') + (stall ? '<span class="warn">攻角超過 15° 左右，機翼上方的氣流貼不住了：升力不增反減，這就是失速。</span>要改出失速，得把機頭<b>壓低</b>、讓攻角變小。' : '') + '<br>試三件事：①速度加倍 → 升力變 <b>4 倍</b>（速度的平方）。②面積加倍 → 升力 2 倍。③攻角加大 → 升力增加，但超過某個角度就失速。<b>速度是最有力的一項</b>，所以飛機起飛前要先在跑道上衝到夠快。';
    }
    var V = L.slider(root, '速度', 10, 80, 1, 35, function (x) { return '每秒 ' + x + ' 公尺'; }, upd), A = L.slider(root, '攻角', 0, 24, 1, 5, function (x) { return x + '°'; }, upd), Sl = L.slider(root, '機翼面積', 6, 30, 1, 14, function (x) { return x + ' 平方公尺'; }, upd);
    out = L.out(root); upd();
  });

  // ---- 第 4 章：滑翔 ----
  L.def('glide', function (root) {
    L.title(root, '引擎全部熄火，還能飛多遠？');
    var K = [['飛鼠', 2.5], ['紙飛機', 5], ['太空梭', 4.5], ['小型螺旋槳飛機', 9], ['噴射客機', 17], ['高性能滑翔機', 50]], k = 4, fig, out;
    function upd() {
      var g = K[k][1], hh = H.get(), d = hh * g / 1000; clear(fig);
      var W2 = 440, x1 = 20 + W2, y0 = 20, y1 = 110, gmax = 50 * 12000 / 1000, x = 20 + Math.max(6, W2 * d / gmax);
      L.add(fig, [s('line', { x1: 20, y1: y1, x2: x1, y2: y1, stroke: 'currentColor', 'stroke-width': 2 }), s('line', { x1: 20, y1: y1 - (y1 - y0) * hh / 12000, x2: x, y2: y1, stroke: BLU, 'stroke-width': 3 }), s('circle', { cx: 20, cy: y1 - (y1 - y0) * hh / 12000, r: 5, fill: RED }), L.txt(x, y1 + 18, f1(d) + ' 公里', x > 380 ? 'end' : 'middle', 'sm b'), L.txt(26, y1 - (y1 - y0) * hh / 12000 - 8, hh + ' 公尺', 'start', 'sm')]);
      out.innerHTML = '<b>' + K[k][0] + '</b>的滑翔比大約是 <b>' + g + '</b>：每掉 1 公尺，往前 ' + g + ' 公尺。從 ' + hh + ' 公尺的高度開始，最遠可以滑 ' + hh + ' × ' + g + ' ＝ <b>' + f1(d) + ' 公里</b>。' + (k === 4 ? '客機在巡航高度兩具引擎都失效，還能滑一兩百公里，足夠飛行員找地方降落——飛機沒有引擎<b>不會像石頭一樣掉下來</b>。' : k === 5 ? '滑翔機細長的機翼把阻力降到極低；再加上會利用上升的熱氣流，可以一整天不落地，飛上千公里。' : k === 2 ? '太空梭返回地球時是一架沒有動力的滑翔機，但它又重、機翼又短，滑翔比很差，飛行員形容像「在開一塊磚頭」。' : k === 0 ? '飛鼠不是真的飛，是滑翔：張開四肢之間的皮膜，從高的樹滑到低的樹。' : '') + '（圖沒有照比例畫：實際的滑翔路線比圖上平緩得多。這是沒有風的情況。）';
    }
    L.pick(root, K.map(function (x) { return x[0]; }), 4, function (i) { k = i; upd(); });
    fig = root.appendChild(L.svg(480, 134));
    var H = L.slider(root, '開始的高度', 100, 12000, 100, 10000, function (v) { return v + ' 公尺'; }, upd);
    out = L.out(root); upd();
  });

  // ---- 第 5 章：重心 ----
  L.def('cg', function (root) {
    L.title(root, '把重心往前或往後移，飛機還穩嗎？');
    var fig = root.appendChild(L.svg(480, 190)), out;
    function upd() {
      var c = C.get(), state = c < -25 ? 0 : c <= -3 ? 1 : c <= 3 ? 2 : 3; clear(fig);
      var px = 240, py = 86, cgx = px - c * 1.6;
      L.add(fig, [planeSide(px, py, 1.1, state === 3 ? -14 : state === 0 ? 8 : 0, state === 1 ? '#dafbe1' : state === 2 ? '#fff8c5' : '#ffd8d3'), arrow(px, py - 14, px, py - 62, BLU, 3.5), L.txt(px + 8, py - 54, '升力中心', 'start', 'sm b'), s('circle', { cx: cgx, cy: py, r: 6, fill: RED }), arrow(cgx, py + 12, cgx, py + 58, RED, 3.5), L.txt(cgx, py + 76, '重心', 'middle', 'sm b'), L.txt(60, 176, '← 機尾', 'middle', 'sm'), L.txt(420, 176, '機頭 →', 'middle', 'sm')]);
      out.innerHTML = '重心在升力中心的' + (c < 0 ? '<b>前面</b> ' + (-c) + ' 格' : c > 0 ? '<b>後面</b> ' + c + ' 格' : '<b>正下方</b>') + '。' + ['<span class="warn">太靠前：</span>非常穩定，但機頭太重，一直往下栽，要把升降舵用力往上打才抬得起來，阻力大、飛不遠。紙飛機迴紋針夾太多就是這樣。', '<span class="ok">穩定：</span>機頭被陣風吹高，機翼的升力會把它扳回來；機頭低了也會自己抬回來。一般的飛機和紙飛機都要調在這個範圍。', '<span class="warn">隨遇而安：</span>被吹歪了不會自己回來，也不會更歪。要一直修正，飛起來很累。', '<span class="warn">不穩定：</span>機頭一抬，升力反而把它推得更高，越抬越高直到失速，然後栽下來。紙飛機丟出去馬上翻筋斗、或忽高忽低，多半是重心太後面。'][state] + ' 道理像射飛鏢：重的那一頭在前面、羽毛在後面，所以它會乖乖頭朝前飛；反過來拿就會翻轉。';
    }
    var C = L.slider(root, '重心的位置（負＝往前，正＝往後）', -40, 20, 1, -12, function (v) { return v > 0 ? '後 ' + v : v < 0 ? '前 ' + (-v) : '0'; }, upd);
    out = L.out(root); upd();
  });

  // ---- 第 5 章：三個軸 ----
  L.def('axes', function (root) {
    L.title(root, '動哪一個舵面，飛機怎麼轉？');
    var K = [['升降舵往上', '俯仰', '水平尾翼後緣那一片往上翹 → 空氣把機尾往下壓 → <b>機頭抬高</b>。駕駛桿往後拉就是這個動作。', 0, -16, 0], ['升降舵往下', '俯仰', '升降舵往下 → 機尾被往上推 → <b>機頭壓低</b>。駕駛桿往前推。', 0, 16, 0], ['副翼：左上右下', '滾轉', '左邊副翼往上（左翼升力變小）、右邊副翼往下（右翼升力變大）→ <b>飛機往左傾斜</b>。兩邊的副翼永遠一上一下、方向相反。', 1, 0, -24], ['副翼：左下右上', '滾轉', '反過來 → <b>飛機往右傾斜</b>。', 1, 0, 24], ['方向舵往左', '偏航', '垂直尾翼後緣那一片往左偏 → 空氣把機尾往右推 → <b>機頭往左擺</b>。腳踩左邊的踏板。', 2, -18, 0], ['方向舵往右', '偏航', '方向舵往右 → <b>機頭往右擺</b>。', 2, 18, 0]], k = 0, fig, out;
    function upd() {
      var q = K[k]; clear(fig);
      if (q[3] === 0) L.add(fig, [L.txt(240, 16, '從側面看', 'middle', 'sm'), planeSide(240, 80, 1.1, q[4], '#cfe8ff')]);
      else if (q[3] === 1) L.add(fig, [L.txt(240, 16, '從後面看', 'middle', 'sm'), s('g', { transform: 'translate(240,80) rotate(' + q[5] + ')' }, s('rect', { x: -120, y: -5, width: 240, height: 10, rx: 5, fill: '#cfe8ff', stroke: '#333', 'stroke-width': 2 }), s('circle', { cx: 0, cy: 0, r: 18, fill: '#cfe8ff', stroke: '#333', 'stroke-width': 2 }), s('rect', { x: -4, y: -46, width: 8, height: 30, fill: '#cfe8ff', stroke: '#333', 'stroke-width': 2 }), s('rect', { x: -40, y: -40, width: 80, height: 6, fill: '#cfe8ff', stroke: '#333', 'stroke-width': 1.5 }))]);
      else L.add(fig, [L.txt(240, 16, '從上面看（機頭朝上）', 'middle', 'sm'), s('g', { transform: 'translate(240,84) rotate(' + q[4] + ')' }, s('rect', { x: -8, y: -62, width: 16, height: 124, rx: 8, fill: '#cfe8ff', stroke: '#333', 'stroke-width': 2 }), s('rect', { x: -100, y: -18, width: 200, height: 20, rx: 6, fill: '#cfe8ff', stroke: '#333', 'stroke-width': 2 }), s('rect', { x: -36, y: 44, width: 72, height: 12, rx: 4, fill: '#cfe8ff', stroke: '#333', 'stroke-width': 2 }))]);
      out.innerHTML = '<b>' + q[0] + '</b> → ' + q[1] + '。' + q[2] + '<br>三種舵面的道理相同：<b>把某一小片翼面扳歪，改變那個地方空氣推它的力量，飛機就繞著重心轉。</b>飛機要轉彎，不是只打方向舵（那樣會側滑），而是先用副翼讓機身傾斜，讓升力斜向一邊把飛機「拉」過去。';
    }
    L.pick(root, K.map(function (x) { return x[0]; }), 0, function (i) { k = i; upd(); });
    fig = root.appendChild(L.svg(480, 160)); out = L.out(root); upd();
  });

  // ---- 第 7 章：推力 ----
  L.def('thrust', function (root) {
    L.title(root, '同樣的推力：推很多空氣，還是推很快？');
    var fig = root.appendChild(L.svg(480, 110)), out;
    function upd() {
      var m = M.get(), v = V.get(), F = m * v, P = 0.5 * m * v * v; clear(fig);
      var r = Math.min(48, 8 + Math.sqrt(m) * 5.4);
      L.add(fig, [s('circle', { cx: 80, cy: 55, r: r, fill: 'none', stroke: 'currentColor', 'stroke-width': 2 }), arrow(80 + r + 6, 55, 80 + r + 6 + v * 3.4, 55, BLU, 2 + Math.sqrt(m)), arrow(80 - r - 6, 55, 80 - r - 6 - Math.min(60, F / 12), 55, GRN, 4), L.txt(80, 59, '引擎', 'middle', 'sm')]);
      out.innerHTML = '每秒把 <b>' + m + ' 公斤</b>的空氣，加速到每秒 <b>' + v + ' 公尺</b>往後推。<br>推力 ＝ 每秒推的空氣 × 加速了多少 ＝ ' + m + ' × ' + v + ' ＝ <b>' + F + ' 牛頓</b>（大約舉得起 ' + Math.round(F / 9.8) + ' 公斤）。<br>每秒要花的能量 ＝ ' + m + ' × ' + v + ' × ' + v + ' ÷ 2 ＝ <b>' + Math.round(P) + ' 瓦</b>。<br>現在試試：把空氣<b>加倍</b>、速度<b>減半</b>。推力不變，但花的能量<b>只剩一半</b>。' + (v >= 60 ? '<span class="warn">用很快的速度推少量空氣，非常耗能。</span>' : v <= 15 ? '<span class="ok">推很多空氣、慢慢推，最省力。</span>這就是為什麼直升機要用那麼大的旋翼，新的客機引擎前面的風扇越做越大。' : '') + ' 現在每花 100 瓦，換到 <b>' + f1(F / P * 100) + ' 牛頓</b>的推力——這個數字越大越省電。';
    }
    var M = L.slider(root, '每秒推多少空氣', 1, 60, 1, 5, function (x) { return x + ' 公斤'; }, upd), V = L.slider(root, '把空氣加速到', 5, 100, 5, 40, function (x) { return '每秒 ' + x + ' 公尺'; }, upd);
    out = L.out(root); upd();
  });

  // ---- 第 8 章：四軸怎麼動 ----
  L.def('quad', function (root) {
    L.title(root, '四顆馬達各轉多快，無人機就怎麼動');
    var K = [['懸停', [50, 50, 50, 50], '四顆一樣快，總推力剛好等於重量；順時針和逆時針的兩組扭力互相抵消。<b>停在空中不動。</b>'], ['上升', [70, 70, 70, 70], '四顆一起加快，總推力大於重量。<b>往上爬。</b>一起放慢就下降。'], ['前進', [35, 35, 65, 65], '後面兩顆（3、4）快、前面兩顆（1、2）慢 → 機尾抬高、機身往前傾 → 推力斜向後下方 → <b>往前飛</b>。'], ['往右', [65, 35, 35, 65], '左邊兩顆（1、4）快、右邊兩顆（2、3）慢 → 機身往右傾 → <b>往右飛</b>。'], ['原地旋轉', [65, 35, 65, 35], ''], ['一顆壞了', [50, 50, 50, 0], '<span class="warn">四軸少一顆就完了：</span>那個角落沒有推力，機身立刻往那邊翻，而且扭力不平衡會讓它打轉。六軸、八軸的機型才有辦法在壞一顆時撐著降落。']], k = 0, fig, out;
    K[4][2] = '讓順時針轉的那一組（1、3）加快、逆時針的那一組（2、4）放慢。總推力不變，所以高度不變；但兩組的扭力不再抵消，<b>機身就往反方向原地旋轉</b>。四軸沒有方向舵，轉向靠的是這個。';
    function upd() {
      var q = K[k], m = q[1]; clear(fig);
      var cx = 150, cy = 100, P = [[-60, -60], [60, -60], [60, 60], [-60, 60]];
      L.add(fig, [s('line', { x1: cx - 60, y1: cy - 60, x2: cx + 60, y2: cy + 60, stroke: 'currentColor', 'stroke-width': 5 }), s('line', { x1: cx + 60, y1: cy - 60, x2: cx - 60, y2: cy + 60, stroke: 'currentColor', 'stroke-width': 5 }), s('rect', { x: cx - 16, y: cy - 16, width: 32, height: 32, rx: 6, fill: GRY }), L.txt(cx, cy - 78, '▲ 機頭', 'middle', 'sm')]);
      P.forEach(function (p, i) {
        var cw = i % 2 === 0, r = 12 + m[i] * 0.34;
        L.add(fig, [s('circle', { cx: cx + p[0], cy: cy + p[1], r: r, fill: m[i] ? (cw ? BLU : YEL) : 'none', 'fill-opacity': 0.25 + m[i] / 120, stroke: m[i] ? (cw ? BLU : YEL) : RED, 'stroke-width': 2.5, 'stroke-dasharray': m[i] ? null : '4 3' }), s('text', { x: cx + p[0], y: cy + p[1] + 5, 'text-anchor': 'middle', 'class': 'b', text: String(i + 1) })]);
        L.add(fig, [L.txt(320, 44 + i * 36, (i + 1) + ' 號（' + (cw ? '順' : '逆') + '）', 'start', 'sm'), s('rect', { x: 384, y: 32 + i * 36, width: 80, height: 14, fill: 'none', stroke: 'currentColor', 'stroke-opacity': 0.4 }), s('rect', { x: 384, y: 32 + i * 36, width: m[i] * 0.8, height: 14, fill: cw ? BLU : YEL }), L.txt(470, 44 + i * 36, '', 'start', 'sm')]);
      });
      out.innerHTML = '<b>' + q[0] + '</b>：' + q[2] + '<br>圓圈越大表示轉得越快。藍色是順時針轉的馬達，黃色是逆時針的。四軸無人機<b>沒有任何舵面</b>，所有的動作都靠改變四顆馬達的轉速做出來——這件事人手做不來，要靠飛控每秒調整幾百次（第 10 章）。';
    }
    L.pick(root, K.map(function (x) { return x[0]; }), 0, function (i) { k = i; upd(); });
    fig = root.appendChild(L.svg(480, 200)); out = L.out(root); upd();
  });

  // ---- 第 9 章：電池和續航 ----
  L.def('battery', function (root) {
    L.title(root, '多帶一點電池，就能飛比較久嗎？');
    var fig = root.appendChild(h('div')), out;
    function time(body, bat) { var kg = (body + bat) / 1000, P = 170 * Math.pow(kg, 1.5), E = bat / 1000 * 160 * 0.8; return [P, E, E / P * 60]; }
    function upd() {
      var body = A.get(), bat = B.get(), r = time(body, bat), pts = [], best = 0, bb = 0;
      for (var b = 50; b <= 3000; b += 50) { var t = time(body, b)[2]; pts.push([b, t]); if (t > best) { best = t; bb = b; } }
      var ymax = Math.ceil(best / 10) * 10 + 5;
      var ch = L.chart(480, 150, { xr: [0, 3000], yr: [0, ymax], xt: [[0, '0'], [1000, '1000'], [2000, '2000'], [3000, '3000 公克']], yt: [[0, '0'], [ymax - 5, (ymax - 5) + ' 分']], xl: '電池重量', yl: '懸停時間' });
      ch.line(pts, 'c1'); ch.dot(bat, r[2], 'd1'); clear(fig); fig.appendChild(ch.el);
      out.innerHTML = '機身（不含電池）<b>' + body + ' 公克</b>，電池 <b>' + bat + ' 公克</b>，總重 ' + (body + bat) + ' 公克。懸停大約要 <b>' + Math.round(r[0]) + ' 瓦</b>；電池可用的電能大約 ' + Math.round(r[1]) + ' 瓦時 → 可以飛大約 <b>' + f1(r[2]) + ' 分鐘</b>。<br>' + (bat > bb * 1.4 ? '<span class="warn">電池太重了：</span>多帶的電，都花在把電池自己抬在空中。' : bat < bb * 0.4 ? '電池還很小，多帶一點飛行時間會明顯增加。' : '<span class="ok">接近這個機身最長的飛行時間了。</span>') + ' 曲線一開始上升得很快，後來越來越平：電池加倍，時間<b>不會</b>加倍，因為整台機器也變重了，而重的東西懸停要花的力氣增加得比重量還快。這就是為什麼一般的空拍機都只能飛二、三十分鐘。（用的是簡化的估算式；實際還要看螺旋槳大小、風和飛行方式。）';
    }
    var A = L.slider(root, '機身重量（不含電池）', 100, 2000, 50, 500, function (v) { return v + ' 公克'; }, upd), B = L.slider(root, '電池重量', 50, 3000, 50, 250, function (v) { return v + ' 公克'; }, upd);
    out = L.out(root); upd();
  });

  // ---- 第 10 章：自動修正姿態 ----
  L.def('hold', function (root) {
    L.title(root, '一陣風把無人機吹歪了，飛控怎麼把它扶正？');
    var fig = root.appendChild(h('div')), out;
    function upd() {
      var kp = P.get(), kd = Dm.get(), a = 20, w = 0, dt = 0.01, pts = [], over = 0, settle = -1, t;
      for (var i = 0; i <= 300; i++) { t = i * dt; pts.push([t, a]); var acc = -kp * a - kd * w; w += acc * dt; a += w * dt; if (a < over) over = a; if (settle < 0 && i > 5 && Math.abs(a) < 1 && Math.abs(w) < 4) settle = t; }
      var ch = L.chart(480, 170, { xr: [0, 3], yr: [-22, 22], xt: [[0, '0'], [1, '1'], [2, '2'], [3, '3 秒']], yt: [[-20, '−20°'], [0, '水平'], [20, '20°']], yl: '機身傾斜的角度' });
      ch.line([[0, 0], [3, 0]], 'dash'); ch.line(pts, 'c1'); clear(fig); fig.appendChild(ch.el);
      var osc = over < -3;
      out.innerHTML = '一開始機身被吹歪 20°。飛控每秒幾百次地做同一件事：量現在歪幾度，照比例叫低的那一邊的馬達加快。<br>「歪多少就修多少」的力道 <b>' + kp + '</b>，「轉得越快就越踩煞車」的力道 <b>' + kd + '</b>：' + (kd === 0 ? '<span class="warn">完全沒有煞車，機身像鞦韆一樣來回晃個不停。</span>只看「歪多少」是不夠的——回到水平的那一刻它正轉得最快，一定會衝過頭。' : osc ? '<span class="warn">衝過頭 ' + Math.round(-over) + '° 又晃回來。</span>煞車不夠，或修正太猛。' : settle < 0 ? '<span class="warn">3 秒了還沒回到水平，太慢了。</span>修正的力道太小，或煞車踩太重。' : settle < 0.7 ? '<span class="ok">大約 ' + settle.toFixed(1) + ' 秒就穩穩回到水平，沒有衝過頭。</span>調得很好。' : '大約 ' + settle.toFixed(1) + ' 秒回到水平，穩但有點慢。') + ' 調這兩個數字叫做「調參數」，是做無人機的人花最多時間的地方。這套方法（加上第三項）叫 PID 控制，書架上的《會自己做決定的機器》第 8 章有完整的說明。';
    }
    var P = L.slider(root, '修正的力道', 10, 400, 10, 60, String, upd), Dm = L.slider(root, '煞車的力道', 0, 40, 1, 2, String, upd);
    out = L.out(root); upd();
  });

  // ---- 第 11 章：衛星定位 ----
  L.def('gps', function (root) {
    L.title(root, '要幾顆衛星，才知道自己在哪裡？');
    var S = [[90, 40], [400, 50], [250, 190]], T = [230, 110], n = 1, err = 0, fig, out;
    function upd() {
      clear(fig);
      fig.appendChild(s('rect', { x: 1, y: 1, width: 478, height: 218, fill: 'none', stroke: 'currentColor', 'stroke-opacity': 0.3 }));
      var COL = [BLU, GRN, ORG];
      for (var i = 0; i < n; i++) {
        var r = Math.hypot(T[0] - S[i][0], T[1] - S[i][1]) + (i === 0 ? err : 0);
        L.add(fig, [s('circle', { cx: S[i][0], cy: S[i][1], r: r, fill: 'none', stroke: COL[i], 'stroke-width': 2.5, 'stroke-dasharray': '6 4' }), s('rect', { x: S[i][0] - 12, y: S[i][1] - 8, width: 24, height: 16, rx: 3, fill: COL[i] }), s('text', { x: S[i][0], y: S[i][1] + 5, 'text-anchor': 'middle', 'class': 'sm b', fill: '#fff', text: String(i + 1) })]);
      }
      if (n === 3) fig.appendChild(s('circle', { cx: T[0], cy: T[1], r: err ? 4 + Math.abs(err) * 0.7 : 6, fill: RED, 'fill-opacity': err ? 0.35 : 1 }));
      out.innerHTML = ['<b>1 顆衛星</b>：它告訴你「你離我這麼遠」。符合的位置是<b>一整個圓</b>上的任何一點，你不知道自己在圓的哪裡。', '<b>2 顆衛星</b>：兩個圓相交在<b>兩個點</b>。範圍小多了，但還是有兩種可能。', '<b>3 顆衛星</b>：三個圓只交在<b>一個點</b>（紅點）。找到了。'][n - 1] + (n === 3 && err ? '<span class="warn">但是 1 號衛星量到的距離差了一點，三個圓不再交在同一點，只能說「大概在這一小塊範圍裡」</span>（淡紅色的區域）。' : '') + '<br>這是畫在平面上的簡化版。真實的世界是立體的，每顆衛星給的是一個<b>球面</b>，而且手機裡的時鐘不夠準，需要多一顆衛星來校正，所以實際上<b>至少要同時收到 4 顆</b>。衛星怎麼量距離？它不停地廣播「現在幾點」，你的接收器看訊號晚了多久才到，乘上光速就是距離。<b>時間差十億分之一秒，距離就差 30 公分</b>——這是定位會有幾公尺誤差的原因。';
    }
    L.pick(root, ['1 顆', '2 顆', '3 顆'], 0, function (i) { n = i + 1; upd(); });
    fig = root.appendChild(L.svg(480, 220)); fig.style.overflow = 'hidden';
    L.slider(root, '1 號衛星的距離量錯多少', -20, 20, 1, 0, function (v) { return v === 0 ? '沒有誤差' : (v > 0 ? '多 ' : '少 ') + Math.abs(v); }, function (v) { err = v; upd(); });
    out = L.out(root); upd();
  });

  // ---- 第 12 章：熱氣球 ----
  L.def('balloon', function (root) {
    L.title(root, '熱氣球要多大、多熱，才載得動？');
    var fig = root.appendChild(L.svg(480, 150)), out;
    function upd() {
      var V = Vs.get(), Tin = Ti.get(), Tout = To.get(), ro = 1.225 * 288 / (Tout + 273), ri = 1.225 * 288 / (Tin + 273), lift = V * (ro - ri), load = Ld.get(); clear(fig);
      var r = 18 + Math.pow(V, 1 / 3) * 2.6, up = lift >= load;
      L.add(fig, [s('circle', { cx: 120, cy: 70, r: r, fill: 'rgb(' + Math.round(180 + (Tin - 40) * 0.9) + ',' + Math.round(200 - (Tin - 40) * 1.2) + ',150)', stroke: '#333', 'stroke-width': 2 }), s('rect', { x: 110, y: 70 + r + 10, width: 20, height: 14, fill: YEL, stroke: '#333' }), arrow(120, 70 - r - 4, 120, 70 - r - 4 - (up ? 22 : 0), GRN, 4),
        s('rect', { x: 300, y: 130 - Math.min(110, lift / 12), width: 46, height: Math.min(110, lift / 12), fill: up ? GRN : RED }), s('rect', { x: 370, y: 130 - Math.min(110, load / 12), width: 46, height: Math.min(110, load / 12), fill: GRY }), L.txt(323, 146, '浮力', 'middle', 'sm b'), L.txt(393, 146, '要載的重量', 'middle', 'sm b')]);
      out.innerHTML = '外面的空氣 ' + Tout + '°C，每立方公尺重 <b>' + ro.toFixed(2) + ' 公斤</b>；氣球裡 ' + Tin + '°C 的熱空氣，每立方公尺只有 <b>' + ri.toFixed(2) + ' 公斤</b>。每一立方公尺可以多托起 ' + (ro - ri).toFixed(2) + ' 公斤。<br>氣球有 ' + V + ' 立方公尺 → 總共托得起 ' + V + ' × ' + (ro - ri).toFixed(2) + ' ＝ <b>' + Math.round(lift) + ' 公斤</b>。要載的（氣球布、籃子、瓦斯、人）是 ' + load + ' 公斤。' + (up ? '<span class="ok">飛得起來。</span>' : '<span class="warn">還不夠。</span>把空氣加熱一點、氣球做大一點，或者少載一點。') + ' 每立方公尺的熱空氣只能托起兩、三百公克，所以熱氣球必須<b>非常大</b>：載四個人的氣球大約 2500 立方公尺，差不多是一棟五層樓的公寓。' + (Tout >= 30 ? '天氣越熱，裡外的溫差越小，越難飛——所以熱氣球都挑清晨最涼的時候升空。' : '');
    }
    var Vs = L.slider(root, '氣球的體積', 100, 4000, 100, 2500, function (v) { return v + ' 立方公尺'; }, upd), Ti = L.slider(root, '氣球裡的溫度', 40, 120, 5, 100, function (v) { return v + '°C'; }, upd), To = L.slider(root, '外面的氣溫', 0, 35, 1, 20, function (v) { return v + '°C'; }, upd), Ld = L.slider(root, '要載的重量', 100, 1200, 50, 600, function (v) { return v + ' 公斤'; }, upd);
    out = L.out(root); upd();
  });
})();
