ALPHABET = "0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"   # 62 個符號

def encode(number):                           # 把流水號變成短碼
    if number == 0:
        return ALPHABET[0]
    code = ""
    while number > 0:
        number, remainder = divmod(number, 62)
        code = ALPHABET[remainder] + code
    return code

def decode(code):
    number = 0
    for ch in code:
        number = number * 62 + ALPHABET.index(ch)
    return number

for n in (1, 61, 62, 12345, 1_000_000_000):
    print(n, "→", encode(n), "→", decode(encode(n)))

for length in (5, 6, 7):
    print(f"{length} 個字元的短碼可以表示 {62 ** length:,} 個網址")

# 估算：每天新增 100 萬個短網址，用 10 年
total = 1_000_000 * 365 * 10
print(f"10 年共 {total:,} 個，需要", next(n for n in range(1, 12) if 62 ** n >= total), "個字元")
print(f"每筆 500 位元組，10 年約 {total * 500 / 1e12:.1f} TB")
print(f"讀寫比 100:1 → 平均每秒寫 {1_000_000 / 86400:.0f} 次、讀 {100_000_000 / 86400:,.0f} 次")
