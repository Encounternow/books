// 《程式設計的設計》的互動元件。底層在 theme/lab-core.js。
(function () {
  var L = Lab, h = L.h, s = L.s;
  var RED = '#e5534b', GRN = '#3fa55b', BLU = '#2f81f7', YEL = '#e5a50a';
  function clear(e) { while (e.firstChild) e.removeChild(e.firstChild); }

  // ---- 第 3 章：耦合 ----
  L.def('deps', function (root) {
    L.title(root, '模組變多，互相認識的線會多多少？');
    var fig = root.appendChild(L.svg(480, 220)), out, mode = 0;
    function upd() {
      clear(fig);
      var n = A.get(), P = [], lines = 0;
      for (var i = 0; i < n; i++) { var a = i / n * 2 * Math.PI - Math.PI / 2; P.push([240 + 150 * Math.cos(a), 110 + 84 * Math.sin(a)]); }
      if (mode === 0) { for (i = 0; i < n; i++) for (var j = i + 1; j < n; j++) { fig.appendChild(L.wire([P[i], P[j]], 'c2')); lines++; } }
      else { P.forEach(function (p) { fig.appendChild(L.wire([p, [240, 110]], 'c3')); lines++; }); fig.appendChild(s('rect', { x: 208, y: 96, width: 64, height: 28, rx: 6, fill: YEL })); fig.appendChild(L.txt(240, 115, '介面', 'middle', 'sm b')); }
      P.forEach(function (p) { fig.appendChild(s('circle', { cx: p[0], cy: p[1], r: 11, fill: BLU })); });
      out.innerHTML = '<b>' + n + '</b> 個模組，' + (mode === 0 ? '每個都直接認識其他每一個：一共 <b>' + lines + '</b> 條線（n × (n − 1) ÷ 2）。' + (n >= 8 ? '<span class="warn">改其中一個，最多有 ' + (n - 1) + ' 個地方可能跟著壞。</span>' : '') + '模組數變 2 倍，線變成大約 4 倍。' : '每個只認識中間那個小小的介面：一共 <b>' + lines + '</b> 條線。<span class="ok">模組再多，線也只是一樣多。</span>改某個模組的內部，只要介面沒變，別人都不用動。') +
        '「耦合」就是這些線。設計在做的事，大部分是想辦法讓線變少、變細。';
    }
    var A = L.slider(root, '幾個模組', 2, 14, 1, 6, function (v) { return v + ' 個'; }, upd);
    L.pick(root, ['每個都互相認識', '只透過一個介面'], 0, function (i) { mode = i; upd(); });
    out = L.out(root); upd();
  });

  // ---- 第 16 章：TDD 一步一步 ----
  L.def('tdd', function (root) {
    L.title(root, '跟著走三圈紅、綠、重構');
    var S = [['紅', RED, 'def test_no_discount():\n    assert price(100, coupons=0) == 100', '（還沒有 price 這個函式）', '測試失敗：NameError。先寫測試，逼自己想清楚「我要它做什麼」。'],
      ['綠', GRN, 'def test_no_discount(): ...', 'def price(base, coupons):\n    return 100', '測試通過。直接回傳 100 看起來很蠢，但它是「剛好夠」的程式：下一個測試會逼它變聰明。'],
      ['紅', RED, 'def test_one_coupon():\n    assert price(100, coupons=1) == 90', 'def price(base, coupons):\n    return 100', '新測試失敗：拿到 100，應該是 90。失敗的訊息正好告訴你下一步要做什麼。'],
      ['綠', GRN, '（兩個測試）', 'def price(base, coupons):\n    if coupons == 1:\n        return 90\n    return base', '兩個測試都通過。程式很醜，沒關係，先求通過。'],
      ['重構', BLU, '（兩個測試，都還是綠的）', 'def price(base, coupons):\n    return base - 10 * coupons', '整理：把特例換成一條算式。重跑測試，還是全綠，所以確定行為沒變。這一步是測試給你的保護。'],
      ['紅', RED, 'def test_never_negative():\n    assert price(15, coupons=2) == 0', 'def price(base, coupons):\n    return base - 10 * coupons', '新測試失敗：拿到 −5。邊界情況被測試抓到了。接下來再寫剛好夠的程式讓它變綠……每一圈都很短。']], k = 0, badge = root.appendChild(h('p', { style: 'font-weight:700;font-size:1.2em;margin:8px 0' })), pre = root.appendChild(h('pre', { style: 'white-space:pre-wrap;font-size:.85em;margin:6px 0' })), out;
    function upd() { badge.innerHTML = '第 ' + (k + 1) + ' 步　<span style="color:' + S[k][1] + '">● ' + S[k][0] + '</span>'; pre.textContent = '# 測試\n' + S[k][2] + '\n\n# 程式\n' + S[k][3]; out.innerHTML = S[k][4] + (k === S.length - 1 ? '<br>按「下一步」會回到開頭。' : ''); }
    L.button(root, '下一步', function () { k = (k + 1) % S.length; upd(); }); L.button(root, '上一步', function () { k = (k + S.length - 1) % S.length; upd(); });
    out = L.out(root); upd();
  });

  // ---- 第 18 章：越早發現越便宜 ----
  L.def('pipeline', function (root) {
    L.title(root, '同一個錯，在哪一關被抓到？');
    var ST = [['格式與靜態檢查', '幾秒', 1, '用了沒定義的變數、打錯字'], ['型別檢查', '幾十秒', 1, '把字串傳給要數字的函式'], ['單元測試', '一兩分鐘', 2, '折扣算錯、邊界條件漏掉'], ['整合測試', '幾分鐘', 5, '和資料庫或別的服務接不起來'], ['端對端測試', '十幾分鐘', 15, '整個下單流程走不通'], ['上線之後，使用者發現', '幾小時到幾天', 200, '以上任何一種，沒被前面攔下來']], k = 0, fig = root.appendChild(L.svg(480, 200)), out;
    function upd() {
      clear(fig);
      ST.forEach(function (q, i) { var w = Math.max(6, Math.log(q[2] + 1) / Math.log(201) * 300); L.add(fig, [L.txt(150, 22 + i * 31, q[0], 'end', 'sm' + (i === k ? ' b' : '')), s('rect', { x: 158, y: 8 + i * 31, width: w, height: 20, rx: 4, fill: i === 5 ? RED : i <= k ? YEL : GRN, opacity: i === k ? 1 : .45 })]); });
      out.innerHTML = '在「<b>' + ST[k][0] + '</b>」被抓到：大約 <b>' + ST[k][1] + '</b>後知道。這一關擅長抓的是：' + ST[k][3] + '。修它的代價大約是第一關的 <b>' + ST[k][2] + ' 倍</b>（長條是示意）。' + (k === 5 ? '<span class="warn">最貴的一種：</span>要查紀錄、重現問題、緊急修、重新部署，還可能要處理已經錯掉的資料和跟使用者道歉。' : k <= 1 ? '<span class="ok">最便宜：</span>你還記得剛剛寫了什麼，改一行就好。' : '還在自己手上，沒有人受影響。') +
        '所以管線要「由快到慢」排：便宜的檢查先跑，能擋掉的先擋掉；越後面的關卡越慢越貴，放的測試就越少。';
    }
    L.pick(root, ST.map(function (q) { return q[0]; }), 0, function (i) { k = i; upd(); });
    out = L.out(root); upd();
  });
})();
