#!/usr/bin/env python3
"""《AI 實作》的圖。用法：python3 ai-build/figs/part1.py [--apply]"""
import sys, pathlib, math
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / 'tools'))
from figlib import *

SOFT, SKY, PINK, MINT, LILAC, GREYF = '#fff8c5', '#ddf4ff', '#ffd8d3', '#dafbe1', '#ecdcff', '#f6f8fa'
B = 'ai-build'
MONO = 'font-family="ui-monospace,Menlo,monospace"'

ch = Chapter(B, '02-結構化輸出與工具使用')
D = Dia(540, 250, 13)
xs = [80, 270, 460]
for x, t, c in zip(xs, ('使用者', '模型', '你的程式'), (SOFT, SKY, MINT)):
    D.box(x - 60, 8, 120, 34, t, fill=c, bold=True).line([(x, 42), (x, 240)], '#d0d7de', 2.5)
for y, a, b_, t, c in ((70, 0, 1, '問題', INK), (110, 1, 2, 'tool_use(get_weather, 台北)', BLUE), (150, 2, 2, '真的去查', GREEN), (180, 2, 1, 'tool_result("多雲 27°C")', BLUE), (220, 1, 0, '「台北現在多雲 27 度」', INK)):
    if a == b_:
        D.box(xs[a] - 46, y - 14, 92, 26, t, fill=MINT, fs=12, r=13)
    else:
        x1, x2 = xs[a], xs[b_]
        D.line([(x1 + (6 if x2 > x1 else -6), y), (x2 - (6 if x2 > x1 else -6), y)], c, 2.2, arrow='end').text((x1 + x2) / 2, y - 7, t, c, 12)
ch.rep(4, D.save('02-tooluse', '工具使用的來回：使用者把問題交給模型；模型回一個 tool_use，說要用 get_weather 查台北；你的程式真的去查；把結果用 tool_result 回給模型，內容是多雲 27 度；模型再用自己的話回答使用者「台北現在多雲 27 度」。模型從頭到尾沒有碰到你的電腦'))
ch.save()

ch = Chapter(B, '04-MCP入門')
D = Dia(540, 250, 13)
D.box(20, 10, 500, 120, r=12, fill=SOFT).text(270, 34, 'Host（AI 應用程式，例如 Claude Code / Desktop）', bold=True)
D.box(110, 60, 120, 44, 'Client 1', fill=SKY, bold=True).box(310, 60, 120, 44, 'Client 2', fill=SKY, bold=True).text(270, 122, '每個 server 配一個 client', GREY, 11)
D.arrow(170, 106, 170, 176, INK, 2.2, 'stdio', dx=24, dy=4).arrow(370, 106, 370, 176, INK, 2.2, 'HTTP', dx=24, dy=4)
D.box(100, 178, 140, 54, 'Server A\n（檔案系統）', fill=MINT).box(300, 178, 140, 54, 'Server B\n（資料庫）', fill=MINT)
ch.rep(1, D.save('04-roles', 'MCP 的三個角色：最外面是 Host，也就是 AI 應用程式，例如 Claude Code 或 Claude Desktop；Host 裡面為每個 server 各開一個 client；Client 1 用 stdio 連到管檔案系統的 Server A，Client 2 用 HTTP 連到管資料庫的 Server B'))
ch.save()

ch = Chapter(B, '05-代理與工作流程')
D = Dia(540, 260, 13)
D.box(120, 10, 260, 40, '把「目前為止的對話」送給模型', fill=SKY, bold=True).arrow(250, 52, 250, 76, INK, 2.2).box(140, 78, 220, 40, '模型回應，stop_reason 是？', fill=SOFT)
D.line([(200, 118), (130, 160)], INK, 2, arrow='end').line([(300, 118), (360, 160)], INK, 2, arrow='end').text(140, 136, '"end_turn"', GREEN, 12).text(372, 136, '"tool_use"', BLUE, 12)
D.box(50, 162, 150, 40, '回傳最後答案', fill=MINT, bold=True).box(290, 162, 150, 40, '執行它要的工具', fill=LILAC).arrow(365, 204, 365, 222, INK, 2).box(290, 224, 150, 30, '把結果接回對話', fill=LILAC)
D.line([(442, 239), (500, 239), (500, 30), (384, 30)], RED, 2.2, arrow='end').text(510, 136, '再', RED, 12).text(510, 152, '一', RED, 12).text(510, 168, '圈', RED, 12)
ch.rep(1, D.save('05-loop', '代理的迴圈：把目前為止的對話送給模型；看模型回應的 stop_reason。如果是 end_turn，就回傳最後答案，結束。如果是 tool_use，就執行它要的工具，把結果接回對話，再回到最上面把對話送給模型，一圈一圈重複') + '\n\n' + LAB('agentloop'))
ch.save()

