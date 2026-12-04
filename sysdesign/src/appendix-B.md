# 附錄 B　問題與服務對照表

這張表從「要解決的問題」出發，列出對應的積木、它在本書的章節，以及三家雲端平台上常用的服務。

使用方式：先在左邊找到你遇到的問題，確認真的需要這塊積木（最後一欄提醒什麼時候不需要），再看各家對應的服務名稱。

> 服務名稱以 2026 年 12 月為準，各家會改名、新增或下架服務。（無）表示該平台沒有直接對應的受管服務，不代表做不到。

## 運算：程式在哪裡跑

| 要解決的問題 | 積木 | 章 | AWS | Google Cloud | Cloudflare | 什麼時候不需要 |
|---|---|---|---|---|---|---|
| 需要一台可以完全控制的機器 | 虛擬機器 | 14 | EC2 | Compute Engine | （無） | 能用受管服務時 |
| 尖峰與離峰差很多 | 自動擴充 | 4 | EC2 Auto Scaling | 受管執行個體群組 | 內建於 Workers | 流量穩定時 |
| 想交出容器，不管機器 | 無伺服器容器 | 14 | ECS on Fargate | Cloud Run | Containers | |
| 只想寫一個由事件觸發的函式 | 函式 | 14 | Lambda | Cloud Run functions | Workers | 需要長時間執行時 |
| 團隊需要 Kubernetes | 容器編排 | 14 | EKS | GKE | （無） | 服務不多時 |
| 讓程式在離使用者最近的地方執行 | 邊緣運算 | 8、17 | Lambda@Edge、CloudFront Functions | （主要靠 CDN 與全球負載平衡） | Workers | 資料都在單一區域時 |

## 入口：流量怎麼進來

| 要解決的問題 | 積木 | 章 | AWS | Google Cloud | Cloudflare | 什麼時候不需要 |
|---|---|---|---|---|---|---|
| 把網域名稱指到系統 | DNS | 2 | Route 53 | Cloud DNS | DNS | 一定需要 |
| 把請求分給多台機器、踢掉壞的 | 負載平衡 | 4 | ELB（ALB、NLB） | Cloud Load Balancing | Load Balancing | 只有一個執行個體，或平台已內建 |
| 靜態內容離使用者太遠、源站頻寬吃緊 | CDN | 8 | CloudFront | Cloud CDN | CDN | 幾乎都值得用 |
| API 需要統一的驗證、限流、版本 | API 閘道 | 13 | API Gateway | API Gateway、Apigee | Workers、API Shield | API 很少時 |
| 流量暴增時讓人排隊 | 等候室 | 9、19 | （用佇列自行實作） | （用佇列自行實作） | Waiting Room | 沒有瞬間尖峰時 |
| 自動取得與更新 HTTPS 憑證 | 憑證管理 | 13 | Certificate Manager | Certificate Manager | SSL/TLS | 一定需要 |

## 儲存：檔案放哪裡

| 要解決的問題 | 積木 | 章 | AWS | Google Cloud | Cloudflare | 什麼時候不需要 |
|---|---|---|---|---|---|---|
| 存大量的檔案、照片、備份 | 物件儲存 | 8 | S3 | Cloud Storage | R2 | 檔案很少時可以先不用 |
| 虛擬機器需要磁碟 | 區塊儲存 | 15 | EBS | Persistent Disk | （無） | 不用虛擬機器時 |
| 多台機器共用同一批檔案 | 共用檔案系統 | 15 | EFS | Filestore | （無） | 能改用物件儲存時 |
| 圖片要依裝置縮放、轉檔 | 圖片處理 | 8 | （Lambda 自行處理） | （Cloud Run 自行處理） | Images | 圖片不多時 |

## 資料庫

| 要解決的問題 | 積木 | 章 | AWS | Google Cloud | Cloudflare | 什麼時候不需要 |
|---|---|---|---|---|---|---|
| 需要交易、彈性查詢的核心資料 | 關聯式資料庫 | 5 | RDS、Aurora | Cloud SQL、AlloyDB | D1 | 幾乎都需要一個 |
| 讀取太多 | 讀取副本 | 6 | RDS／Aurora 讀取副本 | Cloud SQL 讀取副本 | D1 讀取複寫 | 快取就能解決時 |
| 資料庫壞了要自動接手 | 高可用（跨可用區） | 6、11 | RDS Multi-AZ、Aurora | Cloud SQL 高可用 | 平台內建 | 可以接受幾小時停機時 |
| 存取方式單純、量極大、要穩定低延遲 | 鍵值或文件資料庫 | 6 | DynamoDB | Firestore、Bigtable | KV、Durable Objects | 資料量不大、查詢多變時 |
| 要水平擴充、又要 SQL 與強一致 | 分散式關聯式資料庫 | 6、10 | Aurora DSQL | Spanner | （無） | 單一資料庫撐得住時 |
| 資料變更要即時推到用戶端 | 即時同步資料庫 | 16、19 | AppSync 搭配 DynamoDB | Firestore | Durable Objects | 不需要即時時 |
| 對大量歷史資料做分析 | 資料倉儲 | 16 | Redshift、Athena | BigQuery | （無；R2 上的資料可用其他工具查詢） | 資料量小，直接查副本即可 |
| 全文搜尋 | 搜尋引擎 | 6 | OpenSearch Service | （Vertex AI Search 或自行架設） | （無） | 資料庫的搜尋夠用時 |
| 「全世界只能有一個說了算」的協調 | 單一寫入點 | 10、17 | DynamoDB 條件式寫入、資料庫交易 | Spanner、Firestore 交易 | Durable Objects | 沒有競爭的資料 |

## 快取

