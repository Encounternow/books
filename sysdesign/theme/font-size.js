// 讓讀者自己調字級：在上方工具列加「A−」「A＋」兩顆按鈕。
// 設定存在瀏覽器裡（localStorage），同一個網站的每一本書都會套用同一個大小。
// 另外加上「回到書架」的連結和書名（見檔案最後的 addHomeLinks）。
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

  // 回到書架（網站首頁，列出所有的書）。書都放在首頁的下一層，所以是「這本書的根目錄的上一層」。
  // 放三個地方：工具列中間（不放在最邊邊，免得誤觸）、目錄的最上面、每一頁的最下面。
  // 手機上工具列放不下書名（custom.css 會把它藏起來），所以書名另外顯示在目錄最上面和頁尾。
  var HOUSE = '<svg viewBox="0 0 24 24" aria-hidden="true">' +
    '<path fill="currentColor" d="M12 2.5 2 11.2h2.6V21h5.6v-6.2h3.6V21h5.6v-9.8H22z"/></svg>';
  function addHomeLinks() {
    var root = (typeof path_to_root === 'string') ? path_to_root : '';
    var href = root + '../index.html';
    var titleEl = document.querySelector('.menu-title');
    var bookTitle = titleEl ? titleEl.textContent.trim() : '';

    var bar = document.getElementById('mdbook-menu-bar');
    if (bar && titleEl && !bar.querySelector('.home-button')) {
      var a = document.createElement('a');
      a.className = 'home-button';
      a.href = href;
      a.title = '回到書架：所有的書';
      a.setAttribute('aria-label', '回到書架：所有的書');
      a.innerHTML = HOUSE + '<span class="home-button-text">書架</span>';
      bar.insertBefore(a, titleEl);
    }

    var box = document.querySelector('#mdbook-sidebar .sidebar-scrollbox');
    if (box && !box.querySelector('.sidebar-book')) {
      var head = document.createElement('div');
      head.className = 'sidebar-book';
      var name = document.createElement('div');
      name.className = 'sidebar-book-title';
      name.textContent = bookTitle;
      var back = document.createElement('a');
      back.className = 'sidebar-book-home';
      back.href = href;
      back.innerHTML = HOUSE + '<span>書架：所有的書</span>';
      head.appendChild(name);
      head.appendChild(back);
      box.insertBefore(head, box.firstChild);
    }

    var main = document.querySelector('.content main');
    if (main && !main.querySelector('.back-to-shelf')) {
      var p = document.createElement('p');
      p.className = 'back-to-shelf';
      if (bookTitle) {
        var from = document.createElement('span');
        from.className = 'back-to-shelf-book';
        from.textContent = '《' + bookTitle + '》';
        p.appendChild(from);
      }
      var link = document.createElement('a');
      link.href = href;
      link.textContent = '← 回到書架，挑另一本書';
      p.appendChild(link);
      main.appendChild(p);
    }
  }

  function start() { init(); addHomeLinks(); }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start);
  else start();
})();
