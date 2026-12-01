#!/usr/bin/env python3
"""算出書裡所有例子的數字。改了例子就重跑：python3 scripts/compute_numbers.py"""
import hashlib, hmac, math, random, struct, base64, time, itertools
from collections import Counter
from fractions import Fraction

A = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
def sec(t): print("\n" + "=" * 8, t, "=" * 8)

# ---------------- 第 2 章 凱薩 ----------------
sec("ch2 caesar")
def caesar(s, k):
    return "".join(A[(A.index(c) + k) % 26] if c in A else c for c in s)
print("MEET ME AT THE LIBRARY +3 ->", caesar("MEET ME AT THE LIBRARY", 3))
PUZ2 = "THE KEY IS UNDER THE FLOWER POT"
c2 = caesar(PUZ2, 7)
print("puzzle +7 ->", c2)
for k in range(1, 26):
    print(f"  shift back {k:2d}: {caesar(c2, -k)}")
print("(23+5)%26 =", (23 + 5) % 26, " (2-5)%26 =", (2 - 5) % 26, " (10+5)%12 =", (10 + 5) % 12)
print("ROT13 HELLO ->", caesar("HELLO", 13), "->", caesar(caesar("HELLO", 13), 13))
print("LIBRARY letters -> numbers", [A.index(c) for c in "LIBRARY"])

# ---------------- 第 3 章 替換與頻率 ----------------
sec("ch3 substitution")
f26 = math.factorial(26)
print("26! =", f26, f"= {f26:.3e}")
yrs = f26 / 1e9 / (365.25 * 86400)
print("at 1e9 keys/s: years =", f"{yrs:.3e}", "= 億年", yrs / 1e8)
PLAIN3 = ("THE SECRET MEETING OF THE SCIENCE CLUB WILL BE HELD AFTER SCHOOL ON FRIDAY IN THE OLD "
          "LIBRARY ROOM. PLEASE BRING YOUR NOTEBOOK AND THE THREE CLUES THAT WE FOUND LAST WEEK. "
          "THE TEACHER SAID THAT THE TREASURE IS HIDDEN SOMEWHERE NEAR THE TALLEST TREE BEHIND THE "
          "GATE. I HAVE A NEW IDEA ABOUT THE LAST CLUE. DO NOT TELL ANYONE ELSE ABOUT THIS MESSAGE, "
          "AND REMEMBER TO ENTER THROUGH THE SIDE DOOR SO THAT NOBODY SEES US. WHEN EVERYONE IS "
          "THERE, WE WILL OPEN THE BOX TOGETHER.")
rng = random.Random(20261201)
while True:
    perm = list(A); rng.shuffle(perm)
    if all(a != b for a, b in zip(A, perm)): break
KEY3 = "".join(perm)
print("plain alphabet :", A)
print("cipher alphabet:", KEY3)
enc3 = "".join(KEY3[A.index(c)] if c in A else c for c in PLAIN3)
print("ciphertext:\n", enc3)
letters = [c for c in enc3 if c in A]
print("total letters:", len(letters))
cnt = Counter(letters)
for ch, n in cnt.most_common():
    print(f"  {ch}: {n:3d} {n/len(letters)*100:5.1f}%  (plain {A[KEY3.index(ch)]})")
pc = Counter(c for c in PLAIN3 if c in A)
print("plain top:", pc.most_common(10))
words = enc3.replace(".", "").replace(",", "").split()
print("3-letter words:", Counter(w for w in words if len(w) == 3).most_common(5))
print("1-letter words:", Counter(w for w in words if len(w) == 1).most_common())
print("2-letter words:", Counter(w for w in words if len(w) == 2).most_common(8))
print("doubles:", Counter(a + b for a, b in zip(enc3, enc3[1:]) if a == b and a in A).most_common(6))
print("THE ->", "".join(KEY3[A.index(c)] for c in "THE"))

# ---------------- 第 4 章 維吉尼亞、Enigma、OTP ----------------
sec("ch4 vigenere / enigma / otp")
def vig(s, key, sign=1):
    out, j = [], 0
    for c in s:
        if c in A:
            out.append(A[(A.index(c) + sign * A.index(key[j % len(key)])) % 26]); j += 1
        else:
            out.append(c)
    return "".join(out)
