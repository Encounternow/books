# 《看懂使用者行為：數位行銷與產品數據分析實作課》全書大綱

共用規範：根目錄 `STYLE_GUIDE.md`。檔名 `src/NN-章名.md`。

讀者：國小高年級到國中、對網站與「怎麼讓更多人用」有興趣的學生，以及剛開始要看產品數據的大人（行銷、PM、工程師、小店老闆）。數學只用到加減乘除、百分比與比例。

**工具與寫法規則**
- 兩條實作路線並行，每章都要兩條都能做：
  - **A 試算表路線**：用 `src/data/stickerlab_events.csv`（虛構網站「貼圖工坊 StickerLab」8 週、11,461 筆事件、3,487 位訪客）在 Google 試算表手算。不需要任何帳號以外的東西。
  - **B PostHog（與 GA4）路線**：家長申請 PostHog Cloud 免費帳號（PostHog 不收未滿 18 歲的帳號，所以帳號擁有者是家長），學生在旁邊操作。資料來源有二：第 3 章架的「貼圖工坊 mini」練習網站（`src/files/stickerlab-mini/`），以及用 `src/data/import_to_posthog.py` 匯入的練習資料集。
- 書裡引用的練習資料數字一律由 `scripts/compute_numbers.py` 算出；改資料要重跑 `scripts/make_dataset.py` 並更新所有章節數字。
- PostHog 介面名稱用英文原文（Product analytics、New insight、Trends……），第一次出現附中文說明。介面會改版，寫「大約在哪裡」與「找什麼字」，不寫死座標。
- 免費額度、價格以撰寫時（2026 年 11 月）官網為準，書中註明會變動。
- 不放圖片檔，介面與圖表用 ASCII 或 Markdown 表格示意。
- 隱私：練習網站不收真名、不記使用者輸入的文字、不放任何付款欄位；錄影要遮罩輸入框；只邀請家人朋友，並先告知。

## 章節

- 00-前言：給誰、三個核心與其他常用分析、兩條路線、準備工具、建議學習順序（Web analytics → Trends → Funnel → Cohort + Retention → Session replay）、全書地圖、隱私三原則。
- 01-行銷與使用者旅程：行銷是什麼、5C 局面分析、5P（含 7P）行銷組合與數據驗證、數位行銷多了什麼、流量來源、轉換、AARRR 漏斗、指標 vs 虛榮指標。
- 02-事件屬性與人：事件、屬性、distinct_id、人（person）、session、autocapture、$pageview、自訂事件、UTM。
- 03-架設你的實驗站：申請 PostHog、建專案（時區、週起始日）、架貼圖工坊 mini、本機與 GitHub Pages、Activity 看即時事件、匯入練習資料。
- 04-WebAnalytics：訪客、瀏覽數、工作階段、跳出率、熱門頁、來源與 UTM、裝置、與 GA 的比較。
- 05-Insight與Trends：好問題的寫法、Total count vs Unique users、時間粒度、Breakdown、Formula、Dashboard。
- 06-Funnel漏斗：步驟轉換率 vs 整體轉換率、流失最大的一步、轉換時間窗、依來源與裝置拆開、從漏斗跳到錄影。
- 07-Cohort分群：行為條件 vs 屬性條件、動態 vs 靜態、用分群篩選與比較任何圖。
- 08-Retention留存：留存表（三角形）、第 0 週、曲線變平、付費 vs 免費、訂閱制為什麼最看重。
- 09-Paths與Lifecycle：路徑圖、從某頁出發或到某頁為止、Lifecycle 的新／回流／復活／沉睡、漏水的桶子、Stickiness 與 DAU÷WAU。
- 10-操作錄影與熱點圖：開錄影、遮罩、rage click 與 dead click、播放清單、Heatmap 與捲動深度。
- 11-AB測試：假設、對照組與實驗組、feature flag、樣本數直覺、不要偷看、PostHog Experiments。
- 12-問卷與AI：問卷種類、好題目壞題目、取消原因、NPS；PostHog AI 怎麼問、怎麼驗證；官網 Tutorials 與 Docs。
- 13-指標與單位經濟：北極星、輸入指標與指標樹、領先／落後指標、ARPPU、LTV、CAC、回本期、古德哈特定律。
- 14-歸因：接觸點、六種規則模型手算、直接流量高估、練習資料第一次 vs 最後一次接觸、資料驅動、暗社群、增量測試。
- 15-埋點與資料陷阱：追蹤計畫、命名、前端 vs 後端、identify／reset、資料品質、辛普森悖論、倖存者偏差、回歸平均、新奇效應、多重比較。
- 16-GoogleAnalytics4：結構、四種事件、建議事件、自訂維度、重要事件、參與率、使用者獲取 vs 流量獲取、探索、資料保留；練習網站加裝 ga.js。
- 17-隱私法規與工具選擇：三種分析、台灣個資法（含 2025 修正）、GDPR 與 Cookie 同意、同意橫幅實作、GA4／PostHog／其他工具比較。
- 18-專題：三個專題＋報告格式。
- 附錄 A：PostHog 與 GA4 操作速查。附錄 B：資料集欄位、試算表公式。附錄 C：隱私與數據倫理檢查表。附錄 D：名詞對照表。
