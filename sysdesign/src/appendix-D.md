# 附錄 D　名詞對照表

依英文字母排序。「章」是第一次詳細介紹的章節。同一個名詞在多章出現時，只列第一次。

| 中文 | 英文 | 一句話解釋 | 章 |
|---|---|---|---|
| ACID | ACID | 交易的四項保證：原子性、一致性、隔離性、持久性。 | 5 |
| AWS 內容傳遞網路 | Amazon CloudFront | AWS 的 CDN。 | 15 |
| AWS 監控 | Amazon CloudWatch | AWS 的指標、日誌與警報服務。 | 15 |
| AWS 鍵值資料庫 | Amazon DynamoDB | AWS 的受管 NoSQL 資料庫。 | 15 |
| AWS 虛擬機器 | Amazon EC2 | AWS 的虛擬機器服務。 | 15 |
| AWS 容器服務 | Amazon ECS / EKS / Fargate | AWS 上執行容器的三種服務。 | 15 |
| AWS 快取 | Amazon ElastiCache | AWS 的受管記憶體快取。 | 15 |
| AWS 關聯式資料庫 | Amazon RDS / Aurora | AWS 的受管關聯式資料庫。 | 15 |
| AWS 網域名稱服務 | Amazon Route 53 | AWS 的 DNS 服務。 | 15 |
| AWS 物件儲存 | Amazon S3 | AWS 的物件儲存服務。 | 15 |
| AWS 發布訂閱 | Amazon SNS | AWS 的發布訂閱與通知服務。 | 15 |
| AWS 訊息佇列 | Amazon SQS | AWS 的訊息佇列服務。 | 15 |
| AWS 私有網路 | Amazon VPC | 在 AWS 上隔離出的私有網路。 | 15 |
| 任播 | Anycast | 同一個 IP 位址由多個地點同時宣告，流量自動送往最近的一處。 | 16 |
| 應用程式介面 | API | 程式提供給其他程式呼叫的窗口。 | 2 |
| 非同步 | Asynchronous | 交出工作後不等結果，之後再處理。 | 9 |
| 至少一次 | At-least-once | 保證訊息會送達，但可能重複。 | 9 |
| 驗證 | Authentication | 確認使用者的身分。 | 13 |
| 授權 | Authorization | 確認使用者可以執行哪些操作。 | 13 |
| 自動擴充 | Auto Scaling | 依負載自動增減機器數量。 | 4 |
| 可用性 | Availability | 系統能正常提供服務的時間比例。 | 1 |
| 可用區 | Availability Zone (AZ) | 同一區域內彼此獨立的機房。 | 11 |
| AWS 函式服務 | AWS Lambda | AWS 的函式即服務，由事件觸發、按用量計費。 | 15 |
| AWS 架構指引 | AWS Well-Architected Framework | AWS 整理的六大支柱架構檢查準則。 | 15 |
| 信封背面的估算 | Back-of-the-envelope Estimation | 用簡單假設與四則運算求數量級的估算。 | 3 |
| 背壓 | Backpressure | 下游過載時讓上游放慢的機制。 | 9 |
| 頻寬 | Bandwidth | 每秒能傳輸的資料量。 | 3 |
| 六十二進位 | Base62 | 用數字與大小寫英文字母共 62 種符號表示數值。 | 19 |
| 無伺服器資料倉儲 | BigQuery | 以 SQL 分析巨量資料的無伺服器服務。 | 16 |
| 寬欄資料庫服務 | Bigtable | Google Cloud 的大規模寬欄資料庫。 | 16 |
| 藍綠部署 | Blue-Green Deployment | 準備兩套環境並一次切換流量的部署方式。 | 12 |
| 瓶頸 | Bottleneck | 限制整個系統處理能力的那個環節。 | 1 |
| 儲存桶 | Bucket | 物件儲存中放置物件的容器。 | 8 |
| 預算警報 | Budget Alert | 花費超過設定金額時發出的通知。 | 13 |
| 快取 | Cache | 暫存運算或查詢結果以加快之後讀取的地方。 | 7 |
| 旁路快取 | Cache-Aside | 先查快取，未命中再查資料庫並寫回快取的做法。 | 7 |
| 快取控制 | Cache-Control | 回應中指示可以如何快取的標頭。 | 8 |
| 命中 | Cache Hit | 要的資料在快取裡找到了。 | 7 |
| 快取失效 | Cache Invalidation | 讓過時的快取資料不再被使用。 | 7 |
| 未命中 | Cache Miss | 要的資料不在快取裡。 | 7 |
| 快取雪崩 | Cache Stampede | 熱門快取失效時大量請求同時湧向資料庫。 | 7 |
| 暖機 | Cache Warming | 事先把常用資料載入快取。 | 7 |
| 金絲雀發布 | Canary Release | 先讓少量流量使用新版本的發布方式。 | 12 |
| 容量規劃 | Capacity Planning | 依預估的負載決定要準備多少資源。 | 3 |
| CAP 定理 | CAP Theorem | 網路分區時，一致性與可用性無法兼得。 | 10 |
| 連鎖故障 | Cascading Failure | 一個元件的故障引發其他元件接連故障。 | 11 |
| 內容傳遞網路 | CDN (Content Delivery Network) | 把內容快取在各地節點以就近提供的網路。 | 8 |
| 混沌工程 | Chaos Engineering | 刻意在系統中製造故障以驗證其韌性的做法。 | 20 |
| 斷路器 | Circuit Breaker | 失敗過多時暫停呼叫某服務的機制。 | 11 |
| 用戶端 | Client | 發出請求的一方，如瀏覽器或 App。 | 1 |
| 雲端運算 | Cloud Computing | 透過網路隨需租用運算、儲存等資源。 | 14 |
| 邊緣關聯式資料庫 | Cloudflare D1 | 以 SQLite 為基礎的無伺服器關聯式資料庫。 | 17 |
| 邊緣佇列 | Cloudflare Queues | Cloudflare 的訊息佇列服務。 | 17 |
| 無流出費物件儲存 | Cloudflare R2 | 相容 S3 介面、不收流出流量費用的物件儲存。 | 17 |
| 通道 | Cloudflare Tunnel | 讓源站主動連出、不必開放連入連接埠的連線方式。 | 17 |
| 邊緣運算平台 | Cloudflare Workers | 在全球邊緣節點執行程式的無伺服器平台。 | 17 |
| Google Cloud 無伺服器容器 | Cloud Run | 執行容器並自動擴充、可縮到零的服務。 | 16 |
| Google Cloud 函式服務 | Cloud Run functions | Google Cloud 的函式即服務。 | 16 |
| Google Cloud 關聯式資料庫 | Cloud SQL / AlloyDB | Google Cloud 的受管關聯式資料庫。 | 16 |
| Google Cloud 物件儲存 | Cloud Storage | Google Cloud 的物件儲存服務。 | 16 |
| Google Cloud 工作佇列 | Cloud Tasks | 可控制速率與延後執行的工作佇列。 | 16 |
| 冷啟動（快取） | Cold Start (Cache) | 快取是空的、所有請求都未命中的狀態。 | 7 |
| 冷啟動（無伺服器） | Cold Start (Serverless) | 無伺服器程式閒置後首次啟動的額外延遲。 | 14 |
| Google Cloud 虛擬機器 | Compute Engine | Google Cloud 的虛擬機器服務。 | 16 |
| 共識演算法 | Consensus Algorithm | 讓多台機器對某個值達成一致決定的方法。 | 10 |
| 一致性 | Consistency | 所有人讀到的資料正確且彼此相同。 | 1 |
| 一致性雜湊 | Consistent Hashing | 增減節點時只需搬動少量資料的分配方法。 | 6 |
| 消費者 | Consumer / Worker | 從佇列取出訊息並處理的一方。 | 9 |
| 容器 | Container | 把程式與其相依項目打包成標準單位的技術。 | 14 |
| 控制面 | Control Plane | 負責建立與管理資源的系統。 | 14 |
| 資料庫 | Database | 負責保存與查詢資料的程式。 | 1 |
| 資料重力 | Data Gravity | 資料量越大越難搬移，並吸引應用靠近的現象。 | 18 |
| 資料面 | Data Plane | 實際處理使用者請求的系統。 | 14 |
| 資料落地 | Data Residency | 資料必須存放於特定地理位置的要求。 | 18 |
| 資料倉儲 | Data Warehouse | 專為大量資料分析而設計的資料庫。 | 16 |
| 分散式阻斷服務攻擊 | DDoS | 用大量流量癱瘓服務的攻擊。 | 13 |
| 死信佇列 | Dead Letter Queue (DLQ) | 存放多次處理失敗的訊息的佇列。 | 9 |
| 決策矩陣 | Decision Matrix | 以準則與權重比較多個方案的表格。 | 18 |
| 解耦 | Decoupling | 讓元件之間不直接依賴彼此的狀態。 | 9 |
| 縱深防禦 | Defense in Depth | 以多層彼此獨立的防護降低風險。 | 13 |
| 部署 | Deployment | 把新版本放到正式環境。 | 12 |
| 設計文件 | Design Doc | 動手實作前說明設計與取捨、供他人審查的文件。 | 20 |
| 設計審查 | Design Review | 由其他人檢視設計並提出問題的過程。 | 20 |
| 離散事件模擬 | Discrete Simulation | 以一格一格的時間推進來模擬系統行為的方法。 | 20 |
| 分散式系統 | Distributed System | 由多台靠網路溝通的機器共同組成的系統。 | 10 |
| 網域名稱系統 | DNS (Domain Name System) | 把網域名稱查成 IP 位址的系統。 | 2 |
| 文件資料庫 | Document Database | 以類似 JSON 的文件為單位儲存的資料庫。 | 6 |
| 網域名稱 | Domain Name | 給人記的網站名字。 | 2 |
| 持久物件 | Durable Objects | 全球唯一執行個體、附帶儲存的有狀態物件。 | 17 |
| 動態內容 | Dynamic Content | 依使用者或即時資料產生的內容。 | 8 |
| 邊緣運算 | Edge Computing | 在靠近使用者的節點上執行程式。 | 8 |
| 邊緣節點 | Edge / PoP | CDN 分布在各地、靠近使用者的機房。 | 8 |
| 流出流量 | Egress | 從雲端機房傳到外部網路的資料量。 | 8 |
| AWS 負載平衡 | Elastic Load Balancing (ALB / NLB) | AWS 的負載平衡器家族。 | 15 |
| 靜態加密 | Encryption at Rest | 資料儲存時加密。 | 13 |
| 傳輸中加密 | Encryption in Transit | 資料在網路傳輸時加密。 | 13 |
| 錯誤預算 | Error Budget | 在 SLO 之下允許的失敗額度。 | 12 |
| 事件串流 | Event Stream | 依序保存、可重複讀取的事件紀錄。 | 9 |
| 最終一致性 | Eventual Consistency | 副本暫時可能不同，但最後會趨於一致。 | 10 |
| 淘汰策略 | Eviction Policy | 快取滿了時決定丟掉哪些資料的規則。 | 7 |
| 指數退避 | Exponential Backoff | 每次重試前的等待時間逐次加倍。 | 11 |
| 函式即服務 | FaaS | 以單一函式為單位、由事件觸發執行的服務。 | 14 |
| 故障轉移 | Failover | 主要元件故障時由備用元件接手。 | 6 |
| 扇出 | Fan-out | 一次寫入被複製或分送到多個目的地。 | 19 |
| 讀取時扇出 | Fan-out on Read | 讀取時才向各來源蒐集內容。 | 19 |
| 寫入時扇出 | Fan-out on Write | 發文時就把內容分送給所有追蹤者。 | 19 |
| 容錯 | Fault Tolerance | 部分元件故障時系統仍能提供服務的能力。 | 11 |
| 功能開關 | Feature Flag | 不需重新部署即可開關功能的機制。 | 12 |
| 費米估算 | Fermi Estimation | 靠常識與分解來估計未知數量的方法。 | 3 |
| 即時文件資料庫 | Firestore | 可把資料變更即時同步到用戶端的文件資料庫。 | 16 |
| 外鍵 | Foreign Key | 指向另一張表主鍵的欄位。 | 5 |
| 全表掃描 | Full Table Scan | 逐列檢查整張表來找資料。 | 5 |
| 功能需求 | Functional Requirement | 系統必須提供的功能。 | 1 |
| Google Cloud 受管 Kubernetes | GKE (Google Kubernetes Engine) | Google Cloud 的受管 Kubernetes 服務。 | 16 |
| 優雅降級 | Graceful Degradation | 部分功能失效時仍提供核心功能。 | 11 |
| 雜湊碰撞 | Hash Collision | 兩個不同的輸入得到相同的雜湊值。 | 19 |
| 健康檢查 | Health Check | 定時確認伺服器是否正常的機制。 | 4 |
| 命中率 | Hit Rate | 命中次數佔全部讀取次數的比例。 | 7 |
| 水平擴充 | Horizontal Scaling (Scale Out) | 增加機器數量來提高處理能力。 | 4 |
| 熱點 | Hot Spot | 負載明顯高於其他部分的分片或資料。 | 6 |
| HTTP | HTTP | 瀏覽器和伺服器之間請求與回應的格式。 | 2 |
| 方法 | HTTP Method | 請求要做的動作，如 GET、POST。 | 2 |
| 混合雲 | Hybrid Cloud | 同時使用公有雲與自有機房。 | 18 |
| 連線加速 | Hyperdrive | 為既有資料庫提供連線池與查詢快取的服務。 | 17 |
| 基礎設施即服務 | IaaS | 出租虛擬機器、網路等基礎資源的服務。 | 14 |
| 身分與存取管理 | IAM | 控制誰能對哪些資源做什麼的機制。 | 13 |
| 冪等鍵 | Idempotency Key | 用來辨識重複操作的唯一編號。 | 9 |
| 冪等 | Idempotent | 執行一次與執行多次的結果相同。 | 9 |
| 索引 | Index | 為了加快查詢而另外維護的排序結構。 | 5 |
| 基礎設施即程式碼 | Infrastructure as Code (IaC) | 用程式碼描述並建立基礎設施。 | 14 |
| 庫存保留 | Inventory Hold | 在付款完成前暫時鎖定庫存，逾時釋出。 | 19 |
| IP 位址 | IP Address | 網路上每台機器的號碼。 | 2 |
| 隔離空間 | Isolate | 在同一程序內互相隔離的輕量執行環境。 | 17 |
| 隨機抖動 | Jitter | 在等待時間中加入隨機，以分散重試。 | 11 |
| 聯結 | JOIN | 查詢時把多張表依關聯欄位組合起來。 | 5 |
| JSON | JSON | 一種常用的資料交換格式。 | 2 |
| 鍵值資料庫 | Key-Value Store | 以鍵存取對應值的資料庫。 | 6 |
| 延遲 | Latency | 一個請求從送出到得到回應所花的時間。 | 1 |
| 最少連線 | Least Connections | 把請求分給目前工作最少的伺服器。 | 4 |
| 最小權限 | Least Privilege | 只給予完成工作所需的最少權限。 | 13 |
| 負載平衡器 | Load Balancer | 把請求分配給多台伺服器的元件。 | 4 |
| 負載測試 | Load Testing | 以模擬的流量測試系統承受能力。 | 20 |
| 鎖 | Lock | 讓同一時間只有一方能修改某筆資料的機制。 | 5 |
| 日誌 | Logs | 系統產生的事件文字紀錄。 | 12 |
| 最近最少使用 | LRU (Least Recently Used) | 優先淘汰最久沒被使用的資料。 | 7 |
| 受管服務 | Managed Service | 由服務商負責維運的服務。 | 14 |
| 訊息佇列 | Message Queue | 暫存訊息、讓接收方依序取出處理的元件。 | 9 |
| 指標 | Metrics | 隨時間記錄的數值資料。 | 12 |
| 多重要素驗證 | MFA | 用兩種以上的方式確認身分。 | 13 |
| 遷移 | Migration | 把系統或資料從一個環境搬到另一個環境。 | 18 |
| 最小可行產品 | Minimum Viable Product (MVP) | 只包含核心功能、可以實際使用的最初版本。 | 20 |
| 多雲 | Multi-cloud | 同時使用兩家以上的雲端服務商。 | 18 |
| 網路分區 | Network Partition | 一部分機器與另一部分無法互相通訊。 | 10 |
| 幾個九 | Nines | 以百分比中 9 的個數表示可用性的說法。 | 11 |
| 非功能需求 | Non-functional Requirement | 系統在效能、可靠度、成本等方面要達到的程度。 | 1 |
| 正規化 | Normalization | 把重複的資料拆開，讓每件事實只存一處。 | 5 |
| NoSQL | NoSQL | 不採用傳統關聯式模型的資料庫統稱。 | 6 |
| 物件儲存 | Object Storage | 以鍵存取整個檔案的大容量儲存服務。 | 8 |
| 可觀測性 | Observability | 從系統對外的訊號推知內部狀況的能力。 | 12 |
| 數量級 | Order of Magnitude | 以 10 倍為單位的大小等級。 | 3 |
| 源站 | Origin | 內容的原始來源伺服器。 | 8 |
| 平台即服務 | PaaS | 使用者只需提供程式，由平台負責執行的服務。 | 14 |
| 尖峰係數 | Peak Factor | 尖峰流量除以平均流量。 | 3 |
| 尖峰流量 | Peak Traffic | 一段時間內最高的流量。 | 3 |
| 百分位數 | Percentile | 表示有多少比例的資料小於某個值。 | 12 |
| 輪詢 | Polling | 用戶端定期向伺服器詢問有無新資料。 | 19 |
| 事後檢討 | Postmortem | 事故後分析原因與改善措施的報告。 | 11 |
| 預先簽章網址 | Presigned URL | 帶有限時授權、可直接存取物件儲存的網址。 | 8 |
| 主資料庫 | Primary | 負責接受寫入的那台資料庫。 | 6 |
| 主鍵 | Primary Key | 唯一識別資料表中每一列的欄位。 | 5 |
| 生產者 | Producer | 把訊息放進佇列的一方。 | 9 |
| Google Cloud 專案 | Project | Google Cloud 上組織資源、權限與帳單的單位。 | 16 |
| 發布訂閱 | Publish/Subscribe (Pub/Sub) | 發布者送出事件，所有訂閱者各收到一份。 | 9 |
| Google Cloud 發布訂閱 | Pub/Sub | Google Cloud 的全球訊息服務。 | 16 |
| 清除 | Purge | 把 CDN 上的快取內容刪掉。 | 8 |
| 推播通知 | Push Notification | 由平台送到裝置、不需 App 在前景的通知。 | 19 |
| 每秒請求數 | QPS (Queries Per Second) | 系統每秒收到或處理的請求數。 | 3 |
| 仲裁 | Quorum | 進行讀寫或決策所需的最少成員數，通常為過半數。 | 10 |
| 競爭條件 | Race Condition | 多個操作交錯執行而產生錯誤結果的情況。 | 5 |
| 限流 | Rate Limiting | 限制單位時間內允許的請求數。 | 13 |
| 讀寫比 | Read/Write Ratio | 讀取次數與寫入次數的比例。 | 3 |
| 讀己之所寫 | Read-your-writes | 使用者一定讀得到自己剛寫入的資料。 | 10 |
| 轉址 | Redirect | 伺服器要求用戶端改往另一個網址。 | 19 |
| 備援 | Redundancy | 多準備的資源，用來在故障時接手。 | 4 |
| 參考架構 | Reference Architecture | 針對某類問題的標準設計範本。 | 18 |
| 區域 | Region | 雲端服務商在某個地理位置的一組機房。 | 11 |
| 關聯式資料庫 | Relational Database | 用互相關聯的表格來保存資料的資料庫。 | 5 |
| 副本 | Replica | 複製主資料庫資料、通常負責讀取的資料庫。 | 6 |
| 複寫 | Replication | 讓多台資料庫保有同一份資料。 | 6 |
| 複寫延遲 | Replication Lag | 副本落後主資料庫的時間。 | 6 |
| 請求 | Request | 用戶端送給伺服器的訊息。 | 2 |
| 回應 | Response | 伺服器回給用戶端的訊息。 | 2 |
| 重試 | Retry | 失敗後再次嘗試同一操作。 | 11 |
| 重試風暴 | Retry Storm | 大量用戶端同時重試造成的流量尖峰。 | 11 |
| 反向代理 | Reverse Proxy | 擋在伺服器前面、代為接收並轉送請求的元件。 | 17 |
| 回滾 | Rollback | 取消交易中已經做過的變更。 | 5 |
| 滾動更新 | Rolling Update | 分批替換機器上的版本。 | 12 |
| 輪流分配 | Round Robin | 依序把請求分給每一台伺服器。 | 4 |
| 來回時間 | Round-trip Time (RTT) | 訊號到對方再回來所花的時間。 | 2 |
| 復原點目標 | RPO (Recovery Point Objective) | 最多可容許遺失多久的資料。 | 11 |
| 復原時間目標 | RTO (Recovery Time Objective) | 故障後最多多久要恢復服務。 | 11 |
| 軟體即服務 | SaaS | 直接提供完成的軟體供使用的服務。 | 14 |
| 補償交易 | Saga | 以一連串可補償的步驟完成跨服務操作的做法。 | 10 |
| 擴充性 | Scalability | 藉由增加資源來承受更多負載的能力。 | 1 |
| 機密管理 | Secrets Management | 安全地保存與發放密碼、金鑰等機密。 | 13 |
| 伺服器 | Server | 接收請求、處理並回覆的一方。 | 1 |
| 無伺服器 | Serverless | 不需管理伺服器、依實際使用量計費的運算模式。 | 14 |
| 服務帳戶 | Service Account | 代表程式而非人的身分。 | 16 |
| 工作階段 | Session | 伺服器為一位登入中的使用者保存的資訊。 | 4 |
| 分片 | Sharding | 把資料切開分散到多台資料庫。 | 6 |
| 分片鍵 | Shard Key | 決定一筆資料屬於哪個分片的欄位。 | 6 |
| 共同責任模型 | Shared Responsibility Model | 劃分服務商與使用者安全責任的原則。 | 14 |
| 單點故障 | Single Point of Failure (SPOF) | 一旦故障就會讓整個系統停擺的零件。 | 1 |
| 服務水準協議 | SLA (Service Level Agreement) | 對客戶承諾的服務水準與賠償條件。 | 12 |
| 服務水準指標 | SLI (Service Level Indicator) | 衡量服務品質的量化指標。 | 12 |
| 服務水準目標 | SLO (Service Level Objective) | 對 SLI 設定的目標值。 | 12 |
| 全球分散式資料庫 | Spanner | 可跨區域水平擴充且強一致的關聯式資料庫。 | 16 |
| 腦裂 | Split Brain | 系統中同時出現多個自認為主要的節點。 | 10 |
| SQL | SQL | 用來查詢與操作關聯式資料庫的語言。 | 5 |
| SQL 注入 | SQL Injection | 藉由輸入惡意字串改變資料庫查詢的攻擊。 | 13 |
| 狀態 | State | 系統記住的、會影響之後行為的資料。 | 4 |
| 無狀態 | Stateless | 伺服器不記得前一個請求，每次都要重新帶上資訊。 | 2 |
| 靜態內容 | Static Content | 對所有人都相同、很少改變的檔案。 | 8 |
| 狀態碼 | Status Code | 回應裡表示結果的三位數。 | 2 |
| 強一致性 | Strong Consistency | 寫入成功後任何讀取都得到最新值。 | 10 |
| 同步 | Synchronous | 發出請求後等待結果才繼續。 | 9 |
| 系統架構 | System Architecture | 系統由哪些零件組成、彼此怎麼連接與分工。 | 1 |
| 系統設計面試 | System Design Interview | 以開放式題目評估架構設計能力的面試。 | 19 |
| 資料表 | Table | 由列與欄組成的一組資料。 | 5 |
| 桌上演習 | Tabletop Exercise | 以討論方式模擬事故處理的演練。 | 20 |
| 尾端延遲 | Tail Latency | 最慢的那一小部分請求的延遲。 | 12 |
| 吞吐量 | Throughput | 單位時間內系統能處理的請求數。 | 1 |
| 逾時 | Timeout | 等待回應的最長時間。 | 11 |
| 權杖桶 | Token Bucket | 以固定速率補充權杖來控制請求速度的演算法。 | 13 |
| 主題 | Topic | 發布訂閱中事件的分類頻道。 | 9 |
| 總持有成本 | Total Cost of Ownership (TCO) | 包含人力與維運在內的全部成本。 | 18 |
| 追蹤 | Traces | 一個請求經過各元件的路徑與耗時紀錄。 | 12 |
| 取捨 | Trade-off | 為了得到某個好處而放棄另一個好處。 | 1 |
| 交易 | Transaction | 一組必須全部成功或全部取消的操作。 | 5 |
| 存活時間 | TTL (Time To Live) | 一筆快取資料可以被記住多久。 | 2 |
| 真人驗證 | Turnstile | 不需使用者解題的真人驗證服務。 | 17 |
| 兩位將軍問題 | Two Generals' Problem | 說明在不可靠通道上無法達成確定共識的思想實驗。 | 10 |
| 供應商綁定 | Vendor Lock-in | 因依賴特定服務商而難以轉移的情況。 | 14 |
| 垂直擴充 | Vertical Scaling (Scale Up) | 把機器換成更強的來提高處理能力。 | 4 |
| 虛擬機器 | Virtual Machine (VM) | 在實體機器上以軟體模擬出的獨立電腦。 | 14 |
| 虛擬節點 | Virtual Node | 讓一台機器在雜湊環上佔多個位置以求平均。 | 6 |
| 網頁應用程式防火牆 | WAF | 過濾惡意 HTTP 請求的防護。 | 13 |
| 等候室 | Waiting Room | 流量過大時讓訪客排隊的服務。 | 17 |
| 全雙工連線 | WebSocket | 用戶端與伺服器之間長時間保持的雙向連線。 | 19 |
| 寬欄資料庫 | Wide-Column Store | 以列鍵排序、每列欄位可不同的資料庫。 | 6 |
| 全球鍵值儲存 | Workers KV | 最終一致、適合讀多寫少的全球鍵值儲存。 | 17 |
| 寫入放大 | Write Amplification | 一次邏輯上的寫入造成多次實際寫入。 | 19 |
| 零信任 | Zero Trust | 不因位於內部網路就預設信任，每次存取都驗證。 | 17 |
