import math, re
from collections import defaultdict, Counter

docs = {
    1: "雞腿飯 便當 今天 特價 雞腿 又大又香",
    2: "排骨飯 便當 附 滷蛋 和 青菜",
    3: "素食 便當 有 青菜 豆腐 和 菇",
    4: "今天 雞腿飯 賣完 了 改 推薦 排骨飯",
    5: "咖哩飯 可以 加 雞腿 或 豬排",
}

# 倒排索引：從「詞」查到「哪些文件有它」
index = defaultdict(dict)
for doc_id, text in docs.items():
    for word, n in Counter(text.split()).items():
        index[word][doc_id] = n
print("倒排索引的一部分：", {w: sorted(index[w]) for w in ("便當", "雞腿", "青菜")})

def search(query):
    scores = Counter()
    for word in query.split():
        postings = index.get(word, {})
        if not postings:
            continue
        idf = math.log(len(docs) / len(postings)) + 1   # 越少文件有的詞越有鑑別力
        for doc_id, tf in postings.items():
            scores[doc_id] += tf * idf
    return [(d, round(s, 2)) for d, s in scores.most_common()]

print("搜尋「雞腿 便當」：", search("雞腿 便當"))
print("搜尋「青菜」：", search("青菜"))

# 向量搜尋：把每樣東西變成一串數字，找「方向最接近」的
menu = {                   # 四個維度：肉、菜、辣、甜
    "雞腿飯": [0.9, 0.2, 0.1, 0.1],
    "排骨飯": [0.9, 0.2, 0.0, 0.2],
    "素食便當": [0.0, 0.9, 0.1, 0.1],
    "麻辣燙": [0.5, 0.5, 0.9, 0.0],
    "紅豆湯": [0.0, 0.1, 0.0, 0.9],
}
def cosine(a, b):
    dot = sum(x * y for x, y in zip(a, b))
    return dot / (math.sqrt(sum(x * x for x in a)) * math.sqrt(sum(y * y for y in b)))

for name in ("雞腿飯", "素食便當"):
    ranked = sorted(((cosine(menu[name], v), other) for other, v in menu.items() if other != name), reverse=True)
    print(f"和「{name}」最像的：", [(o, round(c, 2)) for c, o in ranked[:2]])
