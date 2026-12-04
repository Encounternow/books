# 一、Geohash：把地球切成格子，附近的地方會有相同的開頭
BASE32 = "0123456789bcdefghjkmnpqrstuvwxyz"
def geohash(lat, lon, length=6):
    lat_range, lon_range = [-90.0, 90.0], [-180.0, 180.0]
    bits, even = [], True
    while len(bits) < length * 5:
        rng, value = (lon_range, lon) if even else (lat_range, lat)
        mid = (rng[0] + rng[1]) / 2
        if value >= mid:
            bits.append(1); rng[0] = mid
        else:
            bits.append(0); rng[1] = mid
        even = not even
    return "".join(BASE32[int("".join(map(str, bits[i:i + 5])), 2)] for i in range(0, len(bits), 5))

places = {"台北車站": (25.0478, 121.5170), "台北 101": (25.0340, 121.5645), "西門町": (25.0422, 121.5081),
          "北門": (25.0494, 121.5103), "台中車站": (24.1369, 120.6869), "高雄車站": (22.6394, 120.3020)}
codes = {name: geohash(*pos) for name, pos in places.items()}
for name, code in codes.items():
    print(f"{name:　<6} {code}")
me = codes["台北車站"]
for length in (2, 4, 5):
    near = [n for n, c in codes.items() if c[:length] == me[:length] and n != "台北車站"]
    print(f"和台北車站前 {length} 碼相同的：{near}")

# 二、複式記帳：每一筆交易都是「一邊減、一邊加」，全部加起來永遠是 0
ledger, done = [], {}
def transfer(key, src, dst, amount):
    if key in done:                               # 冪等鍵：同一個請求重送，回傳上次的結果
        return done[key] + "（重複的請求，沒有再扣一次）"
    balance = sum(e["amount"] for e in ledger if e["account"] == src)
    if balance < amount:
        result = f"{src} 餘額不足"
    else:
        ledger.append({"tx": key, "account": src, "amount": -amount})
        ledger.append({"tx": key, "account": dst, "amount": +amount})
        result = f"{src} → {dst} {amount} 元 成功"
    done[key] = result
    return result

ledger.append({"tx": "儲值", "account": "外部", "amount": -500})
ledger.append({"tx": "儲值", "account": "小美", "amount": +500})
print(transfer("pay-001", "小美", "餐廳", 80))
print(transfer("pay-001", "小美", "餐廳", 80))
print(transfer("pay-002", "小美", "餐廳", 900))
accounts = sorted({e["account"] for e in ledger})
print({a: sum(e["amount"] for e in ledger if e["account"] == a) for a in accounts},
      "　全部相加：", sum(e["amount"] for e in ledger))