ch = Chapter(B, '07-嵌入與向量搜尋')
ch.after(1, LAB('cosine'))
a = arch('07-index', '建索引，只做一次：每條筆記經過嵌入模型變成向量，連同原文一起存起來', [N('每條筆記', SOFT, e='嵌入模型'), N('向量', SKY), N('存起來（連同原文）', PINK)], w=340, title='建索引（做一次）')
b = arch('07-query', '查詢，每次問都做：問題經過同一個嵌入模型變成問題向量，跟所有筆記向量算相似度，取最高的 k 條', [N('問題', SOFT, e='嵌入模型'), N('問題向量', SKY, e='跟所有筆記向量算相似度'), N('取最高的 k 條', MINT, bold=True)], w=340, title='查詢（每次問）')
ch.rep(5, a + '\n\n' + b)
ch.save()

ch = Chapter(B, '08-RAG實作')
D = Dia(580, 270, 12)
D.text(10, 20, '建索引：改資料時做一次', anchor='start', bold=True, fs=13)
def chain(y, items, labels):
    x = 10
    for i, (t, c) in enumerate(items):
        w = tw(t, 12) + 26
        D.box(x, y, w, 34, t, fill=c)
        if i < len(items) - 1:
            D.line([(x + w, y + 17), (x + w + 52, y + 17)], INK, 2, arrow='end').text(x + w + 26, y + 10, labels[i], BLUE, 11)
        x += w + 54
    return x
chain(30, [('文件', SOFT), ('很多小段', SOFT), ('向量', SKY), ('存進向量資料庫', PINK)], ['切塊', '嵌入', ''])
D.text(10, 104, '問答：每問一次做一次', anchor='start', bold=True, fs=13)
xe = chain(114, [('問題', SOFT), ('問題向量', SKY), ('最相關的 k 段', PINK)], ['嵌入', '檢索'])
D.line([(xe - 120, 148), (xe - 120, 176)], INK, 2, arrow='end').box(150, 178, 280, 34, '組提示：「只根據以下資料回答…」＋ k 段 ＋ 問題', fill=GREYF).arrow(290, 214, 290, 230, INK, 2).box(150, 232, 120, 34, '語言模型', fill=LILAC, bold=True).arrow(272, 249, 326, 249, INK, 2, '生成', fs=11).box(328, 232, 150, 34, '答案（附引用）', fill=MINT, bold=True)
ch.rep(1, D.save('08-pipeline', 'RAG 的整條管線。建索引，改資料時做一次：文件切塊成很多小段，嵌入成向量，存進向量資料庫。問答，每問一次做一次：問題嵌入成問題向量，檢索出最相關的 k 段；把「只根據以下資料回答」這句話、k 段資料和問題組成提示，交給語言模型生成，得到附引用的答案'))
ch.rep(4, arch('08-rerank', '重排是第二階段：先用向量搜尋，快但是粗，找出前 8 塊；再用重排模型，慢但是準，選出前 3 塊；最後拿這 3 塊去組提示', [N('問題', SOFT, e='向量搜尋（快，粗）'), N('前 8 塊', SKY, e='重排模型（慢，準）'), N('前 3 塊', MINT, bold=True), N('組提示', GREYF)], w=340))
ch.save()

ch = Chapter(B, '11-微調二LoRA實作')
D = Dia(500, 270, 13)
D.box(190, 8, 120, 34, '輸入 x', fill=SOFT, bold=True).line([(250, 42), (250, 56), (120, 56), (120, 74)], INK, 2, arrow='end').line([(250, 56), (380, 56), (380, 74)], INK, 2, arrow='end')
D.box(40, 76, 160, 100, '原本的 W\n（很大）\n凍結，不訓練', fill=GREYF).box(320, 76, 120, 38, '補丁 A（小）', fill=PINK, bold=True).arrow(380, 116, 380, 136, INK, 2).box(320, 138, 120, 38, '補丁 B（小）', fill=PINK, bold=True).text(452, 130, '只訓練', RED, 12, 'start').text(452, 146, '這兩塊', RED, 12, 'start')
D.line([(120, 176), (120, 196), (250, 196), (250, 214)], INK, 2, arrow='end').line([(380, 176), (380, 196), (250, 196)], INK, 2).circle(250, 196, 10, fill='#fff').text(250, 201, '+', bold=True).box(150, 216, 200, 38, '輸出 = W·x + B·A·x', fill=MINT, bold=True)
ch.rep(1, D.save('11-lora', 'LoRA 的結構：輸入 x 同時走兩條路。左邊是原本很大的權重矩陣 W，凍結不訓練；右邊是兩個小小的補丁矩陣 A 和 B，只訓練這兩塊。兩條路的結果加起來，輸出等於 W 乘 x 加上 B 乘 A 乘 x') + '\n\n' + LAB('lora'))
ch.rep(3, flowv('11-steps', 'LoRA 訓練流程五步：一，載入分詞器和模型；二，用 LoraConfig 和 get_peft_model 貼補丁；三，整理資料，轉成 input_ids 和 labels；四，設定 TrainingArguments 後用 Trainer 訓練；五，用 save_pretrained 存檔，只存補丁', ['1. 載入：AutoTokenizer / AutoModelForCausalLM.from_pretrained(模型名)', '2. 貼補丁：LoraConfig(r, alpha, target_modules) → get_peft_model(model, cfg)', '3. 整理資料：Dataset.from_list → tokenizer → input_ids / labels', '4. 訓練：TrainingArguments(max_steps, lr, batch) → Trainer(...).train()', '5. 存檔：model.save_pretrained("lora-out")　← 只存補丁'], w=600, bh=36, gap=14, fs=12))
ch.save()

