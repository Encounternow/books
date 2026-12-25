#!/usr/bin/env python3
"""《系統設計》的圖。用法：python3 sysdesign/figs/part1.py [--apply]"""
import sys, pathlib, math
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / 'tools'))
from figlib import *

SOFT, SKY, PINK, MINT, LILAC, GREYF = '#fff8c5', '#ddf4ff', '#ffd8d3', '#dafbe1', '#ecdcff', '#f6f8fa'
B = 'sysdesign'
U = lambda t='使用者', **k: N(t, SOFT, **k)          # 人
E_ = lambda t, **k: N(t, MINT, **k)                  # 邊緣、CDN、負載平衡
C = lambda t, **k: N(t, SKY, **k)                    # 跑程式的地方
Dn = lambda t, **k: N(t, PINK, **k)                  # 放資料的地方
Q = lambda t, **k: N(t, LILAC, **k)                  # 佇列

ch = Chapter(B, '01-架構在設計什麼')
ch.rep(1, arch('01-first', '午餐通一開始的架構：同學的手機或電腦是用戶端，透過網際網路把請求送到小安房間裡的那台電腦，也就是伺服器。伺服器上有兩樣東西：網站程式負責處理請求、產生畫面，資料庫負責存菜單和訂單', [U('同學的手機或電腦（用戶端）', e='透過網際網路送出請求'), C('小安房間裡的電腦（伺服器）', br=[('', '網站程式：處理請求、產生畫面', SKY), ('', '資料庫：存菜單和訂單', PINK)], bold=True)]))
ch.save()

ch = Chapter(B, '02-一個請求的旅程')
steps = [('瀏覽器', '查 DNS：lunch.example 的 IP 是多少？', SOFT), ('瀏覽器 → 伺服器', '建立連線、加密握手', SOFT), ('瀏覽器 → 伺服器', 'GET /api/menu', SOFT), ('伺服器的程式', '收到請求，檢查身分', SKY), ('程式 → 資料庫', '今天有哪些便當？', PINK), ('資料庫 → 程式', '回傳資料', PINK), ('伺服器 → 瀏覽器', '200，附上 JSON', SKY), ('瀏覽器', '把資料畫成畫面', SOFT)]
D = Dia(540, 20 + len(steps) * 44, 13)
D.line([(40, 30), (40, 20 + len(steps) * 44 - 24)], '#d0d7de', 3)
for i, (a, b, c) in enumerate(steps):
    y = 10 + i * 44
    D.circle(40, y + 18, 14, fill=c).text(40, y + 23, str(i + 1), bold=True).box(70, y, 450, 36, r=6, fill=c, sw=1.2).text(84, y + 23, a, anchor='start', bold=True).text(230, y + 23, b, anchor='start')
ch.rep(3, D.save('02-journey', '一個請求的八個步驟：一，瀏覽器查 DNS 找到 IP；二，和伺服器建立連線、做加密握手；三，送出 GET /api/menu；四，伺服器的程式收到請求、檢查身分；五，程式問資料庫今天有哪些便當；六，資料庫回傳資料；七，伺服器回 200 並附上 JSON；八，瀏覽器把資料畫成畫面'))
ch.save()

ch = Chapter(B, '03-估算')
ch.sub('### 平均不重要，尖峰才重要', LAB('estimate') + '\n\n### 平均不重要，尖峰才重要')
ch.save()

ch = Chapter(B, '04-擴充與負載平衡')
ch.rep(1, arch('04-lb', '負載平衡：很多使用者只連到負載平衡器這一個入口，負載平衡器把請求分給後面的四台伺服器，四台伺服器共用同一個資料庫', [U('很多使用者'), E_('負載平衡器\n（對外只有這一個入口）', bold=True, e='每個請求分給其中一台'), C('', row=['伺服器 1', '伺服器 2', '伺服器 3', '伺服器 4']), Dn('共用的資料庫')], w=460) + '\n\n' + LAB('lb'))
ch.save()

ch = Chapter(B, '06-複寫分片與NoSQL')
ch.rep(1, arch('06-replica', '一主多從的複寫：寫入，例如下訂單，只送到主資料庫；主資料庫把每一筆變更抄送給三個副本；讀取，例如看菜單、查訂單，由副本來回應', [U('寫入（下訂單）'), Dn('主資料庫（Primary）', bold=True, br=[('抄送變更', '副本 1　← 讀取（看菜單、查訂單）', PINK), ('抄送變更', '副本 2　← 讀取', PINK), ('抄送變更', '副本 3　← 讀取', PINK)])], w=560))
ch.save()

