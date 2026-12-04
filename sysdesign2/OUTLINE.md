# 《撐得住的系統（進階）：訊息系統、資料庫與大型系統設計》全書大綱

共用規範：根目錄 `STYLE_GUIDE.md`。第一冊在 `sysdesign/`（觀念與積木）；這一冊講「有名字的軟體」和「真實系統的設計」。讀者：讀完第一冊的國中以上學生與大人。

**寫法規則**
- 每介紹一個軟體，回答四件事：為了解決什麼問題而生、核心的設計、適合與不適合的場景、常見的坑。
- 例子用虛構的「午餐通」延續第一冊；講真實公司的系統時，只用它們公開發表過的文章、演講、論文，並註明「系統一直在改，這是當時公開的設計思路」。不用任何非公開的公司資料。
- 每章結構同 STYLE_GUIDE（本章目標、開場、核心概念、動手做、用工具看看、常見錯誤與迷思、想一想、本章小結、名詞表），但篇幅比第一冊短：活動 1–2 個、想一想 4–5 題。
- Python 只用標準函式庫，原始檔在 `scripts/snippets/chNN.py`，章節裡用 `<!--code:chNN-->` 佔位，寫完後一次插入；`scripts/run_code_blocks.py` 全部實跑。
- 不放圖片檔；ASCII 圖每行 ≤64 欄、直排、CJK 後不對齊。
- 版本與授權以 2026 年 12 月為準，書中提醒會變。

## 查證過的事實（2026-12）
- Kafka 4.0（2025-03）是第一個完全不需要 ZooKeeper 的主要版本（只剩 KRaft）；同版以搶先體驗形式加入 Queues for Kafka（KIP-932，share group）；4.4.0 於 2026-10 發布，share group 支援死信佇列。
- RabbitMQ 4.0（2024-09）移除 classic queue 的鏡像；可複寫的型別是 quorum queue（Raft）與 stream；AMQP 1.0 成為核心協定；4.2 起以 Khepri（Raft）為預設的中繼資料儲存。
- Redis：2024-03 改為 RSALv2/SSPLv1；Valkey 同月在 Linux Foundation 下分支（BSD 授權，AWS、Google、Oracle 等支持）；Redis 8（2025-05）加上 AGPLv3 選項。Elastic 也在 2024-08 加回 AGPL；OpenSearch 是 2021 年的分支。
- 第一冊已查：AWS ap-east-2、GCP asia-east1、Cloudflare 330+ 城市、三次事故。

## 章節
見 `src/SUMMARY.md`。第 21 章「訂位與搶票」是使用者指定要有的（訂機票、搶票系統）。

## 後來補的
- 第 11 章之二「向量資料庫與 AI 檢索」（`11-2-向量資料庫與AI檢索.md`）：使用者問「資料庫那本沒有 AI 用的向量型資料庫？」之後補的獨立章節。為了不讓第 12 章以後全部重新編號（會弄壞書內大量的章節引用和已公開的網址），用「之二」而不是插入新的章號。
- 查證（2026-12）：pgvector 有 HNSW 與 IVFFlat；vector 型別可建索引到 2,000 維、halfvec 到 4,000 維；0.8.0（2024-10）加入 iterative index scan；0.8.2（2026-02）修安全性問題。Amazon S3 Vectors 2025-12 正式推出，每個索引最多 20 億個向量。
