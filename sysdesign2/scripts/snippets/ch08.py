import bisect

# 一、排行榜（Redis 的 sorted set）：隨時保持排序，查名次很快
class Leaderboard:
    def __init__(self):
        self.scores, self.ranking = {}, []    # ranking 是排好序的 (分數, 名字)
    def add(self, name, points):
        if name in self.scores:
            self.ranking.remove((self.scores[name], name))
        self.scores[name] = self.scores.get(name, 0) + points
        bisect.insort(self.ranking, (self.scores[name], name))
    def top(self, n):
        return [(name, score) for score, name in reversed(self.ranking[-n:])]
    def rank(self, name):
        return len(self.ranking) - bisect.bisect_left(self.ranking, (self.scores[name], name))

board = Leaderboard()
for name, pts in [("小華", 50), ("小美", 80), ("小安", 65), ("小華", 40), ("阿德", 20), ("小美", 5)]:
    board.add(name, pts)
print("前三名：", board.top(3), "　小安排第", board.rank("小安"), "名")

# 二、會過期的鍵（SET ... EX）：登入狀態、驗證碼
store = {}
def set_ex(key, value, now, ttl):
    store[key] = (value, now + ttl)
def get(key, now):
    value, expires = store.get(key, (None, 0))
    return value if now < expires else None
set_ex("session:abc", "小華", now=0, ttl=30)
print("第 10 秒讀：", get("session:abc", 10), "　第 31 秒讀：", get("session:abc", 31))

# 三、滑動視窗限流：每個人 10 秒內最多 3 次
hits = {}
def allow(user, now, limit=3, window=10):
    recent = [t for t in hits.get(user, []) if t > now - window]
    if len(recent) >= limit:
        hits[user] = recent
        return False
    hits[user] = recent + [now]
    return True
print("限流：", ["過" if allow("小華", t) else "擋" for t in (0, 1, 2, 3, 4, 11, 12, 13, 14)])

# 四、分散式鎖（SET ... NX EX）：只有一個人拿得到，而且會自動過期
locks = {}
def acquire(name, owner, now, ttl=5):
    holder, expires = locks.get(name, (None, 0))
    if holder is None or now >= expires:
        locks[name] = (owner, now + ttl)
        return True
    return False
print("工人A 拿鎖：", acquire("結算", "A", 0), "　工人B 拿鎖：", acquire("結算", "B", 1),
      "　A 當機沒釋放，第 6 秒 B 再試：", acquire("結算", "B", 6))