ch = Chapter(B, '07-快取')
ch.rep(2, arch('07-aside', '旁路快取的流程：伺服器要讀今天的菜單，先問快取有沒有。有，叫命中，直接回傳。沒有，叫未命中，就去問資料庫，把結果存進快取，再回傳', [C('伺服器要讀「今天的菜單」'), E_('先問快取：有沒有？', bold=True, br=[('有（命中）', '直接回傳', MINT)], e='沒有（未命中）'), Dn('問資料庫'), E_('把結果存進快取'), C('回傳')], w=520) + '\n\n' + LAB('cache'))
ch.save()

ch = Chapter(B, '08-CDN與物件儲存')
ch.rep(1, arch('08-cdn', 'CDN 的流程：在東京的使用者連到很近的 CDN 東京節點，只要幾毫秒。節點有這張照片就直接回傳；沒有的話，才去很遠的源站拿，要上百毫秒，拿到之後東京節點存一份，再回傳給使用者', [U('使用者（在東京）', e='很近，幾毫秒'), E_('CDN 的東京節點', bold=True, br=[('有（命中）', '直接回傳', MINT)], e='沒有（未命中）：很遠，上百毫秒'), Dn('源站（Origin）\n你的伺服器或物件儲存'), E_('東京節點存一份，再回傳給使用者')], w=520))
ch.save()

ch = Chapter(B, '09-佇列與非同步')
D = Dia(560, 150, 13)
D.box(10, 50, 120, 50, '伺服器\n（生產者）', fill=SKY).arrow(132, 75, 178, 75, INK, 2.2).text(155, 40, '放進去', GREY, 12)
D.box(180, 44, 200, 62, r=8, fill=LILAC)
for i in range(4):
    D.box(190 + i * 46, 58, 40, 34, '訊息', r=4, fill='#fff', fs=11)
D.text(280, 32, '佇列：先進先出', bold=True).arrow(382, 75, 428, 75, INK, 2.2).text(405, 40, '一次拿一則', GREY, 12).box(430, 50, 120, 50, '工作程式\n（消費者）', fill=MINT)
D.line([(490, 102), (490, 128), (280, 128), (280, 110)], RED, 1.8, '5 4', arrow='end').text(385, 144, '處理完回報 → 佇列把這則訊息刪掉', RED, 12)
ch.rep(1, D.save('09-queue', '訊息佇列：伺服器是生產者，把「訂單 123 要寄確認信」這樣的訊息放進佇列；佇列裡的訊息排成一排，先進先出；工作程式是消費者，一次拿一則出來處理，例如寄信，做完之後回報，佇列才把這則訊息刪掉') + '\n\n' + LAB('queue'))
ch.rep(2, arch('09-pubsub', '發布訂閱：訂單服務發布一則「訂單已成立」到主題，餐廳系統、通知系統、統計系統三個訂閱者各收到一份', [C('訂單服務', e='發布「訂單已成立」'), Q('主題（Topic）', bold=True, br=[('各收到一份', '餐廳系統'), ('', '通知系統'), ('', '統計系統')])], w=480))
ch.save()

ch = Chapter(B, '11-可用性與容錯')
ch.sub('### 故障的範圍，和對應的備援', LAB('nines') + '\n\n### 故障的範圍，和對應的備援')
ch.save()

ch = Chapter(B, '13-安全與成本')
layers = [('網際網路', '', GREYF), ('邊緣（CDN、DDoS 防護、WAF）', '擋掉明顯的惡意流量', MINT), ('負載平衡器', '只開放必要的連接埠，加密連線', MINT), ('應用程式伺服器', '驗證、授權、檢查輸入、限流', SKY), ('私有網路', '資料庫不對外開放，只有伺服器連得到', SOFT), ('資料庫', '帳號只有必要的權限，資料加密，有備份', PINK)]
D = Dia(540, 20 + len(layers) * 52, 13)
for i, (a, b, c) in enumerate(layers):
    ins = i * 22
    D.box(10 + ins, 10 + i * 52, 520 - ins * 2, 44, r=8, fill=c).text(270, 28 + i * 52, a, bold=True).text(270, 45 + i * 52, b, GREY, 11)
    if i:
        D.line([(270, 2 + i * 52), (270, 9 + i * 52)], INK, 2, arrow='end')
