# 第 16 章　Google Cloud 服務地圖

## 本章目標

- 學完你會說出 Google Cloud 最常用的二十幾個服務各自是哪一塊積木、解決什麼問題。
- 學完你會把上一章的 AWS 服務，一一對應到 Google Cloud 的服務。
- 學完你會說出 Google Cloud 在設計上和 AWS 最不一樣的三個地方。
- 學完你會畫出午餐通放在 Google Cloud 上的參考架構。

## 開場：同一張圖，換一套名字

小安有個表姊在另一家公司當工程師，她們用的是 Google Cloud。過年時兩個人聊起各自的系統。

「我們的 API 跑在 Cloud Run 上，前面是全球的負載平衡，資料在 Cloud SQL，事件走 Pub/Sub。」

小安聽得一頭霧水。表姊在餐巾紙上畫了架構圖。畫完之後小安笑了：「這不就是我的圖嗎？妳的 Cloud Run 是我的 Fargate，Cloud SQL 是 RDS，Pub/Sub 是 SNS 加 SQS。」

「差不多，」表姊說，「不過有幾個地方不太一樣。我們的負載平衡器只有一個 IP 位址，全世界共用。還有，我們的資料庫可以橫跨三個洲，而且是強一致的。」

小安想起第 10 章：跨洲、強一致、還要可用，這不是很難嗎？

這一章先把名字對起來，再看那幾個「不太一樣」的地方。

> 本章內容以 2026 年 12 月為準。服務的名稱、功能、價格都會變動（Google Cloud 尤其常替服務改名），實際使用前請看官方文件與定價頁。

## 核心概念

### Google Cloud 是什麼

Google Cloud（常被稱為 GCP，Google Cloud Platform）是 Google 的雲端平台，2008 年從一個叫 App Engine 的平台服務起步。它的許多服務來自 Google 為了自己的搜尋、影片、郵件而打造的內部系統。

它和 AWS 最不一樣的三個地方：

- **很多東西一開始就是全球性的。** 私有網路可以橫跨所有區域；負載平衡器可以用一個 IP 位址服務全世界；有些資料庫可以跨洲同步。這得益於 Google 自己擁有連接各大洲的光纖網路。
- **資料分析和機器學習是強項。** 大數據的許多觀念和工具源自 Google 的內部系統。
- **容器的發源地。** 現在業界通用的容器編排系統 Kubernetes，就是 Google 在 2014 年開放出來的。

資源的組織方式也不同：Google Cloud 用**專案**（Project）當容器。每個資源都屬於某個專案，權限和帳單都以專案為單位。做一個練習就開一個新專案，結束後把整個專案刪掉，所有資源會一起消失，這對學習很方便。

台灣有一個 Google Cloud 區域，代號 `asia-east1`，機房在彰化，有三個可用區（Google Cloud 把可用區稱為 zone）。

### 運算（第 4、14 章）

| 服務 | 一句話 | 解決什麼問題 | 大致對應 AWS |
|---|---|---|---|
| Compute Engine | 虛擬機器 | 需要一台完整的電腦 | EC2 |
| 受管執行個體群組 | 一群一樣的虛擬機器，可自動增減與修復 | 自動擴充、壞了自動換新 | EC2 Auto Scaling |
| Cloud Run | 無伺服器的容器平台 | 給它一個容器，它負責執行、擴充；沒流量時可以縮到零 | ECS 搭配 Fargate |
| Cloud Run functions | 函式即服務（原名 Cloud Functions） | 只寫一個由事件觸發的函式 | Lambda |
| GKE | 受管的 Kubernetes | 團隊需要 Kubernetes | EKS |
| App Engine | 最早的平台即服務 | 上傳程式碼就能執行 | 較舊的做法，新專案多半改用 Cloud Run |

