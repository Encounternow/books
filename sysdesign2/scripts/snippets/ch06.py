import bisect, random, zlib
random.seed(3)

class TinyLSM:
    """迷你 LSM 樹：先寫進記憶體，滿了整批排序後寫成一個不再修改的檔案"""
    def __init__(self, memtable_limit=4):
        self.memtable, self.sstables, self.limit = {}, [], memtable_limit
        self.files_checked = 0

    def put(self, key, value):
        self.memtable[key] = value
        if len(self.memtable) >= self.limit:
            self.sstables.insert(0, sorted(self.memtable.items()))   # 最新的排最前面
            self.memtable = {}

    def get(self, key):
        if key in self.memtable:
            return self.memtable[key]
        for table in self.sstables:           # 從新到舊，一個一個檔案找
            self.files_checked += 1
            i = bisect.bisect_left(table, (key,))
            if i < len(table) and table[i][0] == key:
                return table[i][1]
        return None

    def compact(self):                        # 合併：把所有檔案併成一個，只留每個鍵最新的值
        merged = {}
        for table in reversed(self.sstables):
            merged.update(table)
        self.sstables = [sorted(merged.items())]

db = TinyLSM()
for i in range(40):
    db.put(f"user{random.randrange(12):02d}", f"第{i}次寫入")
print("寫了 40 次，產生", len(db.sstables), "個檔案；記憶體裡還有", len(db.memtable), "筆")
db.get("user05"); db.get("user99")
print("合併前：讀 2 個鍵總共翻了", db.files_checked, "個檔案")
db.compact(); db.files_checked = 0
db.get("user05"); db.get("user99")
print("合併後：剩", len(db.sstables), "個檔案、", len(db.sstables[0]), "筆；讀 2 個鍵只翻了", db.files_checked, "個檔案")

# 布隆過濾器：用很少的記憶體回答「這個檔案裡『一定沒有』這個鍵嗎？」
class Bloom:
    def __init__(self, bits=256, hashes=3):
        self.bits, self.hashes, self.array = bits, hashes, 0
    def _positions(self, key):
        return [zlib.crc32(f"{i}:{key}".encode()) % self.bits for i in range(self.hashes)]
    def add(self, key):
        for p in self._positions(key):
            self.array |= 1 << p
    def might_contain(self, key):
        return all(self.array >> p & 1 for p in self._positions(key))

bloom = Bloom()
for i in range(30):
    bloom.add(f"user{i:02d}")
missed = sum(not bloom.might_contain(f"user{i:02d}") for i in range(30))
false_alarm = sum(bloom.might_contain(f"other{i}") for i in range(1000))
print(f"放進去的 30 個鍵，漏掉 {missed} 個；沒放過的 1,000 個鍵，誤報 {false_alarm} 個（{false_alarm / 10:.1f}%）")
