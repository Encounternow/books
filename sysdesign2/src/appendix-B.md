# 附錄 B　開源軟體與雲端受管服務對照

這張表把本冊介紹的開源軟體，對應到幾家雲端平台上功能相近的受管服務。

標記的意思（詳見第 17 章）：

- 沒有標記：服務商替你執行**同一套開源軟體**，或提供幾乎相同的東西。
- 〔相容〕：服務商自己的實作，使用相同的通訊協定。常用的操作相同，細節可能不同。
- 〔獨有〕：只有這家有、介面也是它專屬的服務，功能相近但不能直接互換。

> 以 2026 年 12 月為準。服務的名稱、功能與可用的區域經常變動；表中沒有列出不代表該平台做不到。使用前請看官方文件。

## 訊息與事件

| 積木 | 開源軟體 | AWS | Google Cloud | Azure | Cloudflare |
|---|---|---|---|---|---|
| 佇列型訊息 | RabbitMQ、ActiveMQ | Amazon MQ；SQS〔獨有〕 | Cloud Tasks〔獨有〕 | Service Bus〔獨有〕 | Queues〔獨有〕 |
| 發布訂閱 | RabbitMQ（fanout）、NATS | SNS〔獨有〕 | Pub/Sub〔獨有〕 | Service Bus 主題、Event Grid〔獨有〕 | （Queues 搭配 Workers） |
| 日誌型串流 | Kafka | MSK；Kinesis〔獨有〕 | 受管的 Kafka 服務；Pub/Sub〔獨有〕 | Event Hubs〔相容 Kafka 協定〕 | Pipelines〔獨有，把串流資料寫入 R2〕 |
| 事件路由 | — | EventBridge〔獨有〕 | Eventarc〔獨有〕 | Event Grid〔獨有〕 | — |
| 串流處理 | Flink、Kafka Streams、Spark | 受管的 Flink 服務 | Dataflow | Stream Analytics〔獨有〕 | — |
| 工作流程 | Temporal、Airflow | Step Functions〔獨有〕；受管的 Airflow | Workflows〔獨有〕；Cloud Composer | Logic Apps、Durable Functions〔獨有〕 | Workflows〔獨有〕 |
| 物聯網訊息 | MQTT 代理 | IoT Core | （合作夥伴的服務） | IoT Hub | — |

## 資料庫與儲存

| 積木 | 開源軟體 | AWS | Google Cloud | Azure | Cloudflare |
|---|---|---|---|---|---|
| 關聯式 | PostgreSQL、MySQL、MariaDB | RDS；Aurora〔相容〕 | Cloud SQL；AlloyDB〔相容〕 | Azure Database for PostgreSQL／MySQL；Azure SQL | D1（SQLite）；Hyperdrive 連接外部資料庫 |
| 連線池 | PgBouncer、ProxySQL | RDS Proxy | 內建或自行架設 | 內建的 PgBouncer | Hyperdrive |
| 記憶體鍵值 | Redis、Valkey、Memcached | ElastiCache；MemoryDB | Memorystore | Azure 的受管 Redis 服務 | KV〔獨有，最終一致〕 |
| 文件 | MongoDB | DocumentDB〔相容〕 | Firestore〔獨有，另有相容介面〕 | Cosmos DB〔相容〕 | —（D1 的 JSON 功能、Durable Objects） |
| 寬欄 | Cassandra、ScyllaDB、HBase | Keyspaces〔相容〕；DynamoDB〔獨有〕 | Bigtable〔相容 HBase 介面〕 | Cosmos DB〔相容〕；受管的 Cassandra | — |
| 搜尋 | Elasticsearch、OpenSearch | OpenSearch Service | Vertex AI Search〔獨有〕 | Azure AI Search〔獨有〕 | — |
| 時間序列 | InfluxDB、TimescaleDB | Timestream〔獨有〕 | Bigtable、BigQuery | Azure Data Explorer〔獨有〕 | Analytics Engine〔獨有〕 |
| 圖 | Neo4j | Neptune | Spanner 的圖功能 | Cosmos DB 的圖介面 | — |
| 向量 | pgvector、Milvus、Qdrant | OpenSearch、Aurora 的 pgvector、S3 Vectors | AlloyDB、Vertex AI 的向量搜尋 | Azure AI Search、Cosmos DB | Vectorize〔獨有〕 |
| 資料倉儲 | ClickHouse | Redshift〔獨有〕 | BigQuery〔獨有〕 | Synapse、Fabric〔獨有〕 | — |
| 資料湖查詢 | Spark、Trino、DuckDB | EMR、Athena、Glue | Dataproc、BigQuery | Synapse、受管的 Spark 服務 | R2 上的資料目錄與查詢功能 |
| 分散式 SQL | CockroachDB、TiDB、YugabyteDB、Vitess、Citus | Aurora DSQL〔獨有〕 | Spanner〔獨有〕 | 以 Citus 為基礎的受管 PostgreSQL | — |
| 協調 | etcd、ZooKeeper | （內建於受管的 Kubernetes 與 Kafka） | 同左 | 同左 | Durable Objects〔獨有〕 |
| 物件儲存 | MinIO、Ceph | S3 | Cloud Storage | Blob Storage | R2〔相容 S3 介面〕 |

