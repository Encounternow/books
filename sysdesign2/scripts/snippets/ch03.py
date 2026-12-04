import zlib

PARTITIONS = 3
def partition_of(key):                    # 同一個鍵永遠進同一個分割區
    return zlib.crc32(key.encode()) % PARTITIONS

events = [("小華", "下單"), ("小美", "下單"), ("小華", "付款"), ("小安", "下單"),
          ("小美", "取消"), ("小華", "取餐"), ("小安", "付款"), ("小美", "下單")]

log = {p: [] for p in range(PARTITIONS)}
for key, action in events:
    log[partition_of(key)].append(f"{key}:{action}")
for p, records in log.items():
    print(f"分割區 {p}：{records}")
print("→ 每個人的事件都在同一個分割區裡，而且順序沒有亂；不同人之間則不保證先後")

def assign(consumers):                    # 消費者群組：每個分割區只交給群組裡的一個成員
    plan = {c: [] for c in consumers}
    for p in range(PARTITIONS):
        plan[consumers[p % len(consumers)]].append(p)
    return plan

print("群組有 1 個成員：", assign(["工人A"]))
print("群組有 2 個成員：", assign(["工人A", "工人B"]))
print("群組有 3 個成員：", assign(["工人A", "工人B", "工人C"]))
print("群組有 4 個成員：", assign(["工人A", "工人B", "工人C", "工人D"]), "← 第四個沒事做")

# 落後量（lag）：最新的位置 減 已經處理到的位置
latest = {p: len(r) for p, r in log.items()}
committed = {0: 3, 1: 1, 2: 2}
print("落後量：", {p: latest[p] - committed.get(p, 0) for p in latest})
