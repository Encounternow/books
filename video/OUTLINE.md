# 《會動的故事：影片拍攝與剪輯實作課》全書大綱

共用規範：根目錄 `STYLE_GUIDE.md`。姊妹作是 `photo/`《看見光》，攝影的基礎（曝光、鏡頭、光、構圖）在那一本，這本只複習影片特有的部分。

**使用者的要求**：「再幫我做 2 本書，一個是拍影片，一個是攝影（照片）」。沿用書架的做法：理論加實作、通用例子。

**寫法規則**
- 第 21 章是使用者後來要求加的例外：「影片那本書，可以再幫我加上 davinci 的操作嗎？可以有一個章節完整的教」「你可以都寫，但註明有些是要付費的才能用」。只有這一章綁軟體（DaVinci Resolve 21），付費功能一律標〔付費〕。改版時要重新查證選單位置和免費／Studio 的界線。
- 不綁廠牌。從手機到可換鏡頭的相機都適用。按鈕位置、選單名稱不寫（各家不同、會改版），寫「在相機上找這個功能」。
- 人物：小宇（想替社團拍紀錄短片的國中生）、已經升上學姊的小晴、周老師。虛構。不用任何真人或公司的資料，不放使用者的個人資訊。
- 不能放圖片檔。圖用 ASCII（每行 ≤64 欄，手機上最好 ≤44 欄、直排、CJK 後不對齊、不畫方框）或表格。視覺的部分交給 `src/files/lab.html`（影片實驗室：快門與動態模糊、容量、慢動作、軸線、畫面比例）。
- 每章結構同 STYLE_GUIDE。活動至少 2 個，都要是「拿起相機或手機就能做」。想一想 4–5 題。長度約 3000–5000 字。
- 「用工具看看」：相機或手機本身、攝影實驗室、或一小段 Python 計算（只用標準函式庫，`scripts/snippets/chNN.py`，章節裡用 `<!--code:chNN-->` 佔位，最後一次插入並實跑）。
- 數學只用到加減乘除和「一級＝兩倍」。公式放在程式和表格裡，正文不出現對數和三角函數。
- 每個規則都講「它解決什麼」和「什麼時候打破它」。
- 法律相關內容（肖像、著作權、空拍）只講原則並註明不是法律意見、以主管機關公告為準。

## 查證過的事實（2026-12 搜尋）
- 內容憑證（C2PA / Content Credentials）：Leica M11-P 是第一台內建的相機；Sony、Canon（EOS R1、R5 Mark II，2025-07 韌體）陸續支援；Nikon 的服務 2025 年因安全問題暫停；Google Pixel 10 是第一支原生支援的手機；Canon 2026-05 推出給新聞機構的真實性系統；Sony 的驗證服務 2026-12 開放給個人攝影師（付費）。AI 產生的圖片也開始帶有憑證。
- 台灣空拍（影片書用）：自然人的遙控無人機起飛重量 250 公克以上要註冊（年滿 16 歲、效期 2 年）；2 公斤以上要操作證；高度以 400 呎為界；有禁航區與限航區，用民航局的系統查詢；2026 年有 Remote ID 等新制與爭議。以民航局公告為準。
- YouTube 建議的上傳設定（影片書用）：MP4、H.264、漸進式掃描、影格率和拍攝時相同、音訊 AAC 48 kHz；SDR 建議位元率 1080p 約 8 Mbps（高影格率 12）、4K 約 35–45 Mbps（高影格率 53–68）。

- DaVinci Resolve（第 21 章用，2026-12 搜尋）：21 版 2026-04 NAB 發表、2026-06-02 正式版，寫作時最新是 21.2（2026-11）；21 版新增 Photo 頁。免費版輸出上限 UHD 3840×2160、60 fps；Studio 才有：時間與空間降噪（含 UltraNR）、Voice Isolation、Dialogue Separator、Music Remixer、Magic Mask、Smart Reframe、Super Scale、Speed Warp、語音轉文字與文字剪接、Create Subtitles from Audio、AI Animated Subtitles、IntelliSearch、Film Look Creator、鏡頭變形校正、多 GPU、進階 HDR、Python 腳本（21.1 起移到 Studio）。免費版有 Auto Color、Shot Match、Dialogue Leveler。Studio 專用效果在免費版可預覽，輸出會有浮水印。免費版的 H.264／H.265 支援依作業系統而不同。來源：Blackmagic 官方 readme 與 21 版 New Features Guide、RedShark、CG Channel、pixflow、davinciresolveclub。選單路徑沒有實機驗證。

## 章節
見 `src/SUMMARY.md`。
