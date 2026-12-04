import math

# 一、訊息怎麼存：分割區鍵 =（頻道, 時間桶），桶內依訊息編號排序
BUCKET_MS = 10 * 24 * 3600 * 1000              # 每 10 天一桶
EPOCH = 1_700_000_000_000
def bucket_of(message_id):
    return ((message_id >> 22) + EPOCH) // BUCKET_MS       # 訊息編號是雪花 ID，裡面就有時間

store = {}                                     # (頻道, 桶) → 排好序的訊息
def save(channel, message_id, text):
    store.setdefault((channel, bucket_of(message_id)), []).append((message_id, text))

def make_id(day, seq):                         # 第幾天的第幾則
    return (1_796_000_000_000 + day * 86_400_000 - EPOCH) << 22 | seq

for day in range(0, 25):
    for seq in range(3):
        save("午餐討論", make_id(day, seq), f"第{day}天第{seq}則")
print("「午餐討論」被分成", len(store), "個分割區，每個有", [len(v) for v in store.values()], "則")

def latest(channel, newest_id, limit):         # 讀最新的 N 則：從最新的桶往回找，通常一桶就夠
    out, b, touched = [], bucket_of(newest_id), 0
    while len(out) < limit and b >= 0 and touched < 5:
        out = store.get((channel, b), []) [-(limit - len(out)):] + out
        b -= 1; touched += 1
    return out, touched
msgs, touched = latest("午餐討論", make_id(24, 2), 5)
print("最新 5 則：", [t for _, t in msgs], "　只讀了", touched, "個分割區")

# 二、送出去：一則訊息要通知多少條連線？
def fanout(members, online_ratio, devices):
    return math.ceil(members * online_ratio * devices)
for name, members in (("兩人私訊", 2), ("班級群組", 30), ("大型社群頻道", 500_000)):
    print(f"{name}：{members:,} 人 → 一則訊息要推給約 {fanout(members, 0.3, 1.5):,} 條連線")

# 三、斷線重連：用戶端說「我收到編號多少為止」，伺服器補上之後的
server = [m for v in store.values() for m in v]
last_seen = make_id(23, 1)
print("重連後補發：", [t for i, t in sorted(server) if i > last_seen])
