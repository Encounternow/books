// 《會自己做決定的機器》的互動元件。底層在 theme/lab-core.js。
(function () {
  var L = Lab, h = L.h, s = L.s;
  var RED = '#e5534b', GRN = '#3fa55b', BLU = '#2f81f7', YEL = '#e5a50a', PUR = '#8e6fd8';
  function clear(e) { while (e.firstChild) e.removeChild(e.firstChild); }
  function tk(a) { return a.map(function (v) { return [v, String(v)]; }); }
  function sg(v) { return (v < 0 ? '−' : '') + Math.abs(+v.toFixed(1)); }

  // ---- 第 1 章：開迴路和閉迴路 ----
  L.def('loop', function (root) {
    L.title(root, '叫車子走 100 公分：兩種做法');
    var fig = root.appendChild(L.svg(480, 120)), out, mode = 0;
    function upd() {
      clear(fig);
      var bat = B.get() / 100, fr = F.get() / 100, speed = 50 * bat * (1 - fr), d = mode === 0 ? speed * 2 : 100, t = mode === 0 ? 2 : 100 / speed, X = function (cm) { return 30 + cm * 3; };
      L.add(fig, [L.wire([[20, 90], [460, 90]], 'ax'), L.wire([[X(100), 30], [X(100), 90]], 'c3 dash'), L.txt(X(100), 22, '目標 100 cm', 'middle', 'sm t3 b'), s('rect', { x: X(d) - 34, y: 62, width: 34, height: 22, rx: 5, fill: Math.abs(d - 100) < 3 ? GRN : RED, opacity: .85 }), s('circle', { cx: X(d) - 26, cy: 88, r: 6, fill: 'currentColor' }), s('circle', { cx: X(d) - 8, cy: 88, r: 6, fill: 'currentColor' })]);
      [0, 50, 100, 140].forEach(function (v) { fig.appendChild(L.txt(X(v), 110, String(v), 'middle', 'sm')); });
      out.innerHTML = '電池剩 ' + B.get() + '%、地面阻力 ' + F.get() + '% → 車子實際每秒走 <b>' + speed.toFixed(0) + ' cm</b>（滿電、光滑地板時是 50）。<br>' + (mode === 0 ? '<b>開迴路</b>：程式寫死「全速走 2 秒」。結果走了 <b>' + d.toFixed(0) + ' cm</b>' + (Math.abs(d - 100) < 3 ? '，剛好。' : '，<span class="warn">差了 ' + Math.abs(d - 100).toFixed(0) + ' cm</span>。程式不知道，因為它沒有在看。') + '只有在電池全滿、地板光滑的那一天才準。' : '<b>閉迴路</b>：一邊走一邊量，量到 100 cm 才停。結果走了 <b>100 cm</b>，花了 ' + t.toFixed(1) + ' 秒。<span class="ok">電池變弱、地毯變厚，只是走得久一點，終點不變。</span>') + '把兩個滑桿拉一拉，再切換兩種做法比較。';
    }
    L.pick(root, ['開迴路：走 2 秒', '閉迴路：量到 100 cm 才停'], 0, function (i) { mode = i; upd(); });
    var B = L.slider(root, '電池電量', 50, 100, 5, 100, function (v) { return v + '%'; }, upd), F = L.slider(root, '地面阻力（地毯比地板大）', 0, 40, 5, 0, function (v) { return v + '%'; }, upd);
    out = L.out(root); upd();
  });

  // ---- 第 2 章：H 橋 ----
  L.def('hbridge', function (root) {
    L.title(root, '自己開關四個開關');
    var S = [false, false, false, false], fig = root.appendChild(L.svg(480, 230)), out;
    function upd() {
      clear(fig);
      var P = [[150, 70], [330, 70], [150, 160], [330, 160]], fw = S[0] && S[3], rv = S[1] && S[2], sh = (S[0] && S[2]) || (S[1] && S[3]), brake = !sh && ((S[0] && S[1]) || (S[2] && S[3]));
      L.add(fig, [L.wire([[150, 20], [330, 20]], 'c2'), L.txt(240, 14, '電池 ＋', 'middle', 'sm t2'), L.wire([[150, 210], [330, 210]], 'w'), L.txt(240, 226, '電池 −', 'middle', 'sm'), L.wire([[150, 115], [212, 115]], 'w'), L.wire([[268, 115], [330, 115]], 'w'), s('circle', { cx: 240, cy: 115, r: 28, fill: sh ? RED : fw ? GRN : rv ? BLU : '#ddd', opacity: .8, stroke: 'currentColor', 'stroke-width': 2 }), L.txt(240, 121, 'M', 'middle', 'b')]);
      P.forEach(function (p, i) { L.add(fig, [L.wire([[p[0], p[1] - 50], [p[0], p[1] - 16]], 'w'), L.wire([[p[0], p[1] + 16], [p[0], p[1] + 45 + (i > 1 ? 5 : 0)]], 'w'), S[i] ? L.wire([[p[0], p[1] - 16], [p[0], p[1] + 16]], sh ? 'c2' : 'c3') : L.wire([[p[0], p[1] + 16], [p[0] + 16, p[1] - 12]], 'g'), L.txt(p[0] + (i % 2 ? 14 : -14), p[1] + 5, 'S' + (i + 1) + (S[i] ? ' 通' : ' 斷'), i % 2 ? 'start' : 'end', 'sm' + (S[i] ? ' b' : ''))]); });
      if (fw && !sh) fig.appendChild(L.wire([[178, 100], [300, 100]], 'c3')); if (rv && !sh) fig.appendChild(L.wire([[300, 130], [178, 130]], 'c1'));
      out.innerHTML = sh ? '<span class="warn">短路！</span>同一邊的上下兩個開關一起通，電池的 ＋ 直接接到 −，電流不經過馬達。真的電路這樣會瞬間燒掉。驅動板裡面的邏輯就是在防止這種組合。' : fw ? '<span class="ok">正轉。</span>S1 和 S4 通：電流從左邊進馬達、右邊出來。' : rv ? '<span class="ok">反轉。</span>S2 和 S3 通：電流方向反過來，馬達就反著轉。馬達本身沒有換，換的只是電流的方向。' : brake ? '<b>煞車。</b>馬達的兩隻腳被接在一起：轉動的馬達會自己發電，這個電流反過來阻止它轉，所以停得很快。' : '<b>空轉（滑行）。</b>沒有形成迴路，馬達不出力，靠摩擦慢慢停。' + (S.some(function (x) { return x; }) ? '' : '按下面的按鈕開關 S1 到 S4。');
    }
    [0, 1, 2, 3].forEach(function (i) { L.button(root, '切換 S' + (i + 1), function () { S[i] = !S[i]; upd(); }); });
    L.button(root, '全部斷開', function () { S = [false, false, false, false]; upd(); });
    out = L.out(root); upd();
  });

  // ---- 第 3 章：差速驅動 ----
  L.def('diffdrive', function (root) {
    L.title(root, '左右輪各轉多快，車子就怎麼走');
    var fig = root.appendChild(L.svg(480, 300)), out, W = 13;
    function upd() {
      clear(fig);
      var vl = A.get(), vr = B.get(), x = 0, y = 0, th = Math.PI / 2, p = [], sc = 1.6, dt = 0.05;
      for (var t = 0; t <= 4.001; t += dt) { p.push([240 + x * sc, 240 - y * sc]); var v = (vl + vr) / 2, w = (vr - vl) / W; x += v * Math.cos(th) * dt; y += v * Math.sin(th) * dt; th += w * dt; }
      for (var gx = 40; gx <= 440; gx += 40) fig.appendChild(L.wire([[gx, 10], [gx, 290]], 'g')); for (var gy = 40; gy <= 280; gy += 40) fig.appendChild(L.wire([[20, gy], [460, gy]], 'g'));
      fig.appendChild(L.wire(p, 'c1'));
      var e = p[p.length - 1], g = s('g', { transform: 'translate(' + e[0] + ',' + e[1] + ') rotate(' + (90 - th * 180 / Math.PI) + ')' });
      L.add(g, [s('rect', { x: -13, y: -16, width: 26, height: 32, rx: 5, fill: YEL, stroke: 'currentColor', 'stroke-width': 1.5 }), s('polygon', { points: '-6,-16 0,-25 6,-16', fill: 'currentColor' })]); fig.appendChild(g);
      fig.appendChild(s('circle', { cx: 240, cy: 240, r: 4, fill: 'currentColor' }));
      var v = (vl + vr) / 2, R = vr === vl ? Infinity : W / 2 * (vl + vr) / (vr - vl), deg = (vr - vl) / W * 4 * 180 / Math.PI;
      out.innerHTML = '左輪 ' + sg(vl) + '、右輪 ' + sg(vr) + ' cm/s，走 4 秒（藍線，車頭一開始朝上）。' + (vl === vr ? (vl === 0 ? '兩輪都不動。' : '<b>' + (vl > 0 ? '直走' : '直直後退') + '</b>：兩輪一樣快，走了 ' + Math.abs(v * 4).toFixed(0) + ' cm。') : vl === -vr ? '<b>原地旋轉</b>：一進一退、速度一樣，車子中心不動，4 秒轉了 ' + Math.abs(deg).toFixed(0) + '°。' : '<b>往' + (vr > vl ? '左' : '右') + '彎</b>：' + (vr > vl ? '右' : '左') + '輪比較快。轉彎半徑 ＝ 輪距 ÷ 2 × (左 ＋ 右) ÷ (右 − 左) ＝ <b>' + Math.abs(R).toFixed(1) + ' cm</b>' + (Math.abs(R) < W / 2 ? '（圓心在兩個輪子中間，一輪前進一輪後退）' : '') + '，4 秒轉了 ' + Math.abs(deg).toFixed(0) + '°。') + '兩輪速度差越多，彎越急；差一點點，就是慢慢偏掉。真的車子叫它「直走」卻會歪，就是因為兩顆馬達不可能一模一樣快。';
    }
    var A = L.slider(root, '左輪速度', -40, 40, 2, 30, sg, upd), B = L.slider(root, '右輪速度', -40, 40, 2, 36, sg, upd);
    out = L.out(root); upd();
  });

  // ---- 第 4 章：超音波和濾波 ----
  L.def('sonar', function (root) {
    L.title(root, '從回音的時間算距離，再對付怪數字');
    var out, rd = [];
    function measure() { var d = A.get(); rd = []; for (var i = 0; i < 5; i++) rd.push(Math.random() < 0.18 ? (Math.random() < 0.5 ? 400 : d * 0.3) : d + (Math.random() - 0.5) * 2); upd(); }
    function upd() {
      var d = A.get(), us = d * 2 / 0.0343, srt = rd.slice().sort(function (a, b) { return a - b; }), mean = rd.reduce(function (a, b) { return a + b; }, 0) / 5, med = srt[2];
      out.innerHTML = '真正的距離 <b>' + d + ' cm</b>：聲音來回要走 ' + d * 2 + ' cm，聲速每微秒 0.0343 cm，所以回音在 <b>' + Math.round(us) + ' 微秒</b>後回來（' + (us / 1000).toFixed(1) + ' 毫秒）。程式反過來算：距離 ＝ 時間 × 0.0343 ÷ 2。<br>連量 5 次：<b>' + rd.map(function (v) { var bad = Math.abs(v - d) > 5; return bad ? '<span style="color:' + RED + '">' + v.toFixed(0) + '</span>' : v.toFixed(1); }).join('、') + '</b> cm' + (rd.some(function (v) { return Math.abs(v - d) > 5; }) ? '（紅色是量錯的：回音沒回來，或被別的東西彈回來）' : '') + '。<br>平均 ＝ <b>' + mean.toFixed(1) + '</b>，中位數（排好取中間）＝ <b>' + med.toFixed(1) + '</b>。' +
        (Math.abs(mean - d) > 3 ? '<span class="warn">平均被怪數字拖走了 ' + Math.abs(mean - d).toFixed(0) + ' cm</span>；' + (Math.abs(med - d) <= 3 ? '<span class="ok">中位數沒事。</span>' : '這次怪數字太多，連中位數也錯了，所以還要多量幾次。') : '這一組沒有怪數字，兩種算法差不多。多按幾次「再量 5 次」。') + '機器人如果直接相信每一個讀數，看到一次 400 就會以為前面沒東西而撞上去。';
    }
    var A = L.slider(root, '真正的距離', 5, 200, 5, 50, function (v) { return v + ' cm'; }, measure);
    L.button(root, '再量 5 次', measure);
    out = L.out(root); measure();
  });

  // ---- 第 5 章：循線感測器和門檻 ----
  L.def('line', function (root) {
    L.title(root, '車子左右移，兩顆感測器各讀到多少？');
    var fig = root.appendChild(L.svg(480, 170)), out;
    function read(x) { var d = Math.abs(x), k = d <= 5 ? 1 : d >= 15 ? 0 : (15 - d) / 10; return Math.round(80 + 770 * k); }     // 線寬 18 mm，感測器看到的是一小片區域，所以邊緣是漸變的
    function upd() {
      clear(fig);
      var off = A.get(), th = T.get(), l = read(off - 11), r = read(off + 11), cx = 240 + off * 4, lb = l > th, rb = r > th;
      L.add(fig, [s('rect', { x: 20, y: 10, width: 440, height: 150, fill: '#fff', stroke: 'currentColor' }), s('rect', { x: 240 - 36, y: 10, width: 72, height: 150, fill: '#222' }), s('rect', { x: cx - 70, y: 50, width: 140, height: 70, rx: 10, fill: BLU, opacity: .35, stroke: 'currentColor', 'stroke-width': 1.5 }),
        s('circle', { cx: cx - 44, cy: 66, r: 10, fill: lb ? RED : '#fff', stroke: 'currentColor', 'stroke-width': 2 }), s('circle', { cx: cx + 44, cy: 66, r: 10, fill: rb ? RED : '#fff', stroke: 'currentColor', 'stroke-width': 2 }), L.txt(cx - 44, 100, '左 ' + l, 'middle', 'sm b'), L.txt(cx + 44, 100, '右 ' + r, 'middle', 'sm b')]);
      out.innerHTML = '車子中心' + (off === 0 ? '在線的正中間' : '偏' + (off > 0 ? '右' : '左') + ' ' + Math.abs(off) + ' mm') + '。左感測器讀到 <b>' + l + '</b>、右感測器讀到 <b>' + r + '</b>（數字越大越黑）。門檻 ' + th + '：左邊算「' + (lb ? '黑' : '白') + '」，右邊算「' + (rb ? '黑' : '白') + '」→ ' +
        (lb && rb ? '<span class="warn">兩邊都黑</span>：可能是十字路口，或門檻設太低。' : lb ? '<b>往左修</b>（線跑到左邊了）。' : rb ? '<b>往右修</b>（線跑到右邊了）。' : '<b>直走</b>。') + (th < 150 || th > 800 ? '<span class="warn">門檻離白或黑的讀值太近，一點點光線變化就會判斷錯。</span>設在白和黑的正中間最安全。' : '') + '注意讀數不是只有兩種：感測器壓在線的邊緣時是中間值。第 7 章會直接拿「左 − 右」這個數字來控制，不先切成黑和白。';
    }
    var A = L.slider(root, '車子中心的位置', -30, 30, 1, 0, function (v) { return (v > 0 ? '右 ' : v < 0 ? '左 ' : '') + Math.abs(v) + ' mm'; }, upd), T = L.slider(root, '門檻', 50, 900, 10, 460, String, upd);
    out = L.out(root); upd();
  });

  // ---- 第 6 章：開關式控制和遲滯 ----
  L.def('bangbang', function (root) {
    L.title(root, '開和關之間，留多寬的緩衝？');
    var c = L.chart(480, 240, { xr: [0, 60], yr: [22, 28], xt: tk([0, 20, 40, 60]), yt: tk([22, 24, 25, 26, 28]), xl: '時間（分鐘）', yl: '溫度（°C）' }), out;
    root.appendChild(c.el);
    function upd() {
      c.clear();
      var b = A.get(), t = 0, temp = 23, on = true, p = [], sw = 0;
      while (t < 60) { var was = on; if (temp >= 25 + b) on = false; if (temp <= 25 - b) on = true; if (on !== was) sw++; temp += (on ? 0.35 : -0.2) * 0.05; t += 0.05; p.push([t, temp]); }
      if (b > 0) c.layer.appendChild(s('rect', { x: c.X(0), y: c.Y(25 + b), width: c.X(60) - c.X(0), height: c.Y(25 - b) - c.Y(25 + b), fill: YEL, opacity: .2 }));
      c.line([[0, 25], [60, 25]], 'c3 dash'); c.line(p, 'c2');
      out.innerHTML = '目標 25°C，緩衝 <b>±' + b.toFixed(1) + '°C</b>：' + (b === 0 ? '到 25 就關、低於 25 就開。' : '升到 ' + (25 + b).toFixed(1) + ' 才關，降到 ' + (25 - b).toFixed(1) + ' 才開。') + '一小時內開關切換了 <b>' + sw + '</b> 次。' + (b < 0.15 ? '<span class="warn">幾乎沒有緩衝：溫度很準，但開關每幾秒就跳一次。</span>真的暖氣、冷氣這樣很快就壞。' : b > 1.4 ? '緩衝很寬：開關很少動，但溫度上上下下差了 ' + (b * 2).toFixed(1) + ' 度，人會覺得忽冷忽熱。' : '<span class="ok">折衷：</span>溫度在 ' + (b * 2).toFixed(1) + ' 度的範圍裡來回，開關也不會太忙。') +
        '這個緩衝叫遲滯。開關式控制永遠到不了「剛好 25 度然後不動」，它只會在目標附近來回；要更平順，就得用下一章的比例控制。';
    }
    var A = L.slider(root, '緩衝（遲滯）', 0, 2, 0.1, 1, function (v) { return '±' + v.toFixed(1) + '°C'; }, upd);
    out = L.out(root); upd();
  });

  // ---- 第 7、8 章：跟車的 P 和 PID（和 figs/part1.py 的 sim() 用同一組數字）----
  function follow(Kp, Ki, Kd, vL, g0, T) {
    var g = g0, v = 0, I = 0, ep = null, u = 0, t = 0, nxt = 0, dt = 0.01, hist = [], out = [], k = 0;
    for (var i = 0; i < 21; i++) hist.push(g0);
    while (t < T) {
      hist.push(g); var gm = hist[hist.length - 21];
      if (t >= nxt - 1e-9) { var e = gm - 30; I = Math.max(-40, Math.min(40, I + e * 0.05)); var d = ep === null ? 0 : (e - ep) / 0.05; ep = e; u = Math.max(-60, Math.min(60, Kp * e + Ki * I + Kd * d)); nxt += 0.05; }
      v += (u - v) / 0.3 * dt; g += (vL - v) * dt; t += dt; if (k++ % 5 === 0) out.push([t, g]);
    }
    return out;
  }
  function judge(o, T) {
    var gs = o.map(function (q) { return q[1]; }), n = gs.length, tail = gs.slice(Math.floor(n * 0.75)), mn = Math.min.apply(null, gs), amp = (Math.max.apply(null, tail) - Math.min.apply(null, tail)) / 2, end = tail.reduce(function (a, b) { return a + b; }, 0) / tail.length, st = null;
    for (var i = n - 1; i >= 0; i--) if (Math.abs(gs[i] - end) > 1.5) { st = o[Math.min(n - 1, i + 1)][0]; break; }
    return { min: mn, amp: amp, end: end, settle: st === null ? 0 : st, crash: mn <= 2 };
  }
  function pidlab(full) {
    return function (root) {
      L.title(root, full ? '三個旋鈕一起調：跟車保持 30 公分' : '只有一個旋鈕 Kp：跟車保持 30 公分');
      var c = L.chart(480, 260, { xr: [0, 12], yr: [0, 70], xt: tk([0, 3, 6, 9, 12]), yt: tk([0, 15, 30, 45, 60]), xl: '時間（秒）', yl: '和前車的距離（cm）' }), out, sc = 0, P, I, D;
      root.appendChild(c.el);
      function upd() {
        c.clear();
        var kp = P.get(), ki = full ? I.get() : 0, kd = full ? D.get() : 0, o = follow(kp, ki, kd, sc === 0 ? 0 : 10, sc === 0 ? 60 : 30, 12), j = judge(o, 12);
        c.line([[0, 30], [12, 30]], 'c3 dash'); c.line(o.map(function (q) { return [q[0], Math.max(0, Math.min(70, q[1]))]; }), 'c1');
        var msg = j.crash ? '<span class="warn">撞上前車了（距離掉到 0）。</span>' : j.amp > 3 ? '<span class="warn">一直來回晃，停不下來</span>（最後還在 ±' + j.amp.toFixed(0) + ' cm 擺動）。' : Math.abs(j.end - 30) > 1.5 ? '穩住了，但<span class="warn">停在 ' + j.end.toFixed(1) + ' cm，離目標差 ' + Math.abs(j.end - 30).toFixed(1) + ' cm</span>（穩態誤差）。' : '<span class="ok">穩穩停在 30 cm。</span>' + (30 - j.min > 1 ? '最近曾經靠到 ' + j.min.toFixed(1) + ' cm（衝過頭 ' + (30 - j.min).toFixed(1) + ' cm），' : '沒有衝過頭，') + '大約 ' + j.settle.toFixed(1) + ' 秒穩定。';
        out.innerHTML = (sc === 0 ? '前車停著不動，我們從 60 cm 遠出發。' : '前車以每秒 10 cm 等速往前開，我們從 30 cm 出發。') + 'Kp ＝ <b>' + kp.toFixed(1) + '</b>' + (full ? '、Ki ＝ <b>' + ki.toFixed(1) + '</b>、Kd ＝ <b>' + kd.toFixed(1) + '</b>' : '') + '。' + msg + '<br>' +
          (full ? (ki > 2.5 ? 'Ki 太大：累積的帳算得太兇，一直補過頭。' : kd > 2 ? 'Kd 很大：像煞車踩太重，反應變鈍；真的感測器有雜訊時，D 還會把雜訊放大。' : sc === 1 && ki === 0 ? '前車一直在走，只靠 P 一定會差一截：要有誤差，P 才有輸出，車子才追得上。加一點 Ki 試試。' : 'P 管「現在差多少」，I 管「一路累積差了多少」，D 管「正在變好還是變壞」。') :
            (sc === 1 ? '前車一直在走：要有誤差，P 才有輸出，車子才跟得上，所以不管 Kp 多少都會差一截（大約 10 ÷ Kp ＝ ' + (10 / kp).toFixed(1) + ' 公分）。Kp 加大可以縮小這一截，但太大又會晃；這要到第 8 章用 I 來補。' : kp < 0.8 ? 'Kp 小：反應溫吞，要很久才到。' : kp <= 2 ? 'Kp 適中：到得快，只衝過頭一點。' : kp < 4.5 ? 'Kp 偏大：衝過頭很多，來回晃幾下才停。' : 'Kp 太大：每次都修正過頭，永遠在目標兩邊來回。'));
      }
      L.pick(root, ['前車停著', '前車等速前進'], 0, function (i) { sc = i; upd(); });
      P = L.slider(root, 'Kp（比例）', 0.2, 8, 0.1, full ? 1.5 : 0.5, function (v) { return v.toFixed(1); }, upd);
      if (full) { I = L.slider(root, 'Ki（積分）', 0, 4, 0.1, 0, function (v) { return v.toFixed(1); }, upd); D = L.slider(root, 'Kd（微分）', 0, 3, 0.1, 0, function (v) { return v.toFixed(1); }, upd); }
      out = L.out(root); upd();
    };
  }
  L.def('pcontrol', pidlab(false));
  L.def('pid', pidlab(true));

  // ---- 第 9 章：狀態機 ----
  L.def('fsm', function (root) {
    L.title(root, '丟事件給避障車，看它跳到哪個狀態');
    var ST = { '前進': [120, 70, GRN], '後退': [360, 70, RED], '轉彎': [360, 190, YEL], '停止': [120, 190, '#999'] }, cur = '停止', fig = root.appendChild(L.svg(480, 250)), out, last = '開機：先停著。按「按按鈕」出發。',
      TR = { '前進': { obs: ['後退', '前面不到 20 cm → 後退'], btn: ['停止', '按下按鈕 → 停止'] }, '後退': { time: ['轉彎', '退滿 0.5 秒 → 轉彎'], btn: ['停止', '按下按鈕 → 停止'] }, '轉彎': { time: ['前進', '轉滿 0.4 秒 → 前進'], btn: ['停止', '按下按鈕 → 停止'] }, '停止': { btn: ['前進', '再按一次 → 前進'] } }, DO = { '前進': '兩輪正轉', '後退': '兩輪反轉', '轉彎': '左輪反轉、右輪正轉', '停止': '兩輪停' };
    function ev(e, name) { var t = TR[cur][e]; if (t) { last = '事件「' + name + '」：' + t[1] + '。'; cur = t[0]; } else last = '事件「' + name + '」：在「' + cur + '」狀態下<b>沒有</b>對應的箭頭，所以不理它，狀態不變。'; draw(); }
    function draw() {
      clear(fig);
      [[[166, 62], [314, 62], '前面不到 20 cm', 240, 52], [[360, 116], [360, 144], '滿 0.5 秒', 372, 134], [[322, 168], [156, 92], '滿 0.4 秒', 220, 150], [[108, 116], [108, 144], '按鈕', 98, 134], [[132, 144], [132, 116], '', 0, 0]].forEach(function (a) { fig.appendChild(L.wire([a[0], a[1]], 'w')); var dx = a[1][0] - a[0][0], dy = a[1][1] - a[0][1], n = Math.sqrt(dx * dx + dy * dy); fig.appendChild(s('polygon', { points: L.pts([a[1], [a[1][0] - dx / n * 11 - dy / n * 5, a[1][1] - dy / n * 11 + dx / n * 5], [a[1][0] - dx / n * 11 + dy / n * 5, a[1][1] - dy / n * 11 - dx / n * 5]]), fill: 'currentColor' })); if (a[2]) fig.appendChild(L.txt(a[3], a[4], a[2], a[3] < 110 ? 'end' : a[3] > 360 ? 'start' : 'middle', 'sm')); });
      Object.keys(ST).forEach(function (k) { var q = ST[k]; L.add(fig, [s('circle', { cx: q[0], cy: q[1], r: 44, fill: q[2], opacity: k === cur ? .9 : .2, stroke: 'currentColor', 'stroke-width': k === cur ? 4 : 1.5 }), L.txt(q[0], q[1] + 6, k, 'middle', 'b')]); });
      out.innerHTML = last + '<br>現在的狀態：<b>' + cur + '</b>，馬達在做：' + DO[cur] + '。狀態機的規則只有一條：<b>同一個事件，在不同的狀態下，會做不同的事</b>。例如「時間到」在後退時是去轉彎，在轉彎時是回去前進，在前進時根本不理它。把「現在在做什麼」記成一個狀態，程式就不用一堆互相打架的 if。';
    }
    L.button(root, '前面有東西', function () { ev('obs', '前面有東西'); }); L.button(root, '時間到', function () { ev('time', '時間到'); }); L.button(root, '按按鈕', function () { ev('btn', '按按鈕'); });
    out = L.out(root); draw();
  });

  // ---- 第 10 章：里程計 ----
  L.def('odometry', function (root) {
    L.title(root, '數脈波，算出走了多遠、轉了幾度');
    var out;
    function upd() {
      var nl = A.get(), nr = B.get(), per = Math.PI * 6.5 / 20, dl = nl * per, dr = nr * per, fwd = (dl + dr) / 2, ang = (dr - dl) / (Math.PI * 13) * 180, err = E.get();
      out.innerHTML = '輪徑 6.5 cm → 一圈走 π × 6.5 ＝ 20.4 cm；一圈 20 個脈波 → <b>每個脈波 ' + per.toFixed(2) + ' cm</b>。<br>左輪 ' + nl + ' 個脈波 ＝ ' + dl.toFixed(1) + ' cm，右輪 ' + nr + ' 個 ＝ ' + dr.toFixed(1) + ' cm。<br>車子中心前進了（左 ＋ 右）÷ 2 ＝ <b>' + fwd.toFixed(1) + ' cm</b>；車頭轉了（右 − 左）÷（π × 輪距 13）× 180° ＝ <b>' + (ang === 0 ? '0°（直走）' : Math.abs(ang).toFixed(1) + '°，往' + (ang > 0 ? '左' : '右')) + '</b>。<br>' +
        '如果輪子的直徑其實比你量的大 <b>' + err + '%</b>（輪胎被壓扁、量不準都會這樣），走 ' + fwd.toFixed(0) + ' cm 就已經差了 ' + (fwd * err / 100).toFixed(1) + ' cm；走 10 公尺會差 <b>' + (1000 * err / 100).toFixed(0) + ' cm</b>。' + (err >= 3 ? '<span class="warn">里程計的誤差只會累積，不會自己消掉。</span>' : '') + '所以只靠數輪子，走得越遠越不準；要常常用別的東西（牆、線、地標）重新對一次位置。';
    }
    var A = L.slider(root, '左輪脈波數', 0, 200, 1, 100, String, upd), B = L.slider(root, '右輪脈波數', 0, 200, 1, 104, String, upd), E = L.slider(root, '輪徑量錯多少', 0, 10, 1, 2, function (v) { return v + '%'; }, upd);
    out = L.out(root); upd();
  });

  // ---- 第 11 章：兩節手臂 ----
  L.def('arm', function (root) {
    L.title(root, '兩個角度，決定手在哪裡');
    var fig = root.appendChild(L.svg(480, 290)), out;
    function upd() {
      clear(fig);
      var a1 = A.get() * Math.PI / 180, a2 = a1 - B.get() * Math.PI / 180, L1 = 15, L2 = 11, u = 8, bx = 200, by = 250, ex = bx + L1 * u * Math.cos(a1), ey = by - L1 * u * Math.sin(a1), tx = ex + L2 * u * Math.cos(a2), ty = ey - L2 * u * Math.sin(a2), x = (tx - bx) / u, y = (by - ty) / u;
      L.add(fig, [s('circle', { cx: bx, cy: by, r: 26 * u, fill: 'none', 'class': 'g' }), s('circle', { cx: bx, cy: by, r: 4 * u, fill: 'none', 'class': 'g' }), L.wire([[20, by], [460, by]], 'ax'), s('line', { x1: bx, y1: by, x2: ex, y2: ey, stroke: BLU, 'stroke-width': 10, 'stroke-linecap': 'round' }), s('line', { x1: ex, y1: ey, x2: tx, y2: ty, stroke: RED, 'stroke-width': 10, 'stroke-linecap': 'round' }), s('circle', { cx: bx, cy: by, r: 8, fill: '#fff', stroke: 'currentColor', 'stroke-width': 2 }), s('circle', { cx: ex, cy: ey, r: 8, fill: '#fff', stroke: 'currentColor', 'stroke-width': 2 }), s('circle', { cx: tx, cy: ty, r: 8, fill: ty > by + 1 ? RED : GRN }), L.txt(tx + 12, ty + 4, '手', 'start', 'sm b')]);
      out.innerHTML = '肩膀 <b>' + A.get() + '°</b>、手肘彎 <b>' + B.get() + '°</b> → 手在基座' + (x >= 0 ? '前面' : '後面') + ' <b>' + Math.abs(x).toFixed(1) + ' cm</b>、高 <b>' + y.toFixed(1) + ' cm</b> 的地方' + (y < -0.1 ? '（<span class="warn">已經插到桌面下面了</span>）' : '') + '。離基座 ' + Math.sqrt(x * x + y * y).toFixed(1) + ' cm。<br>' +
        '外圈的虛線是手伸得到的最遠距離（15 ＋ 11 ＝ 26 cm，手肘打直）；內圈是最近的距離（15 − 11 ＝ 4 cm，手肘完全折回來）。兩圈之間才是它搆得到的範圍。' + (B.get() === 0 ? '手肘打直時，再怎麼轉肩膀，手也只能沿著外圈走。' : '') + '「給兩個角度，算手的位置」很直接；反過來「我要手到這裡，角度該是多少」難得多，而且常常有兩組答案（手肘朝上或朝下）。';
    }
    var A = L.slider(root, '肩膀的角度', 0, 180, 5, 60, function (v) { return v + '°'; }, upd), B = L.slider(root, '手肘彎多少', 0, 150, 5, 70, function (v) { return v + '°'; }, upd);
    out = L.out(root); upd();
  });
})();
