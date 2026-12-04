# 附錄 D　名詞對照表

依英文字母排序。「章」是第一次詳細介紹的章節。同一個名詞在多章出現時，只列第一次。

| 中文 | 英文 | 一句話解釋 | 章 |
|---|---|---|---|
| 抽象工廠 | abstract factory | 建立一整組互相搭配的物件的工廠 | 8 |
| 抽象 | abstraction | 只描述「做什麼」而不涉及「怎麼做」的介面或概念 | 5 |
| 驗收條件 | acceptance criteria | 判斷一項工作是否完成並正確的具體條件 | 20 |
| 驗收測試 | acceptance test | 從使用者的角度確認一個功能是否符合需求的測試 | 16 |
| 驗收測試驅動開發 | Acceptance Test-Driven Development | 先與業務確認驗收例子，再據以開發 | 16 |
| 轉接器 | adapter | 把一個介面轉換成使用者期待的另一個介面 | 9 |
| 代理式工程 | agentic engineering | 以 AI 代理人執行、但由人有紀律地指揮與驗證的開發方式 | 19 |
| 專案指令檔 | agent instruction file | 放在專案中、供 AI 工具自動讀取的工作說明，例如 AGENTS.md | 20 |
| 聚合 | aggregate | 必須當成一個整體來保持一致的一組物件 | 13 |
| 聚合根 | aggregate root | 聚合對外唯一的入口，負責維護整體的不變量 | 13 |
| 敏捷開發 | agile development | 以短迭代和快速回饋為核心的一組開發價值觀 | 18 |
| 放大器效應 | amplifier effect | AI 會同時放大團隊既有的長處與缺點 | 19 |
| 貧血模型 | anemic domain model | 類別只有資料沒有行為，規則都散落在外面 | 4 |
| 防腐層 | anti-corruption layer | 隔開外部系統的概念與命名，保護自己模型的一層轉接 | 9 |
| 反模式 | anti-pattern | 常見、看似合理，實際上會造成問題的做法 | 11 |
| 架構 | architecture | 程式中重要而難以改變的結構決定，包含模組邊界與依賴方向 | 12 |
| 架構決策紀錄 | architecture decision record | 用背景、決定、後果三段，記錄一個重要設計決定的簡短文件 | 22 |
| 自動化測試 | automated test | 執行程式並自動檢查結果的另一段程式 | 15 |
| 向後相容 | backward compatibility | 新版本仍能讓舊的使用者正常運作 | 14 |
| 行為型模式 | behavioral pattern | 處理物件之間如何分工與溝通的一類模式 | 10 |
| 行為驅動開發 | Behavior-Driven Development | 用業務語言描述行為並轉成測試的開發方式 | 16 |
| 大泥球 | big ball of mud | 沒有可辨認結構、所有東西互相糾纏的系統 | 11 |
| 大重寫 | big rewrite | 丟棄現有程式、從頭重新開發整個系統 | 17 |
| 邊界 | boundary | 資料從外部進入程式的地方 | 7 |
| 邊界值 | boundary value | 位於規則分界上及其兩側的輸入值 | 15 |
| 限界上下文 | bounded context | 一個模型與其語言適用的明確範圍 | 13 |
| 分支 | branch | 從主線分出、可以獨立修改的一條開發路線 | 18 |
| 破壞性變更 | breaking change | 會讓現有的使用者無法正常運作的修改 | 14 |
| 橋接 | bridge | 把兩個獨立變化的方向分開，各自擴充 | 9 |
| 建造者 | builder | 分步驟設定選項，最後一次產生複雜物件 | 8 |
| 貨物崇拜 | cargo cult | 模仿別人做法的外形，卻不了解它的用意 | 11 |
| 責任鏈 | chain of responsibility | 請求依序經過一串處理者，各自決定處理或往下傳 | 10 |
| 變更放大 | change amplification | 一個概念上很小的改變，需要修改程式的很多地方 | 1 |
| 特徵測試 | characterization test | 把程式目前的實際行為記錄下來當作預期的測試 | 17 |
| 循環依賴 | circular dependency | 幾個模組沿著依賴關係繞成一圈 | 3 |
| 類別 | class | 物件的設計圖 | 4 |
| 乾淨架構 | clean architecture | 以同心圓表示、依賴只能由外向內的架構 | 12 |
| 閉包 | closure | 記住了建立時周圍變數的函式 | 6 |
| 覆蓋率 | code coverage | 測試執行時跑到的程式所佔的比例 | 15 |
| 程式碼審查 | code review | 合併之前由另一個人檢視修改 | 18 |
| 程式碼異味 | code smell | 暗示可能有設計問題的表面特徵 | 2 |
| 程式代理人 | coding agent | 能自己讀檔案、執行指令、修改多個檔案來完成任務的 AI 工具 | 19 |
| 認知負荷 | cognitive load | 要完成一件事，腦袋裡必須同時記住的資訊量 | 1 |
| 內聚 | cohesion | 一個模組內部的東西彼此相關的程度 | 3 |
| 命令 | command | 把一個動作連同所需的資訊包成物件 | 10 |
| 命令查詢分離 | command-query separation | 一個函式要嘛回答問題、要嘛改變狀態，不要兩者都做 | 2 |
| 提交 | commit | 版本控制中一次修改的紀錄 | 18 |
| 複雜度 | complexity | 讓程式難以理解和修改的一切因素 | 1 |
| 組合模式 | composite | 讓單一物件與物件的集合以同樣的方式被處理 | 9 |
| 組合 | composition | 一個物件擁有其他物件，並把工作交給它們 | 4 |
| 組合根 | composition root | 程式中負責建立所有具體物件並把它們接在一起的地方 | 8 |
| 理解債 | comprehension debt | 程式已經存在並運作，卻沒有人真正理解它所累積的成本 | 19 |
| 脈絡 | context | AI 在產生回應時能看到的所有資訊 | 19 |
| 脈絡工程 | context engineering | 有計畫地準備 AI 完成任務所需的資訊 | 20 |
| 上下文地圖 | context map | 描述各個限界上下文之間關係的圖 | 13 |
| 脈絡視窗 | context window | AI 一次能處理的文字量上限 | 20 |
| 持續交付 | continuous delivery | 讓主線隨時處於可以上線的狀態 | 18 |
| 持續部署 | continuous deployment | 通過自動檢查的修改自動上線 | 18 |
| 持續整合 | continuous integration | 頻繁合併，並在每次合併時自動建置與測試 | 18 |
| 契約 | contract | 提供者對使用者做出的、關於介面行為的承諾 | 14 |
| 契約測試 | contract testing | 以自動化測試確認提供者符合使用者的期待 | 14 |
| 對照實驗 | controlled comparison | 只改變一個條件，比較兩種做法結果的方式 | 22 |
| 反例 | counterexample | 讓某個性質不成立的一組具體輸入 | 21 |
| 耦合 | coupling | 兩個模組互相依賴的程度 | 3 |
| 建立型模式 | creational pattern | 處理物件如何被建立的一類模式 | 8 |
| 資料泥團 | data clump | 總是一起出現的幾個資料項，卻沒有被包成一個物件 | 2 |
| 死碼 | dead code | 不會被執行或沒有被使用的程式 | 2 |
| 宣告式 | declarative | 描述想要的結果，而不是一步一步的做法 | 6 |
| 裝飾器 | decorator | 以相同介面包住原物件，在呼叫前後加上行為 | 9 |
| 深模組 | deep module | 介面簡單但是功能豐富的模組 | 3 |
| 防禦式程式設計 | defensive programming | 假設輸入可能有問題，主動檢查並處理 | 7 |
| 完成的定義 | definition of done | 團隊約定一項工作必須滿足哪些條件才算完成 | 20 |
| 依賴 | dependency | 一個物件運作時需要用到的其他東西 | 8 |
| 依賴注入 | dependency injection | 物件需要的東西由外面交進來，不在內部自己建立 | 5 |
| 依賴反轉原則 | Dependency Inversion Principle | 高層規則與低層細節都依賴抽象，細節配合抽象 | 5 |
| 依賴規則 | dependency rule | 原始碼的依賴只能指向更核心的那一層 | 12 |
| 棄用 | deprecation | 宣告某個功能將被移除，並說明替代方案 | 14 |
| 設計模式 | design pattern | 針對反覆出現的設計問題，一種有名字的常見解法 | 8 |
| 設計審查 | design review | 在實作之前或之後，由其他人檢視設計的取捨與風險 | 22 |
| 依賴注入容器 | DI container | 自動建立物件並接好依賴的工具 | 8 |
| 發散式改變 | divergent change | 同一個模組因為許多不相干的理由而被修改 | 2 |
| 領域 | domain | 軟體要處理的業務範圍 | 13 |
| 領域驅動設計 | Domain-Driven Design | 讓軟體的結構與語言貼近業務本身的設計方法 | 13 |
| 領域事件 | domain event | 記錄領域中發生的一件有業務意義的事 | 13 |
| 領域模型 | domain model | 對領域的一種簡化理解，並以程式表達出來 | 13 |
| 領域服務 | domain service | 放置不屬於任何單一實體或值物件的領域規則 | 13 |
| 被驅動端轉接器 | driven adapter | 被核心呼叫、用具體技術實作港口的轉接器 | 12 |
| 驅動端轉接器 | driving adapter | 從外面呼叫核心的轉接器，例如網頁處理程式 | 12 |
| 不要重複 | DRY | 每一項知識在系統中只該有一個權威的表示 | 11 |
| 鴨子型別 | duck typing | 不看物件的類別，只看它有沒有需要的方法 | 4 |
| 封裝 | encapsulation | 把資料藏在物件內部，只能透過它提供的方法使用 | 4 |
| 端對端測試 | end-to-end test | 從使用者的操作到最終結果、測整個系統的測試 | 15 |
| 實體 | entity | 核心中代表商業概念並帶有規則的物件 | 12 |
| 列舉 | enum | 只能是幾個固定值之一的型別 | 7 |
| 事件風暴 | event storming | 用便利貼列出領域事件來共同理解業務的工作坊 | 13 |
| 例外 | exception | 出錯時中斷正常流程、往上層傳遞的機制 | 7 |
| 擴張與收縮 | expand and contract | 先新舊並存、遷移使用者、再移除舊的，三步驟的修改方式 | 14 |
| 提取函式 | extract function | 把一段程式抽成一個有名字的函式 | 17 |
| 極限程式設計 | Extreme Programming | 強調測試、重構、持續整合等技術實務的敏捷方法 | 18 |
| 外觀 | facade | 替一組複雜的模組提供一個簡單的入口 | 9 |
| 工廠 | factory | 集中負責決定並建立具體物件的函式或物件 | 8 |
| 快速失敗 | fail fast | 一發現問題就立刻明顯地停止，不帶著錯誤繼續執行 | 7 |
| 假物件 | fake | 具有簡化但可運作之實作的測試替身 | 15 |
| 假實作 | fake it | 先用寫死的值讓測試通過，之後再一般化 | 16 |
| 依戀情結 | feature envy | 一個函式對別的物件的資料比對自己的更感興趣 | 2 |
| 功能開關 | feature flag | 用設定控制某個功能是否啟用的機制 | 18 |
| 回饋迴圈 | feedback loop | 執行、觀察結果、據以修正的循環 | 20 |
| 旗標參數 | flag argument | 用來切換函式行為的布林參數 | 2 |
| 不穩定的測試 | flaky test | 程式沒有改變，結果卻時而通過時而失敗的測試 | 15 |
| 享元 | flyweight | 讓大量相同的小物件共用資料以節省記憶體 | 9 |
| 格式化工具 | formatter | 自動把程式排成統一格式的工具 | 2 |
| 功能核心命令外殼 | functional core, imperative shell | 純的邏輯放在核心，副作用集中在薄薄的外層 | 6 |
| 函數式程式設計 | functional programming | 以純函式和不可變資料為主的程式設計方式 | 6 |
| 函式組合 | function composition | 把幾個函式接起來，前一個的輸出是後一個的輸入 | 6 |
| 假設當那麼 | Given-When-Then | 描述情境、動作、預期結果的三段式格式 | 16 |
| 全域狀態 | global state | 程式裡任何地方都能讀寫的資料 | 3 |
| 神物件 | god object | 知道太多、做太多事的單一類別 | 11 |
| 黃金鎚 | golden hammer | 不管什麼問題都用同一種熟悉的工具解決 | 11 |
| 黃金大師 | golden master | 預先錄下的一份標準輸出，供之後比對 | 17 |
| 衛述句 | guard clause | 在函式開頭先處理特殊情況並提早返回的條件判斷 | 17 |
| 幻覺 | hallucination | AI 產生看似合理但實際上不存在或不正確的內容 | 19 |
| 寫死 | hard-coding | 把會變的值直接寫在程式裡，而不是放在一個容易修改的地方 | 1 |
| 六角架構 | hexagonal architecture | 核心在中間，外界透過港口與轉接器連接的架構 | 12 |
| 高階函式 | higher-order function | 接受函式當參數、或回傳函式的函式 | 6 |
| 高層模組 | high-level module | 接近商業規則、離機器細節較遠的程式 | 5 |
| 海勒姆定律 | Hyrum's Law | 使用者夠多時，系統所有可觀察的行為都會有人依賴 | 14 |
| 不可變 | immutable | 建立之後就不能被修改 | 6 |
| 命令式 | imperative | 一步一步描述怎麼做 | 6 |
| 實作 | implementation | 模組內部實際的做法，外面不該依賴 | 3 |
| 資訊隱藏 | information hiding | 把可能改變的設計決定藏在模組內部，不讓外面依賴 | 3 |
| 繼承 | inheritance | 一個類別以另一個類別為基礎，取得它的資料和方法 | 4 |
| 整合測試 | integration test | 確認幾個部分接在一起能正常運作的測試 | 15 |
| 介面 | interface | 模組對外公開、承諾不隨便改變的部分 | 3 |
| 介面隔離原則 | Interface Segregation Principle | 不強迫使用者依賴他用不到的方法 | 5 |
| 不變量 | invariant | 對一個物件來說永遠必須成立的條件 | 4 |
| 迭代器 | iterator | 不暴露內部結構而依序取得集合中每個元素的方式 | 10 |
| 看板 | Kanban | 把工作流程視覺化並限制進行中數量的做法 | 18 |
| 保持簡單 | KISS | 能用簡單的方法解決，就不要用複雜的 | 11 |
| 得墨忒耳法則 | Law of Demeter | 物件只和自己直接持有的東西互動，不穿過它去拿更遠的東西 | 3 |
| 最小權限 | least privilege | 只給予完成工作所必需的權限 | 21 |
| 遺留程式碼 | legacy code | 沒有測試保護、因而難以安全修改的程式碼 | 17 |
| 靜態檢查工具 | linter | 不執行程式，就能指出可疑寫法的工具 | 2 |
| 里氏替換原則 | Liskov Substitution Principle | 子類別要能在任何使用父類別的地方正常運作 | 5 |
| 低層模組 | low-level module | 接近資料庫、網路、檔案等細節的程式 | 5 |
| 魔術數字 | magic number | 直接寫在程式裡、沒有名字也沒有說明的數值 | 2 |
| 可維護性 | maintainability | 一份程式容不容易被讀懂、修改、擴充 | 1 |
| 中介者 | mediator | 讓一群物件透過一個中間人溝通，而不直接互相認識 | 10 |
| 備忘錄 | memento | 保存物件狀態的快照，以便之後還原 | 10 |
| 方法 | method | 屬於某個物件或類別的函式 | 4 |
| 中介軟體 | middleware | 包在請求處理流程外層、可以疊加的處理步驟 | 9 |
| 模擬物件 | mock | 預先設定期望的呼叫方式並加以驗證的測試替身 | 15 |
| 模組化單體 | modular monolith | 一起部署、但內部分成邊界清楚的模組的程式 | 14 |
| 模組 | module | 可以當成一個單位來看的一塊程式，例如函式、類別、檔案、套件 | 3 |
| 變異體 | mutant | 被工具刻意改壞的一個程式版本 | 21 |
| 變異分數 | mutation score | 被測試發現的變異體所佔的比例 | 21 |
| 變異測試 | mutation testing | 故意對程式做小修改，檢查測試是否能發現 | 21 |
| 空值 | null | 表示「沒有值」的特殊值 | 7 |
| 物件 | object | 把資料和操作這些資料的方法包在一起的單位 | 4 |
| 觀察者 | observer | 事情發生時，自動通知所有登記過的對象 | 10 |
| 洋蔥架構 | onion architecture | 和乾淨架構相近、以層層包覆表示的架構 | 12 |
| 開放封閉原則 | Open-Closed Principle | 對擴充開放，對修改封閉 | 5 |
| 過度設計 | over-engineering | 為了不存在的需求建造不必要的彈性與結構 | 11 |
| 結對程式設計 | pair programming | 兩個人共用一台電腦一起寫程式 | 18 |
| 解析而非驗證 | parse, don't validate | 把檢查的結果保留在型別裡，而不是檢查完就丟掉 | 7 |
| 管線 | pipeline | 修改從提交到上線所經過的一連串自動化步驟 | 18 |
| 計畫模式 | plan mode | 讓 AI 只分析並提出計畫、先不修改程式的工作方式 | 20 |
| 多型 | polymorphism | 不同種類的物件對同一個訊息各自做出適當的回應 | 4 |
| 港口 | port | 核心對外定義的介面，描述它提供或需要的能力 | 12 |
| 過早最佳化 | premature optimization | 還沒量測出瓶頸，就為了效能犧牲清晰 | 11 |
| 準備性重構 | preparatory refactoring | 加功能之前先調整結構，讓功能變得容易加入 | 17 |
| 基本型別偏執 | primitive obsession | 用普通的數字或字串表示有規則的概念 | 2 |
| 最小驚訝原則 | principle of least astonishment | 介面的行為應該符合使用者自然的預期 | 14 |
| 提示 | prompt | 交給 AI 的指示與相關資訊 | 20 |
| 提示注入 | prompt injection | 在 AI 會讀到的內容中藏入指令以操縱其行為的攻擊 | 21 |
| 性質測試 | property-based testing | 描述對所有輸入都該成立的性質，由工具產生大量輸入來找反例 | 21 |
| 協定 | Protocol | Python 裡描述「需要哪些方法」的一種介面寫法 | 5 |
| 原型 | prototype | 以複製現有物件的方式產生新物件 | 8 |
| 代理 | proxy | 以相同介面站在本尊前面，控制對它的存取 | 9 |
| 公開介面 | public API | 一個模組提供給外界使用的部分 | 14 |
| 發布與訂閱 | publish-subscribe | 發布訊息的一方和接收的一方互不認識的溝通方式 | 10 |
| 純函式 | pure function | 結果只取決於輸入，而且沒有副作用的函式 | 6 |
| 隨機對照實驗 | randomized controlled trial | 把對象隨機分成有無介入的兩組來比較效果的研究方法 | 19 |
| 紅綠重構 | red-green-refactor | TDD 的三個步驟：失敗、通過、整理 | 16 |
| 重構 | refactoring | 不改變外在行為而改善程式內部結構的修改 | 17 |
| 參照透明 | referential transparency | 一個運算式可以直接用它的結果取代，而不改變程式的行為 | 6 |
| 迴歸 | regression | 原本正常的功能因為後來的修改而壞掉 | 16 |
| 儲存庫 | repository | 以集合的樣貌存取聚合的介面 | 13 |
| 回顧 | retrospective | 一段工作結束後，檢討哪裡做得好、哪裡要改進的討論 | 22 |
| 重工 | rework | 剛完成不久的工作因為有問題而必須重做 | 21 |
| 三次法則 | rule of three | 同樣的東西出現第三次時才抽成共用的 | 11 |
| 沙盒 | sandbox | 與真實環境隔離、可以安全執行程式的環境 | 21 |
| 接縫 | seam | 不必修改某段程式本身就能改變其行為的地方 | 17 |
| 安全掃描 | security scanning | 自動檢查程式與相依套件中已知弱點的工具 | 21 |
| 語意化版本 | semantic versioning | 用三個數字表達變更是否相容的版本編號方式 | 14 |
| 霰彈式修改 | shotgun surgery | 一個需求變更要到很多地方各改一點 | 2 |
| 縮小 | shrinking | 性質測試找到反例後，自動尋找更簡單的失敗輸入 | 21 |
| 副作用 | side effect | 函式除了回傳值之外，對外界造成的任何改變 | 6 |
| 單一責任原則 | Single Responsibility Principle | 一個模組只該有一個讓它改變的理由 | 5 |
| 單一事實來源 | single source of truth | 一項資訊或規則只存在一個地方，其他地方都向它查詢 | 1 |
| 單例 | singleton | 確保一個類別只有一個實例，並提供全域的取得方式 | 8 |
| 規格驅動開發 | spec-driven development | 先寫規格，再依序產出計畫、任務與實作的流程 | 20 |
| 探索性實驗 | spike | 為了學習而做、之後會丟掉的實驗性程式 | 16 |
| 衝刺 | sprint | Scrum 中固定長度的一個工作循環 | 18 |
| 間諜 | spy | 記錄自己如何被呼叫的測試替身 | 15 |
| 分階段釋出 | staged rollout | 先對一小部分使用者開放，確認無誤後再擴大 | 21 |
| 狀態機 | state machine | 一組狀態，加上狀態之間允許的轉換 | 7 |
| 狀態模式 | state pattern | 讓物件的行為隨著內部狀態而改變 | 10 |
| 靜態分析 | static analysis | 不執行程式而檢查其可能問題的技術 | 21 |
| 靜態型別 | static typing | 在程式執行之前就檢查型別 | 7 |
| 絞殺者無花果 | strangler fig | 在舊系統外圍逐步以新實作取代舊功能的替換策略 | 17 |
| 策略 | strategy | 把一種演算法包成可以互相替換的單位 | 10 |
| 結構型模式 | structural pattern | 處理物件如何組合成更大結構的一類模式 | 9 |
| 樁 | stub | 回傳預先設定答案的測試替身 | 15 |
| 吞掉錯誤 | swallowing errors | 接住錯誤卻不處理也不回報 | 7 |
| 瑞士乳酪模型 | Swiss cheese model | 多層各有漏洞的防護疊在一起，使問題難以全部穿透 | 19 |
| 技術債 | technical debt | 為了現在省時間而選的做法，在之後造成的額外成本 | 1 |
| 告訴不要問 | Tell, Don't Ask | 請物件做事，不要取出它的資料在外面替它做決定 | 4 |
| 範本方法 | template method | 固定流程的骨架，把其中幾個步驟留給不同情況實作 | 10 |
| 測試替身 | test double | 測試中用來取代真實依賴的假物件的總稱 | 15 |
| 測試驅動開發 | Test-Driven Development | 先寫失敗的測試，再寫程式讓它通過，然後重構的開發方式 | 16 |
| 測試清單 | test list | 開始之前先列出的、打算逐一完成的測試情況 | 16 |
| 測試金字塔 | test pyramid | 單元測試最多、端對端測試最少的數量分配建議 | 15 |
| 三層架構 | three-tier architecture | 把程式分成表現、商業邏輯、資料存取三層 | 12 |
| 示範用原型 | throwaway prototype | 為了驗證想法而快速做出、不打算長期維護的版本 | 19 |
| 寬容的讀者 | tolerant reader | 只讀需要的欄位、忽略不認識內容的使用方式 | 14 |
| 三角定位 | triangulation | 用第二、第三個例子逼出更一般的實作 | 16 |
| 主幹開發 | trunk-based development | 所有人頻繁地把小修改合併到主線的做法 | 18 |
| 型別提示 | type hint | 在動態型別語言裡標註型別，供工具檢查 | 7 |
| 通用語言 | ubiquitous language | 開發與業務人員共用、並直接出現在程式中的詞彙 | 13 |
| 單元測試 | unit test | 針對一個函式或類別、不碰外界的測試 | 15 |
| 使用案例 | use case | 使用者想完成的一件事，以及完成它的流程 | 12 |
| 值物件 | value object | 沒有身分、以值比較、不可變的物件 | 13 |
| 版本控制 | version control | 記錄程式每一次修改的系統 | 18 |
| 垂直切片 | vertical slice | 依功能而非技術層次來組織程式 | 12 |
| 氛圍編程 | vibe coding | 不閱讀、不完全理解就接受 AI 產生的程式的開發方式 | 19 |
| 貫通骨架 | walking skeleton | 先做出一條最簡單但從頭到尾貫通的路徑，再逐步加寬 | 20 |
| 瀑布式開發 | waterfall | 把需求、設計、實作、測試依序做完的開發方式 | 18 |
| 在製品 | work in progress | 已經開始但尚未完成的工作 | 18 |
| 錯誤的抽象 | wrong abstraction | 把並非同一概念的東西強行合併而成的共用程式 | 11 |
| 你不會需要它 | YAGNI | 目前不需要的功能或彈性，現在不要做 | 11 |
