// 《規則是誰訂的》的互動元件。底層在 theme/lab-core.js。
(function () {
  var L = Lab, h = L.h, s = L.s;
  var RED = '#d1242f', GRN = '#1a7f37', BLU = '#0969da', GRY = '#8b949e';
  function clear(e) { while (e.firstChild) e.removeChild(e.firstChild); }
  function f1(v) { var t = Math.abs(v) >= 100 ? String(Math.round(v)) : v.toFixed(1); return t.indexOf('.') >= 0 ? t.replace(/\.?0+$/, '') : t; }
  function money(v) { return String(Math.round(v)).replace(/\B(?=(\d{3})+(?!\d))/g, ','); }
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
  // 單選，一開始什麼都沒選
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

  // ---- 第 1 章：共用的魚池 ----
  L.def('commons', function (root) {
    L.title(root, '四個人共用一個魚池：每人抓幾條，魚才不會被抓光？');
    var fig = root.appendChild(h('div')), mode = 0, out;
    function run(want, m) {
      var st = 40, pts = [[0, 40]], got = [0, 0, 0, 0], dead = 0;
      for (var r = 1; r <= 10; r++) {
        var w = [want, want, want, want];
        if (m >= 1) w = w.map(function (x) { return Math.min(x, 3); });
        if (m === 2) w[3] = 6;
        var tot = w[0] + w[1] + w[2] + w[3], k = tot > st ? st / tot : 1;
        for (var i = 0; i < 4; i++) got[i] += w[i] * k;
        st = Math.min(40, (st - tot * k) * 1.5); if (st < 0.5) { st = 0; if (!dead) dead = r; }
        pts.push([r, st]);
      }
      return { pts: pts, got: got, dead: dead };
    }
    function upd() {
      var want = A.get(), R = run(want, mode), ch = L.chart(480, 190, { xr: [0, 10], yr: [0, 44], xt: [[0, '0'], [5, '5'], [10, '10']], xl: '回合', yt: [[20, '20'], [40, '40 條']], yl: '池子裡的魚' });
      ch.line(R.pts, 'c1'); clear(fig); fig.appendChild(ch.el);
      var t = '池子裡最多 40 條魚。每回合大家抓完之後，剩下的魚會多出一半（最多回到 40）。<br>';
      t += mode === 0 ? '每個人都抓 <b>' + want + '</b> 條。' : mode === 1 ? '規定每人最多 3 條' + (want > 3 ? '（你想抓 ' + want + ' 條，但只能抓 3 條）' : '') + '。' : '規定每人最多 3 條，但是<b>第四個人偷偷抓 6 條</b>，沒有人管。';
      t += '<br>10 回合下來，守規矩的人每人一共抓到 <b>' + f1(R.got[0]) + '</b> 條' + (mode === 2 ? '，偷抓的人抓到 <b>' + f1(R.got[3]) + '</b> 條' : '') + '。';
      t += R.dead ? '<span class="warn">魚在第 ' + R.dead + ' 回合被抓光了，之後誰都沒得抓。</span>' : R.pts[10][1] < 39 ? '<span class="warn">魚越來越少，再下去會抓光。</span>' : '<span class="ok">魚一直都在，可以永遠抓下去。</span>';
      t += '<br>' + (mode === 0 ? (want <= 3 ? '每人不超過 3 條，池子撐得住。但是沒有規則的時候，你怎麼知道別人不會多抓？' : '每個人多抓一點，對自己都是划算的；但是大家都這樣做，池子就垮了，<b>每個人最後抓到的反而比守規矩時的 30 條少</b>。這就是需要規則的原因。') : mode === 1 ? '有了規則，每個人都少抓一點，結果每個人最後得到的都比較多。規則不是只在限制你——它也在保護你不被別人拖垮。' : '只要有一個人不守規則又沒有後果，池子還是會慢慢垮掉，而且守規矩的人吃虧最多。<b>規則還需要有人執行。</b>');
      out.innerHTML = t;
    }
    var A = L.slider(root, '每個人想抓幾條', 1, 8, 1, 5, function (v) { return v + ' 條'; }, upd);
    L.pick(root, ['沒有規則', '規定每人最多 3 條', '有規定，但有人偷抓'], 0, function (i) { mode = i; upd(); });
    out = L.out(root); upd();
  });

  // ---- 第 2 章：這是哪一層的規定 ----
  L.def('levels', function (root) {
    L.title(root, '這條規定，是哪一個層級的？');
    var Q = [
      ['「人民有言論、講學、著作及出版之自由。」', 0, '這是<b>憲法</b>的條文。憲法規定人民的基本權利和政府的組成，是最高的規則。'],
      ['「滿十八歲為成年。」', 1, '這是<b>法律</b>（民法）。由立法院三讀通過、總統公布。'],
      ['駕照筆試要考幾題、幾分及格的詳細規定', 2, '這類細節由主管的行政機關依法律的授權訂定，屬於<b>命令</b>（常叫做「辦法」「規則」「細則」）。'],
      ['某個城市規定：公園裡遛狗要繫牽繩', 3, '這是<b>地方的自治法規</b>（自治條例等）。由地方的議會和政府訂定，只在那個縣市適用，而且不能牴觸中央的法律。'],
      ['「上課要舉手才能發言。」', 4, '這是<b>班級自己的規則</b>，不是國家的法律。團體可以訂自己的規則，但不能違反法律（例如不能規定體罰）。'],
      ['「著作財產權存續於著作人之生存期間及其死亡後五十年。」', 1, '這是<b>法律</b>（著作權法）。影響人民權利的重要事項，要用立法院通過的法律來規定。'],
      ['餐廳貼的「本店不收千元大鈔」', 4, '這是<b>店家自己的規定</b>，是它和客人之間約定的一部分，不是法律。它能不能這樣規定，還要看有沒有違反法律。']
    ], LV = ['憲法', '法律', '命令', '地方的自治法規', '不是國家的法律'], qi = 0, score = 0, done = 0, box = card(root), ch, out;
    function show() { box.innerHTML = '<b>第 ' + (qi + 1) + ' 題／共 ' + Q.length + ' 題</b><br>' + Q[qi][0]; ch.reset(); out.innerHTML = '選一個層級。'; done = 0; }
    ch = choose(root, LV, function (i) {
      var ok = i === Q[qi][1]; if (!done && ok) score++; done = 1;
      out.innerHTML = (ok ? '<span class="ok">對。</span>' : '<span class="warn">不是「' + LV[i] + '」。</span>') + Q[qi][2] + '<br>目前答對 <b>' + score + '</b> 題。<br><span class="lab-note">層級越高，效力越高：命令不能牴觸法律，法律不能牴觸憲法。</span>';
    });
    L.button(root, '下一題', function () { qi = (qi + 1) % Q.length; if (qi === 0) score = 0; show(); });
    out = L.out(root); show();
  });

  // ---- 第 3 章：這個限制合理嗎 ----
  L.def('prop', function (root) {
    L.title(root, '這個限制合理嗎？用四個問題檢查');
    var C = [
      ['為了防止考試作弊，考試時手機要關機、收進書包。', 4, ['防止作弊，目的正當。', '手機收起來，就不能用它作弊，有用。', '只在考試的那段時間、只是收起來，已經很溫和了。', '不方便很小，換來考試公平，划得來。']],
      ['為了防止考試作弊，老師要檢查每個人手機裡的訊息和相簿。', 2, ['防止作弊，目的正當。', '也許能發現有人事先存了答案，算是有一點用。', '有更溫和的方法：把手機收起來就可以了，不需要看裡面的內容。', '（前一關已經沒通過。）翻看私人的訊息和照片，對隱私的傷害很大。']],
      ['為了讓全班成績進步，規定每個人的頭髮不能超過耳朵。', 1, ['讓成績進步，目的正當。', '頭髮的長度和成績沒有關係，這個手段達不到目的。', '（前一關已經沒通過。）', '（前一關已經沒通過。）']],
      ['因為幹部不喜歡某一位同學，規定他不能參加班會。', 0, ['「不喜歡某個人」不是正當的目的。第一關就沒通過。', '（前一關已經沒通過。）', '（前一關已經沒通過。）', '（前一關已經沒通過。）']],
      ['為了讓走廊安靜，下課時間全班都不准離開座位。', 2, ['讓走廊安靜、不吵到別班，目的正當。', '大家都不出去，走廊確實會安靜，有用。', '有更溫和的方法：禁止在走廊奔跑和大叫就可以了。', '（前一關已經沒通過。）不能上廁所、不能活動，代價也太大。']]
    ], QS = ['一、目的正當嗎？', '二、手段有用嗎？', '三、有沒有更溫和的方法？', '四、划得來嗎？'], ci = 0, box = card(root), ch, out;
    function show() { box.innerHTML = '<b>規定：</b>' + C[ci][0] + '<br><span style="color:#57606a">你覺得它會卡在哪一關？</span>'; ch.reset(); out.innerHTML = '先猜，再看分析。'; }
    L.pick(root, ['考試收手機', '檢查手機內容', '頭髮和成績', '不准參加班會', '下課不准離座'], 0, function (i) { ci = i; show(); });
    ch = choose(root, ['第一關', '第二關', '第三關', '第四關', '四關都通過'], function (g) {
      var f = C[ci][1], t = (g === f ? '<span class="ok">和參考的看法一樣。</span>' : '<span class="warn">參考的看法是：' + (f === 4 ? '四關都通過' : '卡在第' + '一二三四'.charAt(f) + '關') + '。</span>') + '<br>';
      QS.forEach(function (q, i) { t += (f === 4 || i < f ? '✓ ' : i === f ? '✗ ' : '— ') + '<b>' + q + '</b>' + C[ci][2][i] + '<br>'; });
      out.innerHTML = t + '<span class="lab-note">這四個問題是法律上「比例原則」的白話版。真實的案件裡，每一關都可能有不同的看法——重點是把理由一關一關說清楚，而不是只說「我覺得不合理」。</span>';
    });
    out = L.out(root); show();
  });

  // ---- 第 4 章：這個契約算數嗎 ----
  L.def('contract', function (root) {
    L.title(root, '幾歲、買什麼、爸媽知不知道：這個買賣算數嗎？');
    var item = 0, par = 0, out;
    function upd() {
      var a = A.get(), t = '<b>' + a + ' 歲</b>的人，自己去買' + ['一枝 15 元的筆', '3,000 元的遊戲點數', '一支 30,000 元的手機'][item] + '。';
      if (a < 7) t += '<br>未滿 7 歲是<b>無行為能力</b>：<span class="warn">他自己做的買賣在法律上不算數</span>，要由法定代理人（通常是父母）替他做。<br><span class="lab-note">生活中小小孩拿錢去買東西，通常被看成是在幫父母「跑腿傳話」——真正做決定的是父母。</span>';
      else if (a >= 18) t += '<br>滿 18 歲是<b>完全行為能力</b>：<span class="ok">買賣有效</span>，不需要任何人同意——後果也是自己負責，不能因為後悔就說不算。';
      else {
        t += '<br>7 歲到未滿 18 歲是<b>限制行為能力</b>。';
        if (item === 0) t += '<span class="ok">有效。</span>買筆是這個年紀日常生活需要的事，不必每次都問父母。';
        else t += '這不是日常生活必需的小東西，原則上要法定代理人同意。' + [
          '父母<b>事先同意</b>了：<span class="ok">有效。</span>',
          '父母<b>還不知道</b>：<span class="warn">效力未定</span>——暫時懸著，要等父母表示。店家可以請父母在期限內回答要不要承認。',
          '父母<b>事後承認</b>：<span class="ok">變成有效</span>，而且從一開始就有效。',
          '父母<b>事後拒絕</b>：<span class="warn">確定不算數</span>。東西還給店家，錢還給買的人。'][par] +
          '<br><span class="lab-note">如果未成年人用假的證件或謊報年齡，讓對方相信他已經成年，法律就不再保護他，買賣有效。</span>';
      }
      out.innerHTML = t + '<br><span class="lab-note">依民法的規定簡化說明；實際的個案還要看具體情況。</span>';
    }
    var A = L.slider(root, '年齡', 5, 20, 1, 12, function (v) { return v + ' 歲'; }, upd);
    L.pick(root, ['15 元的筆', '3,000 元遊戲點數', '30,000 元手機'], 0, function (i) { item = i; upd(); });
    L.pick(root, ['父母事先同意', '父母還不知道', '父母事後承認', '父母事後拒絕'], 0, function (i) { par = i; upd(); });
    out = L.out(root); upd();
  });

  // ---- 第 5 章：兩邊都有疏忽 ----
  L.def('fault', function (root) {
    L.title(root, '兩邊都有疏忽的時候，賠多少？');
    var fig = root.appendChild(h('div', { style: 'display:flex;height:40px;border:1.5px solid #1f2328;border-radius:6px;overflow:hidden;margin:8px 0;font-weight:700;font-size:13px;color:#1f2328' })), out;
    function upd() {
      var d = A.get(), p = B.get(), pay = d * (100 - p) / 100;
      clear(fig);
      if (p < 100) fig.appendChild(h('div', { style: 'flex:' + (100 - p) + ';background:#ffd8d3;display:flex;align-items:center;justify-content:center;overflow:hidden;white-space:nowrap', text: (100 - p) >= 25 ? '對方賠 ' + money(pay) : '' }));
      if (p > 0) fig.appendChild(h('div', { style: 'flex:' + p + ';background:#fff8c5;display:flex;align-items:center;justify-content:center;overflow:hidden;white-space:nowrap', text: p >= 25 ? '自己負擔 ' + money(d - pay) : '' }));
      out.innerHTML = '損害一共 <b>' + money(d) + '</b> 元。受害的人自己的疏忽佔 <b>' + p + '%</b>。<br>對方要賠：' + money(d) + ' × ' + (100 - p) + '% ＝ <b>' + money(pay) + '</b> 元；受害的人自己負擔 <b>' + money(d - pay) + '</b> 元。<br>' +
        (p === 0 ? '受害的人完全沒有疏忽，對方賠全部。' : p === 100 ? '<span class="warn">如果損害完全是自己的疏忽造成的，就沒有人需要賠。</span>' : p >= 50 ? '受害的人自己的疏忽佔了一半以上，能拿到的賠償就少很多。' : '受害的人自己也有不小心的地方，所以賠償打了折。') +
        '<br><span class="lab-note">這叫「與有過失」。實際的比例沒有公式，是法院看每個案子的情況決定的：誰比較能預見危險、誰比較容易避免。</span>';
    }
    var A = L.slider(root, '損害的金額', 500, 20000, 500, 2000, function (v) { return money(v) + ' 元'; }, upd), B = L.slider(root, '受害的人自己的疏忽佔多少', 0, 100, 10, 30, function (v) { return v + '%'; }, upd);
    out = L.out(root); upd();
  });

  // ---- 第 6 章：三關 ----
  L.def('crime', function (root) {
    L.title(root, '這是不是犯罪？過三關看看');
    var C = [
      ['一個大人趁店員不注意，把架上的手機放進口袋帶走。', 0, ['拿走別人的東西、想佔為己有：符合竊盜罪的條件。', '沒有任何正當的理由。', '成年人，精神狀態正常：可以被責怪。'], '三關都成立，是犯罪。'],
      ['有人拿刀要搶小琪的包包，小琪用力把他推開逃走，對方跌倒擦傷。', 2, ['把人推倒受傷：表面上符合傷害的條件。', '這是面對正在發生的不法侵害、為了保護自己所做的反擊，而且沒有過當：<b>正當防衛</b>，不違法。', '（不用再看。）'], '有正當的理由，不是犯罪。'],
      ['13 歲的學生偷了同學的遊戲機。', 3, ['拿走別人的東西、想佔為己有：符合竊盜的條件。', '沒有正當的理由。', '未滿 14 歲，刑法規定<b>不罰</b>。'], '不會受到刑罰。但是事情沒有結束：因為他滿 12 歲，會由少年法庭依少年事件處理法來處理，可能有輔導或保護處分；遊戲機要還，造成的損害要賠，父母通常要一起負責。'],
      ['阿明向朋友借了腳踏車，說好週末還，結果忘了，放了一個月。', 1, ['竊盜和侵占都需要「想把東西變成自己的」。阿明只是忘了還，沒有這個意思：<b>第一關就不成立</b>。', '（不用再看。）', '（不用再看。）'], '不是犯罪。但這仍然是民事的問題：他要把車還回去，車子如果因此壞了或朋友因此有損失，要賠。'],
      ['路邊的車子起火，裡面困著一個小孩。路過的人打破車窗把小孩抱出來。', 2, ['打破別人的車窗：表面上符合毀損的條件。', '為了救一條命這個更重要的利益，不得已才破壞車窗：<b>緊急避難</b>，不違法。', '（不用再看。）'], '有正當的理由，不是犯罪。']
    ], QS = ['第一關：法律有沒有寫？', '第二關：有沒有正當的理由？', '第三關：這個人可以被責怪嗎？'], AN = ['是犯罪', '不是：第一關就不成立', '不是：有正當的理由', '不罰：這個人不能被責怪'], ci = 0, box = card(root), ch, out;
    function show() { box.innerHTML = '<b>案例（虛構）：</b>' + C[ci][0]; ch.reset(); out.innerHTML = '先猜結果，再看三關的分析。'; }
    L.pick(root, ['拿走手機', '推開搶匪', '13 歲偷東西', '忘了還車', '破窗救人'], 0, function (i) { ci = i; show(); });
    ch = choose(root, AN, function (g) {
      var f = C[ci][1], t = (g === f ? '<span class="ok">和分析的結果一樣。</span>' : '<span class="warn">分析的結果是：「' + AN[f] + '」。</span>') + '<br>';
      QS.forEach(function (q, i) { t += '<b>' + q + '</b>' + C[ci][2][i] + '<br>'; });
      out.innerHTML = t + '<b>結論：</b>' + C[ci][3] + '<br><span class="lab-note">這是簡化的教學例子。真實的案件要由檢察官和法院依證據判斷；年齡等規定以最新的法律為準。</span>';
    });
    out = L.out(root); show();
  });

  // ---- 第 7 章：法庭裡的人 ----
  L.def('court', function (root) {
    L.title(root, '法庭裡的每個位子：點一下，看他做什麼');
    var R = [
      ['法官', 150, 14, 180, 40, '#ffd8d3', '主持審判，聽兩邊的說法，看證據，最後決定事實是什麼、法律怎麼用，並且<b>寫出理由</b>。法官要中立：和案件有關係（例如是當事人的親戚）就必須退出，叫「迴避」。法官依法律獨立審判，不聽任何人的指揮。'],
      ['國民法官', 346, 14, 110, 40, '#ffd8d3', '在某些重大的刑事案件，從年滿 23 歲的一般國民裡<b>隨機抽選 6 位</b>，和 3 位法官坐在一起，全程聽審、一起討論、一起表決有沒有罪和處罰多重。案件結束，任務就結束。'],
      ['書記官', 24, 14, 110, 40, '#f6f8fa', '把法庭上每個人說的話記錄下來，做成筆錄。之後上訴或有爭議時，筆錄就是「當時發生了什麼」的依據。'],
      ['檢察官', 24, 86, 130, 44, '#ddf4ff', '刑事案件裡<b>代表國家</b>追訴犯罪的人。負責偵查、決定要不要起訴，並且在法庭上提出證據，<b>證明被告有罪</b>。證明的責任在檢察官，不在被告。'],
      ['證人', 190, 90, 100, 36, '#fff8c5', '把自己親眼看到、親耳聽到的事說出來。證人要具結（保證說實話），故意說謊可能構成偽證罪。兩邊都可以問證人問題。'],
      ['被告', 326, 76, 130, 30, '#dafbe1', '被檢察官起訴的人。在判決確定有罪之前，<b>被推定是無罪的</b>。被告可以保持沉默，不必證明自己沒做。'],
      ['辯護人', 326, 110, 130, 30, '#dafbe1', '幫助被告的律師。他的工作是確保被告的權利被尊重、檢察官的證據被好好檢驗——即使被告真的做了，也有權得到公平的程序。請不起律師的人，某些情況可以由國家指派或申請法律扶助。'],
      ['旁聽的人', 130, 176, 220, 34, '#ecdcff', '審判原則上是公開的，任何人都可以進來聽（要守秩序、不能錄音錄影）。公開讓大家可以監督法院，這本身就是一種保障。少年事件、涉及隱私的案件等例外不公開。']
    ], sel = 0, fig = root.appendChild(L.svg(480, 222)), out;
    function draw() {
      clear(fig);
      fig.appendChild(s('rect', { x: 4, y: 4, width: 472, height: 214, rx: 10, fill: '#fff', stroke: '#8b949e', 'stroke-width': 1.5 }));
      fig.appendChild(s('line', { x1: 20, y1: 160, x2: 460, y2: 160, stroke: '#8b949e', 'stroke-width': 1.5, 'stroke-dasharray': '6 4' }));
      R.forEach(function (r, i) {
        var g = s('g', { role: 'button', tabindex: 0, 'aria-label': r[0], style: 'cursor:pointer' }, s('rect', { x: r[1], y: r[2], width: r[3], height: r[4], rx: 7, fill: r[5], stroke: i === sel ? RED : '#1f2328', 'stroke-width': i === sel ? 3.5 : 1.5 }), s('text', { x: r[1] + r[3] / 2, y: r[2] + r[4] / 2 + 5, 'text-anchor': 'middle', 'class': 'sm b', fill: '#1f2328', 'pointer-events': 'none', text: r[0] }));
        g.addEventListener('click', function () { sel = i; draw(); });
        fig.appendChild(g);
      });
      out.innerHTML = '<b>' + R[sel][0] + '</b>：' + R[sel][6] + '<br><span class="lab-note">示意圖，以刑事法庭為例；實際的座位依法庭而不同。</span>';
    }
    out = L.out(root); draw();
  });

  // ---- 第 8 章：目擊者的記憶 ----
  L.def('memory', function (root) {
    L.title(root, '你是目擊者：看 5 秒，然後回答問題');
    var fig = root.appendChild(L.svg(480, 220)), box = root.appendChild(h('div')), out, ans = [], timer = null;
    var Q = [['跑步的人穿什麼顏色的上衣？', ['紅色', '藍色', '綠色'], 1], ['路邊那輛車是什麼顏色？', ['白色', '紅色', '黑色'], 1], ['牆上的時鐘指著幾點？', ['3 點', '6 點', '9 點'], 0], ['跑步的人戴的帽子是什麼顏色？', ['黑色', '白色', '他沒有戴帽子'], 2], ['他手上的袋子是什麼顏色？', ['黃色', '咖啡色', '他手上沒有袋子'], 0]];
    function scene() {
      clear(fig);
      L.add(fig, [s('rect', { x: 0, y: 0, width: 480, height: 220, fill: '#eaf6ff' }), s('rect', { x: 0, y: 170, width: 480, height: 50, fill: '#d0d7de' }),
        s('rect', { x: 20, y: 40, width: 150, height: 130, fill: '#f6e3c5', stroke: '#1f2328', 'stroke-width': 1.5 }), s('rect', { x: 36, y: 52, width: 118, height: 26, fill: '#fff', stroke: '#1f2328' }), L.txt(95, 71, '書　店', 'middle', 'b'),
        s('rect', { x: 60, y: 110, width: 40, height: 60, fill: '#8c6a43' }),
        s('circle', { cx: 210, cy: 46, r: 20, fill: '#fff', stroke: '#1f2328', 'stroke-width': 2 }), s('line', { x1: 210, y1: 46, x2: 210, y2: 31, stroke: '#1f2328', 'stroke-width': 2 }), s('line', { x1: 210, y1: 46, x2: 222, y2: 46, stroke: '#1f2328', 'stroke-width': 3 }),
        s('rect', { x: 330, y: 136, width: 120, height: 32, rx: 8, fill: '#d1242f' }), s('rect', { x: 352, y: 116, width: 70, height: 24, rx: 6, fill: '#d1242f' }), s('circle', { cx: 356, cy: 170, r: 11, fill: '#1f2328' }), s('circle', { cx: 426, cy: 170, r: 11, fill: '#1f2328' }),
        s('circle', { cx: 262, cy: 96, r: 11, fill: '#f2c9a0', stroke: '#1f2328' }), s('rect', { x: 250, y: 108, width: 24, height: 34, rx: 4, fill: '#0969da' }), s('line', { x1: 256, y1: 142, x2: 244, y2: 170, stroke: '#1f2328', 'stroke-width': 4 }), s('line', { x1: 268, y1: 142, x2: 284, y2: 166, stroke: '#1f2328', 'stroke-width': 4 }), s('line', { x1: 274, y1: 114, x2: 294, y2: 126, stroke: '#1f2328', 'stroke-width': 3 }), s('rect', { x: 290, y: 124, width: 16, height: 18, rx: 2, fill: '#e5a50a', stroke: '#1f2328' }),
        s('ellipse', { cx: 196, cy: 160, rx: 14, ry: 8, fill: '#fff', stroke: '#1f2328' }), s('circle', { cx: 182, cy: 152, r: 6, fill: '#fff', stroke: '#1f2328' })]);
    }
    function blank(t) { clear(fig); L.add(fig, [s('rect', { x: 0, y: 0, width: 480, height: 220, fill: '#f6f8fa', stroke: '#d0d7de' }), L.txt(240, 114, t, 'middle', 'b')]); }
    function ask() {
      blank('畫面收起來了。憑記憶回答：'); clear(box); ans = [];
      Q.forEach(function (q, i) { box.appendChild(h('div', { style: 'margin:8px 0 2px;font-weight:700', text: (i + 1) + '. ' + q[0] })); choose(box, q[1], function (k) { ans[i] = k; check(); }); });
      out.innerHTML = '五題都答完，就會顯示結果。';
    }
    function check() {
      for (var i = 0; i < Q.length; i++) if (ans[i] === undefined) return;
      var ok = 0, t = ''; Q.forEach(function (q, i) { if (ans[i] === q[2]) ok++; t += (ans[i] === q[2] ? '✓ ' : '✗ ') + q[0] + ' 正確答案：<b>' + q[1][q[2]] + '</b><br>'; });
      scene();
      out.innerHTML = '答對 <b>' + ok + '／' + Q.length + '</b> 題。<br>' + t + (ans[3] !== 2 ? '<span class="warn">第 4 題是陷阱：他根本沒有戴帽子。</span>但是問題問的是「帽子是什麼顏色」，把「有帽子」當成了前提，很多人就順著選了一個顏色。這叫<b>誘導性的問題</b>。' : '<span class="ok">第 4 題是陷阱，你沒有上當。</span>問題把「他有戴帽子」當成前提，很多人會順著選一個顏色。') +
        '<br>你剛剛是專心看、知道等一下要考的。真實的目擊者是突然遇到、很緊張、過了幾天甚至幾個月才被問。記憶不是錄影機：它會漏，也會被後來聽到的話改寫。<br><span class="lab-note">所以法庭上不能只憑「我親眼看到」就定案，問證人的方式也有規則。</span>';
    }
    L.button(root, '開始：看 5 秒', function () {
      if (timer) clearTimeout(timer); clear(box); scene(); out.innerHTML = '仔細看……';
      timer = setTimeout(ask, 5000);
    });
    root.appendChild(box); out = L.out(root); blank('按「開始」，畫面會出現 5 秒'); out.innerHTML = '準備好了就按「開始」。';
  });

  // ---- 第 9 章：我切你選 ----
  L.def('cake', function (root) {
    L.title(root, '分蛋糕的程序：誰切、誰先選？');
    var mode = 0, fig = root.appendChild(h('div', { style: 'display:flex;height:54px;border:1.5px solid #1f2328;border-radius:8px;overflow:hidden;margin:8px 0;font-weight:700;font-size:13px;color:#1f2328' })), out;
    function upd() {
      var x = A.get(), big = Math.max(x, 100 - x), small = 100 - big, a = mode === 0 ? small : big, b = 100 - a;
      clear(fig);
      var leftA = (mode === 0) === (x <= 50);   // 左邊那塊歸甲？
      fig.appendChild(h('div', { style: 'flex:' + x + ';background:' + (leftA ? '#ddf4ff' : '#dafbe1') + ';display:flex;align-items:center;justify-content:center;border-right:2px dashed #d1242f;white-space:nowrap;overflow:hidden', text: (leftA ? '甲 ' : '乙 ') + x + '%' }));
      fig.appendChild(h('div', { style: 'flex:' + (100 - x) + ';background:' + (leftA ? '#dafbe1' : '#ddf4ff') + ';display:flex;align-items:center;justify-content:center;white-space:nowrap;overflow:hidden', text: (leftA ? '乙 ' : '甲 ') + (100 - x) + '%' }));
      out.innerHTML = '甲把蛋糕切成 <b>' + x + '%</b> 和 <b>' + (100 - x) + '%</b>。' + (mode === 0 ? '乙先選，當然挑大的那塊。' : '甲自己先選，當然挑大的那塊。') + '<br>結果：甲得到 <b>' + a + '%</b>，乙得到 <b>' + b + '%</b>。<br>' +
        (mode === 0 ? (x === 50 ? '<span class="ok">甲切得剛好一半，兩個人一樣多。</span>這就是甲能得到的最好結果。' : '甲切得不平均，吃虧的是自己。<b>把滑桿拉到 50%</b>：那是甲最好的切法。') + '<br>「我切、你先選」這個程序，不需要裁判、不需要甲是好人——它讓甲<b>為了自己的好處</b>，自動切得公平。' : '<span class="warn">甲切完又自己先選，他切得越歪，自己拿得越多。</span>乙只能指望甲是個好人。<br>同一個人既決定怎麼分、又先拿自己的那一份——這就是「當自己案件的法官」。') +
        '<br><span class="lab-note">好的程序不是靠人的善意，而是把規則設計成：就算每個人都只為自己想，結果也公平。</span>';
    }
    var A = L.slider(root, '甲切在哪裡', 10, 90, 5, 70, function (v) { return v + '%'; }, upd);
    L.pick(root, ['甲切，乙先選', '甲切，甲自己先選'], 0, function (i) { mode = i; upd(); });
    out = L.out(root); upd();
  });

  // ---- 第 10 章：發文之前 ----
  L.def('post', function (root) {
    L.title(root, '按下「發布」之前：這則貼文裡有什麼？');
    var out, LB = ['有別人的臉或聲音', '那個人同意我貼', '用了別人的圖、影片或音樂', '有授權，或只是引用一小段並註明出處', '寫了別人的姓名、學校、電話或住址', '內容是在罵人、取笑人', '內容是聽來的、沒有查證'];
    function upd(st) {
      var t = [], n = 0;
      if (st[0] && !st[1]) { n++; t.push('<span class="warn">肖像和隱私：</span>別人的臉和聲音屬於他自己。沒有得到同意就公開，可能侵害他的肖像權和隱私；對方是未成年人時更要小心。<b>先問他。</b>'); }
      else if (st[0]) t.push('<span class="ok">有別人的臉，而且他同意了。</span>同意的是「這一張、貼在這裡」——以後他要你刪，就刪。');
      if (st[2] && !st[3]) { n++; t.push('<span class="warn">著作權：</span>別人的圖、影片、音樂，原則上要得到同意才能用。「網路上找得到」「我有註明來源」「我沒有賺錢」都不等於可以用。找有開放授權的素材，或自己做。'); }
      else if (st[2]) t.push('<span class="ok">用了別人的作品，但有授權或是合理的引用。</span>記得照授權的條件標示作者和來源。');
      if (st[4]) { n++; t.push('<span class="warn">個人資料：</span>把別人的姓名加上學校、電話、住址放在一起公開，別人就找得到他本人。這可能違反個人資料保護的法律，也可能讓他遇到危險。<b>拿掉。</b>'); }
      if (st[5]) { n++; t.push('<span class="warn">名譽：</span>公開罵人或取笑人，可能構成公然侮辱；對方可以要求賠償和道歉。很多人一起做就是網路霸凌。「開玩笑的」不是理由。'); }
      if (st[6]) { n++; t.push('<span class="warn">沒有查證：</span>把沒有根據、會傷害別人名譽的事說成事實並散布出去，可能構成誹謗。轉貼的人也要負責，不是只有第一個寫的人。'); }
      out.innerHTML = (n === 0 ? '<span class="ok">目前看不出明顯的問題。</span>' : '這則貼文有 <b>' + n + '</b> 個地方要先處理：') + '<br>' + t.join('<br>') + (t.length ? '<br>' : '') +
        '最後再問自己一題：<b>如果這則貼文明天被印出來貼在學校的公佈欄，上面的每一個人（包括我自己）都可以接受嗎？</b><br><span class="lab-note">網路上的東西發出去就很難收回：別人可以截圖、轉傳，刪掉自己的那一則並不會讓它消失。這裡只是提醒常見的問題，不是法律意見。</span>';
    }
    var st = toggles(root, LB, [true, false, false, false, false, false, false], upd);
    out = L.out(root); upd(st);
  });

  // ---- 第 11 章：公園內禁止車輛 ----
  L.def('park', function (root) {
    L.title(root, '「公園內禁止車輛進入」：哪些東西不能進？');
    var IT = [['汽車', [0, 0, 0], '怎麼解釋都不能進。這是規定的核心。'], ['腳踏車', [0, 0, 1], '字面上是「車」。如果目的是行人的安全，快速的腳踏車有危險；如果目的是安靜和空氣，它沒有問題。'], ['電動滑板車', [0, 0, 1], '訂規定的時候可能還沒有這種東西。字面上有「車」字；速度快，對行人有危險；但它很安靜、沒有廢氣。'], ['正在救人的救護車', [0, 1, 1], '字面上當然是車輛。但是沒有人會認為這條規定是要讓公園裡昏倒的人等死——目的解釋會讓它進去。很多法律會直接寫出這種例外。'], ['輪椅', [2, 1, 1], '有輪子、可以載人，字面上不容易說它完全不是。但是把輪椅擋在外面，等於不讓坐輪椅的人進公園，和任何合理的目的都不合。'], ['嬰兒車', [2, 1, 1], '名字裡有「車」。但它的速度和大小，對誰都不構成危險或干擾。'], ['遙控玩具車', [2, 1, 2], '名字裡有「車」，但不載人。很小，傷不了人；可是如果很吵，和「安靜」的目的就有衝突。'], ['當紀念碑展示的舊卡車（不會動）', [0, 1, 1], '它百分之百是一輛車。但它不會動、沒有聲音、沒有廢氣。只看字面，連紀念碑都不能放。']],
      RD = ['只看字面', '目的：行人的安全', '目的：安靜和空氣'], mode = 0, box = root.appendChild(h('div')), sel = 0, out;
    function upd() {
      clear(box);
      IT.forEach(function (it, i) {
        var v = it[1][mode], b = h('button', { type: 'button', 'aria-pressed': i === sel ? 'true' : 'false', style: 'display:flex;justify-content:space-between;gap:10px;width:100%;text-align:left;margin:4px 0;padding:8px 12px;border-radius:8px;border:1.5px solid ' + (i === sel ? '#1f2328' : '#d0d7de') + ';background:' + ['#ffebe9', '#dafbe1', '#fff8c5'][v] + ';color:#1f2328;font:inherit;cursor:pointer' }, h('span', { text: it[0] }), h('b', { text: ['✗ 不能進', '✓ 可以進', '？ 有爭議'][v] }));
        b.addEventListener('click', function () { sel = i; upd(); });
        box.appendChild(b);
      });
      var c = [0, 0, 0]; IT.forEach(function (it) { c[it[1][mode]]++; });
      out.innerHTML = '用「<b>' + RD[mode] + '</b>」來解釋：' + c[0] + ' 樣不能進、' + c[1] + ' 樣可以進、' + c[2] + ' 樣有爭議。<br><b>' + IT[sel][0] + '：</b>' + IT[sel][2] + '<br>' +
        (mode === 0 ? '只看字面最簡單，也最能事先預測；但是它會把救護車和紀念碑擋在外面，而且「車輛」這個詞本身的邊界就不清楚。' : '看目的比較合乎常理。但是「目的是什麼」本身就可以爭論——換一個目的，答案就變了。點另一個目的比較看看。') +
        '<br><span class="lab-note">同樣的八個字，沒有一種讀法能讓每一樣東西都毫無爭議。這就是為什麼需要法官，也是為什麼寫規則的人要盡量把目的和例外寫清楚。</span>';
    }
    L.pick(root, RD, 0, function (i) { mode = i; upd(); });
    root.appendChild(box); out = L.out(root); upd();
  });

  // ---- 第 12 章：要多少人同意 ----
  L.def('vote', function (root) {
    L.title(root, '113 位立法委員：要多少人出席、多少人贊成才通過？');
    var fig = root.appendChild(h('div', { style: 'display:flex;height:30px;border:1.5px solid #1f2328;border-radius:6px;overflow:hidden;margin:8px 0' })), out;
    function upd() {
      var n = A.get(), y = Math.min(B.get(), n); if (B.get() > n) B.set(n);
      clear(fig);
      [[y, '#1a7f37'], [n - y, '#d1242f'], [113 - n, '#d0d7de']].forEach(function (p) { if (p[0] > 0) fig.appendChild(h('div', { style: 'flex:' + p[0] + ';background:' + p[1] })); });
      var quorum = n >= 38, pass = quorum && y > n / 2, q2 = n >= 85, need2 = Math.ceil(n * 3 / 4), pass2 = q2 && y >= need2;
      out.innerHTML = '出席 <b>' + n + '</b> 人（綠色加紅色），其中贊成 <b>' + y + '</b> 人（綠色），沒有贊成的 ' + (n - y) + ' 人；沒來的 ' + (113 - n) + ' 人（灰色）。<br>' +
        '<b>一般的法律案：</b>要有總額三分之一（38 人）出席才能開會；出席的人過半數贊成就通過。' + (!quorum ? '<span class="warn">出席不到 38 人，不能開會。</span>' : pass ? '<span class="ok">通過</span>（' + y + ' 超過 ' + n + ' 的一半）。' : '<span class="warn">沒有通過</span>（需要超過 ' + f1(n / 2) + ' 票）。') + '<br>' +
        '<b>修改憲法的提案：</b>要有四分之三（85 人）出席，出席的人四分之三贊成。' + (!q2 ? '<span class="warn">出席不到 85 人，不能表決。</span>' : pass2 ? '<span class="ok">立法院這一關通過</span>（需要 ' + need2 + ' 票）。' : '<span class="warn">沒有通過</span>（需要 ' + need2 + ' 票）。') + '之後還要公告半年，再交給全國的選舉人投票，同意票要超過選舉人總數的一半。<br>' +
        '為什麼越根本的規則，門檻越高？因為它影響每一個人，而且管著所有其他的規則——不能讓剛好佔多數的一群人輕易改掉。<br><span class="lab-note">依寫作時的憲法增修條文和立法院的議事規定簡化說明；以最新的規定為準。</span>';
    }
    var A = L.slider(root, '出席的人數', 0, 113, 1, 90, function (v) { return v + ' 人'; }, upd), B = L.slider(root, '贊成的人數', 0, 113, 1, 50, function (v) { return v + ' 人'; }, upd);
    out = L.out(root); upd();
  });
})();