Cloud Run 是 Google Cloud 最有代表性的運算服務，也是多數新專案的預設選擇。它的介面很單純：**你給一個會聽 HTTP 請求的容器，它給你一個網址。** 流量來了自動增加執行個體，沒有流量時縮到零、不收費。因為介面是標準的容器，程式幾乎不用為了它而改寫，要搬到別的地方也容易。它介於「自己管機器」和「只能寫函式」之間，對很多網站來說剛剛好。

### 流量的入口（第 2、4、8 章）

| 服務 | 一句話 | 解決什麼問題 | 大致對應 AWS |
|---|---|---|---|
| Cloud DNS | DNS | 網域名稱解析 | Route 53 |
| Cloud Load Balancing | 負載平衡器 | 分配請求、健康檢查；可以是全球性的 | ELB |
| Cloud CDN | CDN | 把內容快取在邊緣 | CloudFront |
| API Gateway／Apigee | API 的大門 | API 的驗證、限流、管理 | API Gateway |

**全球負載平衡**值得多說一點。在 AWS 上，負載平衡器屬於某個區域；要服務全球的使用者，通常是每個區域各放一個，再靠 DNS 把使用者導到最近的那個（第 2 章說過，DNS 的切換會受快取影響，不會立刻生效）。

Google Cloud 的全球負載平衡器只有**一個 IP 位址**，同時從全世界的邊緣節點對外宣告。使用者的請求會自動進入離他最近的節點，再經由 Google 自己的網路送到最近、而且健康的區域。某個區域故障時，流量在幾秒內自動轉向，不需要等 DNS 更新。這種「同一個位址從很多地方同時宣告，由網路自動選最近的」技術叫任播（Anycast），下一章的 Cloudflare 整個網路都建立在它上面。

### 儲存（第 8 章）

| 服務 | 一句話 | 解決什麼問題 | 大致對應 AWS |
|---|---|---|---|
| Cloud Storage | 物件儲存 | 存放任意數量的檔案 | S3 |
| Persistent Disk | 掛在虛擬機器上的硬碟 | 虛擬機器的磁碟 | EBS |
| Filestore | 共用的檔案系統 | 多台機器共用檔案 | EFS |

Cloud Storage 建立儲存桶時可以選位置的型態：單一區域、雙區域、多區域。選多區域時，資料自動存放在一個大洲裡的多個區域，一個區域整個故障也不受影響。儲存等級則有標準、近線、冷線、封存，越後面越便宜，但取用要另外收費，適合越少讀取的資料。

### 資料庫（第 5、6、10 章）

| 服務 | 類型 | 解決什麼問題 | 大致對應 AWS |
|---|---|---|---|
| Cloud SQL | 受管的關聯式資料庫（MySQL、PostgreSQL、SQL Server） | 不想自己維運資料庫 | RDS |
| AlloyDB | 相容 PostgreSQL 的高效能資料庫 | 要比 Cloud SQL 更高的效能與可用性 | Aurora |
| Spanner | 全球分散、強一致的關聯式資料庫 | 資料量或寫入量超過單一資料庫，又要 SQL 和強一致，甚至要跨區域 | Aurora DSQL 一類 |
| Firestore | 文件資料庫，可即時同步到用戶端 | 手機與網頁 App 的資料；不想寫後端 | DynamoDB（定位相近，用法不同） |
| Bigtable | 寬欄資料庫 | 極大量、低延遲的讀寫，例如時間序列、物聯網 | DynamoDB、Keyspaces 一類 |
| Memorystore | 受管的記憶體快取（Redis、Valkey、Memcached） | 第 7 章的快取 | ElastiCache |
| BigQuery | 無伺服器的資料倉儲 | 對巨量資料下 SQL 做分析，不用管任何機器 | Redshift、Athena 一類 |

**Spanner** 是表姊說的那個「橫跨三個洲、強一致」的資料庫。第 6 章說分片之後跨分片的交易很難；第 10 章說跨區域要強一致很難、而且時鐘不可靠。Spanner 正面處理了這些問題：它自動分片、用共識演算法在副本之間複寫，並且靠 Google 機房裡的原子鐘和衛星定位接收器，把各地機器的時鐘誤差控制在很小、而且**已知**的範圍內，用這個已知的誤差來決定交易的先後順序。

