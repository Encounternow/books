# 附錄 B　練習資料集與試算表公式

## 檔案

| 檔案 | 用途 |
|---|---|
| [stickerlab_events.csv](data/stickerlab_events.csv) | 練習資料集，約 1 MB，11,461 筆事件 |
| [import_to_posthog.py](data/import_to_posthog.py) | 把練習資料匯入自己的 PostHog 專案（第 3 章） |
| [貼圖工坊 mini 網站檔案](files/stickerlab-mini/index.html) | 第 3 章的練習網站：index.html、editor.html、pricing.html、checkout.html、ph.js、ga.js（第 16 章）、style.css |

## 資料集是怎麼來的

「貼圖工坊 StickerLab」是**虛構**的網站，資料是用程式模擬的。程式用固定的亂數種子，所以每次產生的資料都一模一樣，書裡的數字才對得起來。模擬的規則包括：每天的訪客數隨時間慢慢成長、週末比較多；不同來源的手機比例與註冊率不同；註冊、做貼圖、結帳、付款各有機率；付費用戶回來的機率比免費用戶高很多；以及幾個刻意放進去的「事件」，等你在各章發現。

資料裡沒有任何真實的人。模擬資料的好處是乾淨、答案確定；壞處是比真實世界簡單，例如每個人只有一個 distinct_id、事件一定照順序發生、沒有停留秒數。

## 欄位說明

| 欄 | 欄位 | 範例 | 說明 |
|---|---|---|---|
| A | timestamp | 2026-10-22T12:13:24+08:00 | 事件發生的時間（台灣時間） |
| B | date | 2026-10-22 | 日期，方便依天統計 |
| C | week | 7 | 第幾週（1～8），2026-09-07 星期一是第 1 週的開始 |
| D | distinct_id | u02708 | 使用者編號 |
| E | event | sticker_generated | 事件名稱 |
| F | session_id | s03497 | 工作階段編號 |
| G | page | /editor | 頁面路徑（只有和頁面有關的事件才有） |
| H | source | instagram | 來源（只有第一次來訪的事件和註冊事件才有）：google、instagram、line、youtube、direct |
| I | device | mobile | 裝置：mobile、desktop |
| J | style | 可愛 | 貼圖風格（只有 sticker_generated 有） |
| K | plan | monthly | 方案：monthly、yearly（結帳與付款相關事件才有） |
| L | amount | 149 | 付款金額（只有 payment_completed 有） |

`week` 的算法：`=INT((日期 − DATE(2026,9,7)) / 7) + 1`。

## 事件種類

| 事件 | 筆數 | 意思 |
|---|---|---|
| $pageview | 7,856 | 打開頁面 |
| sticker_generated | 2,513 | 做出一張貼圖 |
| signed_up | 825 | 註冊 |
| checkout_started | 121 | 開始結帳 |
| $rageclick | 92 | 狂點 |
| payment_completed | 54 | 付款完成 |
| 合計 | 11,461 | |

## 對答案用的關鍵數字

| 項目 | 數字 | 章節 |
|---|---|---|
| 訪客（不重複 distinct_id） | 3,487 | 2 |
| 工作階段（不重複 session_id） | 4,316 | 2 |
| 單頁工作階段 | 1,225（28.4%） | 4 |
| 每週訪客（第 1～8 週） | 317、376、408、396、750、580、555、598 | 4 |
| 主要漏斗（14 天時間窗） | 3,487 → 825 → 451 → 121 → 54 | 6 |
| 主要漏斗（1 天時間窗） | 3,487 → 694 → 378 → 52 → 21 | 6 |
| 各來源訪客 | google 922、instagram 944、line 472、youtube 622、direct 527 | 1、6 |
| 各來源註冊率 | google 30.0%、instagram 13.0%、line 27.8%、youtube 21.2%、direct 30.7% | 6 |
| 付費用戶 | 54 人（月繳 38、年繳 16），營收 29,502 元 | 5、7 |
| 每週做貼圖的人數（第 1～8 週） | 35、60、79、94、139、147、148、166 | 5、9 |
| 風格 | 可愛 890、像素 505、Q 版 496、水彩 365、復古 257 | 5 |
| 平均週留存（首次做貼圖為分群） | 第 1 週 37.3%、第 2 週 34.3%、第 3 週 28.4% | 8 |
| 看完價格頁的下一步（1,200 次） | 離開 508、/ 264、signed_up 170、/gallery 137、/checkout 121 | 9 |
| rage click | 92 次、21 人、全部手機結帳頁、第 5～6 週 | 10 |
| Stickiness（活躍人週的天數） | 1 天 729、2 天 114、3 天 25（合計 868） | 9 |
| ARPPU | 29,502 ÷ 54 ≈ 546 元 | 13 |
| 第 5 週新的 YouTube 訪客 | 339 人，其中 5 人付費 | 13 |
| 第一次接觸營收 | instagram 9,983、google 9,387、direct 6,407、youtube 2,384、line 1,341 | 14 |
| 最後一次接觸營收 | （回訪）19,370、instagram 3,576、google 2,086、youtube 1,937、direct 1,788、line 745 | 14 |
| 第一次來訪就付款 | 54 人中 21 人 | 14 |
| 註冊率依裝置 | 手機 22.6%、電腦 25.6%；同來源組成重算：手機約 28.2%、電腦約 22.3% | 15 |

