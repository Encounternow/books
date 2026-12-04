# 《改得動的程式：程式設計、架構與 AI 協作實作課》全書大綱

共用規範：根目錄 `STYLE_GUIDE.md`。這本講「程式內部怎麼設計」，和 `sysdesign/`（系統架構）是兩件事：那邊是機器之間，這邊是一份程式碼之內。

**使用者的要求**：不是教寫程式語法；要講 SOLID、設計模式、物件導向、函數式等最佳實務；TDD 等開發方法論；以及在 AI vibe coding 之下怎麼和 AI 協作、維持品質、減少 bug。

**寫法規則**
- 例子用虛構的「午餐通」（學校訂便當系統），人物：小安（寫程式的人）、學姊、小華、小美。不用任何公司的資料或真人資訊。
- 每章結構同 STYLE_GUIDE：本章目標、開場、核心概念、動手做、用工具看看、常見錯誤與迷思、想一想、本章小結、名詞表。活動 1–2 個、想一想 4–5 題。
- 每個原則都要講「它解決什麼問題」和「什麼時候不該用」。
- Python 只用標準函式庫，原始檔在 `scripts/snippets/chNN.py`，章節裡用 `<!--code:chNN-->` 佔位，寫完一次插入；`scripts/run_code_blocks.py` 全部實跑。
- 不放圖片檔；ASCII 圖每行 ≤64 欄、直排、CJK 後不對齊、不畫方框。
- AI 相關內容以 2026 年 12 月為準；工具名稱少提，講原則。

## 查證過的事實（2026-12 搜尋）
- vibe coding：Andrej Karpathy 2025-02-02 在 X 上提出；重點是「不看、不完全理解就接受 AI 的程式」。Simon Willison：如果每一行你都審過、測過、看懂，那不叫 vibe coding。一年後 Karpathy 改談 agentic engineering。
- METR 2025-07 隨機對照實驗：16 位資深開源開發者、246 個任務；事前預測快 24%、事後自覺快 20%、實際多花 19% 時間。2026-02 更新：後續實驗有選擇偏誤，數字難以解讀；METR 認為 2026 年初的加速幅度很可能比 2025 年初高。https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/ 、https://metr.org/blog/2026-02-24-uplift-update/
- DORA 2025（State of AI-assisted Software Development，近 5,000 人）：採用率約 90%；AI 是放大器，放大好團隊的長處和差團隊的毛病；產出變多、不穩定也變多；約三成的人對 AI 寫的程式幾乎不信任。https://dora.dev/dora-report-2025/
- Veracode GenAI Code Security：約 45% 的生成任務含已知安全弱點（2026 報告為 44%），語法正確率超過 95%；跨站指令碼的通過率只有 15%；模型變大沒有改善。https://www.veracode.com/blog/spring-2026-genai-code-security/
- GitClear 2026（The Maintainability Gap，6.23 億筆變更，2023–2026）：重複程式區塊 +81%、重構 −70%、掩蓋錯誤的寫法 +47%、兩週內改寫 +15%。GitClear 是賣程式碼分析工具的公司，當作廠商研究看。https://gitclear.com/the_ai_code_quality_maintainability_gap
- AGENTS.md：2025-08 由 OpenAI Codex、Amp、Google Jules、Cursor、Factory 等共同提出的開放格式；純 Markdown、沒有固定欄位；離被編輯檔案最近的那一份優先。https://agents.md
- 規格驅動開發（spec-driven development）：先寫規格，再計畫、拆任務、實作；2025–2026 出現 GitHub Spec Kit、AWS Kiro 等工具。

## 章節
見 `src/SUMMARY.md`。
