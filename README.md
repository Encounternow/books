# 書架　book.vichuang.tw

給國小高年級、國中生與零經驗大人的自學實作教材，每本書一個資料夾，用 [mdBook](https://rust-lang.github.io/mdBook/) 編成網頁，推上 `main` 就會自動發布到 https://book.vichuang.tw/ 。

| 資料夾 | 書名 | 網址 |
|---|---|---|
| `electric-play/` | 讓電聽你的話：給國小高年級的互動電子與電腦入門（單一互動網頁，不是 mdBook） | https://book.vichuang.tw/electric-play/ |
| `electric/` | 動手玩電：給國中生的電學、電子學與電路學實作課 | https://book.vichuang.tw/electric/ |
| `physics/` | 動手玩物理：家裡就能做的國中物理實驗課 | https://book.vichuang.tw/physics/ |
| `chemistry/` | 廚房裡的化學：安全又好玩的國中化學實驗課 | https://book.vichuang.tw/chemistry/ |
| `ai-use/` | AI 怎麼用：國中生與家長的 AI 應用課 | https://book.vichuang.tw/ai-use/ |
| `ai-math/` | 小學生也能懂的 AI 數學：用加減乘除看懂機器怎麼學 | https://book.vichuang.tw/ai-math/ |
| `ai-theory/` | AI 怎麼運作：從機器學習到語言模型的直覺課 | https://book.vichuang.tw/ai-theory/ |
| `ai-build/` | AI 工程實作：從 Skill、MCP 到 RAG、LoRA 與自架模型 | https://book.vichuang.tw/ai-build/ |
| `mech/` | 動手玩機械與 3D 列印：從齒輪到自己設計零件 | https://book.vichuang.tw/mech/ |
| `robot/` | 會自己做決定的機器：機器人與控制入門 | https://book.vichuang.tw/robot/ |
| `computer/` | 電腦裡面在做什麼：從開關到程式 | https://book.vichuang.tw/computer/ |
| `structure/` | 為什麼不會倒：蓋房子與造橋 | https://book.vichuang.tw/structure/ |
| `coding/` | 第一行程式：程式入門與演算法 | https://book.vichuang.tw/coding/ |
| `network/` | 訊息怎麼到那裡：網路怎麼通 | https://book.vichuang.tw/network/ |
| `flight/` | 飛起來：飛行與無人機 | https://book.vichuang.tw/flight/ |
| `medicine/` | 醫生怎麼想：人體與醫學 | https://book.vichuang.tw/medicine/ |
| `music/` | 聲音的形狀：聲音與音樂 | https://book.vichuang.tw/music/ |
| `synth/` | 自己做聲音：樂理和電子合成 | https://book.vichuang.tw/synth/ |
| `design/` | 看起來對了：設計的眼睛和方法 | https://book.vichuang.tw/design/ |
| `law/` | 規則是誰訂的：法律怎麼運作 | https://book.vichuang.tw/law/ |
| `news/` | 這是真的嗎：新聞與查證 | https://book.vichuang.tw/news/ |
| `earth/` | 腳下與頭上：地球和天氣 | https://book.vichuang.tw/earth/ |
| `statistics/` | 從資料看世界：零基礎統計學 | https://book.vichuang.tw/statistics/ |
| `economics/` | 生活經濟學：從零用錢看懂世界怎麼運作 | https://book.vichuang.tw/economics/ |
| `accounting/` | 看懂錢的流向：零基礎會計入門 | https://book.vichuang.tw/accounting/ |
| `math/` | 數學這樣想：從國小到國中的數學思考課 | https://book.vichuang.tw/math/ |
| `math2/` | 數學這樣想（進階）：從函數、三角到微積分 | https://book.vichuang.tw/math2/ |
| `english/` | 英文自學地圖：國中生的英文學習法與練習本 | https://book.vichuang.tw/english/ |
| `analytics/` | 看懂使用者行為：數位行銷與產品數據分析實作課 | https://book.vichuang.tw/analytics/ |
| `crypto/` | 守住祕密：密碼學與資訊安全實作課 | https://book.vichuang.tw/crypto/ |
| `sysdesign/` | 撐得住的系統：系統架構設計實作課 | https://book.vichuang.tw/sysdesign/ |
| `sysdesign2/` | 撐得住的系統（進階）：訊息系統、資料庫與大型系統設計 | https://book.vichuang.tw/sysdesign2/ |
| `codedesign/` | 改得動的程式：程式設計、架構與 AI 協作實作課 | https://book.vichuang.tw/codedesign/ |
| `photo/` | 看見光：攝影實作課 | https://book.vichuang.tw/photo/ |
| `video/` | 會動的故事：影片拍攝與剪輯實作課 | https://book.vichuang.tw/video/ |

## 本機預覽

```bash
brew install mdbook          # 只要裝一次
./build.sh serve electric    # 邊改邊看，存檔自動重新整理
./build.sh                   # 建置整個書架到 _site/
./build.sh merge electric    # 把一本書合併成單一 electric/全書.md
```

## 修改內容

- 章節原始檔在 `electric/src/`，一章一個 Markdown 檔，目錄順序由 `electric/src/SUMMARY.md` 決定。
- 圖片放 `electric/src/images/`，用法見該資料夾的 README。
- 共用寫作規範在根目錄 `STYLE_GUIDE.md`，每本書的大綱在各自的 `OUTLINE.md`（電學書另有自己的 `electric/STYLE_GUIDE.md` 與接線圖工具 `tools/bbdraw.py`、`tools/DIAGRAM_GUIDE.md`）。
- 改完 `git commit` 並 `git push`，約 1–2 分鐘後網站更新。

## 加一本新書

1. `mdbook init physics`（資料夾名稱就是網址路徑）。
2. 在 `physics/book.toml` 的 `[output.html]` 加上 `site-url = "/physics/"`。
   同一段再加上 `additional-css = ["theme/custom.css"]` 與 `additional-js = ["theme/font-size.js", "theme/gestures.js"]`，並從任何一本書複製 `theme/custom.css`、`theme/font-size.js`、`theme/gestures.js` 過來（字級設定、讀者調字級的按鈕、每一頁「回到書架」的連結，以及手機上左右滑動換章的手勢）。
3. 在根目錄 `index.html` 的書架加一個連結。
4. 推上 `main`。

## 圖和互動元件

《動手玩電》《動手玩物理》《廚房裡的化學》的附圖是 SVG，另外每章有一到兩個可以操作的互動圖（黃色邊條、標題寫「動手試」）。

| 東西 | 在哪裡 | 說明 |
|---|---|---|
| 畫圖工具 | `tools/figlib.py` | 電路圖（用 schemdraw 畫標準符號）、座標圖、示波器畫面、方塊圖。需要 `pip install schemdraw` |
| 每本書的圖 | `<書>/figs/part*.py` → `<書>/src/images/*.svg` | `python3 <書>/figs/part1.py` 只重畫圖，章節文字不動 |
| 互動元件底層 | `tools/lab/lab-core.js`、`tools/lab/lab.css` | 改完要複製到每本書的 `theme/`（和 `font-size.js` 一樣是每本一份） |
| 每本書的互動元件 | `<書>/theme/lab.js` | 用 `Lab.def('名字', function (root) { … })` 定義 |
| 章節裡的掛載點 | `<div class="lab" data-lab="名字"></div>` | 前後各空一行 |

`book.toml` 要把 `theme/lab.css` 加進 `additional-css`，把 `theme/lab-core.js`、`theme/lab.js` 加進 `additional-js`。

`figs/part*.py` 加上 `--apply` 會從換圖之前的那一版文字（`tools/figlib.py` 裡的 `BASE`）重新產生整章，**會蓋掉之後手改的章節內容**。那是第一次把文字附圖換成 SVG 時用的，平常不要加。

## 互動書（不是 mdBook 的書）

`electric-play/` 整本書是一個自己包含樣式和程式的 `index.html`，沒有 `book.toml`。`build.sh` 會把這種資料夾（有 `index.html`、沒有 `book.toml`）照原樣複製到 `_site/`。

- 要改內容，直接編輯 `electric-play/index.html`。每一章是一個 `<section id="...">`，互動的程式在檔案最後的 `<script>`。
- 字級沿用書架的設定（`localStorage` 的 `book-font-scale`），導覽列最左邊是「書架」的連結。
- 讀者的進度和實驗紀錄存在瀏覽器的 `localStorage`（鍵名 `tame-electricity-1`），改章節的 `id` 會讓舊進度對不上。

## 部署

`.github/workflows/deploy.yml` 會在每次推送時安裝 mdBook、執行 `./build.sh`，把 `_site/` 發布到 GitHub Pages。自訂網域由根目錄的 `CNAME` 檔與 Route 53 的 `book CNAME encounternow.github.io` 紀錄決定。