它並沒有打破 CAP 定理。網路分區發生時，Spanner 選的是一致性：聯絡不上多數副本的那一邊會停止服務。只是 Google 的私有網路夠可靠，這種情況很少發生。代價是價格比較高，寫入的延遲也比單一區域的資料庫長，因為每次寫入都要等跨區域的多數副本確認。對絕大多數系統來說，Cloud SQL 就夠了。

**Firestore** 的特別之處是用戶端可以直接「訂閱」資料：資料庫裡的資料一變，所有正在看的手機和網頁會自動收到更新，還支援離線使用。很多小型 App 用它就不需要自己寫後端伺服器。

**BigQuery** 不是線上交易用的資料庫，而是分析用的。你把大量的資料（例如午餐通三年來所有的訂單）放進去，直接下 SQL，它在背後動用大量機器在幾秒內算出結果。沒有機器要管，依查詢掃描的資料量或預留的運算量計費。它是很多人選擇 Google Cloud 的主要原因。

### 訊息與事件（第 9 章）

| 服務 | 類型 | 解決什麼問題 | 大致對應 AWS |
|---|---|---|---|
| Pub/Sub | 發布訂閱兼佇列 | 一對多的事件通知；削平尖峰；全球性的服務 | SNS 加 SQS |
| Cloud Tasks | 工作佇列 | 把一件明確的工作排進去，可以控制執行速度、指定延後多久執行 | SQS（部分用途） |
| Eventarc | 事件路由 | 把各種來源的事件導到 Cloud Run 等目標 | EventBridge |
| Workflows | 流程編排 | 把多個步驟串成有重試的流程 | Step Functions |
| Cloud Scheduler | 排程 | 定時觸發工作 | EventBridge 的排程功能 |

Pub/Sub 一個服務就涵蓋了 AWS 上 SNS 和 SQS 的組合：發布者把訊息送到主題；每一個「訂閱」各自保存一份待處理的訊息，像一個獨立的佇列；同一個訂閱可以有很多個消費者一起分攤。它預設是至少一次的傳遞，所以第 9 章的冪等一樣要做。

Pub/Sub 和 Cloud Tasks 怎麼分？**發布的一方不知道也不在乎誰會處理**，用 Pub/Sub（「訂單成立了」）。**發布的一方明確地要某個服務做某件事**，而且想控制速度或時間，用 Cloud Tasks（「十分鐘後提醒這位使用者付款」「每秒最多呼叫寄信服務 10 次」）。

### 安全與身分（第 13 章）

| 服務 | 一句話 | 大致對應 AWS |
|---|---|---|
| IAM | 誰可以對什麼資源做什麼 | IAM |
| VPC | 私有網路（可以橫跨所有區域） | VPC |
| Identity Platform／Firebase Authentication | 使用者的註冊與登入 | Cognito |
| Secret Manager | 機密的保管 | Secrets Manager |
| Cloud KMS | 加密金鑰的管理 | KMS |
| Cloud Armor | WAF 與 DDoS 防護，掛在負載平衡器上 | WAF、Shield |

Google Cloud 的 IAM 用「誰（成員）擁有什麼角色、在哪個範圍（組織、資料夾、專案、資源）」來描述權限。程式的身分叫**服務帳戶**（Service Account）。和 AWS 一樣的原則：每個服務用自己的服務帳戶、只給需要的角色、不要下載長期有效的金鑰檔。

### 觀測與管理（第 12 到 14 章）

| 服務 | 一句話 | 大致對應 AWS |
|---|---|---|
| Cloud Monitoring | 指標與警報 | CloudWatch |
| Cloud Logging | 日誌 | CloudWatch Logs |
| Cloud Trace | 分散式追蹤 | X-Ray |
| Cloud Audit Logs | 稽核紀錄 | CloudTrail |
| 預算與警報 | 花費通知 | Budgets |

