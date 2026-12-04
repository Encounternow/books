def topic_match(pattern, key):
    """RabbitMQ topic 交換機的比對規則：* 剛好一個字，# 零個或多個字"""
    p, k = pattern.split("."), key.split(".")
    def match(i, j):
        if i == len(p):
            return j == len(k)
        if p[i] == "#":
            return any(match(i + 1, n) for n in range(j, len(k) + 1))
        if j < len(k) and p[i] in ("*", k[j]):
            return match(i + 1, j + 1)
        return False
    return match(0, 0)

bindings = {                              # 佇列：它向交換機登記的綁定鍵
    "台北所有事件": "order.taipei.#",
    "所有的取消": "order.*.cancelled",
    "稽核（全部都要）": "#",
    "高雄新訂單": "order.kaohsiung.created",
}

def route(exchange_type, routing_key):
    if exchange_type == "fanout":         # 不看鍵，每個佇列都給
        return list(bindings)
    if exchange_type == "direct":         # 鍵要一模一樣
        return [q for q, b in bindings.items() if b == routing_key]
    return [q for q, b in bindings.items() if topic_match(b, routing_key)]

for key in ("order.taipei.created", "order.kaohsiung.cancelled", "order.kaohsiung.created", "menu.updated"):
    print(key)
    for kind in ("direct", "topic", "fanout"):
        print(f"   {kind:<7}→ {route(kind, key)}")