## 入口、運算與平台

| 積木 | 開源軟體 | AWS | Google Cloud | Azure | Cloudflare |
|---|---|---|---|---|---|
| 反向代理、負載平衡 | Nginx、HAProxy、Envoy | ELB（ALB、NLB） | Cloud Load Balancing | Application Gateway、Load Balancer、Front Door | Load Balancing |
| API 閘道 | Kong、APISIX | API Gateway | API Gateway、Apigee | API Management | API Shield、Workers |
| CDN 與快取 | Varnish | CloudFront | Cloud CDN | Front Door、CDN | CDN |
| 憑證 | Caddy、certbot | Certificate Manager | Certificate Manager | Key Vault 憑證、App Service 憑證 | SSL/TLS |
| 容器倉庫 | Harbor | ECR | Artifact Registry | Container Registry | —（Workers 的容器功能內建） |
| 容器編排 | Kubernetes | EKS | GKE | AKS | — |
| 無伺服器容器 | Knative | ECS on Fargate | Cloud Run | Container Apps | Containers |
| 函式 | OpenFaaS | Lambda | Cloud Run functions | Azure Functions | Workers |
| 服務網格 | Istio、Linkerd | VPC Lattice | Cloud Service Mesh | 受管的 Istio 附加元件 | — |
| 服務發現 | Consul | Cloud Map | 內建於 GKE 與 Cloud Run | 內建於 AKS | 服務綁定 |

## 觀測與營運

| 積木 | 開源軟體 | AWS | Google Cloud | Azure | Cloudflare |
|---|---|---|---|---|---|
| 指標 | Prometheus | CloudWatch；受管的 Prometheus | Cloud Monitoring；受管的 Prometheus | Azure Monitor；受管的 Prometheus | Workers 的觀測功能 |
| 儀表板 | Grafana | 受管的 Grafana；CloudWatch 儀表板 | Cloud Monitoring 儀表板 | 受管的 Grafana | 儀表板與 Analytics |
| 日誌 | ELK、Loki、Fluent Bit | CloudWatch Logs；OpenSearch Service | Cloud Logging | Log Analytics | Workers Logs、Logpush |
| 追蹤 | Jaeger、Zipkin、Tempo | X-Ray | Cloud Trace | Application Insights | Workers 的觀測功能 |
| 統一的觀測規格 | OpenTelemetry | 各家都支援接收 OpenTelemetry 的資料 | 同左 | 同左 | 同左 |
| 基礎設施即程式碼 | Terraform、OpenTofu、Pulumi | CloudFormation、CDK | Infrastructure Manager | Bicep、ARM 範本 | Wrangler 設定檔 |
| 持續整合與部署 | Jenkins、Argo CD | CodeBuild、CodePipeline | Cloud Build、Cloud Deploy | Azure Pipelines | Workers Builds |
| 機密管理 | Vault | Secrets Manager | Secret Manager | Key Vault | Workers Secrets、Secrets Store |
| 使用者身分 | Keycloak | Cognito | Identity Platform、Firebase Authentication | Entra ID、Entra External ID | Access |

## 讀這張表的三個提醒

1. **〔相容〕不等於相同。** 採用之前，找到那個服務的文件裡說明「與原版的差異」「不支援的功能」的那一頁。
2. **〔獨有〕的服務通常維運負擔最輕，也綁得最深。** 這是取捨，不是對錯（第一冊第 14 章）。
3. **同一列的服務可以互相參考，但不能直接替換。** 一致性的保證、限制、計價的方式都可能不同。換之前把第 13 章的五個問題重新問一遍。
