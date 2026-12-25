// 《醫生怎麼想》的互動元件。底層在 theme/lab-core.js。
(function () {
  var L = Lab, h = L.h, s = L.s;
  var RED = '#e5534b', GRN = '#3fa55b', BLU = '#2f81f7', YEL = '#e5a50a', GRY = '#8b949e', ORG = '#d9822b', PUR = '#8250df';
  function clear(e) { while (e.firstChild) e.removeChild(e.firstChild); }
  function f1(v) { var t = Math.abs(v) >= 100 ? String(Math.round(v)) : Math.abs(v) >= 10 ? v.toFixed(1) : v.toFixed(2); return t.indexOf('.') >= 0 ? t.replace(/\.?0+$/, '') : t; }
  function big(n) { return String(Math.round(n)).replace(/\B(?=(\d{3})+(?!\d))/g, ','); }
  function rng(seed) { var st = seed % 2147483647; if (st <= 0) st += 2147483646; return function () { st = st * 48271 % 2147483647; return (st - 1) / 2147483646; }; }
  function arrow(x1, y1, x2, y2, col, w) {
    var a = Math.atan2(y2 - y1, x2 - x1), hl = 10;
    if (Math.abs(x2 - x1) + Math.abs(y2 - y1) < 3) return s('g');
    return s('g', {}, s('line', { x1: x1, y1: y1, x2: x2, y2: y2, stroke: col, 'stroke-width': w || 4, 'stroke-linecap': 'round' }),
      s('polygon', { points: L.pts([[x2 + hl * Math.cos(a), y2 + hl * Math.sin(a)], [x2 + hl * 0.6 * Math.cos(a + 2.2), y2 + hl * 0.6 * Math.sin(a + 2.2)], [x2 + hl * 0.6 * Math.cos(a - 2.2), y2 + hl * 0.6 * Math.sin(a - 2.2)]]), fill: col }));
  }
  function bar(x, y, w, ht, v, col, label) {
    return [s('rect', { x: x, y: y, width: w, height: ht, rx: 4, fill: 'none', stroke: 'currentColor', 'stroke-opacity': 0.35 }), s('rect', { x: x, y: y, width: Math.max(0, Math.min(1, v)) * w, height: ht, rx: 4, fill: col }), L.txt(x - 8, y + ht - 3, label, 'end', 'sm b')];
  }

  // ---- 第 1 章：問問題，縮小範圍 ----
  L.def('diagnose', function (root) {
    L.title(root, '虛構的例子：小安說「肚子痛」。你要問什麼？');
    var C = ['吃太快、吃太多', '吃壞肚子（腸胃炎）', '便秘', '闌尾發炎', '緊張'];
    var Q = [
      ['痛在哪裡？', '「整個肚子都悶悶的，說不出是哪一點。」', [3], '闌尾發炎通常會慢慢集中到右下腹的一個點'],
      ['有沒有拉肚子或吐？', '「拉了三次，還吐了一次。」', [2], '便秘是大不出來，和拉肚子相反'],
      ['一起吃飯的人呢？', '「弟弟昨天和我吃同一個便當，他也在拉。」', [0, 4], '吃太多和緊張，不會兩個人同時發生'],
      ['最近有讓你擔心的事嗎？', '「沒有啊，現在放假。」', [4], '沒有壓力的來源'],
      ['前幾天大便正常嗎？', '「每天都有。」', [2], '之前排便正常']
    ];
    var asked = [], box = h('div'), out;
    function upd() {
      var dead = {}, why = {};
      asked.forEach(function (i) { Q[i][2].forEach(function (c) { if (!dead[c]) { dead[c] = 1; why[c] = Q[i][3]; } }); });
      clear(box);
      C.forEach(function (c, i) {
        box.appendChild(h('div', { style: 'display:flex;gap:8px;align-items:baseline;margin:3px 0;' + (dead[i] ? 'opacity:.45' : '') },
          h('span', { style: 'min-width:1.4em', text: dead[i] ? '✗' : '？' }), h('span', { style: dead[i] ? 'text-decoration:line-through' : 'font-weight:700', text: c }), h('span', { 'class': 'lab-note', style: 'margin:0', text: dead[i] ? why[i] : '' })));
      });
      var left = C.filter(function (c, i) { return !dead[i]; });
      var last = asked.length ? '你問：「' + Q[asked[asked.length - 1]][0] + '」小安說：' + Q[asked[asked.length - 1]][1] + '<br>' : '還沒有問任何問題，五種原因都有可能。按一個問題試試。<br>';
      out.innerHTML = last + '問了 <b>' + asked.length + '</b> 個問題，還剩 <b>' + left.length + '</b> 種可能' + (left.length === 1 ? '：<span class="ok">' + left[0] + '</span>。醫生接下來會檢查肚子、量體溫來確認，並且留意有沒有脫水。' : '。') +
        (asked.length >= 1 && asked.indexOf(2) < 0 && left.length > 1 ? ' 有一個問題一次可以排除兩種，找找看。' : '') + '<br><span class="lab-note">這是為了示範「怎麼推理」編出來的簡化例子，不能拿來判斷真的肚子痛。真的不舒服，要告訴大人、去看醫師。</span>';
    }
    Q.forEach(function (q, i) { L.button(root, q[0], function () { if (asked.indexOf(i) < 0) asked.push(i); upd(); }); });
    L.button(root, '重來', function () { asked = []; upd(); });
    root.appendChild(box);
    out = L.out(root); upd();
  });

  // ---- 第 2 章：體溫的恆定 ----
  L.def('homeo', function (root) {
    L.title(root, '外面變冷變熱，身體怎麼把體溫守在 37°C？');
    var act = 0, fig, out;
    function upd() {
      var T = E.get(), H = (T - 24) / 6 + [0, 1.6, 3.6][act], sweat = Math.max(0, Math.min(1, (H - 0.4) / 4.5)), skin = Math.max(0.08, Math.min(1, 0.4 + H / 5)), shiver = Math.max(0, Math.min(1, (-H - 0.6) / 3));
      var core = 37 + Math.max(-0.5, Math.min(0.9, H * 0.12 + (H > 5 ? (H - 5) * 0.25 : 0)));
      clear(fig);
      L.add(fig, [bar(150, 14, 300, 22, sweat, BLU, '流汗'), bar(150, 50, 300, 22, skin, RED, '皮膚的血流'), bar(150, 86, 300, 22, shiver, PUR, '發抖')]);
      out.innerHTML = '氣溫 <b>' + T + '°C</b>，' + ['坐著休息', '快走', '跑步'][act] + '。身體裡面的溫度大約 <b>' + core.toFixed(1) + '°C</b>。<br>' +
        (H > 0.4 ? '身體產生或吸收的熱太多了：皮膚的血管<b>擴張</b>（臉變紅），把熱帶到表面；' + (sweat > 0.05 ? '開始<b>流汗</b>，汗蒸發時把熱帶走。' : '') : H < -0.6 ? '熱散失得太快：皮膚的血管<b>收縮</b>（手腳變白變冷），把熱留在身體中心；' + (shiver > 0.05 ? '肌肉<b>發抖</b>，自己產生熱。' : '') : '<span class="ok">不冷不熱，幾乎不用調整。</span>') +
        (H > 5 ? '<br><span class="warn">已經接近身體調節的極限。</span>再熱下去、又沒有補充水分，體溫會開始上升——這就是中暑的危險。' : H < -3.2 ? '<br><span class="warn">已經接近極限。</span>再冷下去，體溫會開始下降。要加衣服、離開冷的地方。' : '') +
        '<br>外面從 0°C 變到 40°C，差了 40 度；身體裡面只變了不到 1 度。這種「偏了就往回修」的能力叫做<b>恆定</b>。（長條和數字是示意，不是精確的生理數據。）';
    }
    L.pick(root, ['坐著休息', '快走', '跑步'], 0, function (i) { act = i; upd(); });
    fig = root.appendChild(L.svg(480, 122));
    var E = L.slider(root, '外面的氣溫', 0, 40, 1, 24, function (v) { return v + '°C'; }, upd);
    out = L.out(root); upd();
  });

  // ---- 第 3 章：心臟每分鐘打出多少血 ----
  L.def('heart', function (root) {
    L.title(root, '心臟一分鐘打出多少血？');
    var fig = root.appendChild(L.svg(480, 96)), out;
    function upd() {
      var hr = A.get(), sv = B.get(), co = hr * sv / 1000, n = Math.round(co); clear(fig);
      for (var i = 0; i < Math.min(n, 30); i++) fig.appendChild(s('rect', { x: 8 + (i % 15) * 31, y: 8 + Math.floor(i / 15) * 44, width: 24, height: 36, rx: 5, fill: RED, 'fill-opacity': 0.8 }));
      out.innerHTML = '每分鐘跳 <b>' + hr + ' 下</b> × 每一下打出 <b>' + sv + ' 毫升</b> ＝ 每分鐘 <b>' + f1(co) + ' 公升</b>（一格是 1 公升）。<br>' +
        '大人全身的血大約 5 公升：照這個速度，全部的血繞一圈大約 <b>' + Math.round(5 / co * 60) + ' 秒</b>。' +
        (co < 3.5 ? ' 這比一般人休息時還少。' : co < 7 ? ' <span class="ok">這大約是大人休息時的情況。</span>' : co < 14 ? ' 這像是在快走或爬樓梯。' : ' 這像是在激烈運動：肌肉需要的氧是休息時的好幾倍。') +
        '<br>運動時，心臟主要靠<b>跳快一點</b>來多送血，每一下的量也會增加一些。常運動的人心臟比較有力、每一下打得多，所以休息時<b>跳得比較慢</b>就夠用了。<br>如果一直維持每分鐘 ' + hr + ' 下，一天要跳 <b>' + big(hr * 1440) + '</b> 下。';
    }
    var A = L.slider(root, '每分鐘心跳', 40, 190, 5, 70, function (v) { return v + ' 下'; }, upd), B = L.slider(root, '每一下打出的血', 40, 130, 5, 70, function (v) { return v + ' 毫升'; }, upd);
    out = L.out(root); upd();
  });

  // ---- 第 4 章：分成小泡，表面積變大 ----
  L.def('alveoli', function (root) {
    L.title(root, '同樣 3 公升的空氣，分成越多小泡，表面積怎麼變？');
    var fig = root.appendChild(L.svg(480, 170)), out;
    function upd() {
      var k = K.get(), n = Math.pow(8, k), r0 = Math.pow(3 * 3000 / (4 * Math.PI), 1 / 3), area = 4 * Math.PI * r0 * r0 * Math.pow(2, k) / 10000, d = 2 * r0 / Math.pow(2, k) * 10, m = Math.min(Math.pow(2, k), 32), cs = 150 / m; clear(fig);
      for (var i = 0; i < m; i++) for (var j = 0; j < m; j++) fig.appendChild(s('circle', { cx: 20 + cs * (i + 0.5), cy: 10 + cs * (j + 0.5), r: Math.max(cs / 2 - 0.6, 0.9), fill: '#ffd8d3', stroke: RED, 'stroke-width': m > 8 ? 0.6 : 1.6 }));
      var sq = Math.min(150, Math.sqrt(area) * 20);
      L.add(fig, [s('rect', { x: 250, y: 160 - sq, width: sq, height: sq, fill: BLU, 'fill-opacity': 0.5, stroke: BLU }), L.txt(250, 12, '表面積（示意）', 'start', 'sm b'), L.txt(250 + sq + 8, 156, f1(area) + ' 平方公尺', 'start', 'sm b')]);
      out.innerHTML = '分成 <b>' + big(n) + '</b> 個小泡，每個直徑大約 <b>' + (d >= 1 ? f1(d) + ' 毫米' : f1(d * 1000) + ' 微米') + '</b>。全部加起來的表面積是 <b>' + f1(area) + ' 平方公尺</b>' +
        (area < 0.15 ? '——大約一張 A4 紙再大一點。' : area < 1.2 ? '——大約一張小桌子的桌面。' : area < 8 ? '——大約一張雙人床。' : area < 30 ? '——大約一個房間的地板。' : '——接近一間教室的地板。') +
        '<br>規則：每一個泡切成 8 個小的（直徑變一半），總體積不變，總表面積變 <b>2 倍</b>。' + (k >= 9 ? '<span class="ok">真正的肺有幾億個肺泡，每個大約 0.2 毫米，總面積有好幾十平方公尺</span>——就是靠這個辦法，在胸腔那麼小的空間裡塞進這麼大的交換面積。' : '再往右拉。') + '<span class="lab-note">（左邊的圖是示意：只畫出其中一個切面' + (m < Math.pow(2, k) ? '，而且小泡太多，畫不出全部' : '') + '。）</span>';
    }
    var K = L.slider(root, '切幾次', 0, 9, 1, 0, function (v) { return v + ' 次'; }, upd);
    out = L.out(root); upd();
  });

  // ---- 第 5 章：一口飯的旅程 ----
  L.def('journey', function (root) {
    L.title(root, '吃下去之後幾小時，食物在哪裡？');
    var S = [['口和食道', 0, 0.05, '#fff8c5', '牙齒把食物磨碎，唾液開始把澱粉分解成糖。吞下去之後，食道的肌肉一節一節地擠，幾秒鐘就把它送到胃——就算倒立也吞得下去。'],
      ['胃', 0.05, 3, '#ffd8d3', '胃像一個會攪拌的袋子。胃酸很強，可以殺死大部分跟著食物進來的細菌，也讓分解蛋白質的酵素開始工作。食物被攪成濃稠的糊，一小口一小口地放進小腸。油多的一餐會待得比較久。'],
      ['小腸', 3, 8, '#dafbe1', '消化的主要地點。肝臟做的膽汁把油打散成小滴，胰臟的消化液把澱粉、蛋白質、脂肪切成夠小的分子。小腸內壁滿是細小的絨毛，養分從這裡進入血液。'],
      ['大腸', 8, 36, '#ecdcff', '養分幾乎都被吸收了。大腸把水分吸回去，住在這裡的大量細菌分解人自己消化不了的纖維。這一段最慢，而且每個人、每一天差很多。'],
      ['排出', 36, 48, '#f6f8fa', '剩下的東西（纖維、細菌、脫落的腸壁細胞、水）排出體外。從吃進去到排出，一般是一天到兩三天。']];
    var fig = root.appendChild(L.svg(480, 86)), out;
    function upd() {
      var t = T.get(), k = 0; clear(fig);
      S.forEach(function (st, i) { if (t >= st[1]) k = i; });
      S.forEach(function (st, i) {
        L.add(fig, [s('rect', { x: 6 + i * 94, y: 30, width: 90, height: 34, rx: 6, fill: st[3], stroke: i === k ? '#1f2328' : '#8b949e', 'stroke-width': i === k ? 3 : 1 }), s('text', { x: 51 + i * 94, y: 53, 'text-anchor': 'middle', 'class': 'sm b', fill: '#1f2328', text: st[0] })]);
      });
      var st = S[k], fr = Math.min(1, (t - st[1]) / (st[2] - st[1])), x = 10 + k * 94 + fr * 82;
      L.add(fig, [s('polygon', { points: L.pts([[x - 9, 8], [x + 9, 8], [x, 26]]), fill: RED }), L.txt(240, 82, '0 小時 ─────────────→ 48 小時（每一格的寬度不代表時間）', 'middle', 'sm')]);
      out.innerHTML = '吃下去 <b>' + (t < 1 ? Math.round(t * 60) + ' 分鐘' : t + ' 小時') + '</b>：大部分在<b>' + st[0] + '</b>。<br>' + st[4] + '<br><span class="lab-note">時間是常見的範圍，食物的種類、份量和個人差異都會讓它變很多。</span>';
    }
    var T = L.slider(root, '吃下去之後', 0, 48, 0.5, 0, function (v) { return v < 1 ? Math.round(v * 60) + ' 分鐘' : v + ' 小時'; }, upd);
    out = L.out(root); upd();
  });

  // ---- 第 6 章：反應時間 ----
  L.def('react', function (root) {
    L.title(root, '量你的反應時間');
    var state = 0, t0 = 0, timer = null, rec = [], pad, out;
    function show(col, txt) { pad.style.background = col; pad.textContent = txt; }
    function res() {
      var n = rec.length, avg = n ? rec.reduce(function (a, b) { return a + b; }, 0) / n : 0, best = n ? Math.min.apply(null, rec) : 0;
      out.innerHTML = (n ? '最近一次 <b>' + Math.round(rec[n - 1]) + ' 毫秒</b>（' + (rec[n - 1] / 1000).toFixed(2) + ' 秒）。做了 ' + n + ' 次，平均 <b>' + Math.round(avg) + ' 毫秒</b>，最快 ' + Math.round(best) + ' 毫秒。<br>在這 ' + (avg / 1000).toFixed(2) + ' 秒裡，一把從手中落下的尺會掉大約 <b>' + Math.round(490 * avg * avg / 1e6) + ' 公分</b>。<br>' : '按「開始」，等方塊<b>變綠</b>的那一瞬間盡快按它。做 5 次以上看平均。<br>') +
        '多數人看到東西再按的反應時間在 200 到 300 毫秒之間。這段時間花在：眼睛把光變成訊號 → 傳到腦 → 腦認出「變綠了」並決定要按 → 訊號沿著脊髓和手臂的神經傳到手指 → 肌肉收縮。其中最花時間的是腦的處理，不是訊號在神經裡跑的那一段。<span class="lab-note">（觸控螢幕和瀏覽器本身也有幾十毫秒的延遲，所以這裡量到的會比真正的值大一點。）</span>';
    }
    function press() {
      if (state === 0) return;
      if (state === 1) { clearTimeout(timer); state = 0; show('#f6c6c2', '太早了！還沒變綠。再按「開始」'); return; }
      var dt = performance.now() - t0; state = 0;
      if (dt > 0 && dt < 3000) rec.push(dt);
      show('#ddf4ff', Math.round(dt) + ' 毫秒。再按「開始」'); res();
    }
    L.button(root, '開始', function () {
      clearTimeout(timer); state = 1; show('#e8e8e8', '等一下……變綠就按這裡');
      timer = setTimeout(function () { state = 2; t0 = performance.now(); show('#7ee787', '按！'); }, 1200 + Math.random() * 2600);
    });
    L.button(root, '清除紀錄', function () { rec = []; res(); });
    pad = root.appendChild(h('div', { role: 'button', tabindex: 0, style: 'margin:8px 0;padding:34px 10px;border-radius:12px;text-align:center;font-weight:700;color:#1f2328;background:#e8e8e8;cursor:pointer;user-select:none;-webkit-user-select:none', text: '先按「開始」' }));
    pad.addEventListener('pointerdown', function (e) { e.preventDefault(); press(); });
    pad.addEventListener('keydown', function (e) { if (e.key === ' ' || e.key === 'Enter') { e.preventDefault(); press(); } });
    out = L.out(root); res();
  });

  // ---- 第 7 章：前臂的槓桿 ----
  L.def('lever', function (root) {
    L.title(root, '手上拿著東西，二頭肌要出多少力？');
    var fig = root.appendChild(L.svg(480, 200)), out;
    function upd() {
      var W = A.get(), d = B.get(), F = W * 35 / d, ex = 110, ey = 150, sc = 9.6, ix = ex + d * sc, hx = ex + 35 * sc; clear(fig);
      L.add(fig, [s('line', { x1: ex, y1: 16, x2: ex, y2: ey, stroke: GRY, 'stroke-width': 14, 'stroke-linecap': 'round' }), s('line', { x1: ex, y1: ey, x2: hx, y2: ey, stroke: GRY, 'stroke-width': 12, 'stroke-linecap': 'round' }),
        s('path', { d: 'M' + ex + ' 26Q' + (ex + 34 + d * 3) + ' 80 ' + ix + ' ' + (ey - 6), fill: 'none', stroke: RED, 'stroke-width': 10, 'stroke-linecap': 'round' }),
        s('polygon', { points: L.pts([[ex - 11, ey + 20], [ex, ey + 4], [ex + 11, ey + 20]]), fill: '#fff8c5', stroke: '#333', 'stroke-width': 2 }),
        arrow(ix, ey - 12, ix, ey - 12 - Math.min(110, F * 0.5), RED, 4), arrow(hx, ey + 8, hx, ey + 8 + Math.min(34, 6 + W * 1.6), BLU, 4),
        L.txt(ix + 12, ey - 40, '肌肉 ' + Math.round(F) + ' 公斤重', 'start', 'sm b'), L.txt(hx - 8, ey + 40, '重物 ' + W + ' 公斤', 'end', 'sm b'), L.txt(ex, ey + 38, '手肘', 'middle', 'sm')]);
      out.innerHTML = '手掌離手肘 35 公分，肌肉接在離手肘 <b>' + d + ' 公分</b>的地方。槓桿的規則：力 × 到支點的距離，兩邊要相等。<br>肌肉的力 × ' + d + ' ＝ ' + W + ' × 35 → 肌肉要出 <b>' + Math.round(F) + ' 公斤重</b>的力，是重物的 <b>' + f1(35 / d) + ' 倍</b>。<br>' +
        '看起來很吃虧，但換到的是<b>速度和範圍</b>：肌肉只要縮短 1 公分，手掌就移動 ' + f1(35 / d) + ' 公分。肌肉一次能縮短的長度有限，接得近，手才能動得又快又遠。把接點往外移，省力了，但手會變得又慢、活動範圍又小。（沒有算前臂自己的重量。）';
    }
    var A = L.slider(root, '手上的重物', 1, 20, 1, 5, function (v) { return v + ' 公斤'; }, upd), B = L.slider(root, '肌肉接點離手肘', 2, 10, 0.5, 4, function (v) { return v + ' 公分'; }, upd);
    out = L.out(root); upd();
  });

  // ---- 第 8 章：第一次和第二次感染 ----
  L.def('immune', function (root) {
    L.title(root, '同一種病菌，第一次遇到和第二次遇到有什麼不同？');
    var mode = 0, fig = root.appendChild(h('div')), out;
    function upd() {
      var P = 1, A = mode ? 1 : 0, pp = [], pa = [], peak = 0, sick = 0, dt = 0.05, start = mode ? 0.5 : 4, rate = mode ? 2.5 : 1.2;
      for (var i = 0; i <= 420; i++) {
        var t = i * dt; if (i % 4 === 0) { pp.push([t, P]); pa.push([t, A * 10]); }
        if (P > peak) peak = P; if (P > 25) sick += dt;
        var g = 1.1 * P * (1 - P / 100) - 0.12 * P - 0.25 * A * P;
        P = Math.max(0, P + g * dt); if (P < 0.05) P = 0;
        if (t > start && P > 0) A = Math.min(10, A + rate * dt); else if (P === 0) A = Math.max(3, A - 0.25 * dt);
      }
      var ch = L.chart(480, 190, { xr: [0, 21], yr: [0, 105], xt: [[0, '0'], [7, '7'], [14, '14'], [21, '21 天']], yt: [[25, '不舒服'], [100, '']], yl: '紅：病菌的數量　藍：抗體' });
      ch.line([[0, 25], [21, 25]], 'dash'); ch.line(pp, 'c2'); ch.line(pa, 'c1'); clear(fig); fig.appendChild(ch.el);
      out.innerHTML = [
        '<b>第一次遇到</b>：身體不認得它。前幾天只靠「先擋再說」的防線，病菌越來越多；大約第 4、5 天之後，專門對付它的抗體才開始大量出現，然後才把病菌清掉。病好了之後，抗體會慢慢減少，但記憶細胞留了下來。',
        '<b>第二次遇到同一種</b>：上次留下的記憶細胞認得它，一兩天內抗體就大量出現，病菌還沒多起來就被清掉了。',
        '<b>打過疫苗</b>：疫苗讓身體先「看過」這種病菌的特徵，卻不用真的生一場病。之後真的遇到時，反應就和第二次遇到一樣快。'][mode] +
        '<br>這一次病菌最多的時候是 <b>' + Math.round(peak) + '</b>（最高 100），超過「不舒服」那條線的時間大約 <b>' + (sick < 0.3 ? '0' : f1(sick)) + ' 天</b>。' + (mode ? '<span class="ok">可能根本沒感覺，或只有輕微的症狀。</span>' : '') +
        '<br><span class="lab-note">這是示意用的簡化模型，數字沒有單位，不同的病差很多。</span>';
    }
    L.pick(root, ['第一次遇到', '第二次遇到', '打過疫苗'], 0, function (i) { mode = i; upd(); });
    root.appendChild(fig);
    out = L.out(root); upd();
  });

  // ---- 第 9 章：群體免疫 ----
  L.def('herd', function (root) {
    L.title(root, '多少人有免疫力，疾病就傳不開？');
    var seed = 5, fig = root.appendChild(L.svg(480, 250)), out;
    function upd() {
      var R = A.get(), v = B.get() / 100, N = 400, r = rng(seed * 7919 + 13), st = [], order = [], i, q = [], inf = 0;
      for (i = 0; i < N; i++) order.push(i);
      for (i = N - 1; i > 0; i--) { var j = Math.floor(r() * (i + 1)), tmp = order[i]; order[i] = order[j]; order[j] = tmp; }
      for (i = 0; i < N; i++) st[order[i]] = i < Math.round(N * v) ? 1 : 0;      // 1 有免疫力、0 沒有、2 被傳染
      for (i = 0; i < N && q.length < 2; i++) if (st[order[N - 1 - i]] === 0) { st[order[N - 1 - i]] = 2; q.push(order[N - 1 - i]); inf++; }
      while (q.length) {
        q.shift(); var k = Math.floor(R) + (r() < R - Math.floor(R) ? 1 : 0);
        for (i = 0; i < k; i++) { var c = Math.floor(r() * N); if (st[c] === 0) { st[c] = 2; q.push(c); inf++; } }
      }
      clear(fig);
      for (i = 0; i < N; i++) fig.appendChild(s('circle', { cx: 12 + (i % 25) * 19, cy: 12 + Math.floor(i / 25) * 15, r: 5.6, fill: st[i] === 1 ? GRN : st[i] === 2 ? RED : '#c9d1d9' }));
      var sus = N - Math.round(N * v), th = 1 - 1 / R;
      out.innerHTML = '400 個人，<span style="color:' + GRN + ';font-weight:700">綠色 ' + Math.round(N * v) + ' 人</span>有免疫力，一開始有 2 個人被傳染。一個病人平均會接觸到 <b>' + R + '</b> 個可能被他傳染的人。<br>' +
        '結果：沒有免疫力的 ' + sus + ' 人當中，<span style="color:' + RED + ';font-weight:700">' + inf + ' 人</span>被傳染（' + (sus ? Math.round(inf / sus * 100) : 0) + '%），' + (sus - inf) + ' 人（灰色）躲過了。' +
        (inf <= 8 ? '<span class="ok">疾病傳不開。</span>病人接觸到的大多是有免疫力的人，傳染鏈很快就斷了——沒打疫苗的人也被保護到了。' : inf / Math.max(1, sus) > 0.6 ? '<span class="warn">大流行。</span>' : '傳開了一部分。') +
        '<br>算一算：要讓每個病人平均傳給不到 1 個人，有免疫力的比例要超過 1 − 1 ÷ ' + R + ' ＝ <b>' + Math.round(th * 100) + '%</b>。現在是 ' + Math.round(v * 100) + '%，' + (v >= th ? '已經超過。' : '還不夠。') + ' 傳染力越強的病，需要的比例越高。按「再模擬一次」看看：同樣的設定，每次的結果會不一樣，因為誰碰到誰有運氣的成分。';
    }
    var A = L.slider(root, '一個病人平均傳給幾個人', 1.5, 15, 0.5, 4, String, upd), B = L.slider(root, '有免疫力的比例', 0, 95, 5, 30, function (x) { return x + '%'; }, upd);
    L.button(root, '再模擬一次', function () { seed++; upd(); });
    out = L.out(root); upd();
  });

  // ---- 第 10 章：檢查出陽性，真的有病嗎 ----
  L.def('screen', function (root) {
    L.title(root, '檢查結果是陽性，真的有病的機會有多大？');
    var fig = root.appendChild(L.svg(480, 172)), out;
    function upd() {
      var prev = A.get(), se = B.get() / 100, sp = C.get() / 100, ill = prev, well = 1000 - prev, tp = Math.round(ill * se), fn = ill - tp, tn = Math.round(well * sp), fp = well - tn, i; clear(fig);
      var cells = []; for (i = 0; i < tp; i++) cells.push(RED); for (i = 0; i < fn; i++) cells.push('#6e7781'); for (i = 0; i < fp; i++) cells.push(ORG); for (i = 0; i < tn; i++) cells.push('#d8dee4');
      for (i = 0; i < 1000; i++) fig.appendChild(s('rect', { x: 5 + (i % 50) * 9.4, y: 4 + Math.floor(i / 50) * 8.2, width: 7.8, height: 6.6, fill: cells[i] }));
      var pos = tp + fp, ppv = pos ? tp / pos : 0;
      out.innerHTML = '1000 個人來做檢查（一格一個人）：其中 <b>' + ill + '</b> 人真的有病。<br><span style="color:' + RED + ';font-weight:700">■ 有病、驗出陽性 ' + tp + ' 人</span><br><span style="color:#6e7781;font-weight:700">■ 有病、卻驗陰性 ' + fn + ' 人</span><br><span style="color:' + ORG + ';font-weight:700">■ 沒病、卻驗出陽性 ' + fp + ' 人</span><br><span style="opacity:.7">■ 沒病、驗陰性 ' + tn + ' 人</span><br>' +
        '驗出陽性的一共 ' + tp + ' ＋ ' + fp + ' ＝ ' + pos + ' 人，裡面真的有病的是 ' + tp + ' 人：<b>' + (pos ? Math.round(ppv * 100) : 0) + '%</b>。' +
        (ppv < 0.3 && pos ? '<span class="warn">陽性的人大部分其實沒有病。</span>不是檢查很爛，是因為沒病的人太多了，就算只誤報其中一小部分，人數也比真正的病人多。所以篩檢出陽性之後，通常要再做一次更準的檢查來確認。' : ppv > 0.8 ? '<span class="ok">這時候陽性就相當可信。</span>' : '') +
        '<br>試試看：把「真的有病的人」從 10 拉到 300（例如只檢查已經有明顯症狀的人），同一種檢查的陽性就變得可信多了。<b>同一個檢查結果代表什麼，要看是誰來做檢查。</b>';
    }
    var A = L.slider(root, '1000 人裡真的有病的', 1, 300, 1, 10, function (v) { return v + ' 人'; }, upd), B = L.slider(root, '有病的人被驗出來的比例', 50, 100, 1, 90, function (v) { return v + '%'; }, upd), C = L.slider(root, '沒病的人驗出陰性的比例', 50, 100, 1, 90, function (v) { return v + '%'; }, upd);
    out = L.out(root); upd();
  });

  // ---- 第 11 章：臨床試驗 ----
  L.def('trial', function (root) {
    L.title(root, '做一次試驗：新藥真的有效，還是運氣？');
    var NS = [10, 30, 100, 300, 1000], ni = 0, seed = 3, hist = [], fig = root.appendChild(L.svg(480, 190)), out;
    function run(push) {
      var n = NS[ni], pd = D.get() / 100, r = rng(seed * 104729 + n * 31 + Math.round(pd * 100)), a = 0, b = 0, i;
      for (i = 0; i < n; i++) { if (r() < 0.4) a++; if (r() < pd) b++; }
      var da = a / n * 100, db = b / n * 100, diff = db - da;
      if (push) { hist.push(diff); if (hist.length > 40) hist.shift(); }
      clear(fig);
      L.add(fig, [s('rect', { x: 150, y: 8, width: da * 3, height: 26, rx: 4, fill: GRY }), s('rect', { x: 150, y: 44, width: db * 3, height: 26, rx: 4, fill: BLU }), L.txt(142, 27, '安慰劑組', 'end', 'sm b'), L.txt(142, 63, '新藥組', 'end', 'sm b'),
        L.txt(156 + da * 3, 27, Math.round(da) + '%', 'start', 'sm b'), L.txt(156 + db * 3, 63, Math.round(db) + '%', 'start', 'sm b'),
        s('line', { x1: 20, y1: 150, x2: 460, y2: 150, stroke: 'currentColor', 'stroke-opacity': 0.5 }), s('line', { x1: 240, y1: 104, x2: 240, y2: 156, stroke: 'currentColor', 'stroke-opacity': 0.5, 'stroke-dasharray': '4 4' }),
        L.txt(240, 174, '0', 'middle', 'sm'), L.txt(20, 174, '安慰劑比較好 ←', 'start', 'sm'), L.txt(460, 174, '→ 新藥比較好', 'end', 'sm'), L.txt(240, 98, '每一次試驗的結果（兩組相差幾個百分點）', 'middle', 'sm b')]);
      hist.forEach(function (dv, i) { fig.appendChild(s('circle', { cx: 240 + Math.max(-218, Math.min(218, dv * 4.4)), cy: 140 - (i % 5) * 7, r: 5, fill: i === hist.length - 1 ? RED : BLU, 'fill-opacity': i === hist.length - 1 ? 1 : 0.45 })); });
      var truth = pd * 100 - 40, wrong = hist.filter(function (x) { return truth > 0 ? x <= 0 : x >= 10; }).length;
      out.innerHTML = '每組 <b>' + n + '</b> 人。安慰劑組有 ' + a + ' 人好轉（' + Math.round(da) + '%），新藥組有 ' + b + ' 人好轉（' + Math.round(db) + '%），相差 <b>' + (diff >= 0 ? '+' : '−') + Math.abs(Math.round(diff)) + '</b> 個百分點（紅點）。<br>' +
        '這裡的「真相」是你設定的：不吃藥也有 40% 的人會自己好；新藥真正的好轉率是 ' + Math.round(pd * 100) + '%' + (truth === 0 ? '——<b>其實完全沒有效</b>。' : '，真正的差距是 ' + Math.round(truth) + ' 個百分點。') +
        ' 已經做了 ' + hist.length + ' 次' + (hist.length >= 5 ? '，其中 <b>' + wrong + '</b> 次的結果會讓人' + (truth > 0 ? '以為藥沒效' : '誤以為藥有明顯的效果（差 10 個百分點以上）') + '。' : '。多按幾次「再做一次」。') +
        '<br>' + (n <= 30 ? '<span class="warn">人數少的時候，結果跳來跳去</span>，一次試驗說明不了什麼。把人數加大看看。' : n >= 300 ? '<span class="ok">人數多的時候，每次的結果都很接近真相。</span>' : '人數越多，點就越集中。');
    }
    L.pick(root, ['每組 10 人', '30 人', '100 人', '300 人', '1000 人'], 0, function (i) { ni = i; hist = []; run(true); });
    var D = L.slider(root, '新藥真正的好轉率', 40, 80, 5, 40, function (v) { return v + '%' + (v === 40 ? '（沒效）' : ''); }, function () { hist = []; run(true); });
    L.button(root, '再做一次', function () { seed++; run(true); });
    L.button(root, '連做 10 次', function () { for (var i = 0; i < 10; i++) { seed++; run(true); } });
    out = L.out(root); run(true);
  });

  // ---- 第 12 章：流行曲線 ----
  L.def('epi', function (root) {
    L.title(root, '傳染病怎麼擴散？減少接觸有什麼用？');
    var fig = root.appendChild(h('div')), out;
    function sim(R) {
      var N = 10000, S = N - 5, I = 5, pts = [], peak = 0, pd = 0, g = 0.2, b = R * g;
      for (var d = 0; d <= 240; d++) { pts.push([d, I]); if (I > peak) { peak = I; pd = d; } var ni = Math.min(S, b * S * I / N); S -= ni; I += ni - g * I; }
      return { pts: pts, peak: peak, day: pd, total: N - S };
    }
    function upd() {
      var R = A.get(), c = B.get() / 100, base = sim(R), now = sim(R * (1 - c)), cap = 800;
      var ym = Math.max(3200, Math.ceil(base.peak / 1600) * 1600), q = ym / 4;
      var ch = L.chart(480, 200, { xr: [0, 240], yr: [0, ym], xt: [[0, '0'], [60, '60'], [120, '120'], [180, '180'], [240, '240 天']], yt: [[q, String(q)], [2 * q, String(2 * q)], [3 * q, String(3 * q)], [ym, String(ym)]], yl: '同時生病的人數（一萬人的城鎮）', ml: 52 });
      ch.line([[0, cap], [240, cap]], 'dash'); ch.text(236, cap + ym * 0.03, '醫院照顧得來的人數', 'end', 'sm');
      if (c > 0) ch.line(base.pts, 'c2 dash'); ch.line(now.pts, c > 0 ? 'c1' : 'c2'); clear(fig); fig.appendChild(ch.el);
      var Re = R * (1 - c);
      out.innerHTML = '一個病人平均傳給 <b>' + R + '</b> 個人；大家減少了 <b>' + Math.round(c * 100) + '%</b> 的接觸，實際上平均傳給 <b>' + f1(Re) + '</b> 個人。<br>' +
        (Re <= 1 ? '<span class="ok">平均傳不到 1 個人，疾病自己消退，流行不起來。</span>' : '高峰在第 <b>' + now.day + '</b> 天，同時有 <b>' + big(now.peak) + '</b> 人生病' + (now.peak > cap ? '，<span class="warn">超過醫院的能力 ' + f1(now.peak / cap) + ' 倍</span>' : '，<span class="ok">在醫院的能力以內</span>') + '；整場流行一共有 <b>' + Math.round(now.total / 100) + '%</b> 的人被傳染。') +
        (c > 0 && Re > 1 ? '<br>和什麼都不做（紅色虛線：高峰 ' + big(base.peak) + ' 人、第 ' + base.day + ' 天）相比，高峰<b>比較低、比較晚</b>。晚，就多了時間準備病床、藥和疫苗；低，醫院才不會同時被塞滿。' : c === 0 ? '<br>把「減少接觸」往右拉，看曲線怎麼變。' : '') +
        '<br><span class="lab-note">簡化的模型：假設每個人生病 5 天、好了之後不會再得、城鎮裡每個人碰到彼此的機會一樣。</span>';
    }
    var A = L.slider(root, '一個病人平均傳給幾個人', 1.2, 6, 0.1, 2.5, String, upd), B = L.slider(root, '洗手、口罩、生病在家：接觸減少', 0, 70, 5, 0, function (v) { return v + '%'; }, upd);
    out = L.out(root); upd();
  });
})();
