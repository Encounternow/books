# 附錄 B　Arduino 最快上手與程式範本

## 二十分鐘讓燈閃起來

如果你從來沒有寫過 Arduino 程式，照下面做一次，再回去讀第 2 章。

1. **安裝軟體。** 到 Arduino 官方網站（arduino.cc）的 Software 頁面，下載 Arduino IDE 並安裝。國小的同學請大人協助下載和安裝。
2. **接上板子。** 用 USB 線把 Arduino UNO 接到電腦。板子上會有一顆燈亮起來。
3. **選板子和連接埠。** 打開 Arduino IDE，在上方的選單選板子「Arduino Uno」和它的連接埠（Windows 上叫 COM3、COM4 之類；Mac 上名字裡有 usbmodem 或 usbserial）。如果找不到連接埠，而你的是相容板，可能要安裝 CH340 驅動程式。
4. **貼上程式。** 把編輯區裡的東西全部刪掉，貼上：

```cpp
void setup() {
  pinMode(LED_BUILTIN, OUTPUT);     // 板子上的燈設成輸出
}

void loop() {
  digitalWrite(LED_BUILTIN, HIGH);  // 亮
  delay(500);                       // 等 0.5 秒
  digitalWrite(LED_BUILTIN, LOW);   // 滅
  delay(500);
}
```

5. **上傳。** 按左上角向右的箭頭。等下方出現「上傳完畢」。板子上標著 L 的燈會一秒閃一次。
6. **改一改。** 把兩個 500 改成 100，再上傳。燈閃得變快，你就完成了第一次「改程式 → 上傳 → 看結果」。

## 程式的骨架

每一個 Arduino 程式都有這兩塊：

| 區塊 | 什麼時候執行 | 放什麼 |
|---|---|---|
| `setup()` | 上電或重開機時執行**一次** | 設定腳位、啟動序列埠、校正 |
| `loop()` | `setup()` 結束後**一直重複** | 讀感測器、判斷、動作 |

`loop()` 就是第 1 章那個「感測—判斷—動作」的圈。

## 看得到程式在想什麼：序列埠

```cpp
void setup() {
  Serial.begin(9600);               // 啟動序列埠，速率 9600
}

void loop() {
  int value = analogRead(A0);
  Serial.println(value);            // 印一個數字然後換行
  delay(200);
}
```

- **序列埠監控視窗**（工具選單，或右上角的放大鏡）：看文字。右下角的速率要選和 `Serial.begin` 一樣的數字，不然會出現亂碼。
- **序列繪圖家**（工具選單裡的 Serial Plotter）：把數字畫成會動的曲線。一行印好幾個數字、用空白隔開，就會畫出好幾條線。

`Serial.print()` 印完不換行，`Serial.println()` 印完換行。

## 本書用到的語法

| 寫法 | 意思 | 例子 |
|---|---|---|
| `int x = 5;` | 整數變數 | 腳位號碼、PWM 值 |
| `float d = 2.5;` | 有小數的數 | 距離、增益 |
| `long n = 0;` | 可以很大的整數 | 脈波數 |
| `unsigned long t;` | 不會是負的大整數 | `millis()` 的時間 |
| `bool ok = true;` | 是或否 | 有沒有看到線 |
| `const int PIN = 5;` | 不會變的數 | 腳位、設定值 |
| `if (a > b) { … } else { … }` | 如果…不然… | |
| `for (int i = 0; i < 4; i++) { … }` | 重複做 4 次 | |
| `while (條件) { … }` | 條件成立就一直做 | |
| `a == b`、`a != b` | 等於、不等於 | 注意是兩個等號 |
| `a && b`、`a \|\| b`、`!a` | 而且、或者、不是 | |
| `x = 條件 ? 甲 : 乙;` | 條件成立用甲，不然用乙 | `dir = (l > r) ? -1 : 1;` |
| `enum State { A, B };` | 替幾個選項取名字 | 狀態機 |
| `switch (s) { case A: … break; }` | 依 s 的值跳到對應的段落 | 狀態機 |
| `// 文字` | 註解，給人看的 | |

## 本書用到的 Arduino 函式

