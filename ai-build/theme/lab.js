// 《AI 實作》的互動元件。底層在 theme/lab-core.js。
(function () {
  var L = Lab, h = L.h, s = L.s;
  var RED = '#e5534b', GRN = '#3fa55b', BLU = '#2f81f7', YEL = '#e5a50a', PUR = '#8e6fd8';
  function clear(e) { while (e.firstChild) e.removeChild(e.firstChild); }

  // ---- 第 5 章：代理迴圈一步一步 ----
  L.def('agentloop', function (root) {
    L.title(root, '跟著迴圈走：對話是怎麼一圈一圈變長的');
    var S = [['user', '台北和高雄現在哪邊比較熱？', '使用者的問題是對話的第一則訊息。把它送給模型。'],
      ['assistant', 'tool_use: get_weather(city="台北")', '模型不知道現在的天氣，它沒有回答，而是「說」想用工具。stop_reason 是 tool_use，所以迴圈繼續。注意：模型只是說，真正去查的是你的程式。'],
      ['user', 'tool_result: "多雲 27°C"', '你的程式執行 get_weather，把結果包成 tool_result 接在對話後面，再把<b>整段對話</b>送回去。'],
      ['assistant', 'tool_use: get_weather(city="高雄")', '模型看到台北的結果，發現還缺高雄，又要了一次工具。這一步是它自己決定的，程式裡沒有寫「先查台北再查高雄」。'],
      ['user', 'tool_result: "晴 31°C"', '程式再執行一次，結果接回對話。'],
      ['assistant', '高雄比較熱：高雄 31°C、台北 27°C，差 4 度。', '資料夠了，模型直接回答。stop_reason 是 end_turn，迴圈結束，把這段文字回給使用者。']], k = 0, box = root.appendChild(h('div', { style: 'margin:8px 0' })), out;
    function upd() {
      clear(box);
      S.slice(0, k + 1).forEach(function (m, i) { box.appendChild(h('div', { style: 'margin:4px 0;padding:6px 10px;border-radius:8px;font-size:.9em;' + (m[0] === 'user' ? 'background:rgba(229,165,10,.18);margin-right:12%' : 'background:rgba(47,129,247,.18);margin-left:12%') + (i === k ? ';outline:2px solid currentColor' : ''), html: '<b>' + (m[0] === 'user' ? (m[1].indexOf('tool_result') === 0 ? '你的程式' : '使用者') : '模型') + '</b>　' + m[1] })); });
      out.innerHTML = '第 ' + (k + 1) + ' 則訊息：' + S[k][2] + '<br>現在對話一共 <b>' + (k + 1) + '</b> 則。每一圈都要把前面全部再送一次，所以圈數越多，花的 token 越多；真正的代理一定要設「最多幾圈」當保險。';
    }
    L.button(root, '下一步', function () { k = (k + 1) % S.length; upd(); }); L.button(root, '從頭來', function () { k = 0; upd(); });
    out = L.out(root); upd();
  });

  // ---- 第 7 章：餘弦相似度 ----
  L.def('cosine', function (root) {
    L.title(root, '兩支箭的夾角，就是它們像不像');
    var fig = root.appendChild(L.svg(480, 230)), out;
    function upd() {
      clear(fig);
      var a = A.get() * Math.PI / 180, la = 1, lb = B.get(), ox = 240, oy = 190, u = 150, ax = ox + u * la * Math.cos(0.35), ay = oy - u * la * Math.sin(0.35), bx = ox + u * lb * Math.cos(0.35 + a), by = oy - u * lb * Math.sin(0.35 + a), cos = Math.cos(a);
      L.add(fig, [L.wire([[20, oy], [460, oy]], 'g'), L.wire([[ox, 10], [ox, 220]], 'g'), L.wire([[ox, oy], [ax, ay]], 'c1'), L.wire([[ox, oy], [bx, by]], 'c2'), s('circle', { cx: ax, cy: ay, r: 6, fill: BLU }), s('circle', { cx: bx, cy: by, r: 6, fill: RED }), L.txt(ax + 10, ay + 4, 'a', 'start', 'b'), L.txt(bx + 10, by + 4, 'b', 'start', 'b')]);
      out.innerHTML = '夾角 <b>' + A.get() + '°</b>，b 的長度是 a 的 ' + lb.toFixed(1) + ' 倍 → 餘弦相似度 ＝ <b>' + cos.toFixed(2) + '</b>。' + (cos > 0.95 ? '<span class="ok">幾乎同方向：意思很接近。</span>' : cos > 0.5 ? '方向相近：有關係。' : cos > 0.2 ? '有一點關係，但不強。' : cos > -0.2 ? '接近垂直：沒什麼關係。' : '方向相反。') + '拉第二個滑桿把 b 變長變短，分數<b>完全不變</b>：餘弦相似度只看方向，不看長度。所以一篇長文和一句短句只要講的是同一件事，分數還是高。真正的嵌入有幾百到幾千維，畫不出來，但算法一模一樣：內積除以兩個長度。';
    }
    var A = L.slider(root, '夾角', 0, 180, 5, 30, function (v) { return v + '°'; }, upd), B = L.slider(root, 'b 的長度', 0.3, 1.4, 0.1, 0.8, function (v) { return v.toFixed(1) + ' 倍'; }, upd);
    out = L.out(root); upd();
  });

  // ---- 第 11 章：LoRA 省多少 ----
  L.def('lora', function (root) {
    L.title(root, '補丁有多小？');
    var DS = [256, 768, 1024, 4096], fig = root.appendChild(L.svg(480, 150)), out;
    function upd() {
      clear(fig);
      var d = DS[A.get()], r = R.get(), full = d * d, lo = 2 * d * r, side = 110;
      L.add(fig, [s('rect', { x: 30, y: 20, width: side, height: side, fill: '#999', opacity: .4, stroke: 'currentColor' }), L.txt(30 + side / 2, 20 + side / 2 + 5, 'W：' + d + ' × ' + d, 'middle', 'sm b'),
        s('rect', { x: 200, y: 20, width: Math.max(4, side * r / 64), height: side, fill: RED, opacity: .7 }), L.txt(200, 146, 'B：' + d + ' × ' + r, 'start', 'sm'), s('rect', { x: 330, y: 20, width: side, height: Math.max(4, side * r / 64), fill: RED, opacity: .7 }), L.txt(330, 146, 'A：' + r + ' × ' + d, 'start', 'sm'), L.txt(30, 146, '凍結', 'start', 'sm')]);
      out.innerHTML = '一個 ' + d + ' × ' + d + ' 的權重矩陣有 <b>' + full.toLocaleString() + '</b> 個數字。LoRA 的秩 r ＝ <b>' + r + '</b>，兩塊補丁加起來只有 2 × ' + d + ' × ' + r + ' ＝ <b>' + lo.toLocaleString() + '</b> 個，是原本的 <b>' + (lo / full * 100).toFixed(2) + '%</b>。' +
        (r <= 4 ? 'r 很小：補丁能表達的「改變」很有限，適合學一種語氣、一種格式。' : r >= 32 ? 'r 大：能學比較複雜的東西，但也比較慢、比較佔記憶體，資料少的時候容易背答案。' : '') + '訓練時只更新紅色的部分，灰色的 W 完全不動，所以記憶體需求小很多，存檔也只要存補丁；這就是為什麼筆電也能微調。（圖上的補丁寬度有放大，實際比例更懸殊。）';
    }
    var A = L.slider(root, '矩陣的邊長 d', 0, 3, 1, 1, function (v) { return String(DS[v]); }, upd), R = L.slider(root, '秩 r', 1, 64, 1, 8, String, upd);
    out = L.out(root); upd();
  });
})();