基礎設施即程式碼方面，Google Cloud 上最常見的是跨雲的開源工具 Terraform。

### Firebase 是什麼

你可能聽過 Firebase。它是 Google 給手機和網頁 App 開發者的一套工具，建立在 Google Cloud 之上：登入（Firebase Authentication）、資料庫（Firestore）、靜態網站託管（Firebase Hosting）、推播通知、當機回報等等。它把好幾個雲端服務包成一個對前端開發者友善的介面。

一個 Firebase 專案同時就是一個 Google Cloud 專案。很多產品從 Firebase 起步，長大之後再逐步用到底下的 Google Cloud 服務。

### 午餐通在 Google Cloud 上

![午餐通在 Google Cloud 上的架構：使用者經過 Cloud DNS 到全球負載平衡器，它只有單一 IP，並搭配 Cloud CDN 和 Cloud Armor。靜態檔案與照片放在 Cloud Storage；動態請求進 Cloud Run 上的無狀態網站程式。程式會用到 Memorystore 快取、開啟高可用的 Cloud SQL，以及 Pub/Sub 接另一個 Cloud Run 做背景工作，歷史訂單再送到 BigQuery 分析](images/16-gcp.svg)

旁邊還有：IAM 與服務帳戶、Secret Manager、Cloud Monitoring、Cloud Logging、預算警報。

和上一章的圖比一比：形狀完全一樣。差別在於這裡的運算層預設就是無伺服器的容器（Cloud Run），所以不需要另外畫一張「無伺服器版本」。

如果是更小的規模（一個班級、一所學校），還有更簡單的做法：Firebase Hosting 放前端、Firebase Authentication 處理登入、Firestore 當資料庫、少數需要後端邏輯的地方用 Cloud Run functions。幾乎不用寫伺服器程式，而且這個規模多半落在免費額度內。

### 使用 Google Cloud 時常踩到的坑

- **全球性是雙面刃。** 全球的網路、全球的負載平衡、全球的權限檢查很方便，但也代表某些管理系統是全球共用的。第 11 章 2025 年 6 月的事故，就是一筆有問題的資料在幾秒內同步到所有區域，各地的 API 同時受影響。使用者能做的是：了解自己依賴哪些全球性的元件，並在自己的程式裡做好逾時、重試與降級。
- **服務改名和下架。** Google Cloud 的服務名稱變動比較頻繁（例如 Cloud Functions 改名為 Cloud Run functions，監控服務也改過名）。找資料時要留意文章的日期。
- **BigQuery 的查詢費用。** 依掃描的資料量計費時，一句沒有限制範圍的查詢可能掃過整張巨大的表。先看查詢的預估掃描量，並替資料表做分區。
- **流出流量。** 和 AWS 一樣，資料傳出到網際網路要收費。
- **免費額度的規則。** 新客戶有 300 美元、90 天的試用點數；另外有二十多項產品有每月的永久免費額度（例如一台最小規格的虛擬機器、5 GB 的 Cloud Storage、Cloud Run 每月 200 萬次請求、BigQuery 每月 1 TB 的查詢量），其中有些只限特定的美國區域。註冊需要信用卡，請由家長處理。規則會改，以官方頁面為準。
- **專案沒有刪乾淨。** 練習完把整個專案刪除是最保險的做法。

## 動手做

### 活動 16-1：翻譯表

**材料／工具**：紙筆。

**步驟**

1. 畫一張三欄的表：「積木」「AWS」「Google Cloud」。
2. 第一欄填 15 個積木：虛擬機器、無伺服器容器、函式、受管 Kubernetes、物件儲存、受管關聯式資料庫、鍵值或文件資料庫、記憶體快取、佇列、發布訂閱、CDN、DNS、負載平衡、機密管理、指標與警報。
3. 不看書，把後兩欄填滿。
4. 對照本章和上一章檢查。
5. 在表格下方寫下：哪三個積木，兩家的服務「不能直接互換」？為什麼？

