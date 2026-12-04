# 加權決策矩陣：分數（1 到 5）只是示範，請換成你自己的判斷
criteria = ["團隊已經會", "維運負擔低", "尖峰撐得住", "每月成本低", "全球延遲低", "不容易被綁住"]
weights = [5, 4, 4, 3, 1, 2]                  # 每個準則對「這個系統」有多重要

options = {
    "甲：容器＋受管關聯式資料庫": [5, 3, 4, 3, 2, 4],
    "乙：無伺服器函式＋NoSQL": [2, 5, 5, 4, 3, 1],
    "丙：邊緣平台": [2, 5, 4, 5, 5, 1],
}

def ranking(weights):
    scores = {name: sum(w * s for w, s in zip(weights, marks)) for name, marks in options.items()}
    return sorted(scores.items(), key=lambda x: -x[1])

print("午餐通（使用者都在台灣，團隊熟悉容器和 SQL）")
for name, score in ranking(weights):
    print(f"  {score:>3} 分　{name}")

# 換一個情境：使用者遍布全球，團隊是新成立的，什麼都還沒學
weights2 = [1, 4, 4, 3, 5, 2]
print("換一個情境（使用者遍布全球，團隊沒有包袱）")
for name, score in ranking(weights2):
    print(f"  {score:>3} 分　{name}")
