// 《動手玩物理》的互動元件。底層在 theme/lab-core.js。
(function () {
  var L = Lab, h = L.h, s = L.s, num = L.num;
  var RED = '#e5534b', GRN = '#3fa55b', BLU = '#2f81f7', YEL = '#e5a50a', ORG = '#d98a2b';
  function clear(e) { while (e.firstChild) e.removeChild(e.firstChild); }
  function arrow(x1, y1, x2, y2, col, w) {
    var a = Math.atan2(y2 - y1, x2 - x1), hx = x2 - 12 * Math.cos(a), hy = y2 - 12 * Math.sin(a);
    return s('g', {}, s('line', { x1: x1, y1: y1, x2: hx, y2: hy, stroke: col, 'stroke-width': w || 4, 'stroke-linecap': 'round' }),
      s('polygon', { points: L.pts([[x2, y2], [hx - 6 * Math.sin(a), hy + 6 * Math.cos(a)], [hx + 6 * Math.sin(a), hy - 6 * Math.cos(a)]]), fill: col }));
  }
  function bar(y, label, val, max, col, note) {
    return [L.txt(8, y + 15, label, 'start', 'sm'), s('rect', { x: 130, y: y, width: 250, height: 20, rx: 4, 'class': 'w' }), s('rect', { x: 130, y: y, width: 250 * Math.max(0, Math.min(1, val / max)), height: 20, rx: 4, fill: col }), L.txt(388, y + 15, note, 'start', 'sm b')];
  }

  // ---- 第 1 章：隨機誤差和系統誤差 ----
  L.def('error', function (root) {
    L.title(root, '多量幾次，平均會不會靠近真實值');
    var fig = root.appendChild(L.svg(480, 120)), data = [], sys = 0, out, TRUE = 20;
    function gauss() { return (Math.random() + Math.random() + Math.random() + Math.random() - 2) * 0.35; }
    function X(v) { return 240 + (v - TRUE) * 130; }
    function draw() {
      clear(fig);
      L.add(fig, [L.wire([[20, 70], [460, 70]]), L.wire([[X(TRUE), 20], [X(TRUE), 100]], 'c3 dash'), L.txt(X(TRUE), 116, '真實值 20.0 cm', 'middle', 'sm t3')]);
      [-1.5, -1, -0.5, 0.5, 1, 1.5].forEach(function (d) { fig.appendChild(L.wire([[X(TRUE + d), 64], [X(TRUE + d), 76]], 'ax')); });
      data.forEach(function (v) { fig.appendChild(s('circle', { cx: X(v), cy: 70, r: 6, fill: sys ? RED : BLU, opacity: .55 })); });
      if (!data.length) { out.textContent = '還沒量。按「量一次」，每按一次就多一個點。'; return; }
      var m = data.reduce(function (a, b) { return a + b; }, 0) / data.length;
      L.add(fig, [L.wire([[X(m), 40], [X(m), 70]], 'w hot'), L.txt(X(m), 34, '平均', 'middle', 'sm t2')]);
      out.innerHTML = '量了 <b>' + data.length + '</b> 次，平均 <b>' + m.toFixed(2) + ' cm</b>，和真實值差 ' + Math.abs(m - TRUE).toFixed(2) + ' cm。' +
        (sys ? '<span class="warn">每一次都偏大大約 0.8 cm。</span>量再多次，平均還是偏的；只有找到原因（這裡是尺的零點磨掉了）才救得回來。' : data.length < 5 ? '次數還少，平均可能剛好偏一邊。多按幾次看看。' : '<span class="ok">量越多次，偏大的和偏小的互相抵消，</span>平均越靠近真實值。');
    }
    L.pick(root, ['只有隨機誤差', '尺的零點磨掉了（系統誤差）'], 0, function (i) { sys = i; data = []; draw(); });
    L.button(root, '量一次', function () { data.push(TRUE + gauss() + (sys ? 0.8 : 0)); draw(); });
    L.button(root, '量十次', function () { for (var i = 0; i < 10; i++) data.push(TRUE + gauss() + (sys ? 0.8 : 0)); draw(); });
    L.button(root, '重來', function () { data = []; draw(); });
    out = L.out(root); draw();
  });

  // ---- 第 2 章：d-t 圖和 v-t 圖 ----
  L.def('motion', function (root) {
    L.title(root, '改起跑速度和加速度，看兩張圖怎麼變');
    var c1 = L.chart(480, 190, { xr: [0, 4], yr: [0, 40], xt: [[0, '0'], [1, '1'], [2, '2'], [3, '3'], [4, '4 s']], yt: [[0, '0'], [10, '10'], [20, '20'], [30, '30'], [40, '40 m']], yl: '位置 d' });
    var c2 = L.chart(480, 170, { xr: [0, 4], yr: [0, 16], xt: [[0, '0'], [1, '1'], [2, '2'], [3, '3'], [4, '4 s']], yt: [[0, '0'], [4, '4'], [8, '8'], [12, '12'], [16, '16 m/s']], yl: '速度 v' }), out;
    root.appendChild(c1.el); root.appendChild(c2.el);
    function upd() {
      var v0 = a.get(), ac = b.get();
      c1.clear(); c2.clear();
      c1.fn(function (t) { return v0 * t + 0.5 * ac * t * t; }, 'c1'); c2.fn(function (t) { return v0 + ac * t; }, 'c2');
      for (var t = 0; t <= 4; t++) { c1.dot(t, Math.min(40, v0 * t + 0.5 * ac * t * t), 'd1'); c2.dot(t, Math.min(16, v0 + ac * t), 'd2'); }
      var d4 = v0 * 4 + 8 * ac;
      out.innerHTML = '4 秒後：位置 ＝ ' + v0 + ' × 4 ＋ ½ × ' + ac + ' × 4² ＝ <b>' + num(d4, 3) + ' m</b>，速度 ＝ ' + v0 + ' ＋ ' + ac + ' × 4 ＝ <b>' + num(v0 + 4 * ac, 3) + ' m/s</b>。' +
        (ac === 0 ? (v0 === 0 ? '速度是 0，停在原地，兩張圖都是貼著橫軸的直線。' : '加速度是 0：等速運動。d-t 圖是斜直線，v-t 圖是水平線。') : '有加速度：v-t 圖是斜直線，d-t 圖越來越陡，因為每一秒走得比上一秒遠。');
    }
    var a = L.slider(root, '起跑速度', 0, 5, 0.5, 0, function (x) { return x + ' m/s'; }, upd);
    var b = L.slider(root, '加速度', 0, 3, 0.5, 2, function (x) { return x + ' m/s²'; }, upd);
    out = L.out(root); upd();
  });

  // ---- 第 3 章：F = ma ----
  L.def('fma', function (root) {
    L.title(root, '同樣的力，推輕的和推重的差多少');
    var fig = root.appendChild(L.svg(480, 150)), out;
    function upd() {
      clear(fig);
      var F = f.get(), m = k.get(), a = F / m, w = 40 + m * 9;
      L.add(fig, [L.wire([[20, 120], [460, 120]]), s('rect', { x: 200, y: 120 - w * 0.6, width: w, height: w * 0.6, rx: 6, fill: '#e8d3a2', stroke: 'currentColor', 'stroke-width': 2 }), L.txt(200 + w / 2, 120 - w * 0.3 + 6, m + ' kg', 'middle', 'b'),
        F > 0 ? arrow(200 - F * 8 - 14, 120 - w * 0.3, 196, 120 - w * 0.3, RED, 5) : null, L.txt(110, 120 - w * 0.3 - 12, '推力 ' + F + ' N', 'middle', 't2'),
        a > 0 ? arrow(200 + w + 8, 30, 200 + w + 8 + Math.min(150, a * 14) + 14, 30, GRN, 4) : null, L.txt(200 + w + 12, 20, '加速度', 'start', 'sm t3')]);
      out.innerHTML = 'a ＝ F ÷ m ＝ ' + F + ' ÷ ' + m + ' ＝ <b>' + num(a, 3) + ' m/s²</b>，也就是每過一秒，速度多 ' + num(a, 3) + ' m/s。' + (F === 0 ? '沒有合力，原本靜止的就繼續靜止（牛頓第一定律）。' : '力加倍，加速度加倍；質量加倍，加速度剩一半。');
    }
    var f = L.slider(root, '推力 F', 0, 20, 1, 10, function (x) { return x + ' N'; }, upd);
    var k = L.slider(root, '質量 m', 1, 10, 0.5, 2, function (x) { return x + ' kg'; }, upd);
    out = L.out(root); upd();
  });

  // ---- 第 4 章：壓力 ----
  L.def('pressure', function (root) {
    L.title(root, '同一個人，換一雙鞋，地板受的壓力差多少');
    var A = [['高跟鞋的鞋跟', 1], ['一隻球鞋', 150], ['一隻雪鞋', 1000]], ai = 0, out;
    function upd() {
      var m = w.get(), F = m * 9.8, P = F / A[ai][1];
      out.innerHTML = '體重 ' + m + ' kg 的人，重量 ＝ ' + m + ' × 9.8 ＝ ' + num(F, 3) + ' N。全部壓在' + A[ai][0] + '（約 ' + A[ai][1] + ' cm²）上：P ＝ ' + num(F, 3) + ' ÷ ' + A[ai][1] + ' ＝ <b>' + num(P, 3) + ' N/cm²</b>（' + num(P * 10, 3) + ' kPa）。' +
        (ai === 0 ? '<span class="warn">這麼小的面積，壓力大到可以在木地板上留下凹痕。</span>' : ai === 1 ? '這大約是大氣壓力（約 10 N/cm²）的 ' + num(P / 10, 2) + ' 倍。' : '面積變大，壓力小到踩在雪上不會陷下去。') + '力一樣，面積差幾倍，壓力就反過來差幾倍。';
    }
    L.pick(root, A.map(function (a) { return a[0]; }), 0, function (i) { ai = i; upd(); });
    var w = L.slider(root, '體重', 20, 90, 5, 50, function (x) { return x + ' kg'; }, upd);
    out = L.out(root); upd();
  });

  // ---- 第 5 章：浮還是沉 ----
  L.def('buoy', function (root) {
    L.title(root, '改密度，看方塊浮多高');
    var fig = root.appendChild(L.svg(480, 220)), out, M = [['保麗龍', 0.03], ['木頭', 0.6], ['冰', 0.92], ['水', 1], ['石頭', 2.7]];
    function upd() {
      clear(fig);
      var r = d.get(), sub = Math.min(1, r), top = r <= 1 ? 80 - 60 * (1 - sub) : 140, W = r * 100 / 1000 * 9.8, B = sub * 100 / 1000 * 9.8;
      L.add(fig, [s('rect', { x: 60, y: 80, width: 240, height: 130, fill: BLU, opacity: .28 }), L.wire([[60, 30], [60, 210], [300, 210], [300, 30]]), L.wire([[60, 80], [300, 80]], 'c1'),
        s('rect', { x: 150, y: top, width: 60, height: 60, fill: '#e8d3a2', stroke: 'currentColor', 'stroke-width': 2 }), arrow(180, top + 30, 180, top + 30 + Math.min(70, 16 + W * 22), RED, 4), B > 0 ? arrow(180, top + 60, 180, top + 60 - Math.min(70, 16 + B * 22), GRN, 4) : null,
        L.txt(320, 70, '重量 ' + num(W, 2) + ' N', 'start', 't2 b'), L.txt(320, 100, '浮力 ' + num(B, 2) + ' N', 'start', 't3 b'), L.txt(320, 150, '方塊 100 cm³', 'start', 'sm'), L.txt(320, 172, '水的密度 1 g/cm³', 'start', 'sm')]);
      var near = M.reduce(function (a, b) { return Math.abs(b[1] - r) < Math.abs(a[1] - r) ? b : a; });
      out.innerHTML = '密度 ' + r.toFixed(2) + ' g/cm³（接近' + near[0] + '）。' + (r < 1 ? '<span class="ok">比水小，浮著：</span>沉到水面下的部分剛好是 <b>' + Math.round(r * 100) + '%</b>，排開 ' + Math.round(r * 100) + ' cm³ 的水，浮力 ' + num(B, 2) + ' N 正好等於重量。' :
        r === 1 ? '和水一樣：整個沒入水裡，浮力剛好等於重量，停在哪裡都可以。' : '<span class="warn">比水大，沉下去：</span>整塊泡在水裡也只能排開 100 cm³ 的水，浮力最多 0.98 N，比重量 ' + num(W, 2) + ' N 小。');
    }
    var d = L.slider(root, '方塊的密度', 0.05, 3, 0.05, 0.6, function (x) { return x.toFixed(2) + ' g/cm³'; }, upd);
    out = L.out(root); upd();
  });

  // ---- 第 6 章：位能和動能互換 ----
  L.def('energy', function (root) {
    L.title(root, '拉動車子，看位能和動能怎麼互換');
    var fig = root.appendChild(L.svg(480, 290)), out, m = 500, g = 9.8;
    function hh(x) { return x <= 0.5 ? 10 + 10 * Math.cos(2 * Math.PI * x) : 6 - 6 * Math.cos(4 * Math.PI * (x - 0.5)); }
    function upd() {
      clear(fig);
      var x = p.get() / 100, hgt = hh(x), PE = m * g * hgt, T = m * g * 20, KE = T - PE, v = Math.sqrt(2 * g * (20 - hgt)), pts = [];
      for (var i = 0; i <= 100; i++) pts.push([30 + i * 4.2, 150 - hh(i / 100) * 6.5]);
      L.add(fig, [L.wire(pts), L.wire([[20, 152], [460, 152]], 'g'), s('circle', { cx: 30 + x * 420, cy: 150 - hgt * 6.5 - 9, r: 9, fill: RED, stroke: 'currentColor', 'stroke-width': 1.5 }),
        L.txt(30 + x * 420, 150 - hgt * 6.5 - 26, num(hgt, 2) + ' m', 'middle', 'sm b'),
        bar(176, '位能 mgh', PE, T, BLU, Math.round(PE / 1000) + ' kJ'), bar(210, '動能 ½mv²', KE, T, ORG, Math.round(KE / 1000) + ' kJ'), bar(244, '合計', T, T, GRN, Math.round(T / 1000) + ' kJ')]);
      out.innerHTML = '高度 ' + num(hgt, 2) + ' m：位能 ＝ 500 × 9.8 × ' + num(hgt, 2) + ' ＝ ' + Math.round(PE / 1000) + ' kJ。少掉的位能全變成動能，所以 v² ＝ 2 × 9.8 × (20 − ' + num(hgt, 2) + ')，<b>v ＝ ' + num(v, 3) + ' m/s</b>（約 ' + Math.round(v * 3.6) + ' km/h）。兩條加起來永遠是 98 kJ。這裡沒有算摩擦；真的雲霄飛車會一路少一點，所以後面的山一定比起點低。';
    }
    var p = L.slider(root, '車子的位置', 0, 100, 1, 0, function (x) { return x + '%'; }, upd);
    out = L.out(root); upd();
  });

  // ---- 第 7 章：槓桿 ----
  L.def('lever', function (root) {
    L.title(root, '把支點移一移，要出的力差很多');
    var fig = root.appendChild(L.svg(480, 150)), out;
    function upd() {
      clear(fig);
      var W = w.get(), d1 = a.get(), d2 = b.get(), F = W * d2 / d1, sc = 380 / (d1 + d2), px = 50 + d1 * sc;
      L.add(fig, [s('line', { x1: 50, y1: 80, x2: 430, y2: 80, stroke: '#7a4a21', 'stroke-width': 8, 'stroke-linecap': 'round' }), s('polygon', { points: L.pts([[px, 86], [px - 16, 118], [px + 16, 118]]), 'class': 'box' }),
        arrow(50, 80 - Math.min(64, 14 + F / 3), 50, 74, RED, 5), s('rect', { x: 412, y: 44, width: 36, height: 30, rx: 4, fill: '#e8d3a2', stroke: 'currentColor', 'stroke-width': 2 }),
        L.txt(56, 20, '你出 ' + num(F, 3) + ' N', 'start', 't2 b'), L.txt(430, 34, '重物 ' + W + ' N', 'end', 'b'), L.txt((50 + px) / 2, 140, 'd₁ ＝ ' + d1 + ' cm', 'middle', 'sm t2'), L.txt((px + 430) / 2, 140, 'd₂ ＝ ' + d2 + ' cm', 'middle', 'sm t1'), L.txt(px, 136, '', 'middle')]);
      out.innerHTML = 'F₁ × d₁ ＝ F₂ × d₂ → F₁ ＝ ' + W + ' × ' + d2 + ' ÷ ' + d1 + ' ＝ <b>' + num(F, 3) + ' N</b>，機械利益 MA ＝ ' + W + ' ÷ ' + num(F, 3) + ' ＝ <b>' + num(d1 / d2, 3) + '</b>。' +
        (d1 > d2 ? '<span class="ok">省力：</span>但你的手要移動的距離是重物的 ' + num(d1 / d2, 3) + ' 倍，做的功沒有變少。' : d1 === d2 ? '兩邊一樣長，不省力也不費力，只是改變方向（像蹺蹺板）。' : '<span class="warn">費力：</span>要出比重物還大的力，換來的是重物動得比你的手遠（像鑷子、釣竿）。');
    }
    var w = L.slider(root, '重物（抗力）', 10, 200, 10, 100, function (x) { return x + ' N'; }, upd);
    var a = L.slider(root, '施力臂 d₁', 10, 100, 5, 80, function (x) { return x + ' cm'; }, upd);
    var b = L.slider(root, '抗力臂 d₂', 10, 100, 5, 20, function (x) { return x + ' cm'; }, upd);
    out = L.out(root); upd();
  });

  // ---- 第 8 章：冷熱水混合 ----
  L.def('mixing', function (root) {
    L.title(root, '熱水加冷水，混起來幾度');
    var fig = root.appendChild(L.svg(480, 130)), out;
    function col(T) { var k = Math.max(0, Math.min(1, T / 100)); return 'rgb(' + Math.round(60 + 190 * k) + ',' + Math.round(120 - 40 * k) + ',' + Math.round(230 - 180 * k) + ')'; }
    function cup(x, m, T, name) {
      var hgt = 20 + m / 5;
      return [L.wire([[x, 20], [x + 8, 110], [x + 72, 110], [x + 80, 20]]), s('rect', { x: x + 8, y: 110 - hgt, width: 64, height: hgt, fill: col(T), opacity: .8 }), L.txt(x + 40, 128, name, 'middle', 'sm'), L.txt(x + 40, 104, num(T, 3) + '°C', 'middle', 'b')];
    }
    function upd() {
      clear(fig);
      var m1 = a.get(), T1 = b.get(), m2 = c.get(), T2 = d.get(), T = (m1 * T1 + m2 * T2) / (m1 + m2);
      L.add(fig, [cup(40, m1, T1, '熱水 ' + m1 + ' g'), L.txt(150, 70, '＋', 'middle', 'big'), cup(180, m2, T2, '冷水 ' + m2 + ' g'), L.txt(292, 70, '＝', 'middle', 'big'), cup(330, (m1 + m2) / 2 + 40, T, '混合 ' + (m1 + m2) + ' g')]);
      out.innerHTML = 'T ＝ (' + m1 + ' × ' + T1 + ' ＋ ' + m2 + ' × ' + T2 + ') ÷ (' + m1 + ' ＋ ' + m2 + ') ＝ <b>' + num(T, 3) + '°C</b>。' + (m1 === m2 ? '兩杯一樣多，結果剛好在正中間。' : '結果比較靠近' + (m1 > m2 ? '熱水' : '冷水') + '那一邊，因為它比較多。') + '實際做的時候會再低一點，因為杯子和空氣也分走一些熱。';
    }
    var a = L.slider(root, '熱水質量', 50, 300, 10, 100, function (x) { return x + ' g'; }, upd), b = L.slider(root, '熱水溫度', 40, 95, 1, 80, function (x) { return x + '°C'; }, upd);
    var c = L.slider(root, '冷水質量', 50, 300, 10, 100, function (x) { return x + ' g'; }, upd), d = L.slider(root, '冷水溫度', 5, 35, 1, 20, function (x) { return x + '°C'; }, upd);
    out = L.out(root); upd();
  });

  // ---- 第 9 章：頻率、波長、振幅 ----
  L.def('wave', function (root) {
    L.title(root, '頻率變高，波長怎麼變');
    var fig = root.appendChild(L.svg(480, 170)), out, V = 340;
    function upd() {
      clear(fig);
      var f = Number(num(Math.pow(10, a.get()), 2)), A = b.get(), lam = V / f, px = lam * 120, p = [];
      for (var i = 0; i <= 440; i += 2) p.push([20 + i, 85 - A * 6 * Math.sin(i / px * 2 * Math.PI)]);
      L.add(fig, [L.wire([[20, 85], [460, 85]], 'g'), L.wire(p, 'c1'), L.wire([[20, 150], [140, 150]], 'ax'), L.txt(80, 166, '1 公尺', 'middle', 'sm'),
        px < 440 ? L.wire([[20 + px / 4, 22], [20 + px * 1.25, 22]], 'w hot') : null, L.txt(Math.min(380, 20 + px * 0.75), 16, 'λ ＝ ' + num(lam, 3) + ' m', 'middle', 'sm t2 b')]);
      out.innerHTML = '聲音在空氣裡每秒跑大約 340 m。λ ＝ v ÷ f ＝ 340 ÷ ' + f + ' ＝ <b>' + num(lam, 3) + ' m</b>。' + (f < 200 ? '低沉的聲音（像大鼓、男低音），波長比你的身高還長。' : f > 1500 ? '尖銳的聲音（像哨子），波長只有十幾二十公分。' : '這大約是人說話和鋼琴中間幾個八度的範圍。') +
        '振幅只改變響度（大聲或小聲），不會改變音高，也不會改變波長。';
    }
    var a = L.slider(root, '頻率（音高）', 2, 3.3, 0.01, 2.64, function (x) { return Number(num(Math.pow(10, x), 2)) + ' Hz'; }, upd);
    var b = L.slider(root, '振幅（響度）', 1, 9, 1, 5, function (x) { return String(x); }, upd);
    out = L.out(root); upd();
  });

  // ---- 第 10 章：反射和折射 ----
  L.def('refract', function (root) {
    L.title(root, '改入射角，看光在水面怎麼轉彎');
    var fig = root.appendChild(L.svg(480, 280)), out, M = [['水', 1.33], ['玻璃', 1.5], ['鑽石', 2.42]], mi = 0;
    function upd() {
      clear(fig);
      var i = a.get(), n = M[mi][1], ri = i * Math.PI / 180, rr = Math.asin(Math.sin(ri) / n), cx = 240, cy = 130, R = 115;
      L.add(fig, [s('rect', { x: 20, y: cy, width: 440, height: 140, fill: BLU, opacity: .22 }), L.wire([[20, cy], [460, cy]], 'c1'), L.wire([[cx, 10], [cx, 270]], 'g dash'),
        arrow(cx - R * Math.sin(ri), cy - R * Math.cos(ri), cx, cy, ORG, 4), s('line', { x1: cx, y1: cy, x2: cx + R * Math.sin(ri), y2: cy - R * Math.cos(ri), stroke: ORG, 'stroke-width': 2, opacity: .45 }),
        arrow(cx, cy, cx + R * 1.1 * Math.sin(rr), cy + R * 1.1 * Math.cos(rr), RED, 4), L.txt(30, 30, '空氣', 'start', 'sm'), L.txt(30, 258, M[mi][0], 'start', 'sm b'), L.txt(cx + 6, 22, '法線', 'start', 'sm'),
        L.txt(cx - 70, 26, '入射角 ' + i + '°', 'end', 't4 b'), L.txt(cx + 70, 260, '折射角 ' + num(rr * 180 / Math.PI, 3) + '°', 'start', 't2 b'), L.txt(cx + 80, 50, '反射角 ' + i + '°', 'start', 'sm')]);
      out.innerHTML = '入射角 ' + i + '°：反射角一樣是 <b>' + i + '°</b>（淡橘色那條）；進到' + M[mi][0] + '裡的光往法線靠，折射角只有 <b>' + num(rr * 180 / Math.PI, 3) + '°</b>。' +
        (i === 0 ? '垂直射入時不轉彎，直直穿過去。' : '入射角越大，彎得越多。' + (mi === 2 ? '鑽石讓光彎得特別厲害，所以切面會閃閃發亮。' : '這就是筷子插進水裡看起來斷掉的原因。'));
    }
    L.pick(root, M.map(function (m) { return m[0]; }), 0, function (k) { mi = k; upd(); });
    var a = L.slider(root, '入射角', 0, 85, 5, 45, function (x) { return x + '°'; }, upd);
    out = L.out(root); upd();
  });

  // ---- 第 11 章：電磁鐵 ----
  L.def('emag', function (root) {
    L.title(root, '電磁鐵怎樣才吸得多');
    var fig = root.appendChild(L.svg(480, 120)), out, core = 1;
    function upd() {
      clear(fig);
      var N = n.get(), cells = c.get(), clips = Math.round(N * cells * (core ? 1 : 0.04) / 12);
      L.add(fig, [s('rect', { x: 40, y: 34, width: 200, height: 14, rx: 3, fill: core ? '#8c959f' : 'none', stroke: 'currentColor', 'stroke-width': 1.5, 'stroke-dasharray': core ? '' : '4 4' })]);
      for (var i = 0; i < Math.min(40, Math.round(N / 5)); i++) fig.appendChild(s('line', { x1: 56 + i * 4.3, y1: 28, x2: 60 + i * 4.3, y2: 54, stroke: ORG, 'stroke-width': 2.4 }));
      for (i = 0; i < Math.min(30, clips); i++) fig.appendChild(s('rect', { x: 262 + (i % 15) * 13, y: 30 + Math.floor(i / 15) * 26, width: 8, height: 20, rx: 4, fill: 'none', stroke: 'currentColor', 'stroke-width': 1.8 }));
      fig.appendChild(L.txt(140, 84, N + ' 圈、' + cells + ' 顆電池' + (core ? '、有鐵釘' : '、沒有鐵釘'), 'middle', 'sm'));
      fig.appendChild(L.txt(360, 104, '吸起大約 ' + clips + ' 個迴紋針', 'middle', 'b'));
      out.innerHTML = '這是簡化的模型：磁力大致和「圈數 × 電流」成正比，中間有鐵釘會強很多倍。' + (core ? '' : '<span class="warn">把鐵釘抽掉，</span>線圈本身的磁場很弱，幾乎吸不起東西。') + '圈數加倍或電池加一顆，吸起來的數量大約也加倍。實際做的時候線會發熱、電池會掉電，數字不會這麼整齊，所以才要自己量。';
    }
    L.pick(root, ['沒有鐵釘', '有鐵釘'], 1, function (i) { core = i; upd(); });
    var n = L.slider(root, '線圈圈數', 10, 200, 10, 50, function (x) { return x + ' 圈'; }, upd);
    var c = L.slider(root, '電池', 1, 3, 1, 1, function (x) { return x + ' 顆'; }, upd);
    out = L.out(root); upd();
  });

  // ---- 第 12 章：四季 ----
  L.def('season', function (root) {
    L.title(root, '拉月份，看地球轉到哪裡、太陽有多高');
    var fig = root.appendChild(L.svg(480, 240)), out;
    function upd() {
      clear(fig);
      var mo = m.get(), day = (mo - 1) * 30.4 + 15, dec = 23.4 * Math.sin(2 * Math.PI * (day - 80) / 365), alt = 90 - Math.abs(25 - dec), ang = 2 * Math.PI * (day - 172) / 365, ex = 240 + 170 * Math.cos(ang), ey = 120 + 80 * Math.sin(ang);
      L.add(fig, [s('ellipse', { cx: 240, cy: 120, rx: 170, ry: 80, 'class': 'g' }), s('circle', { cx: 240, cy: 120, r: 22, fill: YEL }), L.txt(240, 126, '太陽', 'middle', 'sm b'),
        s('circle', { cx: ex, cy: ey, r: 13, fill: BLU }), s('line', { x1: ex - 8, y1: ey + 19, x2: ex + 8, y2: ey - 19, stroke: RED, 'stroke-width': 2.4 }), L.txt(ex + 12, ey - 20, '北', 'start', 'sm t2'),
        L.txt(430, 126, '6 月', 'start', 'sm'), L.txt(50, 126, '12 月', 'end', 'sm'), L.txt(240, 232, '9 月', 'middle', 'sm'), L.txt(240, 20, '3 月', 'middle', 'sm')]);
      var se = mo >= 3 && mo <= 5 ? '春' : mo >= 6 && mo <= 8 ? '夏' : mo >= 9 && mo <= 11 ? '秋' : '冬';
      out.innerHTML = '<b>' + mo + ' 月</b>，北半球是<b>' + se + '天</b>。太陽直射在' + (Math.abs(dec) < 2 ? '赤道附近' : dec > 0 ? '北緯 ' + num(dec, 2) + '°' : '南緯 ' + num(-dec, 2) + '°') + '；在台北（北緯 25°），正午的太陽離地平線大約 <b>' + Math.round(alt) + '°</b>。' +
        (dec > 15 ? '北極那一端朝向太陽，太陽幾乎在頭頂，白天長，同樣一片地面曬到的陽光多。' : dec < -15 ? '北極那一端朝外，太陽斜斜地照，白天短，同樣的陽光要攤給更大的地面。' : '地軸既不朝向也不背對太陽，晝夜差不多一樣長。') + '地球離太陽的遠近幾乎沒變，變的是傾斜的方向。';
    }
    var m = L.slider(root, '月份', 1, 12, 1, 6, function (x) { return x + ' 月'; }, upd);
    out = L.out(root); upd();
  });
})();