| 要解決的問題 | 積木 | 章 | AWS | Google Cloud | Cloudflare | 什麼時候不需要 |
|---|---|---|---|---|---|---|
| 同樣的查詢被重複問很多次 | 記憶體快取 | 7 | ElastiCache | Memorystore | KV、Cache API | 加索引就夠快時 |
| 登入狀態要讓每台伺服器都讀得到 | 共用的工作階段儲存 | 4 | ElastiCache、DynamoDB | Memorystore、Firestore | KV、Durable Objects | 用戶端自帶權杖時 |
| API 回應每個人都一樣 | 邊緣快取 | 8 | CloudFront | Cloud CDN | CDN | 回應因人而異時 |

## 訊息與非同步

| 要解決的問題 | 積木 | 章 | AWS | Google Cloud | Cloudflare | 什麼時候不需要 |
|---|---|---|---|---|---|---|
| 尖峰時工作做不完；工作可以晚點做 | 訊息佇列 | 9 | SQS | Pub/Sub、Cloud Tasks | Queues | 流量小、處理快時 |
| 一件事要通知很多個系統 | 發布訂閱 | 9 | SNS、EventBridge | Pub/Sub、Eventarc | Queues 搭配 Workers | 只有一個接收者時 |
| 大量連續的事件，要能重播 | 事件串流 | 9 | Kinesis、MSK | Pub/Sub、Dataflow | Pipelines | 量不大時用佇列即可 |
| 多步驟、要重試與補償的流程 | 流程編排 | 10 | Step Functions | Workflows | Workflows | 流程只有一兩步時 |
| 定時執行工作 | 排程 | 9 | EventBridge Scheduler | Cloud Scheduler | Cron Triggers | |
| 控制呼叫外部服務的速度、延後執行 | 工作佇列 | 9、16 | SQS（延遲佇列） | Cloud Tasks | Queues（延遲傳遞） | |

## 安全與身分

| 要解決的問題 | 積木 | 章 | AWS | Google Cloud | Cloudflare | 什麼時候不需要 |
|---|---|---|---|---|---|---|
| 控制誰能對哪些資源做什麼 | 身分與存取管理 | 13 | IAM | IAM | 帳號權限與 API 權杖 | 一定需要 |
| 使用者的註冊與登入 | 使用者身分服務 | 13 | Cognito | Identity Platform、Firebase Authentication | （無；Access 用於內部系統） | 沒有登入功能時 |
| 資料庫不要暴露在網際網路上 | 私有網路 | 13 | VPC | VPC | Tunnel | 全部使用無伺服器的受管服務時 |
| 密碼、金鑰不要寫在程式裡 | 機密管理 | 13 | Secrets Manager | Secret Manager | Workers Secrets | 一定需要 |
| 管理加密用的金鑰 | 金鑰管理 | 13 | KMS | Cloud KMS | （平台代管） | 使用預設的靜態加密即可時 |
| 擋掉惡意的 HTTP 請求 | WAF | 13 | WAF | Cloud Armor | WAF | |
| 吸收大規模的攻擊流量 | DDoS 防護 | 13 | Shield | Cloud Armor | DDoS 防護 | 幾乎都需要基本的防護 |
| 限制每個使用者的請求速度 | 限流 | 13 | WAF、API Gateway | Cloud Armor、API Gateway | 限流規則 | |
| 分辨真人和程式 | 真人驗證 | 13、19 | WAF 的驗證功能 | reCAPTCHA | Turnstile | 沒有被濫用的風險時 |
| 讓員工安全地使用內部系統 | 零信任存取 | 17 | Verified Access | Identity-Aware Proxy | Access | 沒有內部系統時 |

## 觀測與營運

| 要解決的問題 | 積木 | 章 | AWS | Google Cloud | Cloudflare | 什麼時候不需要 |
|---|---|---|---|---|---|---|
| 看見系統現在的狀況、異常時通知 | 指標與警報 | 12 | CloudWatch | Cloud Monitoring | Workers 的觀測功能、Analytics | 一定需要 |
| 查出發生了什麼事 | 日誌 | 12 | CloudWatch Logs | Cloud Logging | Workers Logs、Logpush | 一定需要 |
| 一個請求的時間花在哪裡 | 分散式追蹤 | 12 | X-Ray | Cloud Trace | Workers 的觀測功能 | 只有一兩個服務時 |
| 誰改了什麼設定 | 稽核紀錄 | 13 | CloudTrail | Cloud Audit Logs | Audit Logs | 一定需要 |
| 用檔案描述並建立資源 | 基礎設施即程式碼 | 14 | CloudFormation、CDK | Infrastructure Manager | Wrangler 設定檔 | 只有一兩個資源時 |
| 花費異常時第一時間知道 | 預算警報 | 13 | Budgets | 預算與警報 | 用量通知 | 一定需要 |

三家都可以使用跨平台的開源工具 Terraform 來管理資源。

## 依情境的快速建議

| 情境 | 先考慮 |
|---|---|
| 一個人維護的小網站 | 靜態網站託管 + 無伺服器函式 + 一個小資料庫 |
| 圖片或影片很多 | 物件儲存 + CDN；比較各家的流出流量計價 |
| 一天只忙一小段時間 | 可以縮到零的無伺服器服務；尖峰前排程擴充 |
| 有限量、搶購 | 等候室 + 限流 + 單一寫入點 + 佇列 |
| 資料絕對不能錯 | 關聯式資料庫的交易；跨可用區的同步複寫 |
| 使用者遍布全球 | CDN；邊緣運算；資料放哪裡是最難的決定 |
| 即時聊天、多人協作 | 長連線 + 每個房間一個協調點 |
| 大量資料分析 | 把資料複製到資料倉儲，不要在線上資料庫跑 |
| 團隊只有兩三個人 | 盡量用受管服務；選團隊最熟悉的平台 |
