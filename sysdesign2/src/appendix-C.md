# 附錄 C　經典論文與延伸閱讀

這一冊提到的許多設計，源頭是一些公開的論文和技術文章。這裡列出最常被引用的，依本書的章節排列。

**怎麼找**：用英文標題直接搜尋，多數都能在作者所屬機構或學術會議的網站上免費取得。公司的技術文章則在各公司的工程部落格。

**怎麼讀**：用第 24 章的五個問題。論文不需要從頭讀到尾：先讀摘要、導論和結論；再看系統的架構圖；評估與實驗的章節可以先跳過。很多論文的前三節用的是平常的語言，講的是「我們遇到了什麼問題」，比你想像的好讀。

**提醒**：論文描述的是發表當時的系統。裡面的數字和做法多半已經改變，留下來的是想法。

## 基礎：分散式系統

| 年 | 標題 | 一句話 | 相關章節 |
|---|---|---|---|
| 1978 | Time, Clocks, and the Ordering of Events in a Distributed System | 沒有共同的時鐘時，怎麼替事件排出先後順序 | 第一冊 10 |
| 2001 | Paxos Made Simple | 共識演算法 Paxos 的白話說明 | 第一冊 10；本冊 13 |
| 2014 | In Search of an Understandable Consensus Algorithm | Raft：一個以「容易理解」為目標設計的共識演算法 | 本冊 2、3、8、13 |
| 2006 | The Chubby Lock Service for Loosely-Coupled Distributed Systems | Google 的鎖與協調服務 | 本冊 8 |
| 2010 | ZooKeeper: Wait-free Coordination for Internet-scale Systems | 開源的協調服務 | 本冊 8 |

## 訊息與日誌

| 年 | 標題 | 一句話 | 相關章節 |
|---|---|---|---|
| 2011 | Kafka: a Distributed Messaging System for Log Processing | Kafka 最初的論文 | 本冊 3 |
| 2013 | The Log: What every software engineer should know about real-time data's unifying abstraction | 一篇長文，說明「日誌」為什麼是資料系統的共同基礎 | 本冊 1、5 |

## 儲存引擎與資料庫

| 年 | 標題 | 一句話 | 相關章節 |
|---|---|---|---|
| 1996 | The Log-Structured Merge-Tree (LSM-Tree) | LSM 樹的原始論文 | 本冊 6 |
| 2003 | The Google File System | 用大量普通的機器組成的分散式檔案系統 | 本冊 12 |
| 2004 | MapReduce: Simplified Data Processing on Large Clusters | 把大規模的資料處理拆成兩個簡單的步驟 | 本冊 12 |
| 2006 | Bigtable: A Distributed Storage System for Structured Data | 寬欄資料模型與 LSM 儲存的來源 | 本冊 10 |
| 2007 | Dynamo: Amazon's Highly Available Key-value Store | 無主節點、可調一致性、永遠可寫入的設計 | 本冊 10、22 |
| 2010 | Cassandra: A Decentralized Structured Storage System | 結合 Dynamo 與 Bigtable 的 Cassandra | 本冊 10 |
| 2010 | Dremel: Interactive Analysis of Web-Scale Datasets | 欄式儲存與互動式分析，BigQuery 的基礎 | 本冊 12 |
| 2012 | Spanner: Google's Globally-Distributed Database | 用精確的時鐘做到全球強一致的資料庫 | 第一冊 16；本冊 13 |
| 2012 | Resilient Distributed Datasets | Spark 的核心想法 | 本冊 12 |
| 2017 | Amazon Aurora: Design Considerations for High Throughput Cloud-Native Relational Databases | 把關聯式資料庫的儲存層重新設計成雲端原生 | 第一冊 15 |
| 2022 | Amazon DynamoDB: A Scalable, Predictably Performant, and Fully Managed NoSQL Database Service | DynamoDB 十年來的演進與教訓 | 本冊 10 |

## 向量搜尋與 AI 檢索

