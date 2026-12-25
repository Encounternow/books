// 《英文》的互動元件。底層在 theme/lab-core.js。
(function () {
  var L = Lab, h = L.h, s = L.s;
  var RED = '#e5534b', GRN = '#3fa55b', BLU = '#2f81f7', YEL = '#e5a50a', PUR = '#8e6fd8';
  function clear(e) { while (e.firstChild) e.removeChild(e.firstChild); }
  function big(root) { return root.appendChild(h('p', { style: 'font-size:1.35em;font-weight:700;text-align:center;margin:10px 0;line-height:1.5' })); }

  // ---- 第 3 章：間隔複習 ----
  L.def('forgetting', function (root) {
    L.title(root, '複習幾次，一個月後還記得多少？');
    var PLAN = [[], [1], [1, 3], [1, 3, 7], [1, 3, 7, 14]], c = L.chart(480, 240, { xr: [0, 30], yr: [0, 105], xt: [0, 1, 3, 7, 14, 30].map(function (v) { return [v, String(v)]; }), yt: [0, 25, 50, 75, 100].map(function (v) { return [v, v + '%']; }), xl: '第幾天', yl: '記得多少' }), out;
    root.appendChild(c.el);
    function upd() {
      c.clear();
      var rv = PLAN[A.get()], t0 = 0, tau = 1.44, fl = 20, p = [], end;
      function R(x) { return fl + (100 - fl) * Math.exp(-(x - t0) / tau); }      // 掉到 fl 就不再掉；每複習一次 fl 變高、tau 變長
      rv.concat([30]).forEach(function (t) { for (var x = t0; x <= t + 1e-9; x += 0.1) p.push([x, R(x)]); end = R(t); if (t < 30) { c.dot(t, 100, 'd3'); t0 = t; tau *= 2.2; fl += 15; } });
      c.line(p, 'c2');
      out.innerHTML = (rv.length ? '在第 ' + rv.join('、') + ' 天各複習一次（綠點）' : '學完之後完全不複習') + '，第 30 天大約還記得 <b>' + Math.round(end) + '%</b>。' + (rv.length === 0 ? '<span class="warn">一個星期內就掉到三成以下。</span>不是你記性差，是每個人的大腦都這樣。' : rv.length < 3 ? '每複習一次，之後掉下來的速度就慢一些。' : '<span class="ok">四次複習，每次只要幾秒鐘，就能留住大部分。</span>') +
        '重點是「快忘記的時候」複習最有效，所以間隔要越拉越長：1 天、3 天、7 天、14 天。Anki 就是幫你算這個時間。（曲線是示意，每個人、每個字不一樣。）';
    }
    var A = L.slider(root, '複習幾次', 0, 4, 1, 0, function (v) { return v + ' 次'; }, upd);
    out = L.out(root); upd();
  });

  // ---- 第 4 章：語序 ----
  L.def('order', function (root) {
    L.title(root, '同一句話，中文和英文的順序');
    var S = [['我', 'I'], ['我姊姊', 'My sister'], ['那隻貓', 'The cat']], V = [['看到', 'saw', '他', 'him'], ['吃了', 'ate', '一顆蘋果', 'an apple'], ['找到', 'found', '一支筆', 'a pen']], P = [['在學校', 'at school'], ['在公園', 'in the park'], ['在廚房', 'in the kitchen']], T = [['昨天', 'yesterday'], ['今天早上', 'this morning'], ['上星期', 'last week']],
      i = [0, 0, 0, 0], zh = big(root), en = big(root), out;
    function chip(t, col) { return '<span style="background:' + col + ';border-radius:6px;padding:2px 8px;margin:0 2px;color:#111;white-space:nowrap">' + t + '</span>'; }
    function upd() {
      var a = S[i[0]], v = V[i[1]], p = P[i[2]], t = T[i[3]];
      zh.innerHTML = chip(a[0], '#b6e3ff') + chip(t[0], '#aceebb') + chip(p[0], '#aceebb') + chip(v[0], '#ffc1ba') + chip(v[2], '#fff1a8') + '。';
      en.innerHTML = chip(a[1], '#b6e3ff') + chip(v[1], '#ffc1ba') + chip(v[3], '#fff1a8') + chip(p[1], '#aceebb') + chip(t[1], '#aceebb') + '.';
      out.innerHTML = '藍色是主詞、紅色是動詞、黃色是受詞，這三塊是骨架；綠色的地點和時間是肉。中文把時間、地點塞在動詞<b>前面</b>；英文先把骨架「主詞 → 動詞 → 受詞」講完，再放<b>地點</b>，最後放<b>時間</b>。不管換哪個主詞、哪個動詞，順序都不變。照中文順序直翻成 "' + a[1] + ' ' + t[1] + ' ' + p[1] + ' ' + v[1] + ' ' + v[3] + '" 是最常見的錯。';
    }
    [[S, '誰'], [V, '做什麼'], [P, '在哪裡'], [T, '什麼時候']].forEach(function (g, k) { L.pick(root, g[0].map(function (q) { return q[0] + (k === 1 ? q[2] : ''); }), 0, function (j) { i[k] = j; upd(); }); });
    out = L.out(root); upd();
  });

  // ---- 第 5 章：複數 ----
  L.def('plural', function (root) {
    L.title(root, '這個名詞的複數怎麼變？');
    var W = [['cat', 'cats', '其他：直接加 s'], ['box', 'boxes', '字尾 x：加 es'], ['watch', 'watches', '字尾 ch：加 es'], ['dish', 'dishes', '字尾 sh：加 es'], ['baby', 'babies', '子音 + y：去 y 加 ies'], ['boy', 'boys', '母音 + y（oy）：直接加 s，不用改'], ['leaf', 'leaves', '字尾 f：改成 ves'], ['knife', 'knives', '字尾 fe：改成 ves'], ['child', 'children', '不規則：要背'], ['foot', 'feet', '不規則：要背'], ['water', '（沒有複數）', '不可數名詞：不加 s，也不用 a/an'], ['homework', '（沒有複數）', '不可數名詞：不加 s，也不用 a/an']],
      k = 0, b = big(root), out;
    function upd() { b.innerHTML = 'one ' + W[k][0] + ' → two <span style="color:' + RED + '">' + W[k][1] + '</span>'; if (W[k][1].charAt(0) === '（') b.innerHTML = W[k][0] + ' → <span style="color:' + RED + '">' + W[k][1] + '</span>'; out.innerHTML = '<b>' + W[k][0] + '</b>：' + W[k][2] + '。' + (k === 5 ? '注意 boy 和 baby 都是 y 結尾，但 y 前面是母音（a e i o u）就不用改。' : k >= 10 ? '要說「很多」用 some / a lot of：some ' + W[k][0] + '。' : '先看字尾的最後一兩個字母，再決定規則。'); }
    L.pick(root, W.map(function (q) { return q[0]; }), 0, function (i) { k = i; upd(); });
    out = L.out(root); upd();
  });

  // ---- 第 6 章：第三人稱單數 ----
  L.def('verbs', function (root) {
    L.title(root, '主詞換一下，動詞要不要加 s？');
    var S = [['I', 0], ['You', 0], ['We', 0], ['They', 0], ['My friends', 0], ['He', 1], ['She', 1], ['It', 1], ['My dad', 1], ['The cat', 1]], V = [['play', 'plays', '直接加 s'], ['watch', 'watches', '字尾 ch：加 es'], ['go', 'goes', '字尾 o：加 es'], ['study', 'studies', '子音 + y：去 y 加 ies'], ['have', 'has', '不規則：have → has']], a = 0, v = 0, b = big(root), out;
    function upd() {
      var third = S[a][1] === 1, obj = ['basketball', 'TV', 'to school', 'English', 'a dog'][v];
      b.innerHTML = S[a][0] + ' <span style="color:' + (third ? RED : BLU) + '">' + (third ? V[v][1] : V[v][0]) + '</span> ' + obj + '.';
      out.innerHTML = '主詞 <b>' + S[a][0] + '</b> ' + (third ? '是「他、她、它」那一類（第三人稱單數），動詞要變：' + V[v][0] + ' → <b>' + V[v][1] + '</b>（' + V[v][2] + '）。' : '不是第三人稱單數，動詞用原形 <b>' + V[v][0] + '</b>，什麼都不加。') + '判斷方法：把主詞換成 he / she / it 說得通，而且只有一個，就要加。My friends 可以換成 they，所以不加；My dad 可以換成 he，所以要加。只有「現在簡單式」才有這個規則。';
    }
    L.pick(root, S.map(function (q) { return q[0]; }), 0, function (i) { a = i; upd(); }); L.pick(root, V.map(function (q) { return q[0]; }), 0, function (i) { v = i; upd(); });
    out = L.out(root); upd();
  });

  // ---- 第 8 章：問句和否定句 ----
  L.def('helper', function (root) {
    L.title(root, '把一句話變成問句和否定句');
    var T = [['She is a teacher.', 'be 動詞 is 自己當幫手', 'Is she a teacher?', 'She is not a teacher.'], ['They are hungry.', 'be 動詞 are 自己當幫手', 'Are they hungry?', 'They are not hungry.'], ['He can swim.', '情態助動詞 can 自己當幫手', 'Can he swim?', 'He cannot swim.'],
      ['You like pizza.', '只有一般動詞 like，請 do 來幫', 'Do you like pizza?', 'You do not like pizza.'], ['She likes pizza.', '只有一般動詞 likes，主詞是 she，請 does 來幫；s 被 does 拿走，like 變回原形', 'Does she like pizza?', 'She does not like pizza.'], ['He went home.', '只有一般動詞 went（過去式），請 did 來幫；過去式被 did 拿走，went 變回 go', 'Did he go home?', 'He did not go home.']], k = 0, b = big(root), out;
    function upd() { b.innerHTML = T[k][0]; out.innerHTML = '幫手：' + T[k][1] + '。<br><b>問句</b>（幫手搬到句首）：<b style="color:' + BLU + '">' + T[k][2] + '</b><br><b>否定</b>（幫手後面加 not）：<b style="color:' + RED + '">' + T[k][3] + '</b><br>' + (k >= 4 ? '最常錯的地方：Does she <u>likes</u>…？、Did he <u>went</u>…？ 幫手已經把時態和 s 帶走了，後面的動詞一定是原形。' : '問句和否定句用的是同一個幫手，找到它，兩種句子都會造。'); }
    L.pick(root, T.map(function (q) { return q[0]; }), 0, function (i) { k = i; upd(); });
    out = L.out(root); upd();
  });

  // ---- 第 10 章：in / on / at ----
  L.def('inonat', function (root) {
    L.title(root, '這個時間前面用 in、on 還是 at？');
    var T = [['2025', 'in', '年'], ['July', 'in', '月'], ['summer', 'in', '季節'], ['the morning', 'in', '早上／下午／晚上'], ['Monday', 'on', '星期幾'], ['May 5th', 'on', '日期'], ['my birthday', 'on', '特定的一天'], ['Sunday morning', 'on', '有指定哪一天的早上，看「天」'], ['7 o\'clock', 'at', '幾點'], ['noon', 'at', '一個時間點'], ['night', 'at', '固定用法，要背']], k = 0, b = big(root), out, COL = { 'in': BLU, on: YEL, at: RED };
    function upd() { b.innerHTML = '<span style="color:' + COL[T[k][1]] + '">' + T[k][1] + '</span> ' + T[k][0]; out.innerHTML = '<b>' + T[k][0] + '</b> 是「' + T[k][2] + '」→ 用 <b>' + T[k][1] + '</b>。' + (T[k][1] === 'in' ? 'in 像一個大箱子，把一長段時間裝起來：年、月、季節、一天裡的一大段。' : T[k][1] === 'on' ? 'on 像放在日曆的某一格上：看得出是「哪一天」就用 on。' : 'at 像時鐘上的一個點。') + (k === 7 ? 'in the morning 但 on Sunday morning：前面多了一個「哪一天」，就跟著天走。' : k === 10 ? '白天的三段都用 in（in the morning / afternoon / evening），只有 night 用 at，而且不加 the。' : '範圍越大越用 in，越精確越用 at。'); }
    L.pick(root, T.map(function (q) { return q[0]; }), 0, function (i) { k = i; upd(); });
    out = L.out(root); upd();
  });

  // ---- 第 10 章：位置介系詞 ----
  L.def('prep', function (root) {
    L.title(root, '球在哪裡？');
    var P = [['in', 240, 110, '在裡面', '球被箱子包住。'], ['on', 240, 54, '在上面', '放在箱子上，有碰到。桌上、牆上、地板上都用 on。'], ['above', 240, 20, '在上方', '比箱子高，但沒有碰到。燈在桌子上方是 above。'], ['under', 240, 184, '在下面', '在箱子正下方。'], ['next to', 130, 120, '在旁邊', '緊鄰在左邊或右邊。也可以說 beside。'], ['behind', 316, 66, '在後面', '被箱子擋住一部分。'], ['in front of', 190, 158, '在前面', '比箱子靠近你，擋住箱子一角。三個字要一起背。'], ['between', 240, 110, '在兩個中間', '左右各有一個箱子，球夾在中間。between A and B。']], k = 0, fig = root.appendChild(L.svg(480, 210)), out;
    function upd() {
      clear(fig);
      var p = P[k], ball = s('circle', { cx: p[1], cy: p[2], r: 15, fill: RED });
      fig.appendChild(L.wire([[40, 170], [440, 170]], 'ax'));
      if (k === 7) { L.add(fig, [s('rect', { x: 110, y: 70, width: 90, height: 100, rx: 6, fill: YEL, opacity: .6, stroke: 'currentColor', 'stroke-width': 2 }), s('rect', { x: 280, y: 70, width: 90, height: 100, rx: 6, fill: YEL, opacity: .6, stroke: 'currentColor', 'stroke-width': 2 }), ball]); ball.setAttribute('cy', 152); }
      else { var box = s('rect', { x: 170, y: 70, width: 140, height: 100, rx: 6, fill: YEL, opacity: k === 0 ? .45 : .85, stroke: 'currentColor', 'stroke-width': 2 }); if (k === 5) L.add(fig, [ball, box]); else L.add(fig, [box, ball]); }
      out.innerHTML = 'The ball is <b>' + p[0] + '</b> the box' + (k === 7 ? 'es' : '') + '.　' + p[0] + ' ＝ ' + p[3] + '。' + p[4] + (k === 1 || k === 2 ? ' on 和 above 的差別只在「有沒有碰到」。' : '');
    }
    L.pick(root, P.map(function (q) { return q[0]; }), 0, function (i) { k = i; upd(); });
    out = L.out(root); upd();
  });
})();
