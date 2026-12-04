# 一、雪花 ID：不用問中央，每台機器自己就能發出「大致照時間排序、絕不重複」的 64 位元編號
EPOCH = 1_700_000_000_000                     # 自訂的起算時間（毫秒）
def snowflake(ms, machine, sequence):
    return (ms - EPOCH) << 22 | machine << 12 | sequence      # 41 位元時間 + 10 位元機器 + 12 位元序號
def parse(id_):
    return (id_ >> 22) + EPOCH, id_ >> 12 & 0x3FF, id_ & 0xFFF

a = snowflake(1_796_000_000_000, machine=7, sequence=0)
b = snowflake(1_796_000_000_000, machine=7, sequence=1)
c = snowflake(1_796_000_000_001, machine=300, sequence=0)
print(a, b, c)
print("拆回來：", parse(c), "　後發的比較大：", a < b < c)
print("每台機器每毫秒可發", 2 ** 12, "個；最多", 2 ** 10, "台；可以用", round(2 ** 41 / 1000 / 86400 / 365), "年")

# 二、動態牆的扇出：推、拉、混合，各要做多少事
users = 10_000_000
followers_normal, celebrities, followers_celebrity = 200, 1_000, 2_000_000
posts_per_day, reads_per_day, following = 2, 20, 200

normal_posts = (users - celebrities) * posts_per_day
celeb_posts = celebrities * posts_per_day
push_writes = normal_posts * followers_normal + celeb_posts * followers_celebrity
pull_reads = users * reads_per_day * following
hybrid_writes = normal_posts * followers_normal
hybrid_reads = users * reads_per_day * 5       # 每次讀動態牆，另外查自己追蹤的 5 位名人
print(f"全部用推：每天寫入信箱 {push_writes / 1e9:.1f} 十億次（其中名人佔 {celeb_posts * followers_celebrity / push_writes:.0%}）")
print(f"全部用拉：每天讀取時要查 {pull_reads / 1e9:.1f} 十億次")
print(f"混合　　：每天寫入 {hybrid_writes / 1e9:.1f} 十億次，讀取時多查 {hybrid_reads / 1e9:.1f} 十億次")
