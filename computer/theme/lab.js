// 《電腦裡面在做什麼》的互動元件。底層在 theme/lab-core.js。
(function () {
  var L = Lab, h = L.h, s = L.s;
  var RED = '#e5534b', GRN = '#3fa55b', BLU = '#2f81f7', YEL = '#e5a50a';
  function clear(e) { while (e.firstChild) e.removeChild(e.firstChild); }
  function bin(n, w) { var t = (n >>> 0).toString(2); while (t.length < w) t = '0' + t; return t; }
  function bin8(n) { var t = bin(n, 8); return t.slice(0, 4) + ' ' + t.slice(4); }
  function hex2(n) { return (n < 16 ? '0' : '') + n.toString(16).toUpperCase(); }
  var CELL = 'display:inline-block;min-width:2.1em;padding:.35em 0;margin:2px;text-align:center;font:600 1.05em ui-monospace,Menlo,monospace;border:1.5px solid currentColor;border-radius:6px;cursor:pointer;';
  var MONO = 'font-family:ui-monospace,Menlo,monospace;';

  // ---- 第 2 章：八個位元 ----
  L.def('bits', function (root) {
    L.title(root, '按一按這 8 個開關，看它是多少');
    var v = 13, row = root.appendChild(h('div', { style: 'display:flex;justify-content:center;gap:3px;margin:.4em 0' })), out;
    function upd() {
      clear(row);
      for (var i = 7; i >= 0; i--) (function (i) {
        var on = (v >> i) & 1;
        row.appendChild(h('span', { style: 'flex:0 1 2.4em;min-width:0;text-align:center' + (i === 4 ? ';margin-right:.5em' : '') }, h('button', { type: 'button', text: String(on), 'aria-label': '第 ' + i + ' 位', style: CELL + 'width:100%;min-width:0;margin:0;' + (on ? 'background:' + YEL + ';color:#000' : 'background:transparent'), onclick: function () { v ^= (1 << i); upd(); } }), h('div', { text: String(1 << i), style: 'font-size:.72em;opacity:.7' })));
      })(i);
      var parts = []; for (var j = 7; j >= 0; j--) if ((v >> j) & 1) parts.push(1 << j);
      out.innerHTML = '二進位 <b style="' + MONO + '">' + bin8(v) + '</b> ＝ ' + (parts.length ? parts.join(' ＋ ') : '0') + ' ＝ 十進位 <b>' + v + '</b> ＝ 十六進位 <b>' + hex2(v) + '</b>。<br>每個格子下面的小字是那一位的「值」，亮著的才算。8 個位元能表示 0 到 255，總共 256 種。' + (v === 255 ? '<span class="warn">現在是最大的 255。再按「加 1」會發生什麼事？</span>' : v === 0 ? '現在全部關著，是 0。按「減 1」看看。' : '');
    }
    L.button(root, '加 1', function () { v = (v + 1) & 255; upd(); }); L.button(root, '減 1', function () { v = (v + 255) & 255; upd(); }); L.button(root, '乘 2（全部往左移一格）', function () { v = (v << 1) & 255; upd(); }); L.button(root, '歸零', function () { v = 0; upd(); });
    out = L.out(root); upd();
  });

  // ---- 第 3 章：文字變位元 ----
  L.def('text', function (root) {
    L.title(root, '打幾個字，看電腦存成什麼');
    var row = root.appendChild(h('div', { 'class': 'lab-row' })), inp = h('input', { type: 'text', value: 'Hi! 你好', maxlength: 12, 'aria-label': '輸入文字', style: 'flex:1;min-width:0;font:inherit;padding:4px 8px' }), box = root.appendChild(h('div', { style: 'overflow-x:auto;margin:.4em 0' })), out;
    L.add(row, [h('span', { text: '文字', style: 'white-space:nowrap' }), inp]);
    function utf8(cp) { if (cp < 128) return [cp]; if (cp < 2048) return [192 | cp >> 6, 128 | cp & 63]; if (cp < 65536) return [224 | cp >> 12, 128 | cp >> 6 & 63, 128 | cp & 63]; return [240 | cp >> 18, 128 | cp >> 12 & 63, 128 | cp >> 6 & 63, 128 | cp & 63]; }
    function upd() {
      clear(box);
      var chars = Array.from(inp.value || ''), total = 0, tb = h('table', { style: 'border-collapse:collapse;font-size:.9em;' + MONO });
      tb.appendChild(h('tr', {}, h('th', { text: '字', style: 'padding:2px 8px' }), h('th', { text: '編號', style: 'padding:2px 8px' }), h('th', { text: '存成的位元組', style: 'padding:2px 8px;text-align:left' })));
      chars.forEach(function (c) { var cp = c.codePointAt(0), b = utf8(cp); total += b.length; tb.appendChild(h('tr', {}, h('td', { text: c === ' ' ? '(空白)' : c, style: 'padding:2px 8px;text-align:center;font-size:1.15em' }), h('td', { text: String(cp), style: 'padding:2px 8px;text-align:right' }), h('td', { text: b.map(function (x) { return bin(x, 8); }).join(' '), style: 'padding:2px 8px' }))); });
      box.appendChild(tb);
      out.innerHTML = chars.length + ' 個字，總共 <b>' + total + ' 個位元組</b>（' + total * 8 + ' 個位元）。英文字母、數字、標點的編號小於 128，一個位元組就夠；中文字的編號是幾萬，用現在最通用的存法（UTF-8）要 <b>3 個位元組</b>。大寫 A 是 65、小寫 a 是 97，剛好差 32——對電腦來說，「A」和「a」是兩個不同的數字。';
    }
    inp.addEventListener('input', upd); out = L.out(root); upd();
  });

  // ---- 第 3 章：顏色 ----
  L.def('color', function (root) {
    L.title(root, '三個數字調出一個顏色');
    var sw = root.appendChild(h('div', { style: 'height:70px;border-radius:10px;border:1.5px solid currentColor;margin:.4em 0' })), out;
    function upd() {
      var r = R.get(), g = G.get(), b = B.get();
      sw.style.background = 'rgb(' + r + ',' + g + ',' + b + ')';
      out.innerHTML = '紅 ' + r + '、綠 ' + g + '、藍 ' + b + ' → 十六進位寫成 <b style="' + MONO + '">#' + hex2(r) + hex2(g) + hex2(b) + '</b>（網頁的色碼就是這樣來的）。存成位元是 <span style="' + MONO + '">' + bin(r, 8) + ' ' + bin(g, 8) + ' ' + bin(b, 8) + '</span>，共 24 個位元。<br>' +
        (r === g && g === b ? (r === 0 ? '三個都是 0：黑色（完全不發光）。' : r === 255 ? '三個都是 255：白色（全部開到最亮）。' : '三個一樣大：灰色。') : r > 200 && g > 200 && b < 80 ? '紅加綠是<b>黃色</b>。螢幕混的是光，不是顏料，所以和美術課調色不一樣。' : '') + '每個顏色有 256 種亮度，三個合起來可以有 256 × 256 × 256 ＝ 16,777,216 種顏色。一張 1200 萬像素的照片，沒壓縮的話要 1200 萬 × 3 ＝ 3600 萬個位元組。';
    }
    var R = L.slider(root, '紅 R', 0, 255, 1, 255, String, upd), G = L.slider(root, '綠 G', 0, 255, 1, 165, String, upd), B = L.slider(root, '藍 B', 0, 255, 1, 0, String, upd);
    out = L.out(root); upd();
  });

  // ---- 第 4 章：邏輯閘 ----
  L.def('gates', function (root) {
    L.title(root, '選一種閘，切換輸入，看輸出');
    var G = [['AND', function (a, b) { return a & b; }, '兩個都是 1，輸出才是 1'], ['OR', function (a, b) { return a | b; }, '只要有一個是 1，輸出就是 1'], ['XOR', function (a, b) { return a ^ b; }, '兩個不一樣，輸出才是 1'], ['NAND', function (a, b) { return 1 - (a & b); }, 'AND 的相反：兩個都是 1 時輸出 0，其他都是 1'], ['NOT', function (a) { return 1 - a; }, '輸入是什麼，輸出就相反（只看 A）']], k = 0, A = 0, B = 0, box = root.appendChild(h('div', { style: 'text-align:center;margin:.5em 0' })), out;
    function lamp(v, lab) { return h('span', { style: 'display:inline-block;margin:0 .6em;text-align:center' }, h('span', { text: String(v), style: CELL + 'cursor:default;min-width:2.6em;' + (v ? 'background:' + YEL + ';color:#000' : '') }), h('div', { text: lab, style: 'font-size:.8em' })); }
    function upd() {
      clear(box);
      var g = G[k], y = g[1](A, B), one = k === 4, tb = h('table', { style: 'border-collapse:collapse;margin:.6em auto 0;' + MONO });
      L.add(box, [lamp(A, '輸入 A'), one ? null : lamp(B, '輸入 B'), h('span', { text: '→ ' + g[0] + ' →', style: 'font-weight:700;margin:0 .4em' }), lamp(y, '輸出 Y')]);
      tb.appendChild(h('tr', {}, h('th', { text: 'A', style: 'padding:1px 12px' }), one ? null : h('th', { text: 'B', style: 'padding:1px 12px' }), h('th', { text: 'Y', style: 'padding:1px 12px' })));
      (one ? [[0], [1]] : [[0, 0], [0, 1], [1, 0], [1, 1]]).forEach(function (r) { var cur = r[0] === A && (one || r[1] === B); tb.appendChild(h('tr', { style: cur ? 'background:rgba(229,165,10,.35);font-weight:700' : '' }, h('td', { text: String(r[0]), style: 'padding:1px 12px;text-align:center' }), one ? null : h('td', { text: String(r[1]), style: 'padding:1px 12px;text-align:center' }), h('td', { text: String(g[1](r[0], r[1])), style: 'padding:1px 12px;text-align:center' }))); });
      box.appendChild(tb);
      out.innerHTML = '<b>' + g[0] + '</b>：' + g[2] + '。現在 A ＝ ' + A + (one ? '' : '、B ＝ ' + B) + ' → Y ＝ <b>' + y + '</b>（表格裡亮起來的那一列）。' + (k === 3 ? '只用 NAND 一種閘，就能拼出其他所有的閘，所以晶片工廠最愛它。' : k === 2 ? '家裡樓梯上下各一個開關、控制同一盞燈，就是 XOR：按任何一個，燈的狀態就反過來。' : '');
    }
    L.pick(root, G.map(function (g) { return g[0]; }), 0, function (i) { k = i; upd(); });
    L.button(root, '切換 A', function () { A = 1 - A; upd(); }); L.button(root, '切換 B', function () { B = 1 - B; upd(); });
    out = L.out(root); upd();
  });

  // ---- 第 5 章：四位元加法器 ----
  L.def('adder', function (root) {
    L.title(root, '兩個數相加，看進位怎麼一格一格傳過去');
    var box = root.appendChild(h('pre', { style: 'text-align:center;font-size:min(1.15em,4.4vw);line-height:1.5;margin:.4em 0;padding:0;background:transparent;overflow-x:auto;' + MONO })), out;
    function upd() {
      var a = A.get(), b = B.get(), c = 0, car = [], sum = [], steps = [];
      for (var i = 0; i < 4; i++) { var x = (a >> i) & 1, y = (b >> i) & 1, t = x + y + c; steps.push('第 ' + i + ' 位：' + x + ' ＋ ' + y + (c ? ' ＋ 進位 1' : '') + ' ＝ ' + t + ' → 寫 ' + (t & 1) + (t > 1 ? '，進 1' : '')); car[i] = c; sum[i] = t & 1; c = t >> 1; }
      var sp = function (t) { return t.split('').join(' '); }, cs = ''; for (var j = 3; j >= 0; j--) cs += (j < 3 ? ' ' : '') + (car[j] ? '1' : ' ');
      box.textContent = '進位  ' + (c ? '1' : ' ') + ' ' + cs + '\n        ' + sp(bin(a, 4)) + '   (' + a + ')\n   ＋   ' + sp(bin(b, 4)) + '   (' + b + ')\n   ───────────\n      ' + (c ? '1' : ' ') + ' ' + sp(bin(a + b & 15, 4)) + '   (' + (a + b) + ')';
      out.innerHTML = steps.join('<br>') + '<br>' + (c ? '<span class="warn">最左邊還有一個進位跑出去了。</span>如果只有 4 個位元可以放答案，那個 1 會被丟掉，' + a + ' ＋ ' + b + ' 會變成 <b>' + ((a + b) & 15) + '</b>——這叫<b>溢位</b>。真的電腦會把這個多出來的進位記在一個旗標裡，或者用更多位元來算。' : '<span class="ok">答案 ' + (a + b) + ' 放得進 4 個位元（最大 15）。</span>') + '每一位做的事都一樣：三個位元（A、B、從右邊來的進位）相加，寫下一位、決定要不要往左進位。這個小電路叫全加器。';
    }
    var A = L.slider(root, 'A', 0, 15, 1, 6, function (v) { return v + '（' + bin(v, 4) + '）'; }, upd), B = L.slider(root, 'B', 0, 15, 1, 7, function (v) { return v + '（' + bin(v, 4) + '）'; }, upd);
    out = L.out(root); upd();
  });

  // ---- 第 6 章：D 正反器 ----
  L.def('flipflop', function (root) {
    L.title(root, '只有時脈「滴」一下的時候才記');
    var D = 0, Q = 0, ticks = 0, log = [], box = root.appendChild(h('div', { style: 'text-align:center;margin:.5em 0' })), out, last = '按「切換 D」改變輸入，再按「時脈滴一下」。';
    function cell(v, lab, hi) { return h('span', { style: 'display:inline-block;margin:0 .8em;text-align:center' }, h('span', { text: String(v), style: CELL + 'cursor:default;min-width:2.8em;' + (v ? 'background:' + (hi || YEL) + ';color:#000' : '') }), h('div', { text: lab, style: 'font-size:.8em' })); }
    function upd() {
      clear(box); L.add(box, [cell(D, '輸入 D（外面的值）'), h('span', { text: '→ 正反器 →', style: 'font-weight:700' }), cell(Q, '輸出 Q（記住的值）', '#7ee787')]);
      out.innerHTML = last + '<br>時脈已經滴了 <b>' + ticks + '</b> 下。' + (log.length ? 'Q 的歷史：<span style="' + MONO + '">' + log.slice(-16).join(' ') + '</span>。' : '') + (D !== Q ? '<span class="warn">現在 D 和 Q 不一樣</span>：D 已經變了，但 Q 還記著上一次的值，要等下一次時脈才會更新。' : '') + '一個正反器記 1 個位元；8 個排在一起，用同一個時脈，就是一個能記 0 到 255 的<b>暫存器</b>。';
    }
    L.button(root, '切換 D', function () { D = 1 - D; last = 'D 變成 ' + D + '。注意 Q 沒有跟著變。'; upd(); });
    L.button(root, '時脈滴一下', function () { var old = Q; Q = D; ticks++; log.push(Q); last = '時脈由低變高的那一瞬間，正反器看了一眼 D（是 ' + D + '），把它記下來：Q ' + (old === Q ? '維持 ' + Q : '從 ' + old + ' 變成 ' + Q) + '。'; upd(); });
    out = L.out(root); upd();
  });

  // ---- 第 7、8 章：迷你電腦 M8 ----
  var OPS = ['HALT', 'LOAD', 'STORE', 'ADD', 'SUB', 'JUMP', 'JZ', 'OUT'];
  function dis(v) { var op = v >> 4, n = v & 15; return op > 7 ? '（不是指令）' : (op === 0 || op === 7) ? OPS[op] : OPS[op] + ' ' + n; }
  function prog(list, data) { var m = []; for (var i = 0; i < 16; i++) m[i] = 0; list.forEach(function (v, i) { m[i] = v; }); for (var k in data) m[+k] = data[k]; return m; }
  var PROGS = [
    ['加法 2 ＋ 3', prog([0x1E, 0x3F, 0x70, 0x00], { 14: 2, 15: 3 })],
    ['倒數 3、2、1、0', prog([0x1E, 0x70, 0x65, 0x4F, 0x51, 0x00], { 14: 3, 15: 1 })],
    ['乘法 3 × 4', prog([0x1E, 0x69, 0x4F, 0x2E, 0x1D, 0x3C, 0x2D, 0x50, 0x00, 0x1D, 0x70, 0x00], { 12: 3, 13: 0, 14: 4, 15: 1 })],
    ['溢位 255 ＋ 1', prog([0x1E, 0x3F, 0x70, 0x00], { 14: 255, 15: 1 })]
  ];
  function m8(edit) {
    return function (root) {
      L.title(root, edit ? '替 M8 寫程式：改記憶體，再讓它跑' : '迷你電腦 M8：按「走一步」看它做什麼');
      var mem, pc, a, ir, outs, halted, steps, msg, pi = 0, memBox = root.appendChild(h('div', { style: 'display:grid;grid-template-columns:repeat(auto-fit,minmax(15.5em,1fr));gap:2px 10px;font-size:min(.8em,3.6vw);margin:.4em 0;overflow:hidden;' + MONO })), reg = root.appendChild(h('div', { style: 'margin:.4em 0;font-weight:600;' + MONO })), out, sel = 0, cellSel, opSel, numIn;
      function reset(keep) { if (!keep) mem = PROGS[pi][1].slice(); pc = 0; a = 0; ir = 0; outs = []; halted = false; steps = 0; msg = '已經重設：PC ＝ 0，A ＝ 0。' + (edit ? '' : '黃色那一格是 PC 指著的、下一個要執行的地方。'); }
      function step() {
        if (halted) { msg = '已經停了（HALT）。按「重設」可以再跑一次。'; return; }
        var at = pc; ir = mem[pc]; var op = ir >> 4, n = ir & 15, t = '<b>取指</b>：PC ＝ ' + at + '，到第 ' + at + ' 格拿到 <span style="' + MONO + '">' + bin8(ir) + '</span>。<b>解碼</b>：前 4 位元 ' + bin(op, 4) + ' ＝ ';
        steps++;
        if (op > 7) { halted = true; msg = t + op + ' 號，M8 沒有這個指令。處理器不知道怎麼辦，只好停下來。<span class="warn">這一格是資料，不是指令——PC 跑到資料區了。</span>程式最後忘了寫 HALT 就會這樣。'; return; }
        t += op + ' 號指令 ' + OPS[op] + (op === 0 || op === 7 ? '' : '，後 4 位元 ' + bin(n, 4) + ' ＝ 第 ' + n + ' 格') + '。<b>執行</b>：';
        var next = (pc + 1) & 15;
        if (op === 0) { halted = true; next = pc; t += '停止。'; }
        else if (op === 1) { a = mem[n]; t += '把第 ' + n + ' 格的 ' + mem[n] + ' 複製到 A。'; }
        else if (op === 2) { mem[n] = a; t += '把 A 的 ' + a + ' 存進第 ' + n + ' 格。'; }
        else if (op === 3) { var r = a + mem[n]; t += 'A ＝ ' + a + ' ＋ ' + mem[n] + ' ＝ ' + (r > 255 ? r + '，超過 255，只留下低 8 位元 → <span class="warn">' + (r & 255) + '（溢位）</span>' : r) + '。'; a = r & 255; }
        else if (op === 4) { var q = a - mem[n]; t += 'A ＝ ' + a + ' − ' + mem[n] + ' ＝ ' + (q < 0 ? '比 0 小，繞回來 → <span class="warn">' + (q & 255) + '</span>' : q) + '。'; a = q & 255; }
        else if (op === 5) { next = n; t += '跳到第 ' + n + ' 格（把 PC 直接改成 ' + n + '）。'; }
        else if (op === 6) { if (a === 0) { next = n; t += 'A 是 0，所以跳到第 ' + n + ' 格。'; } else t += 'A 是 ' + a + '，不是 0，所以不跳，繼續下一格。'; }
        else if (op === 7) { outs.push(a); t += '把 A 的 ' + a + ' 送到輸出。'; }
        pc = next; msg = t + (halted ? '' : ' PC 變成 ' + pc + '。');
      }
      function draw() {
        clear(memBox);
        for (var c = 0; c < 2; c++) { var col = memBox.appendChild(h('div')); for (var i = c * 8; i < c * 8 + 8; i++) (function (i) { var cur = i === pc && !halted, pick = edit && i === sel; col.appendChild(h('div', { style: 'padding:1px 4px;border-radius:4px;white-space:nowrap;' + (cur ? 'background:' + YEL + ';color:#000;' : '') + (pick ? 'outline:2px solid ' + BLU + ';' : '') }, h('span', { text: (i < 10 ? ' ' : '') + i + ' ', style: 'opacity:.6;white-space:pre' }), h('span', { text: bin8(mem[i]) }), h('span', { text: '  ' + (dis(mem[i]) + '      ').slice(0, 9) + ' ' + mem[i], style: 'opacity:.75;white-space:pre' }))); })(i); }
        var NW = '<span style="white-space:nowrap;margin-right:1.2em">'; reg.innerHTML = NW + 'PC ＝ ' + pc + '</span>' + NW + 'A ＝ ' + a + '（' + bin8(a) + '）</span>' + NW + 'IR ＝ ' + bin8(ir) + '</span><br>輸出：' + (outs.length ? outs.join('、') : '（還沒有）');
        out.innerHTML = msg + (steps ? '（已經走了 ' + steps + ' 步）' : '') + '<br><span style="opacity:.8">每一格右邊有兩種讀法：當指令讀（例如 LOAD 14）和當數字讀（例如 30）。位元本身沒有標籤，是 PC 走到哪一格，那一格就被當成指令。</span>';
      }
      L.pick(root, PROGS.map(function (p) { return p[0]; }), 0, function (i) { pi = i; reset(); draw(); });
      L.button(root, '走一步', function () { step(); draw(); });
      L.button(root, '跑到停', function () { var n = 0; while (!halted && n++ < 400) step(); if (!halted) msg = '<span class="warn">跑了 400 步還沒停，可能是無窮迴圈。</span>我先讓它暫停。真的電腦不會幫你停，它會一直跑下去。'; draw(); });
      L.button(root, '重設', function () { reset(edit); draw(); });
      if (edit) {
        var row = root.appendChild(h('div', { 'class': 'lab-btns', style: 'align-items:center' })), SEL = 'font:inherit;padding:.3em .4em;max-width:100%;border-radius:8px';
        cellSel = h('select', { 'aria-label': '要改第幾格', style: SEL, onchange: function () { sel = +cellSel.value; draw(); } }); for (var i = 0; i < 16; i++) cellSel.appendChild(h('option', { value: i, text: '第 ' + i + ' 格' }));
        opSel = h('select', { 'aria-label': '指令或數字', style: SEL }); OPS.forEach(function (o, i) { opSel.appendChild(h('option', { value: i, text: o })); }); opSel.appendChild(h('option', { value: 8, text: '數字（資料）' }));
        numIn = h('input', { type: 'number', min: 0, max: 255, value: 0, 'aria-label': '格號或數字', style: 'width:4.5em;font:inherit;padding:.3em .4em;border-radius:8px' });
        L.add(row, [cellSel, opSel, numIn, h('button', { type: 'button', text: '寫入', onclick: function () { var o = +opSel.value, n = Math.max(0, Math.min(255, Math.round(+numIn.value) || 0)); mem[sel] = o === 8 ? n : ((o << 4) | (n & 15)); msg = '第 ' + sel + ' 格改成 ' + bin8(mem[sel]) + '（' + (o === 8 ? '數字 ' + n : dis(mem[sel])) + '）。改完按「重設」從頭跑。'; sel = (sel + 1) & 15; cellSel.value = sel; draw(); } })]);
      }
      out = L.out(root); reset(); draw();
    };
  }
  L.def('cpu', m8(false));
  L.def('cpulab', m8(true));

  // ---- 第 9 章：快取 ----
  L.def('cache', function (root) {
    L.title(root, '要的東西有多少比例剛好在快取裡？');
    var fig = root.appendChild(L.svg(480, 90)), out;
    function upd() {
      clear(fig);
      var hit = A.get() / 100, avg = hit * 1 + (1 - hit) * 100, w = 440 * avg / 100;
      L.add(fig, [s('rect', { x: 20, y: 20, width: 440, height: 30, fill: 'none', stroke: 'currentColor' }), s('rect', { x: 20, y: 20, width: Math.max(w, 2), height: 30, fill: avg < 15 ? GRN : avg < 50 ? YEL : RED }), L.txt(20, 70, '0', 'middle', 'sm'), L.txt(460, 70, '100 奈秒（每次都去 RAM 拿）', 'end', 'sm'), L.txt(240, 14, '平均每次拿資料要等多久', 'middle', 'sm b')]);
      out.innerHTML = '快取裡拿得到（命中）要 1 奈秒，拿不到要去主記憶體，100 奈秒。命中率 <b>' + A.get() + '%</b> → 平均 ＝ ' + A.get() + '% × 1 ＋ ' + (100 - A.get()) + '% × 100 ＝ <b>' + avg.toFixed(1) + ' 奈秒</b>，比完全沒有快取快 <b>' + (100 / avg).toFixed(1) + ' 倍</b>。' + (hit >= 0.95 ? '<span class="ok">程式常常重複用同一小塊資料，所以真實的命中率常在 95% 以上。</span>' : hit < 0.5 ? '命中率低的時候，快取幾乎幫不上忙。' : '') + '注意 90% 和 99% 聽起來差不多，平均時間卻是 10.9 和 2.0 奈秒，差了 5 倍——漏掉的那幾次很貴。';
    }
    var A = L.slider(root, '命中率', 0, 100, 1, 90, function (v) { return v + '%'; }, upd);
    out = L.out(root); upd();
  });

  // ---- 第 11 章：排程 ----
  L.def('sched', function (root) {
    L.title(root, '一顆核心，幾個程式輪流用');
    var fig = root.appendChild(L.svg(480, 150)), out, COL = [BLU, GRN, YEL, RED, '#8e6fd8', '#888'];
    function upd() {
      clear(fig);
      var n = N.get(), q = Q.get(), total = 240, x = 0, k = 0;
      for (var r = 0; r < n; r++) { fig.appendChild(L.txt(34, 22 + r * 20, '程式 ' + (r + 1), 'end', 'sm')); fig.appendChild(L.wire([[40, 18 + r * 20], [470, 18 + r * 20]], 'g')); }
      while (x < total) { var w = Math.min(q, total - x); fig.appendChild(s('rect', { x: 40 + x * 430 / total, y: 10 + (k % n) * 20, width: Math.max(w * 430 / total - 1, 1), height: 16, fill: COL[k % n] })); x += w; k++; }
      fig.appendChild(L.txt(255, 144, '這裡畫的是 240 毫秒', 'middle', 'sm'));
      var wait = (n - 1) * q, share = 100 / n;
      out.innerHTML = n + ' 個程式、每次輪到可以用 <b>' + q + ' 毫秒</b>。每個程式分到處理器 <b>' + share.toFixed(0) + '%</b> 的時間；用完自己的時間後，要等別人 <b>' + wait + ' 毫秒</b>才會再輪到。' + (wait > 100 ? '<span class="warn">等超過 0.1 秒，人會開始覺得卡卡的</span>（打字慢半拍、音樂斷斷續續）。' : wait === 0 ? '只有一個程式，不用等。' : '<span class="ok">等不到 0.1 秒，人感覺不出來</span>，會以為全部同時在跑。') + (q <= 5 ? '時間片很短時反應很快，但每次換人都要花一點時間把上一個程式的狀態存起來、把下一個的搬回來；切換得太頻繁，力氣都花在換人上。' : '') + '處理器沒有變快，它只是切換得很快。';
    }
    var N = L.slider(root, '程式數目', 1, 6, 1, 3, String, upd), Q = L.slider(root, '時間片', 1, 100, 1, 10, function (v) { return v + ' 毫秒'; }, upd);
    out = L.out(root); upd();
  });

  // ---- 第 12 章：編譯 ----
  L.def('compile', function (root) {
    L.title(root, '同一行程式，編譯器翻給 M8 看');
    var EX = [['c = a + b', ['LOAD 14', 'ADD 15', 'STORE 13', 'HALT'], [0x1E, 0x3F, 0x2D, 0], '把 a 拿來、加上 b、存到 c。'], ['c = a + b - a', ['LOAD 14', 'ADD 15', 'SUB 14', 'STORE 13', 'HALT'], [0x1E, 0x3F, 0x4E, 0x2D, 0], '照順序一步一步算。聰明的編譯器會發現「加 a 再減 a」等於沒做，直接翻成 LOAD 15、STORE 13，少兩道指令——這叫最佳化。'], ['c = a + a + a', ['LOAD 14', 'ADD 14', 'ADD 14', 'STORE 13', 'HALT'], [0x1E, 0x3E, 0x3E, 0x2D, 0], 'M8 沒有乘法指令，「3 × a」只能翻成加三次。'], ['if a == 0: c = b', ['LOAD 14', 'JZ 3', 'HALT', 'LOAD 15', 'STORE 13', 'HALT'], [0x1E, 0x63, 0, 0x1F, 0x2D, 0], '「如果」被翻成一個條件跳躍：a 是 0 就跳到第 3 格去做，不是 0 就直接停。']], k = 0, box = root.appendChild(h('div', { style: 'overflow-x:auto;margin:.4em 0' })), out;
    function upd() {
      clear(box);
      var e = EX[k], tb = h('table', { style: 'border-collapse:collapse;' + MONO });
      tb.appendChild(h('tr', {}, h('th', { text: '格', style: 'padding:2px 10px' }), h('th', { text: '組合語言', style: 'padding:2px 10px;text-align:left' }), h('th', { text: '機器語言', style: 'padding:2px 10px;text-align:left' })));
      e[1].forEach(function (a, i) { tb.appendChild(h('tr', {}, h('td', { text: String(i), style: 'padding:2px 10px;text-align:center;opacity:.6' }), h('td', { text: a, style: 'padding:2px 10px;font-weight:700' }), h('td', { text: bin8(e[2][i]), style: 'padding:2px 10px' }))); });
      box.appendChild(tb);
      out.innerHTML = '高階語言寫 <b style="' + MONO + '">' + e[0] + '</b>（a 放在第 14 格、b 在第 15 格、c 在第 13 格）→ 翻成 <b>' + e[1].length + ' 道</b> M8 指令。' + e[3] + '人只寫了一行，「變數放在哪一格」「先做什麼後做什麼」這些瑣事都交給編譯器。';
    }
    L.pick(root, EX.map(function (e) { return e[0]; }), 0, function (i) { k = i; upd(); });
    out = L.out(root); upd();
  });

  // ---- 第 13 章：每兩年翻一倍 ----
  L.def('doubling', function (root) {
    L.title(root, '每兩年翻一倍，過幾年會變幾倍？');
    var c = L.chart(480, 220, { xr: [0, 50], yr: [0, 26], xt: [[0, '0'], [10, '10'], [20, '20'], [30, '30'], [40, '40'], [50, '50']], yt: [[0, '0'], [5, '5 次'], [10, '10 次'], [15, '15 次'], [20, '20 次'], [25, '25 次']], xl: '過了幾年', yl: '翻倍的次數' }), out;
    root.appendChild(c.el);
    function big(n) { return n >= 1e8 ? (n / 1e8).toFixed(n >= 1e9 ? 0 : 1) + ' 億' : n >= 1e4 ? Math.round(n / 1e4) + ' 萬' : String(Math.round(n)); }
    function upd() {
      c.clear();
      var y = A.get(), k = Math.floor(y / 2), times = Math.pow(2, k);
      c.line([[0, 0], [50, 25]], 'c1'); c.dot(y, y / 2, 'd2');
      out.innerHTML = '過了 <b>' + y + ' 年</b>，翻倍了 <b>' + k + ' 次</b>，變成原來的 2 × 2 × … × 2（' + k + ' 個 2）＝ <b>' + big(times) + ' 倍</b>。從 1971 年的 2300 個電晶體算起，會是大約 <b>' + big(2300 * times) + ' 個</b>。' + (y >= 48 ? '五十年翻 25 次，是三千多萬倍。實際的晶片從 2300 個變成幾百億個，和這個簡單的算法是同一個等級。' : y <= 10 ? '前十年看起來不怎麼樣：只有 32 倍。' : '') + '翻倍的可怕在後面：每一次增加的量，都比之前<b>所有次加起來</b>還多。';
    }
    var A = L.slider(root, '過了幾年', 0, 50, 2, 20, function (v) { return v + ' 年'; }, upd);
    out = L.out(root); upd();
  });
})();
