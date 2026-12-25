# 附錄 C　名詞對照表

全書各章名詞表的彙整，依第一次出現的章節排列。

| 中文 | 英文 | 一句話解釋 | 章 |
|---|---|---|---|
| 位元 | bit | 只有兩種可能的一份資訊，寫成 0 或 1 | 1 |
| 位元組 | byte | 8 個位元 | 1 |
| 編碼 | encoding | 約定哪一種位元組合代表什麼 | 1 |
| 數位 | digital | 用分開的幾種狀態（通常是兩種）來表示資訊 | 1 |
| 類比 | analog | 用連續變化的量來表示資訊 | 1 |
| 雜訊 | noise | 混進訊號裡、不想要的干擾 | 1 |
| 電晶體 | transistor | 用電來控制通斷的開關 | 1 |
| 抽象 | abstraction | 只管一樣東西做什麼，不管它裡面怎麼做 | 1 |
| 二進位 | binary | 只用 0 和 1、每往左一位是 2 倍的記數方式 | 2 |
| 十進位 | decimal | 用 0 到 9、每往左一位是 10 倍的記數方式 | 2 |
| 十六進位 | hexadecimal（hex） | 用 0 到 9 和 A 到 F、每往左一位是 16 倍的記數方式 | 2 |
| 位值 | place value | 一個數字符號在某個位置所代表的值 | 2 |
| 進位 | carry | 這一位滿了，歸零並讓左邊一位加 1 | 2 |
| 溢位 | overflow | 結果超過位元數能表示的範圍而繞回來 | 2 |
| 字元 | character | 一個字母、數字、標點、漢字或符號 | 3 |
| ASCII | ASCII | 早期的英文字元編號表，共 128 個 | 3 |
| 萬國碼 | Unicode | 全世界文字共用的編號表 | 3 |
| UTF-8 | UTF-8 | 把 Unicode 編號存成 1 到 4 個位元組的方法 | 3 |
| 亂碼 | mojibake | 用錯編碼去讀文字所出現的怪符號 | 3 |
| 像素 | pixel | 圖片上最小的一格，只有一個顏色 | 3 |
| 解析度 | resolution | 圖片橫的和直的各有幾個像素 | 3 |
| RGB | RGB | 用紅、綠、藍三個數字表示顏色的方法 | 3 |
| 取樣 | sampling | 每隔固定間隔量一次，把連續的量變成一串數字 | 3 |
| 取樣率 | sample rate | 每秒取樣幾次 | 3 |
| 位元深度 | bit depth | 每個取樣值用幾個位元記 | 3 |
| 壓縮 | compression | 用比較少的位元表示同樣（或差不多）的資料 | 3 |
| 檔案格式 | file format | 約定檔案裡的位元該怎麼排、怎麼讀 | 3 |
| 邏輯閘 | logic gate | 照固定規則把輸入位元變成輸出位元的電路 | 4 |
| 及閘 | AND gate | 輸入都是 1，輸出才是 1 | 4 |
| 或閘 | OR gate | 輸入有一個是 1，輸出就是 1 | 4 |
| 反閘 | NOT gate | 輸出和輸入相反 | 4 |
| 互斥或閘 | XOR gate | 兩個輸入不一樣，輸出才是 1 | 4 |
| 反及閘 | NAND gate | AND 的結果再反過來 | 4 |
| 真值表 | truth table | 列出所有輸入組合和對應輸出的表 | 4 |
| 串聯 | series | 零件一個接一個，電流只有一條路 | 4 |
| 並聯 | parallel | 零件並排，電流有好幾條路 | 4 |
| 布林代數 | Boolean algebra | 用 AND、OR、NOT 運算 0 和 1 的規則 | 4 |
| 和 | sum | 加法在這一位寫下的結果 | 5 |
| 半加器 | half adder | 把兩個位元相加的電路 | 5 |
| 全加器 | full adder | 把兩個位元和一個進位相加的電路 | 5 |
| 漣波進位加法器 | ripple-carry adder | 把全加器串起來、進位一位一位傳的加法器 | 5 |
| 算術邏輯單元 | ALU | 處理器裡負責加減和邏輯運算的部分 | 5 |
| 進位旗標 | carry flag | 記錄「最左邊有進位跑出來」的一個位元 | 5 |
| 移位 | shift | 把所有位元一起往左或往右移 | 5 |
| 組合邏輯 | combinational logic | 輸出只由現在的輸入決定的電路 | 6 |
| 回授 | feedback | 把輸出接回去當輸入 | 6 |
| 鎖存器 | latch | 用回授記住一個位元的基本電路 | 6 |
| 時脈 | clock | 規律地在 0 和 1 之間跳動、讓全電路同步的訊號 | 6 |
| 上升邊緣 | rising edge | 時脈從 0 變成 1 的那一瞬間 | 6 |
| 正反器 | flip-flop | 只在時脈邊緣更新的一位元記憶零件 | 6 |
| 暫存器 | register | 一排共用時脈的正反器，記住一個數 | 6 |
| 計數器 | counter | 每一拍把自己加 1 的電路 | 6 |
| 時脈頻率 | clock frequency | 時脈每秒跳動的次數 | 6 |
| 赫茲 | hertz（Hz） | 每秒幾次的單位 | 6 |
| 處理器 | processor／CPU | 照指令一步一步執行的核心零件 | 7 |
| 記憶體 | memory | 一格一格、有編號、存位元的地方 | 7 |
| 位址 | address | 記憶體每一格的編號 | 7 |
| 指令 | instruction | 處理器能做的一件最小的事 | 7 |
| 程式計數器 | program counter（PC） | 記著下一道指令在哪一格的暫存器 | 7 |
| 指令暫存器 | instruction register（IR） | 放著正在執行的指令的暫存器 | 7 |
| 累加器 | accumulator（A） | 放著正在計算的數的暫存器 | 7 |
| 取指、解碼、執行 | fetch, decode, execute | 處理器不斷重複的三個步驟 | 7 |
| 控制器 | control unit | 根據指令決定各零件怎麼動作的電路 | 7 |
| 內儲程式 | stored program | 把程式和資料一樣存在記憶體裡的設計 | 7 |
| 迴圈 | loop | 靠跳躍讓一段指令重複執行 | 7 |
| 機器語言 | machine language | 處理器直接執行的、用位元寫成的指令 | 8 |
| 運算碼 | opcode | 指令裡表示「做什麼」的那幾個位元 | 8 |
| 運算元 | operand | 指令裡表示「對誰做」的那幾個位元 | 8 |
| 組合語言 | assembly language | 用好記的名字來寫機器指令的寫法 | 8 |
| 組譯器 | assembler | 把組合語言翻成機器語言的程式 | 8 |
| 反組譯 | disassemble | 把機器語言翻回組合語言 | 8 |
| 條件跳躍 | conditional jump | 條件成立才跳的跳躍指令 | 8 |
| 無窮迴圈 | infinite loop | 永遠跳不出去的迴圈 | 8 |
| 指令集 | instruction set | 一種處理器看得懂的所有指令 | 8 |
| 主記憶體 | main memory／RAM | 放正在使用的程式和資料、斷電就清空的記憶體 | 9 |
| 隨機存取 | random access | 任何一格都能直接讀寫，不用從頭找 | 9 |
| 儲存裝置 | storage | 斷電後還能保存資料的裝置 | 9 |
| 固態硬碟 | SSD | 用快閃記憶體做的儲存裝置，沒有會動的零件 | 9 |
| 傳統硬碟 | HDD | 用旋轉的磁碟片記資料的儲存裝置 | 9 |
| 快閃記憶體 | flash memory | 把電荷關在絕緣的小空間裡來記位元 | 9 |
| 快取 | cache | 把常用的資料留在比較快的地方 | 9 |
| 命中 | hit | 要的東西剛好在快取裡 | 9 |
| 未命中 | miss | 要的東西不在快取裡，得去慢的地方拿 | 9 |
| 揮發性 | volatile | 斷電就會失去內容的特性 | 9 |
| 輸入／輸出 | input／output（I/O） | 資料進入電腦和離開電腦 | 10 |
| 裝置控制器 | device controller | 專門管理一個裝置的小電路 | 10 |
| 匯流排 | bus | 連接電腦各零件的共用線路 | 10 |
| 輪詢 | polling | 處理器定期去問裝置有沒有事 | 10 |
| 中斷 | interrupt | 裝置主動通知處理器有事要處理 | 10 |
| 中斷處理程式 | interrupt handler | 中斷發生時處理器跳去執行的那段程式 | 10 |
| 更新率 | refresh rate | 螢幕每秒重畫幾次 | 10 |
| 圖形處理器 | GPU | 專門計算畫面的晶片 | 10 |
| 驅動程式 | driver | 讓作業系統能和某個裝置溝通的程式 | 10 |
| 作業系統 | operating system（OS） | 管理硬體並讓其他程式得以執行的程式 | 11 |
| 行程 | process | 一個正在執行中的程式 | 11 |
| 排程 | scheduling | 決定下一個讓哪個行程使用處理器 | 11 |
| 時間片 | time slice | 行程每次輪到時可以用的那一小段時間 | 11 |
| 情境切換 | context switch | 存下一個行程的狀態、換另一個行程上來 | 11 |
| 檔案系統 | file system | 用名字和資料夾管理儲存裝置上資料的方法 | 11 |
| 檔案 | file | 儲存裝置上一批有名字的資料 | 11 |
| 資料夾 | folder／directory | 裝檔案和其他資料夾的容器 | 11 |
| 路徑 | path | 從最上層一路寫到某個檔案的位置 | 11 |
| 系統呼叫 | system call | 程式向作業系統提出的服務要求 | 11 |
| 核心 | kernel | 作業系統最核心、擁有完整權限的部分 | 11 |
| 權限 | permission | 允許某個程式或使用者做某件事的許可 | 11 |
| 高階語言 | high-level language | 接近人的想法、離硬體較遠的程式語言 | 12 |
| 低階語言 | low-level language | 接近硬體的語言，例如組合語言和機器語言 | 12 |
| 原始碼 | source code | 人用程式語言寫下的程式文字 | 12 |
| 變數 | variable | 替一個會變的資料取的名字 | 12 |
| 編譯器 | compiler | 把原始碼事先翻成機器語言的程式 | 12 |
| 直譯器 | interpreter | 執行時邊讀原始碼邊做的程式 | 12 |
| 最佳化 | optimization | 讓翻出來的程式更快或更小的改寫 | 12 |
| 函式庫 | library | 寫好、可以重複使用的一組程式功能 | 12 |
| 自舉 | bootstrapping | 用簡單的工具做出更好的同類工具 | 12 |
| 積體電路／晶片 | integrated circuit／chip | 把大量電晶體和線路做在一小片矽上 | 13 |
| 摩爾定律 | Moore's law | 晶片上的電晶體數目大約每兩年翻一倍的觀察 | 13 |
| 多核心 | multi-core | 一顆晶片上有好幾個核心 | 13 |
| 平行處理 | parallel processing | 把工作拆開，由多個核心同時做 | 13 |
| 阿姆達爾定律 | Amdahl's law | 加速的上限由不能平行的部分決定 | 13 |
| 奈米 | nanometer（nm） | 十億分之一公尺 | 13 |
| 演算法 | algorithm | 解決一個問題的一套明確步驟 | 13 |

## 常見縮寫

| 縮寫 | 全名 | 中文 |
|---|---|---|
| bit | binary digit | 位元 |
| CPU | central processing unit | 中央處理器 |
| GPU | graphics processing unit | 圖形處理器 |
| RAM | random-access memory | 隨機存取記憶體（主記憶體） |
| SSD | solid-state drive | 固態硬碟 |
| HDD | hard disk drive | 傳統硬碟 |
| OS | operating system | 作業系統 |
| I/O | input/output | 輸入／輸出 |
| ALU | arithmetic logic unit | 算術邏輯單元 |
| PC | program counter | 程式計數器（在這本書裡不是「個人電腦」） |
| IR | instruction register | 指令暫存器 |
| ASCII | American Standard Code for Information Interchange | 美國資訊交換標準碼 |
| RGB | red, green, blue | 紅、綠、藍 |
| hex | hexadecimal | 十六進位 |
