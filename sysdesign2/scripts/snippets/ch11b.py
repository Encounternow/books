import math
import random

def cosine(a, b):
    dot = sum(x * y for x, y in zip(a, b))
    return dot / (math.sqrt(sum(x * x for x in a)) * math.sqrt(sum(y * y for y in b)))

# 一、手做的「嵌入」：每道菜用六個數字描述（真正的模型會自己學出幾百到幾千個）
#                  辣   雞   牛   素   湯   甜
dishes = {
    "宮保雞丁飯": [0.9, 0.9, 0.0, 0.0, 0.0, 0.1],
    "三杯雞飯":   [0.2, 0.9, 0.0, 0.0, 0.0, 0.3],
    "香菇雞湯":   [0.0, 0.8, 0.0, 0.1, 0.9, 0.0],
    "麻辣牛肉麵": [1.0, 0.0, 0.9, 0.0, 0.8, 0.0],
    "素食便當":   [0.1, 0.0, 0.0, 1.0, 0.0, 0.1],
    "紅豆湯":     [0.0, 0.0, 0.0, 0.6, 0.7, 1.0],
}
query = [0.0, 1.0, 0.0, 0.0, 0.0, 0.0]          # 「不辣的雞肉料理」
ranked = sorted(dishes, key=lambda name: -cosine(query, dishes[name]))
print("最接近「不辣的雞肉料理」：", [(n, round(cosine(query, dishes[n]), 2)) for n in ranked[:3]])

# 二、近似最近鄰（IVF）：先分群，查詢時只看最近的幾群
random.seed(3)
DIM, N, CLUSTERS = 16, 2000, 20
def unit(v):
    norm = math.sqrt(sum(x * x for x in v))
    return [x / norm for x in v]
vectors = [unit([random.gauss(0, 1) for _ in range(DIM)]) for _ in range(N)]
dot = lambda a, b: sum(x * y for x, y in zip(a, b))

centers = random.sample(vectors, CLUSTERS)
for _ in range(4):                               # 簡單的 k-means
    groups = [[] for _ in centers]
    for i, v in enumerate(vectors):
        groups[max(range(CLUSTERS), key=lambda c: dot(v, centers[c]))].append(i)
    centers = [unit([sum(vectors[i][d] for i in g) for d in range(DIM)]) if g else centers[c]
               for c, g in enumerate(groups)]

def exact(q, k=10):
    return set(sorted(range(N), key=lambda i: -dot(q, vectors[i]))[:k])

def ivf(q, nprobe, k=10):
    nearest = sorted(range(CLUSTERS), key=lambda c: -dot(q, centers[c]))[:nprobe]
    candidates = [i for c in nearest for i in groups[c]]
    return set(sorted(candidates, key=lambda i: -dot(q, vectors[i]))[:k]), len(candidates)

queries = [unit([random.gauss(0, 1) for _ in range(DIM)]) for _ in range(40)]
truth = [exact(q) for q in queries]
print(f"全部比對：每次查詢算 {N} 次距離，召回率 100%")
for nprobe in (1, 3, 6, 12):
    results = [ivf(q, nprobe) for q in queries]
    recall = sum(len(found & t) for (found, _), t in zip(results, truth)) / (10 * len(queries))
    work = sum(count for _, count in results) / len(queries)
    print(f"只看最近 {nprobe:2} 群：平均算 {work:5.0f} 次距離，召回率 {recall:.0%}")

# 三、混合搜尋：把關鍵字排名和向量排名用「倒數排名融合」合在一起
keyword_rank = ["A-102 型號說明", "退貨規定", "保固條款"]              # 關鍵字搜尋的結果
vector_rank = ["保固條款", "維修流程", "A-102 型號說明"]              # 向量搜尋的結果
def rrf(rankings, k=60):
    scores = {}
    for ranking in rankings:
        for position, doc in enumerate(ranking, start=1):
            scores[doc] = scores.get(doc, 0) + 1 / (k + position)
    return sorted(scores, key=lambda d: -scores[d])
print("融合後的排名：", rrf([keyword_rank, vector_rank]))

# 四、切段：固定長度，相鄰兩段重疊一部分，避免一句話被切成兩半後兩邊都找不到
def chunk(text, size, overlap):
    step = size - overlap
    return [text[i:i + size] for i in range(0, max(len(text) - overlap, 1), step)]
rule = "訂餐時間為上午七點到十點。十點之後不能修改訂單。九點前取消可以全額退款。"
for piece in chunk(rule, size=16, overlap=4):
    print("  段落：", piece)

# 五、要多少記憶體
for count, dim in [(100_000, 768), (1_000_000, 1536), (100_000_000, 1536)]:
    gb = count * dim * 4 / 1024 ** 3
    print(f"{count:>11,} 個 {dim} 維的向量：原始資料約 {gb:7.1f} GB（半精度 {gb / 2:.1f} GB）")