print("MEETATNOON key CAT ->", vig("MEETATNOON", "CAT"))
for p, k in zip("MEETATNOON", "CATCATCATC"):
    print(f"   {p}({A.index(p):2d}) + {k}({A.index(k):2d}) = {(A.index(p)+A.index(k))%26:2d} {A[(A.index(p)+A.index(k))%26]}")
V = "THE CAT AND THE DOG AND THE BIRD"
ev = vig(V, "KEY")
print("kasiski plain :", V); print("kasiski cipher:", ev)
flat = "".join(c for c in ev if c in A)
pl = "".join(c for c in V if c in A)
print("flat plain :", pl); print("flat cipher:", flat)
for L in (3,):
    seen = {}
    for i in range(len(flat) - L + 1):
        seen.setdefault(flat[i:i + L], []).append(i)
    print("repeats:", {k: v for k, v in seen.items() if len(v) > 1})
print("positions of THE in plain:", [i for i in range(len(pl)) if pl.startswith("THE", i)])
plug = math.factorial(26) // (math.factorial(6) * math.factorial(10) * 2 ** 10)
print("enigma plugboard 10 pairs:", plug, " rotor orders:", 5 * 4 * 3, " positions:", 26 ** 3,
      " total:", 60 * 26 ** 3 * plug, f"{60*26**3*plug:.3e}")
# OTP 字母版
def otp_key(c, p): return "".join(A[(A.index(x) - A.index(y)) % 26] for x, y in zip(c, p))
CT = vig("CAT", "XQJ")
print("OTP: CAT + key XQJ ->", CT, "; same ciphertext as DOG with key", otp_key(CT, "DOG"),
      "; as SUN with key", otp_key(CT, "SUN"))
print("26^3 =", 26 ** 3)

# ---------------- 第 5 章 位元、XOR、隨機 ----------------
sec("ch5 bits / xor / random")
for s in ["Hi", "A", "安"]:
    b = s.encode("utf-8")
    print(s, "bytes:", list(b), "bin:", " ".join(f"{x:08b}" for x in b), "hex:", b.hex(), "b64:", base64.b64encode(b).decode())
print("b64 of 'Hello':", base64.b64encode(b"Hello").decode(), " 'secret':", base64.b64encode(b"secret").decode())
m, k = ord("A"), 0b00101010
print(f"A={m:08b} key={k:08b} xor={m^k:08b} ({m^k}, {chr(m^k)!r}) back={(m^k)^k:08b}")
msg, key = b"CAT", bytes([0b01011010, 0b11000011, 0b00111100])
ct = bytes(a ^ b for a, b in zip(msg, key))
print("CAT:", " ".join(f"{x:08b}" for x in msg)); print("key:", " ".join(f"{x:08b}" for x in key))
print("ct :", " ".join(f"{x:08b}" for x in ct), ct.hex())
m1, m2 = b"ATTACK", b"RETIRE"
kk = bytes([0x3A, 0x91, 0x5C, 0xE7, 0x08, 0xB4])
c1 = bytes(a ^ b for a, b in zip(m1, kk)); c2_ = bytes(a ^ b for a, b in zip(m2, kk))
print("two-time pad c1:", c1.hex(), "c2:", c2_.hex(), "c1^c2:", bytes(a ^ b for a, b in zip(c1, c2_)).hex(),
      "m1^m2:", bytes(a ^ b for a, b in zip(m1, m2)).hex())
# 最長連續：100 次擲硬幣，最長同面連續 >= L 的機率（DP）
def p_longest_run_at_least(n, L):
    # 計算沒有長度 >= L 的連續（同面）的序列數
    # 狀態：目前連續長度 1..L-1
    dp = [0] * L
    dp[1] = 2
    for _ in range(n - 1):
        nd = [0] * L
        for r in range(1, L):
            if dp[r]:
                nd[1] += dp[r]            # 換面
                if r + 1 < L: nd[r + 1] += dp[r]
        dp = nd
    return 1 - Fraction(sum(dp), 2 ** n)
for L in (4, 5, 6, 7, 8):
    print(f"P(100 flips longest run >= {L}) = {float(p_longest_run_at_least(100, L)):.4f}")
for n in (8, 16, 32, 64, 128, 256):
    print(f"2^{n} = {2**n} = {2**n:.3e}")

