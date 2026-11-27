# 附錄 A　PostHog 與 GA4 操作速查

PostHog 的介面常常改版，按鈕名稱和位置可能和這裡寫的不同。找不到的時候，用左上角的搜尋（或按 `/`、`Cmd/Ctrl＋K` 開啟指令列）輸入英文關鍵字，或查官網 Docs 的最新說明。

## 建議學習順序（給趕時間的人）

| 順序 | 做什麼 | 時間 | 章節 |
|---|---|---|---|
| 1 | 打開 Web analytics 看一圈 | 10 分鐘 | 第 4 章 |
| 2 | 用 Trends 做 2～3 張圖（每天登入數、結帳數） | 30 分鐘 | 第 5 章 |
| 3 | 做一個 Funnel，再依來源拆開 | 30 分鐘 | 第 6 章 |
| 4 | 建一個 Cohort（例如付費用戶），看他們的 Retention | 40 分鐘 | 第 7、8 章 |
| 5 | 挑幾段 Session replay 看看 | 20 分鐘 | 第 10 章 |

## 我想……去哪裡？

| 我想 | 去哪裡 | 關鍵設定 | 章節 |
|---|---|---|---|
| 看即時收到的事件 | Activity（或 Events） | 點事件看屬性 | 3 |
| 看某個人的所有紀錄 | People → 點那個人 | 活動紀錄分頁 | 3 |
| 看網站整體流量 | Web analytics | 日期範圍、點任一列篩選 | 4 |
| 看某件事隨時間的變化 | Product analytics → New insight → Trends | 事件、Total count／Unique users、interval、Breakdown | 5 |
| 算兩個數字的比例 | Trends → Formula | `A / B * 100` | 5 |
| 把圖排在一起 | Dashboards → New dashboard | Add to dashboard | 5 |
| 看每一步還剩多少人 | New insight → Funnels | 步驟、Conversion window、Breakdown | 6 |
| 看轉換率隨時間變化 | Funnels → 圖表類型 Historical trends | 時間粒度 | 6 |
| 建一份名單 | People → Cohorts → New cohort | 行為／屬性條件、Dynamic／Static | 7 |
| 看使用者會不會回來 | New insight → Retention | first time／recurring、回訪事件、Period | 8 |
| 看使用者怎麼走 | New insight → User paths | Starts at／Ends at、Page views／Custom events | 9 |
| 看新的、回流、復活、沉睡 | New insight → Lifecycle | 事件、interval | 9 |
| 看一段時間內來幾天 | New insight → Stickiness | 事件、interval、日期範圍 | 9 |
| 切換漏斗的歸因方式 | Funnels → Breakdown → Attribution type | First／Last touchpoint | 14 |
| 過濾內部與測試使用者 | Settings → Project | Filter out internal and test users | 15 |
| 同意才追蹤 | `ph.js` 的 init 設定 | `opt_out_capturing_by_default`、`opt_in_capturing()` | 17 |
| 看操作錄影 | Session replay | 篩選事件（例如 $rageclick） | 10 |
| 看熱點圖 | Heatmaps，或從 Toolbar 開啟 | 顯示網址；Authorized URLs | 10 |
| 跑 A/B 測試 | Experiments → New experiment | Feature flag key、變體、指標 | 11 |
| 在網站上問問題 | Surveys → New survey | Popover、顯示條件 | 12 |
| 用一般句子請 AI 做圖 | PostHog AI 聊天側欄 | 做完一定檢查設定 | 12 |
| 用 SQL 查資料 | SQL editor（或 Data → SQL） | `SELECT … FROM events` | 12 |

## 專案設定檢查清單

第一次設定專案時，到 **Settings → Project** 確認：

| 設定 | 建議值 | 為什麼 |
|---|---|---|
| Timezone（時區） | Asia/Taipei | 「每天」從台灣時間午夜開始算 |
| Week starts on（每週從星期幾開始） | Monday | 跟練習資料的週一致 |
| Project token | 複製到 `ph.js` | 網站送資料用（phc_ 開頭，可公開） |
| Session replay | 開啟，輸入框遮罩保持開啟 | 第 10 章 |
| Heatmaps | 開啟 | 第 10 章 |
| Authorized URLs（工具列授權網址） | 加入你的 GitHub Pages 網址（和 `http://localhost:8000`） | 開工具列看熱點圖 |

## 練習資料與自己網站的分開方式

| 要看 | 加的篩選 |
|---|---|
| 只看匯入的練習資料 | `dataset` ＝ `stickerlab` |
| 只看自己網站 | `dataset` is not set |

匯入的日期會整週往後平移，書上的日期請對照「第幾週、星期幾」。

## 常用的系統事件與屬性

