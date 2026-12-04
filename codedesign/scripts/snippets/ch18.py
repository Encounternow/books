import math

# 一、二分搜尋找出「哪一次提交弄壞的」（git bisect 做的事）
def bisect(first_bad, total):
    good, bad, steps = 0, total, []          # 第 0 次是好的，最後一次是壞的
    while bad - good > 1:
        middle = (good + bad) // 2
        steps.append(middle)
        if middle >= first_bad:
            bad = middle
        else:
            good = middle
    return bad, steps

found, steps = bisect(first_bad=613, total=1000)
print(f"1000 次提交裡找出第 {found} 次是兇手，只檢查了 {len(steps)} 次")
print("   檢查順序：", steps)
print("   一次一次往回找，最多要檢查 1000 次；二分只要", math.ceil(math.log2(1000)), "次")
print("   前提：每一次提交都小，而且都能單獨建置、跑測試")

# 二、小批次：十個功能，每個做兩天
features, days_each = 10, 2
done = [days_each * (i + 1) for i in range(features)]
big_release = [done[-1]] * features          # 全部做完才一起上線
small_release = done                         # 做完一個上線一個
print("一次上線：使用者平均等", sum(big_release) / features, "天才用到")
print("逐個上線：使用者平均等", sum(small_release) / features, "天")
print("第一個功能的回饋：一次上線要等", big_release[0], "天，逐個上線只要", small_release[0], "天")

# 三、分支活得越久，合併越痛
team_commits_per_day = 12
for days in (1, 5, 20):
    print(f"分支開了 {days:2} 天：主線已經多了 {team_commits_per_day * days:3} 次提交要對齊")
