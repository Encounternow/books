// 《第一行程式》的互動元件。底層在 theme/lab-core.js。
(function () {
  var L = Lab, h = L.h, s = L.s;
  var RED = '#e5534b', GRN = '#3fa55b', BLU = '#2f81f7', YEL = '#e5a50a';
  function clear(e) { while (e.firstChild) e.removeChild(e.firstChild); }
  var MONO = 'font-family:ui-monospace,Menlo,Consolas,monospace;';
  var PRE = MONO + 'font-size:min(.86em,3.5vw);line-height:1.55;margin:.4em 0;padding:.5em .2em;border:1px solid rgba(128,128,128,.4);border-radius:8px;overflow-x:auto;white-space:pre;background:transparent;';
  var TERM = MONO + 'font-size:min(.86em,3.5vw);line-height:1.5;margin:.4em 0;padding:.5em .7em;border-radius:8px;background:#1f2328;color:#7ee787;min-height:2.6em;white-space:pre-wrap;word-break:break-all;';
  function esc(t) { return String(t).replace(/&/g, '&amp;').replace(/</g, '&lt;'); }
  // Python 的顯示方式
  function py(v) {
    if (typeof v === 'string') return '"' + v + '"';
    if (typeof v === 'boolean') return v ? 'True' : 'False';
    if (Array.isArray(v)) return '[' + v.map(py).join(', ') + ']';
    return String(v);
  }
  function pyf(x) { return Number.isInteger(x) ? x + '.0' : String(x); }   // 浮點數

  // 一步一步執行的共用畫面。o = { title, lines, build() → [步驟], controls(box, rebuild) }
  // 步驟 = { ln: 現在在第幾行（從 0 算，-1 = 結束）, vars: [[名字, 值]], local: { name, vars }, out: [字串], msg: 說明 }
  function tracer(root, o) {
    L.title(root, o.title);
    var steps = [], k = 0;
    var ctl = root.appendChild(h('div'));
    var codeEl = root.appendChild(h('pre', { style: PRE }));
    var varsEl = root.appendChild(h('div', { style: 'margin:.5em 0;min-height:3.2em' }));
    var outEl = root.appendChild(h('pre', { style: TERM }));
    function boxes(title, vars, col) {
      var d = h('div', { style: 'display:flex;flex-wrap:wrap;align-items:center;gap:6px;margin:.25em 0' }, h('span', { style: 'font-size:.85em;opacity:.75;min-width:4.5em', text: title }));
      if (!vars.length) d.appendChild(h('span', { style: 'font-size:.85em;opacity:.6', text: '（還沒有變數）' }));
      vars.forEach(function (v) {
        d.appendChild(h('span', { style: MONO + 'display:inline-block;border:1.5px solid ' + col + ';border-radius:6px;padding:.15em .5em;font-size:.92em' + (v[2] ? ';background:' + YEL + ';color:#000' : '') }, h('span', { style: 'opacity:.75', text: v[0] + ' ' }), h('b', { text: py(v[1]) })));
      });
      return d;
    }
    function show() {
      var st = steps[k];
      clear(codeEl);
      o.lines.forEach(function (ln, i) {
        var on = i === st.ln;
        codeEl.appendChild(h('div', { style: 'padding:0 .5em;' + (on ? 'background:' + YEL + ';color:#000;font-weight:700' : '') }, h('span', { style: 'display:inline-block;width:1.6em;opacity:.55;user-select:none', text: String(i + 1) }), (on ? '▶ ' : '  ') + ln));
      });
      clear(varsEl);
      varsEl.appendChild(boxes(o.frame || '變數', st.vars, BLU));
      if (st.local) varsEl.appendChild(boxes(st.local.name, st.local.vars, GRN));
      outEl.textContent = st.out.length ? st.out.join('\n') : '（畫面上還沒有東西）';
      outEl.style.opacity = st.out.length ? 1 : 0.6;
      msg.innerHTML = '<b>第 ' + k + ' 步／共 ' + (steps.length - 1) + ' 步</b>　' + st.msg;
    }
    L.button(root, '下一步 ▶', function () { if (k < steps.length - 1) k++; show(); });
    L.button(root, '◀ 上一步', function () { if (k > 0) k--; show(); });
    L.button(root, '跑到最後', function () { k = steps.length - 1; show(); });
    L.button(root, '重來', function () { k = 0; show(); });
    var msg = L.out(root);
    function rebuild() { steps = o.build(); k = 0; show(); }
    if (o.controls) o.controls(ctl, rebuild);
    rebuild();
  }
  // 幫忙組步驟的小工具
  function Rec(lines) {
    var steps = [{ ln: -1, vars: [], out: [], msg: '還沒開始。按「下一步」，Python 會從第 1 行開始做。' }], out = [];
    return {
      steps: steps,
      add: function (ln, vars, msg, local) { steps.push({ ln: ln, vars: vars, out: out.slice(), msg: msg, local: local || null }); },
      print: function (t) { out.push(t); },
      end: function (vars, msg) { steps.push({ ln: -1, vars: vars, out: out.slice(), msg: msg }); return steps; }
    };
  }

  // ---- 第 1 章：照著指令走的機器人 ----
  L.def('steps', function (root) {
    L.title(root, '寫一串指令，讓機器人走到旗子');
    var N = 5, U = 52, WALL = { '1,1': 1, '3,3': 1 }, FLAG = [3, 1], DIRS = [[0, -1], [1, 0], [0, 1], [-1, 0]], NAME = { F: '前進', L: '左轉', R: '右轉' };
    var prog = ['F', 'F', 'R', 'F'], fig = root.appendChild(L.svg(N * U + 20, N * U + 20)), list = root.appendChild(h('p', { style: 'margin:.4em 0;line-height:1.9' })), out;
    function run() {
      var x = 0, y = 4, d = 0, path = [[x, y]], crash = 0;
      for (var i = 0; i < prog.length && !crash; i++) {
        var c = prog[i];
        if (c === 'L') d = (d + 3) % 4; else if (c === 'R') d = (d + 1) % 4;
        else { var nx = x + DIRS[d][0], ny = y + DIRS[d][1]; if (nx < 0 || ny < 0 || nx >= N || ny >= N || WALL[nx + ',' + ny]) crash = i + 1; else { x = nx; y = ny; path.push([x, y]); } }
      }
      return { x: x, y: y, d: d, path: path, crash: crash };
    }
    function upd() {
      var r = run(); clear(fig);
      for (var i = 0; i < N; i++) for (var j = 0; j < N; j++) fig.appendChild(s('rect', { x: 10 + i * U, y: 10 + j * U, width: U, height: U, fill: WALL[i + ',' + j] ? '#6e7781' : 'none', stroke: 'currentColor', 'stroke-opacity': 0.35 }));
      fig.appendChild(L.txt(10 + FLAG[0] * U + U / 2, 10 + FLAG[1] * U + U / 2 + 9, '🚩', 'middle', 'big'));
      fig.appendChild(s('polyline', { points: L.pts(r.path.map(function (p) { return [10 + p[0] * U + U / 2, 10 + p[1] * U + U / 2]; })), fill: 'none', stroke: BLU, 'stroke-width': 4, 'stroke-linecap': 'round', 'stroke-linejoin': 'round', 'stroke-opacity': 0.55 }));
      var cx = 10 + r.x * U + U / 2, cy = 10 + r.y * U + U / 2;
      fig.appendChild(s('g', { transform: 'translate(' + cx + ',' + cy + ') rotate(' + r.d * 90 + ')' }, s('circle', { cx: 0, cy: 0, r: 17, fill: r.crash ? RED : BLU }), s('polygon', { points: '0,-15 9,2 -9,2', fill: '#fff' })));
      clear(list);
      list.appendChild(h('b', { text: '你的程式（' + prog.length + ' 個指令）：' }));
      if (!prog.length) list.appendChild(h('span', { text: '空的' }));
      prog.forEach(function (c, i) { list.appendChild(h('span', { style: 'display:inline-block;margin:0 2px;padding:0 .45em;border-radius:5px;border:1.5px solid ' + (r.crash === i + 1 ? RED : 'currentColor') + (r.crash === i + 1 ? ';background:' + RED + ';color:#fff' : ''), text: (i + 1) + ' ' + NAME[c] })); });
      var won = !r.crash && r.x === FLAG[0] && r.y === FLAG[1];
      out.innerHTML = r.crash ? '<span class="warn">第 ' + r.crash + ' 個指令「前進」撞到東西了。</span>機器人不會自己繞路、也不會猜你的意思——它只會照你寫的，一個一個做。刪掉最後幾個指令再想想。'
        : won ? '<span class="ok">到了！</span>你用了 <b>' + prog.length + '</b> 個指令。' + (prog.length <= 8 ? '這是最短的走法（8 個）。這一串「照順序做、每一步都講清楚」的指令，就是一個程式。' : '能不能更短？最少只要 8 個。同一件事可以有很多種寫法，有的比較省。')
          : '機器人照順序做完了你給的 ' + prog.length + ' 個指令，停在箭頭的位置，還沒到旗子。繼續加指令。灰色的格子是牆，不能走。（三角形指著機器人面對的方向；「左轉」「右轉」是站在原地轉，不會前進。）';
    }
    function addc(c) { return function () { if (prog.length < 24) prog.push(c); upd(); }; }
    L.button(root, '＋前進', addc('F')); L.button(root, '＋左轉', addc('L')); L.button(root, '＋右轉', addc('R'));
    L.button(root, '刪掉最後一個', function () { prog.pop(); upd(); }); L.button(root, '清空', function () { prog = []; upd(); });
    out = L.out(root); upd();
  });

  // ---- 第 2 章：變數與交換 ----
  L.def('vars', function (root) {
    var which = 0, PROG = [
      ['a = 3', 'b = 8', 'a = b', 'b = a', 'print(a, b)'],
      ['a = 3', 'b = 8', 'temp = a', 'a = b', 'b = temp', 'print(a, b)']];
    var o = {
      title: '把 a 和 b 的值交換：哪一種寫法才對？', lines: PROG[0],
      controls: function (box, rebuild) { L.pick(box, ['直接換（有問題）', '多用一個盒子'], 0, function (i) { which = i; o.lines = PROG[i]; rebuild(); }); },
      build: function () {
        var R = Rec();
        if (which === 0) {
          R.add(0, [['a', 3, 1]], '做了一個叫 a 的盒子，放進 3。');
          R.add(1, [['a', 3], ['b', 8, 1]], '做了一個叫 b 的盒子，放進 8。');
          R.add(2, [['a', 8, 1], ['b', 8]], '先看右邊：b 是 8。把 8 放進 a——<span class="warn">a 原來的 3 被蓋掉，再也找不回來了。</span>');
          R.add(3, [['a', 8], ['b', 8, 1]], '先看右邊：a 現在是 8（不是 3 了）。把 8 放進 b。');
          R.print('8 8'); R.add(4, [['a', 8], ['b', 8]], '印出來是 8 8，不是我們要的 8 3。');
          return R.end([['a', 8], ['b', 8]], '<span class="warn">失敗。</span>兩個盒子都變成 8。問題出在第 3 行：把東西放進盒子，裡面原來的東西就不見了。按上面的「多用一個盒子」看正確的寫法。');
        }
        R.add(0, [['a', 3, 1]], '做了一個叫 a 的盒子，放進 3。');
        R.add(1, [['a', 3], ['b', 8, 1]], '做了一個叫 b 的盒子，放進 8。');
        R.add(2, [['a', 3], ['b', 8], ['temp', 3, 1]], '先把 a 的值抄一份到第三個盒子 temp。現在 3 有備份了。');
        R.add(3, [['a', 8, 1], ['b', 8], ['temp', 3]], '把 b 的 8 放進 a。a 原來的 3 被蓋掉，但沒關係，temp 裡還有。');
        R.add(4, [['a', 8], ['b', 3, 1], ['temp', 3]], '把 temp 裡的 3 放進 b。');
        R.print('8 3'); R.add(5, [['a', 8], ['b', 3], ['temp', 3]], '印出 8 3。');
        return R.end([['a', 8], ['b', 3], ['temp', 3]], '<span class="ok">成功交換。</span>就像兩手各拿一杯飲料要對調，得先把其中一杯放到桌上。temp 就是那張桌子。');
      }
    };
    tracer(root, o);
  });

  // ---- 第 3 章：七種運算 ----
  L.def('calc', function (root) {
    L.title(root, '同樣兩個數，七種算法');
    var tb = root.appendChild(h('table', { style: 'margin:.5em auto;font-size:min(1em,4.2vw)' })), out;
    function upd() {
      var a = A.get(), b = B.get(); clear(tb);
      [['a + b', a + b, '加'], ['a - b', a - b, '減'], ['a * b', a * b, '乘'], ['a / b', pyf(a / b), '除'], ['a // b', Math.floor(a / b), '整除'], ['a % b', a % b, '餘數'], ['a ** b', Math.pow(a, b), '次方']].forEach(function (r) {
        tb.appendChild(h('tr', {}, h('td', { style: MONO + 'white-space:nowrap', text: r[0].replace('a', a).replace('b', b) }), h('td', { style: MONO + 'font-weight:700;text-align:right;white-space:nowrap', text: '→ ' + r[1] }), h('td', { style: 'font-size:.88em', text: r[2] })));
      });
      out.innerHTML = a + ' 除以 ' + b + '：<b>商是 ' + Math.floor(a / b) + '，餘數是 ' + (a % b) + '</b>，因為 ' + b + ' × ' + Math.floor(a / b) + ' ＋ ' + (a % b) + ' ＝ ' + a + '。' + (a % b === 0 ? '<span class="ok">餘數是 0，表示 ' + a + ' 可以被 ' + b + ' 整除</span>——「a % b == 0」是程式裡判斷「整除」「是不是偶數」最常用的寫法。' : '餘數不是 0，表示不能整除。') + ' 注意 <b>/</b> 的結果' + (Number.isInteger(a / b) ? '就算除得盡，也會寫成 ' + pyf(a / b) + '（帶小數點）。' : '是有小數的。');
    }
    var A = L.slider(root, 'a', 1, 20, 1, 17, String, upd), B = L.slider(root, 'b', 1, 9, 1, 5, String, upd);
    out = L.out(root); upd();
  });

  // ---- 第 4 章：if / elif / else ----
  L.def('branch', function (root) {
    L.title(root, '拉動分數，看 Python 問了哪幾個問題、走進哪一條路');
    var LINES = ['if score >= 90:', '    print("優")', 'elif score >= 80:', '    print("甲")', 'elif score >= 70:', '    print("乙")', 'elif score >= 60:', '    print("丙")', 'else:', '    print("丁")'];
    var codeEl, out, CUT = [90, 80, 70, 60], G = ['優', '甲', '乙', '丙', '丁'];
    function upd() {
      var sc = S.get(), hit = 4; for (var i = 0; i < 4; i++) if (sc >= CUT[i]) { hit = i; break; }
      clear(codeEl);
      LINES.forEach(function (ln, i) {
        var blk = Math.floor(i / 2), isCond = i % 2 === 0, mark = '  ', st = 'padding:0 .5em;';
        if (isCond && blk < 4 && blk <= hit) { mark = blk === hit ? '✔ ' : '✘ '; st += 'color:' + (blk === hit ? GRN : RED) + ';font-weight:700;'; }
        else if (isCond && blk === 4 && hit === 4) { mark = '✔ '; st += 'color:' + GRN + ';font-weight:700;'; }
        else if (!isCond && blk === hit) { mark = '▶ '; st += 'background:' + YEL + ';color:#000;font-weight:700;'; }
        else st += 'opacity:.45;';
        codeEl.appendChild(h('div', { style: st, text: mark + ln }));
      });
      var asked = Math.min(hit + 1, 4);
      out.innerHTML = 'score 是 <b>' + sc + '</b>。Python 從上面開始問，問了 <b>' + asked + '</b> 個條件' + (hit < 4 ? '，第 ' + (hit + 1) + ' 個成立（' + sc + ' >= ' + CUT[hit] + '）' : '，全部不成立，掉進 else') + '，印出<b>「' + G[hit] + '」</b>。' + (hit < 3 ? '<span class="ok">一旦有一個成立，後面的 elif 和 else 就全部跳過、連問都不問。</span>所以雖然 ' + sc + ' 也大於 ' + CUT[hit + 1] + '，但不會再印一次。' : hit === 3 ? '前三個都不成立才會問到這裡——所以走到這一行的時候，已經可以確定 score 小於 70。' : '<b>else 不用寫條件</b>：它接住「上面全都不是」的所有情況。') + '（淡掉的是沒有被執行的行。）';
    }
    var S = L.slider(root, 'score', 0, 100, 1, 85, String, upd);
    codeEl = root.appendChild(h('pre', { style: PRE })); out = L.out(root); upd();
  });

  // ---- 第 5 章：迴圈累加 ----
  L.def('loop', function (root) {
    var n = 4, N;
    tracer(root, {
      title: '從 1 加到 n：迴圈每一圈做了什麼', lines: ['total = 0', 'for i in range(1, n + 1):', '    total = total + i', 'print(total)'],
      controls: function (box, rebuild) { N = L.slider(box, 'n', 1, 8, 1, 4, String, function (v) { n = v; rebuild(); }); },
      build: function () {
        var R = Rec(), t = 0;
        R.add(0, [['n', n], ['total', 0, 1]], '在迴圈開始之前，先準備一個盒子 total，從 0 開始。');
        for (var i = 1; i <= n; i++) {
          R.add(1, [['n', n], ['total', t], ['i', i, 1]], '第 ' + i + ' 圈：range(1, ' + (n + 1) + ') 交出下一個數 <b>' + i + '</b>，放進 i。');
          R.add(2, [['n', n], ['total', t + i, 1], ['i', i]], '先算右邊：total 是 ' + t + '，i 是 ' + i + '，' + t + ' ＋ ' + i + ' ＝ ' + (t + i) + '。放回 total。'); t += i;
        }
        R.add(1, [['n', n], ['total', t], ['i', n]], 'range(1, ' + (n + 1) + ') 的數字發完了（不包含 ' + (n + 1) + '），迴圈結束。');
        R.print(String(t)); R.add(3, [['n', n], ['total', t], ['i', n]], '這一行沒有縮排，所以它在迴圈<b>外面</b>，只做一次。印出 ' + t + '。');
        return R.end([['n', n], ['total', t], ['i', n]], '迴圈裡的那一行總共做了 <b>' + n + '</b> 次。1 加到 ' + n + ' 是 <b>' + t + '</b>（可以用 n × (n ＋ 1) ÷ 2 ＝ ' + n + ' × ' + (n + 1) + ' ÷ 2 驗算）。把 n 拉大，程式一個字都不用改。');
      }
    });
  });

  // ---- 第 6 章：函式呼叫 ----
  L.def('func', function (root) {
    tracer(root, {
      title: '呼叫函式的時候，Python 跳到哪裡去了？', frame: '主程式', lines: ['def double(n):', '    result = n * 2', '    return result', '', 'x = 5', 'y = double(x)', 'z = double(y) + 1', 'print(x, y, z)'],
      build: function () {
        var R = Rec();
        R.add(0, [], 'def 只是「把這台機器做好、取名叫 double」。<b>裡面的兩行現在不會執行</b>，Python 直接跳過。');
        R.add(4, [['x', 5, 1]], '主程式真正的第一個動作：x 是 5。');
        R.add(5, [['x', 5]], '看到 double(x)：先把 x 的值 5 拿出來，準備跳進函式。這一行還沒做完，Python 記住「等一下要回到這裡」。');
        R.add(0, [['x', 5]], '進到函式。Python 開一張新的桌面，參數 n 接到 5。', { name: 'double 裡', vars: [['n', 5, 1]] });
        R.add(1, [['x', 5]], 'n 是 5，5 × 2 ＝ 10，放進 result。這個 result 只存在函式的桌面上。', { name: 'double 裡', vars: [['n', 5], ['result', 10, 1]] });
        R.add(2, [['x', 5]], 'return：把 10 交回去，函式結束，這張桌面收掉。', { name: 'double 裡', vars: [['n', 5], ['result', 10]] });
        R.add(5, [['x', 5], ['y', 10, 1]], '回到剛剛那一行。double(x) 這幾個字「變成」10，所以 y ＝ 10。');
        R.add(6, [['x', 5], ['y', 10]], '又呼叫一次，這次丟進去的是 y 的值 10。');
        R.add(0, [['x', 5], ['y', 10]], '開一張<b>全新的</b>桌面，n 接到 10。上一次的 n 和 result 早就不在了。', { name: 'double 裡', vars: [['n', 10, 1]] });
        R.add(1, [['x', 5], ['y', 10]], '10 × 2 ＝ 20。', { name: 'double 裡', vars: [['n', 10], ['result', 20, 1]] });
        R.add(2, [['x', 5], ['y', 10]], '把 20 交回去。', { name: 'double 裡', vars: [['n', 10], ['result', 20]] });
        R.add(6, [['x', 5], ['y', 10], ['z', 21, 1]], 'double(y) 變成 20，再加 1，z ＝ 21。');
        R.print('5 10 21'); R.add(7, [['x', 5], ['y', 10], ['z', 21]], '印出三個變數。x 還是 5——函式拿到的是 5 這個值的副本，沒有動到 x。');
        return R.end([['x', 5], ['y', 10], ['z', 21]], '同一個函式用了兩次，每次都是「跳進去 → 算 → 帶著結果跳回來」。注意主程式這邊從頭到尾都沒有 n 和 result：<b>函式裡的變數，外面看不到。</b>');
      }
    });
  });

  // ---- 第 7 章：清單 ----
  L.def('list', function (root) {
    L.title(root, '對一個清單做各種操作');
    var a = [85, 92, 78], POOL = [60, 95, 71, 88, 54, 100, 67], pk = 0, last = 'scores = [85, 92, 78]', note = '一開始有三筆分數。', fig = root.appendChild(L.svg(480, 96)), cmd = root.appendChild(h('pre', { style: TERM })), out;
    function upd() {
      clear(fig);
      var n = a.length, cw = Math.min(56, 460 / Math.max(n, 1)), x0 = (480 - n * cw) / 2, ii = Math.min(I.get(), n - 1);
      a.forEach(function (v, i) {
        L.add(fig, [s('rect', { x: x0 + i * cw, y: 30, width: cw, height: 40, fill: i === ii ? YEL : 'none', stroke: 'currentColor', 'stroke-width': 1.5 }), s('text', { x: x0 + i * cw + cw / 2, y: 56, 'text-anchor': 'middle', 'class': 'b', fill: i === ii ? '#000' : 'currentColor', text: String(v) }), L.txt(x0 + i * cw + cw / 2, 22, String(i), 'middle', 'sm'), L.txt(x0 + i * cw + cw / 2, 88, String(i - n), 'middle', 'sm')]);
      });
      if (!n) fig.appendChild(L.txt(240, 54, '[ ]　空的清單', 'middle', ''));
      cmd.textContent = '>>> ' + last + '\n>>> scores\n' + py(a);
      out.innerHTML = note + '<br>現在 <b>len(scores) ＝ ' + n + '</b>' + (n ? '，索引從 0 到 ' + (n - 1) + '。黃色那格是 <b style="' + MONO + '">scores[' + ii + ']</b> ＝ <b>' + a[ii] + '</b>，也可以寫成 <b style="' + MONO + '">scores[' + (ii - n) + ']</b>。sum ＝ ' + a.reduce(function (p, c) { return p + c; }, 0) + '，max ＝ ' + Math.max.apply(null, a) + '，min ＝ ' + Math.min.apply(null, a) + '。<span class="warn">scores[' + n + '] 不存在</span>——最後一格是 ' + (n - 1) + '，不是 ' + n + '。' : '。空的清單沒有任何一格，連 scores[0] 都會出錯（IndexError）。');
    }
    var I = L.slider(root, '看第幾格（索引）', 0, 7, 1, 0, String, function () { upd(); });
    L.button(root, 'append（加到最後）', function () { if (a.length >= 8) { note = '<span class="warn">這個畫面最多放 8 格，先 pop 幾個。</span>（真的清單沒有這個限制。）'; upd(); return; } var v = POOL[pk++ % POOL.length]; a.push(v); last = 'scores.append(' + v + ')'; note = 'append 把新的值接在最後面，其他格不動。'; upd(); });
    L.button(root, 'pop（拿掉最後）', function () { if (!a.length) { note = '<span class="warn">空的清單不能 pop（IndexError）。</span>'; upd(); return; } var v = a.pop(); last = 'scores.pop()'; note = 'pop 把最後一個拿掉，並且把它交給你：這次拿到 ' + v + '。'; upd(); });
    L.button(root, 'insert(0, …)（插到最前）', function () { if (a.length >= 8) { note = '<span class="warn">這個畫面最多放 8 格，先 pop 幾個。</span>'; upd(); return; } var v = POOL[pk++ % POOL.length]; a.unshift(v); last = 'scores.insert(0, ' + v + ')'; note = 'insert(0, ' + v + ') 插到最前面：<b>原來每一格的索引都加了 1</b>。'; upd(); });
    L.button(root, 'sort（由小到大）', function () { a.sort(function (p, q) { return p - q; }); last = 'scores.sort()'; note = 'sort 直接把這個清單重新排好。排完之後 scores[0] 就是最小的，scores[-1] 就是最大的。'; upd(); });
    L.button(root, 'reverse（倒過來）', function () { a.reverse(); last = 'scores.reverse()'; note = 'reverse 把順序整個顛倒。'; upd(); });
    out = L.out(root); upd();
  });

  // ---- 第 8 章：追蹤找蟲 ----
  L.def('bug', function (root) {
    var fixed = 0;
    var o = {
      title: '平均應該是 90，程式卻印出 33.3…。蟲在哪一行？', lines: [],
      controls: function (box, rebuild) { L.pick(box, ['有蟲的版本', '修好的版本'], 0, function (i) { fixed = i; rebuild(); }); },
      build: function () {
        var sc = [80, 90, 100], R = Rec(), t = 0;
        o.lines.length = 0; ['scores = [80, 90, 100]', 'total = 0', 'for s in scores:', fixed ? '    total = total + s' : '    total = s', 'average = total / len(scores)', 'print(average)'].forEach(function (x) { o.lines.push(x); });
        R.add(0, [['scores', sc, 1]], '三筆分數。心算一下：80 ＋ 90 ＋ 100 ＝ 270，270 ÷ 3 ＝ 90。<b>先知道正確答案，才知道程式有沒有錯。</b>');
        R.add(1, [['scores', sc], ['total', 0, 1]], 'total 從 0 開始。');
        sc.forEach(function (v, i) {
          R.add(2, [['scores', sc], ['total', t], ['s', v, 1]], '第 ' + (i + 1) + ' 圈：s 拿到 ' + v + '。');
          var nt = fixed ? t + v : v;
          R.add(3, [['scores', sc], ['total', nt, 1], ['s', v]], fixed ? 'total 是 ' + t + '，加上 ' + v + ' 變成 ' + nt + '。' : 'total 變成 ' + v + '。' + (i === 0 ? '到這裡還看不出問題（0 ＋ 80 也是 80）。' : '<span class="warn">等一下——應該是 ' + (sc.slice(0, i + 1).reduce(function (p, c) { return p + c; }, 0)) + ' 才對。上一圈的 ' + t + ' 不見了。</span>'));
          t = nt;
        });
        var avg = t / 3;
        R.add(4, [['scores', sc], ['total', t], ['s', 100], ['average', avg, 1]], t + ' ÷ 3 ＝ ' + pyf(avg) + '。' + (fixed ? '' : '這一行的算法本身沒有錯，是它拿到的 total 已經錯了。'));
        R.print(pyf(avg)); R.add(5, [['scores', sc], ['total', t], ['s', 100], ['average', avg]], '印出結果。');
        return R.end([['scores', sc], ['total', t], ['s', 100], ['average', avg]], fixed ? '<span class="ok">90.0，和心算的一樣。</span>修的地方只有第 4 行：total = s 改成 total = total + s。' : '<span class="warn">印出 33.3…，不是 90。</span>程式沒有當掉、Python 也沒有抱怨——這是<b>邏輯錯誤</b>。一步一步看 total：80 → 90 → 100，它沒有「累加」，只是每一圈被換成新的 s。<b>蟲在第 4 行</b>，雖然錯的數字是在第 6 行才印出來。按上面的「修好的版本」比較。');
      }
    };
    tracer(root, o);
  });

  // ---- 第 9 章：線性搜尋和二分搜尋 ----
  L.def('search', function (root) {
    L.title(root, '在 31 個排好的數字裡找一個數：兩種找法各要看幾格？');
    var A = []; for (var i = 0; i < 31; i++) A.push(3 + i * 3 + (i * 7) % 3);        // 遞增、不連續
    var fig = root.appendChild(L.svg(480, 150)), out, CW = 15;
    function row(y, label, seen, found) {
      fig.appendChild(L.txt(6, y - 6, label, 'start', 'sm b'));
      A.forEach(function (v, i) {
        var k = seen.indexOf(i);
        fig.appendChild(s('rect', { x: 6 + i * CW, y: y, width: CW, height: 30, fill: i === found ? GRN : k >= 0 ? YEL : 'none', stroke: 'currentColor', 'stroke-opacity': 0.5 }));
        if (k >= 0 && seen.length <= 6) fig.appendChild(s('text', { x: 6 + i * CW + CW / 2, y: y + 44, 'text-anchor': 'middle', 'class': 'sm', text: String(k + 1) }));
      });
    }
    function upd() {
      clear(fig);
      var t = T.get(), lin = [], bin = [], lf = -1, bf = -1;
      for (var i = 0; i < A.length; i++) { lin.push(i); if (A[i] === t) { lf = i; break; } if (A[i] > t) break; }
      var lo = 0, hi = A.length - 1;
      while (lo <= hi) { var m = (lo + hi) >> 1; bin.push(m); if (A[m] === t) { bf = m; break; } if (A[m] < t) lo = m + 1; else hi = m - 1; }
      row(24, '線性搜尋：從頭一格一格看', lin, lf); row(98, '二分搜尋：每次看中間，丟掉一半（小字是看的順序）', bin, bf);
      out.innerHTML = '要找 <b>' + t + '</b>。' + (bf >= 0 ? '它在索引 ' + bf + '。' : '<span class="warn">清單裡沒有這個數。</span>') + '線性搜尋看了 <b>' + lin.length + '</b> 格' + (bf < 0 ? '（看到比 ' + t + ' 大的就可以停，因為後面只會更大）' : '') + '；二分搜尋看了 <b>' + bin.length + '</b> 格。31 個數字，二分搜尋<b>最多只要 5 格</b>：31 → 15 → 7 → 3 → 1。' + (lin.length < bin.length ? '這次線性搜尋比較快——要找的東西剛好在很前面的時候會這樣。但把滑桿往右拉，差距就出來了。' : '') + '（黃色＝看過的格子，綠色＝找到的。清單裡的數字：' + A.slice(0, 6).join('、') + '… 一直到 ' + A[30] + '。）';
    }
    var T = L.slider(root, '要找的數', 1, 100, 1, 79, String, upd);
    out = L.out(root); upd();
  });

  // ---- 第 10 章：三種排序 ----
  L.def('sort', function (root) {
    L.title(root, '看三種排序法一步一步怎麼動');
    var DATA = [[5, 2, 9, 1, 6, 8, 3, 7], [1, 2, 3, 5, 6, 7, 8, 9], [9, 8, 7, 6, 5, 3, 2, 1]], DN = ['亂的', '已經排好的', '完全倒過來的'], frames = [], k = 0, fig, out, alg = 0, dat = 0;
    function build() {
      var a = DATA[dat].slice(), n = a.length, cmp = 0, mov = 0, i, j; frames = [];
      function snap(hi, done, msg) { frames.push({ a: a.slice(), hi: hi, done: done, cmp: cmp, mov: mov, msg: msg }); }
      snap([], function () { return false; }, '還沒開始。');
      if (alg === 0) {
        for (i = 0; i < n - 1; i++) {
          var m = i;
          for (j = i + 1; j < n; j++) { cmp++; if (a[j] < a[m]) m = j; }
          var d0 = i; if (m !== i) { var t = a[i]; a[i] = a[m]; a[m] = t; mov++; }
          (function (i, m) { snap([i, m], function (x) { return x <= i; }, '第 ' + (i + 1) + ' 輪：在還沒排好的 ' + (n - i) + ' 個裡比了 ' + (n - i - 1) + ' 次，找到最小的 ' + a[i] + (m !== i ? '，和第 ' + (i + 1) + ' 格交換。' : '，它本來就在位置上，不用換。')); })(i, m);
        }
      } else if (alg === 1) {
        for (i = 1; i < n; i++) {
          var key = a[i], c0 = cmp; j = i - 1;
          while (j >= 0) { cmp++; if (a[j] > key) { a[j + 1] = a[j]; mov++; j--; } else break; }
          a[j + 1] = key;
          (function (i, p, c) { snap([p], function (x) { return x <= i; }, '拿起第 ' + (i + 1) + ' 張（' + key + '），往左比了 ' + c + ' 次，' + (p === i ? '不用動。' : '插到第 ' + (p + 1) + ' 格，中間 ' + (i - p) + ' 張各往右讓一格。')); })(i, j + 1, cmp - c0);
        }
      } else {
        for (i = 0; i < n - 1; i++) {
          var sw = 0;
          for (j = 0; j < n - 1 - i; j++) { cmp++; if (a[j] > a[j + 1]) { var t2 = a[j]; a[j] = a[j + 1]; a[j + 1] = t2; mov++; sw++; } }
          (function (i, sw) { snap([n - 1 - i], function (x) { return x >= n - 1 - i; }, '第 ' + (i + 1) + ' 趟：相鄰的兩兩比較，前面比後面大就交換（這一趟換了 ' + sw + ' 次）。這一趟最大的 ' + a[n - 1 - i] + ' 像泡泡一樣浮到右邊。' + (sw === 0 ? '<b>一次都沒換，表示已經排好，可以提早結束。</b>' : '')); })(i, sw);
          if (!sw) break;
        }
      }
      snap([], function () { return true; }, '<span class="ok">排好了。</span>總共比較 <b>' + cmp + '</b> 次、' + (alg === 1 ? '搬動' : '交換') + ' <b>' + mov + '</b> 次。' + (alg === 0 ? '選擇排序不管資料長什麼樣子，8 個數字一定比 7＋6＋5＋4＋3＋2＋1 ＝ 28 次。' : alg === 1 ? (dat === 1 ? '資料本來就排好時，插入排序每張只要比 1 次——這是它最大的優點。' : dat === 2 ? '完全倒過來是插入排序最慘的情況：每張都要一路搬到最左邊。' : '插入排序比較的次數會看資料有多亂。') : (dat === 1 ? '氣泡排序走一趟發現沒有東西要換，就知道排好了。' : '氣泡排序交換的次數很多，通常是三種裡最慢的。')));
      k = 0;
    }
    function upd() {
      var f = frames[k]; clear(fig);
      f.a.forEach(function (v, i) {
        var hot = f.hi.indexOf(i) >= 0, done = f.done(i);
        L.add(fig, [s('rect', { x: 28 + i * 54, y: 150 - v * 14, width: 44, height: v * 14, rx: 4, fill: hot ? YEL : done ? GRN : BLU, 'fill-opacity': hot || done ? 1 : 0.55 }), L.txt(50 + i * 54, 168, String(v), 'middle', 'b')]);
      });
      out.innerHTML = '<b>' + ['選擇排序', '插入排序', '氣泡排序'][alg] + '</b>，資料是' + DN[dat] + '。第 ' + k + ' 步／共 ' + (frames.length - 1) + ' 步。目前比較 <b>' + f.cmp + '</b> 次，' + (alg === 1 ? '搬動' : '交換') + ' <b>' + f.mov + '</b> 次。<br>' + f.msg + '（綠色＝已經在最後的位置上' + (alg === 1 ? '或已經排進左邊' : '') + '，黃色＝這一步動到的。）';
    }
    L.pick(root, ['選擇排序', '插入排序', '氣泡排序'], 0, function (i) { alg = i; build(); upd(); });
    L.pick(root, DN, 0, function (i) { dat = i; build(); upd(); });
    fig = root.appendChild(L.svg(480, 176));
    L.button(root, '下一步 ▶', function () { if (k < frames.length - 1) k++; upd(); }); L.button(root, '◀ 上一步', function () { if (k > 0) k--; upd(); }); L.button(root, '跑到最後', function () { k = frames.length - 1; upd(); }); L.button(root, '重來', function () { k = 0; upd(); });
    out = L.out(root); build(); upd();
  });

  // ---- 第 11 章：成長 ----
  L.def('growth', function (root) {
    L.title(root, '資料變多，四種方法各要做幾步、花多久？');
    var NS = [10, 100, 1000, 1e4, 1e5, 1e6, 1e7, 1e8, 1e9], NAME = ['十', '一百', '一千', '一萬', '十萬', '一百萬', '一千萬', '一億', '十億'], tb = root.appendChild(h('div', { style: 'margin:.5em 0' })), out;
    function f3(v) { var t = v >= 100 ? String(Math.round(v)) : v >= 10 ? v.toFixed(1) : v.toFixed(2); return t.indexOf('.') >= 0 ? t.replace(/\.?0+$/, '') : t; }
    function big(x) {
      if (x < 1e4) return String(Math.round(x));
      if (x < 1e8) return f3(x / 1e4) + ' 萬';
      if (x < 1e12) return f3(x / 1e8) + ' 億';
      if (x < 1e16) return f3(x / 1e12) + ' 兆';
      return f3(x / 1e16) + ' 京';
    }
    function dur(sec) {
      if (sec < 0.001) return '不到千分之一秒';
      if (sec < 1) return f3(sec * 1000) + ' 毫秒';
      if (sec < 60) return f3(sec) + ' 秒';
      if (sec < 3600) return f3(sec / 60) + ' 分鐘';
      if (sec < 86400) return f3(sec / 3600) + ' 小時';
      if (sec < 86400 * 365) return f3(sec / 86400) + ' 天';
      return big(sec / 86400 / 365) + ' 年';
    }
    function upd() {
      var n = NS[S.get()], lg = Math.log(n) / Math.LN2; clear(tb);
      [['二分搜尋', 'log n', Math.ceil(lg)], ['線性搜尋', 'n', n], ['合併排序', 'n × log n', n * lg], ['選擇排序', 'n × n', n * n]].forEach(function (r) {
        var t = r[2] / 1e8;
        tb.appendChild(h('div', { style: 'display:flex;flex-wrap:wrap;justify-content:space-between;gap:.1em 1em;padding:.35em .2em;border-bottom:1px solid rgba(128,128,128,.3)' },
          h('span', {}, h('b', { text: r[0] }), h('span', { style: MONO + 'opacity:.75;margin-left:.6em', text: r[1] })),
          h('span', { style: 'margin-left:auto;text-align:right' }, big(r[2]) + ' 步　', h('b', { style: t > 3600 ? 'color:' + RED : t > 1 ? 'color:' + YEL : '', text: dur(t) }))));
      });
      out.innerHTML = '資料有 <b>' + NAME[S.get()] + '</b>筆。右邊的時間是假設電腦每秒做一億步。' + (n <= 1000 ? '資料少的時候，四種都是一眨眼——<b>這時候用哪一種都沒差</b>，選最好寫的就好。' : n <= 1e5 ? '開始拉開了：n × n 的做法已經要等上 ' + dur(n * n / 1e8) + '，其他三種還是瞬間。' : '<span class="warn">n × n 的做法要 ' + dur(n * n / 1e8) + '</span>，n × log n 只要 ' + dur(n * lg / 1e8) + '。同一台電腦、同一份資料，差別只在<b>方法</b>。') + ' 注意二分搜尋：資料從十筆變成十億筆（一億倍），步數只從 4 變成 30。（「每秒一億步」是個方便估算的整數，真實的電腦快慢差很多，但不影響誰快誰慢。）';
    }
    var S = L.slider(root, '資料筆數 n', 0, 8, 1, 3, function (v) { return NAME[v]; }, upd);
    out = L.out(root); upd();
  });

  // ---- 第 12 章：河內塔 ----
  L.def('hanoi', function (root) {
    L.title(root, '河內塔：一次搬一片，大的不能壓小的');
    var n = 3, moves = [], k = 0, fig = root.appendChild(L.svg(480, 170)), out, COL = ['#ff7b72', '#ffd33d', '#54aeff', '#7ee787', '#d2a8ff', '#ffa657'];
    function gen(m, a, b, c) { if (m === 0) return; gen(m - 1, a, c, b); moves.push([m, a, c]); gen(m - 1, b, a, c); }
    function build() { moves = []; gen(n, 0, 1, 2); k = 0; }
    function upd() {
      var pegs = [[], [], []], i;
      for (i = n; i >= 1; i--) pegs[0].push(i);
      for (i = 0; i < k; i++) pegs[moves[i][2]].push(pegs[moves[i][1]].pop());
      clear(fig);
      fig.appendChild(s('rect', { x: 10, y: 140, width: 460, height: 5, fill: 'currentColor' }));
      for (var p = 0; p < 3; p++) {
        var px = 86 + p * 154;
        L.add(fig, [s('rect', { x: px - 3, y: 30, width: 6, height: 110, fill: 'currentColor', 'fill-opacity': 0.5 }), L.txt(px, 162, 'ABC'[p], 'middle', 'b')]);
        pegs[p].forEach(function (d, j) { var w = 26 + d * 18; fig.appendChild(s('rect', { x: px - w / 2, y: 122 - j * 17, width: w, height: 16, rx: 5, fill: COL[d - 1], stroke: (k > 0 && moves[k - 1][0] === d && moves[k - 1][2] === p) ? 'currentColor' : 'none', 'stroke-width': 2.5 })); });
      }
      var total = moves.length, mv = k > 0 ? moves[k - 1] : null;
      out.innerHTML = '<b>' + n + '</b> 片，最少要搬 2 的 ' + n + ' 次方減 1 ＝ <b>' + total + '</b> 次。現在是第 <b>' + k + '</b> 次' + (mv ? '：把第 ' + mv[0] + ' 號（' + (mv[0] === n ? '最大那片' : mv[0] === 1 ? '最小那片' : '中間的') + '）從 ' + 'ABC'[mv[1]] + ' 搬到 ' + 'ABC'[mv[2]] + '。' : '，還沒開始。') + (k === total ? '<span class="ok">完成！</span>' : '') + (mv && mv[0] === n ? '<span class="ok">最大那片只搬這一次</span>——在它之前的 ' + (Math.pow(2, n - 1) - 1) + ' 次是「把上面 ' + (n - 1) + ' 片搬去 B」，在它之後的 ' + (Math.pow(2, n - 1) - 1) + ' 次是「把那 ' + (n - 1) + ' 片搬來 C」。' : '') + ' 每多一片，次數就變成<b>兩倍再加 1</b>：1、3、7、15、31、63。';
    }
    var S = L.slider(root, '幾片', 1, 6, 1, 3, String, function (v) { n = v; build(); upd(); });
    L.button(root, '下一步 ▶', function () { if (k < moves.length) k++; upd(); }); L.button(root, '◀ 上一步', function () { if (k > 0) k--; upd(); }); L.button(root, '跑到最後', function () { k = moves.length; upd(); }); L.button(root, '重來', function () { k = 0; upd(); });
    out = L.out(root); build(); upd();
  });

  // ---- 第 13 章：生命遊戲 ----
  L.def('life', function (root) {
    L.title(root, '生命遊戲：按格子可以點亮或熄掉');
    var N = 14, U = 30, g = [], gen = 0, fig = root.appendChild(L.svg(N * U + 2, N * U + 2)), out, last = '';
    var PAT = { '滑翔機': [[1, 0], [2, 1], [0, 2], [1, 2], [2, 2]], '閃爍燈': [[5, 6], [6, 6], [7, 6]], '方塊': [[6, 6], [7, 6], [6, 7], [7, 7]], 'R 形': [[7, 5], [8, 5], [6, 6], [7, 6], [7, 7]] }, NAMES = ['滑翔機', '閃爍燈', '方塊', 'R 形'];
    function blank() { g = []; for (var i = 0; i < N; i++) { g.push([]); for (var j = 0; j < N; j++) g[i].push(0); } }
    function load(name) { blank(); PAT[name].forEach(function (p) { g[p[1]][p[0]] = 1; }); gen = 0; last = ''; }
    function nb(r, c) { var t = 0; for (var dr = -1; dr <= 1; dr++) for (var dc = -1; dc <= 1; dc++) { if (!dr && !dc) continue; var rr = r + dr, cc = c + dc; if (rr >= 0 && cc >= 0 && rr < N && cc < N) t += g[rr][cc]; } return t; }
    function step() {
      var ng = [], born = 0, die = 0;
      for (var r = 0; r < N; r++) { ng.push([]); for (var c = 0; c < N; c++) { var k = nb(r, c), v = g[r][c] ? (k === 2 || k === 3 ? 1 : 0) : (k === 3 ? 1 : 0); if (v && !g[r][c]) born++; if (!v && g[r][c]) die++; ng[r].push(v); } }
      g = ng; gen++; last = '這一代誕生 ' + born + ' 格、死掉 ' + die + ' 格。' + (born + die === 0 ? '<b>完全沒有變化：這個圖形是穩定的。</b>' : '');
    }
    function upd() {
      clear(fig); var live = 0;
      for (var r = 0; r < N; r++) for (var c = 0; c < N; c++) (function (r, c) {
        live += g[r][c];
        fig.appendChild(s('rect', { x: 1 + c * U, y: 1 + r * U, width: U, height: U, fill: g[r][c] ? YEL : 'transparent', stroke: 'currentColor', 'stroke-opacity': 0.3, style: 'cursor:pointer', role: 'button', 'aria-label': '第 ' + (r + 1) + ' 列第 ' + (c + 1) + ' 行', onclick: function () { g[r][c] = g[r][c] ? 0 : 1; last = ''; upd(); } }));
      })(r, c);
      out.innerHTML = '第 <b>' + gen + '</b> 代，活著的有 <b>' + live + '</b> 格。' + last + (live === 0 ? '<span class="warn">全部死光了。</span>選一個圖形，或自己點幾格。' : '') + ' 規則只有兩條：活的格子有 2 或 3 個鄰居才活得下去；空的格子剛好有 3 個鄰居就誕生。每一格都<b>同時</b>照這兩條規則決定下一代。（格子外面當作永遠是空的。）';
    }
    L.pick(root, NAMES, 0, function (i) { load(NAMES[i]); upd(); });
    L.button(root, '下一代 ▶', function () { step(); upd(); }); L.button(root, '跑 10 代', function () { for (var i = 0; i < 10; i++) step(); upd(); }); L.button(root, '清空', function () { blank(); gen = 0; last = ''; upd(); });
    out = L.out(root); load('滑翔機'); upd();
  });

  // ---- 第 13 章：凱薩密碼 ----
  L.def('caesar', function (root) {
    L.title(root, '凱薩密碼：每個字母往後移幾格');
    var inp = h('input', { type: 'text', value: 'HELLO WORLD', maxlength: 30, 'aria-label': '要加密的英文', style: 'width:100%;box-sizing:border-box;' + MONO }), out;
    root.appendChild(h('p', { style: 'margin:.4em 0' }, inp));
    function enc(t, k) { return t.toUpperCase().replace(/[A-Z]/g, function (ch) { return String.fromCharCode((ch.charCodeAt(0) - 65 + k) % 26 + 65); }); }
    function upd() {
      var k = K.get(), t = inp.value.toUpperCase(), c = enc(t, k), first = (t.match(/[A-Z]/) || ['A'])[0], f2 = enc(first, k);
      out.innerHTML = '明文 <b style="' + MONO + '">' + esc(t || '（空的）') + '</b><br>密文 <b style="' + MONO + 'color:' + RED + '">' + esc(c || '（空的）') + '</b><br>位移 <b>' + k + '</b>：' + first + ' 是第 ' + (first.charCodeAt(0) - 65) + ' 個字母（從 0 算），(' + (first.charCodeAt(0) - 65) + ' ＋ ' + k + ') % 26 ＝ ' + (f2.charCodeAt(0) - 65) + '，也就是 ' + f2 + '。' + (k === 0 ? '<span class="warn">位移 0 等於沒加密。</span>' : '要解回來，再位移 <b>' + (26 - k) + '</b> 就好（' + k + ' ＋ ' + (26 - k) + ' ＝ 26，剛好繞一圈）。') + ' 空格、數字和標點不動。<span class="warn">這種密碼只有 25 種可能，一個一個試馬上就破解了</span>——所以它只適合拿來玩，不能保護真正的祕密。';
    }
    var K = L.slider(root, '位移', 0, 25, 1, 3, String, upd);
    inp.addEventListener('input', upd);
    out = L.out(root); upd();
  });
})();