**你應該看到／得到**

多數積木可以一對一翻譯。不能直接互換的常見例子：負載平衡（區域性對上全球性）、佇列與發布訂閱（兩個服務對上一個服務）、文件資料庫（DynamoDB 和 Firestore 的資料模型與用法差很多）。這些就是「綁定比較深」的地方。

**觀察與記錄**

| 積木 | AWS | Google Cloud | 可以直接互換嗎 |
|---|---|---|---|
| 物件儲存 | | | |
| 無伺服器容器 | | | |
| 發布訂閱 | | | |
| 負載平衡 | | | |
| 文件資料庫 | | | |

### 活動 16-2：一個位址，很多個入口

**材料／工具**：至少八個人、便利貼。

**步驟**

1. 四個人當「入口」，站在教室的四個角落。每個人胸前都貼**同一張**便利貼：「午餐通 203.0.113.9」。
2. 兩個人當「機房」，坐在教室中央的兩張桌子。
3. 其他人當使用者，散坐各處。使用者要送出請求時，把紙條交給**離自己最近**的那個入口（不用想，走最短的路）。
4. 入口收到後，走到比較近、而且「還活著」的機房交付。
5. 進行兩分鐘。然後讓其中一個機房「故障」（趴下）。入口們要多久才發現並全部改送另一個機房？使用者有沒有感覺？
6. 再讓其中一個入口「故障」（坐下）。原本找他的使用者自動改找誰？
7. 對照組：如果每個入口的位址都不同，使用者要先去問「電話簿」（DNS）才知道找誰，而且會把答案記住一分鐘。機房故障時會發生什麼事？

**你應該看到／得到**

使用者始終只認得一個位址，卻自動被最近的入口接走。機房或入口故障時，路徑自動改變，使用者不需要知道。對照組裡，記著舊答案的使用者會繼續走向已經故障的地方，直到記憶過期。這就是任播加全球負載平衡，和靠 DNS 切換的差別。

**觀察與記錄**

| 情況 | 使用者要做什麼改變 | 多久恢復正常 |
|---|---|---|
| 機房故障（同一位址） | | |
| 入口故障（同一位址） | | |
| 機房故障（靠 DNS 切換） | | |

### 活動 16-3：三年的訂單要問什麼問題

**材料／工具**：紙筆。

**步驟**

1. 假設午餐通累積了三年、幾億筆的訂單。列出校長、餐廳老闆、營養師各會想問的兩個問題（例如「哪一天訂餐的人最少？」「雞腿飯在冬天賣得比較好嗎？」）。
2. 這些問題有什麼共同點？（提示：要看多少筆資料？需要馬上回答嗎？多久問一次？）
3. 為什麼不適合直接拿處理訂單的那台資料庫來回答？
4. 畫出資料從「訂單資料庫」流到「分析用的資料倉儲」的路徑。可以用到 Pub/Sub 嗎？

**你應該看到／得到**

分析的問題都是「掃過大量資料、算出少數幾個數字」，不需要毫秒級的回應，但會佔用大量運算。直接在線上資料庫跑，會拖慢正在下單的使用者。所以要把資料複製一份到專門做分析的系統。這就是線上交易處理和線上分析處理的分工，也是 BigQuery 這類服務存在的原因。

**觀察與記錄**

| 提問的人 | 問題 | 要掃多少資料 | 多久問一次 |
|---|---|---|---|
| 校長 | | | |
| 餐廳老闆 | | | |
| 營養師 | | | |

## 用工具看看

以下都是公開的網頁，不需要帳號。