| 函式 | 做什麼 | 回傳 |
|---|---|---|
| `pinMode(腳, OUTPUT)` | 把腳設成輸出 | |
| `pinMode(腳, INPUT_PULLUP)` | 設成輸入，並啟用內建的上拉電阻（沒按是 HIGH，按下接地是 LOW） | |
| `digitalWrite(腳, HIGH)` | 輸出高或低 | |
| `digitalRead(腳)` | 讀高或低 | `HIGH` 或 `LOW` |
| `analogWrite(腳, 0 到 255)` | 輸出 PWM（只有 D3、D5、D6、D9、D10、D11） | |
| `analogRead(A0)` | 讀類比電壓 | 0 到 1023 |
| `delay(毫秒)` | 停住不動 | |
| `delayMicroseconds(微秒)` | 停很短的時間 | |
| `millis()` | 開機到現在幾毫秒 | `unsigned long` |
| `micros()` | 開機到現在幾微秒 | `unsigned long` |
| `pulseIn(腳, HIGH, 上限)` | 量那支腳「高」了幾微秒 | 微秒；逾時回傳 0 |
| `constrain(x, 最小, 最大)` | 把 x 限制在範圍內 | |
| `map(x, a, b, c, d)` | 把 a 到 b 的 x 按比例換到 c 到 d | |
| `min(a, b)`、`max(a, b)` | 較小的、較大的 | |
| `random(n)` | 0 到 n−1 的亂數 | |
| `attachInterrupt(…)` | 指定腳位變化時要執行的函式 | |
| `Serial.begin(速率)` | 啟動序列埠 | |
| `Serial.print(x)`、`Serial.println(x)` | 印出來 | |

## 全車程式範本

這份範本把全書共用的函式放在一起。開新的專題時從這裡複製，再把 `loop()` 換成你要的行為。上傳後它會跑一個最簡單的行為：前面 25 公分內有東西就停，沒有就慢慢前進。

