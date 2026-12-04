import bisect, hashlib

def token(text):                              # 把任何字串變成環上的一個位置
    return int(hashlib.md5(text.encode()).hexdigest()[:8], 16)

NODES = ["A", "B", "C", "D", "E"]
RING = sorted((token(f"{n}-{v}"), n) for n in NODES for v in range(64))   # 每台 64 個虛擬節點
TOKENS = [t for t, _ in RING]

def replicas(partition_key, rf=3):
    """從鍵落在環上的位置順時針走，取前 rf 台不同的機器"""
    i = bisect.bisect(TOKENS, token(partition_key)) % len(RING)
    owners = []
    while len(owners) < rf:
        node = RING[i % len(RING)][1]
        if node not in owners:
            owners.append(node)
        i += 1
    return owners

for key in ("聊天室1:2026-12", "聊天室2:2026-12", "聊天室1:2026-11"):
    print(f"分割區鍵 {key:<16} → 存在 {replicas(key)}")

count = {n: 0 for n in NODES}
for i in range(30_000):
    for n in replicas(f"key{i}"):
        count[n] += 1
print("30,000 個鍵、各存 3 份，每台負責：", count)

# 可調的一致性：每次讀寫自己決定要等幾個副本回答
NEED = {"ONE": 1, "QUORUM": 2, "ALL": 3}
def available(level, down):
    ok = 0
    for i in range(2000):
        alive = [n for n in replicas(f"key{i}") if n not in down]
        ok += len(alive) >= NEED[level]
    return ok / 2000

print("　　　　　　　 ONE     QUORUM  ALL")
for down in ([], ["A"], ["A", "B"]):
    row = "  ".join(f"{available(level, down):>6.0%}" for level in NEED)
    print(f"壞掉 {len(down)} 台：  {row}")

# 最後寫入者獲勝：兩個副本的值不同時，留時間戳記比較新的
a = {"value": "雞腿飯", "ts": 1001}
b = {"value": "排骨飯", "ts": 1007}
print("衝突時留下：", max(a, b, key=lambda r: r["ts"])["value"], "（時鐘不準的話，會留錯）")
