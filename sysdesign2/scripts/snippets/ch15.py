import random
random.seed(6)

# Kubernetes 的核心：你只說「我要什麼」，控制器不斷比較「想要的」和「實際的」，把差距補上
desired = {"replicas": 3, "image": "lunch:v1"}
pods = []
next_id = 1

def reconcile():
    global next_id
    actions = []
    for pod in [p for p in pods if not p["healthy"]]:          # 壞掉的：刪掉
        pods.remove(pod); actions.append(f"刪除 {pod['name']}（不健康）")
    for pod in [p for p in pods if p["image"] != desired["image"]][:1]:   # 版本不對的：一次只換一個
        pods.remove(pod); actions.append(f"汰換 {pod['name']}（{pod['image']}）")
    while len(pods) < desired["replicas"]:                      # 不夠：補
        pods.append({"name": f"pod-{next_id}", "image": desired["image"], "healthy": True})
        actions.append(f"建立 pod-{next_id}（{desired['image']}）"); next_id += 1
    while len(pods) > desired["replicas"]:                      # 太多：減
        actions.append(f"移除 {pods.pop()['name']}")
    return actions or ["沒事，實際狀態和期望一致"]

def show(title):
    print(f"{title}")
    for line in reconcile():
        print("   ", line)
    print("    現況：", [(p["name"], p["image"]) for p in pods])

show("一開始：期望 3 個副本")
pods[1]["healthy"] = False
show("pod-2 當掉了")
desired["replicas"] = 5
show("流量變大：把期望改成 5")
desired["image"] = "lunch:v2"
for step in range(1, 6):
    show(f"發布新版本，第 {step} 輪（滾動更新）")
