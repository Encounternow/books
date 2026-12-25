// 《系統設計 2》的互動元件。底層在 theme/lab-core.js。
(function () {
  var L = Lab, h = L.h, s = L.s;
  var RED = '#e5534b', GRN = '#3fa55b', BLU = '#2f81f7', YEL = '#e5a50a', PUR = '#8e6fd8';
  function clear(e) { while (e.firstChild) e.removeChild(e.firstChild); }
  function cell(fig, x, y, w, t, col, op) { L.add(fig, [s('rect', { x: x, y: y, width: w, height: 30, rx: 4, fill: col, opacity: op || .8 }), L.txt(x + w / 2, y + 20, t, 'middle', 'sm b')]); }

  // ---- 第 1 章：佇列型 vs 日誌型 ----
  L.def('qvlog', function (root) {
    L.title(root, '同樣的訊息，兩種系統怎麼處理');
    var fig = root.appendChild(L.svg(480, 190)), out, n, qhead, offA, offB, last;
    function reset() { n = 3; qhead = 0; offA = 0; offB = 0; last = ''; draw(); }
    function draw() {
      clear(fig);
      fig.appendChild(L.txt(10, 18, '佇列型：拿走就刪掉', 'start', 'sm b'));
      for (var i = qhead; i < n; i++) cell(fig, 10 + (i - qhead) * 42, 26, 38, '#' + (i + 1), PUR);
      if (qhead >= n) fig.appendChild(L.txt(14, 46, '（空的）', 'start', 'sm'));
      fig.appendChild(L.txt(10, 98, '日誌型：留著，每個讀者記自己讀到哪', 'start', 'sm b'));
      for (i = 0; i < n; i++) cell(fig, 10 + i * 42, 106, 38, '#' + (i + 1), BLU, i < Math.min(offA, offB) ? .35 : .8);
      L.add(fig, [L.txt(10 + offA * 42, 154, '▲ 甲', 'start', 'sm t2 b'), L.txt(10 + offB * 42, 174, '▲ 乙', 'start', 'sm t3 b')]);
      out.innerHTML = (last ? last + '<br>' : '') + '佇列裡還有 <b>' + (n - qhead) + '</b> 則；日誌裡一共 <b>' + n + '</b> 則，甲讀到第 ' + offA + ' 則、乙讀到第 ' + offB + ' 則。佇列型像信箱：一封信被一個人拿走就沒了，適合「這件工作只要做一次」。日誌型像帳本：寫上去就留著，誰都可以從自己的書籤往下讀，也可以把書籤撥回去重讀，適合「同一件事有很多系統要知道」。';
    }
    L.button(root, '新增一則訊息', function () { if (n < 10) { n++; last = '第 ' + n + ' 則訊息同時寫進兩邊。'; } draw(); });
    L.button(root, '佇列：取一則', function () { if (qhead < n) { qhead++; last = '佇列的 #' + qhead + ' 被取走、刪掉，別人再也拿不到。'; } else last = '佇列是空的。'; draw(); });
    L.button(root, '日誌：甲讀一則', function () { if (offA < n) { offA++; last = '甲讀了 #' + offA + '，只是把自己的書籤往右移，訊息還在。'; } draw(); });
    L.button(root, '日誌：乙讀一則', function () { if (offB < n) { offB++; last = '乙讀了 #' + offB + '，和甲互不影響。'; } draw(); });
    L.button(root, '甲從頭重讀', function () { offA = 0; last = '甲把書籤撥回 0：可以把所有歷史重新處理一次。佇列型做不到。'; draw(); });
    out = L.out(root); reset();
  });

  // ---- 第 3 章：鍵決定分割區 ----
  L.def('partition', function (root) {
    L.title(root, '同一個鍵，永遠進同一個分割區');
    var fig = root.appendChild(L.svg(480, 170)), out, P, seq, last, COL = [RED, BLU, GRN, YEL, PUR];
    function reset() { P = [[], [], []]; seq = 0; last = ''; draw(); }
    function send(k) { var p = k === null ? seq % 3 : k % 3; seq++; if (P[p].length >= 9) P[p].shift(); P[p].push([k, seq]); last = k === null ? '沒有鍵的訊息 → 輪流分配，這次進分割區 ' + p + '。' : '訂單 ' + String.fromCharCode(65 + k) + ' 的事件 → 用鍵算出分割區 ' + p + '（每次都一樣）。'; draw(); }
    function draw() {
      clear(fig);
      P.forEach(function (q, i) { fig.appendChild(L.txt(10, 38 + i * 50, '分割區 ' + i, 'start', 'sm b')); q.forEach(function (m, j) { cell(fig, 80 + j * 43, 18 + i * 50, 39, (m[0] === null ? '–' : String.fromCharCode(65 + m[0])) + m[1], m[0] === null ? '#999' : COL[m[0]]); }); });
      out.innerHTML = (last ? last + '<br>' : '') + '方塊上的字母是哪一張訂單、數字是送出的順序。同一張訂單（同一個顏色）的事件全部落在同一列，而且<b>列內的順序和送出的順序一樣</b>；不同列之間就沒有先後保證。所以「同一張訂單的『已建立、已付款、已出貨』不能亂掉」這種需求，鍵就選訂單編號。分割區越多，能同時處理的消費者越多。';
    }
    [0, 1, 2, 3, 4].forEach(function (k) { L.button(root, '訂單 ' + String.fromCharCode(65 + k), function () { send(k); }); });
    L.button(root, '沒有鍵', function () { send(null); }); L.button(root, '清空', reset);
    out = L.out(root); reset(); [0, 1, 0, 2, 1, 0].forEach(send); last = ''; draw();
  });

  // ---- 第 6 章：LSM 樹 ----
  L.def('lsm', function (root) {
    L.title(root, '寫入只管往上堆，整理留給背景');
    var fig = root.appendChild(L.svg(480, 200)), out, mem, files, last, step, KEYS = ['apple', 'kiwi', 'mango', 'pear', 'plum'];
    function reset() { mem = {}; files = []; last = ''; step = 0; draw(); }
    function flush() { var ks = Object.keys(mem).sort(); if (!ks.length) return; files.unshift(ks.map(function (k) { return [k, mem[k]]; })); mem = {}; last = '記憶體表滿了：整批排好序，寫成一個新檔案。舊檔案一個字都沒改。'; }
    function put(k) { step++; mem[k] = step; last = '寫入 ' + k + ' ＝ v' + step + '：只放進記憶體表（同時記一筆日誌）。'; if (Object.keys(mem).length >= 3) flush(); draw(); }
    function compact() { if (files.length < 2) { last = '至少要有兩個檔案才需要合併。'; draw(); return; } var m = {}; for (var i = files.length - 1; i >= 0; i--) files[i].forEach(function (e) { m[e[0]] = e[1]; }); var before = files.reduce(function (a, f) { return a + f.length; }, 0); files = [Object.keys(m).sort().map(function (k) { return [k, m[k]]; })]; last = '背景合併：' + before + ' 筆併成 ' + files[0].length + ' 筆，同一個鍵只留最新的值。'; draw(); }
    function draw() {
      clear(fig);
      fig.appendChild(L.txt(10, 20, '記憶體表', 'start', 'sm b')); Object.keys(mem).sort().forEach(function (k, i) { cell(fig, 90 + i * 92, 2, 86, k + ' v' + mem[k], YEL); });
      files.slice(0, 4).forEach(function (f, r) { fig.appendChild(L.txt(10, 66 + r * 38, '檔案 ' + (files.length - r), 'start', 'sm b')); f.forEach(function (e, i) { cell(fig, 90 + i * 76, 48 + r * 38, 72, e[0] + ' v' + e[1], BLU, .7); }); });
      var reads = (Object.keys(mem).length ? 1 : 0) + files.length;
      out.innerHTML = (last ? last + '<br>' : '') + '現在有 ' + files.length + ' 個檔案。要讀一個鍵，最壞得從新到舊找 <b>' + Math.max(1, reads) + '</b> 個地方。' + (files.length >= 3 ? '<span class="warn">檔案一多，讀取就變慢，</span>按「背景合併」看看。' : '') + '寫入永遠只是「往後加」，所以很快；代價是同一個鍵的舊版本散在好幾個檔案裡，要靠合併來清。這就是 LSM 樹「寫快、讀要多找幾處」的由來。';
    }
    KEYS.forEach(function (k) { L.button(root, '寫 ' + k, function () { put(k); }); }); L.button(root, '背景合併', compact); L.button(root, '清空', reset);
    out = L.out(root); reset(); ['apple', 'mango', 'pear', 'apple', 'kiwi'].forEach(put); last = ''; draw();
  });

  // ---- 第 11-2 章：IVF 要查幾群 ----
  L.def('ivf', function (root) {
    L.title(root, '多查幾群：比較準，也比較慢');
    var fig = root.appendChild(L.svg(480, 250)), out, C = [], P = [], q = [262, 118], seed = 7;
    function rnd() { seed = (seed * 16807) % 2147483647; return seed / 2147483647; }
    for (var i = 0; i < 9; i++) C.push([70 + (i % 3) * 170 + (rnd() - .5) * 50, 45 + Math.floor(i / 3) * 80 + (rnd() - .5) * 30]);
    C.forEach(function (c, k) { for (var j = 0; j < 22; j++) P.push([c[0] + (rnd() + rnd() - 1) * 62, c[1] + (rnd() + rnd() - 1) * 34, k]); });
    function d(a, b) { return Math.sqrt((a[0] - b[0]) * (a[0] - b[0]) + (a[1] - b[1]) * (a[1] - b[1])); }
    var truth = P.map(function (p, i) { return [d(p, q), i]; }).sort(function (a, b) { return a[0] - b[0]; }).slice(0, 10).map(function (e) { return e[1]; });
    function upd() {
      clear(fig);
      var np = A.get(), near = C.map(function (c, k) { return [d(c, q), k]; }).sort(function (a, b) { return a[0] - b[0]; }).slice(0, np).map(function (e) { return e[1]; }), got = 0, scanned = 0;
      P.forEach(function (p, i) { var inn = near.indexOf(p[2]) >= 0, t = truth.indexOf(i) >= 0; if (inn) scanned++; if (inn && t) got++; fig.appendChild(s('circle', { cx: p[0], cy: p[1], r: t ? 5.5 : 3.5, fill: t ? (inn ? GRN : RED) : (inn ? BLU : '#999'), opacity: inn || t ? .9 : .35 })); });
      C.forEach(function (c, k) { fig.appendChild(s('rect', { x: c[0] - 5, y: c[1] - 5, width: 10, height: 10, fill: near.indexOf(k) >= 0 ? YEL : 'none', stroke: 'currentColor', 'stroke-width': 1.5 })); });
      L.add(fig, [s('circle', { cx: q[0], cy: q[1], r: 8, fill: 'none', stroke: 'currentColor', 'stroke-width': 3 }), L.txt(q[0] + 12, q[1] - 10, '問題', 'start', 'sm b')]);
      out.innerHTML = '查最近的 <b>' + np + '</b> 群（黃色方塊是被選中的中心）：只比對 ' + scanned + ' 筆（全部 ' + P.length + ' 筆的 ' + Math.round(scanned / P.length * 100) + '%），真正最近的 10 筆裡找到 <b>' + got + '</b> 筆（綠色大點），漏掉 ' + (10 - got) + ' 筆（紅色大點）。' +
        (got === 10 ? '<span class="ok">全部找到。</span>' : '漏掉的那些，是因為它們被分在隔壁那一群，而那一群的中心離問題比較遠。') + '向量搜尋幾乎都是這種「近似」搜尋：用一點點準確度換很多速度。這個數量（常叫 nprobe）是最重要的調整鈕。';
    }
    var A = L.slider(root, '查最近的幾群', 1, 9, 1, 1, function (v) { return v + ' 群'; }, upd);
    out = L.out(root); upd();
  });

  // ---- 第 21 章：限時保留 ----
  L.def('hold', function (root) {
    L.title(root, '保留 15 分鐘：付款或逾時');
    var fig = root.appendChild(L.svg(480, 120)), out, stock, holds, sold, now, last;
    function reset() { stock = 10; holds = []; sold = 0; now = 0; last = ''; draw(); }
    function draw() {
      clear(fig);
      var x = 10; function row(k, col, t) { for (var i = 0; i < k; i++) { fig.appendChild(s('rect', { x: x, y: 40, width: 40, height: 40, rx: 6, fill: col, opacity: .8 })); x += 46; } }
      row(stock, GRN); holds.forEach(function (hd) { for (var i = 0; i < hd[0]; i++) { L.add(fig, [s('rect', { x: x, y: 40, width: 40, height: 40, rx: 6, fill: YEL, opacity: .85 }), L.txt(x + 20, 65, (hd[1] - now) + '′', 'middle', 'sm b')]); x += 46; } }); row(sold, '#999');
      L.add(fig, [L.txt(10, 24, '綠：可以賣　黃：保留中（剩幾分鐘）　灰：已售出', 'start', 'sm'), L.txt(10, 108, '現在是第 ' + now + ' 分鐘', 'start', 'sm b')]);
      out.innerHTML = (last ? last + '<br>' : '') + '庫存 <b>' + stock + '</b>、保留中 ' + holds.reduce(function (a, b) { return a + b[0]; }, 0) + '、已售出 ' + sold + '；三個加起來永遠是 10。保留的意思是「先把位子從庫存拿掉，但還不算賣出」。沒有保留，兩個人可能同時付款買到同一個位子；保留不設期限，有人選了不付錢，位子就永遠卡住。所以要有期限，而且期限到了一定要有程式把位子放回去。';
    }
    L.button(root, '有人選 2 個位子', function () { if (stock >= 2) { stock -= 2; holds.push([2, now + 15]); last = '庫存減 2，建立一筆保留，第 ' + (now + 15) + ' 分鐘到期。'; } else last = '<span class="warn">庫存不夠：</span>直接告訴使用者，回到搜尋。保留中的位子不能賣給別人。'; draw(); });
    L.button(root, '最早那一筆付款', function () { if (holds.length) { var hd = holds.shift(); sold += hd[0]; last = '付款成功：保留變成訂位，' + hd[0] + ' 個位子售出。'; } else last = '現在沒有保留中的訂單。'; draw(); });
    L.button(root, '過 5 分鐘', function () { now += 5; var back = 0; holds = holds.filter(function (hd) { if (hd[1] <= now) { back += hd[0]; return false; } return true; }); stock += back; last = '時間到第 ' + now + ' 分鐘。' + (back ? '<span class="ok">有保留逾時：' + back + ' 個位子回到庫存。</span>' : ''); draw(); });
    L.button(root, '重來', reset);
    out = L.out(root); reset();
  });
})();
