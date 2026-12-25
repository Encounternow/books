#!/usr/bin/env python3
"""《AI 怎麼用》的圖。用法：python3 ai-use/figs/part1.py [--apply]"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / 'tools'))
from figlib import *

SOFT, SKY, PINK, MINT, LILAC, GREYF = '#fff8c5', '#ddf4ff', '#ffd8d3', '#dafbe1', '#ecdcff', '#f6f8fa'
B = 'ai-use'

ch = Chapter(B, '01-AI是什麼不是什麼')
lv = [('人工智慧 AI', '讓電腦做「看起來需要智慧」的事', GREYF), ('機器學習 Machine Learning', '不寫死規則，從大量例子裡自己學規律', SOFT), ('生成式 AI Generative AI', '學完之後能「產生」新的文字、圖、聲音', MINT), ('聊天型 AI（大型語言模型）', 'ChatGPT、Claude、Gemini…', PINK)]
D = Dia(540, 290, 13)
for i, (a, b_, c) in enumerate(lv):
    D.box(10 + i * 24, 10 + i * 58, 520 - i * 48, 270 - i * 68, r=12, fill=c).text(28 + i * 24, 34 + i * 58, a, anchor='start', bold=True, fs=14).text(28 + i * 24, 54 + i * 58, b_, GREY, 12, 'start')
ch.rep(1, D.save('01-nested', '四個名詞一層包一層：最外面是人工智慧，讓電腦做看起來需要智慧的事；裡面是機器學習，不寫死規則，從大量例子裡自己學規律；再裡面是生成式 AI，學完之後能產生新的文字、圖、聲音；最裡面是聊天型 AI，也就是大型語言模型，例如 ChatGPT、Claude、Gemini'))
ch.save()

ch = Chapter(B, '03-查證與幻覺')
D = Dia(560, 180, 13)
for i, (t, lines, c, cost) in enumerate((('第一步：問來源', ['「你是從哪知道的？」', '它給得出嗎？', '來源存在嗎？'], MINT, '便宜、快'), ('第二步：交叉查', ['另一個 AI、搜尋引擎、', '百科、新聞'], SOFT, '中等'), ('第三步：找原始', ['官方網站、原書、', '政府統計、原論文'], PINK, '貴、慢，但最可靠'))):
    x = 10 + i * 186
    D.box(x, 10, 168, 120, r=10, fill=c).text(x + 84, 34, t, bold=True, fs=14)
    for j, ln in enumerate(lines):
        D.text(x + 84, 62 + j * 20, ln, fs=12)
    D.text(x + 84, 156, cost, GREY, 12)
    if i < 2:
        D.line([(x + 170, 70), (x + 184, 70)], INK, 2.2, arrow='end')
ch.rep(1, D.save('03-steps', '查證的三步，從便宜到貴：第一步問來源，問它「你是從哪知道的」，看它給不給得出、來源存不存在，便宜又快；第二步交叉查，用另一個 AI、搜尋引擎、百科、新聞比對，成本中等；第三步找原始資料，官方網站、原書、政府統計、原論文，貴又慢，但最可靠') + '\n\n' + LAB('verify'))
ch.save()

ch = Chapter(B, '05-用AI寫作')
ch.rep(1, flowh('05-flow', '寫作的五個步驟：一，想點子，發散；二，列大綱，排順序；三，寫初稿，自己寫；四，修改，再讀再改；五，定稿，檢查後交出', ['① 想點子\n發散', '② 列大綱\n排順序', '③ 寫初稿\n自己寫', '④ 修改\n再讀再改', '⑤ 定稿\n檢查交出'], w=580, cols=[SOFT, SOFT, MINT, SKY, SKY]))
ch.save()
ch = Chapter(B, '06-用AI寫程式')
ch.rep(1, flowh('06-loop', '和 AI 一起寫程式的三步循環：一，描述你要什麼；二，複製、存檔、執行；三，回報結果、要求修改；然後回到第一步，不斷重複', ['① 描述你要什麼', '② 複製、存檔、執行', '③ 回報結果、要求修改'], w=560, bh=44, back=(2, 0, '不斷重複'), cols=[SOFT, SKY, MINT]))
ch.save()
ch = Chapter(B, '08-AI做資料與試算表')
ch.rep(4, hbars('08-bars', '各類花費的長條圖：飲食 280 元最多，娛樂 270 元，文具 90 元，交通 60 元', ['飲食', '娛樂', '文具', '交通'], [280, 270, 90, 60], unit=' 元', w=440))
ch.save()
ch = Chapter(B, '09-隱私與安全')
ch.rep(1, arch('09-where', '你打的字會去哪裡：送到 AI 公司的伺服器，存在你的對話紀錄裡，你刪掉之前都在。它可能被公司的人員抽查，為了改善品質或檢查違規；可能被拿去訓練下一代模型，要看設定有沒有關掉；如果你的帳號被盜，別人也看得到；如果你按了分享對話，拿到連結的人都看得到', [N('你打的字', SOFT), N('AI 公司的伺服器\n存在你的「對話紀錄」裡（你刪掉前都在）', SKY, bold=True, br=[('', '可能被公司的人員抽查\n（為了改善品質或檢查違規）', PINK), ('', '可能被拿去「訓練」下一代模型\n（看設定有沒有關掉）', PINK), ('', '如果你的帳號被盜，別人也看得到', PINK), ('', '如果你按了「分享對話」，\n拿到連結的人都看得到', PINK)])], w=620, mw=280))
ch.save()
ch = Chapter(B, '11-AI的現況與未來')
D = Dia(540, 190, 14)
D.box(210, 60, 120, 70, '同一個 AI', fill=LILAC, fs=16, bold=True)
for i, (a, b_) in enumerate((('文字', '文字'), ('圖片', '圖片'), ('聲音', '聲音'), ('影片', '程式、表格……'))):
    y = 14 + i * 42
    D.box(30, y, 90, 32, a, fill=SOFT).line([(120, y + 16), (208, 95)], INK, 1.6, arrow='end').box(400, y, 130, 32, b_, fill=MINT).line([(332, 95), (398, y + 16)], INK, 1.6, arrow='end')
D.text(75, 186, '輸入', GREY, 12).text(465, 186, '輸出', GREY, 12)
ch.rep(1, D.save('11-multimodal', '多模態：同一個 AI 可以吃進文字、圖片、聲音、影片，也可以產生文字、圖片、聲音，還有程式、表格等等'))
ch.save()
ch = Chapter(B, 'appendix-B')
D = Dia(520, 230, 14)
D.box(10, 10, 500, 210, r=14, fill='#fffdf5', sw=2.5).text(30, 40, 'AI 說的，先問三句：', anchor='start', bold=True, fs=16)
for i, (a, b_) in enumerate((('1. 這件事重要嗎？', '身體、錢、法律、成績、要告訴別人 → 重要就一定查'), ('2. 來源是什麼？', '自己搜，找不到就當作沒有'), ('3. 原始資料怎麼說？', '讀資料本身，不只讀標題'))):
    D.text(30, 70 + i * 36, a, anchor='start', bold=True).text(48, 88 + i * 36, b_, GREY, 12, 'start')
D.line([(30, 172), (490, 172)], '#d0d7de', 1.5).text(260, 192, '記住：它說對和說錯的語氣一模一樣。', RED, 13, bold=True).text(260, 210, 'AI 不是來源，資料才是。', fs=13, bold=True)
ch.rep(2, D.save('b-card', '一頁版小卡。AI 說的，先問三句：第一，這件事重要嗎？跟身體、錢、法律、成績有關，或是要告訴別人的，就一定查。第二，來源是什麼？自己搜，找不到就當作沒有。第三，原始資料怎麼說？讀資料本身，不只讀標題。記住：它說對和說錯的語氣一模一樣。AI 不是來源，資料才是'))
ch.save()
