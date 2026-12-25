// 《自己做聲音》的互動元件。底層在 theme/lab-core.js。聲音用瀏覽器內建的 Web Audio 即時合成，音量固定在小聲，輸出前有限幅。
(function () {
  var L = Lab, h = L.h, s = L.s;
  var RED = '#e5534b', GRN = '#3fa55b', BLU = '#2f81f7', YEL = '#e5a50a', GRY = '#8b949e', ORG = '#d9822b', PUR = '#8250df';
  function clear(e) { while (e.firstChild) e.removeChild(e.firstChild); }
  function f1(v) { var t = Math.abs(v) >= 100 ? String(Math.round(v)) : Math.abs(v) >= 10 ? v.toFixed(1) : v.toFixed(2); return t.indexOf('.') >= 0 ? t.replace(/\.?0+$/, '') : t; }
  function big(n) { return String(Math.round(n)).replace(/\B(?=(\d{3})+(?!\d))/g, ','); }
  var NOTE = ['C', 'C♯', 'D', 'D♯', 'E', 'F', 'F♯', 'G', 'G♯', 'A', 'A♯', 'B'], SOLF = { 0: 'Do', 2: 'Re', 4: 'Mi', 5: 'Fa', 7: 'Sol', 9: 'La', 11: 'Si' }, JIAN = { 0: '1', 2: '2', 4: '3', 5: '4', 7: '5', 9: '6', 11: '7' }, WH = [0, 2, 4, 5, 7, 9, 11];
  function nm(m) { return NOTE[((m % 12) + 12) % 12] + (Math.floor(m / 12) - 1); }
  function hz(m) { return 440 * Math.pow(2, (m - 69) / 12); }
  var HINT = '<br><span class="lab-note">聽不到聲音？先確認手機不是靜音模式、音量有打開（戴耳機的話先調小聲）。這些聲音是瀏覽器即時合成的，和真的樂器不一樣。</span>';

  // ---- 聲音 ----
  var AC = null, OUT = null;
  function ctx() {
    try {
      if (!AC) { var C = window.AudioContext || window.webkitAudioContext; if (!C) return null; AC = new C(); OUT = AC.createGain(); OUT.gain.value = 0.6; var cp = AC.createDynamicsCompressor(); cp.threshold.value = -14; cp.ratio.value = 8; OUT.connect(cp); cp.connect(AC.destination); }
      if (AC.state === 'suspended' && AC.resume) AC.resume(); return AC;
    } catch (e) { return null; }
  }
  // 一個音：f 頻率、t 開始時間（省略＝現在）、dur 按住幾秒；o = {type, cutoff, q, ftype, sweep, a, d, s, r, gain, lfo:{to,rate,depth}, fm:{ratio,index}}
  function voice(f, t, dur, o, dest) {
    var a = ctx(); if (!a) return false; o = o || {};
    try {
      t = t || a.currentTime + 0.02;
      var osc = a.createOscillator(), amp = a.createGain(), last = osc, fl = null, A = o.a == null ? 0.01 : Math.max(0.003, o.a), D = o.d == null ? 0.12 : Math.max(0.01, o.d), S = o.s == null ? 0.7 : o.s, R = o.r == null ? 0.1 : Math.max(0.02, o.r), pk = o.gain == null ? 0.2 : o.gain, hold = Math.max(dur, A + 0.01), end = t + hold + R * 3 + 0.05;
      osc.type = o.type || 'sawtooth'; osc.frequency.setValueAtTime(f, t);
      if (o.cutoff) { fl = a.createBiquadFilter(); fl.type = o.ftype || 'lowpass'; fl.frequency.setValueAtTime(o.cutoff, t); fl.Q.value = o.q == null ? 1 : o.q; if (o.sweep) fl.frequency.exponentialRampToValueAtTime(o.sweep, t + hold); last.connect(fl); last = fl; }
      if (o.lfo) {
        var lf = a.createOscillator(), lg = a.createGain(); lf.frequency.value = o.lfo.rate; lg.gain.value = o.lfo.depth; lf.connect(lg);
        if (o.lfo.to === 'pitch') lg.connect(osc.detune); else if (o.lfo.to === 'cutoff' && fl) lg.connect(fl.detune);
        else if (o.lfo.to === 'amp') { var tr = a.createGain(); tr.gain.value = 1 - o.lfo.depth / 2; lg.gain.value = o.lfo.depth / 2; lg.connect(tr.gain); last.connect(tr); last = tr; }
        lf.start(t); lf.stop(end);
      }
      if (o.fm) { var mo = a.createOscillator(), mg = a.createGain(); mo.frequency.value = f * o.fm.ratio; mg.gain.value = o.fm.index * f * o.fm.ratio; mo.connect(mg); mg.connect(osc.frequency); mo.start(t); mo.stop(end); }
      amp.gain.setValueAtTime(0, t); amp.gain.linearRampToValueAtTime(pk, t + A); amp.gain.setTargetAtTime(pk * S, t + A, D / 3); amp.gain.setTargetAtTime(0, t + hold, R / 3);
      last.connect(amp); amp.connect(dest || OUT); osc.start(t); osc.stop(end);
      return true;
    } catch (e) { return false; }
  }
  function drum(kind, t) {     // 0 大鼓 1 小鼓 2 鈸
    var a = ctx(); if (!a) return;
    try {
      t = t || a.currentTime + 0.01; var g = a.createGain(); g.connect(OUT);
      if (kind === 0) {
        var o = a.createOscillator(); o.frequency.setValueAtTime(150, t); o.frequency.exponentialRampToValueAtTime(50, t + 0.12);
        g.gain.setValueAtTime(0.5, t); g.gain.exponentialRampToValueAtTime(0.001, t + 0.2); o.connect(g); o.start(t); o.stop(t + 0.22);
      } else {
        var len = kind === 1 ? 0.14 : 0.04, buf = a.createBuffer(1, Math.floor(a.sampleRate * len), a.sampleRate), d = buf.getChannelData(0);
        for (var i = 0; i < d.length; i++) d[i] = (Math.random() * 2 - 1) * (1 - i / d.length);
        var src = a.createBufferSource(), fl = a.createBiquadFilter(); src.buffer = buf; fl.type = 'highpass'; fl.frequency.value = kind === 1 ? 1200 : 6000;
        g.gain.value = kind === 1 ? 0.22 : 0.09; src.connect(fl); fl.connect(g); src.start(t);
      }
    } catch (e) { }
  }
  function now() { var a = ctx(); return a ? a.currentTime + 0.03 : 0; }
  var TONES = [{ type: 'sawtooth', cutoff: 2600, q: 1, a: 0.01, d: 0.15, s: 0.6, r: 0.12 }, { type: 'triangle', a: 0.02, d: 0.2, s: 0.7, r: 0.2 }, { type: 'square', cutoff: 3000, a: 0.005, d: 0.08, s: 0.5, r: 0.06 }];
  function tone(i, extra) { var o = {}, k; for (k in TONES[i]) o[k] = TONES[i][k]; for (k in extra || {}) o[k] = extra[k]; return o; }
  // 一個循環播放器：每 stepSec() 秒呼叫 fn(step)
  function looper(root, btn, n, stepSec, fn, after) {
    var timer = null, st = -1;
    function tick() { if (!document.body.contains(root)) { clearInterval(timer); timer = null; return; } st = (st + 1) % n(); fn(st, now()); after && after(st); }
    var me = { on: function () { return !!timer; }, step: function () { return st; },
      stop: function () { if (timer) clearInterval(timer); timer = null; st = -1; btn.textContent = '▶ 播放'; after && after(-1); },
      start: function () { ctx(); me.stop(); btn.textContent = '■ 停止'; timer = setInterval(tick, stepSec() * 1000); tick(); },
      toggle: function () { if (timer) me.stop(); else me.start(); }, restart: function () { if (timer) me.start(); } };
    return me;
  }

  // ---- 畫鍵盤和格子 ----
  // 從 MIDI m0（白鍵）起畫 nw 個白鍵；marks = {midi: 顏色}；tap(midi)
  function keyboard(svg, m0, nw, W, H, marks, tap, lab) {
    var ww = W / nw, wh = [], m = m0, i;
    while (wh.length < nw) { if (WH.indexOf(m % 12) >= 0) wh.push(m); m++; }
    function key(mm, x, w, ht, black) {
      var c = marks && marks[mm], e = s('rect', { x: x, y: 2, width: w, height: ht, rx: 3, fill: c || (black ? '#24292f' : '#ffffff'), stroke: '#24292f', 'stroke-width': 1.4, role: 'button', tabindex: 0, 'aria-label': nm(mm), style: 'cursor:pointer' });
      e.addEventListener('click', function () { tap && tap(mm); }); svg.appendChild(e);
      if (!black && (c || lab)) svg.appendChild(s('text', { x: x + w / 2, y: ht - 8, 'text-anchor': 'middle', style: 'fill:#24292f;font-size:' + Math.min(19, ww * 0.5).toFixed(1) + 'px;font-weight:' + (c ? 700 : 400), 'pointer-events': 'none', text: NOTE[mm % 12] }));
      if (black && c) svg.appendChild(s('text', { x: x + w / 2, y: ht - 6, 'text-anchor': 'middle', style: 'fill:#24292f;font-size:' + Math.min(13, ww * 0.34).toFixed(1) + 'px;font-weight:700', 'pointer-events': 'none', text: NOTE[mm % 12] }));
    }
    for (i = 0; i < nw; i++) key(wh[i], i * ww + 1, ww - 2, H - 4, false);
    for (i = 0; i < nw - 1; i++) if (wh[i + 1] - wh[i] === 2) key(wh[i] + 1, (i + 1) * ww - ww * 0.3, ww * 0.6, (H - 4) * 0.62, true);
  }
  // 格子：o = {x0,y0,cw,ch,cols,rows,names[],fill(r,c),dot(r,c),tap(r,c),hi}
  function grid(svg, o) {
    for (var r = 0; r < o.rows; r++) {
      svg.appendChild(L.txt(o.x0 - 6, o.y0 + r * o.ch + o.ch / 2 + 4, o.names[r], 'end', 'sm b'));
      for (var c = 0; c < o.cols; c++) (function (r, c) {
        var v = o.fill(r, c), e = s('rect', { x: o.x0 + c * o.cw + 2, y: o.y0 + r * o.ch + 2, width: o.cw - 4, height: o.ch - 4, rx: 5, fill: v || 'none', 'fill-opacity': v ? 0.92 : 1, stroke: c === o.hi ? '#1a7f37' : 'currentColor', 'stroke-opacity': c === o.hi ? 1 : (o.shade && o.shade(c) ? 0.55 : 0.3), 'stroke-width': c === o.hi ? 3 : 1.4, role: 'button', tabindex: 0, 'aria-label': o.names[r] + ' 第 ' + (c + 1) + ' 格', 'pointer-events': 'all', style: 'cursor:pointer' });
        e.addEventListener('click', function () { o.tap(r, c); }); svg.appendChild(e);
        if (o.dot && o.dot(r, c)) svg.appendChild(s('circle', { cx: o.x0 + c * o.cw + o.cw / 2, cy: o.y0 + r * o.ch + o.ch / 2, r: 3, fill: v ? '#ffffff' : GRY, 'pointer-events': 'none' }));
      })(r, c);
    }
  }
  function card(root) { return root.appendChild(h('div', { style: 'background:#fff;color:#1f2328;border:1px solid #d0d7de;border-radius:10px;padding:10px 12px;margin:8px 0;line-height:1.7;word-break:break-all' })); }

  // ---- 第 1 章：鍵盤 ----
  L.def('keys', function (root) {
    L.title(root, '點一個鍵：它叫什麼名字、多少赫茲？');
    var svg = root.appendChild(L.svg(480, 150)), oct = 0, cur = 60, prev = null, out;
    function draw() { clear(svg); var mk = {}; mk[cur] = YEL; keyboard(svg, 60 + oct * 12, 10, 480, 150, mk, function (m) { prev = cur; cur = m; voice(hz(m), 0, 0.5, tone(1, { gain: 0.25 })); draw(); info(); }, true); }
    function info() {
      var pc = cur % 12, white = WH.indexOf(pc) >= 0, d = prev == null ? null : cur - prev;
      out.innerHTML = '<b>' + nm(cur) + '</b>' + (white ? '：唱名 <b>' + SOLF[pc] + '</b>，簡譜 <b>' + JIAN[pc] + '</b>（把 C 當作 Do 的時候）' : '：黑鍵。它也可以叫 <b>' + NOTE[(pc + 1) % 12] + '♭</b>——比左邊的白鍵高半音，比右邊的白鍵低半音') + '。<br>頻率 <b>' + f1(hz(cur)) + '</b> 赫茲；MIDI 編號 <b>' + cur + '</b>。' +
        (d == null ? '' : '<br>和上一個音（' + nm(prev) + '）差 <b>' + Math.abs(d) + '</b> 個半音' + (Math.abs(d) === 12 ? '——剛好一個<b>八度</b>，頻率是 ' + (d > 0 ? '2 倍' : '一半') + '，所以名字一樣。' : Math.abs(d) === 7 ? '（五度）。' : Math.abs(d) === 0 ? '（同一個音）。' : '。')) +
        '<br>相鄰的兩個鍵（不管黑白）差一個<b>半音</b>，頻率差大約 6%。注意 E 和 F、B 和 C 之間沒有黑鍵：它們本來就只差半音。' + HINT;
    }
    L.pick(root, ['低八度', '中間', '高八度'], 1, function (i) { var k = i - 1; cur += (k - oct) * 12; if (prev != null) prev += (k - oct) * 12; oct = k; draw(); info(); });
    out = L.out(root); draw(); info();
  });

  // ---- 第 2 章：五線譜 ----
  L.def('staff', function (root) {
    L.title(root, '把音符上下移動：它在五線譜的哪裡？簡譜怎麼寫？');
    var svg = root.appendChild(L.svg(480, 170)), ST = [60, 62, 64, 65, 67, 69, 71, 72, 74, 76, 77, 79, 81], quiz = false, out, ch;
    function draw() {
      clear(svg); var st = A.get(), y0 = 45, g = 14, i, y = y0 + 5 * g - st * g / 2, x = 270, up = st < 6;
      for (i = 0; i < 5; i++) svg.appendChild(s('line', { x1: 40, y1: y0 + i * g, x2: 440, y2: y0 + i * g, stroke: 'currentColor', 'stroke-width': 1.3 }));
      var P = function (a, b) { return (52 + a * 1.4).toFixed(1) + ' ' + (y0 + b * 1.4).toFixed(1); };
      svg.appendChild(s('path', { d: 'M ' + P(13, 30) + ' C ' + P(13, 24) + ' ' + P(21, 23) + ' ' + P(22, 31) + ' C ' + P(23, 39) + ' ' + P(13, 43) + ' ' + P(8, 39) + ' C ' + P(1, 33) + ' ' + P(4, 21) + ' ' + P(11, 13) + ' C ' + P(18, 5) + ' ' + P(21, -5) + ' ' + P(17, -13) + ' C ' + P(15, -16) + ' ' + P(12, -12) + ' ' + P(11, -5) + ' L ' + P(16, 47) + ' C ' + P(17, 55) + ' ' + P(9, 57) + ' ' + P(7, 52), fill: 'none', stroke: 'currentColor', 'stroke-width': 3, 'stroke-linecap': 'round' }));
      if (st === 0 || st === 12) svg.appendChild(s('line', { x1: x - 16, y1: y, x2: x + 16, y2: y, stroke: 'currentColor', 'stroke-width': 1.3 }));
      svg.appendChild(s('ellipse', { cx: x, cy: y, rx: 9.5, ry: 6.6, transform: 'rotate(-20 ' + x + ' ' + y + ')', fill: RED }));
      svg.appendChild(s('line', { x1: up ? x + 8.6 : x - 8.6, y1: y, x2: up ? x + 8.6 : x - 8.6, y2: up ? y - 44 : y + 44, stroke: RED, 'stroke-width': 2.2 }));
    }
    function where(st) { var n = st - 2; return st === 0 ? '下面加的短線上' : st === 12 ? '上面加的短線上' : st === 1 ? '第一條線的下面' : st === 11 ? '第五條線的上面' : n % 2 === 0 ? '第 ' + (n / 2 + 1) + ' 條線上（由下往上數）' : '第 ' + ((n + 1) / 2) + ' 間（第 ' + ((n + 1) / 2) + ' 和第 ' + ((n + 1) / 2 + 1) + ' 條線之間）'; }
    function info() {
      var st = A.get(), m = ST[st], pc = m % 12;
      if (quiz) { out.innerHTML = '這個音在' + where(st) + '。它是哪一個音？選下面的字母。'; return; }
      out.innerHTML = '在' + where(st) + '：<b>' + nm(m) + '</b>，唱名 <b>' + SOLF[pc] + '</b>，簡譜 <b>' + JIAN[pc] + '</b>' + (st >= 7 ? '（上面加一個點，表示高八度）' : '') + '。<br>每往上移一格（線 → 間 → 線），就是下一個音名：C D E F G A B，然後又是 C。<br>記位置的口訣：五條<b>線</b>由下往上是 E G B D F；四個<b>間</b>是 F A C E。高音譜號那個捲起來的圈，圈住的是第二條線——那條線就是 G，所以它也叫 G 譜號。' + HINT;
    }
    var A = L.slider(root, '音符的位置', 0, 12, 1, 4, function (v) { return quiz ? '？' : nm(ST[v]); }, function () { draw(); if (!quiz) voice(hz(ST[A.get()]), 0, 0.4, tone(1, { gain: 0.25 })); info(); });
    L.button(root, '▶ 聽這個音', function () { voice(hz(ST[A.get()]), 0, 0.6, tone(1, { gain: 0.25 })); });
    L.button(root, '考我', function () { quiz = true; A.set(Math.floor(Math.random() * 13)); draw(); info(); });
    ch = root.appendChild(h('div', { 'class': 'lab-btns' }));
    ['C', 'D', 'E', 'F', 'G', 'A', 'B'].forEach(function (t) {
      ch.appendChild(h('button', { type: 'button', text: t, onclick: function () {
        var m = ST[A.get()], ok = NOTE[m % 12] === t; if (!quiz) { out.innerHTML = '先按「考我」出一題。'; return; }
        quiz = false; A.set(A.get()); voice(hz(m), 0, 0.5, tone(1, { gain: 0.25 })); info(); out.innerHTML = (ok ? '<span class="ok">對。</span>' : '<span class="warn">不是 ' + t + '。</span>') + out.innerHTML;
      } }));
    });
    out = L.out(root); draw(); info();
  });

  // ---- 第 3 章：填滿一個小節 ----
  L.def('durations', function (root) {
    L.title(root, '用不同長短的音符，把一個小節剛好填滿');
    var fig = root.appendChild(h('div', { style: 'display:flex;height:44px;border:2px solid currentColor;border-radius:8px;overflow:hidden;margin:8px 0;font-weight:700;font-size:13px;color:#1f2328' })), bar = [], per = 4, out, msg = '';
    var KIND = [['全音符', 4, 0, '#ddf4ff'], ['二分', 2, 0, '#dafbe1'], ['附點四分', 1.5, 0, '#ffe2b8'], ['四分', 1, 0, '#fff8c5'], ['八分', 0.5, 0, '#ffd8d3'], ['四分休止', 1, 1, '#eaeef2']];
    function used() { return bar.reduce(function (a, k) { return a + KIND[k][1]; }, 0); }
    function draw() {
      clear(fig); bar.forEach(function (k) { fig.appendChild(h('div', { style: 'flex:' + KIND[k][1] + ';background:' + KIND[k][3] + ';display:flex;align-items:center;justify-content:center;border-right:1px solid #57606a;overflow:hidden;white-space:nowrap', text: KIND[k][2] ? '休' : (KIND[k][1] >= 1 ? KIND[k][1] + '' : '½') })); });
      var rest = per - used(); if (rest > 0) fig.appendChild(h('div', { style: 'flex:' + rest + ';background:transparent' }));
      out.innerHTML = '這是 <b>' + per + '/4 拍</b>：一小節 ' + per + ' 拍，四分音符算一拍。已經用了 <b>' + used() + '</b> 拍，' + (rest === 0 ? '<span class="ok">剛好填滿。</span>按播放聽聽看；再按「清空」換一種填法。' : '還剩 <b>' + rest + '</b> 拍。') + (msg ? '<br><span class="warn">' + msg + '</span>' : '') +
        '<br>格子裡的數字是幾拍。<b>附點</b>是「再加自己的一半」：附點四分音符 ＝ 1 ＋ ½ ＝ 1.5 拍，後面通常接一個八分音符把拍子補齊。休止符也佔時間——安靜也是節奏的一部分。<br><span class="lab-note">播放時「滴」的聲音是拍子，有音高的聲音是你排的音符。</span>'; msg = '';
    }
    var kb = root.appendChild(h('div', { 'class': 'lab-btns' }));
    KIND.forEach(function (k, i) { if (i === 0) return; kb.appendChild(h('button', { type: 'button', text: '＋' + k[0], onclick: function () { if (used() + k[1] > per) msg = '放不下：這個小節只剩 ' + (per - used()) + ' 拍，' + k[0] + '要 ' + k[1] + ' 拍。'; else bar.push(i); draw(); } })); });
    kb.appendChild(h('button', { type: 'button', text: '＋全音符', onclick: function () { if (used() + 4 > per) msg = '放不下：全音符要 4 拍。'; else bar.push(0); draw(); } }));
    L.pick(root, ['4/4 拍', '3/4 拍'], 0, function (i) { per = i ? 3 : 4; bar = []; draw(); });
    L.button(root, '▶ 播放', function () {
      var t = now(), b = 0.5, i; if (!t) return;
      for (i = 0; i < per; i++) drum(2, t + i * b);
      bar.reduce(function (acc, k) { if (!KIND[k][2]) voice(hz(67), t + acc * b, KIND[k][1] * b * 0.9, tone(1, { gain: 0.22 })); return acc + KIND[k][1]; }, 0);
    });
    L.button(root, '退一步', function () { bar.pop(); draw(); });
    L.button(root, '清空', function () { bar = []; draw(); });
    out = L.out(root); bar = [3, 3, 1]; draw();
  });

  // ---- 第 4 章：音階 ----
  L.def('scale2', function (root) {
    L.title(root, '選一個主音和一種音階：鍵盤上是哪幾個鍵？');
    var svg = root.appendChild(L.svg(480, 130)), ty = 0, out;
    var SC = [['大調', [2, 2, 1, 2, 2, 2, 1]], ['自然小調', [2, 1, 2, 2, 1, 2, 2]], ['大調五聲', [2, 2, 3, 2, 3]], ['小調五聲', [3, 2, 2, 3, 2]]];
    function notes() { var m = 60 + A.get(), r = [m]; SC[ty][1].forEach(function (d) { m += d; r.push(m); }); return r; }
    function upd() {
      var ns = notes(), mk = {}, blk = 0; ns.forEach(function (m, i) { mk[m] = i === 0 || i === ns.length - 1 ? YEL : '#9bd0ff'; });
      ns.slice(0, -1).forEach(function (m) { if (WH.indexOf(m % 12) < 0) blk++; });
      clear(svg); keyboard(svg, 60, 14, 480, 130, mk, function (m) { voice(hz(m), 0, 0.4, tone(1, { gain: 0.22 })); });
      var t = A.get(), rel = ty === 0 ? NOTE[(t + 9) % 12] + ' 小調' : ty === 1 ? NOTE[(t + 3) % 12] + ' 大調' : '';
      out.innerHTML = '<b>' + NOTE[t] + ' ' + SC[ty][0] + '</b>：' + ns.map(function (m) { return NOTE[m % 12]; }).join(' – ') + '。<br>相鄰兩個音的距離：<b>' + SC[ty][1].map(function (d) { return d === 1 ? '半' : d === 2 ? '全' : '全＋半'; }).join('、') + '</b>。用到 <b>' + blk + '</b> 個黑鍵。' +
        (ty === 0 ? '<br>不管從哪個音開始，只要照「全全半全全全半」走，聽起來都是 Do Re Mi Fa Sol La Si Do——這就是<b>移調</b>。' : ty === 1 ? '<br>小調的第三個音比大調低半音，這是它聽起來比較暗的主要原因。' : '<br>五聲音階把大調（或小調）裡兩個形成半音的音拿掉了，剩下的五個音怎麼組合都不太會「撞」，所以很適合即興。很多民謠只用這五個音。') +
        (rel ? '<br>和它用同一組音的是 <b>' + rel + '</b>（關係調）：同樣的七個音，只是把另一個音當成家。' : '') +
        '<br><span class="lab-note">這裡的黑鍵一律寫成升記號；實際的樂譜會依調號寫成升或降（例如 F 大調的 A♯ 要寫成 B♭）。</span>';
    }
    var A = L.slider(root, '主音', 0, 11, 1, 0, function (v) { return NOTE[v]; }, upd);
    L.pick(root, SC.map(function (x) { return x[0]; }), 0, function (i) { ty = i; upd(); });
    L.button(root, '▶ 上行', function () { var t = now(); notes().forEach(function (m, i) { voice(hz(m), t + i * 0.28, 0.24, tone(1, { gain: 0.22 })); }); });
    L.button(root, '▶ 下行', function () { var t = now(); notes().reverse().forEach(function (m, i) { voice(hz(m), t + i * 0.28, 0.24, tone(1, { gain: 0.22 })); }); });
    out = L.out(root); upd();
  });

  // ---- 第 5 章：和弦 ----
  var CH = [['大三', [0, 4, 7], ''], ['小三', [0, 3, 7], 'm'], ['減', [0, 3, 6], 'dim'], ['增', [0, 4, 8], 'aug'], ['屬七', [0, 4, 7, 10], '7'], ['大七', [0, 4, 7, 11], 'maj7'], ['小七', [0, 3, 7, 10], 'm7']];
  L.def('chord', function (root) {
    L.title(root, '組一個和弦：根音、種類、誰在最下面');
    var svg = root.appendChild(L.svg(480, 130)), ty = 0, inv = 0, out;
    function notes() {
      var r = 60 + A.get(), ns = CH[ty][1].map(function (d) { return r + d; }), k = Math.min(inv, ns.length - 1), i;
      for (i = 0; i < k; i++) ns.push(ns.shift() + 12);
      if (ns[ns.length - 1] > 83) ns = ns.map(function (m) { return m - 12; });
      return ns;
    }
    function upd() {
      var ns = notes(), mk = {}, r = A.get(), gaps = [], i; ns.forEach(function (m) { mk[m] = m % 12 === r ? YEL : '#9bd0ff'; });
      for (i = 1; i < ns.length; i++) gaps.push(ns[i] - ns[i - 1]);
      clear(svg); keyboard(svg, 60, 14, 480, 130, mk, function (m) { voice(hz(m), 0, 0.4, tone(1, { gain: 0.22 })); });
      out.innerHTML = '<b>' + NOTE[r] + CH[ty][2] + '</b>（' + NOTE[r] + ' ' + CH[ty][0] + '和弦）：由下往上是 ' + ns.map(function (m) { return NOTE[m % 12]; }).join(' – ') + '，相鄰的音相隔 <b>' + gaps.join('、') + '</b> 個半音。黃色的是根音。<br>' +
        ['大三和弦：下面 4 個半音、上面 3 個。明亮、穩定。', '小三和弦：下面 3 個半音、上面 4 個。只是把中間那個音降了半音，感覺就暗下來了。', '減三和弦：3 ＋ 3。兩頭的音相距 6 個半音（三全音），很緊張，想趕快去別的地方。', '增三和弦：4 ＋ 4。懸在半空中，不知道要往哪裡去。', '屬七和弦：大三和弦再往上疊一個音。裡面藏著一個三全音，非常想「回家」到高四度的那個和弦。', '大七和弦：大三和弦加上離根音只差半音的那個音，柔和、有點夢幻。', '小七和弦：小三和弦再疊一個音，溫和、放鬆。'][ty] +
        (inv ? '<br>現在是<b>轉位</b>：音名沒變，只是最下面換了人。和弦的名字還是看根音，但是聽起來比較「輕」、比較不那麼穩。' : '<br>現在是<b>原位</b>：根音在最下面，最穩。') +
        '<br><span class="lab-note">點鍵盤可以單獨聽每個音。</span>';
    }
    var A = L.slider(root, '根音', 0, 11, 1, 0, function (v) { return NOTE[v]; }, upd);
    L.pick(root, CH.map(function (x) { return x[0]; }), 0, function (i) { ty = i; upd(); });
    L.pick(root, ['原位', '第一轉位', '第二轉位'], 0, function (i) { inv = i; upd(); });
    L.button(root, '▶ 一起彈', function () { var t = now(); notes().forEach(function (m) { voice(hz(m), t, 1.0, tone(1, { gain: 0.14 })); }); });
    L.button(root, '▶ 一個一個彈', function () { var t = now(), ns = notes(); ns.forEach(function (m, i) { voice(hz(m), t + i * 0.25, 1.2 - i * 0.2, tone(1, { gain: 0.15 })); }); });
    out = L.out(root); upd();
  });

  // ---- 第 6 章：和弦進行 ----
  var DEG = { I: [0, 0], ii: [2, 1], iii: [4, 1], IV: [5, 0], V: [7, 0], vi: [9, 1] };
  L.def('prog', function (root) {
    L.title(root, '同一組級數，換一個調再聽');
    var PR = [['I – IV – V – I', ['I', 'IV', 'V', 'I'], 0], ['I – V – vi – IV', ['I', 'V', 'vi', 'IV'], 0], ['vi – IV – I – V', ['vi', 'IV', 'I', 'V'], 0], ['I – vi – IV – V', ['I', 'vi', 'IV', 'V'], 0], ['ii – V – I', ['ii', 'V', 'I', 'I'], 0], ['12 小節藍調', ['I', 'I', 'I', 'I', 'IV', 'IV', 'I', 'I', 'V', 'IV', 'I', 'V'], 1]];
    var fig = root.appendChild(h('div', { style: 'display:flex;flex-wrap:wrap;gap:4px;margin:8px 0' })), pi = 1, out, btn, lp;
    function chord(d) { var k = A.get(), x = DEG[d], pc = (k + x[0]) % 12, sev = PR[pi][2]; return { pc: pc, name: NOTE[pc] + (x[1] ? 'm' : '') + (sev ? '7' : ''), iv: (x[1] ? [0, 3, 7] : [0, 4, 7]).concat(sev ? [10] : []) }; }
    function draw(cur) {
      clear(fig); PR[pi][1].forEach(function (d, i) { var c = chord(d); fig.appendChild(h('div', { style: 'flex:1 0 ' + (PR[pi][1].length > 4 ? '22%' : '20%') + ';text-align:center;padding:6px 2px;border-radius:8px;border:2px solid ' + (i === cur ? '#1a7f37' : '#8b949e') + ';background:' + (i === cur ? '#dafbe1' : '#ffffff') + ';color:#1f2328;line-height:1.3' }, h('div', { style: 'font-size:12px;color:#57606a', text: d + (PR[pi][2] ? '7' : '') }), h('div', { style: 'font-weight:700;font-size:16px', text: c.name }))); });
    }
    function info() {
      out.innerHTML = '<b>' + NOTE[A.get()] + ' 大調</b>的 ' + PR[pi][0] + '：<b>' + PR[pi][1].map(function (d) { return chord(d).name; }).join(' – ') + '</b>。每個和弦一小節。<br>' +
        ['最基本的三個和弦：I 是家，IV 是出門，V 是最想回家的地方。很多童謠和民謠只用這三個。', '四個和弦一直繞。它沒有明顯的「結束」，所以可以無限循環下去——非常多的流行歌用它。', '和上一組是<b>同樣的四個和弦</b>，只是從 vi（小和弦）開始。起點不同，整段的氣氛就偏向感傷。', 'I 到 vi 只換了一個音，很平順；接著 IV、V 一步步推回 I。', 'ii 到 V 到 I：每一步的根音都往下跳五度。爵士樂最基本的句型。', '十二個小節一輪，只用 I、IV、V 三個和弦，而且都加了七音。藍調、搖滾、早期的節奏藍調都建立在它上面。'][pi] +
        '<br>拉動「調」的滑桿：和弦的名字全部換了，但是<b>級數沒有變</b>，聽起來是「同一首歌，高一點或低一點」。所以音樂人用級數溝通：只要說「一五六四」，不管什麼調都能馬上彈。' + HINT;
    }
    var A = L.slider(root, '調', 0, 11, 1, 0, function (v) { return NOTE[v] + ' 大調'; }, function () { draw(-1); info(); }), B = L.slider(root, '速度', 60, 150, 5, 100, function (v) { return '每分鐘 ' + v + ' 拍'; }, function () { lp.restart(); });
    L.pick(root, PR.map(function (x) { return x[0]; }), 1, function (i) { pi = i; lp.stop(); draw(-1); info(); });
    btn = L.button(root, '▶ 播放', function () { lp.toggle(); });
    lp = looper(root, btn, function () { return PR[pi][1].length * 4; }, function () { return 60 / B.get(); }, function (st, t) {
      var c = chord(PR[pi][1][Math.floor(st / 4)]), b = 60 / B.get();
      if (st % 2 === 0) voice(hz(48 + c.pc), t, b * 0.8, tone(2, { gain: 0.16, cutoff: 900 }));
      c.iv.forEach(function (d) { voice(hz(60 + c.pc + d - (c.pc > 6 ? 12 : 0)), t, b * 0.5, tone(1, { gain: 0.09 })); });
      drum(2, t); if (st % 4 === 0) drum(0, t); if (st % 4 === 2) drum(1, t);
    }, function (st) { draw(st < 0 ? -1 : Math.floor(st / 4)); });
    out = L.out(root); draw(-1); info();
  });

  // ---- 第 7 章：旋律 ----
  var PENT = [72, 69, 67, 64, 62, 60], PNAME = ['C5', 'A4', 'G4', 'E4', 'D4', 'C4'];
  var TRI = { C: [0, 4, 7], Am: [9, 0, 4], F: [5, 9, 0], G: [7, 11, 2], Dm: [2, 5, 9], Em: [4, 7, 11] }, ROOT = { C: 0, Am: 9, F: 5, G: 7, Dm: 2, Em: 4 };
  function stats(mel, chordAt) {
    var n = 0, ct = 0, step = 0, leap = 0, same = 0, prev = -1;
    mel.forEach(function (r, c) { if (r < 0) return; n++; if (TRI[chordAt(c)].indexOf(PENT[r] % 12) >= 0) ct++; if (prev >= 0) { var d = Math.abs(r - prev); if (d === 0) same++; else if (d === 1) step++; else leap++; } prev = r; });
    return { n: n, ct: ct, step: step, leap: leap, same: same };
  }
  function talk(st) {
    return '一共 <b>' + st.n + '</b> 個音，其中 <b>' + st.ct + '</b> 個是當時和弦裡的音（格子裡有小圓點的位置）。' + (st.n && st.ct / st.n >= 0.75 ? '大部分都踩在和弦音上：很穩，但可能有點太「安全」。' : st.n && st.ct / st.n < 0.35 ? '<span class="warn">和弦音很少：聽起來會比較飄、和伴奏不太貼。</span>試著把每個和弦的第一格換成有圓點的。' : '和弦音和經過的音混著用，這是常見的比例。') +
      '<br>相鄰的移動：走到隔壁的音 <b>' + st.step + '</b> 次、跳過去 <b>' + st.leap + '</b> 次、原地重複 <b>' + st.same + '</b> 次。' + (st.leap > st.step + st.same ? '跳的比走的多：比較難唱、比較像器樂。' : '以級進為主，偶爾跳一下——好唱的旋律多半是這樣。');
  }
  L.def('melody', function (root) {
    L.title(root, '在四個和弦上面寫八個音');
    var CHS = ['C', 'Am', 'F', 'G'], svg = root.appendChild(L.svg(480, 264)), mel = [3, 2, 1, 3, 1, 0, 2, 4], out, btn, lp;
    function ca(c) { return CHS[Math.floor(c / 2)]; }
    function draw(hi) {
      clear(svg); for (var b = 0; b < 4; b++) svg.appendChild(L.txt(60 + b * 104 + 52, 14, CHS[b], 'middle', 'sm b'));
      grid(svg, { x0: 60, y0: 20, cw: 52, ch: 40, cols: 8, rows: 6, names: PNAME, hi: hi, shade: function (c) { return Math.floor(c / 2) % 2 === 0; }, fill: function (r, c) { return mel[c] === r ? BLU : null; }, dot: function (r, c) { return TRI[ca(c)].indexOf(PENT[r] % 12) >= 0; }, tap: function (r, c) { mel[c] = mel[c] === r ? -1 : r; if (mel[c] >= 0) voice(hz(PENT[r]), 0, 0.25, tone(0, { gain: 0.18 })); draw(-1); info(); } });
    }
    function info() { out.innerHTML = talk(stats(mel, ca)) + '<br>每一欄點一格放一個音，再點一次拿掉（變成休止）。最後一個和弦是 G——「想回家」的和弦，所以這一句聽起來像問句；循環回到開頭的 C，才算回家。<br><span class="lab-note">這六個音是 C 大調的五聲音階（C D E G A），配這四個和弦幾乎不會難聽，放心亂試。</span>' + HINT; }
    function rnd(only) { for (var c = 0; c < 8; c++) { var ok = []; PENT.forEach(function (m, r) { if (!only || TRI[ca(c)].indexOf(m % 12) >= 0) ok.push(r); }); if (!only && c > 0 && mel[c - 1] >= 0) ok = ok.filter(function (r) { return Math.abs(r - mel[c - 1]) <= 2; }); mel[c] = ok[Math.floor(Math.random() * ok.length)]; } draw(-1); info(); }
    btn = L.button(root, '▶ 播放', function () { lp.toggle(); });
    L.button(root, '隨機（走隔壁）', function () { rnd(false); }); L.button(root, '隨機（只用和弦音）', function () { rnd(true); }); L.button(root, '清空', function () { mel = [-1, -1, -1, -1, -1, -1, -1, -1]; draw(-1); info(); });
    lp = looper(root, btn, function () { return 8; }, function () { return 0.32; }, function (st, t) {
      var c = ca(st); if (st % 2 === 0) { voice(hz(48 + ROOT[c]), t, 0.5, tone(2, { gain: 0.14, cutoff: 800 })); TRI[c].forEach(function (pc) { voice(hz(60 + pc), t, 0.55, tone(1, { gain: 0.05 })); }); }
      if (mel[st] >= 0) voice(hz(PENT[mel[st]]), t, 0.26, tone(0, { gain: 0.2 }));
    }, function (st) { draw(st); });
    out = L.out(root); draw(-1); info();
  });

  // ---- 第 8 章：波形 ----
  var WV = [['正弦波', 'sine'], ['三角波', 'triangle'], ['方波', 'square'], ['鋸齒波', 'sawtooth']];
  function wf(i, p) { p = p - Math.floor(p); return i === 0 ? Math.sin(2 * Math.PI * p) : i === 1 ? (p < 0.25 ? 4 * p : p < 0.75 ? 2 - 4 * p : 4 * p - 4) : i === 2 ? (p < 0.5 ? 1 : -1) : 1 - 2 * p; }
  function harm(i, n) { return i === 0 ? (n === 1 ? 1 : 0) : i === 1 ? (n % 2 ? 1 / (n * n) : 0) : i === 2 ? (n % 2 ? 1 / n : 0) : 1 / n; }
  L.def('osc', function (root) {
    L.title(root, '同一個音高，四種波形：看形狀、看泛音、聽聲音');
    var fig = root.appendChild(h('div')), wi = 3, out;
    function upd() {
      var m = A.get(), f = hz(m), c1 = L.chart(480, 130, { xr: [0, 2], yr: [-1.3, 1.3], yt: [[0, '0']], yl: '波形（兩個週期）' }), c2 = L.chart(480, 130, { xr: [0, 13], yr: [0, 1.1], xt: [[1, '1'], [4, '4'], [8, '8'], [12, '12']], yl: '泛音的強度', xl: '第幾個泛音' }), n;
      c1.fn(function (x) { return wf(wi, x); }, 'c1', 400);
      for (n = 1; n <= 12; n++) { var a = harm(wi, n); if (a > 0) c2.layer.appendChild(s('rect', { x: c2.X(n) - 7, y: c2.Y(a), width: 14, height: c2.Y(0) - c2.Y(a), fill: ORG })); }
      clear(fig); fig.appendChild(c1.el); fig.appendChild(c2.el);
      out.innerHTML = '<b>' + WV[wi][0] + '</b>，' + nm(m) + '（' + f1(f) + ' 赫茲）。' + ['只有基音，沒有任何泛音：最乾淨，也最單調，像口哨或音叉。', '只有奇數的泛音，而且越高弱得很快（第 3 個只有九分之一）：比正弦波多一點點顏色，像笛子。', '只有奇數的泛音（' + f1(f) + '、' + f1(3 * f) + '、' + f1(5 * f) + '…），強度是 1、⅓、⅕…：空心的聲音，像單簧管，也是早期電玩的聲音。', '每一個泛音都有（' + f1(f) + '、' + f1(2 * f) + '、' + f1(3 * f) + '、' + f1(4 * f) + '…），強度是 1、½、⅓、¼…：最亮、最滿，是做弦樂、銅管和大部分合成器音色的起點。'][wi] +
        '<br>四種波形的音高完全一樣（基音都是 ' + f1(f) + ' 赫茲），不同的只有<b>泛音的配方</b>——也就是音色（《聲音的形狀》第 7 章）。泛音越多，聲音越亮。' + HINT;
    }
    L.pick(root, WV.map(function (x) { return x[0]; }), 3, function (i) { wi = i; upd(); voice(hz(A.get()), 0, 0.7, { type: WV[wi][1], gain: wi > 1 ? 0.12 : 0.22, s: 1 }); });
    var A = L.slider(root, '音高', 45, 81, 1, 57, function (v) { return nm(v) + '（' + f1(hz(v)) + ' 赫茲）'; }, upd);
    L.button(root, '▶ 聽一秒', function () { voice(hz(A.get()), 0, 1, { type: WV[wi][1], gain: wi > 1 ? 0.12 : 0.22, s: 1 }); });
    L.button(root, '▶ 四種輪流聽', function () { var t = now(); WV.forEach(function (w, i) { voice(hz(A.get()), t + i * 0.8, 0.6, { type: w[1], gain: i > 1 ? 0.12 : 0.22, s: 1 }); }); });
    out = L.out(root); upd();
  });

  // ---- 第 9 章：濾波器 ----
  L.def('filter', function (root) {
    L.title(root, '鋸齒波通過濾波器：哪些泛音被留下來？');
    var fig = root.appendChild(h('div')), ft = 0, F0 = 110, out, FT = [['低通', 'lowpass'], ['高通', 'highpass'], ['帶通', 'bandpass']];
    function fc() { return 80 * Math.pow(125, A.get() / 100); }
    function H(f) { var r = f / fc(), q = B.get(), d = Math.sqrt(Math.pow(1 - r * r, 2) + Math.pow(r / q, 2)); return ft === 0 ? 1 / d : ft === 1 ? r * r / d : (r / q) / d; }
    function lx(f) { return Math.log(f / 80) / Math.log(125); }
    function opts(sweep) { var q = B.get(); return { type: 'sawtooth', cutoff: sweep ? 6000 : fc(), sweep: sweep ? 150 : 0, ftype: FT[ft][1], q: ft === 2 ? q : 20 * Math.log(q) / Math.LN10, gain: 0.2, s: 1, a: 0.02, r: 0.15 }; }
    function upd() {
      var ch = L.chart(480, 190, { xr: [0, 1], yr: [-48, 24], xt: [[lx(100), '100'], [lx(1000), '1 千'], [lx(10000), '1 萬赫茲']], yt: [[-24, '−24'], [0, '0'], [12, '+12 分貝']], yl: '橘：每個泛音剩多少　藍：濾波器的形狀' }), n, kept = 0, tot = 0;
      for (n = 1; n * F0 <= 10000; n++) { var f = n * F0, db = 20 * Math.log(H(f) / n) / Math.LN10, y = ch.Y(Math.max(-48, Math.min(24, db))); tot++; if (H(f) > 0.5) kept++; ch.layer.appendChild(s('line', { x1: ch.X(lx(f)), y1: ch.Y(-48), x2: ch.X(lx(f)), y2: y, stroke: ORG, 'stroke-width': n < 12 ? 3 : 1.5 })); }
      ch.fn(function (x) { return 20 * Math.log(H(80 * Math.pow(125, x))) / Math.LN10; }, 'c1', 200);
      clear(fig); fig.appendChild(ch.el);
      var q = B.get();
      out.innerHTML = '<b>' + FT[ft][0] + '濾波器</b>，截止頻率 <b>' + big(fc()) + '</b> 赫茲，共振 <b>' + f1(q) + '</b>。聲源是 110 赫茲（A2）的鋸齒波，它的泛音在 110、220、330… 赫茲。<br>' +
        ['<b>低</b>的<b>通</b>過：截止頻率以上的泛音越高削得越多。截止頻率往下拉，聲音越來越悶、越來越暗，最後只剩基音，聽起來像正弦波。這是合成器最常用的濾波器。', '<b>高</b>的<b>通</b>過：截止頻率以下的被削掉。基音和低的泛音不見了，聲音變薄、變細，像從小喇叭或電話裡出來的。', '只有截止頻率<b>附近</b>的一段通過，兩邊都削掉。聲音像從管子裡傳出來；共振越高，通過的範圍越窄。'][ft] +
        '<br>' + tot + ' 個泛音裡，大約 <b>' + kept + '</b> 個還留著一半以上。' + (q >= 4 && ft < 2 ? '<span class="warn">共振很高：</span>截止頻率附近的泛音被放大了，聲音有一種尖尖的鼻音。一邊播放一邊移動截止頻率，就是經典的「哇——」。' : '把共振調高看看：藍色的線在截止頻率的地方會長出一個尖峰。') +
        '<br>這種做法叫<b>減法合成</b>：先拿一個泛音很多的波形，再把不要的削掉——像雕刻。' + HINT;
    }
    L.pick(root, FT.map(function (x) { return x[0]; }), 0, function (i) { ft = i; upd(); });
    var A = L.slider(root, '截止頻率', 0, 100, 1, 52, function (v) { return big(80 * Math.pow(125, v / 100)) + ' 赫茲'; }, upd), B = L.slider(root, '共振', 0.7, 12, 0.1, 0.7, function (v) { return f1(v); }, upd);
    L.button(root, '▶ 聽', function () { voice(F0, 0, 1.2, opts(false)); });
    L.button(root, '▶ 聽「從亮掃到暗」', function () { voice(F0, 0, 2.2, opts(true)); });
    out = L.out(root); upd();
  });

  // ---- 第 10 章：包絡 ----
  L.def('adsr', function (root) {
    L.title(root, '調整 A、D、S、R：同一個波形，變成不同的樂器');
    var fig = root.appendChild(h('div')), out, HOLD = 0.6, PRE = [['撥弦', 5, 300, 15, 300], ['風琴', 5, 20, 100, 40], ['弦樂', 400, 200, 80, 900], ['打擊', 5, 90, 0, 60]];
    function env(t, a, d, sv, r) { var hold = Math.max(HOLD, a); if (t < a) return t / a; var v = sv + (1 - sv) * Math.exp(-(t - a) / (d / 3)); if (t < hold) return v; var v0 = sv + (1 - sv) * Math.exp(-(hold - a) / (d / 3)); return v0 * Math.exp(-(t - hold) / (r / 3)); }
    function upd() {
      var a = A.get() / 1000, d = D.get() / 1000, sv = S.get() / 100, r = R.get() / 1000, tot = Math.max(HOLD, a) + r * 1.2 + 0.1, ch = L.chart(480, 170, { xr: [0, tot], yr: [0, 1.1], xt: [[0, '按下'], [Math.max(HOLD, a), '放開'], [tot, f1(tot) + ' 秒']], yt: [[1, '最大']], yl: '音量' });
      ch.fn(function (t) { return env(t, a, d, sv, r); }, 'c1', 300); clear(fig); fig.appendChild(ch.el);
      out.innerHTML = '起音 A <b>' + A.get() + '</b> 毫秒、衰減 D <b>' + D.get() + '</b> 毫秒、持續 S <b>' + S.get() + '%</b>、釋放 R <b>' + R.get() + '</b> 毫秒。<br>' +
        (a < 0.03 ? '起音很快：一按就響，像「敲」或「撥」出來的。' : a < 0.15 ? '起音稍慢：開頭比較軟，像吹出來的。' : '起音很慢：聲音是「浮」上來的，像弦樂慢慢拉、或遠處傳來。') + (sv < 0.1 ? '持續是零：就算一直按著，聲音也會自己消失——鋼琴、吉他、鼓都是這樣。' : sv > 0.9 ? '持續是滿的：按多久就響多久，音量不變——風琴和大部分的管樂器。' : '按著的時候，音量停在最大的 ' + S.get() + '%。') + (r > 0.5 ? '釋放很長：放開之後還有長長的尾巴，音和音會疊在一起，適合慢的和弦。' : r < 0.08 ? '釋放很短：一放開就停，乾淨俐落，適合快的節奏。' : '') +
        '<br>注意：A、D、R 是<b>時間</b>，S 是<b>音量</b>——四個裡只有它不是「多久」。<br>包絡不只用在音量。把同樣的形狀接到濾波器的截止頻率，就會得到「一開始很亮、馬上變暗」的撥弦聲。' + HINT;
    }
    function play() { voice(220, 0, HOLD, { type: 'sawtooth', cutoff: 2400, a: A.get() / 1000, d: D.get() / 1000, s: S.get() / 100, r: R.get() / 1000, gain: 0.22 }); }
    L.pick(root, PRE.map(function (x) { return x[0]; }), 0, function (i) { A.set(PRE[i][1]); D.set(PRE[i][2]); S.set(PRE[i][3]); R.set(PRE[i][4]); upd(); play(); });
    var A = L.slider(root, 'A 起音', 5, 1000, 5, 5, function (v) { return v + ' 毫秒'; }, upd), D = L.slider(root, 'D 衰減', 10, 1000, 10, 300, function (v) { return v + ' 毫秒'; }, upd), S = L.slider(root, 'S 持續', 0, 100, 5, 15, function (v) { return v + '%'; }, upd), R = L.slider(root, 'R 釋放', 20, 2000, 20, 300, function (v) { return v + ' 毫秒'; }, upd);
    L.button(root, '▶ 聽（按住 0.6 秒）', play);
    out = L.out(root); upd();
  });

  // ---- 第 11 章：調變 ----
  L.def('mod', function (root) {
    L.title(root, '用一個振盪器去「搖」另一個東西');
    var fig = root.appendChild(h('div')), mo = 0, out, MD = ['顫音（搖音高）', '震音（搖音量）', '哇哇（搖濾波器）', 'FM（搖得非常快）'];
    function upd() {
      var rate = A.get(), dep = B.get() / 100, ch;
      if (mo < 3) { ch = L.chart(480, 160, { xr: [0, 1], yr: [-1.2, 1.2], xt: [[0, '0'], [0.5, '0.5'], [1, '1 秒']], yt: [[0, '中間']], yl: ['音高', '音量', '截止頻率'][mo] + '怎麼變' }); ch.fn(function (t) { return dep * Math.sin(2 * Math.PI * rate * t); }, 'c1', 400); }
      else { var ratio = rate / 2, idx = dep * 8; ch = L.chart(480, 160, { xr: [0, 3], yr: [-1.2, 1.2], yt: [[0, '0']], yl: '做出來的波形（三個週期）' }); ch.fn(function (t) { return Math.sin(2 * Math.PI * t + idx * Math.sin(2 * Math.PI * ratio * t)); }, 'c2', 600); }
      clear(fig); fig.appendChild(ch.el);
      out.innerHTML = '<b>' + MD[mo] + '</b>。' + [
        '低頻振盪器（LFO）每秒 <b>' + rate + '</b> 次，把音高往上往下各推 <b>' + Math.round(dep * 100) + '</b> 音分（100 音分是一個半音）。' + (rate >= 4 && rate <= 7 && dep > 0.1 && dep < 0.6 ? '這個速度和深度接近歌手和小提琴手自然的抖音。' : dep >= 0.6 ? '搖得很深：變成警報器或卡通音效了。' : ''),
        'LFO 每秒 <b>' + rate + '</b> 次，讓音量在 ' + Math.round((1 - dep) * 100) + '% 和 100% 之間來回。音高不變。老式的電吉他音箱和電鋼琴上常有這個效果。',
        'LFO 每秒 <b>' + rate + '</b> 次，把濾波器的截止頻率推高、拉低（最多上下各 ' + f1(dep * 2) + ' 個八度）。聲音忽亮忽暗，像嘴巴在說「哇哇」。',
        '調變的振盪器不再是每秒幾次，而是和主音一樣快：頻率是主音的 <b>' + f1(rate / 2) + '</b> 倍，調變的深度（指數）是 <b>' + f1(dep * 8) + '</b>。搖得這麼快，耳朵聽不出「在搖」，聽到的是<b>音色變了</b>——多出一大堆新的泛音。' + (Math.abs(rate / 2 - Math.round(rate / 2)) > 0.01 ? '頻率比不是整數：泛音不成整數倍，聲音像鐘、像金屬。' : '頻率比是整數：泛音排得整齊，聲音像管樂或電鋼琴。')][mo] +
        '<br>' + (mo < 3 ? '這三種都是同一件事：<b>LFO 自己不發出聲音，只負責自動轉某一個旋鈕。</b>轉哪個旋鈕，就得到哪種效果。' : '只用兩個正弦波，就做出複雜的音色——這就是 1980 年代數位合成器的原理（FM 合成）。把深度從 0 慢慢拉高，看波形怎麼從單純變複雜。') + HINT;
    }
    function play() {
      var rate = A.get(), dep = B.get() / 100;
      if (mo === 0) voice(330, 0, 1.8, { type: 'triangle', gain: 0.24, s: 1, lfo: { to: 'pitch', rate: rate, depth: dep * 100 } });
      else if (mo === 1) voice(330, 0, 1.8, { type: 'triangle', gain: 0.26, s: 1, lfo: { to: 'amp', rate: rate, depth: dep } });
      else if (mo === 2) voice(110, 0, 1.8, { type: 'sawtooth', cutoff: 700, q: 9, gain: 0.2, s: 1, lfo: { to: 'cutoff', rate: rate, depth: dep * 2400 } });
      else voice(220, 0, 1.5, { type: 'sine', gain: 0.22, s: 0.8, d: 0.6, fm: { ratio: rate / 2, index: dep * 8 } });
    }
    var MP_ = L.pick(root, ['顫音', '震音', '哇哇', 'FM'], 0, function (i) { mo = i; A.set(A.get()); upd(); });
    var A = L.slider(root, '速度（FM 時是頻率比的兩倍）', 1, 12, 1, 6, function (v) { return mo === 3 ? '×' + f1(v / 2) : '每秒 ' + v + ' 次'; }, upd), B = L.slider(root, '深度', 0, 100, 5, 30, function (v) { return v + '%'; }, upd);
    L.button(root, '▶ 聽', play);
    out = L.out(root); upd();
  });

  // ---- 第 12 章：步進編曲器 ----
  L.def('seq', function (root) {
    L.title(root, '十六格的步進編曲器：一格一格把音填進去');
    var MP = [69, 67, 64, 62, 60, 57], MN = ['A4', 'G4', 'E4', 'D4', 'C4', 'A3'], DN = ['大鼓', '小鼓', '鈸'], DC = [RED, ORG, YEL];
    var mel = [5, -1, 4, 3, 2, -1, 3, -1, 1, -1, 2, 3, 4, -1, 5, -1], dr = [[1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0], [0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0], [1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0]];
    var svg = root.appendChild(L.svg(480, 384)), page = 0, wv = 0, out, btn, lp, WVS = [2, 0, 1];
    function draw(hi) {
      clear(svg); var c, off = page * 8;
      for (c = 0; c < 16; c++) svg.appendChild(s('rect', { x: 62 + c * 26, y: 4, width: 22, height: 10, rx: 3, fill: mel[c] >= 0 ? BLU : (dr[0][c] || dr[1][c] ? RED : 'none'), 'fill-opacity': 0.85, stroke: c === hi ? '#1a7f37' : 'currentColor', 'stroke-opacity': c === hi ? 1 : (Math.floor(c / 8) === page ? 0.9 : 0.3), 'stroke-width': c === hi ? 3 : 1.2 }));
      for (c = 0; c < 8; c++) svg.appendChild(L.txt(62 + c * 52 + 26, 30, String(off + c + 1), 'middle', 'sm' + (c % 4 === 0 ? ' b' : '')));
      grid(svg, { x0: 62, y0: 38, cw: 52, ch: 37, cols: 8, rows: 6, names: MN, hi: hi - off, shade: function (c) { return c % 4 === 0; }, fill: function (r, c) { return mel[off + c] === r ? BLU : null; }, tap: function (r, c) { mel[off + c] = mel[off + c] === r ? -1 : r; if (mel[off + c] >= 0) voice(hz(MP[r]), 0, 0.15, tone(WVS[wv], { gain: 0.18 })); draw(-1); info(); } });
      grid(svg, { x0: 62, y0: 270, cw: 52, ch: 37, cols: 8, rows: 3, names: DN, hi: hi - off, shade: function (c) { return c % 4 === 0; }, fill: function (r, c) { return dr[r][off + c] ? DC[r] : null; }, tap: function (r, c) { dr[r][off + c] = dr[r][off + c] ? 0 : 1; if (dr[r][off + c]) drum(r); draw(-1); info(); } });
    }
    function info() {
      var txt = [], i; for (i = 0; i < 16; i++) txt.push((i && i % 4 === 0 ? '｜ ' : '') + (mel[i] >= 0 ? MN[mel[i]] : '·'));
      out.innerHTML = '你的<b>步譜</b>（一格是十六分音符，「·」是空格）：<br><b>' + txt.join(' ') + '</b><br>換成 MIDI 編號：' + mel.map(function (r) { return r >= 0 ? MP[r] : '–'; }).join(' ') + '<br>速度每分鐘 <b>' + B.get() + '</b> 拍：一拍 ' + f1(60 / B.get()) + ' 秒，一格是四分之一拍，' + f1(15000 / B.get()) + ' 毫秒；十六格是一小節，' + f1(240 / B.get()) + ' 秒。<br>最上面那一排小方塊是十六格的總覽，粗框的八格是現在看得到的那一頁。按「第 9–16 格」可以編後半。<br>試試看：① 把第 1、5、9、13 格（每一拍的頭）的大鼓留著，其他隨意。② 旋律留一些空格——全部填滿反而沒有節奏感。③ 同一份步譜換一個波形，是同一首曲子、不同的樂器：這就是 MIDI 的想法。' + HINT;
    }
    L.pick(root, ['第 1–8 格', '第 9–16 格'], 0, function (i) { page = i; draw(lp.step()); });
    L.pick(root, ['方波', '鋸齒波', '三角波'], 0, function (i) { wv = i; });
    var B = L.slider(root, '速度', 60, 160, 5, 100, function (v) { return '每分鐘 ' + v + ' 拍'; }, function () { info(); lp.restart(); });
    btn = L.button(root, '▶ 播放', function () { lp.toggle(); });
    L.button(root, '清空旋律', function () { mel = mel.map(function () { return -1; }); draw(-1); info(); });
    L.button(root, '清空鼓', function () { dr = dr.map(function (r) { return r.map(function () { return 0; }); }); draw(-1); info(); });
    lp = looper(root, btn, function () { return 16; }, function () { return 15 / B.get(); }, function (st, t) {
      for (var r = 0; r < 3; r++) if (dr[r][st]) drum(r, t);
      if (mel[st] >= 0) voice(hz(MP[mel[st]]), t, 15 / B.get() * 0.9, tone(WVS[wv], { gain: 0.18 }));
    }, function (st) { draw(st); });
    out = L.out(root); draw(-1); info();
  });

  // ---- 第 13 章：音質 ----
  L.def('quality', function (root) {
    L.title(root, '同一段旋律：位元少一點、高頻少一點、開太大聲');
    var fig = root.appendChild(h('div')), bi = 0, out, BITS = [16, 8, 5, 3], PH = [60, 64, 67, 72, 67, 64, 60, 55];
    function q(v, bits) { if (bits >= 12) return v; var n = Math.pow(2, bits); return Math.min(n - 1, Math.floor((v + 1) / 2 * n)) / (n - 1) * 2 - 1; }
    function top() { return 500 * Math.pow(32, A.get() / 100); }
    function shape(x) { return q(Math.max(-1, Math.min(1, x)), BITS[bi]); }
    function upd() {
      var g = B.get(), ch = L.chart(480, 170, { xr: [0, 2], yr: [-1.25, 1.25], yt: [[-1, '−1'], [0, '0'], [1, '上限']], yl: '藍：原來的　紅：處理之後' }), clipped = g * 0.6 > 1;
      ch.fn(function (t) { return 0.6 * Math.sin(2 * Math.PI * t); }, 'c1', 300); ch.fn(function (t) { return shape(g * 0.6 * Math.sin(2 * Math.PI * t)); }, 'c2', 600);
      clear(fig); fig.appendChild(ch.el);
      var b = BITS[bi], pct = clipped ? Math.round((1 - 2 * Math.asin(1 / (g * 0.6)) / Math.PI) * 100) : 0;
      out.innerHTML = '<b>位元深度 ' + b + '</b>：每個取樣點有 2 的 ' + b + ' 次方 ＝ <b>' + big(Math.pow(2, b)) + '</b> 個高度可以選，最大聲和最小聲可以差大約 ' + (b * 6) + ' 分貝。' + (b >= 16 ? 'CD 的規格，階梯細到聽不出來。' : b >= 8 ? '早期電腦和遊戲機的規格。安靜的地方聽得到一層沙沙聲。' : '<span class="warn">階梯很粗：</span>聲音又沙又破，音量小的時候特別明顯。') +
        '<br><b>高頻上限 ' + big(top()) + ' 赫茲</b>：相當於取樣率大約 ' + big(top() * 2) + ' 赫茲的檔案（取樣率至少要是最高頻率的兩倍）。' + (top() >= 14000 ? '人耳能聽到的幾乎都保留了。' : top() >= 5000 ? '少了最高的那一截，聲音少了「空氣感」，像隔了一層布。' : '<span class="warn">很悶：</span>像老電話或隔壁房間傳來的聲音。旋律聽得出來，但亮度全沒了。') +
        '<br><b>增益 ' + f1(g) + ' 倍</b>：' + (clipped ? '<span class="warn">爆了。</span>波形超過上限的部分被削平，一個週期裡有大約 ' + pct + '% 的時間貼在頂端或底部。削平會產生原本沒有的泛音，聽起來又刺又破——這叫<b>削波失真</b>，而且<b>事後救不回來</b>。' : '波形還在上限以內，形狀完整。' + (g < 0.9 ? '不過開得太小聲，之後要放大時，雜訊也會一起被放大。' : '')) +
        '<br>三種「變差」聽起來不一樣：位元少是<b>沙</b>，高頻少是<b>悶</b>，削波是<b>破</b>。認得出是哪一種，才知道要去修哪裡。' + HINT;
    }
    function play(clean) {
      var a = ctx(); if (!a) return;
      try {
        var t = a.currentTime + 0.03, pre = a.createGain(), sh = a.createWaveShaper(), lp = a.createBiquadFilter(), post = a.createGain(), n = 8192, cv = new Float32Array(n), i, g = clean ? 1 : B.get();
        for (i = 0; i < n; i++) { var x = i / (n - 1) * 2 - 1; cv[i] = clean ? x : q(x, BITS[bi]); }
        sh.curve = cv; pre.gain.value = g; lp.type = 'lowpass'; lp.frequency.value = clean ? 18000 : top(); lp.Q.value = 0; post.gain.value = 0.3 / Math.max(1, Math.min(g, 1.6));
        pre.connect(sh); sh.connect(lp); lp.connect(post); post.connect(OUT);
        PH.forEach(function (m, k) { voice(hz(m), t + k * 0.22, 0.18, { type: 'triangle', gain: 0.6, s: 0.8, a: 0.01, r: 0.08 }, pre); });
      } catch (e) { }
    }
    L.pick(root, ['16 位元', '8 位元', '5 位元', '3 位元'], 0, function (i) { bi = i; upd(); });
    var A = L.slider(root, '高頻上限', 0, 100, 1, 100, function (v) { return big(500 * Math.pow(32, v / 100)) + ' 赫茲'; }, upd), B = L.slider(root, '增益', 0.5, 6, 0.1, 1, function (v) { return f1(v) + ' 倍'; }, upd);
    L.button(root, '▶ 聽處理之後的', function () { play(false); });
    L.button(root, '▶ 聽原來的（對照）', function () { play(true); });
    out = L.out(root); upd();
  });

  // ---- 第 14 章：四小節的小工作室 ----
  L.def('studio', function (root) {
    L.title(root, '你的四小節：和弦、鼓、低音、旋律，一起播放');
    var CN = ['C', 'Am', 'F', 'G', 'Dm', 'Em'], chords = [0, 1, 2, 3], mel = [], bar = 0, dp = 1, bass = 1, tn = 0, out, btn, lp, cp, i;
    var DEF = [3, -1, 2, 1, -1, 2, 3, -1, 1, -1, 0, 1, 2, -1, 3, -1, 1, 2, 3, 1, 0, -1, 1, -1, 2, -1, 3, 2, 4, -1, -1, -1];
    for (i = 0; i < 32; i++) mel.push(DEF[i]);
    var DP = [[[], [], []], [[0, 4], [2, 6], [0, 1, 2, 3, 4, 5, 6, 7]], [[0, 3, 4], [2, 6], [0, 1, 2, 3, 4, 5, 6, 7]], [[0, 2, 4, 6], [2, 6], [1, 3, 5, 7]]];
    var svg = root.appendChild(L.svg(480, 270));
    function ca(c) { return CN[chords[Math.floor(c / 8)]]; }
    function draw(hi) {
      clear(svg); var off = bar * 8, c;
      for (c = 0; c < 4; c++) { svg.appendChild(s('rect', { x: 62 + c * 104, y: 2, width: 100, height: 26, rx: 5, fill: c === bar ? '#fff8c5' : 'none', stroke: hi >= 0 && Math.floor(hi / 8) === c ? '#1a7f37' : 'currentColor', 'stroke-opacity': hi >= 0 && Math.floor(hi / 8) === c ? 1 : 0.5, 'stroke-width': hi >= 0 && Math.floor(hi / 8) === c ? 3 : 1.3 })); svg.appendChild(s('text', { x: 62 + c * 104 + 50, y: 21, 'text-anchor': 'middle', style: 'font-size:16px;font-weight:700' + (c === bar ? ';fill:#1f2328' : ''), text: (c + 1) + '：' + CN[chords[c]] })); }
      grid(svg, { x0: 62, y0: 36, cw: 52, ch: 38, cols: 8, rows: 6, names: PNAME, hi: hi - off, shade: function (c) { return c % 2 === 0; }, fill: function (r, c) { return mel[off + c] === r ? BLU : null; }, dot: function (r, c) { return TRI[ca(off + c)].indexOf(PENT[r] % 12) >= 0; }, tap: function (r, c) { mel[off + c] = mel[off + c] === r ? -1 : r; if (mel[off + c] >= 0) voice(hz(PENT[r]), 0, 0.22, tone(tn, { gain: 0.18 })); draw(-1); info(); } });
    }
    function info() {
      var lines = [], b, c, last = -1;
      for (b = 0; b < 4; b++) { var t = []; for (c = 0; c < 8; c++) t.push(mel[b * 8 + c] >= 0 ? PNAME[mel[b * 8 + c]] : '·'); lines.push('第 ' + (b + 1) + ' 小節（' + CN[chords[b]] + '）：' + t.join(' ')); }
      for (c = 31; c >= 0; c--) if (mel[c] >= 0) { last = mel[c]; break; }
      out.innerHTML = '<b>你的曲子</b>（可以抄下來或截圖）：<br>' + lines.join('<br>') + '<br>速度 ' + B.get() + '，鼓：' + ['無', '基本', '切分', '四拍大鼓'][dp] + '，' + (bass ? '有' : '沒有') + '低音。<br>' + talk(stats(mel, ca)) +
        '<br>' + (last < 0 ? '還沒有旋律。' : (PENT[last] % 12 === 0 ? '最後一個音是 C（主音）：' + (CN[chords[3]] === 'G' ? '旋律回家了，但和弦還停在 G——循環回到第 1 小節的 C 才完全落地。' : '有結束的感覺。') : '最後一個音是 ' + PNAME[last] + '，不是主音：聽起來像還沒說完，會想再聽一輪。想要「結束」的感覺，就讓它停在 C。')) +
        '<br><span class="lab-note">上面的四個方塊是四個小節和它們的和弦（例如「2：Am」是第 2 小節用 Am）；黃色的是你正在編的那一小節。用「編哪一小節」換頁，用「這一小節的和弦」換和弦。有小圓點的格子是那個和弦裡的音。</span>' + HINT;
    }
    var bp = L.pick(root, ['編第 1 小節', '第 2', '第 3', '第 4'], 0, function (k) { bar = k; cp.set(chords[bar]); draw(lp.step()); });
    cp = L.pick(root, CN.map(function (x) { return '和弦 ' + x; }), 0, function (k) { chords[bar] = k; draw(-1); info(); });
    L.pick(root, ['沒有鼓', '基本', '切分', '四拍大鼓'], 1, function (k) { dp = k; info(); });
    L.pick(root, ['有低音', '沒有低音'], 0, function (k) { bass = k ? 0 : 1; info(); });
    L.pick(root, ['明亮', '柔和', '電玩'], 0, function (k) { tn = k; });
    var B = L.slider(root, '速度', 70, 150, 5, 100, function (v) { return '每分鐘 ' + v + ' 拍'; }, function () { info(); lp.restart(); });
    btn = L.button(root, '▶ 播放', function () { lp.toggle(); });
    L.button(root, '清空這一小節', function () { for (var c = 0; c < 8; c++) mel[bar * 8 + c] = -1; draw(-1); info(); });
    lp = looper(root, btn, function () { return 32; }, function () { return 30 / B.get(); }, function (st, t) {
      var c = ca(st), k = st % 8, d = 30 / B.get(), r;
      if (k === 0) TRI[c].forEach(function (pc) { voice(hz(60 + pc), t, d * 7, tone(1, { gain: 0.045, a: 0.05, r: 0.3 })); });
      if (bass && (k === 0 || k === 4 || k === 6)) voice(hz(48 + ROOT[c] + (k === 6 ? 7 : 0) - (ROOT[c] > 7 ? 12 : 0)), t, d * 1.6, tone(2, { gain: 0.15, cutoff: 700 }));
      for (r = 0; r < 3; r++) if (DP[dp][r].indexOf(k) >= 0) drum(r, t);
      if (mel[st] >= 0) voice(hz(PENT[mel[st]]), t, d * 0.9, tone(tn, { gain: 0.2 }));
    }, function (st) { draw(st); });
    out = L.out(root); draw(-1); info();
  });
})();
