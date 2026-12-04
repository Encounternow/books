import hashlib, bisect

def h(text):                                  # 把任何字串變成一個很大的整數
    return int(hashlib.md5(text.encode()).hexdigest(), 16)

keys = [f"student-{i}" for i in range(10_000)]

# 做法一：除以機器數量取餘數
def mod_owner(key, n):
    return h(key) % n
moved = sum(1 for k in keys if mod_owner(k, 4) != mod_owner(k, 5))
print(f"取餘數：4 台變 5 台，{moved:,} 筆資料要搬家（{moved / len(keys):.0%}）")

# 做法二：一致性雜湊。每台機器在圓環上占很多個位置
def build_ring(nodes, points=100):
    ring = sorted((h(f"{node}#{i}"), node) for node in nodes for i in range(points))
    return [p for p, _ in ring], [n for _, n in ring]

def ring_owner(key, ring):
    positions, owners = ring
    i = bisect.bisect(positions, h(key)) % len(positions)   # 順時針遇到的第一個位置
    return owners[i]

ring4 = build_ring(["A", "B", "C", "D"])
ring5 = build_ring(["A", "B", "C", "D", "E"])
moved = sum(1 for k in keys if ring_owner(k, ring4) != ring_owner(k, ring5))
print(f"一致性雜湊：4 台變 5 台，{moved:,} 筆資料要搬家（{moved / len(keys):.0%}）")

count = {}
for k in keys:
    owner = ring_owner(k, ring5)
    count[owner] = count.get(owner, 0) + 1
print("5 台各自負責的筆數：", dict(sorted(count.items())))