ch.rep(1, D.save('13-layers', '縱深防禦的幾層：流量從網際網路進來，先經過邊緣的 CDN、DDoS 防護和 WAF，擋掉明顯的惡意流量；再到負載平衡器，只開放必要的連接埠並加密連線；再到應用程式伺服器，做驗證、授權、檢查輸入和限流；再到私有網路，資料庫不對外開放；最裡面是資料庫，帳號只有必要的權限，資料加密而且有備份'))
ch.save()

ch = Chapter(B, '15-AWS服務地圖')
ch.rep(1, decide('15-compute', '在 AWS 上選運算服務的順序：程式由事件觸發而且每次執行很短，選 Lambda。不是的話，可以打包成容器而且不想管機器，選 ECS 加 Fargate。團隊用 Kubernetes 就選 EKS。都不是，需要完整控制作業系統，選 EC2', [('由事件觸發、每次執行很短？', '是', 'Lambda'), ('可以打包成容器、不想管機器？', '是', 'ECS 加 Fargate'), ('團隊用 Kubernetes？', '是', 'EKS')], '要完整控制作業系統 → EC2', qw=260))
side = '\n\n旁邊還有：{}。'
ch.rep(2, arch('15-aws', '午餐通在 AWS 上的架構：使用者經過 Route 53 的 DNS 到 CloudFront，CloudFront 加上 WAF 和 Shield。靜態檔案與照片放在 S3；動態請求進 ALB 負載平衡，跨三個可用區；後面是 ECS on Fargate 或 EC2 Auto Scaling 上的無狀態網站程式。程式會用到 ElastiCache 快取、Aurora 或 RDS 資料庫，以及 SNS 接 SQS 再到背景工作程式', [U(), E_('Route 53（DNS）'), E_('CloudFront（CDN）＋ WAF、Shield', br=[('靜態檔案與照片', 'S3', PINK)], e='動態請求'), E_('ALB（負載平衡，跨三個可用區）'), C('ECS on Fargate 或 EC2 Auto Scaling\n無狀態的網站程式，跨三個可用區', bold=True, br=[('', 'ElastiCache\n快取菜單、登入狀態', MINT), ('', 'Aurora 或 RDS：訂單與付款\n主資料庫、跨可用區備用機、讀取副本', PINK), ('', 'SNS → SQS → 背景工作程式\n寄信、通知餐廳、統計', LILAC)])], w=600, mw=270) + side.format('IAM、Secrets Manager、CloudWatch、Budgets'))
ch.rep(3, arch('15-serverless', '午餐通的無伺服器做法：使用者連到 CloudFront，整個前端網站是放在 S3 的靜態檔案；API 請求進 API Gateway，驗證交給 Cognito 並做限流；後面每個 API 是一個 Lambda 函式，資料存在 DynamoDB，要寄信和通知的工作丟進 SQS，由另一個 Lambda 處理', [U(), E_('CloudFront', br=[('', 'S3（整個前端網站都是靜態檔案）', PINK)]), E_('API Gateway\n驗證交給 Cognito，並做限流'), C('Lambda（每個 API 一個函式）', bold=True, br=[('', 'DynamoDB（訂單、菜單）', PINK), ('', 'SQS → Lambda（寄信、通知）', LILAC)])], w=580))
ch.save()

ch = Chapter(B, '16-GCP服務地圖')
ch.rep(1, arch('16-gcp', '午餐通在 Google Cloud 上的架構：使用者經過 Cloud DNS 到全球負載平衡器，它只有單一 IP，並搭配 Cloud CDN 和 Cloud Armor。靜態檔案與照片放在 Cloud Storage；動態請求進 Cloud Run 上的無狀態網站程式。程式會用到 Memorystore 快取、開啟高可用的 Cloud SQL，以及 Pub/Sub 接另一個 Cloud Run 做背景工作，歷史訂單再送到 BigQuery 分析', [U(), E_('Cloud DNS'), E_('全球負載平衡器（單一 IP）\n＋ Cloud CDN ＋ Cloud Armor', br=[('靜態檔案與照片', 'Cloud Storage', PINK)], e='動態請求'), C('Cloud Run（無狀態的網站程式）\n在區域內自動跨可用區、自動擴充', bold=True, br=[('', 'Memorystore\n快取菜單、登入狀態', MINT), ('', 'Cloud SQL：訂單與付款\n高可用：主資料庫與備用機在不同可用區', PINK), ('', 'Pub/Sub → Cloud Run（背景工作）\n寄信、通知餐廳、統計 → BigQuery 分析', LILAC)])], w=600, mw=270) + side.format('IAM 與服務帳戶、Secret Manager、Cloud Monitoring、Cloud Logging、預算警報'))
ch.save()

