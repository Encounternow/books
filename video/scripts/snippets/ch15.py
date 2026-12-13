# 節奏：平均每個鏡頭多長

def describe(name, shots):
    total = sum(shots)
    asl = total / len(shots)
    print(f"{name}：{len(shots)} 個鏡頭，共 {total:.1f} 秒，"
          f"平均 {asl:.1f} 秒，每分鐘剪 {len(shots) / total * 60:.0f} 刀")
    for length in shots:
        print("  " + "#" * round(length * 2) + f" {length} 秒")

describe("安靜的段落", [8, 6, 10, 7, 9])
print()
describe("追逐的段落", [2, 1.5, 1, 2, 0.8, 1.2, 1.5, 0.6, 0.6, 3])
print()
describe("每個鏡頭一樣長", [3, 3, 3, 3, 3, 3])