| 名稱 | 種類 | 意思 |
|---|---|---|
| `$pageview` | 事件 | 打開頁面 |
| `$pageleave` | 事件 | 離開頁面（含捲動深度） |
| `$autocapture` | 事件 | 自動記錄的點擊、送出表單等 |
| `$rageclick` | 事件 | 短時間內連續點同一處 |
| `$identify` | 事件 | 呼叫 identify 時產生 |
| `$current_url`、`$pathname` | 屬性 | 目前的網址、路徑 |
| `$referrer`、`$referring_domain` | 屬性 | 從哪個網址、網域點過來 |
| `utm_source`、`utm_medium`、`utm_campaign` | 屬性 | 網址上的 UTM 參數 |
| `$device_type` | 屬性 | Desktop、Mobile、Tablet |
| `$browser`、`$os` | 屬性 | 瀏覽器、作業系統 |
| `$session_id` | 屬性 | 工作階段編號 |

## 練習網站會送出的自訂事件

| 事件 | 屬性 | 在哪一頁 |
|---|---|---|
| `signed_up` | — | index.html（同時呼叫 identify） |
| `sticker_generated` | `style` | editor.html |
| `checkout_started` | `plan` | checkout.html（一打開就送） |
| `payment_completed` | `plan`、`amount` | checkout.html（按確認付款） |

## 沒有資料時的檢查順序

1. 瀏覽器主控台（F12 → Console）有沒有「還沒填 PostHog 金鑰」或紅色錯誤？
2. 有沒有開廣告阻擋外掛？
3. 帳號是美國區還是歐洲區？`ph.js` 的 `POSTHOG_HOST` 和 HTML 裡的 `us-assets`／`eu-assets` 要一致。
4. 網址是 `http://localhost:8000` 或 GitHub Pages，而不是 `file:///`？
5. 等一兩分鐘再看，PostHog 處理需要時間。
6. Insight 的日期範圍和篩選（特別是 `dataset`）有沒有設對？

## GA4 速查（第 16 章）

| 我想 | 在 GA4 去哪裡 | 對應 PostHog |
|---|---|---|
| 確認事件有沒有收到 | 報表 → 即時；管理 → DebugView | Activity |
| 看整體流量 | 報表首頁、獲取、參與 | Web analytics |
| 看新客人從哪來（第一次接觸） | 獲取 → 使用者獲取 | 人的屬性 `$initial_utm_source` |
| 看每次來訪從哪來 | 獲取 → 流量獲取 | Web analytics 的來源表 |
| 自由組合維度與指標 | 探索 → 任意形式 | Trends＋Breakdown |
| 漏斗 | 探索 → 漏斗探索 | Funnels |
| 路徑 | 探索 → 路徑探索 | User paths |
| 留存 | 探索 → 同類群組探索 | Retention |
| 比較幾群人的交集 | 探索 → 區隔重疊 | Cohorts |
| 看單一使用者 | 探索 → 使用者多層檢視 | People |
| 把事件標成重要 | 管理 → 事件／重要事件 → 標記為重要事件 | （漏斗、Trends 直接選事件即可） |
| 讓自訂參數能用 | 管理 → 自訂定義 → 建立自訂維度 | （不需要，屬性直接能用） |
| 歸因模型 | 廣告 → 歸因 | 漏斗 Attribution type |
| 同意模式 | `gtag('consent', 'default', …)` | `opt_out_capturing_by_default` |

### GA4 資源建立後的檢查清單

| 設定 | 建議值 | 為什麼 |
|---|---|---|
| 報表時區、貨幣 | 台灣、新台幣 | 「每天」與金額才正確 |
| 資料保留（管理 → 資料收集和修改 → 資料保留） | 14 個月 | 預設只有 2 個月，探索與漏斗會查不到 |
| 加強型評估 | 開啟，視需要關閉個別項目 | 自動記錄捲動、外部點擊、下載、表單 |
| 重要事件 | `purchase`、`sign_up` 等 | 報表與歸因以它們為目標 |
| 自訂維度 | 每個自訂參數都註冊（例如 `style`） | 不註冊報表看不到，而且不回溯 |
| 評估 ID | 複製到 `ga.js` | 網站送資料用（G- 開頭，可公開） |

### 練習網站送給 GA 的事件

| 練習網站的事件 | GA 收到的名稱 | 參數 |
|---|---|---|
| `signed_up` | `sign_up` | — |
| `sticker_generated` | `sticker_generated` | `style` |
| `checkout_started` | `begin_checkout` | `plan` |
| `payment_completed` | `purchase` | `value`、`currency`、`transaction_id`、`plan` |

## 繼續學習

- PostHog 官網 **Tutorials**：一篇解決一個實際問題。
- PostHog 官網 **Docs**：每個功能的完整說明，介面改版時以這裡為準。
- PostHog AI：問它「這張圖是怎麼做的」，讓它一步一步解釋。
- Google Analytics 說明中心：GA4 介面與名稱以這裡為準；「示範帳戶」可以用 Google 官方商店的真實資料練習。