ch = Chapter(B, '12-從零訓練小模型')
D = Dia(480, 330, 13)
D.box(140, 8, 180, 32, '輸入 x（每個字 64 維）', fill=SOFT)
y = 40
for blk, (a, b_) in enumerate((('LayerNorm', '多頭注意力'), ('LayerNorm', '前饋網路 64→256→64'))):
    y0 = y
    D.arrow(230, y, 230, y + 18, INK, 2).box(150, y + 20, 160, 30, a, fill=GREYF).arrow(230, y + 52, 230, y + 66, INK, 2).box(150, y + 68, 160, 32, b_, fill=SKY if blk == 0 else LILAC, bold=True).arrow(230, y + 102, 230, y + 114, INK, 2)
    D.circle(230, y + 126, 11, fill='#fff').text(230, y + 131, '+', bold=True)
    D.line([(230, y0 + 8), (380, y0 + 8), (380, y + 126), (243, y + 126)], RED, 2, '6 4', arrow='end')
    if blk == 0:
        D.text(390, y + 60, '殘差連接：', RED, 12, 'start').text(390, y + 78, '把原本的 x', RED, 12, 'start').text(390, y + 96, '加回來', RED, 12, 'start')
    y += 138
D.arrow(230, y, 230, y + 6, INK, 2)
D.h = y + 44
D.box(140, y + 8, 180, 30, '輸出（還是 64 維）', fill=MINT)
ch.rep(3, D.save('12-block', '一層 Transformer 的結構：輸入 x 先經過 LayerNorm 再做多頭注意力，結果和原本的 x 相加，這條繞過去的線叫殘差連接；接著再經過 LayerNorm 和前饋網路，結果再和進這一段之前的值相加一次；輸出還是 64 維'))
ch.save()

ch = Chapter(B, '13-自架MCP伺服器')
a = arch('13-stdio', 'stdio 傳輸：一對一，由 AI 負責啟動與關閉。Claude Code 或 Desktop 啟動你的 server 當子程序，用 stdin 送請求；你的 python server 用 stdout 把結果回給它', [N('Claude Code / Desktop', SOFT, e='啟動子程序；用 stdin 送請求'), N('你的 server（python）', MINT, bold=True, e='用 stdout 回結果'), N('Claude Code / Desktop', SOFT)], w=400, title='stdio（標準輸入輸出）：一對一，AI 負責啟動與關閉')
b = arch('13-http', 'HTTP 傳輸：伺服器自己一直跑著，多個 client 都能連。Claude 或任何 client 向 http://host:8000/mcp 送 JSON 請求；你用 uvicorn 跑的 server 回 JSON 或 SSE', [N('Claude 或任何 client', SOFT, e='http://host:8000/mcp，送 JSON 請求'), N('你的 server（uvicorn）', MINT, bold=True, e='回 JSON／SSE'), N('Claude 或任何 client', SOFT)], w=400, title='HTTP（streamable HTTP）：伺服器自己跑著，多個 client 都能連')
ch.rep(1, a + '\n\n' + b)
ch.save()