# ---------------- 第 6 章 AES / Feistel ----------------
sec("ch6 block cipher")
print("2^56 =", 2 ** 56, f"{2**56:.2e}", " 2^128 =", f"{2**128:.3e}", " 2^256 =", f"{2**256:.3e}")
y = 365.25 * 86400
print("2^56 at 1e12/s: hours =", 2 ** 56 / 1e12 / 3600)
print("2^128 at 1e12/s: years =", f"{2**128/1e12/y:.3e}", " ratio to universe age 1.38e10:", f"{2**128/1e12/y/1.38e10:.3e}")
SBOX = [0xE, 0x4, 0xD, 0x1, 0x2, 0xF, 0xB, 0x8, 0x3, 0xA, 0x6, 0xC, 0x5, 0x9, 0x0, 0x7]
def feistel(block, keys, trace=False):
    L, R = block >> 4, block & 0xF
    for i, k in enumerate(keys, 1):
        f = SBOX[R ^ k]
        if trace: print(f"   round {i}: L={L:04b} R={R:04b} k={k:04b} R^k={R^k:04b}({R^k}) S={f:04b}({f}) newR=L^S={L^f:04b}")
        L, R = R, L ^ f
    if trace: print(f"   after rounds L={L:04b} R={R:04b}; swap -> {R:04b}{L:04b}")
    return (R << 4) | L   # 最後交換，解密只要把金鑰倒過來
KEYS = [0b1010, 0b0110, 0b1101]
p = 0b01001000  # 'H'
c = feistel(p, KEYS, True)
print(f"plain {p:08b} -> cipher {c:08b} ({c}, hex {c:02x})")
print("decrypt trace:"); d = feistel(c, KEYS[::-1], True); print(f"-> {d:08b} {chr(d)!r}")
p2 = 0b01001001  # 'I'：只差一個位元
c2b = feistel(p2, KEYS)
print(f"plain {p2:08b} -> cipher {c2b:08b}; diff bits {bin(c ^ c2b).count('1')}")
print("SBOX table:", [f"{i:04b}->{s:04b}" for i, s in enumerate(SBOX)])

# ---------------- 第 7 章 雜湊 ----------------
sec("ch7 hash")
def sha(s): return hashlib.sha256(s.encode()).hexdigest()
for s in ["hello", "hellp", "Hello", ""]:
    print(repr(s), sha(s))
a, b = int(sha("hello"), 16), int(sha("hellp"), 16)
print("hello vs hellp differing bits:", bin(a ^ b).count("1"), "of 256")
print("md5 hello:", hashlib.md5(b"hello").hexdigest(), " sha1 hello:", hashlib.sha1(b"hello").hexdigest())
def toy(s): return sum(A.index(c) + 1 for c in s) % 100
for w in ["CAT", "ACT", "DOG", "GOD", "BAD", "DAB"]:
    print("toy", w, toy(w))
def bday(n, d=365):
    p = 1.0
    for i in range(n): p *= (d - i) / d
    return 1 - p
for n in (10, 20, 23, 30, 40, 50, 57, 70):
    print(f"birthday n={n}: {bday(n)*100:.1f}%")