ch = Chapter(B, '17-Cloudflare服務地圖')
ch.rep(1, arch('17-front', 'Cloudflare 的位置：使用者先連到離他最近的 Cloudflare 節點，節點負責 DNS、憑證、快取、擋攻擊、限流、驗證真人，再把請求送到你的源站；源站可以在任何地方', [U(), E_('Cloudflare 的節點（離使用者最近的那個）', bold=True, e='DNS、憑證、快取、擋攻擊、限流、驗證真人'), C('你的源站（在任何地方）')], w=460))
ch.rep(2, arch('17-a', '做法甲，擋在既有系統前面：使用者連到 Cloudflare，它負責 DNS、CDN、DDoS、WAF、限流和 Turnstile，尖峰時啟用 Waiting Room。照片放在 R2，動態請求轉給別家雲端上的系統', [U(), E_('Cloudflare\nDNS、CDN、DDoS、WAF、限流、Turnstile\n尖峰時啟用 Waiting Room', bold=True, br=[('照片', 'R2（不收流出費用）', PINK), ('動態請求', '別家雲端上的系統', SKY)])], w=600, mw=290))
ch.rep(3, arch('17-b', '做法乙，整個蓋在 Cloudflare 上：使用者連到最近的節點，前端網站是靜態資源，照片放 R2，API 由 Workers 處理。Workers 用 KV 存今天的菜單和設定，用 D1 存學生和訂單，用 Durable Object 扣庫存，用 Queues 把寄信、通知、統計交給另一個 Workers', [U(), E_('Cloudflare 的節點（離使用者最近）', br=[('前端網站', '靜態資源'), ('照片', 'R2', PINK)], e='API'), C('Workers', bold=True, br=[('', 'KV（今天的菜單、設定）\n最終一致', MINT), ('', 'D1（學生、訂單）\n每所學校一個資料庫', PINK), ('', 'Durable Object（扣庫存）\n每個限量便當一個；強一致', PINK), ('', 'Queues → Workers\n寄信、通知餐廳、統計', LILAC)])], w=580))
ch.save()

ch = Chapter(B, '18-三朵雲怎麼選')
ch.rep(1, arch('18-small', '小規模的架構：使用者連到放在 CDN 上的靜態前端網站，下單由幾個無伺服器的函式處理，資料放在一個小型的受管資料庫', [U(), E_('靜態的前端網站（放在 CDN 上）'), C('幾個無伺服器的函式（處理下單）'), Dn('一個小型的受管資料庫')], w=420))
ch.rep(2, arch('18-mid', '中等規模的架構：使用者經過 CDN 和 WAF，到負載平衡器，再到跨兩到三個可用區的無狀態網站程式容器，尖峰前排程擴充。程式用快取放菜單，用開啟跨可用區高可用的關聯式資料庫，並用佇列把寄信和通知交給背景工作', [U(), E_('CDN ＋ WAF（靜態內容、基本防護）'), E_('負載平衡器'), C('無狀態的網站程式\n容器，跨兩到三個可用區，尖峰前排程擴充', bold=True, br=[('', '快取（菜單）', MINT), ('', '關聯式資料庫\n開啟跨可用區的高可用', PINK), ('', '佇列 → 背景工作（寄信、通知）', LILAC)])], w=600, mw=290))
ch.rep(3, arch('18-mix', '混合的組合：使用者先連到 Cloudflare，它負責 DNS、CDN、DDoS、WAF、限流和等候室；圖片與下載放 R2，動態請求轉給 AWS 或 Google Cloud 上的系統', [U(), E_('Cloudflare\nDNS、CDN、DDoS、WAF、限流、等候室', bold=True, br=[('圖片與下載', 'R2', PINK), ('動態請求', 'AWS 或 Google Cloud 上的系統', SKY)])], w=600, mw=280))
ch.save()

