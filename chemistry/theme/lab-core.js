// 互動元件的共用底層。每本書的 theme/lab-core.js 都是這個檔的副本（來源：tools/lab/lab-core.js）。
// 章節裡寫 <div class="lab" data-lab="名字"></div>，同一本書的 theme/lab.js 用 Lab.def('名字', fn) 把它畫出來。
window.Lab = (function () {
  var NS = 'http://www.w3.org/2000/svg', reg = {};
  function set(e, a) {
    for (var k in a || {}) {
      var v = a[k];
      if (v == null || v === false) continue;
      if (k === 'text') e.textContent = v;
      else if (k === 'html') e.innerHTML = v;
      else if (k.slice(0, 2) === 'on') e.addEventListener(k.slice(2), v);
      else e.setAttribute(k, v);
    }
    return e;
  }
  function add(e, kids) {
    kids.forEach(function (k) {
      if (k == null) return;
      if (Array.isArray(k)) add(e, k);
      else e.appendChild(typeof k === 'string' ? document.createTextNode(k) : k);
    });
    return e;
  }
  function h(tag, a) { return add(set(document.createElement(tag), a), [].slice.call(arguments, 2)); }
  function s(tag, a) { return add(set(document.createElementNS(NS, tag), a), [].slice.call(arguments, 2)); }
  function svg(w, ht) {
    return add(set(document.createElementNS(NS, 'svg'), { viewBox: '0 0 ' + w + ' ' + ht, role: 'img' }), [].slice.call(arguments, 2));
  }
  // 數字：最多 n 位有效數字，去掉尾巴的 0
  function num(x, n) {
    if (!isFinite(x)) return '∞';
    if (x === 0) return '0';
    var v = Number(x.toPrecision(n || 3));
    return String(Math.abs(v) >= 1e6 || Math.abs(v) < 1e-4 ? v.toExponential(2) : v);
  }
  // 帶單位字首：eng(0.0153,'A') → "15.3 mA"
  function eng(x, unit, n) {
    var a = Math.abs(x), p = [[1e6, 'M'], [1e3, 'k'], [1, ''], [1e-3, 'm'], [1e-6, 'µ'], [1e-9, 'n'], [1e-12, 'p']];
    if (a === 0) return '0 ' + unit;
    for (var i = 0; i < p.length; i++) if (a >= p[i][0] * 0.9995 || i === p.length - 1) return num(x / p[i][0], n || 3) + ' ' + p[i][1] + unit;
  }
  // 滑桿：回傳 { get(), set(v) }
  function slider(root, label, min, max, step, val, fmt, cb) {
    var out = h('output'), inp = h('input', { type: 'range', min: min, max: max, step: step, value: val, 'aria-label': label });
    function show() { out.textContent = fmt ? fmt(+inp.value) : inp.value; }
    inp.addEventListener('input', function () { show(); cb && cb(+inp.value); });
    root.appendChild(h('label', { 'class': 'lab-row' }, h('span', { text: label }), inp, out));
    show();
    return { get: function () { return +inp.value; }, set: function (v) { inp.value = v; show(); } };
  }
  // 一排選項按鈕：回傳 { get(), set(i) }
  function pick(root, labels, idx, cb) {
    var box = h('div', { 'class': 'lab-btns' }), cur = idx, bs = labels.map(function (t, i) {
      return h('button', { type: 'button', text: t, onclick: function () { sel(i); cb && cb(i); } });
    });
    function sel(i) { cur = i; bs.forEach(function (b, j) { b.setAttribute('aria-pressed', j === i); }); }
    add(box, bs); root.appendChild(box); sel(idx);
    return { get: function () { return cur; }, set: sel };
  }
  function button(root, label, fn) {
    var b = h('button', { type: 'button', text: label, onclick: fn });
    var box = root.lastChild && root.lastChild.className === 'lab-btns lab-act' ? root.lastChild : root.appendChild(h('div', { 'class': 'lab-btns lab-act' }));
    box.appendChild(b);
    return b;
  }
  function out(root) { return root.appendChild(h('p', { 'class': 'lab-out', 'aria-live': 'polite' })); }

  // ---- 畫圖小工具（SVG）----
  function pts(p) { return p.map(function (q) { return q[0].toFixed(1) + ',' + q[1].toFixed(1); }).join(' '); }
  function wire(p, cls) { return s('polyline', { points: pts(p), 'class': cls || 'w' }); }
  function txt(x, y, t, anchor, cls) { return s('text', { x: x, y: y, 'text-anchor': anchor || 'middle', 'class': cls || '', text: t }); }
  function dot(x, y, cls) { return s('circle', { cx: x, cy: y, r: 4, 'class': cls || 'f' }); }
  // 電阻（鋸齒），從 (x,y) 往右或往下畫 len
  function res(x, y, len, vert, cls) {
    var n = 6, lead = (len - 36) / 2, p = [[0, 0], [lead, 0]];
    for (var i = 0; i < n; i++) p.push([lead + 3 + i * 6, i % 2 ? 7 : -7]);
    p.push([lead + 36, 0], [len, 0]);
    return wire(p.map(function (q) { return vert ? [x + q[1], y + q[0]] : [x + q[0], y + q[1]]; }), cls);
  }
  // LED：從 (x,y) 往右或往下，長 40；on 時發光
  function led(x, y, vert, color, on) {
    var g = s('g', { transform: 'translate(' + x + ',' + y + ')' + (vert ? ' rotate(90)' : '') });
    if (on) g.appendChild(s('circle', { cx: 20, cy: 0, r: 22, fill: color, opacity: Math.min(0.75, 0.15 + 0.6 * on) }));
    add(g, [s('polyline', { points: '0,0 10,0', 'class': 'w' }), s('polygon', { points: '10,-10 10,10 28,0', fill: on ? color : 'none', 'class': 'w' }),
      s('polyline', { points: '28,-10 28,10', 'class': 'w' }), s('polyline', { points: '28,0 40,0', 'class': 'w' })]);
    return g;
  }
  // 電池：直立，中心 (x,y)，上面是正極
  function bat(x, y) {
    return s('g', {}, wire([[x - 14, y - 5], [x + 14, y - 5]]), s('polyline', { points: pts([[x - 7, y + 5], [x + 7, y + 5]]), 'class': 'w', 'stroke-width': 5 }),
      txt(x - 22, y - 2, '+', 'end'));
  }
  // 會流動的電流：沿著折線跑的小點。speed 0 = 不動
  function flow(p, speed, cls) {
    var e = s('polyline', { points: pts(p), 'class': 'flow ' + (cls || '') });
    if (!speed) e.style.display = 'none'; else e.style.animationDuration = Math.max(0.12, 1.6 / speed).toFixed(2) + 's';
    return e;
  }
  // 座標圖：chart(w,h,{xr,yr,xt,yt,xl,yl}) → { el, X, Y, line(pts,cls), layer }
  function chart(w, ht, o) {
    var ml = o.ml || 46, mr = 14, mt = 12, mb = o.xl ? 40 : 26, pw = w - ml - mr, ph = ht - mt - mb;
    function X(x) { return ml + (x - o.xr[0]) / (o.xr[1] - o.xr[0]) * pw; }
    function Y(y) { return mt + ph - (y - o.yr[0]) / (o.yr[1] - o.yr[0]) * ph; }
    var layer = s('g'), el = svg(w, ht);
    (o.yt || []).forEach(function (t) {
      el.appendChild(wire([[ml, Y(t[0])], [ml + pw, Y(t[0])]], 'g'));
      el.appendChild(txt(ml - 6, Y(t[0]) + 4, t[1], 'end', 'sm'));
    });
    (o.xt || []).forEach(function (t) {
      el.appendChild(wire([[X(t[0]), mt], [X(t[0]), mt + ph]], 'g'));
      el.appendChild(txt(X(t[0]), mt + ph + 16, t[1], 'middle', 'sm'));
    });
    el.appendChild(wire([[ml, mt], [ml, mt + ph], [ml + pw, mt + ph]], 'ax'));
    if (o.xl) el.appendChild(txt(ml + pw, ht - 6, o.xl, 'end', 'sm'));
    if (o.yl) el.appendChild(txt(ml + 8, 14, o.yl, 'start', 'sm b'));
    el.appendChild(layer);
    return {
      el: el, X: X, Y: Y, layer: layer,
      clear: function () { while (layer.firstChild) layer.removeChild(layer.firstChild); },
      line: function (p, cls) { return layer.appendChild(wire(p.map(function (q) { return [X(q[0]), Y(Math.max(o.yr[0], Math.min(o.yr[1], q[1])))]; }), cls || 'c1')); },
      fn: function (f, cls, n) { var p = []; n = n || 200; for (var i = 0; i <= n; i++) { var x = o.xr[0] + (o.xr[1] - o.xr[0]) * i / n; p.push([x, f(x)]); } return this.line(p, cls); },
      dot: function (x, y, cls) { return layer.appendChild(s('circle', { cx: X(x), cy: Y(y), r: 5, 'class': cls || 'd1' })); },
      text: function (x, y, t, a, cls) { return layer.appendChild(txt(X(x), Y(y), t, a, cls || 'sm')); }
    };
  }
  function boot() {
    [].forEach.call(document.querySelectorAll('.lab[data-lab]'), function (n) {
      if (n.getAttribute('data-on')) return;
      var f = reg[n.getAttribute('data-lab')];
      if (!f) return;
      n.setAttribute('data-on', '1');
      try { f(n); } catch (e) { n.textContent = '這個互動元件沒有載入成功，重新整理頁面試試看。'; if (window.console) console.error(e); }
    });
  }
  if (document.readyState !== 'loading') setTimeout(boot, 0); else document.addEventListener('DOMContentLoaded', boot);
  return {
    def: function (name, fn) { reg[name] = fn; }, boot: boot, h: h, s: s, svg: svg, add: add, num: num, eng: eng, slider: slider, pick: pick,
    button: button, out: out, wire: wire, txt: txt, dot: dot, res: res, led: led, bat: bat, flow: flow, chart: chart, pts: pts,
    title: function (root, t) { root.appendChild(h('p', { 'class': 'lab-t', text: t })); }
  };
})();
