# 《撐得住的系統：系統架構設計實作課》全書大綱

共用規範：根目錄 `STYLE_GUIDE.md`。讀者：國小高年級到國中、對「網站和 App 背後怎麼運作」好奇的學生，以及沒有工程背景的大人。

**寫法規則**
- 全書用同一個例子貫穿：班級訂午餐的網站「午餐通」，從一個班用到全台灣用。虛構，不用任何真實公司的內部資料。
- 三條實作路線：紙筆與角色扮演、試算表或「架構實驗室」網頁（`src/files/lab.html`）、Colab 的 Python（只用標準函式庫）。
- 每章的 Python 原始檔在 `scripts/snippets/chNN.py`，內容和章節裡的程式相同；`scripts/run_code_blocks.py` 會把章節裡每段程式實際跑一次。
- 雲端章節（15–18）的重點是「這個服務解決架構上的哪個問題」，不是操作步驟。價格、免費額度、服務名稱以撰寫時（2026 年 12 月）為準，書中提醒讀者查官方定價頁。
- 需要信用卡註冊的雲端帳號不列為必做；必做的雲端活動只用公開的文件、定價計算機與狀態頁。
- 不放圖片檔，ASCII 圖每行 ≤64 欄、直排、CJK 後面不畫右邊框。

## 查證過的事實（2026-12）
- AWS 免費方案：2025-07-15 起新帳號改為點數制，註冊送 100 美元、完成任務最多再 100 美元；Free plan 最長 6 個月；另有 30 多項永久免費額度（Lambda 每月 100 萬次請求、DynamoDB 25 GB）。
- Google Cloud：新客戶 300 美元、90 天試用，需信用卡；20 多項永久免費額度（e2-micro 一台、Cloud Storage 5 GB、Cloud Run 每月 200 萬次請求、BigQuery 每月 1 TB 查詢）。
- Cloudflare Workers 免費方案：每天 10 萬次請求；D1 5 GB；R2 無流出流量費用；Queues 每天 1 萬次操作；Durable Objects 免費方案可用。
- 事故：2025-10-20 AWS us-east-1（DynamoDB 的 DNS 管理系統競態條件，端點變成空紀錄，持續十多小時）；2025-06-12 Google Cloud（Service Control 讀到帶空白欄位的政策資料而當掉，資料數秒內同步全球；us-central1 因重啟時缺少隨機指數退避而拖更久；連帶影響 Cloudflare Workers KV）；2025-11-18 Cloudflare（資料庫權限調整使 Bot Management 的特徵檔變成兩倍大，超過代理程式的上限，11:20 UTC 起全球錯誤，約 3 小時後主要流量恢復、約 6 小時完全恢復）。
- AWS 亞太區（台北）`ap-east-2`：2025-06 開放，三個可用區。Google Cloud `asia-east1`（台灣，彰化），三個 zone。Cloudflare 網路 330 多個城市。
- Cloudflare Workers 免費方案每次呼叫 10 毫秒處理器時間；超過每日額度時該類操作回應錯誤，隔天（UTC 00:00）重算，不會自動收費。KV 免費每天 10 萬次讀取；Hyperdrive 免費每天 10 萬次查詢。
- Cloud Functions 已改名 Cloud Run functions。

## 章節
- 00-前言：給誰、午餐通、三條路線、工具、雲端帳號的提醒、全書地圖。
- 01 架構在設計什麼：功能與非功能需求、七個品質、取捨、最簡單的架構圖、單點故障、過早的複雜。
- 02 一個請求的旅程：IP、DNS、HTTP 方法與狀態碼、無狀態、API、延遲的三個來源與常用時間表。
- 03 估算：每秒請求數、儲存、頻寬、尖峰係數、讀寫比；全台灣午餐通的完整估算。
- 04 擴充與負載平衡：垂直與水平、無狀態、分配方法、健康檢查、自動擴充。
- 05 資料庫：表格、主鍵外鍵、索引、交易與 ACID、競爭條件、正規化（SQLite 實測）。
- 06 複寫、分片與 NoSQL：主從、複寫延遲、分片鍵、一致性雜湊、四類 NoSQL。
- 07 快取：命中率、旁路快取、TTL 與主動刪除、LRU、雪崩與冷啟動。
- 08 CDN 與物件儲存：靜態與動態、物件儲存、邊緣節點、指紋檔名、流出流量、邊緣運算。
- 09 佇列與非同步：同步與非同步、削峰、至少一次、冪等、發布訂閱、背壓、死信佇列。
- 10 一致性與分散式：兩位將軍、CAP、強一致與最終一致、W+R>N、共識、Saga。
- 11 可用性與容錯：幾個九、串聯並聯、可用區與區域、RTO/RPO、逾時重試退避斷路器、降級、三次真實事故。
- 12 可觀測性與部署：指標日誌追蹤、百分位數、SLI/SLO/錯誤預算、警報、滾動/藍綠/金絲雀、功能開關、不究責檢討。
- 13 安全與成本：驗證與授權、最小權限、縱深防禦、加密與機密、限流（權杖桶）、DDoS/WAF、雲端帳單的組成。
- 14 雲端的基本觀念：IaaS/PaaS/無伺服器、受管服務、區域/可用區/邊緣、控制面與資料面、共同責任、計價、綁定、IaC、看懂服務的八個問題。
- 15 AWS 服務地圖：EC2、Lambda、ECS/EKS/Fargate、S3、RDS/Aurora、DynamoDB、ElastiCache、SQS/SNS/EventBridge、CloudFront、Route 53、ELB、IAM、CloudWatch；兩種參考架構；常見的坑。
- 16 Google Cloud 服務地圖：Compute Engine、Cloud Run、GKE、Cloud Storage、Cloud SQL、Spanner、Firestore、Bigtable、BigQuery、Pub/Sub、Cloud Tasks、全球負載平衡；與 AWS 的對照。
- 17 Cloudflare 服務地圖：擋在前面（DNS、CDN、DDoS、WAF、Turnstile、Waiting Room、Tunnel）與蓋在上面（Workers、R2、D1、KV、Durable Objects、Queues）；四種儲存的一致性。
- 18 三朵雲怎麼選、怎麼搭：比較表、積木對照、影響選擇的因素、午餐通三種規模、混搭、多雲、資料重力、離開的計畫。
- 19 四道經典設計題：六個步驟；短網址、聊天室、動態牆、搶票。
- 20 專題：設計文件、架構模擬器、事故桌上演習、三朵雲的帳單、上線一個小服務（需家長陪同）。
- 附錄 A 數字速查；B 問題與服務對照表；C 設計檢查表；D 名詞對照表（`scripts/make_glossary.py` 產生）。
