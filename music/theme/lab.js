// 《聲音的形狀》的互動元件。底層在 theme/lab-core.js。會發出聲音的元件用瀏覽器內建的 Web Audio，音量固定在小聲。
(function () {
  var L = Lab, h = L.h, s = L.s;
  var RED = '#e5534b', GRN = '#3fa55b', BLU = '#2f81f7', YEL = '#e5a50a', GRY = '#8b949e', ORG = '#d9822b', PUR = '#8250df';
  function clear(e) { while (e.firstChild) e.removeChild(e.firstChild); }
  function f1(v) { var t = Math.abs(v) >= 100 ? String(Math.round(v)) : Math.abs(v) >= 10 ? v.toFixed(1) : v.toFixed(2); return t.indexOf('.') >= 0 ? t.replace(/\.?0+$/, '') : t; }
  function big(n) { return String(Math.round(n)).replace(/\B(?=(\d{3})+(?!\d))/g, ','); }
  var NOTE = ['C', 'C♯', 'D', 'D♯', 'E', 'F', 'F♯', 'G', 'G♯', 'A', 'A♯', 'B'], SOL = { C: 'Do', D: 'Re', E: 'Mi', F: 'Fa', G: 'Sol', A: 'La', B: 'Si' };
  function near(f) {       // 最接近的音名和差幾音分
    var n = 12 * Math.log(f / 440) / Math.LN2 + 57, k = Math.round(n), nm = NOTE[((k % 12) + 12) % 12], oct = Math.floor(k / 12);
    return { name: nm + oct, sol: SOL[nm] || '', cents: Math.round((n - k) * 100), f: 440 * Math.pow(2, (k - 57) / 12) };
  }

  // ---- 聲音 ----
  var AC = null;
  function ctx() {
    try { if (!AC) { var C = window.AudioContext || window.webkitAudioContext; if (!C) return null; AC = new C(); } if (AC.state === 'suspended' && AC.resume) AC.resume(); return AC; } catch (e) { return null; }
  }
  // parts = [[頻率, 相對大小, 晚幾秒開始, 響幾秒]]
  function tone(parts, dur, type) {
    var a = ctx(); if (!a) return false;
    try {
      var t = a.currentTime + 0.02, tot = 0;
      parts.forEach(function (p) { if (!p[2]) tot += p[1]; }); tot = Math.max(1, tot);
      parts.forEach(function (p) {
        var o = a.createOscillator(), g = a.createGain(), st = t + (p[2] || 0), d = p[3] || dur, pk = 0.16 * p[1] / tot;
        o.type = type || 'sine'; o.frequency.value = p[0];
        g.gain.setValueAtTime(0, st); g.gain.linearRampToValueAtTime(pk, st + 0.02); g.gain.setValueAtTime(pk, st + Math.max(0.03, d - 0.08)); g.gain.linearRampToValueAtTime(0, st + d);
        o.connect(g); g.connect(a.destination); o.start(st); o.stop(st + d + 0.03);
      });
      return true;
    } catch (e) { return false; }
  }
  function drum(kind) {
    var a = ctx(); if (!a) return;
    try {
      var t = a.currentTime + 0.005, g = a.createGain(); g.connect(a.destination);
      if (kind === 0) {
        var o = a.createOscillator(); o.frequency.setValueAtTime(150, t); o.frequency.exponentialRampToValueAtTime(50, t + 0.12);
        g.gain.setValueAtTime(0.5, t); g.gain.exponentialRampToValueAtTime(0.001, t + 0.18); o.connect(g); o.start(t); o.stop(t + 0.2);
      } else {
        var len = kind === 1 ? 0.14 : 0.04, buf = a.createBuffer(1, Math.floor(a.sampleRate * len), a.sampleRate), d = buf.getChannelData(0);
        for (var i = 0; i < d.length; i++) d[i] = (Math.random() * 2 - 1) * (1 - i / d.length);
        var src = a.createBufferSource(), fl = a.createBiquadFilter(); src.buffer = buf; fl.type = 'highpass'; fl.frequency.value = kind === 1 ? 1200 : 6000;
        g.gain.value = kind === 1 ? 0.22 : 0.1; src.connect(fl); fl.connect(g); src.start(t);
      }
    } catch (e) { }
  }
  var HINT = '<br><span class="lab-note">聽不到聲音？先確認手機不是靜音模式、音量有打開（調小聲一點再開始）。</span>';

  // ---- 第 1 章：疏密波 ----
  L.def('wave', function (root) {
    L.title(root, '聲音經過的時候，空氣在做什麼？');
    var fig = root.appendChild(L.svg(480, 190)), out, timer = null, ph = 0;
    function upd() {
      var A = Am.get(), lam = Wl.get(), i, r; clear(fig);
      for (r = 0; r < 4; r++) for (i = 0; i < 48; i++) {
        var x = 10 + (i + 0.5) * 460 / 48, xd = x + A * Math.sin(2 * Math.PI * (x / lam - ph)), mark = (r === 1 && i === 24);
        fig.appendChild(s('circle', { cx: xd, cy: 18 + r * 15, r: mark ? 5 : 2.6, fill: mark ? RED : BLU }));
      }
      var p = []; for (i = 0; i <= 120; i++) { var xx = 10 + i * 460 / 120; p.push([xx, 135 + A * 2.2 * Math.cos(2 * Math.PI * (xx / lam - ph))]); }
      L.add(fig, [s('line', { x1: 10, y1: 135, x2: 470, y2: 135, stroke: 'currentColor', 'stroke-opacity': 0.3, 'stroke-dasharray': '4 4' }), s('polyline', { points: L.pts(p), fill: 'none', stroke: RED, 'stroke-width': 2.5 }), L.txt(10, 184, '下面的曲線：每個位置的壓力（上面密的地方壓力高）', 'start', 'sm')]);
      out.innerHTML = '藍點是空氣的小顆粒。按「動起來」，盯著那顆<b style="color:' + RED + '">紅色</b>的看：它只是在原地<b>前後晃</b>，並沒有跟著波跑到右邊去。往右跑的是「密、疏、密、疏」這個<b>樣子</b>。<br>' +
        '「晃多大」決定聲音的<b>大小</b>（現在每顆最多移動 ' + A + ' 格）；「一密一疏有多長」是<b>波長</b>，波長越短，同樣的時間裡通過的疏密越多次，聲音就越<b>高</b>。' + (A === 0 ? '<br><span class="warn">晃動是 0：空氣沒有動，就沒有聲音。</span>' : '');
    }
    var Am = L.slider(root, '晃多大（聲音大小）', 0, 14, 1, 9, String, upd), Wl = L.slider(root, '一密一疏有多長（波長）', 60, 240, 10, 150, String, upd);
    L.button(root, '動起來／停', function () {
      if (timer) { clearInterval(timer); timer = null; return; }
      timer = setInterval(function () { if (!document.body.contains(root)) { clearInterval(timer); timer = null; return; } ph = (ph + 0.035) % 1; upd(); }, 60);
    });
    out = L.out(root); upd();
  });

  // ---- 第 2 章：頻率和音高 ----
  L.def('pitch', function (root) {
    L.title(root, '頻率越高，聲音越高');
    var fig = root.appendChild(h('div')), out;
    function freq() { return 55 * Math.pow(2, S.get() / 12); }
    function upd() {
      var f = freq(), n = near(f), ch = L.chart(480, 150, { xr: [0, 20], yr: [-1.2, 1.2], xt: [[0, '0'], [5, '5'], [10, '10'], [15, '15'], [20, '20 毫秒']], yt: [] });
      ch.fn(function (x) { return Math.sin(2 * Math.PI * f * x / 1000); }, 'c1', 600); clear(fig); fig.appendChild(ch.el);
      out.innerHTML = '每秒振動 <b>' + f1(f) + ' 次</b>（' + f1(f) + ' 赫茲），振動一次要 <b>' + f1(1000 / f) + ' 毫秒</b>。這個音是 <b>' + n.name + '</b>' + (n.sol ? '（' + n.sol + '）' : '') + '。<br>' +
        '圖上是 20 毫秒（五十分之一秒）裡的波形：一共振動了 ' + f1(f / 50) + ' 次。' + (f < 180 ? '<span class="warn">這麼低的音，手機的小喇叭常常放不出來</span>——不是你的耳朵有問題，用耳機或大一點的喇叭才聽得到。' : f > 2500 ? '這已經是鋼琴最高的那幾個鍵了。' : '') +
        '<br>滑桿每往右一格是高一個<b>半音</b>，頻率乘以 1.0595；往右 12 格剛好是 2 倍，叫做高一個<b>八度</b>。' + HINT;
    }
    var S = L.slider(root, '頻率', 0, 72, 1, 36, function (v) { return f1(55 * Math.pow(2, v / 12)) + ' 赫茲'; }, upd);
    L.button(root, '▶ 聽聽看', function () { tone([[freq(), 1]], 1.0); });
    out = L.out(root); upd();
  });

  // ---- 第 3 章：分貝 ----
  L.def('loud', function (root) {
    L.title(root, '分貝多幾格，差多少？');
    var fig = root.appendChild(L.svg(480, 70)), out;
    function upd() {
      var d0 = A.get(), n = B.get(), d = d0 + 10 * Math.log(n) / Math.LN10, rel = Math.pow(10, (d - 60) / 10), col = d < 70 ? GRN : d < 85 ? YEL : d < 100 ? ORG : RED; clear(fig);
      L.add(fig, [s('rect', { x: 10, y: 14, width: 460, height: 26, rx: 5, fill: 'none', stroke: 'currentColor', 'stroke-opacity': 0.4 }), s('rect', { x: 10, y: 14, width: Math.min(460, (d - 20) / 110 * 460), height: 26, rx: 5, fill: col }),
        s('line', { x1: 10 + 65 / 110 * 460, y1: 8, x2: 10 + 65 / 110 * 460, y2: 46, stroke: 'currentColor', 'stroke-dasharray': '4 3' }), L.txt(10 + 65 / 110 * 460, 62, '85', 'middle', 'sm b'), L.txt(10, 62, '20', 'start', 'sm'), L.txt(470, 62, '130 分貝', 'end', 'sm')]);
      var hrs = 8 / Math.pow(2, (d - 85) / 3), tt = hrs >= 1 ? f1(hrs) + ' 小時' : hrs * 60 >= 1 ? Math.round(hrs * 60) + ' 分鐘' : Math.round(hrs * 3600) + ' 秒';
      out.innerHTML = (n > 1 ? '一個聲源 ' + d0 + ' 分貝，<b>' + n + ' 個</b>一樣的聲源一起響：<b>' + f1(d) + ' 分貝</b>——不是 ' + d0 * n + '！聲源加倍，只多 3 分貝。<br>' : '<b>' + d0 + ' 分貝</b>。<br>') +
        '和一般說話（60 分貝）比，聲音的能量是 <b>' + (rel >= 1 ? big(rel) + ' 倍' : '1/' + big(1 / rel)) + '</b>；耳朵感覺到的響度大約是 ' + (d >= 60 ? f1(Math.pow(2, (d - 60) / 10)) + ' 倍' : f1(Math.pow(2, (d - 60) / 10)) + ' 倍') + '（每多 10 分貝，能量 10 倍，聽起來大約 2 倍響）。<br>' +
        (d < 80 ? '<span class="ok">這個音量聽多久都不會傷耳朵。</span>' : d < 85 ? '接近需要注意的音量了。' : '<span class="warn">一天之內最好不要超過 ' + tt + '。</span>職場常用的標準是 85 分貝 8 小時，每多 3 分貝，時間減半。' + (d >= 110 ? '這個音量幾分鐘甚至幾秒鐘就可能造成傷害。' : '')) +
        '<br><span class="lab-note">這個元件不會發出聲音。分貝是用「乘」的方式在算的，所以數字差一點，實際差很多。</span>';
    }
    var A = L.slider(root, '一個聲源的音量', 30, 120, 1, 60, function (v) { return v + ' 分貝'; }, upd), B = L.slider(root, '幾個一樣的聲源', 1, 10, 1, 1, function (v) { return v + ' 個'; }, upd);
    out = L.out(root); upd();
  });

  // ---- 第 4 章：打雷和回音 ----
  L.def('speed', function (root) {
    L.title(root, '用時間算距離');
    var mode = 0, out;
    function upd() {
      var t = T.get(), c = C.get(), v = 331 + 0.6 * c, d = mode ? v * t / 2 : v * t;
      out.innerHTML = '氣溫 ' + c + '°C 時，聲音每秒走 331 ＋ 0.6 × ' + c + ' ＝ <b>' + f1(v) + ' 公尺</b>。<br>' +
        (mode ? '你喊了一聲，<b>' + t + ' 秒</b>後聽到回音。聲音去了又回來，走了兩趟：' + f1(v) + ' × ' + t + ' ÷ 2 ＝ <b>' + big(d) + ' 公尺</b>。' + (t < 0.1 ? '<span class="warn">不到 0.1 秒的回音，耳朵分不出來</span>，會和原來的聲音混在一起（所以要離牆 17 公尺以上才聽得到清楚的回音）。' : '') :
          '看到閃電後 <b>' + t + ' 秒</b>聽到雷聲。光幾乎是瞬間到的，所以這段時間就是聲音走過來的時間：' + f1(v) + ' × ' + t + ' ＝ <b>' + big(d) + ' 公尺</b>（' + f1(d / 1000) + ' 公里）。' + (d < 3000 ? '<span class="warn">閃電在 3 公里以內，很危險，要馬上進到室內。</span>' : '大概的算法：每 3 秒是 1 公里。')) +
        '<br>天氣越熱，聲音跑得越快，但差別不大：0°C 和 35°C 只差 6% 左右。';
    }
    L.pick(root, ['打雷', '回音'], 0, function (i) { mode = i; upd(); });
    var T = L.slider(root, '隔了幾秒', 0.1, 15, 0.1, 6, function (v) { return v + ' 秒'; }, upd), C = L.slider(root, '氣溫', 0, 35, 1, 20, function (v) { return v + '°C'; }, upd);
    out = L.out(root); upd();
  });

  // ---- 第 5 章：弦 ----
  L.def('string', function (root) {
    L.title(root, '弦的長短、鬆緊、粗細，怎麼決定音高？');
    var fig = root.appendChild(L.svg(480, 90)), out;
    function fr() { return 1 / (2 * A.get() / 100) * Math.sqrt(B.get() * 9.8 / (C.get() / 1000)); }
    function upd() {
      var Lc = A.get(), T = B.get(), mu = C.get(), f = fr(), n = near(f), x0 = 30, x1 = 30 + Lc * 4.2, p = [], q = [], i; clear(fig);
      for (i = 0; i <= 60; i++) { var x = x0 + (x1 - x0) * i / 60, y = 16 * Math.sin(Math.PI * i / 60); p.push([x, 45 - y]); q.push([x, 45 + y]); }
      L.add(fig, [s('polyline', { points: L.pts(p), fill: 'none', stroke: BLU, 'stroke-width': 1 + mu * 0.9 }), s('polyline', { points: L.pts(q), fill: 'none', stroke: BLU, 'stroke-width': 1, 'stroke-dasharray': '4 4' }), s('circle', { cx: x0, cy: 45, r: 6, fill: '#333' }), s('circle', { cx: x1, cy: 45, r: 6, fill: '#333' }), L.txt((x0 + x1) / 2, 84, Lc + ' 公分', 'middle', 'sm b')]);
      out.innerHTML = '這條弦每秒振動 <b>' + f1(f) + ' 次</b>，最接近 <b>' + n.name + '</b>' + (n.sol ? '（' + n.sol + '）' : '') + '。<br>三條規則，一次只動一個滑桿來驗證：<br>① <b>長度減半 → 頻率 2 倍</b>（高八度）。按琴弦就是在把弦變短。<br>② <b>拉緊 → 變高</b>，但要拉到 <b>4 倍</b>緊，頻率才 2 倍。調音轉的就是這個。<br>③ <b>粗（重）→ 變低</b>：重 4 倍，頻率剩一半。所以吉他的低音弦又粗又纏了金屬線。' +
        (f > 1300 ? '<br><span class="warn">真的弦拉到這麼高，大概已經斷了。</span>' : f < 60 ? '<br>這麼鬆的弦只會啪啪地打在琴上。' : '') + '<br><span class="lab-note">預設值接近吉他最細的那條弦（65 公分、每公尺 0.4 公克、拉力約 7.5 公斤重，Mi）。</span>' + HINT;
    }
    var A = L.slider(root, '長度', 20, 100, 1, 65, function (v) { return v + ' 公分'; }, upd), B = L.slider(root, '拉多緊', 1, 16, 0.5, 7.5, function (v) { return v + ' 公斤重'; }, upd), C = L.slider(root, '每公尺多重（粗細）', 0.4, 6.4, 0.2, 0.4, function (v) { return v + ' 公克'; }, upd);
    L.button(root, '▶ 彈一下', function () { var f = fr(); tone([[f, 1], [2 * f, 0.5], [3 * f, 0.3], [4 * f, 0.15]], 1.0, 'triangle'); });
    out = L.out(root); upd();
  });

  // ---- 第 6 章：管 ----
  L.def('pipe', function (root) {
    L.title(root, '管子多長，就發出多高的音');
    var closed = 0, fig, out;
    function fr() { return 343 / ((closed ? 4 : 2) * A.get() / 100); }
    function upd() {
      var Lc = A.get(), f = fr(), n = near(f), x0 = 20, w = Math.max(40, Lc * 4.4), p = [], q = [], i; clear(fig);
      for (i = 0; i <= 60; i++) { var u = i / 60, y = 15 * (closed ? Math.sin(Math.PI / 2 * u) : Math.cos(Math.PI * u)); p.push([x0 + w * u, 40 - y]); q.push([x0 + w * u, 40 + y]); }
      L.add(fig, [s('line', { x1: x0, y1: 20, x2: x0 + w, y2: 20, stroke: 'currentColor', 'stroke-width': 3 }), s('line', { x1: x0, y1: 60, x2: x0 + w, y2: 60, stroke: 'currentColor', 'stroke-width': 3 }), closed ? s('line', { x1: x0, y1: 20, x2: x0, y2: 60, stroke: 'currentColor', 'stroke-width': 5 }) : null,
        s('polyline', { points: L.pts(p), fill: 'none', stroke: BLU, 'stroke-width': 2.5 }), s('polyline', { points: L.pts(q), fill: 'none', stroke: BLU, 'stroke-width': 1.2, 'stroke-dasharray': '4 4' }), L.txt(x0 + w / 2, 82, Lc + ' 公分', 'middle', 'sm b')]);
      out.innerHTML = (closed ? '一端封住：管長是四分之一個波長。頻率 ＝ 343 ÷（4 × ' + (Lc / 100) + '）' : '兩端都開：管長是半個波長。頻率 ＝ 343 ÷（2 × ' + (Lc / 100) + '）') + ' ＝ <b>' + f1(f) + ' 赫茲</b>，最接近 <b>' + n.name + '</b>' + (n.sol ? '（' + n.sol + '）' : '') + '。<br>' +
        '管子<b>越長音越低</b>：長度加倍，頻率減半（低八度）。同樣長的管子，把一端封住會<b>低一個八度</b>——切換上面的按鈕聽聽看。<br>藍線的寬窄表示空氣在那裡前後動得多不多：開口的地方動得最多，封住的地方動不了。' +
        '<br><span class="lab-note">真的管子量出來會比這裡算的低一點，因為振動的空氣會稍微超出管口；管子越粗差越多。</span>' + HINT;
    }
    L.pick(root, ['兩端都開', '一端封住'], 0, function (i) { closed = i; upd(); });
    fig = root.appendChild(L.svg(480, 90));
    var A = L.slider(root, '管子的長度', 5, 100, 1, 33, function (v) { return v + ' 公分'; }, upd);
    L.button(root, '▶ 吹一下', function () { var f = fr(); tone(closed ? [[f, 1], [3 * f, 0.3], [5 * f, 0.12]] : [[f, 1], [2 * f, 0.35], [3 * f, 0.15]], 1.0); });
    out = L.out(root); upd();
  });

  // ---- 第 7 章：泛音和音色 ----
  L.def('timbre', function (root) {
    L.title(root, '同一個音，加上不同的泛音，聽起來就不一樣');
    var P = [[10, 0, 0, 0, 0, 0], [10, 3, 1, 0, 0, 0], [10, 0, 6, 0, 4, 0], [10, 8, 6, 5, 4, 3]], fig = h('div'), out, S = [];
    function amp() { return S.map(function (x) { return x.get() / 10; }); }
    function upd() {
      var a = amp(), tot = a.reduce(function (x, y) { return x + y; }, 0) || 1, ch = L.chart(480, 150, { xr: [0, 2], yr: [-1.1, 1.1], xt: [[0, ''], [1, '一個週期'], [2, '兩個週期']], yt: [] });
      ch.fn(function (x) { var y = 0; for (var k = 0; k < 6; k++) y += a[k] * Math.sin(2 * Math.PI * (k + 1) * x); return y / tot * 1.6; }, 'c1', 400); clear(fig); fig.appendChild(ch.el);
      var cnt = a.filter(function (x) { return x > 0; }).length;
      out.innerHTML = '基音是 220 赫茲（La）。第 2 個泛音是 440、第 3 個是 660……都是基音的整數倍。<br>' + (cnt === 0 ? '<span class="warn">全部關掉了，沒有聲音。</span>' : cnt === 1 && a[0] > 0 ? '只有基音：波形是最單純的弧線（正弦波）。聽起來乾淨，但有點空，像音叉或口哨。' : a[0] === 0 ? '把基音關掉了，只剩泛音——很多人還是會「聽到」220 赫茲的那個音高，那是腦補出來的。' : '加了泛音之後，波形變複雜了，但還是每個週期重複一次，所以<b>音高沒有變</b>，變的是<b>音色</b>。') +
        '<br>試試預設：「像笛子」只有一點泛音；「像單簧管」幾乎只有第 1、3、5 個（奇數的）；「像小提琴」每一個都很強。<br><span class="lab-note">這只是用幾個純音拼出來的，離真正的樂器還很遠：真的樂器每個泛音的強弱還會隨時間變化。</span>' + HINT;
    }
    L.pick(root, ['純音', '像笛子', '像單簧管', '像小提琴'], 1, function (i) { P[i].forEach(function (v, k) { S[k].set(v); }); upd(); });
    root.appendChild(fig);
    ['基音（1 倍）', '2 倍', '3 倍', '4 倍', '5 倍', '6 倍'].forEach(function (nm, k) { S.push(L.slider(root, nm, 0, 10, 1, P[1][k], String, upd)); });
    L.button(root, '▶ 聽聽看', function () { var a = amp(), parts = []; a.forEach(function (v, k) { if (v > 0) parts.push([220 * (k + 1), v]); }); if (parts.length) tone(parts, 1.3); });
    out = L.out(root); upd();
  });

  // ---- 第 8 章：鍵盤和音階 ----
  L.def('scale', function (root) {
    L.title(root, '按鍵盤：每個音的頻率是 Do 的幾倍？');
    var JI = [1, 16 / 15, 9 / 8, 6 / 5, 5 / 4, 4 / 3, 45 / 32, 3 / 2, 8 / 5, 5 / 3, 9 / 5, 15 / 8, 2], JN = ['1', '16/15', '9/8', '6/5', '5/4', '4/3', '45/32', '3/2', '8/5', '5/3', '9/5', '15/8', '2'];
    var NM = ['C', 'C♯', 'D', 'D♯', 'E', 'F', 'F♯', 'G', 'G♯', 'A', 'A♯', 'B', 'C'], WH = [0, 2, 4, 5, 7, 9, 11, 12], BK = [1, 3, 6, 8, 10], sys = 0, cur = 0, fig, out, base = 261.63;
    function fq(k) { return base * (sys ? JI[k] : Math.pow(2, k / 12)); }
    function press(k) { cur = k; tone([[fq(k), 1], [2 * fq(k), 0.3]], 0.7, 'triangle'); upd(); }
    function key(k, x, y, w, ht, black) {
      var r = s('rect', { x: x, y: y, width: w, height: ht, rx: 4, fill: k === cur ? YEL : black ? '#24292f' : '#fff', stroke: '#24292f', 'stroke-width': 1.5, role: 'button', tabindex: 0, 'aria-label': NM[k], style: 'cursor:pointer' });
      r.addEventListener('click', function () { press(k); }); return r;
    }
    function upd() {
      clear(fig);
      WH.forEach(function (k, i) { fig.appendChild(key(k, 8 + i * 58, 6, 58, 130, false)); fig.appendChild(s('text', { x: 37 + i * 58, y: 126, 'text-anchor': 'middle', 'class': 'sm b', fill: '#24292f', 'pointer-events': 'none', text: NM[k] })); });
      BK.forEach(function (k) { var i = [0, 1, 3, 4, 5][BK.indexOf(k)]; fig.appendChild(key(k, 8 + (i + 1) * 58 - 18, 6, 36, 80, true)); });
      var et = base * Math.pow(2, cur / 12), ji = base * JI[cur], cents = Math.round(1200 * Math.log(ji / et) / Math.LN2);
      out.innerHTML = '<b>' + NM[cur] + '</b>' + (SOL[NM[cur]] ? '（' + SOL[NM[cur]] + '）' : '（黑鍵）') + '：<b>' + f1(fq(cur)) + ' 赫茲</b>，是最左邊那個 Do 的 <b>' + (sys ? JN[cur] + ' ＝ ' : '') + (fq(cur) / base).toFixed(4) + ' 倍</b>。<br>' +
        (sys ? '<b>純律</b>：每個音和 Do 的頻率比都是簡單的分數，和 Do 一起響特別乾淨。缺點是換一個音當起點，這些分數就全亂了。' : '<b>十二平均律</b>：把八度（2 倍）平均分成 12 步，每一步都乘以 1.0595（2 開 12 次方根）。每一個音都可以當起點，所以鋼琴、吉他都用它。') +
        '<br>這個音在兩種算法裡：平均律 ' + f1(et) + ' 赫茲，純律 ' + f1(ji) + ' 赫茲' + (cents === 0 ? '，完全一樣。' : '，差了 ' + Math.abs(cents) + ' 音分（100 音分是一個半音）' + (Math.abs(cents) >= 12 ? '——這個差別仔細聽得出來。' : '——很小，幾乎聽不出來。')) + HINT;
    }
    L.pick(root, ['十二平均律', '純律'], 0, function (i) { sys = i; upd(); });
    fig = root.appendChild(L.svg(480, 142));
    L.button(root, '▶ Do Re Mi Fa Sol La Si Do', function () { tone(WH.map(function (k, i) { return [fq(k), 1, i * 0.33, 0.3]; }), 0.3, 'triangle'); });
    L.button(root, '▶ Do 和這個音一起', function () { tone([[fq(0), 1], [fq(cur), 1]], 1.4, 'triangle'); });
    out = L.out(root); upd();
  });

  // ---- 第 9 章：兩個音一起 ----
  L.def('beats', function (root) {
    L.title(root, '兩個音一起響：差一點點，和差很多');
    var PR = [['差 1 赫茲', 441], ['差 4 赫茲', 444], ['半音', 466.16], ['大三度', 550], ['五度', 660], ['八度', 880]], fig = h('div'), out, f2 = 444, pk;
    function upd() {
      var d = Math.abs(f2 - 440), slow = d < 35, win = slow ? 1 : 0.03, ch = L.chart(480, 150, { xr: [0, win], yr: [-2.2, 2.2], xt: slow ? [[0, '0'], [0.5, '0.5'], [1, '1 秒']] : [[0, '0'], [0.015, '15'], [0.03, '30 毫秒']], yt: [] });
      if (slow) { ch.fn(function (x) { return 2 * Math.cos(Math.PI * d * x); }, 'c2', 300); ch.fn(function (x) { return -2 * Math.cos(Math.PI * d * x); }, 'c2', 300); }
      else ch.fn(function (x) { return Math.sin(2 * Math.PI * 440 * x) + Math.sin(2 * Math.PI * f2 * x); }, 'c1', 700);
      clear(fig); fig.appendChild(ch.el);
      var r = f2 / 440;
      out.innerHTML = '第一個音固定是 440 赫茲（La），第二個音是 <b>' + f1(f2) + ' 赫茲</b>。' + (d === 0 ? '兩個音完全一樣，合起來只是變大聲。' : slow ? '相差 ' + f1(d) + ' 赫茲：耳朵聽到的不是兩個音，而是一個音<b>每秒忽大忽小 ' + f1(d) + ' 次</b>——這叫<b>拍音</b>。圖上畫的是 1 秒內音量的起伏。調音的人就是聽這個：拍得越慢，兩個音越接近；拍音消失，就調準了。' + (d > 15 ? '拍得這麼快，聽起來已經是一種粗糙的顫動。' : '') :
        '頻率比是 <b>' + r.toFixed(3) + '</b>' + (Math.abs(r - 2) < 0.01 ? '（2：1，八度）：波形非常整齊，兩個音幾乎融成一個。' : Math.abs(r - 1.5) < 0.01 ? '（3：2，五度）：波形每隔一小段就整齊地重複，聽起來穩定、開闊。' : Math.abs(r - 1.25) < 0.01 ? '（5：4，大三度）：也很快就重複，聽起來明亮、和諧。' : Math.abs(r - 1.0595) < 0.01 ? '（大約 16：15，半音）：波形很久才重複，而且忽強忽弱，聽起來緊繃、刺耳。' : '。') + '圖上畫的是 30 毫秒的波形。') + HINT;
    }
    pk = L.pick(root, PR.map(function (p) { return p[0]; }), 1, function (i) { f2 = PR[i][1]; if (f2 - 440 <= 40) S.set(Math.round(f2 - 440)); upd(); });
    root.appendChild(fig);
    var S = L.slider(root, '自己調（40 赫茲以內）', 0, 40, 0.5, 4, function (v) { return '+' + v + ' 赫茲'; }, function (v) { f2 = 440 + v; upd(); });
    L.button(root, '▶ 兩個一起', function () { tone([[440, 1], [f2, 1]], 3.0); });
    L.button(root, '▶ 只聽第二個', function () { tone([[f2, 1]], 1.0); });
    out = L.out(root); upd();
  });

  // ---- 第 10 章：節奏 ----
  L.def('rhythm', function (root) {
    L.title(root, '排一個節奏：一個小節 4 拍，每拍分成兩半');
    var G = [[1, 0, 0, 0, 1, 0, 0, 0], [0, 0, 1, 0, 0, 0, 1, 0], [1, 1, 1, 1, 1, 1, 1, 1]], NM = ['大鼓', '小鼓', '鈸'], COL = [RED, BLU, YEL], step = -1, timer = null, fig, out, btn;
    function draw() {
      clear(fig);
      for (var c = 0; c < 8; c++) fig.appendChild(s('text', { x: 92 + c * 47, y: 14, 'text-anchor': 'middle', 'class': 'sm' + (c % 2 ? '' : ' b'), text: c % 2 ? '＆' : String(c / 2 + 1) }));
      G.forEach(function (row, r) {
        fig.appendChild(L.txt(60, 44 + r * 40, NM[r], 'end', 'sm b'));
        row.forEach(function (v, c) {
          var e = s('rect', { x: 72 + c * 47, y: 22 + r * 40, width: 40, height: 32, rx: 6, fill: v ? COL[r] : 'none', 'fill-opacity': v ? 0.9 : 1, stroke: c === step ? '#111' : 'currentColor', 'stroke-opacity': c === step ? 1 : 0.4, 'stroke-width': c === step ? 3.5 : 1.5, role: 'button', tabindex: 0, 'aria-label': NM[r] + ' 第 ' + (c + 1) + ' 格', 'pointer-events': 'all', style: 'cursor:pointer' });
          e.addEventListener('click', function () { G[r][c] = v ? 0 : 1; if (!v) drum(r); draw(); info(); });
          fig.appendChild(e);
        });
      });
    }
    function info() {
      var bpm = B.get(), n = G.map(function (r) { return r.reduce(function (a, b) { return a + b; }, 0); });
      out.innerHTML = '速度 <b>' + bpm + '</b>：每分鐘 ' + bpm + ' 拍，一拍是 <b>' + f1(60 / bpm) + ' 秒</b>，這個小節全長 ' + f1(240 / bpm) + ' 秒。上面的 1、2、3、4 是拍子，「＆」是兩拍之間的半拍。<br>' +
        '點格子可以開或關。大鼓 ' + n[0] + ' 下、小鼓 ' + n[1] + ' 下、鈸 ' + n[2] + ' 下。' + (n[0] + n[1] + n[2] === 0 ? '<span class="warn">全空了——休止也是節奏的一部分，但整小節都休止就聽不到東西了。</span>' : '') +
        '<br>試試看：① 預設的樣子是最常見的節奏（大鼓在 1、3 拍，小鼓在 2、4 拍）。② 把小鼓移到「＆」上，重音落在拍子之間，叫<b>切分</b>，會有往前衝的感覺。③ 同一個樣子，把速度從 70 拉到 160，感覺完全不同。' + HINT;
    }
    function tick() {
      if (!document.body.contains(root)) { clearInterval(timer); timer = null; return; }
      step = (step + 1) % 8; G.forEach(function (row, r) { if (row[step]) drum(r); }); draw();
    }
    function stop() { if (timer) clearInterval(timer); timer = null; step = -1; btn.textContent = '▶ 播放'; draw(); }
    function start() { ctx(); stop(); btn.textContent = '■ 停止'; timer = setInterval(tick, 30000 / B.get()); tick(); }
    fig = root.appendChild(L.svg(480, 142));
    var B = L.slider(root, '速度（每分鐘幾拍）', 60, 180, 5, 100, String, function () { info(); if (timer) start(); });
    btn = L.button(root, '▶ 播放', function () { if (timer) stop(); else start(); });
    L.button(root, '清空', function () { G = G.map(function (r) { return r.map(function () { return 0; }); }); draw(); info(); });
    out = L.out(root); draw(); info();
  });

  // ---- 第 11 章：聽得到的範圍 ----
  L.def('range', function (root) {
    L.title(root, '這個頻率，誰聽得到？');
    var WHO = [['小學生', 20, 20000], ['30 歲的大人', 20, 16000], ['50 歲的大人', 20, 13000], ['70 歲的長輩', 20, 9000], ['大象', 16, 12000], ['狗', 65, 45000], ['貓', 50, 65000], ['蝙蝠', 2000, 110000]], box = h('div'), out;
    function fr() { return 10 * Math.pow(6000, S.get() / 100); }
    function upd() {
      var f = fr(); clear(box);
      WHO.forEach(function (w) { var ok = f >= w[1] && f <= w[2]; box.appendChild(h('span', { style: 'display:inline-block;margin:3px 6px 3px 0;padding:3px 10px;border-radius:999px;border:1.5px solid ' + (ok ? GRN : 'rgba(128,128,128,.5)') + ';' + (ok ? 'font-weight:700' : 'opacity:.5;text-decoration:line-through'), text: (ok ? '✓ ' : '✗ ') + w[0] })); });
      out.innerHTML = '<b>' + (f >= 1000 ? f1(f / 1000) + ' 千赫茲' : f1(f) + ' 赫茲') + '</b>' + (f < 20 ? '：比人聽得到的最低音還低，叫<b>次聲波</b>。大象用它在幾公里外互相聯絡；地震、颱風也會產生。' : f > 20000 ? '：比人聽得到的最高音還高，叫<b>超音波</b>。蝙蝠用它的回音「看」東西；醫院用它照肚子裡的器官。' : f > 9000 ? '：很高的音。年紀越大，越聽不到高頻——耳蝸入口附近負責高音的毛細胞用得最久、最先損壞，而且壞了不會再長。' : f < 200 ? '：很低的音。' : '：一般說話和音樂都在這一帶。人耳在 2 千到 5 千赫茲最靈敏。') +
        '<br>各年齡的上限只是大約的數字，每個人差很多；常聽很大聲的音樂會讓它提早下降。' +
        (f >= 20 && f <= 20000 ? '<br><span class="lab-note">按「聽聽看」之前先把音量調小。聽不到不一定是耳朵的關係：手機的小喇叭放不出 200 赫茲以下的低音，很多裝置也放不出 1 萬 6 千赫茲以上的高音。這不是聽力檢查。</span>' : '<br><span class="lab-note">這個頻率超出人耳的範圍，按鈕不會發出聲音。</span>');
    }
    var S = L.slider(root, '頻率', 0, 100, 1, 53, function (v) { var f = 10 * Math.pow(6000, v / 100); return f >= 1000 ? f1(f / 1000) + ' 千赫茲' : f1(f) + ' 赫茲'; }, upd);
    L.button(root, '▶ 聽聽看', function () { var f = fr(); if (f >= 20 && f <= 20000) tone([[f, f > 6000 ? 0.5 : 1]], 1.0); });
    root.appendChild(box);
    out = L.out(root); upd();
  });

  // ---- 第 12 章：取樣 ----
  L.def('sample', function (root) {
    L.title(root, '每個週期量幾次，才能把聲音記下來？');
    var fig = root.appendChild(h('div')), out;
    function upd() {
      var n = A.get(), b = B.get(), lev = Math.pow(2, b), ch = L.chart(480, 170, { xr: [0, 3], yr: [-1.25, 1.25], xt: [[0, ''], [1, '1 個週期'], [2, '2'], [3, '3']], yt: [] }), st = [], i, N = Math.floor(3 * n + 1e-9);
      function q(y) { return lev <= 1 ? 0 : Math.round((y + 1) / 2 * (lev - 1)) / (lev - 1) * 2 - 1; }
      ch.fn(function (x) { return Math.sin(2 * Math.PI * x); }, 'c1 dash', 300);
      for (i = 0; i <= N; i++) { var x = i / n, y = q(Math.sin(2 * Math.PI * x)); st.push([x, y]); if (i < N) st.push([(i + 1) / n, y]); else st.push([3, y]); }
      ch.line(st, 'c2'); for (i = 0; i <= N; i++) ch.dot(i / n, q(Math.sin(2 * Math.PI * i / n)), 'd2');
      clear(fig); fig.appendChild(ch.el);
      out.innerHTML = '藍色虛線是原來的聲音。每個週期量 <b>' + n + ' 次</b>（紅點），每次的大小只能從 <b>' + lev + ' 種</b>數值裡選最接近的（' + b + ' 個位元）。紅線是只靠這些數字畫回來的樣子。<br>' +
        (n < 2 ? '<span class="warn">每個週期量不到 2 次：紅點連起來變成一個完全不同、比較慢的波——錄到的是一個原本不存在的低音。</span>' : n === 2 ? '剛好 2 次是最低限度，還不可靠（如果每次都量在零點上，就什麼都沒錄到）。' : n < 6 ? '超過 2 次，音高已經記對了，但形狀很粗。' : '<span class="ok">量得夠密，階梯已經很貼近原來的曲線。</span>') +
        (b <= 2 ? ' 位元太少，大小只有幾個台階，聲音會充滿沙沙的雜音。' : '') +
        '<br>規則：<b>每秒取樣的次數，至少要是想記錄的最高頻率的 2 倍。</b>人最高聽到 2 萬赫茲，所以 CD 每秒取樣 44,100 次、每次 16 個位元（65,536 種大小）、左右兩聲道：一分鐘大約 10 MB。';
    }
    var A = L.slider(root, '每個週期量幾次', 1, 24, 0.5, 4, function (v) { return v + ' 次'; }, upd), B = L.slider(root, '每次用幾個位元', 1, 8, 1, 4, function (v) { return v + ' 位元'; }, upd);
    out = L.out(root); upd();
  });
})();
