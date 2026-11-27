// ===== 只要改這兩行 =====
// PostHog → 左下角 Settings → Project → 複製「Project token」（phc_ 開頭）
const POSTHOG_TOKEN = 'phc_請換成你的金鑰';
// 註冊時選美國區用 us，選歐洲區就改成 https://eu.i.posthog.com
const POSTHOG_HOST = 'https://us.i.posthog.com';
// =======================

const PH_READY = !POSTHOG_TOKEN.startsWith('phc_請換');
if (PH_READY) {
  posthog.init(POSTHOG_TOKEN, {
    api_host: POSTHOG_HOST,
    defaults: '2026-08-30',      // 用 PostHog 這個日期的預設設定
    person_profiles: 'always',   // 沒註冊的訪客也建立「人」，練習分群比較方便
  });
} else {
  console.warn('還沒填 PostHog 金鑰：事件不會送出，請打開 ph.js 修改。');
}

// 送出自訂事件：track('sticker_generated', { style: '可愛' })
function track(event, props) {
  if (PH_READY) posthog.capture(event, props || {});
  if (typeof gaTrack === 'function') gaTrack(event, props);  // 第 16 章：同時送一份給 GA
  console.log('事件', event, props || {});
}

// 讀 A/B 測試分到哪一組（第 11 章用）。還沒設定時回傳 'control'
function variantOf(flagKey, callback) {
  if (!PH_READY) return callback('control');
  posthog.onFeatureFlags(function () {
    callback(posthog.getFeatureFlag(flagKey) || 'control');
  });
}