print("pairs among 23:", 23 * 22 // 2)
print("sqrt(65536)=", math.sqrt(65536), " 1.18*sqrt:", 1.1774 * 256)
seen = {}
for i in range(100000):
    h = sha(f"msg{i}")[:4]
    if h in seen:
        print("first 16-bit collision:", f"msg{seen[h]}", f"msg{i}", h, "after", i + 1, "messages"); break
    seen[h] = i
target = sha("msg0")[:4]
for i in range(1, 10 ** 6):
    if sha(f"try{i}")[:4] == target:
        print("second preimage for", target, ": try%d" % i, "after", i, "tries"); break
BLOCK = "小安付給小華 5 元"
for z in (1, 2, 3, 4, 5):
    t0 = time.time()
    for n in itertools.count():
        if sha(f"{BLOCK}|{n}").startswith("0" * z):
            print(f"PoW zeros={z}: nonce={n} hash={sha(f'{BLOCK}|{n}')[:20]}… expected tries {16**z} time {time.time()-t0:.2f}s"); break
salt = "7f3a9c"
print("commit 石頭:", sha("石頭" + salt), " 布:", sha("布" + salt))
print("HMAC key=b'club-secret', msg='今晚七點集合':",
      hmac.new(b"club-secret", "今晚七點集合".encode(), hashlib.sha256).hexdigest())
print("HMAC tampered ('八點'):",
      hmac.new(b"club-secret", "今晚八點集合".encode(), hashlib.sha256).hexdigest())

# ---------------- 第 8 章 密碼 ----------------
sec("ch8 passwords")
rows = [("4 位數字 PIN", 10 ** 4), ("6 位數字", 10 ** 6), ("8 個小寫字母", 26 ** 8),
        ("8 個大小寫+數字", 62 ** 8), ("8 個鍵盤上任意字元", 94 ** 8), ("12 個小寫字母", 26 ** 12),
        ("12 個鍵盤上任意字元", 94 ** 12), ("15 個小寫字母", 26 ** 15),
        ("4 個隨機單字（7776 選）", 7776 ** 4), ("5 個隨機單字", 7776 ** 5), ("6 個隨機單字", 7776 ** 6)]
def human(sec_):
    if sec_ < 1: return "不到 1 秒"
    if sec_ < 60: return f"{sec_:.0f} 秒"
    if sec_ < 3600: return f"{sec_/60:.0f} 分鐘"
    if sec_ < 86400: return f"{sec_/3600:.1f} 小時"
    if sec_ < y: return f"{sec_/86400:.0f} 天"
    yy = sec_ / y
    if yy < 1e4: return f"{yy:.0f} 年"
    if yy < 1e8: return f"{yy/1e4:.0f} 萬年"
    if yy < 1e12: return f"{yy/1e8:.0f} 億年"
    return f"{yy:.1e} 年"
for name, n in rows:
    print(f"{name:20s} N={n:.3e} bits={math.log2(n):5.1f} fast(1e10/s, avg)={human(n/2/1e10):12s} slow(1e4/s, avg)={human(n/2/1e4)}")
print("sha1(password) =", hashlib.sha1(b"password").hexdigest().upper())
# TOTP (RFC 6238 測試向量)
def totp(secret: bytes, t: int, digits=6, step=30):
    counter = struct.pack(">Q", t // step)
    h = hmac.new(secret, counter, hashlib.sha1).digest()
    o = h[-1] & 0x0F
    code = (struct.unpack(">I", h[o:o + 4])[0] & 0x7FFFFFFF) % 10 ** digits
    return str(code).zfill(digits)
S = b"12345678901234567890"
print("base32 secret:", base64.b32encode(S).decode())
for t in (59, 1111111109, 1111111111, 1234567890, 2000000000):
    print(f"TOTP t={t}: 8 digits {totp(S, t, 8)}  6 digits {totp(S, t, 6)}")
t0 = time.time(); [hashlib.sha256(b"x" * 16).digest() for _ in range(200000)]; t1 = time.time() - t0
t0 = time.time(); hashlib.pbkdf2_hmac("sha256", b"password", b"salt", 600_000); t2 = time.time() - t0
print(f"sha256 per call ~ {t1/200000*1e6:.2f} µs ; pbkdf2 600k ~ {t2:.2f} s ; ratio ~ {t2/(t1/200000):.0f}x")

# ---------------- 第 9 章 數論工具 ----------------
sec("ch9 number theory")
def sieve(n):
    s = bytearray([1]) * (n + 1); s[0:2] = b"\0\0"
    for i in range(2, int(n ** .5) + 1):
        if s[i]: s[i * i::i] = bytearray(len(s[i * i::i]))
    return [i for i in range(n + 1) if s[i]]
P = sieve(10 ** 6)
print("primes<=100:", [p for p in P if p <= 100])
for n in (100, 1000, 10 ** 4, 10 ** 5, 10 ** 6):
    c = sum(1 for p in P if p <= n)
    print(f"pi({n}) = {c}  {c/n*100:.1f}%  about 1 in {n/c:.1f}  ln(n)={math.log(n):.1f}")
for bits in (512, 1024, 2048):
    print(f"{bits}-bit: digits {len(str(2**bits))}, ln = {bits*math.log(2):.0f}")
a, b = 1071, 462
while b:
    print(f"  {a} = {a//b} x {b} + {a%b}"); a, b = b, a % b
print("gcd =", a)
a, b = 17, 3120
while b:
    print(f"  {a} = {a//b} x {b} + {a%b}"); a, b = b, a % b
print("inverse 3 mod 26:", pow(3, -1, 26), " 7 mod 20:", pow(7, -1, 20), " 3 mod 20:", pow(3, -1, 20),
      " 17 mod 3120:", pow(17, -1, 3120))
print("5^1,2,4,8 mod 23:", [pow(5, e, 23) for e in (1, 2, 4, 8)], " 5^13 mod 23 =", pow(5, 13, 23), " 16*4*5 =", 16 * 4 * 5, 320 % 23)
print("13 in binary:", bin(13), " 5^13 =", 5 ** 13)
print("7^10 mod 11:", pow(7, 10, 11), [pow(7, e, 11) for e in (1, 2, 4, 8)])
print("fermat: 2^6 mod 7 =", pow(2, 6, 7), " 3^10 mod 11 =", pow(3, 10, 11), " 2^90 mod 91 =", pow(2, 90, 91),
      " 2^560 mod 561 =", pow(2, 560, 561), " 561 =", "3*11*17", " 3^90 mod 91 =", pow(3, 90, 91), "91=7*13")
print("2^10 mod 11 =", pow(2, 10, 11), " 2^14 mod 15 =", pow(2, 14, 15))
# 質因數分解計時
def factor_td(n):
    if n % 2 == 0: return 2, n // 2
    f = 3
    while f * f <= n:
        if n % f == 0: return f, n // f
        f += 2
    return n, 1
def is_probable_prime(n, rounds=20, rng=random.Random(1)):
    if n < 2: return False
    for q in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29):
        if n % q == 0: return n == q
    d, s = n - 1, 0
    while d % 2 == 0: d //= 2; s += 1
    for _ in range(rounds):
        x = pow(rng.randrange(2, n - 1), d, n)
        if x in (1, n - 1): continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1: break
        else: return False
    return True
def next_prime(n):
    n += 1 + (n % 2 == 0) if n % 2 == 0 else 2
    n |= 1
    while not is_probable_prime(n): n += 2
    return n
for digs in (4, 5, 6, 7, 8):
    p_ = next_prime(10 ** (digs - 1) * 3); q_ = next_prime(10 ** (digs - 1) * 7)
    n_ = p_ * q_
    t0 = time.time(); f = factor_td(n_); dt = time.time() - t0
    print(f"factor {n_} ({len(str(n_))} digits) = {f[0]} x {f[1]}  {dt:.3f}s")
big = next_prime(10 ** 299 + random.Random(7).randrange(10 ** 298))
t0 = time.time(); r = is_probable_prime(big); dt = time.time() - t0
print("300-digit prime test:", r, f"{dt*1000:.1f} ms", str(big)[:20], "…")
print("largest known prime digits: 2^136279841-1 ->", int(136279841 * math.log10(2)) + 1)

# ---------------- 第 10 章 難題 ----------------
sec("ch10 hardness")
for n in (10, 20, 30, 40, 50, 60, 80, 100):
    print(f"n={n:3d} n^2={n*n:6d} n^3={n**3:8d} 2^n={2**n:.3e}  2^n at 1e9/s = {human(2**n/1e9)}")
print("2^128 at 1e9/s years:", f"{2**128/1e9/y:.3e}")
NUMS = [81, 132, 217, 268, 354, 409, 477, 563, 618, 745, 836, 921]
TARGET = 81 + 268 + 409 + 618 + 836 + 132
sols = [c for r in range(1, len(NUMS) + 1) for c in itertools.combinations(NUMS, r) if sum(c) == TARGET]
print("subset sum nums:", NUMS, "target:", TARGET, "solutions:", sols, " subsets:", 2 ** len(NUMS))
print("subsets of 30, 60, 100 items:", 2 ** 30, f"{2**60:.2e}", f"{2**100:.2e}")
# 超遞增背包
SI = [2, 3, 7, 14, 30, 57, 120, 251]
print("superincreasing check:", all(SI[i] > sum(SI[:i]) for i in range(1, len(SI))), "sum", sum(SI))
tgt = 2 + 7 + 30 + 120
rem, pick = tgt, []
for v in reversed(SI):
    if v <= rem: pick.append(v); rem -= v
print("target", tgt, "greedy picks", pick, "rem", rem)

# ---------------- 第 11 章 DH ----------------
sec("ch11 DH")
p, g = 23, 5
print("5^x mod 23:", [pow(g, x, p) for x in range(1, 23)])
a_, b_ = 6, 15
Aa, Bb = pow(g, a_, p), pow(g, b_, p)
print("A =", Aa, "B =", Bb, "s =", pow(Bb, a_, p), pow(Aa, b_, p), " 5^90 mod 23 =", pow(5, 90, 23))
print("2^x mod 23:", [pow(2, x, p) for x in range(1, 23)], "(2 is not a generator: order", len(set(pow(2, x, p) for x in range(1, 23))), ")")
# 活動用：p=101, g=2
p2, g2 = 101, 2
print("order of 2 mod 101:", len(set(pow(g2, x, p2) for x in range(1, 101))))
print("p=101 g=2 a=13 b=29: A =", pow(2, 13, 101), "B =", pow(2, 29, 101), "s =", pow(pow(2, 29, 101), 13, 101), pow(pow(2, 13, 101), 29, 101))
# MITM
m_ = 9
M = pow(g, m_, p)
print("MITM: Mallory m=9 M =", M, " Alice-Mallory key:", pow(M, a_, p), pow(Aa, m_, p), " Bob-Mallory key:", pow(M, b_, p), pow(Bb, m_, p))
for pp in (next_prime(10 ** 5), next_prime(10 ** 6), next_prime(10 ** 7)):
    gg = 2; x_secret = pp * 2 // 3
    h = pow(gg, x_secret, pp)
    t0 = time.time(); v = 1; x = 0
    while v != h: v = v * gg % pp; x += 1
    print(f"dlog p={pp}: found x={x} in {time.time()-t0:.2f}s")

# ---------------- 第 12 章 RSA ----------------
sec("ch12 RSA")
p, q, e = 3, 11, 3
n, phi = p * q, (p - 1) * (q - 1); d = pow(e, -1, phi)
print("tiny:", n, phi, e, d, " m=4 c=", pow(4, e, n), " back", pow(pow(4, e, n), d, n), " 4^3 =", 64, " 31^7 =", 31 ** 7)
print("  31^1,2,4 mod 33:", [pow(31, k, 33) for k in (1, 2, 4)], " 7 = 4+2+1 ->", pow(31, 4, 33) * pow(31, 2, 33) * 31 % 33)
for m in range(0, 33): assert pow(pow(m, e, n), d, n) == m
print("  table m->c:", [(m, pow(m, e, n)) for m in (2, 4, 5, 7, 8, 10, 13, 20)])
p, q, e = 59, 71, 17
n, phi = p * q, (p - 1) * (q - 1); d = pow(e, -1, phi)
print("book:", "n", n, "phi", phi, "e", e, "d", d, " e*d =", e * d, "= k*phi+1 with k", (e * d - 1) // phi)
for ch in "HI":
    print("  ", ch, ord(ch), "->", pow(ord(ch), e, n), "->", pow(pow(ord(ch), e, n), d, n))
print("  m=2026 c=", pow(2026, e, n), "back", pow(pow(2026, e, n), d, n))
print("  factor 4189:", factor_td(4189))
print("65537 =", "2^16+1", 2 ** 16 + 1, " 2048-bit digits:", len(str(2 ** 2047)), len(str(2 ** 2048 - 1)), " 3072:", len(str(2 ** 3072 - 1)))
print("euler check phi(33)=20: 2^20 mod 33 =", pow(2, 20, 33), " 5^20 mod 33 =", pow(5, 20, 33), " 4^21 mod 33 =", pow(4, 21, 33))

# ---------------- 第 13 章 簽章 ----------------
sec("ch13 signature")
n, e, d = 33, 3, 7
print("sign h=5: s =", pow(5, d, n), " verify:", pow(pow(5, d, n), e, n), " 5^7 =", 5 ** 7, " 14^3 =", 14 ** 3)
print("tampered h=6 vs s^e:", pow(14, 3, 33))
def toyhash(msg): return int(hashlib.sha256(msg.encode()).hexdigest(), 16) % 33
for mmsg in ["我欠小華 50 元", "我欠小華 500 元"]:
    h = toyhash(mmsg); print("  toy hash of", mmsg, "=", h, " sig =", pow(h, d, n), " verify:", pow(pow(h, d, n), e, n))
n, e, d = 4189, 17, pow(17, -1, 4060)
for mmsg in ["我欠小華 50 元", "我欠小華 500 元"]:
    h = int(hashlib.sha256(mmsg.encode()).hexdigest(), 16) % n
    print("  n=4189 hash", h, "sig", pow(h, d, n), "verify", pow(pow(h, d, n), e, n))

# ---------------- 第 14 章 橢圓曲線、LWE ----------------
sec("ch14 EC / LWE")
Pm, a_c, b_c = 17, 2, 2
def ec_add(P1, P2):
    if P1 is None: return P2
    if P2 is None: return P1
    (x1, y1), (x2, y2) = P1, P2
    if x1 == x2 and (y1 + y2) % Pm == 0: return None
    lam = (3 * x1 * x1 + a_c) * pow(2 * y1, -1, Pm) % Pm if P1 == P2 else (y2 - y1) * pow(x2 - x1, -1, Pm) % Pm
    x3 = (lam * lam - x1 - x2) % Pm
    return x3, (lam * (x1 - x3) - y1) % Pm
pts = [(x, y_) for x in range(Pm) for y_ in range(Pm) if (y_ * y_ - x ** 3 - a_c * x - b_c) % Pm == 0]
print("points on y^2=x^3+2x+2 mod 17:", len(pts), "+ infinity =", len(pts) + 1); print(pts)
G = (5, 1); R = None; mult = {}
for k in range(1, 20):
    R = ec_add(R, G); mult[k] = R; print(f"  {k}G = {R}")
print("squares mod 17:", sorted(set(x * x % 17 for x in range(17))))
print("x=5: x^3+2x+2 =", 5 ** 3 + 12, "mod 17 =", (5 ** 3 + 12) % 17, " x=6:", (6 ** 3 + 14) % 17, " 3^2=", 9, " 14^2 mod17=", 196 % 17)
lam = (3 * 25 + 2) * pow(2, -1, 17) % 17
print("doubling G: 3x^2+a =", 3 * 25 + 2, "mod17 =", 77 % 17, " inv(2y=2) =", pow(2, -1, 17), " lam =", lam, " x3 =", (lam * lam - 10) % 17, " y3 =", (lam * (5 - (lam * lam - 10) % 17) - 1) % 17)
ka, kb = 3, 7
def mul(k, P1):
    R = None
    for _ in range(k): R = ec_add(R, P1)
    return R
print("ECDH: A=3G", mul(3, G), " B=7G", mul(7, G), " shared:", mul(3, mul(7, G)), mul(7, mul(3, G)), " 21 mod 19 =", 21 % 19)
print("2^255-19 digits:", len(str(2 ** 255 - 19)), " value:", 2 ** 255 - 19)
# 玩具 LWE：q=97，秘密 s=(s1,s2)
qL = 97; sL = (23, 58)
rngL = random.Random(42)
rowsL = []
for i in range(6):
    a1, a2 = rngL.randrange(1, qL), rngL.randrange(1, qL)
    e_ = rngL.choice([-2, -1, 0, 1, 2])
    rowsL.append((a1, a2, (a1 * sL[0] + a2 * sL[1]) % qL, (a1 * sL[0] + a2 * sL[1] + e_) % qL, e_))
for r in rowsL: print(f"  a=({r[0]:2d},{r[1]:2d}) exact={r[2]:2d} noisy={r[3]:2d} e={r[4]:+d}")
# 無雜訊：兩式解 s
(a11, a12, b1, _, _), (a21, a22, b2, _, _) = rowsL[0], rowsL[1]
det = (a11 * a22 - a12 * a21) % qL; inv = pow(det, -1, qL)
print("  exact solve:", ((b1 * a22 - a12 * b2) * inv) % qL, ((a11 * b2 - b1 * a21) * inv) % qL, " det", det, "inv", inv)
(_, _, _, n1, _), (_, _, _, n2, _) = rowsL[0], rowsL[1]
print("  noisy 'solve' (wrong):", ((n1 * a22 - a12 * n2) * inv) % qL, ((a11 * n2 - n1 * a21) * inv) % qL)
cands = [(s1, s2) for s1 in range(qL) for s2 in range(qL)
         if all(min((r[3] - r[0] * s1 - r[1] * s2) % qL, (r[0] * s1 + r[1] * s2 - r[3]) % qL) <= 2 for r in rowsL)]
print("  brute force candidates consistent with |e|<=2:", cands, " tried", qL ** 2)
print("  97^2 =", 97 ** 2, " if n=256 unknowns, q=3329: q^n has digits", int(256 * math.log10(3329)) + 1)

# ---------------- 附：RSA 紀錄 ----------------
sec("misc")
for name, bits in [("RSA-100", 330), ("RSA-129", 426), ("RSA-155", 512), ("RSA-768", 768), ("RSA-250", 829), ("RSA-260", 862), ("RSA-896", 896)]:
    print(name, bits, "bits ->", len(str(2 ** bits - 1)), "digits approx")
print("4900 GPU-days =", 4900 / 365.25, "GPU-years")