ch = Chapter(B, '14-組裝與部署')
D = Dia(540, 270, 13)
D.box(20, 8, 500, 56, '瀏覽器：index.html\n輸入問題 → fetch("/ask") → 顯示答案與來源', fill=SOFT).arrow(270, 66, 270, 96, INK, 2.2, 'HTTP POST /ask  {"question": "..."}', dx=130, dy=4, fs=11)
D.box(20, 98, 500, 56, '後端：FastAPI (main.py)\n驗證輸入 → 檢索 → 組提示 → 生成 → 記日誌 → 回 JSON', fill=SKY, bold=True)
D.arrow(140, 156, 140, 188, INK, 2.2).arrow(400, 156, 400, 188, INK, 2.2).box(20, 190, 240, 60, '檢索層\nnotes.txt / chromadb', fill=PINK).box(280, 190, 240, 60, '模型層\nClaude API 或 Ollama', fill=LILAC)
ch.rep(1, D.save('14-layers', '一個 AI 應用的四層：最上面是瀏覽器的 index.html，輸入問題後用 fetch 呼叫 /ask，再顯示答案與來源；中間是後端 FastAPI 的 main.py，依序做驗證輸入、檢索、組提示、生成、記日誌、回 JSON；下面左邊是檢索層，用 notes.txt 或 chromadb；右邊是模型層，用 Claude API 或 Ollama'))
ch.save()

ch = Chapter(B, '15-專題')
ch.rep(1, arch('15-notes', '專題一的架構：瀏覽器的 index.html 用 POST 呼叫 /ask；FastAPI 的 main.py 先做 retrieve，把問題嵌入後向 chromadb 查最相關的 3 條筆記；索引是事先建好的，每行筆記用 ollama 的 nomic-embed-text 嵌入後加進 chromadb。接著做 generate，用 ollama.chat 呼叫 qwen 系列的小模型，提示裡有 system、筆記和問題；最後回傳 JSON，裡面有 answer、sources、cost_usd 等於 0、elapsed_ms', [N('瀏覽器 index.html', SOFT, e='POST /ask'), N('FastAPI main.py', SKY, bold=True), N('retrieve()\nchromadb.query(嵌入(問題), k=3)', PINK, br=[('事先建索引', '每行筆記 → ollama.embeddings\n(nomic-embed-text) → chromadb.add', GREYF)]), N('generate()\nollama.chat(qwen 系列小模型,\nsystem + <notes> + <question>)', LILAC), N('JSON {answer, sources, cost_usd=0, elapsed_ms}', MINT)], w=620, mw=260))
a = arch('15-esp32', '專題二的架構：你對 Claude Code 說「客廳太熱了，把燈關掉，順便告訴我現在幾度」；Claude Code 用 stdio 呼叫 esp32_mcp.py；它用 requests.get 向 ESP32 的 /off 送請求關燈，再向根路徑抓溫濕度；ESP32 回傳 LED OFF 和溫度 27.5、濕度 63；Claude 最後回答「已關燈。客廳現在 27.5 度、濕度 63%」', [N('你：「客廳太熱了，把燈關掉，\n順便告訴我現在幾度」', SOFT), N('Claude Code', SKY, bold=True, e='stdio'), N('esp32_mcp.py', MINT, bold=True, br=[('requests.get', 'http://192.168.1.57/off（關燈）', GREYF), ('requests.get', 'http://192.168.1.57/（抓溫濕度）', GREYF)]), N('回傳 "LED OFF"\n{"temperature": 27.5, "humidity": 63}', GREYF), N('「已關燈。客廳現在 27.5 °C、濕度 63%。」', SOFT)], w=620, mw=250)
b = arch('15-logger', '背景另外有一支 logger.py，每 60 秒向 ESP32 抓一次資料，寫進 sensor.json，給 home_mcp.py 的 read_sensor 工具使用', [N('背景：logger.py 每 60 秒', GREYF), N('http://192.168.1.57/', GREYF), N('寫 sensor.json\n（給 home_mcp.py 的 read_sensor 用）', PINK)], w=360)
ch.rep(3, a + '\n\n' + b)
ch.rep(5, arch('15-lora', '專題三的架構：拿第 10 章整理的 my_replies.jsonl，200 筆問答；交給第 11 章的 lora_train.py，把 pairs 改成讀檔，訓練後產生大約 17 MB 的補丁 lora-me；chat_lora.py 載入原模型加補丁，在終端機做問答迴圈；選配的一步是把第 14 章 main.py 的 generate 換成本地 transformers 生成，就能在瀏覽器聊天', [N('第 10 章的 my_replies.jsonl（200 筆 問→答）', SOFT), N('lora_train.py（第 11 章，pairs 換成讀檔）', SKY, e='產生 lora-me/（補丁，約 17 MB）'), N('chat_lora.py：載入 原模型 + 補丁\n→ 終端機問答迴圈', MINT, bold=True, e='（選配）'), N('第 14 章 main.py 的 generate()\n換成本地 transformers 生成 → 瀏覽器聊天', GREYF)], w=460))
ch.save()
