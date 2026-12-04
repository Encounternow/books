# 同一批訊息，兩種系統
messages = ["訂單1", "訂單2", "訂單3", "訂單4", "訂單5"]

# 一、佇列型：訊息被拿走並確認之後就刪掉
queue = list(messages)
got_a, got_b = [], []
while queue:
    got_a.append(queue.pop(0))            # 工人 A 拿一則
    if queue:
        got_b.append(queue.pop(0))        # 工人 B 拿下一則
print("佇列型　工人A：", got_a, "　工人B：", got_b, "　佇列裡剩：", queue)

# 二、日誌型：訊息留在日誌裡，每個讀者自己記「讀到第幾則」
log = list(messages)
offsets = {"寄信服務": 0, "統計服務": 0}

def read(reader, count):
    start = offsets[reader]
    batch = log[start:start + count]
    offsets[reader] = start + len(batch)
    return batch

print("日誌型　寄信服務讀到：", read("寄信服務", 5))
print("　　　　統計服務讀到：", read("統計服務", 2), "（比較慢，沒關係）")
print("　　　　日誌還在：", log, "　各自的位置：", offsets)

# 三個月後新增一個「推薦服務」，它可以從頭讀
offsets["推薦服務"] = 0
print("　　　　新來的推薦服務從頭讀：", read("推薦服務", 5))

# 統計服務發現自己算錯了：把位置撥回 0，重讀一次
offsets["統計服務"] = 0
print("　　　　統計服務重播：", read("統計服務", 5))