| 年 | 標題 | 一句話 | 相關章節 |
|---|---|---|---|
| 2011 | Product Quantization for Nearest Neighbor Search | 把向量分段壓縮的乘積量化 | 本冊 11 之二 |
| 2016 | Efficient and Robust Approximate Nearest Neighbor Search Using Hierarchical Navigable Small World Graphs | HNSW 索引的論文 | 本冊 11 之二 |
| 2017 | Billion-scale Similarity Search with GPUs | 向量搜尋函式庫 FAISS 背後的論文 | 本冊 11 之二 |
| 2019 | DiskANN: Fast Accurate Billion-point Nearest Neighbor Search on a Single Node | 把大部分的索引放在硬碟上 | 本冊 11 之二 |
| 2020 | Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks | RAG 這個名稱的來源 | 本冊 11 之二 |

## 大型系統的實例

| 年 | 標題 | 一句話 | 相關章節 |
|---|---|---|---|
| 2010 | Finding a Needle in Haystack: Facebook's Photo Storage | 幾百億張相片要怎麼存 | 本冊 18 |
| 2013 | TAO: Facebook's Distributed Data Store for the Social Graph | 以物件與關聯儲存社交關係 | 本冊 11、18 |
| 2013 | Scaling Memcache at Facebook | 把快取用到極大的規模會遇到什麼 | 本冊 8、18 |
| 2010 | Dapper, a Large-Scale Distributed Systems Tracing Infrastructure | 分散式追蹤的起點 | 本冊 16 |
| 2015 | Large-scale Cluster Management at Google with Borg | Kubernetes 的前身 | 本冊 15 |

## 公司的技術文章

這些不是論文，而是各公司工程部落格上的文章或公開的演講。搜尋時加上公司的名稱。

| 主題 | 可以搜尋的關鍵字 | 相關章節 |
|---|---|---|
| Instagram 早期的技術與分片編號 | What Powers Instagram；Sharding & IDs at Instagram | 本冊 18 |
| Twitter 的編號與時間軸 | Announcing Snowflake；Timelines at Scale | 本冊 18 |
| Discord 的訊息儲存 | How Discord Stores Billions of Messages；How Discord Stores Trillions of Messages | 本冊 10、19 |
| Slack 的資料層 | Scaling Datastores at Slack with Vitess | 本冊 13、19 |
| WhatsApp 的連線數 | 1 million is so 2011 | 本冊 19 |
| Netflix 的 CDN 與混沌工程 | Netflix Open Connect；Chaos Monkey | 本冊 20 |
| Netflix 的逐片編碼 | Per-Title Encode Optimization | 本冊 20 |
| Uber 的地理索引 | H3: Uber's Hexagonal Hierarchical Spatial Index | 本冊 22 |
| 支付 API 的冪等設計 | Designing robust and predictable APIs with idempotency | 本冊 22 |
| 各大雲端的事後檢討 | 服務商名稱加上 post-incident review 或 postmortem | 第一冊 11 |

## 書

| 書名 | 一句話 |
|---|---|
| Designing Data-Intensive Applications | 這個領域最常被推薦的一本書。複寫、分割、交易、一致性、串流，每一個主題都講得很深 |
| Site Reliability Engineering | Google 的維運團隊怎麼工作：錯誤預算、警報、事後檢討。全書可在網路上免費閱讀 |
| Database Internals | 儲存引擎與分散式資料庫的內部構造 |
| System Design Interview | 以面試題的形式整理常見的系統設計 |

## 官方文件

讀完這一冊，對任何一個軟體最好的下一步，是它自己的官方文件。特別推薦每個軟體文件中的這幾種頁面：

| 頁面的種類 | 為什麼值得讀 |
|---|---|
| 概念與架構 | 設計者自己說明它為什麼這樣設計 |
| 入門教學 | 親手操作一次，比讀十篇介紹有用 |
| 限制與已知問題 | 最誠實的一頁 |
| 正式環境的檢查清單 | 預設值裡有哪些上線前一定要改 |
| 與其他軟體的比較 | 看它認為自己不適合什麼 |
