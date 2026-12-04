import sqlite3, time, random
random.seed(1)

db = sqlite3.connect(":memory:")              # 資料庫放在記憶體裡，不會留下檔案
db.execute("CREATE TABLE orders (id INTEGER PRIMARY KEY, student_id INTEGER, dish TEXT, price INTEGER)")
rows = [(i, random.randrange(50_000), random.choice(["雞腿飯", "排骨飯", "素食餐", "咖哩飯"]), random.choice([60, 70, 80]))
        for i in range(500_000)]
db.executemany("INSERT INTO orders VALUES (?, ?, ?, ?)", rows)

def timed(sql, args=()):
    t = time.time()
    result = db.execute(sql, args).fetchall()
    return result, (time.time() - t) * 1000

# 一、沒有索引：要把 50 萬筆從頭掃到尾
_, ms = timed("SELECT * FROM orders WHERE student_id = ?", (12345,))
print(f"沒有索引：{ms:.2f} 毫秒")
print("  查詢計畫：", db.execute("EXPLAIN QUERY PLAN SELECT * FROM orders WHERE student_id = 12345").fetchall()[0][-1])

# 二、建立索引之後：像查字典一樣直接翻到那一頁
db.execute("CREATE INDEX idx_student ON orders (student_id)")
found, ms = timed("SELECT * FROM orders WHERE student_id = ?", (12345,))
print(f"有索引：  {ms:.2f} 毫秒，找到 {len(found)} 筆")
print("  查詢計畫：", db.execute("EXPLAIN QUERY PLAN SELECT * FROM orders WHERE student_id = 12345").fetchall()[0][-1])

# 三、交易：扣款和建立訂單要嘛都成功，要嘛都不算
db.execute("CREATE TABLE wallet (student_id INTEGER PRIMARY KEY, balance INTEGER CHECK (balance >= 0))")
db.execute("INSERT INTO wallet VALUES (1, 100)")
db.commit()
try:
    with db:                                  # with 區塊就是一筆交易
        db.execute("INSERT INTO orders VALUES (999999, 1, '豪華便當', 150)")
        db.execute("UPDATE wallet SET balance = balance - 150 WHERE student_id = 1")   # 餘額不夠，會失敗
except sqlite3.IntegrityError:
    print("扣款失敗，整筆交易取消")
print("訂單有沒有留下來：", db.execute("SELECT COUNT(*) FROM orders WHERE id = 999999").fetchone()[0],
      "　餘額：", db.execute("SELECT balance FROM wallet").fetchone()[0])
