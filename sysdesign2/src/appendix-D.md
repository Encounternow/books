# 附錄 D　名詞對照表

依英文字母排序。「章」是第一次詳細介紹的章節。同一個名詞在多章出現時，只列第一次。

| 中文 | 英文 | 一句話解釋 | 章 |
|---|---|---|---|
| 確認 | Acknowledgement (ack) | 消費者回報訊息已處理完成。 | 2 |
| 寫入確認等級 | acks | 生產者要等多少副本寫入才視為成功的設定。 | 3 |
| 自適應位元率串流 | Adaptive Bitrate Streaming (ABR) | 播放器依網速逐段選擇畫質的串流方式。 | 20 |
| 放行速率 | Admission Rate | 等候室每單位時間允許進入的人數。 | 21 |
| 彙總管線 | Aggregation Pipeline | 把多個處理階段串接起來做資料運算的機制。 | 9 |
| 進階訊息佇列協定 | AMQP | RabbitMQ 主要使用的訊息通訊協定。 | 2 |
| 分析器 | Analyzer | 建立索引前對文字做斷詞與正規化的元件。 | 11 |
| 只增檔案 | AOF (Append-Only File) | 逐一記錄寫入指令的持久化方式。 | 8 |
| Cassandra | Apache Cassandra | 無主節點、可調一致性的開源寬欄資料庫。 | 10 |
| HBase | Apache HBase | 建立在 Hadoop 上、強一致的寬欄資料庫。 | 10 |
| Kafka | Apache Kafka | 使用最廣的開源日誌型訊息系統。 | 3 |
| Parquet | Apache Parquet | 常用的開放欄式檔案格式。 | 12 |
| Pulsar | Apache Pulsar | 佇列與日誌兼具、運算與儲存分離的訊息系統。 | 4 |
| Spark | Apache Spark | 通用的大規模資料處理引擎。 | 12 |
| 相容介面 | API-compatible Service | 使用與某軟體相同的通訊協定、但由服務商自行實作的服務。 | 17 |
| API 閘道 | API Gateway | 位於 API 前方，處理驗證、限流、路由的代理。 | 14 |
| 只增日誌 | Append-only Log | 只能在尾端加入、不能修改既有內容的紀錄。 | 1 |
| 應用程式伺服器 | Application Server | 實際執行應用程式碼的伺服器軟體。 | 14 |
| 近似最近鄰 | Approximate Nearest Neighbor (ANN) | 犧牲少許精確度以快速找到相近向量的搜尋。 | 11 |
| 架構決策紀錄 | Architecture Decision Record (ADR) | 記錄一項架構決定的背景、選項與理由的文件。 | 24 |
| 原子操作 | Atomic Operation | 不會被其他操作插入的單一步驟。 | 8 |
| 授權與請款 | Authorization and Capture | 先保留額度、之後才實際收款的兩步驟。 | 22 |
| 自動完成 | Autocomplete / Typeahead | 依已輸入的前綴即時提示完整查詢的功能。 | 23 |
| 自動分片 | Auto-sharding | 由資料庫自動切分並搬移資料。 | 13 |
| 多帳號組織 | AWS Organizations | 集中管理多個雲端帳號的機制。 | 17 |
| Cosmos DB | Azure Cosmos DB | Azure 上全球分布、多種介面與一致性等級的資料庫。 | 17 |
| 後端即服務 | Backend as a Service (BaaS) | 把資料庫、登入、儲存等後端功能打包提供的服務。 | 17 |
| 基準測試 | Benchmark | 在固定的條件下量測系統效能的測試。 | 24 |
| 系統配位 | Best Available Seating | 由系統自動分配目前最佳座位的方式。 | 21 |
| 綁定 | Binding | 連接交換機與佇列的規則。 | 2 |
| 位元率 | Bitrate | 每秒影片所用的資料量。 | 20 |
| 畫質階梯 | Bitrate Ladder | 一部影片所準備的一組解析度與位元率組合。 | 20 |
| 布隆過濾器 | Bloom Filter | 能確定「一定不存在」、偶有誤報的機率型結構。 | 6 |
| 代理 | Broker | 一台 Kafka 伺服器。 | 3 |
| BSON | BSON | MongoDB 儲存文件所用的二進位 JSON 格式。 | 9 |
| B 樹 | B-tree | 以固定大小的頁組成的平衡樹，原地更新，讀取穩定。 | 6 |
| 緩衝 | Buffer | 播放器已下載但尚未播放的影片。 | 20 |
| C10K 問題 | C10K Problem | 一台機器同時處理一萬條連線的挑戰。 | 14 |
| 召回 | Candidate Generation | 從海量內容中選出一批候選項目。 | 18 |
| CQL | Cassandra Query Language | Cassandra 的查詢語言，語法近似 SQL。 | 10 |
| 集中式日誌 | Centralized Logging | 把各機器的日誌收集到中央系統以便搜尋。 | 16 |
| 變更資料擷取 | Change Data Capture (CDC) | 讀取資料庫日誌，把資料變更轉成事件。 | 5 |
| 混沌工程 | Chaos Engineering | 刻意在系統中注入故障以驗證其韌性的做法。 | 20 |
| 切段 | Chunking | 把文件切成適合檢索的小段落。 | 11 |
| Citus | Citus | 把 PostgreSQL 變成分散式資料庫的擴充套件。 | 13 |
| ClickHouse | ClickHouse | 開源、彙總查詢極快的欄式分析資料庫。 | 12 |
| 叢集鍵 | Clustering Key | 決定分割區內資料排序的欄位。 | 10 |
| CockroachDB | CockroachDB | 相容 PostgreSQL 介面的分散式 SQL 資料庫。 | 13 |
| 編碼格式 | Codec | 壓縮與解壓縮影片的方法。 | 20 |
| 集合 | Collection | 一組文件，相當於關聯式的資料表。 | 9 |
| 欄式儲存 | Columnar Storage | 把同一欄的值存放在一起的儲存方式。 | 12 |
| 命令 | Command | 要求「某人去做某件事」的訊息。 | 1 |
| 合併壓實 | Compaction | 把多個檔案合併、清除舊值與刪除標記的背景工作。 | 6 |
| 條件式更新 | Conditional Update | 只有在資料符合指定條件時才執行的更新。 | 22 |
| 版本合併 | Conflict Resolution (Merge) | 把同一資料的多個衝突版本合成一個。 | 22 |
| 連線閘道 | Connection Gateway | 維持大量用戶端長連線並轉送訊息的伺服器。 | 19 |
| 連線池 | Connection Pool | 預先建立並重複使用的資料庫連線。 | 7 |
| 一致性等級 | Consistency Level | 一次讀寫需等待多少副本回應的設定。 | 10 |
| 消費者群組 | Consumer Group | 一組合作讀取主題、共用進度的消費者。 | 3 |
| 落後量 | Consumer Lag | 最新訊息的位置與消費者已處理位置的差距。 | 1 |
| 映像檔 | Container Image | 打包了程式與其執行環境的不可變檔案。 | 15 |
| 容器編排 | Container Orchestration | 自動管理大量容器的部署、擴充與修復。 | 15 |
| 內容指紋 | Content Fingerprint | 由內容算出的短雜湊，用來判斷是否重複。 | 23 |
| 內容審查 | Content Moderation | 檢查使用者上傳的內容是否違反規範。 | 18 |
| 協調服務 | Coordination Service | 提供強一致的小型儲存，用於選舉、鎖與設定。 | 8 |
| 餘弦相似度 | Cosine Similarity | 以兩向量方向的接近程度衡量相似度。 | 11 |
| 計數器 | Counter | 只增不減的指標型別。 | 16 |
| 計數器服務 | Counter Service | 專門維護按讚數等高頻率累計數字的元件。 | 18 |
| 命令查詢職責分離 | CQRS | 寫入與讀取使用不同資料模型的做法。 | 5 |
| 資料目錄 | Data Catalog | 記錄資料湖中有哪些資料表與其格式的中繼資料服務。 | 17 |
| 資料湖 | Data Lake | 以檔案形式存放各種原始資料的儲存區。 | 12 |
| 資料分割 | Data Partitioning | 依某個欄位把資料切開存放，以便跳過無關的部分。 | 12 |
| 死信交換機 | Dead Letter Exchange (DLX) | 接收被拒絕、過期或重試過多的訊息。 | 2 |
| 輸入延遲觸發 | Debounce | 等使用者停止輸入一小段時間才送出請求。 | 23 |
| 宣告式 | Declarative | 只描述期望的最終狀態，而非執行步驟。 | 15 |
| 部署物件 | Deployment | 描述一組 Pod 的副本數與版本的 Kubernetes 物件。 | 15 |
| 設計型樣 | Design Pattern (System Design) | 反覆出現的問題類型與其對應的解法組合。 | 23 |
| 維度 | Dimension | 一個向量裡有幾個數字。 | 11 |
| 維度表 | Dimension Table | 描述事件的人、事、時、地、物的表。 | 12 |
| 專線 | Direct Connect / Interconnect | 自有機房與雲端之間的專用實體線路。 | 17 |
| 直接交換機 | Direct Exchange | 路由鍵與綁定鍵完全相同才轉送。 | 2 |
| 髒讀 | Dirty Read | 讀到其他交易尚未確認的資料。 | 7 |
| 分散式鎖 | Distributed Lock | 讓多台機器中只有一台能執行某工作的機制。 | 8 |
| 分散式 SQL | Distributed SQL (NewSQL) | 提供 SQL 與交易並可水平擴充的資料庫。 | 13 |
| 分散式交易 | Distributed Transaction | 跨多台機器或多個資料區塊的交易。 | 13 |
| Docker | Docker | 讓容器普及的建置與執行工具。 | 15 |
| 文件 | Document | 文件資料庫中的一筆資料，可包含巢狀結構。 | 9 |
| 文件資料庫 | Document Database | 以類 JSON 的文件為儲存單位的資料庫。 | 9 |
| 複式記帳 | Double-entry Bookkeeping | 每筆交易同時記錄借方與貸方、總和為零的記帳法。 | 22 |
| 降低取樣 | Downsampling | 把細緻的資料彙總成較粗的時間粒度。 | 11 |
| 雙寫問題 | Dual Write Problem | 一個動作需寫入兩個系統而無法保證一致的問題。 | 5 |
| DuckDB | DuckDB | 嵌入式的分析型資料庫。 | 12 |
| 動態定價 | Dynamic Pricing | 依即時的供需調整價格。 | 22 |
| Dynamo 論文 | Dynamo | 亞馬遜 2007 年發表的高可用鍵值儲存設計。 | 10 |
| Elasticsearch | Elasticsearch | 建立在 Lucene 上的分散式搜尋引擎。 | 11 |
| ELK | ELK Stack | Elasticsearch、Logstash、Kibana 組成的日誌方案。 | 16 |
| 內嵌 | Embedding | 把相關資料直接放在同一份文件內。 | 9 |
| 嵌入模型 | Embedding Model | 把文字、圖片等內容轉成向量的機器學習模型。 | 11 |
| 嵌入向量 | Embedding Vector | 代表一段內容意思的一串固定長度的數字。 | 11 |
| 端對端加密 | End-to-End Encryption (E2EE) | 只有通訊雙方的裝置能解密訊息的加密方式。 | 19 |
| Envoy | Envoy | 為微服務設計、可動態設定的代理。 | 14 |
| Erlang | Erlang / BEAM | 擅長大量輕量並行程序的語言與虛擬機器。 | 19 |
| etcd | etcd | 以 Raft 實作的強一致鍵值儲存，Kubernetes 用它保存狀態。 | 8 |
| 擷取轉換載入 | ETL / ELT | 把資料從來源搬到分析系統的流程。 | 12 |
| 事件 | Event | 描述「某件事已經發生」的訊息。 | 1 |
| 事件驅動架構 | Event-Driven Architecture (EDA) | 系統之間主要以事件溝通的架構。 | 5 |
| 事件驅動 | Event-driven I/O | 以少量執行緒輪流處理大量連線事件的做法。 | 14 |
| 事件溯源 | Event Sourcing | 只儲存事件、由事件推導狀態的做法。 | 5 |
| 事件時間 | Event Time | 事件實際發生的時間。 | 5 |
| 交換機 | Exchange | 接收生產者的訊息並依規則分送到佇列的元件。 | 2 |
| 匯出器 | Exporter | 把第三方系統的狀態轉成 Prometheus 格式的程式。 | 16 |
| 事實表 | Fact Table | 記錄事件與其數值的大表。 | 12 |
| 扇出交換機 | Fanout Exchange | 把訊息送給所有綁定的佇列。 | 2 |
| 票價等級 | Fare Class | 同一艙等內依價格與規則劃分的銷售類別。 | 21 |
| 柵欄權杖 | Fencing Token | 隨鎖發出的遞增編號，用來拒絕過期的持有者。 | 8 |
| 固定視窗 | Fixed Window | 以固定的時間區段計數的限流方式。 | 23 |
| 正向代理 | Forward Proxy | 站在用戶端一側、代替用戶端連往外部的代理。 | 14 |
| 全文搜尋 | Full-text Search | 依文字內容中的詞來尋找文件。 | 11 |
| 量表 | Gauge | 可增可減的指標型別。 | 16 |
| 地理雜湊 | Geohash | 把經緯度編碼成字串、相近位置常有相同前綴的方法。 | 22 |
| 地理空間索引 | Geospatial Index | 依地理位置快速找出鄰近資料的索引。 | 22 |
| GitOps | GitOps | 以版本庫為唯一依據、自動同步環境狀態的做法。 | 16 |
| 全球分銷系統 | Global Distribution System (GDS) | 彙集多家航空公司等供應商庫存供查詢與訂位的系統。 | 21 |
| 八卦協定 | Gossip Protocol | 節點隨機互相交換狀態，使資訊擴散到全體的協定。 | 10 |
| Grafana | Grafana | 連接多種資料來源的儀表板工具。 | 16 |
| 圖資料庫 | Graph Database | 以節點與關係為儲存單位的資料庫。 | 11 |
| GraphQL | GraphQL | 讓用戶端指定所需欄位的 API 查詢語言。 | 17 |
| 六邊形網格 | H3 | 以六邊形格子分割地球表面的索引系統。 | 22 |
| HAProxy | HAProxy | 專精於負載平衡的高效能代理。 | 14 |
| 雜湊槽 | Hash Slot | Redis Cluster 用來分配鍵的 16,384 個單位。 | 8 |
| 心跳 | Heartbeat | 用戶端定期送出、表示自己仍在線上的訊號。 | 19 |
| 高基數 | High Cardinality | 標籤的不同取值過多，導致時間序列數量爆炸。 | 16 |
| 提示移交 | Hinted Handoff | 目標節點故障時由其他節點暫存寫入，待其恢復後轉交。 | 10 |
| 直方圖 | Histogram | 把觀測值分入區間並累計次數的指標型別。 | 16 |
| HLS 與 DASH | HLS / MPEG-DASH | 兩種常見的自適應串流格式。 | 20 |
| 階層式可導航小世界 | HNSW (Hierarchical Navigable Small World) | 以多層的鄰近圖快速逼近最近鄰的索引。 | 11 |
| 保留 | Hold | 在付款完成前暫時鎖定庫存，並設有期限。 | 21 |
| 首頁時間軸 | Home Timeline | 使用者所追蹤對象的貼文彙整成的動態牆。 | 18 |
| 熱點主鍵 | Hot Key | 因主鍵的分布而使寫入集中在少數位置的問題。 | 13 |
| 混合交易分析處理 | HTAP | 同一套系統同時支援交易與分析的工作負載。 | 13 |
| 混合搜尋 | Hybrid Search | 同時使用關鍵字搜尋與向量搜尋，再合併結果。 | 11 |
| 基數估計 | HyperLogLog | 以極少記憶體估計不重複元素數量的結構。 | 8 |
| 信箱 | Inbox (Timeline Cache) | 為每個使用者預先算好的動態牆貼文清單。 | 18 |
| 入口物件 | Ingress | 把外部 HTTP 流量導向叢集內服務的規則。 | 15 |
| 同步副本 | In-Sync Replica (ISR) | 資料跟得上領導者的副本。 | 3 |
| 倒排索引 | Inverted Index | 從詞對應到包含它的文件清單的索引。 | 11 |
| 隔離等級 | Isolation Level | 交易之間互相可見程度的設定。 | 7 |
| 倒排檔案索引 | IVF (Inverted File Index) | 先把向量分群，查詢時只比對最近幾群的索引。 | 11 |
| 連接器框架 | Kafka Connect | 把外部系統的資料接進或接出 Kafka 的框架。 | 3 |
| 主題 | Kafka Topic | Kafka 中一類訊息的名稱。 | 3 |
| Kibana | Kibana | Elasticsearch 的查詢與視覺化介面。 | 16 |
| KRaft | KRaft | Kafka 內建、以 Raft 管理叢集中繼資料的機制。 | 3 |
| 控制平面 | Kubernetes Control Plane | 保存叢集狀態並做出決策的元件。 | 15 |
| Kubernetes | Kubernetes (K8s) | 最廣泛使用的容器編排系統。 | 15 |
| 湖倉一體 | Lakehouse | 在資料湖上提供資料倉儲功能的架構。 | 12 |
| 遺囑訊息 | Last Will and Testament | 裝置異常斷線時由代理代為發布的訊息。 | 4 |
| 最後寫入者獲勝 | Last Write Wins (LWW) | 衝突時保留時間戳記最新的寫入。 | 10 |
| 第四層負載平衡 | Layer 4 Load Balancing | 依 IP 與連接埠轉送連線的負載平衡。 | 14 |
| 第七層負載平衡 | Layer 7 Load Balancing | 依 HTTP 內容分配請求的負載平衡。 | 14 |
| 領導者副本 | Leader Replica | 負責某個分割區讀寫的副本。 | 3 |
| 漏桶 | Leaky Bucket | 以固定速率輸出請求的限流演算法。 | 23 |
| 租約 | Lease (Cache) | 快取發給單一請求、允許它回填資料的憑證。 | 18 |
| 帳本 | Ledger | 只增不改地記錄所有交易的紀錄。 | 22 |
| 直播延遲 | Live Latency | 事件發生到觀眾看到之間的時間差。 | 20 |
| 存活探測 | Liveness Probe | 判斷容器是否需要重啟的檢查。 | 15 |
| 日誌型 | Log-based Messaging | 訊息依序保留、讀者自記位置的模型。 | 1 |
| 日誌壓實 | Log Compaction | 每個鍵只保留最新一筆的保留策略。 | 3 |
| 邏輯分片 | Logical Shard | 預先劃分、可在實體機器間搬移的分片單位。 | 18 |
| Logstash | Logstash | 接收、解析並轉送日誌的處理工具。 | 16 |
| 長尾 | Long Tail | 數量龐大但個別需求很低的冷門內容。 | 20 |
| 查訂比 | Look-to-Book Ratio | 搜尋次數與實際成交次數的比例。 | 21 |
| 遺失的更新 | Lost Update | 兩筆交易的更新互相覆蓋。 | 7 |
| LSM 樹 | LSM-tree (Log-Structured Merge-tree) | 先寫入記憶體再整批寫出、背景合併的儲存結構。 | 6 |
| 清單檔 | Manifest / Playlist | 列出各種畫質與各片段位置的檔案。 | 20 |
| 無主節點架構 | Masterless / Leaderless | 所有節點地位相同、皆可接受寫入的架構。 | 10 |
| 實體化檢視表 | Materialized View | 預先計算並儲存的查詢結果。 | 12 |
| Memcached | Memcached | 只提供字串鍵值的記憶體快取系統。 | 8 |
| 記憶體表 | Memtable | LSM 樹中暫存寫入並保持排序的記憶體結構。 | 6 |
| 訊息代理 | Message Broker | 在生產者與消費者之間收發、保存訊息的軟體。 | 1 |
| 訊息鍵 | Message Key | 決定訊息進入哪個分割區的值。 | 3 |
| 訊息序號 | Message Sequence Number | 對話內遞增、用來排序與補發的編號。 | 19 |
| 中繼資料過濾 | Metadata Filtering | 在向量搜尋時同時套用一般欄位的條件。 | 11 |
| 微服務 | Microservices | 由多個可獨立部署的小型服務組成的架構。 | 15 |
| Azure | Microsoft Azure | 微軟的公有雲平台。 | 17 |
| MongoDB | MongoDB | 使用最廣的文件資料庫。 | 9 |
| 單體 | Monolith | 所有功能包含在同一個可部署單位的應用程式。 | 15 |
| 大規模平行處理 | MPP | 把一個查詢分給多台機器同時執行。 | 12 |
| MQTT | MQTT | 為物聯網設計的輕量發布訂閱通訊協定。 | 4 |
| 多租戶 | Multi-tenancy | 多個團隊共用一套系統但彼此隔離。 | 4 |
| 多版本並行控制 | MVCC | 保留資料的多個版本，讓讀寫互不阻擋。 | 7 |
| MySQL | MySQL | 網站領域使用最廣的開源關聯式資料庫。 | 7 |
| N+1 查詢 | N+1 Query Problem | 一次查詢後對每筆結果再各查一次的低效率寫法。 | 7 |
| NAT 閘道 | NAT Gateway | 讓私有網路的機器能主動連外、但不被外部連入的元件。 | 17 |
| NATS | NATS | 輕量、低延遲的訊息系統，JetStream 提供保存功能。 | 4 |
| Nginx | Nginx | 以事件驅動著稱的網頁伺服器與反向代理。 | 14 |
| 缺席率 | No-show Rate | 已訂位但未出現的比例。 | 21 |
| 通知偏好 | Notification Preferences | 使用者對通知種類、管道與時段的設定。 | 23 |
| 物件與關聯 | Objects and Associations | 以節點和帶型別的邊描述社交資料的模型。 | 18 |
| 位移 | Offset | 訊息在日誌中的編號，也是讀者記錄進度的數字。 | 1 |
| 提交位移 | Offset Commit | 消費者把已處理的位置記錄回 Kafka。 | 3 |
| 線上分析處理 | OLAP | 掃描大量資料做彙總的分析工作負載。 | 6 |
| 線上交易處理 | OLTP | 大量小筆、即時的讀寫工作負載。 | 6 |
| OpenSearch | OpenSearch | Elasticsearch 更改授權後的開源分支。 | 11 |
| OpenTelemetry | OpenTelemetry (OTel) | 統一產生與傳送指標、日誌、追蹤的開放標準。 | 16 |
| 樂觀鎖 | Optimistic Locking | 更新時檢查資料是否被他人改過。 | 7 |
| 物件關聯對應 | ORM | 把資料表對應成程式物件的工具。 | 7 |
| 超賣 | Overbooking | 刻意售出超過實際容量的數量。 | 21 |
| 頁 | Page | B 樹儲存資料的固定大小區塊。 | 6 |
| 分割區 | Partition | 主題被切成的獨立有序日誌。 | 3 |
| 訂位紀錄 | Passenger Name Record (PNR) | 一筆訂位的完整資料。 | 21 |
| 長連線 | Persistent Connection | 建立後持續保持、可雙向傳送的連線。 | 19 |
| 悲觀鎖 | Pessimistic Locking | 修改前先鎖定資料。 | 7 |
| Pod | Pod | Kubernetes 中由一個或多個容器組成的最小部署單位。 | 15 |
| 多元儲存 | Polyglot Persistence | 一個系統依資料特性使用多種資料庫。 | 6 |
| PostgreSQL | PostgreSQL | 功能完整、可擴充的開源關聯式資料庫。 | 7 |
| 預取 | Prefetch | 每個消費者可同時持有的未確認訊息上限。 | 2 |
| 上線狀態 | Presence | 使用者目前是否在線上的資訊。 | 19 |
| 主動預置 | Proactive Caching | 在需求出現前先把內容推送到邊緣節點。 | 20 |
| 處理時間 | Processing Time | 事件被系統處理的時間。 | 5 |
| 商品目錄 | Product Catalog | 儲存商品資訊供瀏覽與搜尋的系統。 | 22 |
| 乘積量化 | Product Quantization | 把向量分段、每段以一個代號表示的壓縮方法。 | 11 |
| 投影 | Projection | 由事件計算並維護的讀取用資料。 | 5 |
| Prometheus | Prometheus | 以主動抓取方式收集指標的監控系統。 | 16 |
| PromQL | PromQL | Prometheus 的查詢語言。 | 16 |
| 概念驗證 | Proof of Concept (PoC) | 用小規模的實作驗證某個想法是否可行。 | 24 |
| 發布確認 | Publisher Confirms | 代理向生產者回報訊息已安全收下。 | 2 |
| 推播服務 | Push Notification Service | 手機平台提供、把通知送到裝置的服務。 | 19 |
| 服務品質 | QoS (Quality of Service) | MQTT 中訊息傳遞保證的等級。 | 4 |
| 量化 | Quantization | 用較少的位元近似表示向量以節省空間。 | 11 |
| 佇列型 | Queue-based Messaging | 訊息交給一個消費者、確認後刪除的模型。 | 1 |
| 仲裁佇列 | Quorum Queue | 以 Raft 複寫到多個節點的佇列型別。 | 2 |
| RabbitMQ | RabbitMQ | 以 Erlang 寫成、使用最廣的開源佇列型訊息代理。 | 2 |
| 串流佇列 | RabbitMQ Stream | RabbitMQ 中可重讀的日誌型別。 | 2 |
| 隨機寫入 | Random Write | 寫入位置分散在磁碟各處。 | 6 |
| 排序模型 | Ranking Model | 預測使用者對每個候選項目興趣程度的模型。 | 18 |
| 快照持久化 | RDB | 定期把記憶體內容存成檔案的持久化方式。 | 8 |
| 就緒探測 | Readiness Probe | 判斷容器是否可以接收流量的檢查。 | 15 |
| 讀取偏好 | Read Preference | 讀取要送往主節點還是副本的設定。 | 9 |
| 已讀回條 | Read Receipt | 表示訊息已被對方閱讀的標記。 | 19 |
| 讀取修復 | Read Repair | 讀取時發現副本不一致並順便修正。 | 10 |
| 實名制 | Real-name Ticketing | 票券與購買人身分綁定、入場時核對的制度。 | 21 |
| 再平衡 | Rebalance | 群組成員變動時重新分配分割區。 | 3 |
| 召回率 | Recall | 真正最相近的結果中，被索引找回來的比例。 | 11 |
| 倒數排名融合 | Reciprocal Rank Fusion | 只依名次把多份排名合併成一份的方法。 | 11 |
| 對帳 | Reconciliation | 比對不同系統的紀錄以找出並修正差異。 | 22 |
| 調和迴圈 | Reconciliation Loop | 不斷比較期望與實際狀態並消除差距的迴圈。 | 15 |
| Redis | Redis | 以記憶體為主、提供多種資料結構的鍵值資料庫。 | 8 |
| Redis 發布訂閱 | Redis Pub/Sub | Redis 中不保存訊息的即時廣播功能。 | 4 |
| 哨兵 | Redis Sentinel | 監控主節點並自動故障轉移的機制。 | 8 |
| Redis 串流 | Redis Streams | Redis 中有位移與消費者群組的日誌型資料結構。 | 4 |
| 引用 | Referencing | 文件中只存另一份資料的識別碼。 | 9 |
| 相關性 | Relevance | 文件符合查詢的程度，用來排序結果。 | 11 |
| 重播 | Replay | 把讀取位置往回撥，重新處理舊訊息。 | 1 |
| 複本集 | Replica Set | MongoDB 中一個主節點與多個副本組成的群組。 | 9 |
| 複寫因子 | Replication Factor | 每筆資料存放的副本數。 | 10 |
| 請求合併 | Request Coalescing | 把同時發生的相同查詢合併成一次執行。 | 19 |
| 重新排序 | Reranking | 用更準確的模型把初步找回的候選重新排名。 | 11 |
| 訂位系統 | Reservation System | 管理有限庫存的預訂與銷售的系統。 | 21 |
| 分段上傳 | Resumable Upload | 把大檔案分段上傳，中斷後可接續。 | 20 |
| 保留訊息 | Retained Message | 代理為主題保存的最後一則訊息。 | 4 |
| 保留期限 | Retention | 日誌型系統保存訊息的時間或容量上限。 | 1 |
| 檢索增強生成 | Retrieval-Augmented Generation (RAG) | 先檢索相關資料，再讓語言模型根據這些資料回答。 | 11 |
| 營收管理 | Revenue Management | 依需求動態調整價格與配額以提高收入的做法。 | 21 |
| 爬蟲協議 | robots.txt | 網站宣告哪些路徑允許或禁止爬蟲抓取的檔案。 | 23 |
| 路由鍵 | Routing Key | 生產者附在訊息上、供交換機判斷去向的字串。 | 2 |
| 結構漂移 | Schema Drift | 同一集合中文件結構逐漸不一致的現象。 | 9 |
| 格式演進 | Schema Evolution | 在不破壞既有讀者的前提下修改資料格式。 | 5 |
| 格式登錄 | Schema Registry | 管理訊息格式與版本的服務。 | 3 |
| 結構驗證 | Schema Validation | 由資料庫檢查文件是否符合規則。 | 9 |
| ScyllaDB | ScyllaDB | 與 Cassandra 介面相容、以 C++ 實作的資料庫。 | 10 |
| 次要索引 | Secondary Index (GSI) | 依另一組鍵排列的資料副本，用來支援其他查詢。 | 10 |
| 安全群組 | Security Group | 控制資源進出流量的虛擬防火牆規則。 | 17 |
| 片段 | Segment | 影片被切成的幾秒鐘小段。 | 20 |
| 區間庫存 | Segment Inventory | 以「座位乘以行程區間」為單位管理的庫存。 | 21 |
| 語意搜尋 | Semantic Search | 依意思而非字面來尋找相關內容的搜尋。 | 11 |
| 循序寫入 | Sequential Write | 依序往後寫，是磁碟最有效率的寫法。 | 6 |
| 可序列化 | Serializable | 結果等同交易依序逐一執行的最嚴格隔離等級。 | 7 |
| 服務發現 | Service Discovery | 讓服務以名稱找到彼此目前位址的機制。 | 15 |
| 服務物件 | Service (Kubernetes) | 為一組 Pod 提供固定名稱與負載平衡的物件。 | 15 |
| 服務網格 | Service Mesh | 以每個服務旁的代理統一處理服務間通訊的基礎設施。 | 15 |
| 服務配額 | Service Quota | 雲端服務對用量或資源數量預設的上限。 | 17 |
| 連線登記簿 | Session Registry | 記錄每個使用者目前連在哪一台閘道的儲存。 | 19 |
| 串流分片 | Shard (Kinesis) | Kinesis 中相當於分割區的單位。 | 4 |
| 購物車服務 | Shopping Cart Service | 保存使用者尚未結帳商品的元件。 | 22 |
| 跳躍串列 | Skip List | 有序集合內部用來保持排序的資料結構。 | 8 |
| 滑動視窗 | Sliding Window | 以「過去一段時間」為範圍計數的限流方式。 | 23 |
| 快照 | Snapshot | 某一時刻狀態的存檔，用來避免從頭重算。 | 5 |
| Snowflake | Snowflake | 儲存與運算分離的雲端資料倉儲。 | 12 |
| 雪花編號 | Snowflake ID | 由時間、機器代號、序號組成的 64 位元分散式唯一編號。 | 18 |
| 社交圖譜 | Social Graph | 使用者之間的追蹤或好友關係所形成的圖。 | 18 |
| 有序集合 | Sorted Set | 成員帶有分數並自動依分數排序的集合。 | 8 |
| 跨度 | Span | 追蹤中代表一段工作及其耗時的單位。 | 16 |
| SQLite | SQLite | 以單一檔案運作的嵌入式關聯式資料庫。 | 7 |
| 排序字串表 | SSTable | LSM 樹寫到磁碟的已排序、不可變的檔案。 | 6 |
| 星狀結構 | Star Schema | 以事實表為中心、周圍連接維度表的資料模型。 | 12 |
| 狀態機 | State Machine | 以有限的狀態與合法的轉換描述流程的模型。 | 22 |
| 儲存引擎 | Storage Engine | 資料庫中負責把資料寫入與讀出磁碟的部分。 | 6 |
| 稻草人方案 | Straw-man Proposal | 為了被否定而提出、沒有被認真考慮的方案。 | 24 |
| 串流處理 | Stream Processing | 對連續到達的事件即時運算。 | 5 |
| 壓力測試 | Stress Testing | 以超過預期的流量測試系統的極限。 | 21 |
| 結構化日誌 | Structured Logging | 以欄位（如 JSON）而非自由文字記錄的日誌。 | 16 |
| 子網路 | Subnet | VPC 內劃分出的網路區段。 | 17 |
| 同步 | Sync (Catch-up) | 用戶端重連後取回離線期間訊息的過程。 | 19 |
| 表格格式 | Table Format (Iceberg) | 讓一組檔案具備表格的交易與演進能力的規格。 | 12 |
| 工作佇列程式庫 | Task Queue Library | 把函式包成背景工作並處理重試與排程的程式庫。 | 4 |
| 技術債 | Technical Debt | 為了眼前的方便而留下、日後需要償還的設計缺陷。 | 24 |
| 技術選型 | Technology Selection | 依需求比較並決定採用哪些技術的過程。 | 24 |
| 詞頻與逆向文件頻率 | TF-IDF | 依詞在文件中的次數與稀有程度計分的方法。 | 11 |
| 驚群 | Thundering Herd | 大量請求同時湧向同一個資源的現象。 | 18 |
| TiDB | TiDB | 相容 MySQL 介面、兼顧交易與分析的分散式 SQL 資料庫。 | 13 |
| 時間分桶 | Time Bucketing | 在分割區鍵中加入時間區段以限制分割區大小。 | 10 |
| 時間序列資料庫 | Time-series Database | 針對帶時間戳記資料最佳化的資料庫。 | 11 |
| TLS 終止 | TLS Termination | 在代理處解開 HTTPS 加密，後端使用未加密連線。 | 14 |
| 斷詞 | Tokenization | 把一段文字切成一個個詞。 | 11 |
| 墓碑 | Tombstone | 表示某個鍵已被刪除的標記。 | 6 |
| 主題交換機 | Topic Exchange | 以萬用字元比對路由鍵。 | 2 |
| 追蹤編號 | Trace ID | 貫穿一個請求在各服務間所有紀錄的唯一編號。 | 16 |
| 寄件匣模式 | Transactional Outbox | 把待發事件與業務資料寫入同一交易，再另行轉送。 | 5 |
| 協調者 | Transaction Coordinator | 兩階段提交中負責詢問與宣布決定的角色。 | 13 |
| 交易快照 | Transaction Snapshot | 交易開始時所見的資料庫一致狀態。 | 7 |
| 轉檔 | Transcoding | 把影片轉成不同解析度、位元率或編碼格式。 | 20 |
| 走訪 | Traversal | 沿著圖的關係從一個節點走到其他節點。 | 11 |
| 字典樹 | Trie | 以共同前綴組織字串的樹狀結構。 | 23 |
| 兩階段提交 | Two-Phase Commit (2PC) | 先讓所有參與者準備、再一起提交的分散式交易協定。 | 13 |
| 上游 | Upstream | 代理後方實際處理請求的伺服器。 | 14 |
| 網址正規化 | URL Normalization | 把同一資源的不同網址寫法統一成一種。 | 23 |
| 通用唯一識別碼 | UUID | 不需協調即可產生的 128 位元唯一識別碼。 | 23 |
| 清理 | VACUUM | PostgreSQL 回收不再需要的舊版本的工作。 | 7 |
| Valkey | Valkey | Redis 更改授權後，由社群維護的開源分支。 | 8 |
| 向量資料庫 | Vector Database | 儲存向量並快速找出最相近者的資料庫。 | 11 |
| 虛擬等候室 | Virtual Waiting Room | 在流量過大時讓使用者排隊並依節奏放行的機制。 | 21 |
| Vitess | Vitess | 在 MySQL 之上提供分片與管理的系統。 | 13 |
| 網路爬蟲 | Web Crawler | 自動沿著連結下載網頁的程式。 | 23 |
| 回呼通知 | Webhook | 外部系統在事件發生時主動呼叫指定網址的通知方式。 | 22 |
| 視窗 | Window | 把無限的事件流切成有限區段以便彙總。 | 5 |
| 線路相容 | Wire Compatibility | 使用與另一個資料庫相同的通訊協定，讓既有的用戶端可直接連線。 | 13 |
| 工作流程引擎 | Workflow Engine | 持久記錄多步驟流程進度並可接續執行的系統。 | 4 |
| 預寫日誌 | Write-Ahead Log (WAL) | 修改資料前先記錄變更的只增日誌。 | 6 |
| 寫入關注 | Write Concern | 寫入需獲得多少節點確認才算成功的設定。 | 9 |
| 寫入偏差 | Write Skew | 兩筆交易各自合法的寫入合起來違反規則。 | 7 |
| 轉送標頭 | X-Forwarded-For | 代理用來傳遞用戶端真實 IP 的 HTTP 標頭。 | 14 |
