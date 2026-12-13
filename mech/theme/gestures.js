// 手機、平板上的手勢（只對觸控有作用，滑鼠不受影響）：
//   往左滑 → 下一章；往右滑 → 上一章。滑的時候旁邊會浮出提示，超過一定距離提示變色，放開才換頁。
//   目錄開著的時候：往左滑，或點目錄以外的地方 → 關掉目錄。
//   （mdbook 內建：從畫面左邊四分之一快速往右滑 → 打開目錄。這裡不重複做，也不跟它搶。）
// 不處理的情況：從螢幕最邊緣開始（留給瀏覽器自己的上一頁手勢）、在可以左右捲的表格或程式碼上、
// 兩指縮放或頁面已放大、正在選取文字、直向捲動。
(function () {
  'use strict';
  var EDGE = 28;        // 離左右邊緣這麼近的起點不處理
  var LOCK = 12;        // 手指移動超過這個距離才判斷是橫滑還是直捲
  var NARROW = 620;     // mdbook 在這個寬度以下把目錄當成抽屜
  var HINT_KEY = 'book-swipe-hint';

  function q(s) { return document.querySelector(s); }
  function threshold() { return Math.max(70, Math.min(110, window.innerWidth * 0.25)); }
  function narrow() { return window.innerWidth < NARROW; }
  function sidebarOpen() { var c = document.getElementById('mdbook-sidebar-toggle-anchor'); return !!(c && c.checked); }
  function closeSidebar() { var l = document.getElementById('mdbook-sidebar-toggle'); if (l) l.click(); }
  function zoomed() { return !!(window.visualViewport && window.visualViewport.scale > 1.02); }
  function selecting() { var s = window.getSelection && window.getSelection(); return !!(s && String(s).length); }
  function navLink(dir) {
    return q(dir === 'next' ? 'a.nav-chapters.next, a.mobile-nav-chapters.next'
                            : 'a.nav-chapters.previous, a.mobile-nav-chapters.previous');
  }
  function chapterName(a) {
    var links = document.querySelectorAll('#mdbook-sidebar a[href]');
    for (var i = 0; i < links.length; i++) {
      if (links[i].href === a.href) return links[i].textContent.replace(/\s+/g, ' ').trim();
    }
    return '';
  }
  // 起點在這些地方就不當成翻頁：輸入框、工具列、搜尋、可以左右捲動的區塊（寬表格、程式碼）
  function blocked(el) {
    for (var n = el; n && n !== document.body && n.nodeType === 1; n = n.parentElement) {
      if (n.matches('input, textarea, select, [contenteditable], #mdbook-menu-bar, #mdbook-searchbar, ' +
                    '#mdbook-search-wrapper, .theme-popup, #mdbook-help-container, #mdbook-sidebar')) return true;
      if (n.scrollWidth > n.clientWidth + 4) {
        var ox = getComputedStyle(n).overflowX;
        if (ox === 'auto' || ox === 'scroll') return true;
      }
    }
    return false;
  }

  // 旁邊浮出來的提示
  var pill = null;
  function showPill(dir, progress) {
    if (!pill) {
      pill = document.createElement('div');
      pill.setAttribute('aria-hidden', 'true');
      pill.innerHTML = '<span class="swipe-pill-arrow"></span><span class="swipe-pill-text"><b></b><small></small></span>';
      document.body.appendChild(pill);
    }
    var a = navLink(dir), ready = progress >= 1;
    pill.className = 'swipe-pill ' + dir + (a ? (ready ? ' ready' : '') : ' none');
    pill.querySelector('.swipe-pill-arrow').textContent = dir === 'next' ? '›' : '‹';
    var label, name = '';
    if (a) { label = (ready ? '放開，到' : '') + (dir === 'next' ? '下一章' : '上一章'); name = chapterName(a); }
    else { label = dir === 'next' ? '已經是最後一頁' : '已經是第一頁'; }
    pill.querySelector('b').textContent = label;
    pill.querySelector('small').textContent = name;
    // 不用半透明（疊在內文上會看不清楚）：整塊不透明，隨著手指從邊緣滑進來
    var off = (1 - Math.min(1, progress)) * 36 * (dir === 'next' ? 1 : -1);
    pill.style.transform = 'translate(' + off.toFixed(0) + 'px, -50%)';
    pill.style.opacity = '1';
  }
  function hidePill() { if (pill) { pill.style.opacity = '0'; } }

  function go(a, dir) {
    var content = q('.content');
    if (content) content.classList.add('swipe-leave-' + dir);
    setTimeout(function () { window.location.href = a.href; }, 130);
  }
  // 按瀏覽器的「上一頁」回來時，頁面可能是從快取還原的，要把離開的動畫狀態清掉
  window.addEventListener('pageshow', function () {
    var content = q('.content');
    if (content) content.classList.remove('swipe-leave-next', 'swipe-leave-prev');
    hidePill();
  });

  var st = null;
  function cancel() { st = null; hidePill(); }

  document.addEventListener('touchstart', function (e) {
    if (e.touches.length !== 1 || zoomed()) { cancel(); return; }
    var t = e.touches[0];
    var drawer = narrow() && sidebarOpen();
    if (!drawer) {
      if (t.clientX < EDGE || t.clientX > window.innerWidth - EDGE) { cancel(); return; }
      if (blocked(e.target)) { cancel(); return; }
    }
    st = { x: t.clientX, y: t.clientY, time: Date.now(), locked: false, drawer: drawer, dx: 0, dy: 0 };
  }, { passive: true });

  document.addEventListener('touchmove', function (e) {
    if (!st) return;
    if (e.touches.length !== 1) { cancel(); return; }
    var t = e.touches[0];
    st.dx = t.clientX - st.x;
    st.dy = t.clientY - st.y;
    if (!st.locked) {
      if (Math.max(Math.abs(st.dx), Math.abs(st.dy)) < LOCK) return;
      if (Math.abs(st.dx) < Math.abs(st.dy) * 1.5) { cancel(); return; }   // 是直向捲動
      // 從左邊四分之一往右滑，是 mdbook 內建的「打開目錄」，不跟它搶
      if (!st.drawer && st.dx > 0 && st.x < Math.min(window.innerWidth * 0.25, 300)) { cancel(); return; }
      st.locked = true;
    }
    if (Math.abs(st.dy) > 70) { cancel(); return; }
    if (!st.drawer) showPill(st.dx < 0 ? 'next' : 'prev', Math.abs(st.dx) / threshold());
  }, { passive: true });

  document.addEventListener('touchend', function () {
    var s = st;
    st = null;
    hidePill();
    if (!s || !s.locked || selecting() || Date.now() - s.time > 1500) return;
    if (s.drawer) { if (s.dx <= -50 && sidebarOpen()) closeSidebar(); return; }
    if (Math.abs(s.dx) < threshold()) return;
    var dir = s.dx < 0 ? 'next' : 'prev';
    var a = navLink(dir);
    if (a) go(a, dir);
  }, { passive: true });

  document.addEventListener('touchcancel', cancel, { passive: true });

  // 窄螢幕上目錄開著時，點目錄以外的地方就關掉（不會觸發底下的連結）
  document.addEventListener('click', function (e) {
    if (!narrow() || !sidebarOpen()) return;
    // 目錄本身、工具列，以及開關目錄用的那個隱藏核取方塊（點三條線時瀏覽器會再對它送一次 click）都不攔
    if (e.target.closest && e.target.closest('#mdbook-sidebar, #mdbook-menu-bar, #mdbook-sidebar-toggle-anchor')) return;
    e.preventDefault();
    e.stopPropagation();
    closeSidebar();
  }, true);

  // 第一次用觸控裝置看書時，提示一次可以左右滑
  function hint() {
    var touch = ('ontouchstart' in window) || (navigator.maxTouchPoints > 0);
    if (!touch || (!navLink('next') && !navLink('prev'))) return;
    try {
      if (localStorage.getItem(HINT_KEY)) return;
      localStorage.setItem(HINT_KEY, '1');
    } catch (e) { return; }
    var box = document.createElement('div');
    box.className = 'swipe-hint';
    box.textContent = '‹ 左右滑動可以換上一章、下一章 ›';
    document.body.appendChild(box);
    function close() { box.classList.remove('on'); setTimeout(function () { box.remove(); }, 400); }
    box.addEventListener('click', close);
    setTimeout(function () { box.classList.add('on'); }, 900);
    setTimeout(close, 6500);
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', hint);
  else hint();
})();