- **Google Cloud Pricing Calculator。** 加入：一個 Cloud Run 服務（每月 500 萬次請求）、一個最小規格並開啟高可用的 Cloud SQL、100 GB 的 Cloud Storage、每月 500 GB 的流出流量。看比例。把 Cloud SQL 的高可用關掉，價格差多少？這就是「多可用區」的價格。
- **Google Cloud Service Health（服務狀態頁）。** 找到 2025 年 6 月 12 日的事件，讀它的事後報告摘要。
- **Google Cloud 的區域與可用區清單。** 找到 `asia-east1`，看它有哪幾個 zone、提供哪些服務。
- **BigQuery 的公開資料集說明頁。** 瀏覽有哪些免費開放查詢的資料（天氣、開放原始碼的統計等等），想像可以問什麼問題。
- **想實際操作的讀者**：由家長陪同，開一個新的專案、先設預算警報。一個安全的第一個練習是用 Cloud Run 部署官方的範例容器，取得網址，打開看看，然後刪除整個專案。

## 常見錯誤與迷思

- **「Google Cloud 就是換了名字的 AWS。」** → 多數積木可以對應，但全球性的網路與負載平衡、Spanner、BigQuery、Pub/Sub 的設計都有自己的特色。→ 翻譯之後，還要看差異。
- **「Spanner 這麼厲害，所有資料都該放進去。」** → 它比較貴，寫入延遲也較長。→ 多數系統用 Cloud SQL 就夠了；確實需要水平擴充或跨區域強一致時再考慮。
- **「Spanner 推翻了 CAP 定理。」** → 沒有。分區時它選一致性；只是它的網路讓分區很少發生。
- **「Pub/Sub 保證每則訊息只送一次。」** → 預設是至少一次。→ 消費者要做冪等。
- **「Cloud Run 縮到零很省錢，所以一定要開。」** → 縮到零之後的第一個請求有冷啟動。→ 對延遲敏感的服務可以設定保留最少一個執行個體，付一點錢換取穩定。
- **「BigQuery 可以當一般的資料庫用。」** → 它是為分析設計的，不適合一筆一筆的線上交易。

## 想一想

1. 把下列 AWS 服務翻譯成 Google Cloud 的對應服務：S3、Lambda、RDS、ElastiCache、CloudFront、Route 53、CloudWatch。

<details><summary>參考答案</summary>

Cloud Storage、Cloud Run functions、Cloud SQL、Memorystore、Cloud CDN、Cloud DNS、Cloud Monitoring（搭配 Cloud Logging）。

</details>

2. Cloud Run 和 Cloud Run functions 有什麼差別？各適合什麼？

<details><summary>參考答案</summary>

Cloud Run 執行的是一個完整的容器，裡面可以是任何語言、任何框架寫成的網站或 API，適合一般的後端服務。Cloud Run functions 只要寫一個函式，由平台包裝並由事件觸發，適合小而單一的工作，例如「有新檔案上傳時產生縮圖」。兩者都可以縮到零、依用量計費。

</details>

3. 全球負載平衡器用單一 IP 位址服務全世界。比起「每個區域一個負載平衡器，再靠 DNS 導流」，它在故障切換上有什麼優勢？

<details><summary>參考答案</summary>

DNS 的回答會被沿路快取，切換要等快取過期，期間一部分使用者仍被導向故障的區域。單一位址搭配任播時，使用者永遠連同一個位址，流量在網路層和負載平衡器內部自動改道，幾秒內完成，不受 DNS 快取影響。

</details>

4. Spanner 在網路分區發生時會怎麼做？這是 CAP 裡的哪一種選擇？

<details><summary>參考答案</summary>

無法聯絡到多數副本的那一邊會停止接受寫入（以及需要最新資料的讀取），以保證不會出現互相矛盾的資料。這是選擇一致性而放棄該部分的可用性，屬於 CP。

</details>

5. 什麼時候該用 Pub/Sub，什麼時候該用 Cloud Tasks？各舉一個午餐通的例子。

<details><summary>參考答案</summary>