## 藏在資料裡的故事（劇透）

建議做完第 18 章健檢報告之後再打開。

<details><summary>點開看所有藏在資料裡的事件</summary>

1. **YouTube 暴增**：10 月 7 日（第 5 週星期三）有 YouTuber 介紹，當天 youtube 訪客 175 人，之後兩天 99、46 人。註冊增加了，但 YouTube 訪客的付款率是所有來源最低（1.13%）。
2. **手機付款 bug**：10 月 5 日到 10 月 18 日（第 5、6 週），手機付款頁失效，手機結帳 26 人只有 1 人付款成功，期間 21 人在手機結帳頁狂點共 92 次。
3. **來源的意圖差異**：Instagram 訪客從 /gallery 進站，人數最多但註冊率最低（13.0%）；Google 和 LINE 轉換最好。
4. **付費用戶黏著度高**：付費用戶平均做 10.6 張貼圖，免費用戶 4.9 張；付費用戶第 1～6 週的平均留存在 44%～88% 之間，免費用戶在 10%～34% 之間。
5. **漏水的桶子**：活躍人數一直成長，但沉睡的人增加得更快，成長品質比從 1.79 降到 1.0～1.2。
6. **價格頁**：看完價格頁有 42.3% 直接離開，去結帳的都是已經做過貼圖的人。

</details>

## 試算表公式速查

| 想做什麼 | 公式 | 例子 |
|---|---|---|
| 數有幾筆 | `COUNTA(範圍)` | `=COUNTA(E2:E)` |
| 數符合條件的筆數 | `COUNTIF(範圍, 條件)` | `=COUNTIF(E2:E, "signed_up")` |
| 數符合多個條件的筆數 | `COUNTIFS(範圍1, 條件1, 範圍2, 條件2, …)` | `=COUNTIFS(E2:E, "payment_completed", I2:I, "mobile")` |
| 數不重複的值 | `COUNTUNIQUE(範圍)` | `=COUNTUNIQUE(D2:D)` |
| 只取符合條件的資料 | `FILTER(範圍, 條件)` | `=FILTER(D2:D, E2:E="$rageclick")` |
| 符合條件的加總 | `SUMIF(範圍, 條件, 加總範圍)` | `=SUMIF(E2:E, "payment_completed", L2:L)` |
| 依條件給不同的值 | `IF(條件, 是, 否)` | `=IF(E3>0, "付費", "免費")` |
| 找第一筆符合的資料 | `VLOOKUP(要找的值, 範圍, 第幾欄, FALSE)` | `=VLOOKUP(A3, events!D:H, 5, FALSE)` |
| 找第一個大於 0 的位置 | `MATCH(TRUE, INDEX(範圍>0, 0), 0)` | `=MATCH(TRUE, INDEX(B3:I3>0, 0), 0)` |
| 隨機 0～1 | `RAND()` | `=IF(RAND()<0.2, 1, 0)` |
| 平均 | `AVERAGE(範圍)` | `=AVERAGE(A2:A51)` |
| 固定儲存格（拉公式時不動） | 加 `$` | `=B3/$B$2` |

## 樞紐分析表速查

| 想得到 | 列 | 欄 | 值（摘要方式） | 篩選器 |
|---|---|---|---|---|
| 每週不重複訪客 | week | — | distinct_id（COUNTUNIQUE） | — |
| 每週各裝置付款數 | week | device | event（COUNTA） | event ＝ payment_completed |
| 各風格貼圖數 | style | — | event（COUNTA） | event ＝ sticker_generated |
| 每人做過哪些事件（漏斗用） | distinct_id | event | event（COUNTA） | — |
| 每人每週做貼圖次數（留存用） | distinct_id | week | event（COUNTA） | event ＝ sticker_generated |
| 每個工作階段的事件數 | session_id | — | event（COUNTA） | — |

做漏斗與留存用的樞紐表，記得取消「顯示總計」，不然總計列會被當成一個人。

## 匯入 PostHog 的注意事項

- 需要 Python 3.10 以上與 `pip install posthog`。
- 只能匯入一次；匯兩次所有數字會變兩倍。
- 日期會整週往後平移，讓最後一天落在執行當下的 3～10 天前（PostHog 規定歷史匯入要早於 48 小時）。
- 每個事件會加上屬性 `dataset = stickerlab`。
- 匯入的資料沒有錄影、沒有點擊座標，所以不能看操作錄影和熱點圖；停留時間和跳出率也不準。
- 書中數字和 PostHog 算出來的可能差 1～2%，常見原因是日期範圍切到頭尾、時區或每週起始日設定不同。

## 重新產生資料（給想改規則的人）

產生資料和驗算數字的程式放在本書原始碼的 `analytics/scripts/` 資料夾：`make_dataset.py` 產生資料、`compute_numbers.py` 算出書中所有數字。你可以改模擬規則（例如讓 Instagram 的註冊率變高），重新產生一份自己的資料來練習，但數字就會跟書上不同。
