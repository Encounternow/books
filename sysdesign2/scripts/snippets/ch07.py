# 迷你 MVCC：每次修改都留下新版本，每筆交易只看得到「它開始那一刻」的世界
versions = {"雞腿飯庫存": [(0, 10)]}        # 每個鍵是一串 (寫入它的交易編號, 值)
committed = {0}
next_txid = 1

class Tx:
    def __init__(self):
        global next_txid
        self.id, self.snapshot = next_txid, set(committed)   # 記下開始時已經確認的交易
        self.writes = {}
        next_txid += 1
    def read(self, key):
        if key in self.writes:
            return self.writes[key]
        visible = [v for txid, v in versions[key] if txid in self.snapshot]
        return visible[-1]
    def write(self, key, value):
        self.writes[key] = value
    def commit(self):
        for key in self.writes:               # 開始之後有別人改過同一筆 → 衝突，放棄
            newest = versions[key][-1][0]
            if newest not in self.snapshot:
                return f"交易 {self.id} 失敗：{key} 已被交易 {newest} 改過，請重試"
        for key, value in self.writes.items():
            versions[key].append((self.id, value))
        committed.add(self.id)
        return f"交易 {self.id} 成功"

report = Tx()                                 # 一筆要跑很久的報表
a, b = Tx(), Tx()                             # 小華和小美同時各買一份
a.write("雞腿飯庫存", a.read("雞腿飯庫存") - 1)
b.write("雞腿飯庫存", b.read("雞腿飯庫存") - 1)   # 兩個人都讀到 10，都想寫 9
print(a.commit())
print(b.commit())
print("報表交易看到的庫存：", report.read("雞腿飯庫存"), "（它開始時的樣子，不受別人影響，也不擋別人）")
print("新開的交易看到的庫存：", Tx().read("雞腿飯庫存"))
retry = Tx()                                  # 小美重試
retry.write("雞腿飯庫存", retry.read("雞腿飯庫存") - 1)
print(retry.commit(), "→ 庫存", Tx().read("雞腿飯庫存"))
print("留下來的版本：", versions["雞腿飯庫存"], "← 舊版本要有人定期清掉")