Pub/Sub 適合「發生了一件事，可能有多個系統關心」：訂單成立後，餐廳、通知、統計各自訂閱。Cloud Tasks 適合「明確地要某個服務在某個時間、以某個速度做一件事」：下單十分鐘後若尚未付款就自動取消；或限制每秒最多呼叫簡訊服務幾次。

</details>

6. （開放題）午餐通的資料應該放 Cloud SQL、Firestore 還是 Spanner？請依規模（一個班、全台灣、全亞洲）分別回答。

<details><summary>參考答案</summary>

一個班或一所學校：Firestore 很合適，幾乎不用寫後端，用量在免費額度內；或是一個最小的 Cloud SQL。全台灣：第 3 章估過，一年幾百 GB、尖峰每秒數百次寫入，一個開啟高可用並加上讀取副本的 Cloud SQL 就足夠，而且訂單與付款需要交易。全亞洲、多個國家都要低延遲並且強一致：這時才值得考慮 Spanner，或是依國家把資料分開放在各自區域的 Cloud SQL。理由說得通即可。

</details>

## 本章小結

- Google Cloud 的積木和 AWS 大致可以一一對應，資源以專案為單位組織；台灣有 `asia-east1` 區域。
- 運算：Compute Engine、Cloud Run（無伺服器容器，多數新專案的預設）、Cloud Run functions、GKE。
- 入口：Cloud DNS、全球負載平衡（單一任播 IP）、Cloud CDN。
- 儲存與資料庫：Cloud Storage、Cloud SQL、AlloyDB、Spanner、Firestore、Bigtable、Memorystore、BigQuery。
- 訊息：Pub/Sub（發布訂閱兼佇列）、Cloud Tasks、Eventarc、Workflows。
- 安全與觀測：IAM 與服務帳戶、Secret Manager、Cloud Armor、Cloud Monitoring、Cloud Logging。
- 特色是全球性的網路與服務、資料分析（BigQuery）、容器（Kubernetes、Cloud Run）。
- 留意全球性元件的影響範圍、服務改名、BigQuery 查詢費、流出流量。

## 名詞表

| 中文 | 英文 | 一句話解釋 |
|---|---|---|
| Google Cloud 專案 | Project | Google Cloud 上組織資源、權限與帳單的單位。 |
| Google Cloud 虛擬機器 | Compute Engine | Google Cloud 的虛擬機器服務。 |
| Google Cloud 無伺服器容器 | Cloud Run | 執行容器並自動擴充、可縮到零的服務。 |
| Google Cloud 函式服務 | Cloud Run functions | Google Cloud 的函式即服務。 |
| Google Cloud 受管 Kubernetes | GKE (Google Kubernetes Engine) | Google Cloud 的受管 Kubernetes 服務。 |
| Google Cloud 物件儲存 | Cloud Storage | Google Cloud 的物件儲存服務。 |
| Google Cloud 關聯式資料庫 | Cloud SQL / AlloyDB | Google Cloud 的受管關聯式資料庫。 |
| 全球分散式資料庫 | Spanner | 可跨區域水平擴充且強一致的關聯式資料庫。 |
| 即時文件資料庫 | Firestore | 可把資料變更即時同步到用戶端的文件資料庫。 |
| 寬欄資料庫服務 | Bigtable | Google Cloud 的大規模寬欄資料庫。 |
| 無伺服器資料倉儲 | BigQuery | 以 SQL 分析巨量資料的無伺服器服務。 |
| Google Cloud 發布訂閱 | Pub/Sub | Google Cloud 的全球訊息服務。 |
| Google Cloud 工作佇列 | Cloud Tasks | 可控制速率與延後執行的工作佇列。 |
| 任播 | Anycast | 同一個 IP 位址由多個地點同時宣告，流量自動送往最近的一處。 |
| 服務帳戶 | Service Account | 代表程式而非人的身分。 |
| 資料倉儲 | Data Warehouse | 專為大量資料分析而設計的資料庫。 |
