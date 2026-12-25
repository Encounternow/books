// 《看起來對了》的互動元件。底層在 theme/lab-core.js。
(function () {
  var L = Lab, h = L.h, s = L.s;
  var RED = '#d1242f', GRN = '#1a7f37', BLU = '#0969da', YEL = '#e5a50a', GRY = '#8b949e', ORG = '#bc4c00';
  function clear(e) { while (e.firstChild) e.removeChild(e.firstChild); }
  function f1(v) { var t = Math.abs(v) >= 100 ? String(Math.round(v)) : Math.abs(v) >= 10 ? v.toFixed(1) : v.toFixed(2); return t.indexOf('.') >= 0 ? t.replace(/\.?0+$/, '') : t; }
  // 一排可以各自開關的按鈕
  function toggles(root, labels, init, cb) {
    var st = init.slice(), box = root.appendChild(h('div', { 'class': 'lab-btns' }));
    labels.forEach(function (t, i) {
      var b = h('button', { type: 'button', text: t, 'aria-pressed': st[i] ? 'true' : 'false' });
      b.addEventListener('click', function () { st[i] = !st[i]; b.setAttribute('aria-pressed', st[i] ? 'true' : 'false'); cb(st); });
      box.appendChild(b);
    });
    return st;
  }
  function card(root) { return root.appendChild(h('div', { style: 'background:#fff;color:#1f2328;border:1px solid #d0d7de;border-radius:10px;padding:14px;margin:8px 0;overflow:hidden' })); }
  // 顏色
  function hsl2rgb(hh, ss, ll) {
    ss /= 100; ll /= 100; var c = (1 - Math.abs(2 * ll - 1)) * ss, x = c * (1 - Math.abs((hh / 60) % 2 - 1)), m = ll - c / 2, r = 0, g = 0, b = 0;
    if (hh < 60) { r = c; g = x; } else if (hh < 120) { r = x; g = c; } else if (hh < 180) { g = c; b = x; } else if (hh < 240) { g = x; b = c; } else if (hh < 300) { r = x; b = c; } else { r = c; b = x; }
    return [Math.round((r + m) * 255), Math.round((g + m) * 255), Math.round((b + m) * 255)];
  }
  function hex(rgb) { return '#' + rgb.map(function (v) { return ('0' + Math.max(0, Math.min(255, v)).toString(16)).slice(-2); }).join(''); }
  function unhex(c) { return [parseInt(c.slice(1, 3), 16), parseInt(c.slice(3, 5), 16), parseInt(c.slice(5, 7), 16)]; }
  function lin(v) { v /= 255; return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4); }
  function lum(rgb) { return 0.2126 * lin(rgb[0]) + 0.7152 * lin(rgb[1]) + 0.0722 * lin(rgb[2]); }
  function ratio(a, b) { var x = lum(a), y = lum(b); return (Math.max(x, y) + 0.05) / (Math.min(x, y) + 0.05); }
  var CVD = [null, [[0.367322, 0.860646, -0.227968], [0.280085, 0.672501, 0.047413], [-0.011820, 0.042940, 0.968881]], [[0.152286, 1.052583, -0.204868], [0.114503, 0.786281, 0.099216], [-0.003882, -0.048116, 1.051998]]];
  function sim(c, k) {
    if (!k) return c; var a = unhex(c).map(lin), m = CVD[k];
    return hex(m.map(function (row) { var v = Math.max(0, Math.min(1, row[0] * a[0] + row[1] * a[1] + row[2] * a[2])); v = v <= 0.0031308 ? 12.92 * v : 1.055 * Math.pow(v, 1 / 2.4) - 0.055; return Math.round(v * 255); }));
  }

  // ---- 第 1 章：看起來能不能按 ----
  L.def('signifier', function (root) {
    L.title(root, '「送出」這兩個字，要加上什麼，才看得出可以按？');
    var st, box, out;
    function upd() {
      clear(box);
      var css = 'display:inline-block;font-size:17px;padding:' + (st[1] || st[0] ? '9px 22px' : '9px 0') + ';color:' + (st[0] ? '#fff' : st[3] ? BLU : '#1f2328') + ';background:' + (st[0] ? BLU : 'transparent') + ';border:' + (st[1] ? '2px solid ' + (st[0] ? '#0550ae' : '#1f2328') : '2px solid transparent') + ';border-radius:' + (st[1] || st[0] ? '8px' : '0') + ';box-shadow:' + (st[2] ? '0 3px 0 rgba(0,0,0,.28)' : 'none') + ';text-decoration:' + (st[4] ? 'underline' : 'none') + ';font-weight:' + (st[0] ? '700' : '400');
      box.appendChild(h('p', { style: 'margin:0 0 12px;font-size:15px', text: '請確認上面的資料都正確。填好之後' }));
      box.appendChild(h('span', { style: css, text: '送出' }));
      var n = st.filter(Boolean).length;
      out.innerHTML = '現在用了 <b>' + n + '</b> 種線索。' + (n === 0 ? '<span class="warn">它看起來和旁邊的文字一模一樣。</span>沒有人會知道這裡可以按——除非他剛好用手指戳到。' : n === 1 && (st[3] || st[4]) ? '只有' + (st[3] ? '顏色' : '底線') + '：像一個文字連結，看得出來，但不夠像「這一頁最主要的動作」。' : n >= 3 ? '<span class="ok">一眼就知道這是按鈕。</span>線索不用全部都上；兩三種互相配合就夠了，太多反而顯得笨重。' : '看得出來可以按了。') +
        '<br>這些讓人知道「可以對它做什麼」的視覺線索，叫<b>指示</b>：底色讓它從背景跳出來；邊框和圓角讓它像一個獨立的東西；陰影讓它像凸起來、可以壓下去；顏色和底線是大家看網頁學來的約定。';
    }
    st = toggles(root, ['底色', '邊框和圓角', '陰影', '藍色的字', '底線'], [false, false, false, false, false], function () { upd(); });
    box = card(root); out = L.out(root); upd();
  });

  // ---- 第 2 章：層級 ----
  L.def('hier', function (root) {
    L.title(root, '調大小和粗細，決定別人先看哪一行');
    var box = card(root), out, bold = 0;
    var T = ['社區園遊會', '5 月 18 日（六）上午 9 點', '中央公園大草坪', '美食攤位、闖關遊戲、二手市集，歡迎全家一起來'], N = ['活動名稱', '日期', '地點', '細節'];
    function upd() {
      var sz = [A.get(), B.get(), C.get(), 13], wt = [bold === 1 ? 1.35 : 1, bold === 2 ? 1.35 : 1, 1, 1], w = sz.map(function (x, i) { return x * wt[i]; }), ord = [0, 1, 2, 3].sort(function (a, b) { return w[b] - w[a]; });
      clear(box);
      T.forEach(function (t, i) { box.appendChild(h('div', { style: 'font-size:' + sz[i] + 'px;font-weight:' + (wt[i] > 1 ? 700 : 400) + ';line-height:1.3;margin:0 0 ' + Math.round(sz[i] * 0.45) + 'px;' + (i === 3 ? 'color:#57606a' : ''), text: t })); });
      var top = w[ord[0]], sec = w[ord[1]], flat = top / w[ord[3]] < 1.35;
      out.innerHTML = (flat ? '<span class="warn">四行差不多一樣重，眼睛不知道要從哪裡開始。</span>' : '眼睛大概會照這個順序看：<b>' + ord.map(function (i) { return N[i]; }).join(' → ') + '</b>。' + (top / sec < 1.25 ? ' 但前兩名太接近了，會互相搶。' : '')) +
        '<br>' + (ord[0] === 0 && !flat ? '<span class="ok">活動名稱最搶眼：路過的人一眼就知道這是什麼。</span>' : ord[0] === 1 ? '日期最大：適合「大家都已經知道有這個活動，只是要提醒哪一天」的情況。' : ord[0] === 2 ? '地點最大——除非地點本身是賣點，不然很少這樣做。' : '') +
        ' 沒有哪一種順序一定對：先想清楚<b>看的人最需要先知道什麼</b>，再用大小和粗細把那個順序做出來。<br><span class="lab-note">層級一般分三層就夠：最重要的一樣、次要的幾樣、其他全部。每一樣都想強調，等於沒有強調。</span>';
    }
    var A = L.slider(root, '活動名稱的大小', 12, 40, 1, 13, String, upd), B = L.slider(root, '日期的大小', 12, 32, 1, 13, String, upd), C = L.slider(root, '地點的大小', 12, 26, 1, 13, String, upd);
    L.pick(root, ['都不加粗', '名稱加粗', '日期加粗'], 0, function (i) { bold = i; upd(); });
    out = L.out(root); upd();
  });

  // ---- 第 3 章：靠近 ----
  L.def('prox', function (root) {
    L.title(root, '距離決定誰和誰是一組');
    var box = card(root), out, al = 0;
    function upd() {
      var a = A.get(), b = B.get(); clear(box);
      ['姓名', '電話', '地址'].forEach(function (t, i) {
        box.appendChild(h('div', { style: 'font-size:15px;line-height:1.2;margin:' + (i ? b : 0) + 'px 0 ' + a + 'px ' + (al ? [0, 26, 9][i] : 0) + 'px', text: t }));
        box.appendChild(h('div', { style: 'height:26px;border:1.5px solid #8b949e;border-radius:5px;background:#f6f8fa;margin-left:' + (al ? [14, 0, 30][i] : 0) + 'px;width:' + (al ? ['80%', '70%', '86%'][i] : '100%') + ';box-sizing:border-box' }));
      });
      var r = b / Math.max(1, a);
      out.innerHTML = '標籤到自己的格子 <b>' + a + '</b>，到上一組的格子 <b>' + b + '</b>（' + f1(r) + ' 倍）。' + (r < 1 ? '<span class="warn">標籤離「上面」的格子比離自己的格子還近。</span>大家會把字填錯格。' : r < 1.6 ? '<span class="warn">兩個距離差不多，看不出標籤屬於上面還是下面。</span>' : r < 2.5 ? '看得出分組了。再拉開一點會更清楚。' : '<span class="ok">一眼就看出三組。</span>組內的距離小、組和組的距離大，而且差兩倍以上。') +
        (al ? '<br><span class="warn">左邊沒有對齊：</span>就算分好組，還是顯得零亂——眼睛要一行一行重新找起點。' : '') +
        '<br>不需要畫框線、不需要加底色。<b>空白本身就是分隔線。</b>';
    }
    var A = L.slider(root, '標籤到自己格子的距離', 2, 30, 1, 16, String, upd), B = L.slider(root, '到上一組的距離', 2, 44, 1, 16, String, upd);
    L.pick(root, ['左邊對齊', '左邊不對齊'], 0, function (i) { al = i; upd(); });
    out = L.out(root); upd();
  });

  // ---- 第 4 章：對比 ----
  L.def('contrast', function (root) {
    L.title(root, '標題要比內文大多少，才看得出是標題？');
    var box = card(root), out, wt = 0;
    function upd() {
      var a = A.get(), r = a / 15; clear(box);
      box.appendChild(h('div', { style: 'font-size:' + a + 'px;font-weight:' + (wt ? 700 : 400) + ';line-height:1.25;margin-bottom:6px', text: '本週特價' }));
      box.appendChild(h('div', { style: 'font-size:15px;line-height:1.6', text: '全麥吐司買二送一，只到星期五。每天早上七點出爐，賣完為止。' }));
      var eff = r * (wt ? 1.15 : 1);
      out.innerHTML = '標題 ' + a + '、內文 15：標題是內文的 <b>' + r.toFixed(2) + ' 倍</b>' + (wt ? '，而且加粗' : '') + '。' + (eff < 1.1 ? '<span class="warn">幾乎一樣。</span>看不出哪一行是標題。' : eff < 1.4 ? '<span class="warn">有一點不一樣，但不夠。</span>這種「差一點點」最糟——看起來不像設計，像排版出錯。' : eff < 2.3 ? '<span class="ok">清楚。</span>一看就知道是故意的。' : '非常搶眼，適合海報；在一篇長文章裡會太吵。') +
        '<br>對比的原則：<b>要不就一樣，要不就差很多。</b>常用的做法是每一級放大固定的倍數，例如 ×1.25、×1.5 或 ×2：內文 15 的話，小標 19 或 22，大標 30。' + (wt && r < 1.2 ? '<br>大小一樣、只靠加粗也可以——粗細差得夠多的話。' : '');
    }
    var A = L.slider(root, '標題的大小', 13, 44, 1, 16, String, upd);
    L.pick(root, ['一樣粗', '加粗'], 0, function (i) { wt = i; upd(); });
    out = L.out(root); upd();
  });

  // ---- 第 5 章：字級、行距、行長 ----
  L.def('type', function (root) {
    L.title(root, '同一段話，調字的大小、行距和一行的長度');
    var box = card(root), out, TX = '設計不是把東西弄得漂亮，而是讓人不用想就知道怎麼看、怎麼用。好的設計常常讓人感覺不到它的存在：你不會注意到一扇好開的門，卻會記得每一扇讓你推錯方向的門。字也是一樣。排得好的文字，讀的人只會記得內容；排得不好的文字，讀的人只記得眼睛很累。';
    function upd() {
      var fs = A.get(), lh = B.get(), n = C.get(); clear(box);
      var p = box.appendChild(h('p', { style: 'margin:0;font-size:' + fs + 'px;line-height:' + lh + ';max-width:' + n + 'em', text: TX }));
      var real = Math.max(1, Math.min(n, Math.floor(p.clientWidth / fs) || n));
      out.innerHTML = '字 <b>' + fs + '</b> 像素，行距是字的 <b>' + lh + ' 倍</b>，一行大約 <b>' + real + '</b> 個字' + (real < n ? '（螢幕只有這麼寬，放不下你設定的 ' + n + ' 個）' : '') + '。<br>' +
        (fs < 14 ? '<span class="warn">字太小</span>：在手機上要瞇著眼睛看。內文一般不小於 15、16。 ' : fs > 20 ? '字很大：適合給長輩或在遠處看的東西。 ' : '') +
        (lh < 1.35 ? '<span class="warn">行距太擠</span>：上一行的下緣快碰到下一行的上緣，眼睛很容易跳錯行。 ' : lh > 2.05 ? '<span class="warn">行距太鬆</span>：行和行不像同一段了。 ' : lh >= 1.5 && lh <= 1.9 ? '<span class="ok">行距舒服。</span>中文的方塊字比較密，行距通常要 1.5 到 1.9 倍，比英文多一點。 ' : '') +
        (real > 40 ? '<span class="warn">一行太長</span>：讀到行尾，眼睛要跑很遠才回到下一行的開頭，容易找錯。' : real < 14 ? '<span class="warn">一行太短</span>：眼睛一直在換行，句子被切得很碎。' : real >= 20 && real <= 38 ? '<span class="ok">行長剛好。</span>中文一行 20 到 38 個字左右最好讀。' : '');
    }
    var A = L.slider(root, '字的大小', 11, 24, 1, 16, function (v) { return v + ' 像素'; }, upd), B = L.slider(root, '行距（字的幾倍）', 1, 2.4, 0.1, 1.2, String, upd), C = L.slider(root, '一行最多幾個字', 10, 60, 1, 60, function (v) { return v + ' 個'; }, upd);
    out = L.out(root); upd();
    if (window.addEventListener) window.addEventListener('resize', upd);
  });

  // ---- 第 6 章：對比度 ----
  L.def('color', function (root) {
    L.title(root, '這個底色配這個字，看得清楚嗎？');
    var TXC = [['黑', '#000000'], ['深灰', '#444444'], ['灰', '#888888'], ['白', '#ffffff'], ['藍', '#0969da'], ['紅', '#d1242f']], ti = 0, box = h('div'), out;
    function upd() {
      var bg = hsl2rgb(H.get(), S.get(), Lt.get()), fg = unhex(TXC[ti][1]), r = ratio(bg, fg); clear(box);
      var c = box.appendChild(h('div', { style: 'background:' + hex(bg) + ';color:' + TXC[ti][1] + ';border:1px solid #8b949e;border-radius:10px;padding:16px;margin:8px 0' }));
      c.appendChild(h('div', { style: 'font-size:24px;font-weight:700;line-height:1.3', text: '大標題的字' }));
      c.appendChild(h('div', { style: 'font-size:15px;line-height:1.6;margin-top:6px', text: '這是一般大小的內文。在大太陽下的手機螢幕上，你還讀得出這一行嗎？' }));
      c.appendChild(h('div', { style: 'font-size:11px;line-height:1.6;margin-top:6px', text: '這是很小的註解文字。' }));
      out.innerHTML = '底色 ' + hex(bg) + '，字是' + TXC[ti][0] + '色。對比度 <b>' + r.toFixed(1) + '：1</b>（最低 1：1 是完全一樣，最高 21：1 是黑配白）。<br>' +
        (r >= 7 ? '<span class="ok">很清楚，任何大小的字都可以。</span>' : r >= 4.5 ? '<span class="ok">及格：一般大小的內文可以用。</span>' : r >= 3 ? '<span class="warn">只適合大而粗的標題；</span>內文和小字會看不清楚。' : '<span class="warn">不及格。</span>視力不好的人、螢幕反光的時候，根本讀不到。') +
        '<br>決定清不清楚的幾乎全是<b>明度</b>的差距，不是色相。試試看：把彩度拉到最高、挑一個鮮豔的紅色底，配上藍色的字——兩個顏色「差很多」，但明度接近，對比度很低，字還會刺眼地抖動。<br><span class="lab-note">4.5：1 和 3：1 是國際上通用的網頁無障礙標準訂的門檻。</span>';
    }
    L.pick(root, TXC.map(function (x) { return x[0] + '字'; }), 0, function (i) { ti = i; upd(); });
    root.appendChild(box);
    var H = L.slider(root, '底色：色相', 0, 359, 1, 50, function (v) { return v + '°'; }, upd), S = L.slider(root, '底色：彩度', 0, 100, 1, 90, function (v) { return v + '%'; }, upd), Lt = L.slider(root, '底色：明度', 0, 100, 1, 55, function (v) { return v + '%'; }, upd);
    out = L.out(root); upd();
  });

  // ---- 第 7 章：留白 ----
  L.def('space', function (root) {
    L.title(root, '內容不變，只調空白');
    var wrap = root.appendChild(h('div', { style: 'background:#eaeef2;border-radius:10px;padding:10px;margin:8px 0' })), out;
    function upd() {
      var p = A.get(), g = B.get(); clear(wrap);
      var c = wrap.appendChild(h('div', { style: 'background:#fff;color:#1f2328;border-radius:8px;padding:' + p + 'px;overflow:hidden' }));
      c.appendChild(h('div', { style: 'font-size:20px;font-weight:700;line-height:1.3;margin-bottom:' + g + 'px', text: '小安的麵包店' }));
      c.appendChild(h('div', { style: 'font-size:14px;line-height:1.6;margin-bottom:' + g + 'px', text: '每天早上七點出爐。用的是本地的小麥和自己養的酵母，不加防腐劑。' }));
      c.appendChild(h('div', { style: 'font-size:14px;line-height:1.6;margin-bottom:' + g + 'px;color:#57606a', text: '週一公休 ・ 早上 7 點到晚上 8 點' }));
      c.appendChild(h('span', { style: 'display:inline-block;background:' + BLU + ';color:#fff;font-weight:700;font-size:15px;padding:8px 18px;border-radius:8px', text: '看今天的麵包' }));
      out.innerHTML = '四周的邊界 <b>' + p + '</b>，每一塊之間 <b>' + g + '</b>。' + (p < 8 ? '<span class="warn">字貼著卡片的邊緣</span>，像是快掉出去了，也像是做的人沒有檢查。' : '') + (g < 5 ? ' <span class="warn">幾塊內容黏在一起</span>，分不出哪裡是一段的結束。' : '') +
        (p >= 14 && g >= 10 && p <= 28 && g <= 22 ? '<span class="ok">舒服。</span>邊界讓內容有「框」，間距把它分成標題、說明、時間、按鈕四塊。' : p > 28 || g > 22 ? ' 空白很多：看起來從容、高級，但同樣的螢幕放得下的東西變少了。這是取捨。' : '') +
        '<br>留白不是浪費空間。它是版面上<b>不花任何墨水的分隔線</b>：告訴眼睛哪些東西在一起、哪裡可以停一下。<br><span class="lab-note">常用的做法：選一個基本單位（例如 8），所有的邊界和間距都用它的倍數——8、16、24、32——版面自然就整齊。</span>';
    }
    var A = L.slider(root, '四周的邊界', 0, 36, 1, 2, String, upd), B = L.slider(root, '每一塊之間的距離', 0, 28, 1, 1, String, upd);
    out = L.out(root); upd();
  });

  // ---- 第 8 章：縱軸 ----
  L.def('axis', function (root) {
    L.title(root, '同樣的兩個數字，縱軸從哪裡開始畫？');
    var fig = root.appendChild(L.svg(480, 230)), out;
    function upd() {
      var b = A.get(), v1 = 92, v2 = B.get(), top = 14, bot = 196, sc = (bot - top) / (100 - b), i; clear(fig);
      L.add(fig, [s('line', { x1: 70, y1: top, x2: 70, y2: bot, stroke: 'currentColor', 'stroke-opacity': 0.6 }), s('line', { x1: 70, y1: bot, x2: 440, y2: bot, stroke: 'currentColor', 'stroke-opacity': 0.6 })]);
      for (i = 0; i <= 4; i++) { var v = b + (100 - b) * i / 4, y = bot - (v - b) * sc; fig.appendChild(L.txt(62, y + 5, f1(v), 'end', 'sm')); fig.appendChild(s('line', { x1: 70, y1: y, x2: 440, y2: y, stroke: 'currentColor', 'stroke-opacity': 0.12 })); }
      [[v1, '#ff9492', '甲牌', 150], [v2, '#54aeff', '乙牌', 300]].forEach(function (d) {
        var y = bot - (d[0] - b) * sc; L.add(fig, [s('rect', { x: d[3], y: y, width: 90, height: Math.max(0, bot - y), fill: d[1], stroke: '#1f2328' }), L.txt(d[3] + 45, y - 6, String(d[0]), 'middle', 'sm b'), L.txt(d[3] + 45, bot + 22, d[2], 'middle', 'sm b')]);
      });
      var look = (v2 - b) / Math.max(0.01, v1 - b), real = v2 / v1;
      out.innerHTML = '甲牌 92 分，乙牌 ' + v2 + ' 分，實際上乙牌只多了 <b>' + Math.round((real - 1) * 100) + '%</b>。<br>縱軸從 <b>' + b + '</b> 開始畫：乙牌的長條是甲牌的 <b>' + f1(look) + ' 倍</b>高。' + (b === 0 ? '<span class="ok">長條的高度和數字成正比，這是誠實的畫法。</span>' : look > 1.5 ? '<span class="warn">圖在說「差很多」，數字在說「差不多」。</span>大部分的人只看圖，不看刻度。' : '有一點誇大。') +
        '<br>長條圖是用<b>長度</b>在傳達數字，所以縱軸一定要從 0 開始。（折線圖要表達的是「變化的趨勢」，縱軸可以不從 0 開始，但要標清楚。）看到差距很驚人的長條圖，第一件事就是看縱軸的最下面是多少。';
    }
    var A = L.slider(root, '縱軸從哪裡開始', 0, 90, 5, 90, String, upd), B = L.slider(root, '乙牌的分數', 93, 100, 1, 96, String, upd);
    out = L.out(root); upd();
  });

  // ---- 第 9 章：點得到嗎 ----
  L.def('fitts', function (root) {
    L.title(root, '大而近的按鈕，和小而遠的按鈕，哪個點得快？');
    var TR = [[0, 56], [1, 18], [0, 56], [1, 18], [0, 56], [1, 18], [0, 56], [1, 18]], k = -1, t0 = 0, rec = [[], []], miss = [0, 0], pad, out;
    function draw(showTarget) {
      clear(pad);
      if (k < 0 || k >= TR.length) { pad.appendChild(h('div', { style: 'position:absolute;left:0;right:0;top:70px;text-align:center;color:#57606a', text: k < 0 ? '按「開始」' : '做完了。可以再按「開始」重做' })); return; }
      var far = TR[k][0], sz = TR[k][1];
      var st = h('div', { role: 'button', tabindex: 0, 'aria-label': '起點', style: 'position:absolute;left:14px;top:66px;width:48px;height:48px;border-radius:50%;background:' + (showTarget ? '#d0d7de' : '#1f2328') + ';color:#fff;font-size:12px;line-height:48px;text-align:center;cursor:pointer', text: showTarget ? '' : '先按我' });
      st.addEventListener('pointerdown', function (e) { e.preventDefault(); e.stopPropagation(); if (!showTarget) { t0 = performance.now(); draw(true); } });
      pad.appendChild(st);
      if (showTarget) {
        var tg = h('div', { role: 'button', tabindex: 0, 'aria-label': '目標', style: 'position:absolute;' + (far ? 'right:16px' : 'left:92px') + ';top:' + (90 - sz / 2) + 'px;width:' + sz + 'px;height:' + sz + 'px;border-radius:6px;background:' + BLU + ';cursor:pointer' });
        tg.addEventListener('pointerdown', function (e) { e.preventDefault(); e.stopPropagation(); var dt = performance.now() - t0; if (dt < 5000) rec[far].push(dt); k++; draw(false); res(); });
        pad.appendChild(tg);
      }
    }
    function avg(a) { return a.length ? a.reduce(function (x, y) { return x + y; }, 0) / a.length : 0; }
    function res() {
      var a = avg(rec[0]), b = avg(rec[1]);
      out.innerHTML = (k < 0 ? '一共 8 次。每次先按左邊的黑色圓點，藍色的目標就會出現，盡快點它。一半的目標<b>又大又近</b>，一半<b>又小又遠</b>。' : '第 ' + Math.min(k + 1, 8) + '／8 次。') +
        (rec[0].length || rec[1].length ? '<br>又大又近：平均 <b>' + (a ? Math.round(a) + ' 毫秒' : '—') + '</b>，點歪 ' + miss[0] + ' 次。又小又遠：平均 <b>' + (b ? Math.round(b) + ' 毫秒' : '—') + '</b>，點歪 ' + miss[1] + ' 次。' : '') +
        (k >= TR.length && a && b ? '<br>' + (b > a * 1.15 ? '<span class="ok">小而遠的慢了 ' + Math.round((b / a - 1) * 100) + '%。</span>' : '這次差別不大——再做一次，或用手機上的拇指試試。') + ' 手要先快速移過去，快到的時候再慢下來瞄準；目標越小，瞄準的那一段越久，也越容易點到旁邊。' : '') +
        '<br>所以：<b>最常用的按鈕要做大、放在手指容易到的地方；</b>危險的按鈕（刪除）可以小一點、遠一點；手機上的按鈕邊長至少要有大約 9 毫米（44 到 48 個點），兩個按鈕之間要留空。';
    }
    L.button(root, '開始', function () { k = 0; rec = [[], []]; miss = [0, 0]; draw(false); res(); });
    pad = root.appendChild(h('div', { style: 'position:relative;height:180px;background:#fff;border:1px solid #d0d7de;border-radius:10px;margin:8px 0;overflow:hidden;touch-action:manipulation;user-select:none;-webkit-user-select:none' }));
    pad.addEventListener('pointerdown', function () { if (k >= 0 && k < TR.length && t0 && pad.children.length > 1) { miss[TR[k][0]]++; res(); } });
    out = L.out(root); draw(false); res();
  });

  // ---- 第 10 章：找幾個人來試 ----
  L.def('users', function (root) {
    L.title(root, '找幾個人來試用，可以抓到多少問題？');
    var fig = root.appendChild(h('div')), out;
    function upd() {
      var n = A.get(), p = B.get() / 100, f = function (x) { return 100 * (1 - Math.pow(1 - p, x)); }, ch = L.chart(480, 190, { xr: [0, 15], yr: [0, 100], xt: [[0, '0'], [5, '5'], [10, '10'], [15, '15 人']], yt: [[50, '50%'], [100, '100%']], yl: '找到的問題' });
      ch.fn(f, 'c1', 150); ch.dot(n, f(n), 'd2'); clear(fig); fig.appendChild(ch.el);
      var now = f(n), next = f(n + 1) - now;
      out.innerHTML = '假設每一個問題，平均有 <b>' + Math.round(p * 100) + '%</b> 的機會被任何一位試用的人碰到。找 <b>' + n + '</b> 個人：大約找到 <b>' + Math.round(now) + '%</b> 的問題。再多找 1 個人，只多找到 ' + f1(next) + '%。<br>' +
        (n === 0 ? '<span class="warn">沒有找任何人試：找到 0%。</span>做的人自己永遠看不到自己設計的問題——因為他已經知道該怎麼用了。' : n <= 2 ? '只找一兩個人，就已經比完全不測好非常多。' : n <= 6 ? '<span class="ok">三到五個人是最划算的。</span>大部分嚴重的問題都已經出現了。' : '後面的人碰到的，大多是前面的人已經碰過的問題。與其一次找 15 個人，不如找 5 個人、改好、再找 5 個人測改過的版本——三輪下來找到的問題多得多。') +
        '<br><span class="lab-note">31% 是 1990 年代的研究者從很多實際的測試裡算出來的平均值；你的產品可能高一點或低一點，把它拉到 15% 看看會怎樣。這個模型說的是「找出問題」，不是「統計多少人喜歡」——後者需要的人多得多。</span>';
    }
    var A = L.slider(root, '找幾個人', 0, 15, 1, 0, function (v) { return v + ' 人'; }, upd), B = L.slider(root, '每個人碰到某個問題的機會', 10, 60, 1, 31, function (v) { return v + '%'; }, upd);
    out = L.out(root); upd();
  });

  // ---- 第 11 章：色覺 ----
  L.def('cb', function (root) {
    L.title(root, '分不出紅綠的人，看到的是什麼？');
    var PAL = [['紅綠燈', ['#1a7f37', '#d4a72c', '#d1242f']], ['藍、橘、灰', ['#0969da', '#e16f24', '#57606a']], ['同一個藍，深淺不同', ['#0a3069', '#218bff', '#b6e3ff']]], ICON = ['✓', '！', '✗'], WORD = ['完成', '注意', '錯誤'], pi = 0, mode = 1, extra = 0, box = h('div'), out;
    function row(title, k) {
      var d = h('div', { style: 'margin:6px 0' }, h('div', { 'class': 'lab-note', style: 'margin:0 0 4px', text: title }));
      PAL[pi][1].forEach(function (c, i) { var bg = sim(c, k), fg = ratio(unhex(bg), [255, 255, 255]) < 3 ? '#1f2328' : '#fff'; d.appendChild(h('span', { style: 'display:inline-block;min-width:74px;text-align:center;margin:0 8px 6px 0;padding:8px 10px;border-radius:8px;font-weight:700;color:' + fg + ';background:' + bg, text: extra ? ICON[i] + ' ' + WORD[i] : '　' })); });
      return d;
    }
    function upd() {
      clear(box); box.appendChild(row('一般色覺的人看到的', 0)); box.appendChild(row(mode === 1 ? '綠色弱的人看到的（模擬）' : '紅色弱的人看到的（模擬）', mode));
      var cs = PAL[pi][1].map(function (c) { return unhex(sim(c, mode)); }), d01 = ratio(cs[0], cs[2]);
      function dist(a, b) { return Math.sqrt(Math.pow(a[0] - b[0], 2) + Math.pow(a[1] - b[1], 2) + Math.pow(a[2] - b[2], 2)); }
      var close = dist(cs[0], cs[2]) < 60 || dist(cs[0], cs[1]) < 45 || dist(cs[1], cs[2]) < 45;
      out.innerHTML = '這三個色塊代表三種狀態：完成、注意、錯誤。<br>' + (close ? (extra ? '<span class="ok">顏色還是很像，但是有符號和文字，一樣看得懂。</span>' : '<span class="warn">在下面那一排，至少有兩個色塊幾乎分不出來。</span>如果只靠顏色，這個人不知道哪個是「完成」、哪個是「錯誤」。') : '<span class="ok">這組顏色在兩排裡都分得開。</span>' + (pi === 2 ? '靠的是<b>明度</b>的差別——深淺不同，任何色覺的人都看得出來，印成黑白也行。' : '藍和橘是很安全的組合。')) +
        '<br>大約每 12 到 20 個男生就有 1 個人分辨紅綠有困難（女生少得多）。一個班上很可能就有一兩位。<br>兩個做法，最好一起用：① 選明度差得夠多的顏色；② <b>不要只靠顏色</b>傳達意思，加上形狀、符號或文字。<br><span class="lab-note">下排是用公開的色覺模擬公式算出來的近似結果，每個人實際看到的不完全一樣。</span>';
    }
    L.pick(root, PAL.map(function (p) { return p[0]; }), 0, function (i) { pi = i; upd(); });
    L.pick(root, ['模擬綠色弱', '模擬紅色弱'], 0, function (i) { mode = i + 1; upd(); });
    L.pick(root, ['只有顏色', '加上符號和文字'], 0, function (i) { extra = i; upd(); });
    root.appendChild(box); out = L.out(root); upd();
  });

  // ---- 第 12 章：會動的紙上原型 ----
  L.def('proto', function (root) {
    L.title(root, '一個只有方塊的原型：試著借到《昆蟲圖鑑》');
    var scr = 'home', taps = 0, done = false, fig = root.appendChild(L.svg(300, 330)), out;
    fig.style.maxWidth = '300px';
    function btn(x, y, w, ht, label, go, primary) {
      var g = s('g', { role: 'button', tabindex: 0, 'aria-label': label, style: 'cursor:pointer' }, s('rect', { x: x, y: y, width: w, height: ht, rx: 8, fill: primary ? '#1f2328' : '#eaeef2', stroke: '#1f2328', 'stroke-width': 1.5 }), s('text', { x: x + w / 2, y: y + ht / 2 + 6, 'text-anchor': 'middle', 'class': 'sm b', fill: primary ? '#fff' : '#1f2328', 'pointer-events': 'none', text: label }));
      g.addEventListener('click', function () { taps++; if (go === 'ok') done = true; scr = go; draw(); });
      return g;
    }
    function label(x, y, t, cls) { return s('text', { x: x, y: y, 'class': cls || 'sm', fill: '#1f2328', text: t }); }
    function draw() {
      clear(fig);
      fig.appendChild(s('rect', { x: 30, y: 4, width: 240, height: 322, rx: 22, fill: '#fff', stroke: '#1f2328', 'stroke-width': 2.5 }));
      if (scr === 'home') L.add(fig, [label(52, 44, '圖書館', 'b'), btn(52, 70, 196, 54, '找書', 'find'), btn(52, 136, 196, 54, '我的借書', 'mine'), btn(52, 202, 196, 54, '開放時間', 'hours')]);
      else if (scr === 'find') L.add(fig, [label(52, 44, '找書', 'b'), btn(52, 62, 196, 46, '太空探險', 'bookx'), btn(52, 116, 196, 46, '昆蟲圖鑑', 'book'), btn(52, 170, 196, 46, '怪獸故事', 'bookx'), btn(52, 270, 90, 40, '← 回上頁', 'home')]);
      else if (scr === 'book') L.add(fig, [label(52, 44, '昆蟲圖鑑', 'b'), s('rect', { x: 52, y: 60, width: 80, height: 104, fill: '#eaeef2', stroke: '#8b949e' }), label(144, 84, '可以借'), label(144, 108, '借期 14 天'), btn(52, 184, 196, 54, '借這本', 'ok', true), btn(52, 270, 90, 40, '← 回上頁', 'find')]);
      else if (scr === 'bookx') L.add(fig, [label(52, 44, '（另一本書）', 'b'), label(52, 90, '這不是你要找的那一本。'), btn(52, 270, 90, 40, '← 回上頁', 'find')]);
      else if (scr === 'mine') L.add(fig, [label(52, 44, '我的借書', 'b'), label(52, 90, done ? '昆蟲圖鑑　還有 14 天' : '目前沒有借任何書。'), btn(52, 270, 90, 40, '← 回上頁', 'home')]);
      else if (scr === 'hours') L.add(fig, [label(52, 44, '開放時間', 'b'), label(52, 90, '週二到週日 9:00–17:00'), btn(52, 270, 90, 40, '← 回上頁', 'home')]);
      else if (scr === 'ok') L.add(fig, [label(52, 44, '借好了', 'b'), label(52, 100, '《昆蟲圖鑑》'), label(52, 126, '請在 14 天內歸還。'), btn(52, 184, 196, 54, '回首頁', 'home')]);
      out.innerHTML = '你按了 <b>' + taps + '</b> 下。' + (done ? '<span class="ok">任務完成。</span>最少要按 3 下（找書 → 昆蟲圖鑑 → 借這本）。' + (taps > 4 ? '你多按了幾下——在哪裡猶豫或走錯了？那就是這個設計可以改的地方。' : '') : '任務：<b>借到《昆蟲圖鑑》。</b>') +
        '<br>這個「App」沒有顏色、沒有圖片、沒有真的資料，做它只要幾分鐘。但它已經可以回答最重要的問題：<b>人找不找得到路？</b>把它拿給別人試（不要教他），看他第一下按哪裡。<br><span class="lab-note">真的紙上原型更簡單：每個畫面畫在一張便利貼上，對方「按」哪裡，你就換上對應的那一張。</span>';
    }
    L.button(root, '重來', function () { scr = 'home'; taps = 0; done = false; draw(); });
    out = L.out(root); draw();
  });
})();
