# 用一張「誰用到誰」的表，量出耦合
def dependents(graph, target):
    """改了 target，哪些模組可能受影響（直接或間接用到它的）"""
    hit, todo = set(), [target]
    while todo:
        current = todo.pop()
        for module, uses in graph.items():
            if current in uses and module not in hit:
                hit.add(module)
                todo.append(module)
    return hit

def find_cycle(graph):
    def walk(node, path):
        if node in path:
            return path[path.index(node):] + [node]
        for nxt in graph.get(node, []):
            found = walk(nxt, path + [node])
            if found:
                return found
    for start in graph:
        found = walk(start, [])
        if found:
            return found

def report(name, graph):
    print(name)
    for module in graph:
        out = len(graph[module])
        fan_in = sum(module in uses for uses in graph.values())
        print(f"  {module:6} 用到別人 {out} 個　被 {fan_in} 個用到　改它會波及 {len(dependents(graph, module))} 個")
    cycle = find_cycle(graph)
    print("  循環依賴：", " → ".join(cycle) if cycle else "沒有")

# 第一版：每個模組都直接碰別人的內部
before = {
    "訂單": ["菜單", "付款", "通知", "報表"],
    "菜單": ["訂單"],
    "付款": ["訂單", "通知"],
    "通知": ["訂單"],
    "報表": ["訂單", "菜單", "付款"],
}
# 第二版：依賴只往一個方向走，沒有人回頭用「訂單」
after = {
    "訂單": ["菜單", "付款", "通知"],
    "菜單": [],
    "付款": [],
    "通知": [],
    "報表": ["訂單"],
}
report("第一版", before)
report("第二版", after)