ch = Chapter(B, '19-經典設計題')
a = arch('19-short-create', '短網址的建立流程：用戶端把長網址送到伺服器，伺服器產生短碼，寫入鍵值資料庫', [U('用戶端'), C('伺服器（產生短碼）'), Dn('寫入鍵值資料庫')], w=360, title='建立')
b = arch('19-short-redirect', '短網址的轉址流程，佔 99% 的流量：用戶端先到 CDN 或邊緣，熱門的短碼直接在這裡回應轉址；未命中才到伺服器，伺服器先查快取，再未命中才查有副本的鍵值資料庫', [U('用戶端'), E_('CDN 或邊緣\n熱門的短碼直接在這裡回應轉址', e='未命中'), C('伺服器'), E_('快取', e='未命中'), Dn('鍵值資料庫（有副本）')], w=420, title='轉址（佔 99% 的流量）')
ch.rep(1, a + '\n\n' + b)
ch.rep(2, arch('19-chat', '聊天訊息的流程：小美的手機用長連線連到連線伺服器 A；A 先把訊息寫入訊息儲存，依對話編號並附上遞增的序號；再發布到這個對話的頻道；訂閱了這個對話的連線伺服器 B 收到之後，透過長連線送到小華的手機', [U('小美的手機', e='長連線'), C('連線伺服器 A', e='1. 把訊息寫入儲存（依對話編號，附上遞增的序號）'), Dn('訊息儲存', e='2. 發布到「這個對話」的頻道'), Q('發布訂閱', e='3. 訂閱了這個對話的連線伺服器收到'), C('連線伺服器 B', e='長連線'), U('小華的手機')], w=520, mw=220) + '\n\n小華不在線上時：改走手機的推播通知；他上線後再依序號補抓漏掉的訊息。')
a = arch('19-feed-write', '動態牆的寫入：小美發文，貼文先寫進貼文儲存，再丟進佇列由背景工作程式處理。小美是一般使用者，就把貼文編號寫進每位追蹤者的信箱；小美是名人，就不寫、跳過', [U('小美發文'), Dn('貼文儲存（寫一筆）'), Q('佇列 → 背景工作程式', bold=True, br=[('一般使用者', '把貼文編號寫進\n每位追蹤者的信箱（快取）', MINT), ('名人', '不寫，跳過', GREYF)])], w=560, title='發文的時候')
b = arch('19-feed-read', '動態牆的讀取：小華打開首頁，先讀自己的信箱，裡面是一般人的貼文，已經排好；再現查他追蹤的少數名人最近的貼文；最後合併、排序、回傳', [U('小華打開首頁'), E_('讀自己的信箱（一般人的貼文，已經排好）\n＋ 現查他追蹤的少數名人最近的貼文'), C('合併、排序、回傳')], w=460, title='看的時候')
ch.rep(3, a + '\n\n' + b)
D = Dia(560, 400, 13)
st = [('五十萬人', '', SOFT, 520), ('CDN', '活動頁面是靜態的，不經過伺服器', MINT, 470), ('邊緣', '真人驗證、限流（擋掉程式和重複點擊）', MINT, 400), ('等候室', '所有人先排隊，每秒只放幾百人進入購票流程', LILAC, 320), ('購票伺服器', '', SKY, 240), ('庫存：只有一個地方可以扣', '扣成功 → 這張票保留 10 分鐘', PINK, 240), ('佇列 → 建立訂單、等待付款', '10 分鐘內付款成功 → 出票；逾時 → 票自動釋出', LILAC, 320)]
for i, (a_, b_, c, w_) in enumerate(st):
    y = 10 + i * 56
    D.box(280 - w_ / 2, y, w_, 46, r=8, fill=c).text(280, y + (20 if b_ else 28), a_, bold=True)
    if b_:
        D.text(280, y + 38, b_, GREY, 11)
    if i < len(st) - 1:
        D.line([(280, y + 46), (280, y + 55)], INK, 2, arrow='end')
ch.rep(4, D.save('19-ticket', '搶票系統一層一層削減流量，像一個漏斗：五十萬人先碰到 CDN，活動頁面是靜態的不經過伺服器；再到邊緣做真人驗證和限流；再到等候室排隊，每秒只放幾百人進入購票流程；再到購票伺服器；庫存只有一個地方可以扣，扣成功的票保留 10 分鐘；最後進佇列建立訂單、等待付款，10 分鐘內付款成功就出票，逾時票自動釋出'))
ch.save()
