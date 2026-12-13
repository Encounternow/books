# 後製在做什麼：把每個像素的亮度，照一條規則換成新的亮度
def curve(value, shadows=0.0, highlights=0.0, contrast=0.0):
    x = value / 255
    x = x + shadows * (1 - x) ** 3                  # 拉亮暗部：越暗的地方動越多
    x = x - highlights * x ** 3                     # 壓暗亮部
    x = 0.5 + (x - 0.5) * (1 + contrast)            # 對比：以中間為支點拉開
    return max(0, min(255, round(x * 255)))

tones = [5, 30, 64, 128, 192, 225, 250]
print("原本的亮度：      ", tones)
print("拉亮暗部：        ", [curve(t, shadows=0.3) for t in tones])
print("壓暗亮部：        ", [curve(t, highlights=0.2) for t in tones])
print("加對比：          ", [curve(t, contrast=0.4) for t in tones])
print("對比加到很大：    ", [curve(t, contrast=1.5) for t in tones], "← 兩頭都撞到底，細節沒了")

# 為什麼要拍 RAW：同樣把很暗的地方拉亮四倍
def recover(levels_available, dark_fraction=0.02):
    """暗部只佔全部亮度範圍的 2%。裡面本來有幾階可以分？"""
    return max(1, int(levels_available * dark_fraction))
for name, bits in [("JPEG（8 位元）", 8), ("RAW（14 位元）", 14)]:
    steps = recover(2 ** bits)
    print(f"{name}：最暗的 2% 裡有 {steps} 階。拉亮之後{'會出現一塊一塊的色帶' if steps < 20 else '還是平順的'}")

# 銳化其實是加強邊緣兩側的對比，沒有讓照片「更清楚」
edge = [100, 100, 100, 160, 160, 160]
def sharpen(row, amount):
    out = []
    for i, v in enumerate(row):
        left, right = row[max(i - 1, 0)], row[min(i + 1, len(row) - 1)]
        out.append(round(v + amount * (2 * v - left - right)))
    return out
print("一條邊緣：  ", edge)
print("適度銳化：  ", sharpen(edge, 0.5))
print("銳化過頭：  ", sharpen(edge, 2.0), "← 邊緣旁邊出現不該有的亮線和暗線")
