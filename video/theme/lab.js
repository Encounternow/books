// 《影片》的互動元件。底層在 theme/lab-core.js。
(function () {
  var L = Lab, s = L.s;
  var RED = '#e5534b', GRN = '#3fa55b', YEL = '#e5a50a';
  function clear(e) { while (e.firstChild) e.removeChild(e.firstChild); }
  // ---- 第 7 章：視線空間 ----
  L.def('leadroom', function (root) {
    L.title(root, '人放在哪裡，看起來才不像撞牆？');
    var fig = root.appendChild(L.svg(480, 250)), out, dir = 1;
    function upd() {
      clear(fig);
      var p = A.get(), W = 440, x0 = 20, x = x0 + W * p / 100, front = dir > 0 ? 100 - p : p, ok = front >= 55, bad = front < 40;
      L.add(fig, [s('rect', { x: x0, y: 10, width: W, height: 220, fill: ok ? GRN : bad ? RED : YEL, opacity: .15 }), s('rect', { x: x0, y: 10, width: W, height: 220, fill: 'none', stroke: 'currentColor', 'stroke-width': 2.5 }),
        s('rect', { x: dir > 0 ? x : x0, y: 10, width: dir > 0 ? x0 + W - x : x - x0, height: 220, fill: ok ? GRN : bad ? RED : YEL, opacity: .18 }),
        s('circle', { cx: x, cy: 110, r: 34, fill: '#ffe9a8', stroke: 'currentColor', 'stroke-width': 2 }), s('circle', { cx: x + dir * 12, cy: 102, r: 4, fill: 'currentColor' }), L.wire([[x + dir * 8, 126], [x + dir * 22, 124]], 'w'), s('rect', { x: x - 30, y: 150, width: 60, height: 80, rx: 16, fill: '#8ecbff', stroke: 'currentColor', 'stroke-width': 2 }),
        L.wire([[x + dir * 44, 104], [x + dir * 96, 104]], 'w hot'), s('polygon', { points: L.pts([[x + dir * 104, 104], [x + dir * 92, 98], [x + dir * 92, 110]]), fill: RED })]);
      out.innerHTML = '人在畫面的 ' + p + '% 處，看向' + (dir > 0 ? '右' : '左') + '邊；視線前面有 <b>' + Math.round(front) + '%</b> 的空間。' + (ok ? '<span class="ok">視線前面留得比後面多，看起來舒服。</span>觀眾會順著他的眼神往那邊看。' : bad ? '<span class="warn">臉幾乎貼著他看的那一邊，像在撞牆；背後卻空了一大塊，觀眾會覺得後面要有事情發生。</span>驚悚片會故意這樣拍。' : '在正中間附近：訪談直視鏡頭可以，看向旁邊就有點擠。') + '人在走路、車在開的時候也一樣：前進的方向要留空間。';
    }
    var A = L.slider(root, '人的位置', 15, 85, 1, 30, function (v) { return v + '%'; }, upd);
    L.pick(root, ['看向右邊', '看向左邊'], 0, function (i) { dir = i === 0 ? 1 : -1; upd(); });
    out = L.out(root); upd();
  });
})();
