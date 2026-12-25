# 附錄 D　名詞對照表

全書各章名詞表的彙整，依第一次出現的章節排列。同一個詞在後面的章節再出現時不重複列。

| 中文 | 英文 | 一句話解釋 | 章 |
|---|---|---|---|
| 機器人 | robot | 會自己感測、判斷、動作的機器 | 1 |
| 感測器 | sensor | 把外面的事變成數字的零件 | 1 |
| 控制器 | controller | 做判斷、決定下一步的地方 | 1 |
| 致動器 | actuator | 把電變成動作的零件，例如馬達 | 1 |
| 開迴路 | open loop | 做了就算，不回頭看結果 | 1 |
| 閉迴路 | closed loop | 邊做邊量，根據結果修正 | 1 |
| 回授 | feedback | 把結果量回來送去比較的那條路 | 1 |
| 目標值 | setpoint | 我想要的數值 | 1 |
| 誤差 | error | 目標值和測量值的差 | 1 |
| 干擾 | disturbance | 事先不知道、卻會影響結果的東西 | 1 |
| 直流馬達 | DC motor | 通直流電就會轉，電流反向就反轉的馬達 | 2 |
| 馬達驅動板 | motor driver | 聽小訊號、用大電流推馬達的電路板 | 2 |
| H 橋 | H-bridge | 用四個開關改變馬達電流方向的電路 | 2 |
| 脈波寬度調變 | PWM | 用很快的開關比例來調整平均力道 | 2 |
| 佔空比 | duty cycle | 一個週期裡「開」的時間佔的百分比 | 2 |
| 致能腳 | enable pin | 決定這顆馬達要不要出力的腳（ENA、ENB） | 2 |
| 共地 | common ground | 把所有電路的 GND 接在一起 | 2 |
| 短路 | short circuit | 電源的正負極沒經過負載就直接相連 | 2 |
| 差速驅動 | differential drive | 靠左右輪速度不同來轉彎的方式 | 3 |
| 萬向輪 | caster | 可以自由轉向、只負責支撐的小輪子 | 3 |
| 輪距 | wheel track | 左右兩個輪子中心之間的距離 | 3 |
| 轉彎半徑 | turning radius | 轉彎的圓心到車子正中間的距離 | 3 |
| 原地旋轉 | spin in place | 兩輪一進一退，車子中心不動地轉 | 3 |
| 修正值 | trim | 用來補償兩邊馬達不一樣快的固定數字 | 3 |
| 超音波 | ultrasound | 頻率高到人耳聽不見的聲音 | 4 |
| 觸發 | trigger | 叫模組開始發射的訊號 | 4 |
| 回音 | echo | 碰到東西反射回來的聲音 | 4 |
| 雜訊 | noise | 讀數在正確值附近的小抖動 | 4 |
| 離群值 | outlier | 突然出現、和其他讀數差很遠的值 | 4 |
| 濾波 | filtering | 把亂跳的讀數處理成比較穩的值 | 4 |
| 平均 | mean | 全部加起來除以個數 | 4 |
| 中位數 | median | 從小排到大，正中間的那一個 | 4 |
| 移動平均 | moving average | 一直取「最近幾次」的平均 | 4 |
| 紅外線 | infrared (IR) | 波長比紅光長、人眼看不見的光 | 5 |
| 光電晶體 | phototransistor | 收到的光越多、導通越多的零件 | 5 |
| 反射式感測器 | reflective sensor | 自己發光、量反射回來多少的感測器 | 5 |
| 類比輸出 | analog output (AO) | 會連續變化的電壓訊號 | 5 |
| 數位輸出 | digital output (DO) | 只有高、低兩種的訊號 | 5 |
| 門檻 | threshold | 把連續的數字分成兩類的分界值 | 5 |
| 校正 | calibration | 在實際環境裡量出感測器的基準值 | 5 |
| 環境光 | ambient light | 周圍本來就有的光，會干擾感測器 | 5 |
| 無人搬運車 | AGV | 沿著地上的線或標記自己走的搬運車 | 5 |
| 開關式控制 | on-off control／bang-bang control | 輸出只有全開和全關兩種的控制方式 | 6 |
| 恆溫器 | thermostat | 用開和關把溫度維持在設定值附近的裝置 | 6 |
| 振盪 | oscillation | 在目標值兩邊不停來回 | 6 |
| 抖動 | chattering | 開關在很短的時間內反覆切換 | 6 |
| 遲滯 | hysteresis | 開和關用不同的門檻，讓系統記得之前的狀態 | 6 |
| 死區／不感帶 | dead band | 緩衝帶，在這個範圍內不做反應 | 6 |
| 繼電器 | relay | 用小電流控制大電流通斷的開關零件 | 6 |
| 比例控制 | proportional control（P） | 輸出和誤差成正比的控制方式 | 7 |
| 比例增益 | proportional gain（Kp） | 誤差每差 1，輸出要變多少 | 7 |
| 方塊圖 | block diagram | 用方塊和箭頭畫出控制系統的圖 | 7 |
| 延遲 | delay | 從發生到知道、從下令到做到之間的時間差 | 7 |
| 過衝 | overshoot | 衝過目標值的量 | 7 |
| 穩定時間 | settling time | 從開始到穩在目標附近所花的時間 | 7 |
| 穩態誤差 | steady-state error | 穩定之後還留著的誤差 | 7 |
| 不穩定 | unstable | 振盪越來越大，停不下來 | 7 |
| 飽和 | saturation | 輸出已經到上限，再大也給不出來 | 7 |
| 死區 | dead band | 輸入有變化但輸出沒反應的範圍 | 7 |
| PID 控制器 | PID controller | 把比例、積分、微分三項加起來的控制器 | 8 |
| 積分項 | integral term（I） | 誤差隨時間累積的量，乘上 Ki | 8 |
| 微分項 | derivative term（D） | 誤差變化的速度，乘上 Kd | 8 |
| 積分增益 | integral gain（Ki） | 累積的誤差要換成多少輸出 | 8 |
| 微分增益 | derivative gain（Kd） | 誤差變化的速度要換成多少輸出 | 8 |
| 積分飽和 | integral windup | 累積的量長得太大，造成之後的暴衝 | 8 |
| 阻尼 | damping | 對運動產生阻力、讓晃動停下來的作用 | 8 |
| 調參 | tuning | 用實驗找出合適的增益 | 8 |
| 取樣時間 | sample time（dt） | 兩次計算之間隔的時間 | 8 |
| 狀態 | state | 機器現在正在做什麼 | 9 |
| 事件 | event | 發生了一件可能要反應的事 | 9 |
| 轉移 | transition | 從一個狀態換到另一個狀態 | 9 |
| 動作 | action | 在某個狀態裡要做的事 | 9 |
| 有限狀態機 | finite state machine（FSM） | 用有限個狀態和轉移來描述行為的方法 | 9 |
| 狀態圖 | state diagram | 用圓圈和箭頭畫出狀態和轉移的圖 | 9 |
| 狀態表 | state table | 把每個狀態對每個事件的反應列成表格 | 9 |
| 列舉 | enum | 替一組選項取名字的程式語法 | 9 |
| 非阻塞 | non-blocking | 等待的時候不把程式卡住的寫法 | 9 |
| 彈跳 | bounce | 按鈕按下的瞬間接點快速通斷好幾次的現象 | 9 |
| 編碼器 | encoder | 把轉動變成可以數的脈波的感測器 | 10 |
| 脈波 | pulse | 訊號由低變高再變低的一次跳動 | 10 |
| 解析度 | resolution | 感測器能分辨的最小變化 | 10 |
| 中斷 | interrupt | 腳位一有變化就立刻暫停主程式去處理的機制 | 10 |
| 航位推算 | dead reckoning | 只靠自己的速度、方向和時間推算位置 | 10 |
| 里程計 | odometry | 用輪子轉動的量推算車子的位置和方向 | 10 |
| 打滑 | slip | 輪子轉了但車子沒有跟著走 | 10 |
| 陀螺儀 | gyroscope | 量轉動快慢（角速度）的感測器 | 10 |
| 角速度 | angular velocity | 每秒轉幾度 | 10 |
| 漂移 | drift | 誤差隨時間慢慢累積變大 | 10 |
| 感測器融合 | sensor fusion | 把多種感測器的資料合起來得到更可靠的結果 | 10 |
| 伺服馬達 | servo motor | 給它角度就會轉到並撐住的馬達 | 11 |
| 電位器 | potentiometer | 電阻隨轉動角度改變的零件 | 11 |
| 減速齒輪 | reduction gear | 把快而無力的轉動變成慢而有力的齒輪組 | 11 |
| 力矩 | torque | 轉動的力氣，等於力乘以力臂 | 11 |
| 力臂 | lever arm | 從轉軸到施力點的距離 | 11 |
| 關節 | joint | 手臂上可以轉動的地方 | 11 |
| 順向運動學 | forward kinematics | 從關節角度算出手的位置 | 11 |
| 逆向運動學 | inverse kinematics | 從想要的位置反推關節角度 | 11 |
| 工作空間 | workspace | 手臂搆得到的範圍 | 11 |
| 教導再現 | teach and playback | 先把姿勢試出來記下，再照順序重播 | 11 |
| 整合 | integration | 把分開的零件和程式組成一個系統 | 12 |
| 除錯 | debugging | 找出並修好問題的過程 | 12 |
| 電壓驟降 | brownout | 電壓暫時掉到不夠用，造成重開機或異常 | 12 |
| 漸進式整合 | incremental integration | 一次只加一樣、加一樣測一次的組裝方法 | 12 |
| 二分法 | bisection | 每次把可能的範圍切成兩半來找問題 | 12 |
| 控制變因 | controlled variable | 一次只改變一個因素，其他保持不變 | 12 |
| 迴圈頻率 | loop rate | 主迴圈每秒執行幾次 | 12 |
| 鮑率 | baud rate | 序列埠每秒傳送的速率 | 12 |
| 自我檢查 | self-test | 開機時依序測試每個零件的程式 | 12 |
| 專題 | project | 從目標到驗收，完整做出一樣東西的過程 | 13 |
| 驗收標準 | acceptance criteria | 事先寫好、用來判斷「做到了沒」的條件 | 13 |
| 成功率 | success rate | 測試的總次數裡成功了幾次 | 13 |
| 對照 | control／baseline | 用來和改動後的結果比較的原始結果 | 13 |
| 重複性 | repeatability | 同樣的動作每次做出來有多一致 | 13 |
| 變化率限制 | slew-rate limit | 限制輸出一次最多能改變多少 | 13 |
| 姿勢 | pose | 手臂所有關節角度的一組設定 | 13 |
| 假警報 | false alarm | 感測器回報了其實沒有發生的事 | 13 |

## 常見縮寫

| 縮寫 | 全名 | 中文 |
|---|---|---|
| PWM | pulse-width modulation | 脈波寬度調變 |
| PID | proportional–integral–derivative | 比例、積分、微分 |
| FSM | finite state machine | 有限狀態機 |
| AGV | automated guided vehicle | 無人搬運車 |
| IR | infrared | 紅外線 |
| DC | direct current | 直流 |
| GND | ground | 地（電路的共同參考點） |
| VCC | — | 模組的電源正極 |
| I2C | inter-integrated circuit | 用兩條線（SDA、SCL）連接晶片的通訊方式 |
| mA | milliampere | 毫安培（千分之一安培） |