```cpp
// ===== 腳位（附錄 A 的腳位總表）=====
const int ENC_L = 2, ENC_R = 3;
const int ENA = 5, ENB = 6;
const int IN1 = 7, IN2 = 8, IN3 = 9, IN4 = 10;
const int TRIG = 11, ECHO = 12;
const int SENSOR_L = A0, SENSOR_R = A1, BUTTON = A2;

// ===== 你的車的數字 =====
const float WHEEL_CM = 6.5;          // 輪子直徑
const float TRACK_CM = 13.0;         // 輪距
const int   TICKS_PER_REV = 20;      // 編碼盤一圈幾格
const float CM_PER_TICK = 3.1416 * WHEEL_CM / TICKS_PER_REV;
const int   MIN_PWM = 90;            // 放在地上最小會動的 PWM

// ===== 馬達（第 2 章）=====
void motor(int enPin, int in1, int in2, int speed) {
  if (speed >= 0) { digitalWrite(in1, HIGH); digitalWrite(in2, LOW); }
  else { digitalWrite(in1, LOW); digitalWrite(in2, HIGH); speed = -speed; }
  analogWrite(enPin, constrain(speed, 0, 255));
}

void drive(int left, int right) {
  motor(ENA, IN1, IN2, left);
  motor(ENB, IN3, IN4, right);
}

// ===== 超音波（第 4 章）=====
float readCm() {
  digitalWrite(TRIG, LOW);  delayMicroseconds(2);
  digitalWrite(TRIG, HIGH); delayMicroseconds(10);
  digitalWrite(TRIG, LOW);
  unsigned long us = pulseIn(ECHO, HIGH, 30000);
  if (us == 0) return 999;
  return us * 0.0343 / 2;
}

float readCmMedian() {
  float a = readCm(); delay(10);
  float b = readCm(); delay(10);
  float c = readCm();
  if ((a >= b && a <= c) || (a <= b && a >= c)) return a;
  if ((b >= a && b <= c) || (b <= a && b >= c)) return b;
  return c;
}

// ===== 循線感測器（第 5、7 章）=====
int minL = 1023, maxL = 0, minR = 1023, maxR = 0;

void calibrate(unsigned long ms) {
  unsigned long start = millis();
  while (millis() - start < ms) {
    int l = analogRead(SENSOR_L), r = analogRead(SENSOR_R);
    minL = min(minL, l); maxL = max(maxL, l);
    minR = min(minR, r); maxR = max(maxR, r);
  }
}

int scaled(int raw, int lo, int hi) {         // 換算成 0（白）到 1000（黑）
  return constrain((int)map(raw, lo, hi, 0, 1000), 0, 1000);
}

// ===== 編碼器（第 10 章）=====
volatile long ticksL = 0, ticksR = 0;
volatile unsigned long lastL = 0, lastR = 0;

void onLeft()  { unsigned long t = micros(); if (t - lastL > 2000) { ticksL++; lastL = t; } }
void onRight() { unsigned long t = micros(); if (t - lastR > 2000) { ticksR++; lastR = t; } }
long getL() { noInterrupts(); long v = ticksL; interrupts(); return v; }
long getR() { noInterrupts(); long v = ticksR; interrupts(); return v; }
void resetTicks() { noInterrupts(); ticksL = 0; ticksR = 0; interrupts(); }

// ===== PID（第 8 章）=====
float kp = 6, ki = 0, kd = 0;
float integral = 0, lastError = 0;
unsigned long lastTime = 0;

float pid(float error) {
  unsigned long now = millis();
  float dt = (now - lastTime) / 1000.0;
  lastTime = now;
  if (dt <= 0 || dt > 0.5) dt = 0.05;
  integral = constrain(integral + error * dt, -40.0, 40.0);
  float derivative = (error - lastError) / dt;
  lastError = error;
  return kp * error + ki * integral + kd * derivative;
}

int toPwm(float u) {                          // 處理死區和上限（第 7 章）
  if (u > -5 && u < 5) return 0;
  if (u > 0) return constrain((int)(MIN_PWM + u), 0, 255);
  return constrain((int)(-MIN_PWM + u), -255, 0);
}

// ===== 狀態機的小工具（第 9 章）=====
unsigned long enteredAt = 0;
bool lastButton = HIGH;

bool elapsed(unsigned long ms) { return millis() - enteredAt >= ms; }

bool buttonPressed() {
  bool now = digitalRead(BUTTON);
  bool pressed = (lastButton == HIGH && now == LOW);
  lastButton = now;
  if (pressed) delay(20);
  return pressed;
}

// ===== 主程式 =====
void setup() {
  pinMode(ENA, OUTPUT); pinMode(IN1, OUTPUT); pinMode(IN2, OUTPUT);
  pinMode(ENB, OUTPUT); pinMode(IN3, OUTPUT); pinMode(IN4, OUTPUT);
  pinMode(TRIG, OUTPUT); pinMode(ECHO, INPUT);
  pinMode(BUTTON, INPUT_PULLUP);
  pinMode(ENC_L, INPUT_PULLUP); pinMode(ENC_R, INPUT_PULLUP);
  pinMode(LED_BUILTIN, OUTPUT);
  attachInterrupt(digitalPinToInterrupt(ENC_L), onLeft, RISING);
  attachInterrupt(digitalPinToInterrupt(ENC_R), onRight, RISING);
  Serial.begin(115200);
  drive(0, 0);
  delay(2000);                                // 開機先停 2 秒
}

void loop() {
  float d = readCmMedian();                   // 感測
  int speed = (d < 25) ? 0 : 120;             // 判斷
  drive(speed, speed);                        // 動作
}
```

## 上傳不了的時候

| 訊息或現象 | 可能的原因 | 試試看 |
|---|---|---|
| 找不到連接埠 | 沒選、線只能充電不能傳資料、缺驅動程式 | 換一條 USB 線；相容板安裝 CH340 驅動程式 |
| 上傳到一半失敗 | 連接埠選錯；D0 或 D1 接了東西 | 重選連接埠；拔掉 D0、D1 上的線 |
| 編譯錯誤：少了分號 | 某一行結尾沒有 `;` | 看錯誤訊息指的那一行和它的上一行 |
| 編譯錯誤：某個名字沒有宣告 | 打錯字、大小寫不對、函式放在用到它的地方之後而且用了自訂的型別 | 檢查拼字；把函式移到前面 |
| 上傳成功但沒反應 | 程式本身的邏輯，或電源、接線 | 先上傳閃燈程式確認板子正常，再看第 12 章 |
| 序列埠出現亂碼 | 監控視窗的速率和程式不一樣 | 兩邊選同一個數字 |
