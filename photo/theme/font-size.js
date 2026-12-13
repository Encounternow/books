// 讓讀者自己調字級：在上方工具列加「A−」「A＋」兩顆按鈕。
// 設定存在瀏覽器裡（localStorage），同一個網站的每一本書都會套用同一個大小。
(function () {
  var KEY = 'book-font-scale';
  var BASE = 75.625;            // 要和 theme/custom.css 裡 :root 的 font-size 一樣（%）
  var WIDTH = 900;              // 要和 custom.css 的 --content-max-width 一樣（px）
  var STEPS = [0.8, 0.9, 1, 1.12, 1.25, 1.4, 1.6];

  function load() {
    try {
      var v = parseFloat(localStorage.getItem(KEY));
      return STEPS.indexOf(v) >= 0 ? v : 1;
    } catch (e) { return 1; }
  }
  function save(v) {
    try { localStorage.setItem(KEY, String(v)); } catch (e) { /* 無痕模式等情況存不了，就只套用這一頁 */ }
  }
  function apply(v) {
    var root = document.documentElement;
    if (v === 1) {
      root.style.removeProperty('font-size');
      root.style.removeProperty('--content-max-width');
    } else {
      root.style.fontSize = (BASE * v) + '%';
      root.style.setProperty('--content-max-width', Math.min(Math.round(WIDTH * v), 1400) + 'px');
    }
  }

  var scale = load();
  apply(scale);

  function button(label, title, delta) {
    var b = document.createElement('button');
    b.type = 'button';
    b.className = 'icon-button font-size-button';
    b.textContent = label;
    b.title = title;
    b.setAttribute('aria-label', title);
    b.addEventListener('click', function () {
      var i = STEPS.indexOf(scale);
      i = delta === 0 ? STEPS.indexOf(1) : Math.max(0, Math.min(STEPS.length - 1, i + delta));
      scale = STEPS[i];
      apply(scale);
      save(scale);
      update();
    });
    return b;
  }
  var smaller, reset, bigger;
  function update() {
    if (!smaller) return;
    var pct = Math.round(scale * 100) + '%';
    reset.textContent = pct;
    smaller.disabled = scale === STEPS[0];
    bigger.disabled = scale === STEPS[STEPS.length - 1];
  }
  function init() {
    var bar = document.querySelector('.right-buttons');
    if (!bar || bar.querySelector('.font-size-button')) return;
    smaller = button('A−', '縮小字級', -1);
    reset = button('100%', '恢復預設字級', 0);
    bigger = button('A＋', '放大字級', 1);
    smaller.classList.add('font-size-down');
    reset.classList.add('font-size-reset');
    bigger.classList.add('font-size-up');
    bar.insertBefore(bigger, bar.firstChild);
    bar.insertBefore(reset, bigger);
    bar.insertBefore(smaller, reset);
    update();
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init);
  else init();
})();
