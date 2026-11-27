// ===== 第 16 章：Google Analytics 4，只要改這一行 =====
// GA → 管理 → 資料串流 → 點你的網站 → 複製「評估 ID」（G- 開頭）
const GA_MEASUREMENT_ID = 'G-請換成你的評估ID';
// =====================================================

const GA_READY = !GA_MEASUREMENT_ID.startsWith('G-請換');
window.dataLayer = window.dataLayer || [];
function gtag() { dataLayer.push(arguments); }

if (GA_READY) {
  // 載入 Google 官方的 gtag.js（跟 GA 給你的那段程式碼效果一樣）
  const s = document.createElement('script');
  s.async = true;
  s.src = 'https://www.googletagmanager.com/gtag/js?id=' + GA_MEASUREMENT_ID;
  document.head.appendChild(s);
  gtag('js', new Date());
  // debug_mode 讓事件出現在 GA 的 DebugView；正式網站要把這個參數整個拿掉
  gtag('config', GA_MEASUREMENT_ID, { debug_mode: true });
}

// 書裡的事件名稱 → GA 建議的事件名稱（用建議名稱，GA 的現成報表才認得）
const GA_NAMES = {
  signed_up: 'sign_up',
  checkout_started: 'begin_checkout',
  payment_completed: 'purchase',
};

function gaTrack(event, props) {
  if (!GA_READY) return;
  const p = Object.assign({}, props || {});
  if (event === 'payment_completed') {
    // GA 的 purchase 事件用 value、currency、transaction_id 這三個參數
    p.value = p.amount;
    p.currency = 'TWD';
    p.transaction_id = 'T' + Date.now();
    delete p.amount;
  }
  gtag('event', GA_NAMES[event] || event, p);
}
