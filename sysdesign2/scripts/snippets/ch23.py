import hashlib
from collections import Counter

# 一、搜尋建議：字典樹（trie），每個節點記住「經過這裡的熱門查詢」
class Trie:
    def __init__(self):
        self.children, self.top = {}, Counter()
    def add(self, word, count):
        node = self
        for ch in word:
            node = node.children.setdefault(ch, Trie())
            node.top[word] += count
    def suggest(self, prefix, n=3):
        node = self
        for ch in prefix:
            if ch not in node.children:
                return []
            node = node.children[ch]
        return [w for w, _ in node.top.most_common(n)]

trie = Trie()
for word, count in [("雞腿飯", 900), ("雞排", 700), ("雞肉飯", 650), ("雞蛋糕", 120), ("排骨飯", 800), ("排骨酥", 90)]:
    trie.add(word, count)
for prefix in ("雞", "雞腿", "排", "魚"):
    print(f"輸入「{prefix}」→ {trie.suggest(prefix)}")

# 二、網路爬蟲：網址要先整理成同一種寫法，再用指紋判斷抓過沒有
def normalize(url):
    url = url.strip().lower().split("#")[0]
    return url[:-1] if url.endswith("/") else url
seen, queue, fetched = set(), ["https://lunch.example/"], []
links = {
    "https://lunch.example": ["https://lunch.example/menu", "https://LUNCH.example/menu/", "https://lunch.example/about#team"],
    "https://lunch.example/menu": ["https://lunch.example/", "https://lunch.example/menu/chicken"],
    "https://lunch.example/about": ["https://lunch.example/menu"],
    "https://lunch.example/menu/chicken": [],
}
while queue:
    url = normalize(queue.pop(0))
    fingerprint = hashlib.sha1(url.encode()).hexdigest()[:12]
    if fingerprint in seen:
        continue
    seen.add(fingerprint); fetched.append(url)
    queue += links.get(url, [])
print("抓了", len(fetched), "頁：", fetched)

# 三、通知系統：同一件事只通知一次，而且尊重每個人的設定
prefs = {"小華": {"push"}, "小美": {"push", "email"}, "小安": set()}
sent = set()
def notify(event_id, user, channels=("push", "email")):
    out = []
    for ch in channels:
        if ch in prefs[user] and (event_id, user, ch) not in sent:
            sent.add((event_id, user, ch)); out.append(ch)
    return out
for event, user in [("訂單101已出餐", "小華"), ("訂單101已出餐", "小華"), ("訂單102已出餐", "小美"), ("訂單103已出餐", "小安")]:
    print(f"{event} → {user}：{notify(event, user) or '不發送'}")
