// 《這是真的嗎》的互動元件。底層在 theme/lab-core.js。
(function () {
  var L = Lab, h = L.h, s = L.s;
  var RED = '#d1242f', GRN = '#1a7f37', BLU = '#0969da', GRY = '#8b949e';
  function clear(e) { while (e.firstChild) e.removeChild(e.firstChild); }
  function f1(v) { var t = Math.abs(v) >= 100 ? String(Math.round(v)) : v.toFixed(1); return t.indexOf('.') >= 0 ? t.replace(/\.?0+$/, '') : t; }
  function num(v) { return String(Math.round(v)).replace(/\B(?=(\d{3})+(?!\d))/g, ','); }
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
  // 一題一題的選擇題：Q = [[題目, 正確選項, 說明], …]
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

  // ---- 第 1 章：這件事會上新聞嗎 ----
  L.def('newsvalue', function (root) {
    L.title(root, '你是編輯：這件事要放在哪裡？');
    var when = 0, out;
    function upd() {
      var a = A.get(), b = B.get(), c = C.get(), sc = a * 2 + b * 1.5 + c * 1.5 - when * 3;
      var lv = sc >= 20 ? 0 : sc >= 14 ? 1 : sc >= 8 ? 2 : 3;
      out.innerHTML = '影響的人：<b>' + ['只有一兩個人', '幾十個人', '幾百個人', '幾萬人', '幾乎每一個人'][a - 1] + '</b>；距離：<b>' + ['在國外很遠的地方', '在國內別的縣市', '在我們這個縣市', '在我們這一區', '就在學校旁邊'][b - 1] + '</b>；<b>' + ['天天都有的事', '偶爾會有', '不太常見', '很少見', '從來沒發生過'][c - 1] + '</b>；發生在<b>' + ['剛剛', '昨天', '上星期', '上個月'][when] + '</b>。<br>' +
        ['<span class="ok">頭版頭條。</span>影響大、離得近、又少見，而且是新的。', '<span class="ok">會報導，放在內頁或網站的次要位置。</span>', '可能只有一小段，或只有地方版、校刊會登。', '<span class="warn">大概不會被報導。</span>'][lv] +
        '<br>' + (when >= 2 ? '時間一久，除非有新的發展，否則就不是「新」聞了。' : a >= 4 && c <= 2 ? '影響很多人但很平常的事（例如每天的通勤塞車），常常被忽略——直到它出了大問題。' : c >= 4 && a <= 2 ? '很少見但只影響一兩個人的事（奇聞軼事），常常被報得比它的重要性大。<b>「常被報導」不等於「常發生」，也不等於「重要」。</b>' : '這幾個條件叫做新聞價值。每一家媒體給它們的分量不一樣，所以同一天不同媒體的頭條會不同。') +
        '<br><span class="lab-note">這只是一個簡化的模型。真實的編輯還會考慮：有沒有畫面、讀者關不關心、今天還有哪些別的新聞。</span>';
    }
    var A = L.slider(root, '影響多少人', 1, 5, 1, 3, function (v) { return v + ' 級'; }, upd), B = L.slider(root, '離我們多近', 1, 5, 1, 3, function (v) { return v + ' 級'; }, upd), C = L.slider(root, '多不尋常', 1, 5, 1, 3, function (v) { return v + ' 級'; }, upd);
    L.pick(root, ['剛剛發生', '昨天', '上星期', '上個月'], 0, function (i) { when = i; upd(); });
    out = L.out(root); upd();
  });

  // ---- 第 2 章：事實、推論、意見 ----
  L.def('factop', function (root) {
    L.title(root, '這句話是事實、推論，還是意見？');
    quiz(root, [
      ['「這座橋長 320 公尺，1998 年通車。」', 0, '可以去查、去量，查得出對或錯——這是<b>事實的陳述</b>。（注意：事實的陳述也可能是錯的，重點是它「可以被查證」。）'],
      ['「這是全國最美的一座橋。」', 2, '「最美」是個人的感受，沒有辦法查出對錯——這是<b>意見</b>。'],
      ['「橋上今天早上塞車，所以一定是發生了車禍。」', 1, '塞車是看到的事實；「一定是車禍」是從它推出來的，可能對，也可能是施工或上班時間——這是<b>推論</b>。'],
      ['「市長說：這座橋是本市的驕傲。」', 0, '這一句要小心。「市長說過這句話」是可以查證的<b>事實</b>；而他說的內容「是本市的驕傲」是他的意見。新聞常用這種方式引述別人的意見。'],
      ['「這部電影的票房是 2 億元。」', 0, '可以查證的數字——<b>事實</b>的陳述。'],
      ['「這部電影票房這麼高，可見大家都很喜歡。」', 1, '<b>推論</b>。票房高也可能是因為宣傳多、沒有別的片可看；買了票的人不一定喜歡。'],
      ['「學校應該延長下課時間。」', 2, '「應該」是主張，是<b>意見</b>。可以討論、可以用理由支持，但不能用「查證」來判定對錯。'],
      ['「調查顯示，班上 28 人裡有 19 人贊成延長下課時間。」', 0, '可以查證的調查結果——<b>事實</b>的陳述。它可以用來支持上一題的意見，但它本身不是意見。']
    ], ['事實', '推論', '意見'], '想一想：有沒有辦法查出這句話是對還是錯？', '好的報導會讓你分得出哪些是事實、哪些是誰的意見。');
  });

  // ---- 第 3 章：版面不夠時 ----
  L.def('pyramid', function (root) {
    L.title(root, '版面只放得下幾段？兩種寫法各剩下什麼');
    var P = ['五年三班的 26 位學生，昨天上午在學校操場旁種下了 30 棵樹苗。', '這些樹苗用來補種去年颱風吹倒的老樹，由學生向區公所申請而來。', '負責寫申請書的學生說：「我們希望畢業以後，學弟妹還有樹蔭可以乘涼。」', '種樹之前，全班花了兩個星期調查校園裡哪些地方適合種、該種哪一種樹。', '區公所表示，這是今年第一件由學生自己提出的申請。', '這棵被吹倒的老榕樹已經在校園裡站了四十多年。'],
      T = [5, 3, 1, 4, 2, 0], mode = 0, box = card(root), out;   // 照時間順序的排法
    function upd() {
      var n = A.get(), idx = mode === 0 ? [0, 1, 2, 3, 4, 5] : T, t = '';
      for (var i = 0; i < 6; i++) t += '<span style="' + (i < n ? '' : 'color:#c9d1d9;text-decoration:line-through') + '">' + P[idx[i]] + '</span><br>';
      box.innerHTML = t;
      var kept = idx.slice(0, n), know = kept.indexOf(0) >= 0;
      out.innerHTML = (mode === 0 ? '<b>倒金字塔</b>：最重要的放最前面。' : '<b>照事情發生的順序</b>寫：從老樹的故事說起。') + '版面只放得下 <b>' + n + '</b> 段。<br>' +
        (know ? '<span class="ok">讀者知道了最重要的事：誰、做了什麼、什麼時候、在哪裡。</span>' + (n === 1 && mode === 0 ? '就算只剩一段，新聞還是成立。' : '') : '<span class="warn">讀者還不知道到底發生了什麼事。</span>最重要的那一句被排在第 ' + (idx.indexOf(0) + 1) + ' 段，被刪掉了。') +
        '<br>編輯刪稿是<b>從後面往前刪</b>的，讀者也常常只讀前一兩段就離開。所以新聞把最重要的放在最前面——這和寫故事的順序相反。<br><span class="lab-note">這是一則虛構的校園新聞。</span>';
    }
    var A = L.slider(root, '版面放得下幾段', 1, 6, 1, 3, function (v) { return v + ' 段'; }, upd);
    L.pick(root, ['倒金字塔', '照時間順序'], 0, function (i) { mode = i; upd(); });
    out = L.out(root); upd();
  });

  // ---- 第 4 章：傳話 ----
  L.def('telephone', function (root) {
    L.title(root, '一句話傳了幾手之後，還剩多少是對的？');
    var D = [['星期三', '星期四', '這個星期', '最近'], ['下午三點', '下午', '放學後', '晚上'], ['三年二班', '三年級', '某一班', '學校'], ['有兩位同學', '有幾位同學', '很多同學', '一大群人'], ['在自然教室', '在教室', '在實驗室', '在學校'], ['打翻了一瓶', '打翻了幾瓶', '打破了一堆', '弄倒了整櫃'], ['食用色素', '顏料', '化學藥品', '有毒的藥水'], ['沒有人受傷', '好像沒人受傷', '不知道有沒有人受傷', '有人受傷送醫']],
      box = card(root), out;
    function rnd(a, b) { var x = Math.sin(a * 127.1 + b * 311.7) * 43758.5453; return x - Math.floor(x); }
    function upd() {
      var n = A.get(), p = B.get() / 100, lv = D.map(function () { return 0; }), ok = 0, t = '';
      for (var k = 1; k <= n; k++) for (var i = 0; i < D.length; i++) if (rnd(k, i + 1) < p && lv[i] < 3) lv[i]++;
      D.forEach(function (d, i) { if (lv[i] === 0) ok++; t += '<span style="' + (lv[i] ? 'background:#ffebe9;color:#d1242f;font-weight:700' : '') + '">' + d[lv[i]] + '</span>' + (i === 1 ? '，' : i === 4 ? '' : i === 6 ? '，' : i === 7 ? '。' : ''); });
      box.innerHTML = '<span style="color:#57606a">原來的話：</span>星期三下午三點，三年二班有兩位同學在自然教室打翻了一瓶食用色素，沒有人受傷。<br><span style="color:#57606a">傳了 ' + n + ' 手之後：</span>' + t;
      out.innerHTML = '傳了 <b>' + n + '</b> 手，每一手有 <b>' + Math.round(p * 100) + '%</b> 的機會把一個細節說得不一樣。8 個細節裡還有 <b>' + ok + '</b> 個是對的（紅色的是走樣的）。<br>' +
        (n === 0 ? '這是一手的消息：親眼看到的人說的。' : ok >= 6 ? '大致還對，但已經開始模糊了。' : ok >= 3 ? '<span class="warn">重要的細節已經變了。</span>注意它走樣的方向：越傳越籠統、越傳越嚴重。' : '<span class="warn">已經是另一件事了。</span>「食用色素」變成了危險的東西，「沒有人受傷」也不見了。') +
        '<br>沒有人故意說謊。每個人只是記得不完整、用自己的話補上、挑比較驚人的部分講。所以要問：<b>告訴我這件事的人，離事情有幾手？</b><br><span class="lab-note">這是模擬，用固定的規則決定每一手哪個細節走樣。內容是虛構的。</span>';
    }
    var A = L.slider(root, '傳了幾手', 0, 8, 1, 3, function (v) { return v + ' 手'; }, upd), B = L.slider(root, '每一手、每個細節走樣的機會', 5, 40, 5, 20, function (v) { return v + '%'; }, upd);
    out = L.out(root); upd();
  });

  // ---- 第 5 章：增加 50% 是多少 ----
  L.def('risk', function (root) {
    L.title(root, '「風險增加了百分之幾」——到底多了幾個人？');
    var fig = bar(root), out;
    function upd() {
      var base = A.get(), inc = B.get(), now = base * (1 + inc / 100), d = now - base;
      clear(fig); seg(fig, base, '#b6e3ff', base >= 60 ? '原本 ' + num(base) : ''); seg(fig, d, '#ff8182', d >= 60 ? '多 ' + f1(d) : ''); seg(fig, Math.max(0, 1000 - now), '#f6f8fa', '');
      out.innerHTML = '原本每 10,000 人裡有 <b>' + num(base) + '</b> 人會遇到。標題說「風險增加 <b>' + inc + '%</b>」。<br>算一下：' + num(base) + ' × ' + (1 + inc / 100).toFixed(2).replace(/0$/, '') + ' ＝ <b>' + f1(now) + '</b> 人。也就是每 10,000 人<b>多了 ' + f1(d) + ' 人</b>。（上面的長條只畫出每 10,000 人當中的前 1,000 人。）<br>' +
        (d < 5 ? '<span class="ok">「增加 ' + inc + '%」聽起來很嚇人，實際上每一萬人只多了不到 5 個。</span>原本就很少見的事，增加很多「倍」之後還是很少見。' : d < 50 ? '每一萬人多幾十個。值不值得擔心，要看這件事有多嚴重、避免它要付出多少代價。' : '<span class="warn">原本就常見的事，再增加這個比例，多出來的人數就很可觀了。</span>') +
        '<br>「增加百分之幾」是<b>相對</b>的說法；「每一萬人多幾個」是<b>絕對</b>的說法。只給你前者而不告訴你原本是多少的報導，沒有給你足夠的資訊。<br><span class="lab-note">看到「增加（或減少）百分之幾」，先問：原本是多少？</span>';
    }
    var A = L.slider(root, '原本每 10,000 人有幾人', 1, 500, 1, 2, function (v) { return v + ' 人'; }, upd), B = L.slider(root, '標題說風險增加', 10, 200, 10, 50, function (v) { return v + '%'; }, upd);
    out = L.out(root); upd();
  });

  // ---- 第 6 章：取景 ----
  L.def('crop', function (root) {
    L.title(root, '移動取景框：同一個場景，可以說出幾種故事？');
    var W = 480, H = 180, PPL = [], i;
    for (i = 0; i < 26; i++) PPL.push([24 + (i % 9) * 15 + (i * 7 % 5), 112 + Math.floor(i / 9) * 18 + (i * 3 % 4)]);
    PPL.push([300, 140]); PPL.push([372, 150]); PPL.push([440, 136]);
    var full = root.appendChild(L.svg(W, H)), view = root.appendChild(L.svg(W, H)), out;
    view.style.maxWidth = '300px'; view.style.border = '3px solid #d1242f'; view.style.borderRadius = '4px'; view.style.marginTop = '6px';
    function draw(g) {
      L.add(g, [s('rect', { x: 0, y: 0, width: W, height: H, fill: '#eaf6ff' }), s('rect', { x: 0, y: 128, width: W, height: 52, fill: '#d0d7de' }), s('rect', { x: 210, y: 40, width: 70, height: 88, fill: '#f6e3c5', stroke: '#1f2328' }), L.txt(245, 66, '市集', 'middle', 'sm b')]);
      PPL.forEach(function (p, k) { g.appendChild(s('circle', { cx: p[0], cy: p[1] - 12, r: 5, fill: '#f2c9a0', stroke: '#1f2328' })); g.appendChild(s('rect', { x: p[0] - 5, y: p[1] - 7, width: 10, height: 15, rx: 2, fill: ['#0969da', '#d1242f', '#1a7f37', '#bc4c00'][k % 4] })); });
    }
    function upd() {
      var x = A.get(), w = B.get(); if (x + w > W) x = W - w;
      var hh = w * H / W, y = Math.max(0, Math.min(H - hh, 150 - hh * 0.75)), n = 0;
      PPL.forEach(function (p) { if (p[0] >= x && p[0] <= x + w && p[1] >= y && p[1] <= y + hh) n++; });
      clear(full); draw(full); full.appendChild(s('rect', { x: x, y: y, width: w, height: hh, fill: 'none', stroke: RED, 'stroke-width': 3, 'stroke-dasharray': '7 4' }));
      clear(view); view.setAttribute('viewBox', x + ' ' + y + ' ' + w + ' ' + hh); draw(view);
      var dens = n / (w * hh) * 10000;
      out.innerHTML = '上面是完整的場景（一共 29 個人）；紅框裡是照片拍到的範圍，下面是讀者看到的照片。照片裡有 <b>' + n + '</b> 個人。<br>配這張照片的標題可以寫：<b>' + (n === 0 ? '「市集空無一人」' : dens > 9 ? '「市集人潮擠爆！」' : dens > 3 ? '「市集人潮不少」' : '「市集冷冷清清」') + '</b><br>' +
        (w >= 440 ? '框得夠大，讀者才看得到全貌：人集中在左邊，右邊很空。' : '照片沒有經過任何修改，<b>每一個像素都是真的</b>。但是框住哪裡、留下什麼、切掉什麼，決定了它說的故事。') +
        '<br>所以看到一張照片，要問：<b>框外面有什麼？</b>有沒有別的角度、更遠的鏡頭？<br><span class="lab-note">這不是說攝影記者在騙人——取景是拍照必然要做的選擇。讀者要做的是記得「這只是一個框」。</span>';
    }
    var A = L.slider(root, '取景框的位置', 0, 360, 10, 10, function (v) { return v < 120 ? '偏左' : v < 240 ? '中間' : '偏右'; }, upd), B = L.slider(root, '取景框的大小', 120, 480, 20, 160, function (v) { return v >= 440 ? '全景' : v >= 280 ? '中景' : '特寫'; }, upd);
    out = L.out(root); upd();
  });

  // ---- 第 7 章：推薦的迴圈 ----
  L.def('feed', function (root) {
    L.title(root, '系統只推你會點的：幾輪之後，你看到的還剩什麼？');
    var NM = ['可愛動物', '運動', '科學新知', '時事'], COL = ['#ffd8d3', '#fff8c5', '#dafbe1', '#ddf4ff'], fig = bar(root), out;
    function upd() {
      var p = [A.get() / 100, 0.3, 0.3, 0.3], n = B.get(), w = [1, 1, 1, 1], i, k, sum;
      for (k = 0; k < n; k++) { for (i = 0; i < 4; i++) w[i] *= (1 + 0.35 * p[i]); sum = w[0] + w[1] + w[2] + w[3]; for (i = 0; i < 4; i++) w[i] /= sum / 4; }
      sum = w[0] + w[1] + w[2] + w[3]; clear(fig);
      var sh = w.map(function (x) { return x / sum * 100; });
      sh.forEach(function (x, j) { seg(fig, x, COL[j], x >= 14 ? NM[j] + ' ' + Math.round(x) + '%' : ''); });
      out.innerHTML = '一開始，系統把四類內容各推 25% 給你。你看到「可愛動物」時有 <b>' + Math.round(p[0] * 100) + '%</b> 的機會點進去，其他三類各 30%。系統每一輪都把你比較常點的那一類<b>多推一點</b>。<br>第 <b>' + n + '</b> 輪之後，你的畫面上：可愛動物 <b>' + Math.round(sh[0]) + '%</b>，其他三類各 ' + Math.round(sh[1]) + '%。<br>' +
        (Math.abs(p[0] - 0.3) < 0.01 ? '你對四類一樣有興趣，所以畫面一直很平均。' : sh[0] > 80 ? '<span class="warn">你的畫面幾乎只剩一種內容了。</span>你並沒有「選擇不看時事」——是它們慢慢不再出現。' : sh[0] > 50 ? '一半以上是同一類了。差別一開始很小，但每一輪都被放大。' : sh[0] < 15 ? '你比較少點的那一類，漸漸從你的畫面上消失了。' : '還算平均，但已經開始傾斜。把輪數拉大看看。') +
        '<br>系統沒有惡意，它只是在做「讓你多停留一下」這件事。但結果是：<b>你看到的世界，是照你過去的點擊量身訂做的</b>，和別人看到的不一樣。<br><span class="lab-note">這是非常簡化的模型；真實的推薦系統複雜得多，但「點什麼就多給什麼」的迴圈是共同的。</span>';
    }
    var A = L.slider(root, '你點「可愛動物」的機會', 10, 90, 5, 50, function (v) { return v + '%'; }, upd), B = L.slider(root, '過了幾輪', 0, 40, 1, 10, function (v) { return v + ' 輪'; }, upd);
    out = L.out(root); upd();
  });

  // ---- 第 8 章：快，還是對 ----
  L.def('deadline', function (root) {
    L.title(root, '快，還是對？你是值班的編輯');
    var fig = root.appendChild(h('div')), out;
    function f(t) { return 4 + 40 * Math.exp(-t / 12); }
    function upd() {
      var t = A.get(), e = f(t), ch = L.chart(480, 180, { xr: [0, 60], yr: [0, 50], xt: [[0, '0'], [20, '20'], [40, '40'], [60, '60 分鐘']], yt: [[25, '25%'], [50, '50%']], yl: '出錯的機會' });
      ch.fn(f, 'c1', 120); ch.dot(t, e, 'd2'); clear(fig); fig.appendChild(ch.el);
      out.innerHTML = '一則消息進來了。你決定花 <b>' + t + '</b> 分鐘查證再發布。競爭的媒體大約 10 分鐘後就會發。<br>' + (t < 10 ? '<span class="ok">你是第一個發布的。</span>' : '你比別人晚了 ' + (t - 10) + ' 分鐘。') + '出錯的機會大約 <b>' + Math.round(e) + '%</b>：如果一年有 100 則這樣的消息，大約有 <b>' + Math.round(e) + '</b> 則要事後更正。<br>' +
        (t < 5 ? '<span class="warn">幾乎沒有查證。</span>搶到了第一，但是每兩三則就有一則是錯的——讀者很快就不再相信你。' : t < 20 ? '多查這幾分鐘，錯誤少了一大半。最容易查到的錯（名字、數字、時間）大多在前十幾分鐘就能發現。' : t < 45 ? '<span class="ok">錯誤已經很少了。</span>再查下去，進步越來越有限。' : '非常謹慎。但消息已經是舊聞，讀者早就在別的地方看到了——包括別人發的錯誤版本。') +
        '<br>沒有一個點是完美的：太快會錯，太慢沒人看。好的媒體會<b>分開處理</b>：先發已經確認的部分，寫明「還在查證中」的部分，查到了再更新；錯了就公開更正。<br><span class="lab-note">曲線是說明用的示意，不是實際的統計。</span>';
    }
    var A = L.slider(root, '花幾分鐘查證', 0, 60, 1, 5, function (v) { return v + ' 分鐘'; }, upd);
    out = L.out(root); upd();
  });

  // ---- 第 9 章：查一則訊息 ----
  L.def('sift', function (root) {
    L.title(root, '手機跳出一則訊息。一步一步查查看');
    var ST = [
      ['一、停', '先不要轉。讀一遍，注意自己的感覺：有點慌、想趕快告訴家人。<b>這種「一定要馬上轉」的感覺，本身就是要停下來的訊號。</b>再看訊息本身：沒有日期、沒有連結、沒有說是哪個單位在哪裡公告的，還用了「緊急」「快轉」這種催促的字眼。'],
      ['二、查來源', '是誰傳給你的？阿姨。阿姨從哪裡看到的？「群組裡的人傳的。」那個人呢？不知道。——離事情至少三手以上，而且查不到最初是誰說的。訊息裡寫的「自來水公司公告」是它自己說的，不算來源。'],
      ['三、找別人怎麼說', '另開一個分頁，搜尋「停水」加上你住的城市。結果：自來水公司的官方網站上，只有一則公告——下星期二，某一個區的幾條街，因為換水管停水 8 小時。沒有任何「全市停水三天」的消息；主要的新聞媒體也都沒有報導。'],
      ['四、追到原始出處', '把訊息裡最特別的一句話貼去搜尋，找到查核單位的一篇說明：這則訊息兩年前就出現過，講的是另一個城市颱風後的搶修；後來有人把城市的名字換掉，又傳了一輪。']
    ], step = 0, msg = card(root), box = root.appendChild(h('div')), out, btn;
    msg.innerHTML = '<span style="color:#57606a">（虛構的訊息）</span><br><b>【緊急通知！！】</b>自來水公司公告：明天起全市停水三天！請大家趕快儲水，轉給你關心的人，快！';
    function upd() {
      clear(box);
      for (var i = 0; i < step; i++) { var d = h('div', { style: 'border-left:4px solid #0969da;padding:4px 0 4px 10px;margin:8px 0;line-height:1.7' }); d.innerHTML = '<b>' + ST[i][0] + '</b>　' + ST[i][1]; box.appendChild(d); }
      btn.textContent = step === 0 ? '開始查：第一步' : step < 4 ? '下一步：' + ST[step][0].slice(2) : '重來';
      out.innerHTML = step < 4 ? (step === 0 ? '你會直接轉給家人嗎？先照四個動作走一遍。' : '已經走了 ' + step + ' 步。') : '<b>判定：錯誤。</b>這是把舊的、別處的消息改頭換面再傳的。真實的情況是：某一區下星期二停水 8 小時。<br><span class="ok">整個過程不到五分鐘。</span>現在你可以回覆阿姨：「我查過了，這是舊的假消息，官方網站只有某區停水 8 小時的公告」，並附上連結。<br><span class="lab-note">回覆時針對訊息、不要責怪傳的人——他是出於關心才傳的。</span>';
    }
    btn = L.button(root, '', function () { step = step >= 4 ? 0 : step + 1; upd(); });
    root.appendChild(box); out = L.out(root); upd();
  });

  // ---- 第 10 章：傳，還是不傳 ----
  L.def('spread', function (root) {
    L.title(root, '每個人「先查再傳」，謠言會怎麼樣？');
    var fig = root.appendChild(h('div')), out;
    function upd() {
      var k = A.get(), p = B.get() / 100, q = C.get() / 100, R = k * p * (1 - q), pts = [[0, 1]], x = 1, tot = 1, i;
      for (i = 1; i <= 8; i++) { x = Math.min(x * R, 1e6); tot = Math.min(tot + x, 1e6); pts.push([i, Math.log(Math.max(1, x)) / Math.LN10]); }
      var ch = L.chart(480, 180, { xr: [0, 8], yr: [0, 6], xt: [[0, '0'], [4, '4'], [8, '第 8 輪']], yt: [[2, '100'], [4, '1 萬'], [6, '100 萬']], yl: '這一輪新看到的人' });
      ch.line(pts, 'c1'); clear(fig); fig.appendChild(ch.el);
      out.innerHTML = '每個看到的人，群組和好友裡有 <b>' + k + '</b> 個人會看到他的轉傳；看到的人有 <b>' + Math.round(p * 100) + '%</b> 會想轉；其中 <b>' + Math.round(q * 100) + '%</b> 會先查證，發現是假的就不轉。<br>所以平均一個人會讓 ' + k + ' × ' + p.toFixed(2) + ' × ' + (1 - q).toFixed(2) + ' ＝ <b>' + f1(R) + '</b> 個人接著轉。8 輪下來，一共大約 <b>' + (tot >= 1e6 ? '超過 100 萬' : num(tot)) + '</b> 人看到。<br>' +
        (R > 1.05 ? '<span class="warn">這個數字大於 1：每一輪都比上一輪多，越傳越廣。</span>' : R < 0.95 ? '<span class="ok">這個數字小於 1：每一輪都比上一輪少，謠言自己就熄了。</span>' : '剛好在 1 附近：不增不減。') +
        '把「先查證」的比例拉高看看，找出讓它從擴散變成熄滅的那個點。<br>不需要每個人都查——<b>只要夠多的人停下來，鏈子就斷了。</b>你就是那條鏈子上的一環。<br><span class="lab-note">縱軸每一格是 100 倍。這和傳染病的模型是同一種算法（《醫生怎麼想》第 12 章）。</span>';
    }
    var A = L.slider(root, '每次轉傳有幾個人看到', 2, 30, 1, 10, function (v) { return v + ' 人'; }, upd), B = L.slider(root, '看到的人想轉的比例', 5, 60, 5, 30, function (v) { return v + '%'; }, upd), C = L.slider(root, '轉之前先查證的比例', 0, 95, 5, 0, function (v) { return v + '%'; }, upd);
    out = L.out(root); upd();
  });

  // ---- 第 11 章：這是哪一招 ----
  L.def('tricks', function (root) {
    L.title(root, '這句廣告詞（都是編的），用的是哪一招？');
    quiz(root, [
      ['「限時三小時！錯過今天，再等一年！」', 0, '製造「再不行動就來不及」的緊張感——<b>訴諸恐懼</b>（怕錯過）。真的只有今天嗎？明天再看一次就知道了。'],
      ['「知名歌手某某也愛用的洗髮精。」', 1, '<b>訴諸名人</b>。他是歌手，不是頭髮的專家；而且他是收了錢才說的。'],
      ['「全台熱銷百萬瓶，大家都說讚！」', 2, '<b>大家都這樣</b>。很多人買不代表它適合你，也不代表它有效；「大家都說讚」是誰說的？'],
      ['「你要給孩子最好的，還是隨便就好？」', 3, '<b>只給兩個選項</b>。不買這個產品不等於「隨便」，中間還有很多選擇。'],
      ['「說我們產品不好的人，都是沒用過的酸民。」', 4, '<b>攻擊說話的人</b>。沒有回答「產品到底好不好」，只是貶低批評的人。'],
      ['「王太太用了三天，皺紋全部不見了！」', 5, '<b>以偏概全</b>。一個人的例子（還不知道是不是真的）不能代表所有人；沒有說有多少人用了沒效。'],
      ['「九成的牙醫推薦。」（小字：受訪牙醫 10 人）', 1, '<b>訴諸權威</b>，再加上一個很小的樣本。問了誰？怎麼問的？「推薦」是和什麼比？'],
      ['「不想被同學笑，就快換新手機。」', 0, '<b>訴諸恐懼</b>（怕被排擠），同時也在暗示「大家都有」。']
    ], ['訴諸恐懼', '訴諸名人或權威', '大家都這樣', '只給兩個選項', '攻擊說話的人', '以偏概全'], '先說出它想讓你有什麼感覺，再選是哪一招。', '有些句子同時用了兩三招，選最明顯的那一個。認得出招式，它對你的效果就小了一半。');
  });

  // ---- 第 12 章：哪個問題問得好 ----
  L.def('questions', function (root) {
    L.title(root, '採訪時，哪一個問題比較好？');
    quiz(root, [
      ['採訪剛贏得科展的同學。<br>甲：「你很開心嗎？」<br>乙：「知道得獎的那一刻，你在做什麼？心裡想到什麼？」', 1, '甲只能回答「開心」。乙是<b>開放的問題</b>，請他說一個具體的時刻，會得到有畫面、可以引述的回答。'],
      ['採訪負責午餐的營養師。<br>甲：「大家都覺得午餐很難吃，你不覺得該檢討嗎？」<br>乙：「我們的調查裡，有 60% 的同學說青菜常常剩下。你怎麼看這個結果？」', 1, '甲是<b>誘導而且帶有指責</b>的問題，「大家都覺得」也沒有根據。乙先給出具體的事實，再請對方回應。'],
      ['採訪校長關於新的圖書館。<br>甲：「新圖書館什麼時候開放、花了多少錢、為什麼要蓋、以後誰來管理？」<br>乙：「新圖書館預計什麼時候開放？」', 1, '甲一次問了四件事，對方通常只回答最後一個或最好答的那一個。<b>一次只問一件事</b>，其他的一個一個接著問。'],
      ['對方回答：「我們會盡快處理。」<br>甲：（寫下來，換下一題。）<br>乙：「『盡快』大概是什麼時候？下個月以前嗎？」', 1, '乙是<b>追問</b>。模糊的回答要追到具體：什麼時候、多少、是誰。採訪最有價值的內容常常來自第二個、第三個問題。'],
      ['採訪之前。<br>甲：直接去，想到什麼問什麼。<br>乙：先查資料，列出最重要的五個問題，把網路上查得到的事實先查好。', 1, '乙。<b>查得到的事不要拿去問</b>（「請問貴校有幾個班？」），把對方的時間留給只有他能回答的問題。'],
      ['想確認一件有爭議的事。<br>甲：「這件事是真的嗎？」<br>乙：「你是親眼看到的，還是聽別人說的？當時還有誰在場？」', 1, '乙在問<b>他是怎麼知道的</b>。這決定了他是一手還是二手的來源，也讓你知道接下來該去找誰查證。']
    ], ['甲', '乙'], '先想想：哪一個問題會得到比較有用的回答？', '好的問題：開放、具體、一次一件事、不預設答案；聽完要追問。');
  });
})();
