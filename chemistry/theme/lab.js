// 《廚房裡的化學》的互動元件。底層在 theme/lab-core.js。
(function () {
  var L = Lab, h = L.h, s = L.s, num = L.num;
  var RED = '#e5534b', GRN = '#3fa55b', BLU = '#2f81f7', YEL = '#e5a50a', ORG = '#d98a2b';
  function clear(e) { while (e.firstChild) e.removeChild(e.firstChild); }
  function sub(f) { return f.replace(/(\d+)/g, function (d) { return d.split('').map(function (c) { return '₀₁₂₃₄₅₆₇₈₉'[+c]; }).join(''); }); }

  // ---- 第 1 章：三態 ----
  L.def('states', function (root) {
    L.title(root, '加熱或冷卻，看粒子怎麼動');
    var fig = root.appendChild(L.svg(480, 200)), out, P = [], raf, N = 24;
    fig.appendChild(s('rect', { x: 120, y: 10, width: 240, height: 180, rx: 10, 'class': 'box' }));
    for (var i = 0; i < N; i++) {
      var c = s('circle', { r: 9, fill: BLU, opacity: .85 });
      P.push({ el: c, gx: 162 + (i % 6) * 31, gy: 92 + Math.floor(i / 6) * 28, x: 150 + Math.random() * 180, y: 40 + Math.random() * 130, vx: (Math.random() - .5) * 2, vy: (Math.random() - .5) * 2 });
      fig.appendChild(c);
    }
    function upd() {
      var T = t.get();
      out.innerHTML = '<b>' + T + '°C</b>：' + (T < 0 ? '<b>固體（冰）</b>。粒子排得整整齊齊，只能在原地抖。越冷抖得越小。' : T === 0 ? '<b>0°C，融點</b>。冰和水可以同時存在；繼續加熱，溫度會先停在這裡，熱都拿去拆開排好的粒子。' :
        T < 100 ? '<b>液體（水）</b>。粒子還是擠在一起，但可以互相滑過去，所以水會流、會照容器的形狀。' : T === 100 ? '<b>100°C，沸點</b>。粒子開始掙脫彼此，一顆一顆飛出去。' : '<b>氣體（水蒸氣）</b>。粒子離得很遠，到處亂飛，撞到牆就彈回來。同樣多的粒子，佔的空間大很多。');
    }
    function tick() {
      if (!document.body.contains(root)) return;
      var T = t.get(), k = (T + 30) / 150;
      P.forEach(function (p, i) {
        if (T < 0) { p.x += (p.gx - p.x) * 0.2 + (Math.random() - .5) * (1 + k * 4); p.y += (p.gy - p.y) * 0.2 + (Math.random() - .5) * (1 + k * 4); }
        else if (T <= 100 && !(T === 100 && i % 3 === 0)) {
          p.x += (Math.random() - .5) * (2 + k * 6); p.y += (Math.random() - .5) * (2 + k * 4) + 1.2;
          var floor = 176 - Math.floor(i / 8) * 19; if (p.y > floor) p.y = floor; if (p.y < 100) p.y += 2;
        } else { p.x += p.vx * (2 + k * 3); p.y += p.vy * (2 + k * 3); if (p.y < 22 || p.y > 178) p.vy *= -1; if (Math.abs(p.vx) + Math.abs(p.vy) < 0.6) { p.vx = Math.random() - .5; p.vy = Math.random() - .5; } }
        if (p.x < 132) { p.x = 132; p.vx = Math.abs(p.vx); } if (p.x > 348) { p.x = 348; p.vx = -Math.abs(p.vx); }
        p.y = Math.max(22, Math.min(178, p.y));
        p.el.setAttribute('cx', p.x.toFixed(1)); p.el.setAttribute('cy', p.y.toFixed(1));
      });
      raf = requestAnimationFrame(tick);
    }
    var t = L.slider(root, '溫度', -30, 120, 5, -10, function (x) { return x + '°C'; }, upd);
    out = L.out(root); upd(); tick();
  });

  // ---- 第 2 章：原子 ----
  L.def('atom', function (root) {
    L.title(root, '一次加一顆質子，看它變成哪個元素');
    var E = ['H 氫', 'He 氦', 'Li 鋰', 'Be 鈹', 'B 硼', 'C 碳', 'N 氮', 'O 氧', 'F 氟', 'Ne 氖', 'Na 鈉', 'Mg 鎂', 'Al 鋁', 'Si 矽', 'P 磷', 'S 硫', 'Cl 氯', 'Ar 氬'], NN = [0, 2, 4, 5, 6, 6, 7, 8, 10, 10, 12, 12, 14, 14, 16, 16, 18, 22];
    var fig = root.appendChild(L.svg(480, 230)), out;
    function upd() {
      clear(fig);
      var Z = z.get(), sh = [Math.min(2, Z), Math.min(8, Math.max(0, Z - 2)), Math.max(0, Z - 10)], cx = 150, cy = 115;
      [34, 62, 92].forEach(function (r, k) {
        if (!sh[k]) return;
        fig.appendChild(s('circle', { cx: cx, cy: cy, r: r, 'class': 'g' }));
        for (var i = 0; i < sh[k]; i++) { var a = i / sh[k] * 2 * Math.PI - Math.PI / 2; fig.appendChild(s('circle', { cx: cx + r * Math.cos(a), cy: cy + r * Math.sin(a), r: 6, fill: BLU })); }
      });
      L.add(fig, [s('circle', { cx: cx, cy: cy, r: 18, fill: RED, opacity: .85 }), L.txt(cx, cy + 6, Z + '+', 'middle', 'b'), L.txt(290, 60, E[Z - 1].split(' ')[0], 'start', 'big'), L.txt(340, 60, E[Z - 1].split(' ')[1], 'start', 'big'),
        L.txt(290, 96, '質子 ' + Z + ' 顆', 'start', 't2'), L.txt(290, 122, '中子 ' + NN[Z - 1] + ' 顆（最常見的）', 'start', 'sm'), L.txt(290, 148, '電子 ' + Z + ' 顆', 'start', 't1'), L.txt(290, 182, '電子層：' + sh.filter(function (x) { return x; }).join('、'), 'start', 'sm')]);
      var outer = sh[2] || sh[1] || sh[0], full = (Z === 2 || Z === 10 || Z === 18);
      out.innerHTML = '原子序 <b>' + Z + '</b> 就是質子的數目，它決定這是什麼元素：' + E[Z - 1] + '。不帶電的原子，電子和質子一樣多。質量數 ＝ 質子 ＋ 中子 ＝ <b>' + (Z + NN[Z - 1]) + '</b>。' +
        (full ? '<span class="ok">最外層剛好填滿，</span>很穩定，幾乎不和別人反應（惰性氣體）。' : '最外層有 ' + outer + ' 顆電子' + (outer <= 2 && Z > 2 ? '，容易把它們丟掉，是金屬。' : outer >= 6 ? '，只差 ' + (8 - outer) + ' 顆就填滿，很愛搶別人的電子。' : '。'));
    }
    var z = L.slider(root, '質子數（原子序）', 1, 18, 1, 2, function (x) { return String(x); }, upd);
    out = L.out(root); upd();
  });

  // ---- 第 3 章：讀化學式 ----
  L.def('formula', function (root) {
    L.title(root, '選一個化學式，數數看有幾顆原子');
    var F = [['H2O', '水', { H: 2, O: 1 }], ['CO2', '二氧化碳', { C: 1, O: 2 }], ['O2', '氧氣', { O: 2 }], ['NaCl', '食鹽', { Na: 1, Cl: 1 }], ['NaHCO3', '小蘇打', { Na: 1, H: 1, C: 1, O: 3 }], ['CH3COOH', '醋酸', { C: 2, H: 4, O: 2 }], ['C6H12O6', '葡萄糖', { C: 6, H: 12, O: 6 }], ['Fe', '鐵', { Fe: 1 }]];
    var NAME = { H: '氫', O: '氧', C: '碳', Na: '鈉', Cl: '氯', Fe: '鐵' }, fi = 0, out, tb = h('table');
    function upd() {
      var f = F[fi], ks = Object.keys(f[2]), tot = ks.reduce(function (a, k) { return a + f[2][k]; }, 0);
      tb.innerHTML = '<tr><th>元素</th>' + ks.map(function (k) { return '<th>' + k + ' ' + NAME[k] + '</th>'; }).join('') + '<th>合計</th></tr><tr><td>顆數</td>' + ks.map(function (k) { return '<td>' + f[2][k] + '</td>'; }).join('') + '<td><b>' + tot + '</b></td></tr>';
      out.innerHTML = '<b>' + sub(f[0]) + '</b>（' + f[1] + '）：' + ks.length + ' 種元素，一共 <b>' + tot + '</b> 顆原子。' + (ks.length === 1 ? '只有一種原子，所以是<b>元素</b>' + (tot > 1 ? '，雖然它是兩顆原子組成的分子。' : '。') : '有兩種以上的原子，比例固定，所以是<b>化合物</b>。') +
        (f[0] === 'CH3COOH' ? '同一種元素在式子裡出現兩次（CH₃ 和 COOH），要加起來算。' : '右下角的小數字只管它前面那一個元素；沒寫就是 1。');
    }
    L.pick(root, F.map(function (f) { return sub(f[0]); }), 0, function (i) { fi = i; upd(); });
    root.appendChild(tb); out = L.out(root); upd();
  });

  // ---- 第 4 章：怎麼分開 ----
  L.def('separate', function (root) {
    L.title(root, '這杯混合物，要用哪一招分開');
    var M = [['沙 ＋ 水', '過濾', '沙的顆粒比濾紙的孔大，被擋住；水穿過去。'], ['鹽 ＋ 水', '蒸發（或蒸餾）', '鹽已經溶成看不見的離子，濾紙擋不住。把水蒸發掉，鹽就留下來；想把水也留著，就要把水蒸氣收集起來冷卻（蒸餾）。'],
      ['鐵粉 ＋ 沙', '用磁鐵吸', '鐵會被磁鐵吸，沙不會。利用的是兩種東西不一樣的性質。'], ['油 ＋ 水', '靜置後倒出上層（傾析）', '油的密度比水小，而且不溶於水，放一下就分成上下兩層。'],
      ['黑色墨水裡的各種色素', '濾紙色層分析', '每種色素被水帶著跑的速度不一樣，在濾紙上跑一段就分開了。'], ['沙 ＋ 鹽', '加水溶解 → 過濾 → 蒸發', '一招不夠就接著用：先加水讓鹽溶掉，過濾把沙留在濾紙上，再把濾下來的鹽水蒸乾。']], mi = 0, out;
    function upd() { out.innerHTML = '<b>' + M[mi][0] + '</b> → <span class="ok">' + M[mi][1] + '</span>。' + M[mi][2] + '分離混合物的關鍵，是先找出兩樣東西有什麼性質不一樣。'; }
    L.pick(root, M.map(function (m) { return m[0]; }), 0, function (i) { mi = i; upd(); });
    out = L.out(root); upd();
  });

  // ---- 第 5 章：濃度和飽和 ----
  L.def('conc', function (root) {
    L.title(root, '加多少會溶不下去');
    var S = [['食鹽', 36.0], ['糖', 204]], si = 0, out, fig = root.appendChild(L.svg(480, 150));
    function upd() {
      clear(fig);
      var m = a.get(), w = b.get(), max = S[si][1] * w / 100, dis = Math.min(m, max), left = m - dis, pct = dis / (dis + w) * 100;
      L.add(fig, [s('rect', { x: 162, y: 140 - w * 0.5, width: 156, height: w * 0.5, fill: BLU, opacity: 0.15 + 0.6 * dis / (dis + w) }), L.wire([[160, 10], [160, 140], [320, 140], [320, 10]]),
        left > 0 ? s('rect', { x: 162, y: 140 - Math.min(40, left * 0.6), width: 156, height: Math.min(40, left * 0.6), fill: '#fff', stroke: 'currentColor', 'stroke-width': 1 }) : null,
        left > 0 ? L.txt(330, 134, '← 沉在底部 ' + num(left, 3) + ' g', 'start', 'sm t2') : null, L.txt(240, 140 - w * 0.25, num(pct, 3) + '%', 'middle', 'big')]);
      out.innerHTML = '20°C 時，100 g 水最多溶 ' + S[si][1] + ' g ' + S[si][0] + '，所以 ' + w + ' g 水最多溶 <b>' + num(max, 3) + ' g</b>。' + (left > 0 ? '<span class="warn">已經飽和：</span>多出來的 ' + num(left, 3) + ' g 再怎麼攪都溶不掉，沉在杯底。' : '<span class="ok">全部溶掉了，</span>還可以再加 ' + num(max - m, 3) + ' g。') +
        '重量百分濃度 ＝ ' + num(dis, 3) + ' ÷ (' + num(dis, 3) + ' ＋ ' + w + ') × 100% ＝ <b>' + num(pct, 3) + '%</b>。注意分母是整杯溶液，不是只有水。';
    }
    L.pick(root, ['食鹽', '糖'], 0, function (i) { si = i; upd(); });
    var a = L.slider(root, '加進去的量', 0, 300, 5, 20, function (x) { return x + ' g'; }, upd);
    var b = L.slider(root, '水', 50, 200, 10, 100, function (x) { return x + ' g'; }, upd);
    out = L.out(root); upd();
  });

  // ---- 第 6 章：pH ----
  L.def('ph', function (root) {
    L.title(root, '拉 pH，看紫高麗菜指示劑變什麼顏色');
    var C = ['#d1242f', '#e0452f', '#ee6a4a', '#f08ea0', '#d977b8', '#b565c9', '#9a5fd0', '#7a4fc4', '#5b5fd6', '#3f7fd9', '#2f9bb3', '#2da77a', '#59b548', '#a2c034', '#d6c426'];
    var EX = ['電池的酸液', '胃液', '檸檬汁', '醋、汽水', '番茄汁', '黑咖啡', '牛奶（6.5 左右）', '純水', '蛋白、小蘇打水', '肥皂水', '肥皂水、洗衣精', '氨水（玻璃清潔劑）', '漂白水', '水管疏通劑', '濃的氫氧化鈉'];
    var NM = ['紅', '紅', '紅', '粉紅', '粉紅', '紫紅', '紫紅', '紫', '藍紫', '藍綠', '藍綠', '綠', '綠', '黃綠', '黃'];
    var fig = root.appendChild(L.svg(480, 110)), out;
    function upd() {
      clear(fig);
      var p = v.get();
      for (var i = 0; i < 15; i++) fig.appendChild(s('rect', { x: 15 + i * 30, y: 60, width: 30, height: 22, fill: C[i] }));
      L.add(fig, [s('rect', { x: 180, y: 6, width: 120, height: 44, rx: 8, fill: C[p], stroke: 'currentColor', 'stroke-width': 2 }), s('rect', { x: 15 + p * 30, y: 56, width: 30, height: 30, fill: 'none', stroke: 'currentColor', 'stroke-width': 3 }),
        L.txt(15, 104, '0 酸', 'start', 'sm'), L.txt(240, 104, '7 中性', 'middle', 'sm'), L.txt(465, 104, '14 鹼', 'end', 'sm')]);
      out.innerHTML = '<b>pH ' + p + '</b>：' + (p < 7 ? '酸性' : p > 7 ? '鹼性' : '中性') + '，指示劑大約是<b>' + NM[p] + '色</b>。差不多這麼' + (p < 7 ? '酸' : p > 7 ? '鹼' : '中性') + '的東西：' + EX[p] + '。' +
        (p === 7 ? 'pH 每差 1，酸鹼的強度差 10 倍。' : 'pH 每差 1，強度差 10 倍：它比 pH ' + (p < 7 ? p + 1 : p - 1) + ' ' + (p < 7 ? '酸' : '鹼') + ' 10 倍，比純水' + (p < 7 ? '酸' : '鹼') + ' <b>' + Math.pow(10, Math.abs(p - 7)).toLocaleString('en') + '</b> 倍。') +
        (p <= 1 || p >= 13 ? '<span class="warn">這麼強的酸或鹼會腐蝕皮膚，本書的實驗不用。</span>' : '');
    }
    var v = L.slider(root, 'pH', 0, 14, 1, 7, function (x) { return String(x); }, upd);
    out = L.out(root); upd();
  });

  // ---- 第 7 章：平衡方程式 ----
  L.def('balance', function (root) {
    L.title(root, '調係數，讓兩邊的原子一樣多');
    var EQ = [{ l: [['H2', { H: 2 }], ['O2', { O: 2 }]], r: [['H2O', { H: 2, O: 1 }]] }, { l: [['CH4', { C: 1, H: 4 }], ['O2', { O: 2 }]], r: [['CO2', { C: 1, O: 2 }], ['H2O', { H: 2, O: 1 }]] },
      { l: [['Fe', { Fe: 1 }], ['O2', { O: 2 }]], r: [['Fe2O3', { Fe: 2, O: 3 }]] }, { l: [['H2O2', { H: 2, O: 2 }]], r: [['H2O', { H: 2, O: 1 }], ['O2', { O: 2 }]] }], ei = 0, co = [], out, box = h('div', { style: 'display:flex;flex-wrap:wrap;gap:6px 10px;align-items:center;justify-content:center;margin:8px 0;font-size:1.15em' }), tb = h('table');
    var vals = [];
    function stepper(i) {
      var val = h('b', { text: String(co[i]), style: 'min-width:1.2em;text-align:center;display:inline-block' });
      vals[i] = val;
      function mk(d, t) { return h('button', { type: 'button', text: t, 'aria-label': (d > 0 ? '增加' : '減少') + '係數', style: 'font:inherit;min-width:36px;min-height:36px;border-radius:8px;border:1.5px solid currentColor;background:transparent;color:inherit;cursor:pointer', onclick: function () { co[i] = Math.max(1, Math.min(9, co[i] + d)); refresh(); } }); }
      return h('span', { style: 'display:inline-flex;align-items:center;gap:2px' }, mk(-1, '−'), val, mk(1, '＋'));
    }
    function build() {
      var e = EQ[ei], all = e.l.concat(e.r);
      clear(box); vals = [];
      all.forEach(function (sp, i) {
        if (i === e.l.length) box.appendChild(h('span', { text: '→' })); else if (i > 0) box.appendChild(h('span', { text: '＋' }));
        box.appendChild(h('span', { style: 'display:inline-flex;align-items:center;gap:4px;white-space:nowrap' }, stepper(i), h('span', { text: sub(sp[0]) })));
      });
      refresh();
    }
    function refresh() {
      var e = EQ[ei], all = e.l.concat(e.r), L_ = {}, R_ = {}, ok = true;
      all.forEach(function (sp, i) { vals[i].textContent = String(co[i]); var tgt = i < e.l.length ? L_ : R_; for (var k in sp[1]) tgt[k] = (tgt[k] || 0) + co[i] * sp[1][k]; });
      tb.innerHTML = '<tr><th>原子</th><th>左邊</th><th>右邊</th><th></th></tr>' + Object.keys(L_).map(function (k) { var eq = L_[k] === R_[k]; if (!eq) ok = false; return '<tr><td>' + k + '</td><td>' + L_[k] + '</td><td>' + (R_[k] || 0) + '</td><td>' + (eq ? '✓' : '✗') + '</td></tr>'; }).join('');
      var g = co.reduce(function (a, b) { while (b) { var t = a % b; a = b; b = t; } return a; });
      out.innerHTML = ok ? (g > 1 ? '<span class="ok">兩邊一樣多了，</span>不過係數還可以同除以 ' + g + '，寫成最簡單的整數比。' : '<span class="ok">平衡了！</span>每一種原子左右一樣多：反應只是讓原子換了組合，沒有變多也沒有變少，這就是質量守恆。') :
        '還沒平衡。只能改前面的係數（幾個分子），不能改右下角的小數字，那會變成另一種物質。先挑只出現在一個地方的原子開始對。';
    }
    function reset() { co = EQ[ei].l.concat(EQ[ei].r).map(function () { return 1; }); build(); }
    L.pick(root, ['氫 ＋ 氧 → 水', '甲烷燃燒', '鐵生鏽', '雙氧水分解'], 0, function (i) { ei = i; reset(); });
    root.appendChild(box); root.appendChild(tb); out = L.out(root); reset();
  });

  // ---- 第 8 章：反應速率 ----
  L.def('rate', function (root) {
    L.title(root, '發泡錠要多久才冒完');
    var fig = root.appendChild(L.svg(480, 70)), out, crush = 0;
    function upd() {
      clear(fig);
      var T = t.get(), sec = 80 / Math.pow(2, (T - 25) / 10) / (crush ? 3 : 1);
      L.add(fig, [s('rect', { x: 20, y: 20, width: 440, height: 22, rx: 4, 'class': 'w' }), s('rect', { x: 20, y: 20, width: 440 * Math.min(1, sec / 240), height: 22, rx: 4, fill: sec < 30 ? RED : sec < 90 ? ORG : BLU }), L.txt(20, 62, '0 秒', 'start', 'sm'), L.txt(460, 62, '240 秒', 'end', 'sm')]);
      out.innerHTML = '水溫 ' + T + '°C、' + (crush ? '壓成粉' : '整顆') + '：大約 <b>' + Math.round(sec) + ' 秒</b>冒完，反應速率 ＝ 4 克 ÷ ' + Math.round(sec) + ' 秒 ＝ <b>' + num(4 / sec, 2) + ' 克／秒</b>。這是用「每升高 10°C 快一倍、壓成粉快三倍」估的簡化模型；實際的倍數要你自己量。' +
        (crush ? '壓成粉以後，能碰到水的表面多很多。' : '') + (T >= 50 ? '水越熱，分子跑得越快，撞得又猛又頻繁。' : T <= 10 ? '冷水裡分子動得慢，要等很久。' : '');
    }
    L.pick(root, ['整顆', '壓成粉'], 0, function (i) { crush = i; upd(); });
    var t = L.slider(root, '水溫', 5, 65, 5, 25, function (x) { return x + '°C'; }, upd);
    out = L.out(root); upd();
  });

  // ---- 第 9 章：燃燒三要素 ----
  L.def('fire', function (root) {
    L.title(root, '拿掉任何一樣，火就熄了');
    var on = [1, 1, 1], N = ['燃料', '氧氣', '溫度'], fig = root.appendChild(L.svg(480, 200)), out, bs;
    function upd() {
      clear(fig);
      var lit = on[0] && on[1] && on[2], P = [[240, 24], [100, 176], [380, 176]];
      [[0, 1], [1, 2], [2, 0]].forEach(function (e) { fig.appendChild(L.wire([P[e[0]], P[e[1]]], on[e[0]] && on[e[1]] ? 'c4' : 'g dash')); });
      P.forEach(function (p, i) { L.add(fig, [s('circle', { cx: p[0], cy: p[1], r: 9, fill: on[i] ? ORG : 'none', stroke: 'currentColor', 'stroke-width': 2 }), L.txt(p[0] + (i === 0 ? 0 : i === 1 ? -16 : 16), p[1] + (i === 0 ? -14 : 6), N[i] + (on[i] ? '' : '（沒有）'), i === 0 ? 'middle' : i === 1 ? 'end' : 'start', on[i] ? 'b' : 'sm')]); });
      if (lit) fig.appendChild(s('path', { d: 'M240 150c-30 -10 -30 -40 -8 -62c0 18 14 14 10 -18c26 20 40 60 -2 80z', fill: RED, opacity: .9 }));
      fig.appendChild(L.txt(240, lit ? 172 : 124, lit ? '' : '燒不起來', 'middle', 'big'));
      bs.forEach(function (b, i) { b.textContent = (on[i] ? '拿掉' : '放回') + N[i]; });
      out.innerHTML = lit ? '<b>三樣都有，火持續燒。</b>試著拿掉其中一樣。' : (!on[0] ? '<b>沒有燃料：</b>瓦斯爐關掉瓦斯、森林大火先開出防火巷，都是把燃料拿走。' : '') + (!on[1] ? '<b>沒有氧氣：</b>蓋上鍋蓋、用滅火毯、二氧化碳滅火器，都是把空氣隔開。' : '') + (!on[2] ? '<b>溫度不夠：</b>灑水會把溫度降到燃點以下。但油鍋起火不能灑水，水會瞬間汽化把燃燒的油噴出來，要蓋鍋蓋。' : '') + '滅火就是想辦法拿掉三角形的其中一邊。';
    }
    bs = N.map(function (n, i) { return L.button(root, '', function () { on[i] = 1 - on[i]; upd(); }); });
    out = L.out(root); upd();
  });

  // ---- 第 10 章：熱量 ----
  L.def('calorie', function (root) {
    L.title(root, '把水加熱，要多少熱量');
    var out;
    function upd() {
      var m = a.get(), dT = b.get(), cal = m * dT;
      out.innerHTML = '熱量 ＝ 水的克數 × 升高的度數 ＝ ' + m + ' × ' + dT + ' ＝ <b>' + cal.toLocaleString('en') + ' 卡</b> ＝ <b>' + num(cal / 1000, 3) + ' 大卡</b>（約 ' + num(cal * 4.18 / 1000, 3) + ' 千焦）。' +
        '食物包裝上的「大卡」就是這個單位：1 大卡 ＝ 1000 卡，可以讓 1000 g 的水升高 1°C；換成這杯 ' + m + ' g 的水，1 大卡能讓它升高 ' + num(1000 / m, 3) + '°C。' + (dT >= 75 ? '從室溫加熱到快沸騰，大概就是這個量。' : '');
    }
    var a = L.slider(root, '水', 50, 1000, 50, 200, function (x) { return x + ' g'; }, upd);
    var b = L.slider(root, '升高的溫度', 1, 80, 1, 30, function (x) { return x + '°C'; }, upd);
    out = L.out(root); upd();
  });

  // ---- 第 11 章：烷類 ----
  L.def('alkane', function (root) {
    L.title(root, '碳一顆一顆加上去');
    var NM = ['甲烷', '乙烷', '丙烷', '丁烷', '戊烷', '己烷', '庚烷', '辛烷'], USE = ['天然氣的主要成分', '天然氣裡也有一些', '桶裝瓦斯的主要成分', '打火機、卡式爐的瓦斯', '很容易揮發的液體', '常見的有機溶劑', '汽油的成分之一', '汽油的成分之一（辛烷值的「辛烷」）'];
    var fig = root.appendChild(L.svg(480, 130)), out;
    function upd() {
      clear(fig);
      var n = c.get(), d = 50, x0 = 240 - (n - 1) * d / 2;
      for (var i = 0; i < n; i++) {
        var x = x0 + i * d;
        L.add(fig, [L.wire([[x, 34], [x, 52]]), L.wire([[x, 78], [x, 96]]), L.txt(x, 28, 'H', 'middle', 'sm'), L.txt(x, 114, 'H', 'middle', 'sm'), L.txt(x, 72, 'C', 'middle', 'b'), i < n - 1 ? L.wire([[x + 12, 65], [x + d - 12, 65]]) : null]);
      }
      L.add(fig, [L.wire([[x0 - 28, 65], [x0 - 12, 65]]), L.txt(x0 - 36, 71, 'H', 'middle', 'sm'), L.wire([[x0 + (n - 1) * d + 12, 65], [x0 + (n - 1) * d + 28, 65]]), L.txt(x0 + (n - 1) * d + 36, 71, 'H', 'middle', 'sm')]);
      var H = 2 * n + 2;
      out.innerHTML = '<b>' + NM[n - 1] + ' ' + sub('C' + (n > 1 ? n : '') + 'H' + H) + '</b>：' + n + ' 顆碳，氫是 2 × ' + n + ' ＋ 2 ＝ ' + H + ' 顆。' + USE[n - 1] + '，常溫下是' + (n <= 4 ? '氣體' : '液體') + '。' +
        '完全燃燒時，每顆碳變成一個 CO₂，每兩顆氫變成一個 H₂O：會產生 <b>' + n + ' 個 CO₂ 和 ' + (n + 1) + ' 個 H₂O</b>。鏈越長，分子之間拉得越緊，越不容易變成氣體。';
    }
    var c = L.slider(root, '碳的數目', 1, 8, 1, 1, function (x) { return String(x); }, upd);
    out = L.out(root); upd();
  });

  // ---- 第 13 章：哪兩瓶不能混 ----
  L.def('mixwarn', function (root) {
    L.title(root, '選兩瓶，看能不能一起用');
    var P = ['漂白水', '廁所清潔劑（鹽酸）', '醋、檸檬酸', '玻璃清潔劑（氨水）', '酒精', '雙氧水', '小蘇打', '洗碗精'], a = 0, b = 1, out;
    var BAD = { '0-1': '會放出氯氣：黃綠色、刺鼻、傷肺的毒氣。', '0-2': '醋和檸檬酸也是酸，碰到漂白水一樣放出氯氣。「天然」不代表混了安全。', '0-3': '會放出氯胺：刺激呼吸道，在密閉的浴室裡可能致命。', '0-4': '會產生氯仿等有毒的有機氯化物，而且酒精易燃。', '2-5': '裝在同一個密閉瓶裡會生成過氧乙酸，強烈刺激眼睛和皮膚。' };
    function upd() {
      var k = Math.min(a, b) + '-' + Math.max(a, b);
      out.innerHTML = a === b ? '兩個選到同一瓶了，換一瓶試試。' : BAD[k] ? '<span class="warn">絕對不能混：' + P[a] + ' ＋ ' + P[b] + '。</span>' + BAD[k] + '如果不小心混了：馬上離開、開窗通風，不要湊過去聞，不舒服就就醫。' :
        (k === '2-6' ? '<span class="ok">可以：</span>小蘇打加醋會冒二氧化碳的泡泡，是這本書做過很多次的安全反應。不過酸鹼中和以後，兩個的清潔力都變弱了。' : '<span class="ok">這一組沒有列在「不能混」的表裡，</span>但是混在一起通常也不會更乾淨。') + '最保險的規則只有一條：<b>清潔劑一次只用一種</b>，用完沖乾淨再換下一種。';
    }
    root.appendChild(h('p', { 'class': 'sm', text: '第一瓶' })); L.pick(root, P, 0, function (i) { a = i; upd(); });
    root.appendChild(h('p', { 'class': 'sm', text: '第二瓶' })); L.pick(root, P, 1, function (i) { b = i; upd(); });
    out = L.out(root); upd();
  });
})();
