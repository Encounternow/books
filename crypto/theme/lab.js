// 《密碼學》的互動元件。底層在 theme/lab-core.js。
(function () {
  var L = Lab, h = L.h, s = L.s;
  var RED = '#e5534b', GRN = '#3fa55b', BLU = '#2f81f7', YEL = '#e5a50a', PUR = '#8e6fd8';
  function clear(e) { while (e.firstChild) e.removeChild(e.firstChild); }
  function mono(root) { return root.appendChild(h('p', { style: 'font-family:ui-monospace,Menlo,monospace;font-size:1.15em;font-weight:700;margin:8px 0;word-break:break-all;line-height:1.6' })); }
  function input(root, label, val, cb) { var row = root.appendChild(h('div', { 'class': 'lab-row' })), i = h('input', { type: 'text', value: val, maxlength: 60, style: 'flex:1;min-width:0;font:inherit;padding:4px 8px' }); L.add(row, [h('span', { text: label }), i]); i.addEventListener('input', cb); return i; }
  function shift(t, k) { return t.toUpperCase().replace(/[A-Z]/g, function (c) { return String.fromCharCode((c.charCodeAt(0) - 65 + k + 26) % 26 + 65); }); }

  // ---- 第 2 章：凱薩密碼 ----
  L.def('caesar', function (root) {
    L.title(root, '轉幾格，字就變成什麼');
    var fig = root.appendChild(L.svg(480, 70)), inp = input(root, '明文', 'HELLO WORLD', function () { upd(); }), res = mono(root), out;
    function upd() {
      clear(fig);
      var k = A.get();
      for (var i = 0; i < 26; i++) L.add(fig, [L.txt(11 + i * 18, 22, String.fromCharCode(65 + i), 'middle', 'sm b'), s('rect', { x: 2 + i * 18, y: 36, width: 17, height: 24, rx: 3, fill: i === 0 ? YEL : BLU, opacity: i === 0 ? .9 : .25 }), L.txt(11 + i * 18, 53, String.fromCharCode(65 + (i + k) % 26), 'middle', 'sm b')]);
      var c = shift(inp.value, k);
      res.innerHTML = '<span style="color:' + RED + '">' + c.replace(/</g, '') + '</span>';
      out.innerHTML = '金鑰 ＝ <b>' + k + '</b>：上排是明文字母，下排是它變成的密文字母（A → ' + String.fromCharCode(65 + k % 26) + '）。解密就是往回轉 ' + k + ' 格，也就是再往前轉 ' + ((26 - k) % 26) + ' 格。' + (k === 13 ? '<span class="ok">13 格很特別：再轉 13 格剛好繞一圈，加密和解密是同一個動作（ROT13）。</span>' : k === 0 || k === 26 ? '<span class="warn">轉 0 格等於沒加密。</span>' : '') + '金鑰只有 25 種有用的選擇，一個一個試，幾分鐘就破了；這就是暴力破解。空白和標點沒有變，也洩漏了字的長度。';
    }
    var A = L.slider(root, '往後轉幾格', 0, 25, 1, 3, String, upd);
    out = L.out(root); upd();
  });

  // ---- 第 3 章：頻率分析 ----
  L.def('freq', function (root) {
    L.title(root, '字母換了名字，高矮沒有變');
    var TXT = 'THE SECRET MEETING OF THE SCIENCE CLUB WILL BE HELD AFTER SCHOOL ON FRIDAY IN THE OLD LIBRARY ROOM PLEASE BRING YOUR NOTEBOOK AND TELL NO ONE ABOUT THE PLAN WE WILL TALK ABOUT THE NEXT TRIP TO THE LAKE', EN = [8.2, 1.5, 2.8, 4.3, 12.7, 2.2, 2.0, 6.1, 7.0, 0.15, 0.8, 4.0, 2.4, 6.7, 7.5, 1.9, 0.1, 6.0, 6.3, 9.1, 2.8, 1.0, 2.4, 0.15, 2.0, 0.07],
      KEY = 'QWERTYUIOPASDFGHJKLZXCVBNM', fig = root.appendChild(L.svg(480, 230)), out, mode = 1;
    function enc(t) { return mode === 0 ? t : mode === 1 ? shift(t, 4) : t.replace(/[A-Z]/g, function (c) { return KEY.charAt(c.charCodeAt(0) - 65); }); }
    function upd() {
      clear(fig);
      var c = enc(TXT), cnt = [], n = 0, top = 0;
      for (var i = 0; i < 26; i++) cnt[i] = 0;
      c.replace(/[A-Z]/g, function (ch) { cnt[ch.charCodeAt(0) - 65]++; n++; });
      for (i = 0; i < 26; i++) { if (cnt[i] > cnt[top]) top = i;
        L.add(fig, [s('rect', { x: 4 + i * 18.2, y: 96 - EN[i] * 6.4, width: 15, height: EN[i] * 6.4, fill: GRN, opacity: .7 }), L.txt(11.5 + i * 18.2, 110, String.fromCharCode(65 + i), 'middle', 'sm'),
          s('rect', { x: 4 + i * 18.2, y: 206 - cnt[i] / n * 640, width: 15, height: cnt[i] / n * 640, fill: RED, opacity: .7 }), L.txt(11.5 + i * 18.2, 220, String.fromCharCode(65 + i), 'middle', 'sm')]); }
      L.add(fig, [L.txt(476, 14, '一般英文', 'end', 'sm t3 b'), L.txt(476, 130, '這段密文', 'end', 'sm t2 b')]);
      out.innerHTML = '<span style="font-family:ui-monospace,monospace;font-size:.85em;word-break:break-all">' + c.slice(0, 70) + '…</span><br>密文裡最常出現的是 <b>' + String.fromCharCode(65 + top) + '</b>（' + (cnt[top] / n * 100).toFixed(0) + '%）。英文最常出現的是 E（約 13%），所以它很可能就是 E。' +
        (mode === 0 ? '沒加密的時候，兩張圖的形狀幾乎一樣。' : mode === 1 ? '凱薩密碼：整張圖只是往右平移了 4 格，一眼就看得出位移。' : '替換密碼：長條被洗牌了，但最高的還是那幾根。把高的對高的、矮的對矮的，就能一個一個猜出來。') + '金鑰有多少種並不重要；只要每個字母永遠換成同一個字母，「誰常出現」這個指紋就藏不住。';
    }
    L.pick(root, ['沒加密', '凱薩（位移 4）', '替換密碼'], 1, function (i) { mode = i; upd(); });
    out = L.out(root); upd();
  });

  // ---- 第 5 章：XOR ----
  L.def('xor', function (root) {
    L.title(root, '點一點位元：同一把鑰匙 XOR 兩次會變回來');
    var P = [0, 1, 0, 0, 0, 0, 0, 1], K = [0, 0, 1, 0, 1, 0, 1, 0], fig = root.appendChild(L.svg(480, 190)), out;
    function val(b) { return parseInt(b.join(''), 2); }
    function ch(v) { return v >= 33 && v <= 126 ? '「' + String.fromCharCode(v) + '」' : '（不是可見字元）'; }
    function upd() {
      clear(fig);
      var C = P.map(function (b, i) { return b ^ K[i]; }), D = C.map(function (b, i) { return b ^ K[i]; });
      [['明文', P, GRN, 1], ['金鑰', K, PUR, 2], ['密文 ＝ 明文 ⊕ 金鑰', C, RED, false], ['密文 ⊕ 金鑰', D, GRN, false]].forEach(function (r, j) {
        fig.appendChild(L.txt(4, 28 + j * 46, r[0], 'start', 'sm b'));
        r[1].forEach(function (b, i) { var g = s('g', { style: r[3] ? 'cursor:pointer' : '' }); L.add(g, [s('rect', { x: 170 + i * 37, y: 6 + j * 46, width: 33, height: 33, rx: 5, fill: r[2], opacity: b ? .9 : .2, 'class': r[3] ? 'hole' : '' }), L.txt(186.5 + i * 37, 29 + j * 46, String(b), 'middle', 'b')]); if (r[3]) g.addEventListener('click', function () { (r[3] === 1 ? P : K)[i] ^= 1; upd(); }); fig.appendChild(g); });
      });
      out.innerHTML = '明文 ' + P.join('') + '（' + val(P) + ch(val(P)) + '）⊕ 金鑰 ' + K.join('') + ' ＝ 密文 <b>' + C.join('') + '</b>（' + val(C) + ch(val(C)) + '）。再 ⊕ 一次同一把金鑰，就變回 ' + D.join('') + '。點上面兩排的方塊可以改位元。XOR 的規則只有一條：<b>兩個一樣得 0，不一樣得 1</b>。金鑰是 1 的那一位，明文被翻面；是 0 的那一位，原封不動。只看密文，每一位都可能是 0 也可能是 1，所以金鑰夠亂、又只用一次的話，密文什麼都不洩漏。';
    }
    L.button(root, '換一把隨機金鑰', function () { K = K.map(function () { return Math.random() < 0.5 ? 1 : 0; }); upd(); });
    L.button(root, '明文換下一個字母', function () { var v = (parseInt(P.join(''), 2) - 65 + 1) % 26 + 65; P = ('00000000' + v.toString(2)).slice(-8).split('').map(Number); upd(); });
    out = L.out(root); upd();
  });

  // ---- 第 7 章：生日問題 ----
  L.def('birthday', function (root) {
    L.title(root, '幾個人裡面，會有兩個人同一天生日？');
    var c = L.chart(480, 240, { xr: [0, 80], yr: [0, 1], xt: [0, 10, 23, 40, 60, 80].map(function (v) { return [v, String(v)]; }), yt: [[0, '0%'], [0.5, '50%'], [1, '100%']], xl: '人數', yl: '至少有一對同一天的機率' }), out;
    root.appendChild(c.el);
    function p(n) { var q = 1; for (var i = 0; i < n; i++) q *= (365 - i) / 365; return 1 - q; }
    function upd() {
      c.clear();
      var n = A.get(), pts = []; for (var i = 0; i <= 80; i++) pts.push([i, p(i)]);
      c.line([[0, 0.5], [80, 0.5]], 'g dash'); c.line(pts, 'c1'); c.dot(n, p(n), 'd2');
      out.innerHTML = '<b>' + n + '</b> 個人，可以配成 ' + n * (n - 1) / 2 + ' 對，至少有一對同一天生日的機率是 <b>' + (p(n) * 100).toFixed(1) + '%</b>。' + (n < 23 ? '還不到一半。' : n === 23 ? '<span class="ok">剛好超過一半。</span>只要 23 個人！' : n < 57 ? '超過一半了。' : '<span class="ok">超過 99%。</span>') +
        '直覺會覺得要 183 人（365 的一半），那是「有人跟<b>我</b>同一天」的問題。這裡問的是「<b>任何兩個人</b>」，配對的數量是人數平方在長，所以快很多。雜湊也一樣：輸出有 N 種可能，大約試 √N 次就會撞到一對碰撞。所以 128 位元的雜湊只有 64 位元的抗碰撞強度。';
    }
    var A = L.slider(root, '人數', 2, 80, 1, 23, function (v) { return v + ' 人'; }, upd);
    out = L.out(root); upd();
  });

  // ---- 第 11 章：Diffie–Hellman ----
  L.def('dh', function (root) {
    L.title(root, '兩個人各選一個祕密，算出同一把金鑰');
    var out;
    function pw(b, e, m) { var r = 1; for (var i = 0; i < e; i++) r = r * b % m; return r; }
    function upd() {
      var p = 23, g = 5, a = A.get(), b = B.get(), ga = pw(g, a, p), gb = pw(g, b, p), sa = pw(gb, a, p), sb = pw(ga, b, p);
      out.innerHTML = '公開：p ＝ 23，g ＝ 5。<br>Alice 的祕密 a ＝ <b>' + a + '</b> → 她公開 A ＝ 5<sup>' + a + '</sup> mod 23 ＝ <b>' + ga + '</b><br>Bob 的祕密 b ＝ <b>' + b + '</b> → 他公開 B ＝ 5<sup>' + b + '</sup> mod 23 ＝ <b>' + gb + '</b><br>Alice 算 B<sup>a</sup> ＝ ' + gb + '<sup>' + a + '</sup> mod 23 ＝ <b style="color:' + GRN + '">' + sa + '</b>；Bob 算 A<sup>b</sup> ＝ ' + ga + '<sup>' + b + '</sup> mod 23 ＝ <b style="color:' + GRN + '">' + sb + '</b>。<br>' +
        '<span class="ok">兩邊永遠一樣</span>，因為都等於 5 的 (a × b) 次方。線路上出現過的只有 23、5、' + ga + '、' + gb + '；偷聽的人要從 ' + ga + ' 反推 a，得一個一個試（離散對數）。這裡的 p 只有 23，試 22 次就破了；真正用的 p 有六百多位數，試到宇宙結束也試不完。' + (ga === 1 || gb === 1 ? '<span class="warn">注意：公開的值是 1，表示這個祕密選得很差（22 的倍數），共享的金鑰也會是 1。</span>' : '');
    }
    var A = L.slider(root, 'Alice 的祕密 a', 1, 22, 1, 6, String, upd), B = L.slider(root, 'Bob 的祕密 b', 1, 22, 1, 15, String, upd);
    out = L.out(root); upd();
  });
})();
