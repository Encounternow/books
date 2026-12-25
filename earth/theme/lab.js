// 《腳下與頭上》的互動元件。底層在 theme/lab-core.js。
(function () {
  var L = Lab, h = L.h, s = L.s;
  function clear(e) { while (e.firstChild) e.removeChild(e.firstChild); }
  function f1(v) { var t = Math.abs(v) >= 100 ? String(Math.round(v)) : v.toFixed(1); return t.indexOf('.') >= 0 ? t.replace(/\.?0+$/, '') : t; }
  function num(v) { return String(Math.round(v)).replace(/\B(?=(\d{3})+(?!\d))/g, ','); }
  function big(v) { return v >= 1e8 ? f1(v / 1e8) + ' 億' : v >= 1e4 ? f1(v / 1e4) + ' 萬' : num(v); }
  function choose(root, labels, cb) {
    var box = root.appendChild(h('div', { 'class': 'lab-btns' })), bs = [];
    labels.forEach(function (t, i) {
      var b = h('button', { type: 'button', text: t, 'aria-pressed': 'false' });
      b.addEventListener('click', function () { bs.forEach(function (x, j) { x.setAttribute('aria-pressed', j === i ? 'true' : 'false'); }); cb(i); });
      bs.push(b); box.appendChild(b);
    });
    return { reset: function () { bs.forEach(function (x) { x.setAttribute('aria-pressed', 'false'); }); }, el: box };
  }
  function card(root) { return root.appendChild(h('div', { style: 'background:#fff;color:#1f2328;border:1px solid #d0d7de;border-radius:10px;padding:12px 14px;margin:8px 0;line-height:1.7' })); }
  function quiz(root, Q, OPT, head, foot) {
    var qi = 0, score = 0, done = 0, box = card(root), ch, out;
    function show() { box.innerHTML = '<b>第 ' + (qi + 1) + ' 題／共 ' + Q.length + ' 題</b><br>' + Q[qi][0]; ch.reset(); out.innerHTML = head; done = 0; }
    ch = choose(root, OPT, function (i) {
      var ok = i === Q[qi][1]; if (!done && ok) score++; done = 1;
      out.innerHTML = (ok ? '<span class="ok">對。</span>' : '<span class="warn">參考答案是「' + OPT[Q[qi][1]] + '」。</span>') + Q[qi][2] + '<br>目前答對 <b>' + score + '</b> 題。' + (foot ? '<br><span class="lab-note">' + foot + '</span>' : '');
    });
    L.button(root, '下一題', function () { qi = (qi + 1) % Q.length; if (qi === 0) score = 0; show(); });
    out = L.out(root); show();
  }
  function bar(root) { return root.appendChild(h('div', { style: 'display:flex;height:34px;border:1.5px solid #1f2328;border-radius:6px;overflow:hidden;margin:8px 0;font-weight:700;font-size:12px;color:#1f2328' })); }
  function seg(fig, w, col, t) { if (w > 0) fig.appendChild(h('div', { style: 'flex:' + w + ';background:' + col + ';display:flex;align-items:center;justify-content:center;overflow:hidden;white-space:nowrap', text: t || '' })); }

  // ---- 第 1 章：量影子算地球 ----
  L.def('erat', function (root) {
    L.title(root, '兩地的影子差幾度、相距多遠，就能算出地球一圈');
    var out;
    function upd() {
      var a = A.get(), d = B.get(), c = 360 / a * d, err = (c - 40008) / 40008 * 100;
      out.innerHTML = '兩地的陽光角度差 <b>' + f1(a) + '°</b>，是一整圈 360° 的 <b>' + f1(360 / a) + ' 分之一</b>。<br>兩地相距 <b>' + num(d) + '</b> 公里，所以一整圈是 ' + f1(360 / a) + ' × ' + num(d) + ' ＝ <b>' + num(c) + ' 公里</b>。<br>' +
        (Math.abs(err) < 3 ? '<span class="ok">和現在量到的 40,008 公里（經過南北極的一圈）只差 ' + f1(Math.abs(err)) + '%。</span>' : '現在量到的是 40,008 公里。你的結果' + (err > 0 ? '多' : '少') + '了 <b>' + f1(Math.abs(err)) + '%</b>。') +
        '<br>試試看：角度量錯 <b>1 度</b>，結果會差多少？——角度越小，量錯一點點影響越大。所以兩地要離得夠遠，角度才夠大、才量得準。<br><span class="lab-note">埃拉托斯特尼的數字是 7.2° 和大約 800 公里。台灣的例子：台北和恆春的緯度大約差 3°，南北相距約 335 公里。把這兩個數字放進去看看。</span>';
    }
    var A = L.slider(root, '兩地陽光的角度差', 1, 20, 0.1, 7.2, function (v) { return f1(v) + '°'; }, upd), B = L.slider(root, '兩地南北的距離', 100, 2000, 5, 800, function (v) { return num(v) + ' 公里'; }, upd);
    out = L.out(root); upd();
  });

  // ---- 第 2 章：往地心走 ----
  L.def('layers', function (root) {
    L.title(root, '往地心走：現在到哪一層了？');
    var fig = bar(root), out;
    function temp(d) { var P = [[0, 15], [35, 600], [2900, 3500], [5150, 5000], [6371, 5500]], i; for (i = 1; i < P.length; i++) if (d <= P[i][0]) return P[i - 1][1] + (P[i][1] - P[i - 1][1]) * (d - P[i - 1][0]) / (P[i][0] - P[i - 1][0]); return 5500; }
    function upd() {
      var d = A.get(), k = d <= 35 ? 0 : d <= 2900 ? 1 : d <= 5150 ? 2 : 3, t = temp(d);
      clear(fig); seg(fig, 3, k === 0 ? '#bf8700' : '#d9c7a3', ''); seg(fig, 2865 / 60, k === 1 ? '#fb8f44' : '#f3d2b3', '地函'); seg(fig, 2250 / 60, k === 2 ? '#f2cc60' : '#faecc0', '外核'); seg(fig, 1221 / 60, k === 3 ? '#f2cc60' : '#fff8d6', '內核');
      out.innerHTML = '深度 <b>' + num(d) + '</b> 公里：你在<b>' + ['地殼', '地函', '外核', '內核'][k] + '</b>。' +
        ['固體的岩石。我們看得到、鑽得到的全部都在這一層。（大陸的地殼平均約 35 公里厚，海底的只有 7 公里左右。）', '固體的岩石，但是又熱又受到很大的壓力，會像很硬的黏土一樣，用一年幾公分的速度慢慢流動。地球體積的八成多是地函。', '<b>液體</b>的鐵和鎳。S 波到這裡就過不去了。這一層流動的金屬產生了地球的磁場。', '<b>固體</b>的鐵和鎳。這裡比外核還熱，卻是固體——因為壓力實在太大，把它壓得熔化不了。'][k] +
        '<br>這裡的溫度大約 <b>' + (t < 100 ? Math.round(t) : num(Math.round(t / 100) * 100)) + '</b> 度（深處的溫度是推估的，誤差不小）。<br>' +
        (d <= 12 ? '人類鑽過最深的洞大約 12 公里，花了將近二十年，還在地殼裡。' : '這個深度沒有人、也沒有機器到過。我們知道的一切都是從地震波、火山噴出來的東西、隕石和實驗室裡的高壓實驗推理出來的。') +
        '<br><span class="lab-note">上面的長條依厚度比例畫；最左邊那一小條就是地殼。如果有一條直達地心的路，用時速 100 公里開車，要開 ' + f1(6371 / 100 / 24) + ' 天。</span>';
    }
    var A = L.slider(root, '深度', 0, 6371, 1, 20, function (v) { return num(v) + ' 公里'; }, upd);
    out = L.out(root); upd();
  });

  // ---- 第 3 章：這是哪一類岩石 ----
  L.def('rocks', function (root) {
    L.title(root, '這塊石頭是火成岩、沉積岩，還是變質岩？');
    quiz(root, [
      ['黑色、很硬、顆粒細到看不見，有些有小氣孔；在澎湖排成一根一根六角形的柱子。', 0, '這是<b>玄武岩</b>：岩漿流出地表後很快冷卻，結晶來不及長大，所以顆粒很細；氣孔是氣體跑掉留下的。'],
      ['黃褐色，摸起來像砂紙，看得到一層一層的紋路；野柳的女王頭就是這種石頭。', 1, '這是<b>砂岩</b>：沙粒一層一層堆在水底，被壓實、黏在一起。層理是沉積岩最明顯的特徵。'],
      ['白色到灰色，有彎彎曲曲的花紋，看得到亮晶晶的結晶；太魯閣峽谷的岩壁。', 2, '這是<b>大理岩</b>：石灰岩被埋到深處，受到高溫高壓，裡面的礦物重新結晶。'],
      ['顏色斑駁，看得到白的、灰的、黑的顆粒互相緊緊嵌在一起，沒有分層；馬祖的海岸常見。', 0, '這是<b>花岡岩</b>：岩漿在地下深處慢慢冷卻，結晶有時間長大，所以顆粒粗、看得見。'],
      ['灰白色，裡面看得到珊瑚和貝殼的碎片，滴上醋會冒泡；墾丁的海邊。', 1, '這是<b>石灰岩</b>：由珊瑚、貝殼這些生物的遺骸堆積而成。有化石幾乎就是沉積岩。'],
      ['深灰色，可以沿著平行的面劈成一片一片薄板；有些原住民族用它蓋石板屋。', 2, '這是<b>板岩</b>：泥質的頁岩受到擠壓，礦物轉成同一個方向排列，所以能劈成薄板。'],
      ['灰色到深灰色，很細、很軟，會一片一片剝落，泡水容易變成泥。', 1, '這是<b>頁岩</b>（泥岩）：最細的泥在安靜的水底沉積下來。台灣西南部的「惡地」就是這類岩石。'],
      ['灰色的底，裡面散著一顆一顆比較大的白色、黑色結晶；陽明山一帶的石頭。', 0, '這是<b>安山岩</b>：火山噴出來的岩漿凝固而成。大顆的結晶是在地下先長好的，細的底是噴出後急速冷卻的。']
    ], ['火成岩', '沉積岩', '變質岩'], '線索：有沒有分層或化石？結晶的顆粒是粗是細？有沒有被擠壓過的樣子？', '分層、有化石 → 沉積岩；結晶互相嵌合、沒有分層 → 火成岩；有彎曲的紋路、會劈成片、重新結晶 → 變質岩。');
  });

  // ---- 第 4 章：一年幾公分 ----
  L.def('plates', function (root) {
    L.title(root, '一年幾公分，走得了多遠？');
    var yi = 2, Y = [100, 1e4, 1e6, 1e7, 1e8], out;
    function upd() {
      var v = A.get(), y = Y[yi], cm = v * y, km = cm / 1e5;
      out.innerHTML = '每年 <b>' + f1(v) + '</b> 公分，經過 <b>' + big(y) + '</b> 年，一共移動 <b>' + (km < 1 ? f1(cm / 100) + ' 公尺' : num(km) + ' 公里') + '</b>。<br>' +
        (km < 0.5 ? '一個人的一生裡，只有幾公尺。難怪幾千年來沒有人覺得大地在動。' : km < 5 ? '一萬年大約是人類開始種田到現在。板塊走了不到一公里。' : km < 500 ? '一百萬年：對地球來說只是一眨眼，已經移動了' + (km > 60 ? '相當於台北到新竹以上的距離' : '幾十公里') + '。' : km < 5000 ? '一千萬年：' + num(km) + ' 公里，比台灣島的長度（約 394 公里）' + (km > 394 ? '還長' : '短一些') + '。台灣這座島，就是最近幾百萬年才被擠出海面的。' : '一億年：' + num(km) + ' 公里。大西洋最寬的地方大約五六千公里——它就是這樣一年幾公分「長」出來的。') +
        '<br><span class="lab-note">你的指甲一年大約長 4 公分，和板塊移動的速度差不多。菲律賓海板塊推向台灣的速度大約每年 8 公分，是全世界比較快的。</span>';
    }
    var A = L.slider(root, '板塊移動的速度', 1, 15, 0.5, 8, function (v) { return '每年 ' + f1(v) + ' 公分'; }, upd);
    L.pick(root, ['100 年', '1 萬年', '100 萬年', '1,000 萬年', '1 億年'], 2, function (i) { yi = i; upd(); });
    out = L.out(root); upd();
  });

  // ---- 第 5 章：P 波、S 波和規模 ----
  L.def('quake', function (root) {
    L.title(root, '離震央多遠？規模多大？');
    var out;
    function upd() {
      var d = A.get(), m = B.get(), tp = d / 6, ts = d / 3.5, warn = ts - 10, e = Math.pow(10, 1.5 * (m - 5));
      out.innerHTML = '離震央 <b>' + d + '</b> 公里：P 波大約 <b>' + f1(tp) + '</b> 秒後到，S 波大約 <b>' + f1(ts) + '</b> 秒後到，兩者相差 <b>' + f1(ts - tp) + '</b> 秒。<br>' +
        '如果預警系統在地震發生後 10 秒發出警報，' + (warn <= 1 ? '<span class="warn">你收到警報時，強烈的搖晃已經到了。</span>離震央太近的地方來不及預警，叫做「預警盲區」。所以不能只靠警報：<b>一感覺到搖晃就立刻趴下、掩護、穩住。</b>' : '你在主要的搖晃到達之前大約有 <span class="ok">' + f1(warn) + ' 秒</span>。' + (warn < 10 ? '很短，但足夠你躲到桌子底下。' : '足夠你躲好、關火、讓電梯停在最近的樓層、讓高鐵減速。')) +
        '<br>規模 <b>' + m.toFixed(1) + '</b>：放出的能量大約是規模 5.0 的 <b>' + (e >= 10 ? num(e) : f1(e)) + '</b> 倍。' + (m >= 7 ? '規模 7 以上是大地震，全世界平均一年十幾次。' : m >= 6 ? '規模 6 以上，如果震源淺又靠近有人住的地方，就可能造成災害。' : '規模 4 到 5 的地震，台灣一年有很多次，多數只是有感。') +
        '<br><span class="lab-note">波速用的是地殼裡大約的數字（P 波每秒 6 公里、S 波每秒 3.5 公里）；實際的預警時間依地震的位置、深度和系統而不同。規模每加 1，能量大約 32 倍；加 2 是 1,000 倍。</span>';
    }
    var A = L.slider(root, '離震央的距離', 10, 300, 5, 100, function (v) { return v + ' 公里'; }, upd), B = L.slider(root, '地震的規模', 4, 8, 0.1, 6, function (v) { return v.toFixed(1); }, upd);
    out = L.out(root); upd();
  });

  // ---- 第 6 章：岩漿的黏度和氣體 ----
  L.def('volcano', function (root) {
    L.title(root, '岩漿有多黏、有多少氣體，決定火山怎麼噴');
    var W = 480, H = 170, svg = root.appendChild(L.svg(W, H)), out;
    function upd() {
      var v = A.get(), g = B.get(), hh = 24 + v * 22, half = 220 - v * 34, ex = v * g;
      clear(svg);
      L.add(svg, [s('rect', { x: 0, y: 0, width: W, height: H, fill: '#eaf6ff' }), s('rect', { x: 0, y: 150, width: W, height: 20, fill: '#f3e2c0' }),
        s('path', { d: 'M ' + (240 - half) + ' 150 L 232 ' + (150 - hh) + ' L 248 ' + (150 - hh) + ' L ' + (240 + half) + ' 150 Z', fill: '#c8c2b8', stroke: '#1f2328', 'stroke-width': 1.6 })]);
      if (ex >= 12) L.add(svg, [s('ellipse', { cx: 240, cy: 150 - hh - 18 - ex, rx: 30 + ex * 2, ry: 10 + ex, fill: '#8b949e', stroke: '#57606a' })]);
      else L.add(svg, [s('path', { d: 'M 246 ' + (150 - hh) + ' L ' + (240 + half * 0.9) + ' 148 L ' + (240 + half * 0.7) + ' 148 Z', fill: '#d1242f' })]);
      out.innerHTML = '黏度 <b>' + v + '</b> 級、氣體 <b>' + g + '</b> 級。<br>' +
        (ex >= 16 ? '<span class="warn">猛烈的爆炸式噴發。</span>又黏又充滿氣體的岩漿：氣泡跑不出來，壓力越積越大，最後把岩漿炸成碎片和火山灰，噴到十幾公里高。' : ex >= 12 ? '<span class="warn">爆炸式噴發。</span>噴出火山灰、火山彈和碎屑，熔岩流不遠。' : ex >= 6 ? '時而噴濺、時而流出。會堆出碎屑和熔岩交錯的山。' : '<span class="ok">安靜的溢流式噴發。</span>岩漿很稀，氣體一路上都跑掉了，熔岩像河一樣流出來，可以流幾十公里遠。') +
        '<br>山的形狀：' + (v <= 2 ? '熔岩流得遠，堆成<b>又寬又扁</b>的山（盾狀火山，像夏威夷）。' : v >= 4 ? '熔岩流不遠，和碎屑一起堆在火山口附近，堆成<b>又高又陡</b>的山（錐狀火山，像富士山）。' : '介於兩者之間。') +
        '<br><span class="lab-note">岩漿裡的二氧化矽越多就越黏。這是簡化的模型；真實的火山還要看岩漿上升的速度、有沒有遇到水等等。安靜的噴發也很危險：熔岩、有毒氣體都要遠離。</span>';
    }
    var A = L.slider(root, '岩漿的黏度（1 像蜂蜜，5 像花生醬）', 1, 5, 1, 2, function (v) { return v + ' 級'; }, upd), B = L.slider(root, '岩漿裡的氣體', 1, 5, 1, 2, function (v) { return v + ' 級'; }, upd);
    out = L.out(root); upd();
  });

  // ---- 第 7 章：河水搬得動什麼 ----
  L.def('river', function (root) {
    L.title(root, '坡多陡、水多大，河水搬得動什麼？');
    var out;
    function upd() {
      var sl = A.get(), q = B.get(), v = 0.35 * Math.sqrt(sl) * Math.pow(q, 0.4), k = v < 0.5 ? 0 : v < 0.8 ? 1 : v < 1.2 ? 2 : v < 1.7 ? 3 : 4;
      out.innerHTML = '坡度 <b>' + sl + '</b> 級、水量 <b>' + q + '</b> 級 → 水流大約每秒 <b>' + f1(v) + '</b> 公尺。<br>搬得動的最大顆粒：<b>' + ['泥和細沙', '粗沙', '小石子', '鵝卵石', '拳頭大到更大的石頭'][k] + '</b>。<br>' +
        (k >= 3 ? '<span class="warn">侵蝕為主。</span>河水夾著石頭向下切、向兩邊撞，河谷越挖越深。' : k >= 1 ? '搬運為主。挖得動鬆的泥沙，帶著它們往下游走；搬不動的大石頭留在原地。' : '<span class="ok">堆積為主。</span>水流太慢，連沙都帶不動了，泥沙沉下來——平原和三角洲就是這樣堆出來的。') +
        '<br>把水量拉到最大看看：這就是颱風豪雨時的河。<b>水的速度變成 2 倍，能推動的石頭重量大約變成 64 倍</b>（2 的六次方）。所以平常搬不動的大石頭，一場洪水就能搬走；大部分的侵蝕，是在一年裡少數幾天完成的。<br><span class="lab-note">流速是用簡化的公式估的，只用來比較大小。豪雨時河水暴漲很快、力量很大，絕對不要靠近。</span>';
    }
    var A = L.slider(root, '河道的坡度', 1, 10, 1, 3, function (v) { return v + ' 級'; }, upd), B = L.slider(root, '水量', 1, 30, 1, 5, function (v) { return v + ' 級'; }, upd);
    out = L.out(root); upd();
  });

  // ---- 第 8 章：越高氣壓越低 ----
  L.def('pressure', function (root) {
    L.title(root, '往上爬：氣壓、氣溫和水的沸點');
    var fig = root.appendChild(h('div')), out;
    function P(hm) { return 1013.25 * Math.pow(1 - 2.25577e-5 * hm, 5.25588); }
    function upd() {
      var hm = A.get(), p = P(hm), ch = L.chart(480, 180, { xr: [0, 12], yr: [0, 1100], xt: [[0, '0'], [4, '4'], [8, '8'], [12, '12 公里']], yt: [[250, '250'], [500, '500'], [1000, '1000']], yl: '氣壓（百帕）' });
      ch.fn(function (x) { return P(x * 1000); }, 'c1', 60); ch.dot(hm / 1000, p); clear(fig); fig.appendChild(ch.el);
      out.innerHTML = '高度 <b>' + num(hm) + '</b> 公尺：氣壓大約 <b>' + Math.round(p) + '</b> 百帕，是海平面的 <b>' + Math.round(p / 1013.25 * 100) + '%</b>。<br>每吸一口氣，吸到的空氣（和氧氣）也只有海平面的 ' + Math.round(p / 1013.25 * 100) + '%。' + (hm >= 2500 ? '<span class="warn">這個高度有些人會頭痛、想吐、很喘——高山症。</span>要慢慢上升、讓身體適應。' : '') +
        '<br>水在這裡大約 <b>' + Math.round(100 - hm / 300) + '°C</b> 就沸騰了' + (hm >= 3000 ? '——煮麵煮不熟，所以高山上要用壓力鍋' : '') + '。<br>氣溫平均比海平面低大約 <b>' + f1(hm / 1000 * 6.5) + '</b> 度（每上升 1 公里降 6.5 度左右）。<br>' +
        (hm >= 5400 && hm <= 5700 ? '<b>大約 5.5 公里高的地方，氣壓剛好剩一半</b>：也就是說，整個大氣有一半的空氣在你腳下。' : '找找看：氣壓剩下一半的高度在哪裡？') +
        '<br><span class="lab-note">用的是「標準大氣」的公式，實際的氣壓每天隨天氣變化。玉山頂 3,952 公尺；聖母峰頂 8,849 公尺；客機在 10 到 12 公里。</span>';
    }
    var A = L.slider(root, '高度', 0, 12000, 50, 0, function (v) { return num(v) + ' 公尺'; }, upd);
    out = L.out(root); upd();
  });

  // ---- 第 9 章：露點和雲底 ----
  L.def('cloud', function (root) {
    L.title(root, '氣溫和溼度，決定雲會在多高的地方出現');
    var out;
    function es(T) { return 6.112 * Math.exp(17.62 * T / (243.12 + T)); }
    function upd() {
      var T = A.get(), rh = B.get(), e = es(T) * rh / 100, g = Math.log(e / 6.112), td = 243.12 * g / (17.62 - g), w = 216.7 * e / (T + 273.15), base = 125 * (T - td);
      out.innerHTML = '氣溫 <b>' + T + '°C</b>、相對溼度 <b>' + rh + '%</b>：每立方公尺的空氣裡大約有 <b>' + f1(w) + '</b> 公克的水氣（這個溫度最多裝得下 ' + f1(216.7 * es(T) / (T + 273.15)) + ' 公克）。<br><b>露點是 ' + f1(td) + '°C</b>：這團空氣只要冷到這個溫度，水氣就開始凝結。<br>' +
        (rh >= 97 ? '<span class="warn">已經幾乎飽和了：地面就會起霧。</span>霧就是貼在地面上的雲。' : '空氣上升時每 100 公尺大約降 1 度，所以它升到大約 <b>' + num(Math.round(base / 50) * 50) + '</b> 公尺高就會開始凝結——那就是<b>雲底</b>的高度。' + (base < 600 ? '雲很低，山上會在雲霧裡。' : base > 2500 ? '空氣很乾，雲底很高，或者根本長不出雲。' : '')) +
        '<br>試試看：氣溫不變，把溼度調高——雲底怎麼變？這就是為什麼悶溼的夏天午後，雲長得又低又快。<br><span class="lab-note">雲底高度 ≈ 125 ×（氣溫 − 露點）公尺，是估算積雲用的簡單公式。夏天冰飲料杯子外面的水珠也是同一件事：杯子比露點冷。</span>';
    }
    var A = L.slider(root, '地面的氣溫', 5, 36, 1, 30, function (v) { return v + '°C'; }, upd), B = L.slider(root, '相對溼度', 20, 100, 1, 70, function (v) { return v + '%'; }, upd);
    out = L.out(root); upd();
  });

  // ---- 第 10 章：颱風的強度和左右兩邊 ----
  L.def('typhoon', function (root) {
    L.title(root, '颱風有多強？你在它路徑的哪一邊？');
    var out;
    function upd() {
      var v = A.get(), c = B.get() / 3.6, bf = Math.min(17, Math.round(Math.pow(v / 0.836, 2 / 3))), k = v < 17.2 ? 0 : v < 32.7 ? 1 : v < 51 ? 2 : 3;
      out.innerHTML = '中心附近最大風速每秒 <b>' + v + '</b> 公尺（時速 ' + Math.round(v * 3.6) + ' 公里，約 ' + bf + ' 級風）：<b>' + ['熱帶性低氣壓（還不算颱風）', '輕度颱風', '中度颱風', '強烈颱風'][k] + '</b>。<br>' +
        '颱風以時速 <b>' + B.get() + '</b> 公里前進。北半球的颱風逆時針轉：在前進方向的<b>右邊</b>，旋轉的風和前進的方向相同，兩個加起來，大約每秒 <b>' + f1(v + c) + '</b> 公尺；在<b>左邊</b>方向相反，互相抵消一些，大約每秒 <b>' + f1(Math.max(0, v - c)) + '</b> 公尺。<br>左右差了每秒 <b>' + f1(2 * c) + '</b> 公尺。所以颱風路徑的右半邊常被叫做「危險半圓」。<br>' +
        '風的力量和風速的<b>平方</b>成正比：風速每秒 ' + v + ' 公尺的風，推在招牌上的力量是每秒 10 公尺時的 <b>' + f1(v * v / 100) + '</b> 倍。' +
        '<br><span class="lab-note">這是簡化的算法；實際的風還受地形影響很大——中央山脈會擋風，也會讓某些地方的風雨特別強。強度分級只看風；雨下多少要看雨量預報。</span>';
    }
    var A = L.slider(root, '中心附近最大風速', 10, 70, 1, 40, function (v) { return '每秒 ' + v + ' 公尺'; }, upd), B = L.slider(root, '颱風前進的速度', 5, 40, 1, 20, function (v) { return '時速 ' + v + ' 公里'; }, upd);
    out = L.out(root); upd();
  });

  // ---- 第 11 章：差一點點，後來差很多 ----
  L.def('chaos', function (root) {
    L.title(root, '起點只差一點點，能準幾步？');
    var fig = root.appendChild(h('div')), out;
    function upd() {
      var k = A.get(), d = Math.pow(10, -k), a = 0.62, b = a + d, pa = [], pb = [], i, split = -1;
      for (i = 0; i <= 50; i++) { pa.push([i, a]); pb.push([i, b]); if (split < 0 && Math.abs(a - b) > 0.1) split = i; a = 3.9 * a * (1 - a); b = 3.9 * b * (1 - b); }
      var ch = L.chart(480, 180, { xr: [0, 50], yr: [0, 1], xt: [[0, '0'], [10, '10'], [20, '20'], [30, '30'], [40, '40'], [50, '第 50 步']], yt: [[0.5, '0.5'], [1, '1']], yl: '算出來的數值' });
      ch.line(pa, 'c1'); ch.line(pb, 'c2'); clear(fig); fig.appendChild(ch.el);
      out.innerHTML = '兩次計算的起點只差 <b>' + (k <= 4 ? d.toFixed(k) : '0.' + new Array(k).join('0') + '1') + '</b>（小數點後第 ' + k + ' 位）。<br>' + (split < 0 ? '50 步之內兩條線都還沒有明顯分開。' : '大約到<b>第 ' + split + ' 步</b>，兩條線就明顯分開了，之後各走各的。') +
        '<br>把起點的誤差縮小 10 倍（往右拉一格）：只多準了幾步而已，不是多準 10 倍。<br><b>這就是天氣預報的處境</b>：大氣也是這種「差一點點、後來差很多」的系統。觀測永遠有一點誤差，所以預報越遠越不準；把觀測做得再精密，也只能把可靠的預報多延長幾天，沒辦法變成一個月。<br><span class="lab-note">這裡用的是一條很簡單的公式（下一個數 ＝ 3.9 × 這個數 ×（1 − 這個數）），不是真的天氣模式，但行為很像。現在的預報中心會故意用稍微不同的起點算幾十次（系集預報），看結果分得多開，來判斷這次預報有多可靠。</span>';
    }
    var A = L.slider(root, '起點相差多少', 2, 9, 1, 4, function (v) { return '小數點後第 ' + v + ' 位'; }, upd);
    out = L.out(root); upd();
  });

  // ---- 第 12 章：基林曲線 ----
  L.def('co2', function (root) {
    L.title(root, '茂納羅亞山上的二氧化碳：整條看，再放大看');
    var fig = root.appendChild(h('div')), mode = 0, out;
    function tr(t) { var x = t - 1958; return 314.5 + 0.77 * x + 0.0134 * x * x; }
    function co2(t) { return tr(t) + 3.0 * Math.sin(2 * Math.PI * (t - 0.12)); }
    function upd() {
      var y = A.get(), v = tr(y + 0.5), ch, rate = 0.77 + 0.0268 * (y - 1958);
      if (mode === 0) { ch = L.chart(480, 190, { xr: [1958, 2026], yr: [300, 440], xt: [[1960, '1960'], [1980, '1980'], [2000, '2000'], [2020, '2020']], yt: [[320, '320'], [360, '360'], [400, '400'], [440, '440']], yl: '二氧化碳（ppm）' }); ch.fn(co2, 'c2', 900); }
      else { var lo = Math.floor(tr(y - 1) / 2) * 2 - 6; ch = L.chart(480, 190, { xr: [y - 1, y + 2], yr: [lo, lo + 22], xt: [[y - 1, String(y - 1)], [y, String(y)], [y + 1, String(y + 1)], [y + 2, String(y + 2)]], yt: [[lo + 5, String(lo + 5)], [lo + 15, String(lo + 15)]], yl: '二氧化碳（ppm）' }); ch.fn(co2, 'c2', 200); ch.fn(tr, 'c1', 20); }
      ch.dot(y + 0.5, v); clear(fig); fig.appendChild(ch.el);
      out.innerHTML = '<b>' + y + '</b> 年：全年平均大約 <b>' + Math.round(v) + '</b> ppm（每一百萬個空氣分子裡，有 ' + Math.round(v) + ' 個是二氧化碳）。<br>比工業革命之前（約 280 ppm）多了 <b>' + Math.round((v / 280 - 1) * 100) + '%</b>。那一年大約增加 <b>' + f1(rate) + '</b> ppm。<br>' +
        (mode === 0 ? '整條線一路往上，而且<b>越來越陡</b>：1960 年代一年增加不到 1 ppm，最近幾年一年增加 2 到 3 ppm。' : '放大來看：每年 5 月最高、9 到 10 月最低，上下差 6 ppm 左右。北半球的陸地和森林比較多——春夏植物生長，吸收二氧化碳；秋冬落葉腐爛，又放出來。<b>這是整個地球的植物在呼吸。</b>但每一年的鋸齒都比前一年高一點。') +
        '<br><span class="lab-note">這條線是照實際觀測的趨勢畫的近似曲線，不是原始資料；每一年的實際數值請查美國海洋暨大氣總署（NOAA）或斯克里普斯海洋研究所公布的茂納羅亞觀測資料。2025 年的全年平均大約是 427 ppm。</span>';
    }
    var A = L.slider(root, '年份', 1959, 2025, 1, 2025, function (v) { return v + ' 年'; }, upd);
    L.pick(root, ['看整條（1958 到現在）', '放大看三年'], 0, function (i) { mode = i; upd(); });
    out = L.out(root); upd();
  });
})();
