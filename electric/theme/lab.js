// 《動手玩電》的互動元件。底層在 theme/lab-core.js。
(function () {
  var L = Lab, h = L.h, s = L.s, num = L.num, eng = L.eng;
  var RED = '#e5534b', GRN = '#3fa55b', BLU = '#2f81f7', YEL = '#e5a50a';

  // ---- 第 1 章：閉合迴路、斷路、短路 ----
  L.def('loop', function (root) {
    L.title(root, '同一個電路，三種狀況');
    var fig = root.appendChild(L.svg(480, 210)), out, mode = 0;
    var path = [[60, 96], [60, 40], [420, 40], [420, 170], [60, 170], [60, 116]];
    function draw() {
      while (fig.firstChild) fig.removeChild(fig.firstChild);
      var open = mode === 1, short = mode === 2;
      L.add(fig, [L.wire([[60, 100], [60, 40], [150, 40]]), L.wire([[190, 40], [220, 40]]), L.res(220, 40, 80), L.wire([[300, 40], [330, 40]]),
        L.led(330, 40, false, RED, mode === 0 ? 1 : 0), L.wire([[370, 40], [420, 40], [420, 170], [60, 170], [60, 112]]), L.bat(60, 106),
        L.txt(84, 111, '9V', 'start'), L.txt(260, 24, '1kΩ'), L.txt(350, 74, 'LED'), L.txt(170, 24, '開關'),
        s('circle', { cx: 150, cy: 40, r: 4, 'class': 'f' }), s('circle', { cx: 190, cy: 40, r: 4, 'class': 'f' }),
        L.wire(open ? [[150, 40], [184, 18]] : [[150, 40], [190, 40]])]);
      if (short) L.add(fig, [L.wire([[110, 40], [110, 170]], 'w hot'), L.dot(110, 40), L.dot(110, 170), L.txt(120, 110, '多接的一條線', 'start', 't2'),
        L.flow([[60, 96], [60, 40], [110, 40], [110, 170], [60, 170], [60, 116]], 6, 'red')]);
      if (mode === 0) fig.appendChild(L.flow(path, 1.2));
      out.innerHTML = ['<b>閉合迴路：</b>電從正極出發，經過電阻和 LED，一路回到負極。路是通的，LED 亮。電流大約 7 mA。',
        '<b>斷路：</b>開關打開，路在這裡斷掉。整圈都沒有電流，不只是開關後面那一段。LED 不亮，但也不危險。',
        '<span class="warn">短路，危險！</span>多接的那條線讓電不用經過電阻和 LED 就能回到負極。電流只走這條沒有阻礙的捷徑，變得非常大，電池和電線會發燙，LED 反而不亮。'][mode];
    }
    L.pick(root, ['閉合迴路', '斷路', '短路'], 0, function (i) { mode = i; draw(); });
    out = L.out(root); draw();
  });

  // ---- 第 1 章：麵包板哪些孔相連（完整的 830 孔麵包板）----
  L.def('breadboard', function (root) {
    L.title(root, '點一個孔，看它和哪些孔連在一起');
    var P = 14, X0 = 40, W = 940, H = 292, COLS = 63, LET = 'abcdefghij', holes = {}, list = [], gaps = [], out, mode = 0, split = 0, probes = [];
    var wrap = root.appendChild(h('div', { 'class': 'lab-scroll' })), fig = wrap.appendChild(L.svg(W, H));
    fig.appendChild(s('rect', { x: 4, y: 4, width: W - 8, height: H - 8, rx: 10, fill: '#f4f1e8', stroke: '#8c959f', 'stroke-width': 2 }));
    fig.appendChild(s('rect', { x: 14, y: 139, width: W - 28, height: 10, rx: 3, fill: '#d9d4c5' }));
    function ink(x, y, t, col) { var e = s('text', { x: x, y: y, 'text-anchor': 'middle', text: t }); e.style.cssText = 'fill:' + (col || '#57606a') + ';font-size:10px'; return fig.appendChild(e); }
    function X(c) { return X0 + (c - 1) * P; }
    function add(x, y, group, name) {
      var c = s('circle', { cx: x, cy: y, r: 4.2, 'class': 'hole' });
      c.style.cssText = 'fill:#24292f;stroke:#8c959f;stroke-width:1;cursor:pointer';
      var o = { el: c, group: group, name: name };
      c.addEventListener('click', function () { pickHole(o); });
      holes[name] = o; list.push(o); fig.appendChild(c);
    }
    // 四條電源軌：每條 50 個孔，五個一組
    [[26, '上排 ＋', '#d1242f', 'r0', 17], [40, '上排 －', '#0969da', 'r1', 49], [252, '下排 ＋', '#d1242f', 'r2', 243], [266, '下排 －', '#0969da', 'r3', 275]].forEach(function (r) {
      fig.appendChild(s('line', { x1: X(3) - 8, y1: r[4], x2: X(61) + 8, y2: r[4], stroke: r[2], 'stroke-width': 1.5 }));
      gaps.push(fig.appendChild(s('rect', { x: X(32) - 10, y: r[4] - 3, width: 20, height: 6, fill: '#f4f1e8' })));
      ink(20, r[0] + 4, r[1].slice(-1), r[2]).style.fontSize = '14px'; ink(W - 20, r[0] + 4, r[1].slice(-1), r[2]).style.fontSize = '14px';
      for (var g = 0; g < 10; g++) for (var k = 0; k < 5; k++) add(X(3 + g * 6 + k), r[0], r[3] + (g < 5 ? 'L' : 'R'), r[1] + ' 第 ' + (g * 5 + k + 1) + ' 孔');
    });
    // 中間的主區域：63 行 × a–j
    for (var c = 1; c <= COLS; c++) {
      if (c === 1 || c % 5 === 0) { ink(X(c), 62, String(c)); ink(X(c), 236, String(c)); }
      for (var i = 0; i < 10; i++) add(X(c), (i < 5 ? 72 : 160) + (i % 5) * P, 'm' + c + (i < 5 ? 'T' : 'B'), LET[i] + c);
    }
    for (var i2 = 0; i2 < 10; i2++) { ink(24, (i2 < 5 ? 76 : 164) + (i2 % 5) * P, LET[i2]); ink(W - 24, (i2 < 5 ? 76 : 164) + (i2 % 5) * P, LET[i2]); }
    ink(W / 2, 148, '溝　槽').style.fontSize = '9px';
    function grp(o) { return o.group[0] === 'r' && !split ? o.group.slice(0, 2) : o.group; }
    function why(o) {
      return o.group[0] === 'r' ? (split ? '這塊板子的電源軌在正中間斷開，所以只有<b>同一半邊的 25 個孔</b>相連，左半和右半要自己用一條線接起來。' : '電源軌<b>整條 50 個孔</b>沿著長邊相連。紅線那條通常接 ＋，藍線那條接 －。') :
        '同一個號碼的 <b>' + (o.group.slice(-1) === 'T' ? 'a–e' : 'f–j') + '</b> 五個孔在裡面被同一片金屬夾住；溝槽把 a–e 和 f–j 隔開，隔壁號碼的孔也不相連。';
    }
    function paint() {
      var g0 = probes[0] ? grp(probes[0]) : null;
      gaps.forEach(function (g) { g.style.display = split ? '' : 'none'; });
      list.forEach(function (o) { o.el.style.fill = g0 && grp(o) === g0 ? YEL : '#24292f'; o.el.setAttribute('r', 4.2); o.el.style.stroke = '#8c959f'; });
      probes.forEach(function (o, i) { o.el.style.fill = i ? '#1f2328' : RED; o.el.style.stroke = i ? '#fff' : '#7d1a16'; o.el.setAttribute('r', 6); });
      if (!probes.length) { out.innerHTML = mode ? '<b>用電表量：</b>先點一個孔放<span class="warn">紅棒</span>，再點另一個孔放黑棒。' : '還沒點。先猜猜看：a1 和 b1 相連嗎？a1 和 a2 呢？e1 和 f1 呢？'; return; }
      if (!mode) { out.innerHTML = '你點的是 <b>' + probes[0].name + '</b>，黃色的孔都和它相連。' + why(probes[0]); return; }
      if (probes.length === 1) { out.innerHTML = '紅棒在 <b>' + probes[0].name + '</b>（黃色是和它相連的孔）。再點一個孔放黑棒。'; return; }
      var same = grp(probes[0]) === grp(probes[1]);
      out.innerHTML = '紅棒 <b>' + probes[0].name + '</b>、黑棒 <b>' + probes[1].name + '</b>：' + (same ? '<span class="ok">嗶——！相連。</span>' : '<span class="warn">沒有聲音，不相連。</span>') + (same ? why(probes[0]) : '兩個孔不在同一片金屬上。') + '再點任何一個孔可以重新量。';
    }
    function pickHole(o) {
      if (!mode || probes.length !== 1) probes = [o]; else if (o !== probes[0]) probes.push(o);
      paint();
    }
    L.pick(root, ['看哪些孔相連', '用三用電表量兩個孔'], 0, function (i) { mode = i; probes = []; paint(); });
    L.pick(root, ['電源軌整條相通', '電源軌在中間斷開（有些板子）'], 0, function (i) { split = i; paint(); });
    var inp = h('input', { type: 'text', size: 5, maxlength: 3, placeholder: 'a5', 'aria-label': '輸入孔的名字，例如 a5' });
    function typed() { var o = holes[inp.value.trim().toLowerCase()]; if (o) pickHole(o); else out.innerHTML = '找不到這個孔。請輸入 a 到 j 加上 1 到 63，例如 <b>a5</b>、<b>j63</b>。'; }
    inp.addEventListener('keydown', function (e) { if (e.key === 'Enter') typed(); });
    root.appendChild(h('p', { style: 'margin:6px 0' }, '也可以用打的：', inp, ' ', h('button', { type: 'button', text: '選這個孔', onclick: typed, style: 'font:inherit;padding:4px 12px;border-radius:8px;border:1.5px solid currentColor;background:transparent;color:inherit;cursor:pointer' })));
    out = L.out(root); paint();
    root.appendChild(h('p', { 'class': 'lab-note', text: '這是常見的 830 孔麵包板：中間 63 行、上下各兩條電源軌。手機上可以左右滑動看完整塊板子。' }));
  });

  // ---- 第 2 章：色碼 ----
  L.def('colorcode', function (root) {
    L.title(root, '選四條色環，讀出電阻值');
    var C = [['黑', '#1b1b1b'], ['棕', '#7a4a21'], ['紅', '#d1242f'], ['橙', '#f0883e'], ['黃', '#f2cc60'], ['綠', '#2da44e'], ['藍', '#218bff'], ['紫', '#8250df'], ['灰', '#8c959f'], ['白', '#ffffff']];
    var TOL = [['金', '#c9a227', 5], ['銀', '#b8bcc2', 10], ['棕', '#7a4a21', 1]], sel = [4, 7, 2, 0];
    var fig = root.appendChild(L.svg(480, 120)), out;
    function draw() {
      while (fig.firstChild) fig.removeChild(fig.firstChild);
      L.add(fig, [L.wire([[20, 50], [110, 50]]), L.wire([[370, 50], [460, 50]]), s('rect', { x: 110, y: 22, width: 260, height: 56, rx: 26, fill: '#e8d3a2', stroke: 'currentColor', 'stroke-width': 2 })]);
      [150, 195, 240, 320].forEach(function (x, i) {
        var col = i < 3 ? C[sel[i]][1] : TOL[sel[3]][1];
        fig.appendChild(s('rect', { x: x, y: 23, width: 20, height: 54, fill: col, stroke: '#0006', 'stroke-width': 1 }));
        fig.appendChild(L.txt(x + 10, 102, ['數字', '數字', '補 0', '誤差'][i], 'middle', 'sm'));
      });
      var ohm = (sel[0] * 10 + sel[1]) * Math.pow(10, sel[2]);
      out.innerHTML = C[sel[0]][0] + '、' + C[sel[1]][0] + '、' + C[sel[2]][0] + '、' + TOL[sel[3]][0] + ' → ' + sel[0] + '、' + sel[1] + '，後面補 ' + sel[2] + ' 個 0 ＝ <b>' +
        eng(ohm, 'Ω') + '，±' + TOL[sel[3]][2] + '%</b>' + (sel[0] === 0 ? '（第 1 環不會是黑色，這只是讓你看算法）' : '');
    }
    function row(name, list, i) {
      var se = h('select', { 'aria-label': name, onchange: function () { sel[i] = +se.value; draw(); } });
      list.forEach(function (c, j) { se.appendChild(h('option', { value: j, text: c[0] + (i < 2 ? '（' + j + '）' : i === 2 ? '（補 ' + j + ' 個 0）' : '（±' + c[2] + '%）') })); });
      se.value = sel[i];
      return [h('span', { text: name }), se];
    }
    root.appendChild(h('div', { 'class': 'lab-sel' }, row('第 1 環', C, 0), row('第 2 環', C, 1), row('第 3 環', C.slice(0, 7), 2), row('第 4 環', TOL, 3)));
    out = L.out(root); draw();
  });

  // ---- 第 2 章：歐姆定律 ----
  L.def('ohm', function (root) {
    L.title(root, '改電壓和電阻，看電流怎麼變');
    var fig = root.appendChild(L.svg(480, 190)), fl, tI = L.txt(240, 118, '', 'middle', 'big'), out;
    var path = [[60, 86], [60, 40], [420, 40], [420, 160], [60, 160], [60, 106]];
    L.add(fig, [L.wire([[60, 90], [60, 40], [180, 40]]), L.res(180, 40, 120), L.wire([[300, 40], [420, 40], [420, 160], [60, 160], [60, 102]]), L.bat(60, 96), tI]);
    var tV = fig.appendChild(L.txt(84, 101, '', 'start')), tR = fig.appendChild(L.txt(240, 24, ''));
    function upd() {
      var V = v.get(), R = Math.round(Math.pow(10, r.get()) / 10) * 10, I = V / R;
      tV.textContent = V + ' V'; tR.textContent = eng(R, 'Ω'); tI.textContent = 'I ＝ ' + eng(I, 'A');
      if (fl) fig.removeChild(fl);
      fl = fig.appendChild(L.flow(path, Math.min(8, I * 250 + 0.15), I > 0.02 ? 'red' : ''));
      out.innerHTML = 'I ＝ V ÷ R ＝ ' + V + ' ÷ ' + R + ' ＝ <b>' + num(I, 3) + ' A ＝ ' + eng(I, 'A') + '</b>。' +
        (I > 0.02 ? '<span class="warn">超過 20 mA：</span>這麼大的電流直接流過一顆 LED，LED 會燒掉。' : '電壓越大電流越大；電阻越大電流越小。');
    }
    var v = L.slider(root, '電壓 V', 1, 12, 0.5, 5, function (x) { return x + ' V'; }, upd);
    var r = L.slider(root, '電阻 R', 2, 4, 0.01, 2.34, function (x) { return eng(Math.round(Math.pow(10, x) / 10) * 10, 'Ω'); }, upd);
    out = L.out(root); upd();
  });

  // ---- 第 3 章：串聯和並聯 ----
  L.def('serpar', function (root) {
    L.title(root, '同樣兩顆電阻，串聯和並聯差在哪');
    var fig = root.appendChild(L.svg(480, 190)), out, mode = 0, V = 5;
    function draw() {
      while (fig.firstChild) fig.removeChild(fig.firstChild);
      var R1 = a.get(), R2 = b.get();
      fig.appendChild(L.bat(50, 96)); fig.appendChild(L.txt(74, 101, V + ' V', 'start'));
      if (mode === 0) {
        var I = V / (R1 + R2);
        L.add(fig, [L.wire([[50, 90], [50, 40], [130, 40]]), L.res(130, 40, 110), L.res(270, 40, 110), L.wire([[240, 40], [270, 40]]), L.wire([[380, 40], [440, 40], [440, 160], [50, 160], [50, 102]]),
          L.txt(185, 24, 'R1 ' + R1 + ' Ω'), L.txt(325, 24, 'R2 ' + R2 + ' Ω'), L.txt(185, 70, num(I * R1, 3) + ' V', 'middle', 't1'), L.txt(325, 70, num(I * R2, 3) + ' V', 'middle', 't1'),
          L.flow([[50, 86], [50, 40], [440, 40], [440, 160], [50, 160], [50, 106]], I * 250)]);
        out.innerHTML = '<b>串聯：</b>只有一條路，總電阻 ＝ ' + R1 + ' ＋ ' + R2 + ' ＝ <b>' + (R1 + R2) + ' Ω</b>，電流到處都是 <b>' + eng(I, 'A') + '</b>。' +
          '電壓被兩顆電阻分掉：' + num(I * R1, 3) + ' V ＋ ' + num(I * R2, 3) + ' V ＝ ' + V + ' V，電阻大的分得多。';
      } else {
        var I1 = V / R1, I2 = V / R2, Rt = R1 * R2 / (R1 + R2);
        L.add(fig, [L.wire([[50, 90], [50, 40], [150, 40]]), L.wire([[150, 40], [150, 76], [200, 76]]), L.res(200, 76, 110), L.wire([[310, 76], [360, 76], [360, 40]]),
          L.wire([[150, 40], [150, 12], [200, 12]]), L.res(200, 12, 110), L.wire([[310, 12], [360, 12], [360, 40]]), L.dot(150, 40), L.dot(360, 40),
          L.wire([[360, 40], [440, 40], [440, 160], [50, 160], [50, 102]]), L.txt(255, 40, 'R1 ' + R1 + ' Ω　' + eng(I1, 'A'), 'middle', 'sm'), L.txt(255, 100, 'R2 ' + R2 + ' Ω　' + eng(I2, 'A'), 'middle', 'sm'),
          L.flow([[50, 86], [50, 40], [150, 40], [150, 12], [360, 12], [360, 40], [440, 40], [440, 160], [50, 160], [50, 106]], I1 * 250),
          L.flow([[150, 40], [150, 76], [360, 76], [360, 40]], I2 * 250)]);
        out.innerHTML = '<b>並聯：</b>兩條路同時走，兩顆電阻兩端都是 ' + V + ' V。I1 ＝ ' + eng(I1, 'A') + '，I2 ＝ ' + eng(I2, 'A') + '，合起來 <b>' + eng(I1 + I2, 'A') +
          '</b>。等效的總電阻是 <b>' + num(Rt, 3) + ' Ω</b>，比任何一顆都小，因為路變多了。';
      }
    }
    L.pick(root, ['串聯', '並聯'], 0, function (i) { mode = i; draw(); });
    var a = L.slider(root, 'R1', 100, 1000, 10, 220, function (x) { return x + ' Ω'; }, draw);
    var b = L.slider(root, 'R2', 100, 1000, 10, 470, function (x) { return x + ' Ω'; }, draw);
    out = L.out(root); draw();
  });

  // ---- 第 3 章：分壓 ----
  L.def('divider', function (root) {
    L.title(root, '調 R1 和 R2，看 V_out 落在哪');
    var fig = root.appendChild(L.svg(480, 230)), out, Vin = 5;
    function draw() {
      while (fig.firstChild) fig.removeChild(fig.firstChild);
      var R1 = a.get(), R2 = b.get(), Vo = Vin * R2 / (R1 + R2), y0 = 30, y1 = 200, ym = y1 - (y1 - y0) * Vo / Vin;
      L.add(fig, [L.txt(110, 18, 'V_in ＝ ' + Vin + ' V'), L.res(110, 30, 80, true), L.res(110, 120, 80, true), L.wire([[110, 110], [110, 120]]), L.dot(110, 115),
        L.wire([[110, 115], [190, 115]]), L.txt(196, 120, 'V_out', 'start', 'b t2'), L.wire([[96, 200], [124, 200]]), L.wire([[102, 206], [118, 206]]), L.txt(110, 224, 'GND'),
        L.txt(92, 74, 'R1 ' + eng(R1, 'Ω'), 'end'), L.txt(92, 164, 'R2 ' + eng(R2, 'Ω'), 'end'),
        s('rect', { x: 330, y: y0, width: 50, height: ym - y0, fill: BLU, opacity: .55 }), s('rect', { x: 330, y: ym, width: 50, height: y1 - ym, fill: RED, opacity: .7 }),
        s('rect', { x: 330, y: y0, width: 50, height: y1 - y0, 'class': 'w' }), L.txt(322, y0 + 5, Vin + ' V', 'end', 'sm'), L.txt(322, y1 + 4, '0 V', 'end', 'sm'),
        L.wire([[324, ym], [392, ym]], 'w hot'), L.txt(398, ym + 5, num(Vo, 3) + ' V', 'start', 'b t2'),
        L.txt(355, (y0 + ym) / 2 + 5, ym - y0 > 22 ? 'R1' : '', 'middle', 'sm'), L.txt(355, (ym + y1) / 2 + 5, y1 - ym > 22 ? 'R2' : '', 'middle', 'sm')]);
      out.innerHTML = 'V_out ＝ V_in × R2 ÷ (R1 ＋ R2) ＝ ' + Vin + ' × ' + R2 + ' ÷ ' + (R1 + R2) + ' ＝ <b>' + num(Vo, 3) + ' V</b>。' +
        (R1 === R2 ? '兩顆一樣大，剛好對半分。' : R2 > R1 ? 'R2 比較大，所以 V_out 超過一半。' : 'R2 比較小，所以 V_out 不到一半。');
    }
    var a = L.slider(root, 'R1（上面）', 1000, 20000, 500, 10000, function (x) { return eng(x, 'Ω'); }, draw);
    var b = L.slider(root, 'R2（下面）', 1000, 20000, 500, 10000, function (x) { return eng(x, 'Ω'); }, draw);
    out = L.out(root); draw();
  });

  // ---- 第 4 章：功率 ----
  L.def('power', function (root) {
    L.title(root, '電阻會不會燙？算功率就知道');
    var fig = root.appendChild(L.svg(480, 150)), out;
    function draw() {
      while (fig.firstChild) fig.removeChild(fig.firstChild);
      var V = v.get(), R = Math.round(Math.pow(10, r.get())), P = V * V / R, I = V / R, k = Math.min(1, P / 0.5);
      L.add(fig, [s('rect', { x: 150, y: 14, width: 180, height: 52, rx: 26, fill: RED, opacity: 0.08 + 0.85 * k }), L.wire([[60, 40], [180, 40]]), L.res(180, 40, 120), L.wire([[300, 40], [420, 40]]),
        L.txt(60, 30, V + ' V', 'middle'), L.txt(240, 92, eng(R, 'Ω') + '　' + eng(I, 'A'), 'middle'),
        s('rect', { x: 60, y: 112, width: 360, height: 18, rx: 4, 'class': 'w' }), s('rect', { x: 60, y: 112, width: 360 * Math.min(1, P / 1), height: 18, rx: 4, fill: P > 0.25 ? RED : GRN }),
        L.wire([[150, 106], [150, 136]], 'w hot'), L.txt(150, 148, '¼ W', 'middle', 'sm'), L.txt(60, 148, '0', 'middle', 'sm'), L.txt(420, 148, '1 W', 'middle', 'sm')]);
      out.innerHTML = 'P ＝ V² ÷ R ＝ ' + V + ' × ' + V + ' ÷ ' + R + ' ＝ <b>' + eng(P, 'W') + '</b>。' + (P > 0.25 ? '<span class="warn">超過 ¼ W：</span>一般的小電阻只能承受 ¼ W，這樣接會燙手，甚至冒煙。換大一點的電阻值，或用瓦數更高的電阻。' :
        P > 0.125 ? '還在 ¼ W 以內，但已經超過一半，摸起來會溫溫的。' : '遠低於 ¼ W，一般的小電阻很安全。');
    }
    var v = L.slider(root, '電壓 V', 1, 12, 0.5, 9, function (x) { return x + ' V'; }, draw);
    var r = L.slider(root, '電阻 R', 1.7, 4, 0.01, 2.34, function (x) { return eng(Math.round(Math.pow(10, x)), 'Ω'); }, draw);
    out = L.out(root); draw();
  });

  // ---- 第 4 章：電池可以用多久 ----
  L.def('battlife', function (root) {
    L.title(root, '這顆電池可以撐多久');
    var B = [['3 號鹼性', 2000], ['9V 鹼性', 500], ['行動電源', 10000]], bi = 0, out;
    L.pick(root, B.map(function (b) { return b[0] + ' ' + b[1] + 'mAh'; }), 0, function (i) { bi = i; upd(); });
    var c = L.slider(root, '用電電流', 0, 3, 0.01, 1.3, function (x) { return num(Math.pow(10, x), 2) + ' mA'; }, upd);
    out = L.out(root);
    function upd() {
      var I = Number(num(Math.pow(10, c.get()), 2)), hrs = B[bi][1] / I;
      out.innerHTML = '使用時間 ＝ 容量 ÷ 電流 ＝ ' + B[bi][1] + ' ÷ ' + I + ' ＝ <b>' + num(hrs, 3) + ' 小時</b>' + (hrs >= 48 ? '（大約 ' + num(hrs / 24, 2) + ' 天）' : hrs < 1 ? '（大約 ' + num(hrs * 60, 2) + ' 分鐘）' : '') +
        '。' + (I >= 300 ? '這麼大的電流，電池的內阻會吃掉不少電壓，實際上撐不到這麼久。' : '這是理想值；電池快沒電時電壓會掉，實際時間通常再短一些。');
    }
    upd();
  });

  // ---- 第 4 章：內阻讓電壓掉下來 ----
  L.def('sag', function (root) {
    L.title(root, '拉的電流越大，電池電壓掉越多');
    var ch = L.chart(480, 220, { xr: [0, 300], yr: [0, 10], xt: [[0, '0'], [100, '100'], [200, '200'], [300, '300 mA']], yt: [[0, '0V'], [3, '3V'], [6, '6V'], [9, '9V']], yl: '電池兩端的電壓' }), out;
    root.appendChild(ch.el);
    function upd() {
      var I = c.get(), vn = 9.4 - I / 1000 * 5.5, vo = Math.max(0, 8.6 - I / 1000 * 32);
      ch.clear(); ch.line([[0, 9.4], [300, 9.4 - 0.3 * 5.5]], 'c3'); ch.line([[0, 8.6], [268, 0]], 'c2'); ch.dot(I, vn, 'd3'); ch.dot(I, vo, 'd2');
      ch.text(296, 8.4, '新電池（內阻 5.5Ω）', 'end', 'sm t3'); ch.text(150, 2.2, '舊電池（內阻 32Ω）', 'start', 'sm t2');
      out.innerHTML = '拉 <b>' + I + ' mA</b> 時：新電池 9.4 − ' + num(I / 1000, 3) + ' × 5.5 ＝ <b>' + num(vn, 3) + ' V</b>；舊電池 8.6 − ' + num(I / 1000, 3) + ' × 32 ＝ <b>' + num(vo, 3) + ' V</b>。' +
        (I < 20 ? '電流很小時，舊電池看起來還有電。' : vo < 5 ? '舊電池已經掉到 5V 以下，Arduino 會重開機，馬達轉不動。空載量電壓會被它騙。' : '兩條線越分越開：舊電池的內阻大，掉得快。');
    }
    var c = L.slider(root, '負載電流', 0, 300, 5, 50, function (x) { return x + ' mA'; }, upd);
    out = L.out(root); upd();
  });

  // ---- 第 5 章：RC 充放電 ----
  L.def('rc', function (root) {
    L.title(root, '換電阻和電容，看充電變快還是變慢');
    var CS = [['100 nF', 1e-7], ['10 µF', 1e-5], ['100 µF', 1e-4], ['1000 µF', 1e-3]], ci = 2, mode = 0, out;
    var ch = L.chart(480, 220, { xr: [0, 5], yr: [0, 10], xt: [[0, '0'], [1, '1τ'], [2, '2τ'], [3, '3τ'], [4, '4τ'], [5, '5τ']], yt: [[0, '0V'], [3.3, '3.3V'], [5.7, '5.7V'], [9, '9V']], yl: '電容電壓' });
    root.appendChild(ch.el);
    function upd() {
      var R = Number(num(Math.pow(10, r.get()), 2)), tau = R * CS[ci][1];
      ch.clear();
      ch.fn(function (x) { return mode ? 9 * Math.exp(-x) : 9 * (1 - Math.exp(-x)); }, mode ? 'c2' : 'c1');
      ch.dot(1, mode ? 9 * Math.exp(-1) : 9 * (1 - Math.exp(-1)), mode ? 'd2' : 'd1');
      ch.text(1.15, mode ? 4.1 : 4.9, '過了 1τ ＝ ' + eng(tau, 's'), 'start', 'sm b');
      ch.text(5, mode ? 1 : 7.8, '5τ ＝ ' + eng(5 * tau, 's'), 'end', 'sm');
      out.innerHTML = 'τ ＝ R × C ＝ ' + eng(R, 'Ω') + ' × ' + CS[ci][0] + ' ＝ <b>' + eng(tau, 's') + '</b>。' + (mode ? '放電：過 1τ 剩下大約 37%（3.3V），' : '充電：過 1τ 充到大約 63%（5.7V），') +
        '過 5τ（<b>' + eng(5 * tau, 's') + '</b>）就當作' + (mode ? '放光' : '充飽') + '。曲線的形狀永遠一樣，R 和 C 只改變橫軸一格代表多久。';
    }
    L.pick(root, ['充電', '放電'], 0, function (i) { mode = i; upd(); });
    L.pick(root, CS.map(function (c) { return c[0]; }), 2, function (i) { ci = i; upd(); });
    var r = L.slider(root, '電阻 R', 2, 5, 0.01, 4, function (x) { return eng(Number(num(Math.pow(10, x), 2)), 'Ω'); }, upd);
    out = L.out(root); upd();
  });

  // ---- 第 6 章：示波器的兩個旋鈕 ----
  L.def('scope', function (root) {
    L.title(root, '轉 V/div 和 s/div，同一個訊號看起來差很多');
    var VD = [0.5, 1, 2, 5], SD = [1e-4, 2e-4, 5e-4, 1e-3, 2e-3], vi = 1, si = 1, sine = 0, out;
    var fig = root.appendChild(L.svg(480, 400)), D = 44, gx = 20, gy = 30, g = s('g');
    fig.appendChild(s('rect', { x: gx - 10, y: 6, width: D * 10 + 20, height: gy + D * 8 + 2, rx: 10, fill: '#0d1117' }));
    for (var i = 0; i <= 10; i++) fig.appendChild(s('line', { x1: gx + i * D, y1: gy, x2: gx + i * D, y2: gy + 8 * D, stroke: i % 5 ? '#30363d' : '#484f58' }));
    for (i = 0; i <= 8; i++) fig.appendChild(s('line', { x1: gx, y1: gy + i * D, x2: gx + 10 * D, y2: gy + i * D, stroke: i === 4 ? '#484f58' : '#30363d' }));
    var head = fig.appendChild(s('text', { x: gx, y: 23, text: '' })); head.style.cssText = 'fill:#e6edf3;font-size:14px';
    fig.appendChild(g);
    function upd() {
      var f = Number(num(Math.pow(10, fq.get()), 2)), vd = VD[vi], sd = SD[si], p = [], N = 800, zero = -3;
      for (var k = 0; k <= N; k++) {
        var t = k / N * 10 * sd, ph = (t * f) % 1, v = sine ? 2.5 + 2.5 * Math.sin(2 * Math.PI * ph) : (ph < 0.5 ? 5 : 0);
        p.push([gx + k / N * 10 * D, Math.max(gy, Math.min(gy + 8 * D, gy + (4 - zero - v / vd) * D))]);
      }
      while (g.firstChild) g.removeChild(g.firstChild);
      var tr = g.appendChild(s('polyline', { points: L.pts(p), fill: 'none', stroke: '#f2cc60', 'stroke-width': 2.5 }));
      g.appendChild(s('path', { d: 'M' + (gx - 10) + ' ' + (gy + 7 * D - 6) + 'l10 6l-10 6z', fill: '#f2cc60' }));
      head.textContent = 'CH1 ' + vd.toFixed(2) + 'V　　M ' + eng(sd, 's') + '　　' + eng(f, 'Hz');
      var divs = 1 / f / sd, tall = 5 / vd;
      out.innerHTML = '訊號是 0～5V、<b>' + eng(f, 'Hz') + '</b> 的' + (sine ? '正弦波' : '方波') + '。一個週期 ' + eng(1 / f, 's') + ' ÷ ' + eng(sd, 's') + ' ＝ 佔 <b>' + num(divs, 3) + ' 格</b>寬；5V ÷ ' + vd + 'V ＝ <b>' + num(tall, 3) + ' 格</b>高。' +
        (tall > 7 ? '<span class="warn">波形超出畫面上緣了</span>，把 V/div 調大。' : divs < 0.4 ? '<span class="warn">波形擠成一片</span>，把 s/div 調小。' : divs > 10 ? '<span class="warn">一個週期都放不下</span>，把 s/div 調大。' : tall < 1.2 ? '波形太扁，讀不準，把 V/div 調小。' : '<span class="ok">這樣剛好讀。</span>');
    }
    L.pick(root, ['方波', '正弦波'], 0, function (i) { sine = i; upd(); });
    L.pick(root, VD.map(function (x) { return x + ' V/div'; }), 1, function (i) { vi = i; upd(); });
    L.pick(root, SD.map(function (x) { return eng(x, 's') + '/div'; }), 1, function (i) { si = i; upd(); });
    var fq = L.slider(root, '訊號頻率', 2, 3.7, 0.01, 3, function (x) { return eng(Number(num(Math.pow(10, x), 2)), 'Hz'); }, upd);
    out = L.out(root); upd();
  });

  // ---- 第 7 章：反衝電壓和飛輪二極體 ----
  L.def('flyback', function (root) {
    L.title(root, '關掉線圈的那一瞬間');
    var ch = L.chart(480, 230, { xr: [0, 10], yr: [0, 36], yt: [[0, '0V'], [5, '5V'], [10, '10V'], [20, '20V'], [30, '30V']], xl: '時間 →', yl: '電晶體集極的電壓' }), out, on = 0;
    root.appendChild(ch.el);
    function upd() {
      ch.clear();
      var p = [[0, 0.2], [4, 0.2]];
      if (on) p.push([4.03, 5.7], [5.2, 5.7], [5.4, 5], [10, 5]);
      else for (var k = 0; k <= 120; k++) p.push([4.03 + k * 0.05, 5 + 27 * Math.exp(-k / 14)]);
      ch.line(p, on ? 'c3' : 'c2'); ch.line([[0, 5], [10, 5]], 'g dash');
      ch.text(4.2, on ? 10 : 33.5, on ? '最高只到約 5.7V' : '衝到 30V 以上！', 'start', on ? 'sm b t3' : 'sm b t2'); ch.text(0.2, 4.4, '導通（≈0.2V）', 'start', 'sm'); ch.text(3.9, 14, '關掉 →', 'end', 'sm');
      out.innerHTML = on ? '<span class="ok">有飛輪二極體：</span>線圈堅持要繼續流的電流，改從二極體繞回線圈自己，慢慢耗掉。集極電壓只比 5V 高一個二極體的壓降（約 0.7V），電晶體很安全。' :
        '<span class="warn">沒有二極體：</span>電流突然沒路走，線圈就自己把電壓推高，硬是要找路。這個尖波只有幾十微秒，但 30V 以上足夠打壞電晶體和 Arduino 的腳位。';
    }
    L.pick(root, ['沒有二極體', '加上 1N4007'], 0, function (i) { on = i; upd(); });
    out = L.out(root); upd();
  });

  // ---- 第 8 章：二極體的方向 ----
  L.def('diode', function (root) {
    L.title(root, '把二極體轉個方向，電流就過不去');
    var fig = root.appendChild(L.svg(480, 170)), out, rev = 0;
    function draw() {
      while (fig.firstChild) fig.removeChild(fig.firstChild);
      var V = v.get(), I = rev ? 0 : Math.max(0, (V - 0.7) / 220);
      var d = s('g', { transform: rev ? 'translate(200,40) scale(-1,1)' : 'translate(160,40)' }, s('polygon', { points: '10,-11 10,11 30,0', 'class': 'w', fill: I > 0 ? YEL : 'none' }), s('polyline', { points: '30,-11 30,11', 'class': 'w' }), s('polyline', { points: '0,0 10,0', 'class': 'w' }), s('polyline', { points: '30,0 40,0', 'class': 'w' }));
      L.add(fig, [L.wire([[60, 90], [60, 40], [160, 40]]), d, L.wire([[200, 40], [250, 40]]), L.res(250, 40, 100), L.wire([[350, 40], [420, 40], [420, 150], [60, 150], [60, 102]]), L.bat(60, 96),
        L.txt(84, 101, V + ' V', 'start'), L.txt(180, 78, rev ? '逆向' : '順向', 'middle', rev ? 't2 b' : 't3 b'), L.txt(300, 78, '220Ω'), L.flow([[60, 86], [60, 40], [420, 40], [420, 150], [60, 150], [60, 106]], I * 250)]);
      out.innerHTML = rev ? '<b>逆向：</b>二極體像一扇只能往一邊開的門，現在是從背面推，推不開。電流是 <b>0</b>，' + V + 'V 全部擋在二極體兩端。' :
        V <= 0.7 ? '<b>順向，但電壓不夠：</b>矽二極體要超過大約 <b>0.7V</b> 才開始導通。現在只有 ' + V + 'V，幾乎沒有電流。' :
          '<b>順向導通：</b>二極體自己吃掉大約 0.7V，剩下 ' + num(V - 0.7, 3) + 'V 在電阻上，電流 ＝ ' + num(V - 0.7, 3) + ' ÷ 220 ＝ <b>' + eng(I, 'A') + '</b>。';
    }
    L.pick(root, ['順向（箭頭順著電流）', '逆向（反過來接）'], 0, function (i) { rev = i; draw(); });
    var v = L.slider(root, '電源電壓', 0, 5, 0.1, 5, function (x) { return x + ' V'; }, draw);
    out = L.out(root); draw();
  });

  // ---- 第 8 章：LED 限流電阻 ----
  L.def('ledcalc', function (root) {
    L.title(root, '幫 LED 挑一顆限流電阻');
    var VS = [3.3, 5, 9, 12], LD = [['紅', 2.0, '#e5534b'], ['黃', 2.1, '#e5a50a'], ['綠', 2.2, '#3fa55b'], ['藍', 3.2, '#2f81f7'], ['白', 3.2, '#dfe7ee']], E12 = [10, 12, 15, 18, 22, 27, 33, 39, 47, 56, 68, 82], vi = 1, li = 0, out;
    var fig = root.appendChild(L.svg(480, 80));
    function upd() {
      while (fig.firstChild) fig.removeChild(fig.firstChild);
      var Vs = VS[vi], Vf = LD[li][1], I = c.get() / 1000, R = (Vs - Vf) / I, std = null;
      for (var dec = 1; dec <= 10000 && !std; dec *= 10) for (var k = 0; k < 12; k++) if (E12[k] * dec >= R - 1e-9) { std = E12[k] * dec; break; }
      var ok = Vs > Vf;
      L.add(fig, [L.txt(40, 46, Vs + ' V', 'middle', 'b'), L.wire([[70, 40], [130, 40]]), L.res(130, 40, 110), L.wire([[240, 40], [290, 40]]), L.led(290, 40, false, LD[li][2], ok ? I / 0.02 : 0), L.wire([[330, 40], [400, 40]]), L.txt(430, 46, 'GND'),
        L.txt(185, 72, ok ? eng(std, 'Ω') : '？', 'middle', 'b'), L.txt(310, 76, LD[li][0] + '光', 'middle', 'sm')]);
      out.innerHTML = ok ? 'R ＝ (電源 − LED 的電壓) ÷ 電流 ＝ (' + Vs + ' − ' + Vf + ') ÷ ' + num(I, 3) + ' ＝ <b>' + num(R, 3) + ' Ω</b>。買得到的電阻沒有這個數字，往上挑最接近的：<b>' + eng(std, 'Ω') + '</b>，實際電流會是 ' + eng((Vs - Vf) / std, 'A') + '。往上挑是因為電阻大一點只會暗一點，小一點卻可能超過電流。' :
        '<span class="warn">電壓不夠：</span>' + LD[li][0] + '光 LED 要大約 ' + Vf + 'V 才會亮，' + Vs + 'V 的電源推不動它。換高一點的電源，或換一顆紅光 LED。';
    }
    L.pick(root, VS.map(function (x) { return x + ' V'; }), 1, function (i) { vi = i; upd(); });
    L.pick(root, LD.map(function (x) { return x[0] + '光 ' + x[1] + 'V'; }), 0, function (i) { li = i; upd(); });
    var c = L.slider(root, '想要的電流', 2, 20, 1, 15, function (x) { return x + ' mA'; }, upd);
    out = L.out(root); upd();
  });

  // ---- 第 9 章：電晶體當開關 ----
  L.def('bjt', function (root) {
    L.title(root, '基極電阻要多大，電晶體才會完全打開');
    var LD = [['LED 20 mA', 0.02], ['繼電器 70 mA', 0.07], ['小馬達 200 mA', 0.2]], li = 2, hi = 1, out;
    var fig = root.appendChild(L.svg(480, 150));
    function bar(y, label, val, max, col, note) {
      return [L.txt(8, y + 14, label, 'start', 'sm'), s('rect', { x: 150, y: y, width: 250, height: 18, rx: 4, 'class': 'w' }), s('rect', { x: 150, y: y, width: 250 * Math.min(1, val / max), height: 18, rx: 4, fill: col }), L.txt(408, y + 14, note, 'start', 'sm b')];
    }
    function upd() {
      while (fig.firstChild) fig.removeChild(fig.firstChild);
      var RB = Number(num(Math.pow(10, r.get()), 2)), IB = hi ? (5 - 0.7) / RB : 0, want = LD[li][1], can = IB * 100, IC = Math.min(want, can), sat = IB >= want / 100 * 2;
      L.add(fig, [bar(14, '基極電流 I_B', IB, 0.02, BLU, eng(IB, 'A')), bar(58, '能推動的電流', can, 0.5, YEL, eng(can, 'A')), bar(102, '負載需要', want, 0.5, GRN, eng(want, 'A')),
        L.txt(150, 50, '（I_B × 100）', 'start', 'sm')]);
      out.innerHTML = !hi ? 'Arduino 腳位是 <b>LOW</b>：沒有基極電流，電晶體關著，負載不動。' :
        'I_B ＝ (5 − 0.7) ÷ ' + eng(RB, 'Ω') + ' ＝ <b>' + eng(IB, 'A') + '</b>。' + (can < want ? '<span class="warn">推不動：</span>放大 100 倍也只有 ' + eng(can, 'A') + '，負載要 ' + eng(want, 'A') + '。電晶體卡在半開，自己會發燙。把 R_B 換小。' :
          !sat ? '<span class="warn">勉強打開：</span>算起來剛好夠，但每顆電晶體的放大倍數不一樣。照書裡的規則，把需要的 I_B（' + eng(want / 100, 'A') + '）再乘 2 到 5 倍才保險，也就是至少 ' + eng(want / 50, 'A') + '。' :
            IB > 0.02 ? '<span class="warn">打開了，但基極電流太大：</span>Arduino 一支腳位建議不要超過 20 mA。R_B 換大一點。' : '<span class="ok">完全打開（飽和）：</span>需要的 I_B 是 ' + eng(want / 100, 'A') + '，現在給了它的 ' + num(IB / (want / 100), 2) + ' 倍，電晶體像一個關緊的開關，幾乎不發熱。');
    }
    L.pick(root, LD.map(function (x) { return x[0]; }), 2, function (i) { li = i; upd(); });
    L.pick(root, ['腳位 LOW', '腳位 HIGH'], 1, function (i) { hi = i; upd(); });
    var r = L.slider(root, '基極電阻 R_B', 2, 5, 0.01, 3, function (x) { return eng(Number(num(Math.pow(10, x), 2)), 'Ω'); }, upd);
    out = L.out(root); upd();
  });

  // ---- 第 10 章：把 PWM 濾成平的電壓 ----
  L.def('filter', function (root) {
    L.title(root, '用電阻和電容把方波抹平');
    var CS = [['100 nF（τ＝1 ms）', 1], ['1 µF（τ＝10 ms）', 10], ['10 µF（τ＝100 ms）', 100]], ci = 0, out, T = 2.04;
    var ch = L.chart(480, 220, { xr: [0, 3 * T], yr: [0, 5.6], xt: [[0, '0'], [T, '2 ms'], [2 * T, '4 ms'], [3 * T, '6 ms']], yt: [[0, '0V'], [2.5, '2.5V'], [5, '5V']] });
    root.appendChild(ch.el);
    function upd() {
      var D = d.get() / 100, tau = CS[ci][1], a = Math.exp(-D * T / tau), b = Math.exp(-(1 - D) * T / tau), vmax = 5 * (1 - a) / (1 - a * b), vmin = vmax * b, sq = [], o = [];
      for (var k = 0; k < 3; k++) {
        sq.push([k * T, 5], [k * T + D * T, 5], [k * T + D * T, 0], [(k + 1) * T, 0]);
        for (var i = 0; i <= 20; i++) { var t = D * T * i / 20; o.push([k * T + t, 5 + (vmin - 5) * Math.exp(-t / tau)]); }
        for (i = 0; i <= 20; i++) { t = (1 - D) * T * i / 20; o.push([k * T + D * T + t, vmax * Math.exp(-t / tau)]); }
      }
      ch.clear(); ch.line(sq, 'c4 dash'); ch.line([[0, 5 * D], [3 * T, 5 * D]], 'g dash'); ch.line(o, 'c1');
      out.innerHTML = '橘色虛線是 D9 的 PWM（占空比 ' + d.get() + '%），藍線是電容上的電壓。平均 ＝ 5 × ' + D + ' ＝ <b>' + num(5 * D, 3) + ' V</b>，上下晃動（漣波）大約 <b>' + eng(vmax - vmin, 'V') + '</b>。' +
        (vmax - vmin > 1 ? 'τ 和週期差不多，電容來得及充放，波形還是鋸齒。' : vmax - vmin > 0.1 ? 'τ 是週期的好幾倍，已經平很多了。' : 'τ 比週期大很多，幾乎是一條直線。代價是你改占空比之後，它要過一陣子才會到新的電壓。');
    }
    L.pick(root, CS.map(function (c) { return c[0]; }), 0, function (i) { ci = i; upd(); });
    var d = L.slider(root, '占空比', 5, 95, 5, 50, function (x) { return x + '%'; }, upd);
    out = L.out(root); upd();
  });

  // ---- 第 11 章：邏輯閘 ----
  L.def('gates', function (root) {
    L.title(root, '按 A 和 B，看每種閘的輸出');
    var G = [['AND', function (a, b) { return a & b; }, '兩個都是 1，輸出才是 1'], ['OR', function (a, b) { return a | b; }, '只要有一個是 1，輸出就是 1'], ['NOT', function (a) { return 1 - a; }, '把輸入反過來（只看 A）'],
      ['NAND', function (a, b) { return 1 - (a & b); }, 'AND 的結果再反過來'], ['XOR', function (a, b) { return a ^ b; }, '兩個不一樣，輸出才是 1']], gi = 0, A = 0, B = 0, out;
    var fig = root.appendChild(L.svg(480, 130)), tb = h('table');
    function upd() {
      while (fig.firstChild) fig.removeChild(fig.firstChild);
      var one = gi === 2, y = G[gi][1](A, B);
      L.add(fig, [L.wire([[70, one ? 65 : 40], [190, one ? 65 : 40]], A ? 'c2' : 'w'), one ? null : L.wire([[70, 90], [190, 90]], B ? 'c2' : 'w'), s('rect', { x: 190, y: 20, width: 110, height: 90, rx: 12, 'class': 'box' }),
        L.txt(245, 72, G[gi][0], 'middle', 'big'), L.wire([[300, 65], [390, 65]], y ? 'c2' : 'w'), s('circle', { cx: 415, cy: 65, r: 22, fill: y ? YEL : 'none', 'class': 'w' }), L.txt(415, 72, String(y), 'middle', 'b'),
        L.txt(60, (one ? 65 : 40) + 6, 'A ＝ ' + A, 'end'), one ? null : L.txt(60, 96, 'B ＝ ' + B, 'end')]);
      tb.innerHTML = '<tr><th>A</th>' + (one ? '' : '<th>B</th>') + '<th>輸出</th></tr>' + (one ? [[0], [1]] : [[0, 0], [0, 1], [1, 0], [1, 1]]).map(function (r) {
        var cur = r[0] === A && (one || r[1] === B);
        return '<tr' + (cur ? ' style="font-weight:700;background:rgba(229,165,10,.3)"' : '') + '><td>' + r.join('</td><td>') + '</td><td>' + G[gi][1](r[0], r[1]) + '</td></tr>';
      }).join('');
      out.innerHTML = '<b>' + G[gi][0] + '：</b>' + G[gi][2] + '。現在 A ＝ ' + A + (one ? '' : '、B ＝ ' + B) + '，輸出 ＝ <b>' + y + '</b>。';
    }
    L.pick(root, G.map(function (g) { return g[0]; }), 0, function (i) { gi = i; upd(); });
    L.button(root, '切換 A', function () { A = 1 - A; upd(); }); L.button(root, '切換 B', function () { B = 1 - B; upd(); });
    root.appendChild(tb); out = L.out(root); upd();
  });

  // ---- 第 11 章：上拉、下拉、浮接 ----
  L.def('pull', function (root) {
    L.title(root, '按鈕沒按的時候，腳位讀到什麼');
    var mode = 0, down = 0, out, big = h('p', { style: 'font-size:1.6em;font-weight:700;text-align:center;margin:6px 0' }), timer;
    function upd() {
      var v = mode === 0 ? (down ? 0 : 1) : mode === 1 ? (down ? 1 : 0) : (down ? 0 : (Math.random() < 0.5 ? 1 : 0));
      big.textContent = 'D2 讀到：' + (v ? 'HIGH' : 'LOW') + (mode === 2 && !down ? '？' : '');
      big.style.color = mode === 2 && !down ? RED : '';
      out.innerHTML = mode === 0 ? '<b>上拉：</b>沒按時電阻把腳位拉到 5V，讀到 HIGH；按下去腳位直接接 GND，讀到 LOW。所以「按下 ＝ LOW」，剛好和直覺相反。Arduino 的 <code>INPUT_PULLUP</code> 就是這種。' :
        mode === 1 ? '<b>下拉：</b>沒按時電阻把腳位拉到 GND，讀到 LOW；按下去腳位接到 5V，讀到 HIGH。「按下 ＝ HIGH」。' :
          down ? '<b>浮接，按著：</b>按下去時腳位接到 GND，讀到 LOW，這時候是正常的。' : '<span class="warn">浮接，沒按：</span>腳位什麼都沒接，像一根小天線，手靠近、旁邊有電線都會讓它亂跳。讀到的值不能信。';
    }
    L.pick(root, ['上拉電阻', '下拉電阻', '什麼都不加（浮接）'], 0, function (i) { mode = i; upd(); });
    L.pick(root, ['放開按鈕', '按住按鈕'], 0, function (i) { down = i; upd(); });
    root.appendChild(big); out = L.out(root); upd();
    timer = setInterval(function () { if (!document.body.contains(root)) return clearInterval(timer); if (mode === 2 && !down) upd(); }, 350);
  });

  // ---- 第 12 章：Blink 的 delay ----
  L.def('blink', function (root) {
    L.title(root, '把 delay 越調越小，LED 什麼時候看起來不閃了');
    var fig = root.appendChild(L.svg(480, 110)), lamp = s('circle', { cx: 60, cy: 55, r: 30, fill: RED, stroke: 'currentColor', 'stroke-width': 2 }), tl = s('g'), out, t0 = Date.now(), raf;
    L.add(fig, [lamp, tl]);
    function ms(x) { return Math.round(Math.pow(10, x)); }
    function upd() {
      var on = ms(a.get()), off = ms(b.get()), T = on + off, f = 1000 / T, p = [], x0 = 130, w = 330;
      for (var k = 0; k < 3; k++) p.push([x0 + w * k / 3, 30], [x0 + w * (k + on / T) / 3, 30], [x0 + w * (k + on / T) / 3, 80], [x0 + w * (k + 1) / 3, 80]);
      while (tl.firstChild) tl.removeChild(tl.firstChild);
      L.add(tl, [L.wire(p, 'c1'), L.txt(x0, 100, '0', 'middle', 'sm'), L.txt(x0 + w / 3, 100, T + ' ms', 'middle', 'sm'), L.txt(x0 + w, 20, 'HIGH', 'end', 'sm'), L.txt(x0 + w, 100, 'LOW', 'end', 'sm')]);
      out.innerHTML = '亮 ' + on + ' ms、滅 ' + off + ' ms，一個週期 ' + T + ' ms，也就是每秒閃 <b>' + num(f, 3) + ' 次</b>（' + num(f, 3) + ' Hz）。' +
        (f > 50 ? '<span class="ok">超過大約 50 Hz，眼睛跟不上，</span>看起來是一直亮著，只是比較暗：亮度大約是全亮的 ' + Math.round(100 * on / T) + '%。這就是第 14 章 PWM 調光的原理。' : f > 15 ? '看得出在抖，快要分不清楚一下一下了。' : '看得很清楚，一下亮一下滅。');
    }
    function tick() {
      if (!document.body.contains(root)) return;
      var on = ms(a.get()), off = ms(b.get()), T = on + off;
      lamp.style.opacity = T < 20 ? 0.15 + 0.85 * on / T : ((Date.now() - t0) % T < on ? 1 : 0.12);
      raf = requestAnimationFrame(tick);
    }
    var a = L.slider(root, '亮的 delay', 0, 3, 0.01, 2.7, function (x) { return ms(x) + ' ms'; }, upd);
    var b = L.slider(root, '滅的 delay', 0, 3, 0.01, 2.7, function (x) { return ms(x) + ' ms'; }, upd);
    out = L.out(root); upd(); tick();
  });

  // ---- 第 13 章：類比轉數位 ----
  L.def('adc', function (root) {
    L.title(root, '電壓怎麼變成 analogRead 的數字');
    var BS = [['8 位元', 8, 5], ['10 位元（UNO）', 10, 5], ['12 位元（ESP32，3.3V）', 12, 3.3]], bi = 1, out;
    var fig = root.appendChild(L.svg(480, 90));
    function upd() {
      while (fig.firstChild) fig.removeChild(fig.firstChild);
      var n = BS[bi][1], ref = BS[bi][2], V = Math.min(ref, v.get()), max = Math.pow(2, n) - 1, val = Math.min(max, Math.floor(V / ref * Math.pow(2, n))), step = ref / Math.pow(2, n);
      L.add(fig, [s('rect', { x: 40, y: 30, width: 400, height: 22, rx: 4, 'class': 'w' }), s('rect', { x: 40, y: 30, width: 400 * val / max, height: 22, rx: 4, fill: BLU }),
        L.txt(40, 20, '0', 'middle', 'sm'), L.txt(440, 20, String(max), 'middle', 'sm'), L.txt(40, 74, '0 V', 'middle', 'sm'), L.txt(440, 74, ref + ' V', 'middle', 'sm'),
        L.txt(Math.max(70, Math.min(410, 40 + 400 * val / max)), 80, '讀到 ' + val, 'middle', 'b t1')]);
      out.innerHTML = n + ' 位元把 0～' + ref + 'V 切成 2 的 ' + n + ' 次方 ＝ <b>' + (max + 1) + ' 格</b>，每格 ' + ref + ' ÷ ' + (max + 1) + ' ＝ <b>' + eng(step, 'V') + '</b>。' + num(V, 3) + 'V 落在第 <b>' + val + '</b> 格，所以 analogRead 回傳 ' + val + '。' +
        (v.get() > ref ? '<span class="warn">超過 ' + ref + 'V 了：</span>讀值卡在最大，而且 ESP32 的腳位會被打壞。' : '反過來算：電壓 ≈ ' + val + ' × ' + eng(step, 'V') + ' ＝ ' + num(val * step, 3) + 'V，比真正的值少不到一格。');
    }
    L.pick(root, BS.map(function (b) { return b[0]; }), 1, function (i) { bi = i; upd(); });
    var v = L.slider(root, '輸入電壓', 0, 5, 0.01, 2.5, function (x) { return x.toFixed(2) + ' V'; }, upd);
    out = L.out(root); upd();
  });

  // ---- 第 14 章：PWM 占空比 ----
  L.def('pwm', function (root) {
    L.title(root, '改 analogWrite 的數字，看波形和亮度');
    var fig = root.appendChild(L.svg(480, 150)), out;
    function upd() {
      while (fig.firstChild) fig.removeChild(fig.firstChild);
      var n = v.get(), D = n / 255, p = [], x0 = 110, w = 350;
      for (var k = 0; k < 4; k++) {
        if (D > 0) p.push([x0 + w * k / 4, 30], [x0 + w * (k + D) / 4, 30]);
        if (D < 1) p.push([x0 + w * (k + D) / 4, 110], [x0 + w * (k + 1) / 4, 110]);
      }
      L.add(fig, [s('circle', { cx: 50, cy: 70, r: 30, fill: RED, opacity: 0.08 + 0.92 * D, stroke: 'currentColor', 'stroke-width': 2 }), L.wire([[x0, 30 + 80 * (1 - D)], [x0 + w, 30 + 80 * (1 - D)]], 'c3 dash'), L.wire(p, 'c1'),
        L.txt(x0 - 6, 35, '5V', 'end', 'sm'), L.txt(x0 - 6, 115, '0V', 'end', 'sm'), L.txt(x0 + w, 138, '一個週期約 2 ms', 'end', 'sm'), L.txt(x0 + 6, 30 + 80 * (1 - D) - 6, '平均 ' + num(5 * D, 3) + 'V', 'start', 'sm t3')]);
      out.innerHTML = '<code>analogWrite(9, ' + n + ')</code>：占空比 ＝ ' + n + ' ÷ 255 ＝ <b>' + Math.round(D * 100) + '%</b>，平均電壓 ＝ 5 × ' + num(D, 3) + ' ＝ <b>' + num(5 * D, 3) + ' V</b>。' +
        (n === 0 ? '一直是 LOW，LED 全暗。' : n === 255 ? '一直是 HIGH，LED 全亮。' : '腳位其實只有 5V 和 0V 兩種電壓，是 HIGH 佔的時間比例讓 LED 看起來比較亮或比較暗。');
    }
    var v = L.slider(root, 'analogWrite 的值', 0, 255, 1, 64, function (x) { return String(x); }, upd);
    out = L.out(root); upd();
  });

  // ---- 第 14 章：伺服馬達的脈寬 ----
  L.def('servo', function (root) {
    L.title(root, '脈波多寬，搖臂就轉到幾度');
    var fig = root.appendChild(L.svg(480, 170)), out;
    function upd() {
      while (fig.firstChild) fig.removeChild(fig.firstChild);
      var a = v.get(), ms = 0.5 + a / 180 * 2, x0 = 200, w = 260, rad = (180 - a) * Math.PI / 180, cx = 95, cy = 120;
      L.add(fig, [s('rect', { x: 45, y: 110, width: 100, height: 46, rx: 6, 'class': 'box' }), s('path', { d: 'M35 120A60 60 0 0 1 155 120', 'class': 'g' }), L.wire([[cx, cy], [cx + 62 * Math.cos(rad), cy - 62 * Math.sin(rad)]], 'c2'),
        s('circle', { cx: cx, cy: cy, r: 8, 'class': 'f' }), L.txt(cx, 148, a + '°', 'middle', 'b'), L.txt(28, 126, '0°', 'end', 'sm'), L.txt(162, 126, '180°', 'start', 'sm'),
        L.wire([[x0, 110], [x0 + 12, 110], [x0 + 12, 40], [x0 + 12 + ms / 3 * w * 0.45, 40], [x0 + 12 + ms / 3 * w * 0.45, 110], [x0 + w, 110]], 'c1'),
        L.txt(x0 + 12, 30, num(ms, 3) + ' ms', 'start', 'b t1'), L.txt(x0 - 6, 45, '5V', 'end', 'sm'), L.txt(x0 - 6, 115, '0V', 'end', 'sm'), L.txt(x0 + w, 150, '每 20 ms 重複一次', 'end', 'sm')]);
      out.innerHTML = '角度 ' + a + '°：脈寬 ＝ 0.5 ＋ ' + a + ' ÷ 180 × 2 ＝ <b>' + num(ms, 3) + ' ms</b>。伺服馬達不看占空比，只量每個脈波有多寬：0.5 ms 是 0°，1.5 ms 是 90°，2.5 ms 是 180°。';
    }
    var v = L.slider(root, '角度', 0, 180, 5, 90, function (x) { return x + '°'; }, upd);
    out = L.out(root); upd();
  });

  // ---- 第 15 章：UART 一個字元怎麼送 ----
  L.def('uart', function (root) {
    L.title(root, '打一個字，看 TX 線上送出什麼');
    var inp = h('input', { type: 'text', maxlength: 1, value: 'H', size: 3, 'aria-label': '要送的字元', style: 'font-size:1.3em;text-align:center;width:3em' }), fig, out;
    root.appendChild(h('p', {}, '要送的字元：', inp, '（英文字母、數字或符號）'));
    fig = root.appendChild(L.svg(480, 130)); out = L.out(root);
    function upd() {
      while (fig.firstChild) fig.removeChild(fig.firstChild);
      var c = inp.value.charCodeAt(0);
      if (!(c >= 32 && c < 127)) { out.innerHTML = '請輸入一個英文字母、數字或符號（一個位元組就能表示的字）。'; return; }
      var bits = [1, 0], names = ['閒置', '起始'], p = [], w = 38, x0 = 12;
      for (var i = 0; i < 8; i++) { bits.push((c >> i) & 1); names.push('b' + i); }
      bits.push(1, 1); names.push('停止', '閒置');
      bits.forEach(function (b, k) {
        p.push([x0 + k * w, b ? 50 : 100], [x0 + (k + 1) * w, b ? 50 : 100]);
        fig.appendChild(L.txt(x0 + (k + 0.5) * w, 20, names[k], 'middle', 'sm'));
        if (k > 0 && k < 11) fig.appendChild(L.txt(x0 + (k + 0.5) * w, 40, String(b), 'middle', 'b'));
      });
      fig.appendChild(L.wire(p, 'c1')); fig.appendChild(L.txt(x0, 124, '時間 →', 'start', 'sm'));
      var bin = ('00000000' + c.toString(2)).slice(-8);
      out.innerHTML = '「' + inp.value.replace(/[<&]/g, '') + '」的編碼是 <b>' + c + '</b>（0x' + c.toString(16).toUpperCase() + '），二進位 <b>' + bin.slice(0, 4) + ' ' + bin.slice(4) + '</b>。UART 先送一個 LOW 的起始位元，再從<b>最低位 b0</b> 開始送八個資料位元，最後用 HIGH 的停止位元收尾，所以線上的順序是二進位倒過來讀：' + bin.split('').reverse().join('') + '。';
    }
    inp.addEventListener('input', upd); upd();
  });

  // ---- 第 16 章：5V 訊號接 3.3V 的板子 ----
  L.def('level', function (root) {
    L.title(root, '用兩顆電阻把 5V 訊號降到 ESP32 吃得下');
    var RS = [1000, 2200, 4700, 10000, 20000], out;
    function upd() {
      var R1 = RS[a.get()], R2 = RS[b.get()], v = 5 * R2 / (R1 + R2);
      out.innerHTML = 'ESP32 腳位上的電壓 ＝ 5 × ' + eng(R2, 'Ω') + ' ÷ (' + eng(R1, 'Ω') + ' ＋ ' + eng(R2, 'Ω') + ') ＝ <b>' + num(v, 3) + ' V</b>。' +
        (v > 3.3 ? '<span class="warn">超過 3.3V，會傷到 ESP32。</span>把 R1 換大，或把 R2 換小。' : v < 2.5 ? '<span class="warn">安全，但偏低：</span>ESP32 要大約 2.5V 以上才穩穩當作 HIGH，這樣可能讀錯。' : '<span class="ok">安全，而且夠高，</span>ESP32 會把它當作 HIGH。');
    }
    var a = L.slider(root, 'R1（接 5V 訊號）', 0, 4, 1, 3, function (x) { return eng(RS[x], 'Ω'); }, upd);
    var b = L.slider(root, 'R2（接 GND）', 0, 4, 1, 3, function (x) { return eng(RS[x], 'Ω'); }, upd);
    out = L.out(root); upd();
  });
})();
