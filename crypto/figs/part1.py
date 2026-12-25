#!/usr/bin/env python3
"""《密碼學》的圖。用法：python3 crypto/figs/part1.py [--apply]"""
import sys, pathlib, math
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / 'tools'))
from figlib import *

SOFT, SKY, PINK, MINT, LILAC, GREYF = '#fff8c5', '#ddf4ff', '#ffd8d3', '#dafbe1', '#ecdcff', '#f6f8fa'
B = 'crypto'

ch = Chapter(B, '01-資訊安全在保護什麼')
D = Dia(540, 210, 13)
D.box(20, 20, 90, 44, 'Alice', fill=SKY, bold=True).box(430, 20, 90, 44, 'Bob', fill=SKY, bold=True).line([(112, 42), (428, 42)], INK, 2.5, arrow='end').text(270, 32, '訊息', bold=True)
D.line([(200, 44), (200, 96)], GREY, 1.8, '5 4', arrow='end').box(110, 98, 180, 60, 'Eve\n在旁邊抄一份', fill=SOFT).text(200, 178, '被動攻擊 → 破壞機密性', ORANGE, 12)
D.line([(380, 44), (380, 96)], RED, 2, arrow='end').box(300, 98, 220, 60, 'Mallory\n攔下來、改掉，再假裝是 Alice 送出', fill=PINK, fs=12).text(410, 178, '主動攻擊 → 破壞完整性、身分驗證', RED, 12)
ch.rep(1, D.save('01-eve-mallory', 'Alice 傳訊息給 Bob，路上有兩種敵人。Eve 只在旁邊抄一份，是被動攻擊，破壞的是機密性。Mallory 會把訊息攔下來、改掉，再假裝是 Alice 送出去，是主動攻擊，破壞的是完整性和身分驗證'))
ch.save()

ch = Chapter(B, '02-凱薩密碼與時鐘算術')
ch.rep(6, flowh('02-rot13', 'HELLO 做一次 ROT13 變成 URYYB，再做一次 ROT13 又變回 HELLO', ['HELLO', 'URYYB', 'HELLO'], cols=[MINT, PINK, MINT], bh=40, w=420) + '\n\n兩個箭頭都是 ROT13：加密和解密是同一個動作。')
ch.sub('### 把字母變成數字', LAB('caesar') + '\n\n### 把字母變成數字')
ch.save()

ch = Chapter(B, '03-替換密碼與頻率分析')
ch.sub('### 替換密碼的致命傷', LAB('freq') + '\n\n### 替換密碼的致命傷')
ch.save()

ch = Chapter(B, '05-位元XOR與隨機')
D = Dia(540, 240, 13)
D.box(170, 10, 200, 34, '短金鑰（256 位元）', fill=SOFT, bold=True).arrow(270, 46, 270, 62, INK, 2).box(150, 64, 240, 34, '密碼學安全的亂數產生器', fill=SKY).arrow(270, 100, 270, 116, INK, 2)
for i, (lab, bits, c) in enumerate((('金鑰流', '10110100 01101001 11100010 …', LILAC), ('明文', '01000011 01000001 01010100 …', MINT), ('密文', '11110111 00101000 10110110 …', PINK))):
    y = 118 + i * 42
    D.box(110, y, 380, 30, r=4, fill=c).text(100, y + 20, lab, anchor='end', bold=True).raw(f'<text x="300" y="{y + 21}" font-size="15" text-anchor="middle" font-family="ui-monospace,Menlo,monospace">{bits}</text>')
D.text(28, 164, '⊕', fs=20, bold=True).text(28, 206, '＝', fs=18, bold=True)
ch.rep(11, D.save('05-stream', '串流加密：用一把 256 位元的短金鑰餵進密碼學安全的亂數產生器，產生一長串金鑰流；金鑰流和明文逐位元做 XOR，得到密文') + '\n\n' + LAB('xor'))
ch.save()

ch = Chapter(B, '07-雜湊函數')
ch.sub('### 兩個退休的前輩', LAB('birthday') + '\n\n### 兩個退休的前輩')
ch.save()

ch = Chapter(B, '09-質數與模運算工具箱')
D = Dia(480, 130, 14)
D.box(20, 40, 110, 50, 'p, q', fill=SKY, fs=18, bold=True).box(330, 40, 130, 50, 'n = p × q', fill=SOFT, fs=16, bold=True)
D.arrow(134, 54, 326, 54, GREEN, 3).text(230, 42, '相乘：一瞬間', GREEN, bold=True).line([(326, 78), (134, 78)], RED, 2.5, '7 5', arrow='end').text(230, 100, '分解：做不到', RED, bold=True)
ch.rep(9, D.save('09-oneway', '相乘和分解是一條單行道：知道 p 和 q，相乘得到 n 一瞬間就好；但只知道 n，要分解回 p 和 q 做不到'))
ch.save()

ch = Chapter(B, '10-單向函數與數學難題')
D = Dia(520, 230, 13)
D.box(10, 10, 500, 210, r=16, fill=SOFT).text(30, 36, 'NP：答案很快能檢查', anchor='start', bold=True, fs=15)
D.box(30, 54, 210, 150, r=12, fill=MINT).text(135, 80, 'P：很快能解出來', bold=True).text(135, 112, '排序、最大公因數、', fs=12).text(135, 130, '質數檢驗……', fs=12)
D.text(375, 80, '還不知道能不能很快解出來', bold=True, fs=12).text(375, 112, '數獨、子集和、行程規劃、', fs=12).text(375, 130, '因數分解……', fs=12).text(375, 176, '這一塊其實是不是空的？', RED, 12).text(375, 194, '（就是 P 對 NP 問題）', RED, 11)
ch.rep(1, D.save('10-pnp', 'P 和 NP 的關係：NP 是答案很快能檢查的問題，P 是很快能解出來的問題，P 整個在 NP 裡面。P 裡有排序、最大公因數、質數檢驗；NP 裡還不知道能不能很快解出來的有數獨、子集和、行程規劃、因數分解。這一塊是不是其實是空的，就是 P 對 NP 問題'))
ch.save()

ch = Chapter(B, '11-金鑰交換DiffieHellman')
D = Dia(540, 250, 13)
xs = [70, 270, 470]
for x, t, c in zip(xs, ('Alice', 'Mallory', 'Bob'), (SKY, PINK, SKY)):
    D.box(x - 50, 10, 100, 34, t, fill=c, bold=True).line([(x, 44), (x, 200)], '#d0d7de', 2.5)
for y, a, b_, t, c in ((70, 0, 1, 'A = 8', INK), (100, 1, 2, 'M = 11', RED), (140, 2, 1, 'B = 19', INK), (170, 1, 0, 'M = 11', RED)):
    x1, x2 = xs[a], xs[b_]
    D.line([(x1 + (6 if x2 > x1 else -6), y), (x2 - (6 if x2 > x1 else -6), y)], c, 2.2, arrow='end').text((x1 + x2) / 2, y - 7, t, c, bold=True)
D.text(70, 226, '算出 9', BLUE, bold=True).text(270, 226, '兩把都有', RED, bold=True).text(470, 226, '算出 10', BLUE, bold=True).text(270, 244, 'Alice 和 Bob 都以為自己在跟對方交換', GREY, 12)
ch.rep(9, D.save('11-mitm', '中間人攻擊：Alice 送出 A 等於 8，被 Mallory 攔下，Mallory 把自己的 M 等於 11 送給 Bob；Bob 回 B 等於 19，也被攔下，Mallory 再把 M 等於 11 送給 Alice。結果 Alice 算出 9，Bob 算出 10，Mallory 兩把金鑰都有，而 Alice 和 Bob 都以為自己在跟對方交換'))
ch.sub('Eve 聽到了 p = 23、g = 5、A = 8、B = 19。', LAB('dh') + '\n\nEve 聽到了 p = 23、g = 5、A = 8、B = 19。')
ch.save()

ch = Chapter(B, '12-RSA公開金鑰')
ch.rep(9, arch('12-break', '破解 RSA 的路：知道 n 之後要先做因數分解，這一步困難；分解出 p 和 q 之後，相減相乘就得到 φ，容易；再求反元素得到 d，也容易；有了 d 就能解開所有密文。整條路只有第一步是難的', [N('知道 n', SOFT, e='因數分解（困難）'), N('知道 p 和 q', SKY, e='相減相乘（容易）'), N('知道 φ', SKY, e='求反元素（容易）'), N('知道 d → 解開所有密文', PINK, bold=True)], w=380))
ch.save()

ch = Chapter(B, '13-數位簽章與憑證')
ch.rep(6, arch('13-chain', '憑證鏈一層一層往上：最上面是根憑證，自己簽自己，公鑰預先裝在作業系統和瀏覽器裡；根憑證簽發中繼憑證；中繼憑證簽發網站憑證，網站憑證裡有網站的公鑰', [N('根憑證（Root CA）\n自己簽自己；公鑰預先裝在作業系統和瀏覽器裡', SOFT, e='簽', bold=True), N('中繼憑證（Intermediate CA）\n由根憑證機構簽發', SKY, e='簽'), N('網站憑證\n由中繼憑證機構簽發，裡面有網站的公鑰', MINT)], w=460))
ch.save()

ch = Chapter(B, '15-HTTPS與TLS')
D = Dia(600, 230, 12)
def hop(y, names, enc):
    x = 20
    for i, n in enumerate(names):
        w = 86 if len(n) < 6 else 104
        D.box(x, y, w, 34, n, fill=SOFT if i == 0 else (MINT if n == 'VPN 業者' else GREYF))
        if i < len(names) - 1:
            D.line([(x + w, y + 17), (x + w + 22, y + 17)], GREEN if i < enc else INK, 5 if i < enc else 2)
        x += w + 22
D.text(20, 20, '沒有 VPN', anchor='start', bold=True, fs=14); hop(30, ['你', '咖啡店 Wi‑Fi', '電信業者', '網站'], 0)
D.text(20, 86, '咖啡店和電信業者：看得到你連了哪些網域', RED, 12, 'start')
D.text(20, 126, '有 VPN（綠色粗線是加密通道）', anchor='start', bold=True, fs=14); hop(136, ['你', '咖啡店 Wi‑Fi', '電信業者', 'VPN 業者', '網站'], 3)
D.text(20, 192, '咖啡店和電信業者：只看得到你連到 VPN', GREEN, 12, 'start').text(20, 212, 'VPN 業者：看得到你連了哪些網域', RED, 12, 'start')
ch.rep(3, D.save('15-vpn', '有沒有 VPN 的差別。沒有 VPN：你經過咖啡店 Wi-Fi、電信業者到網站，咖啡店和電信業者看得到你連了哪些網域。有 VPN：你到 VPN 業者之間是一條加密通道，咖啡店和電信業者只看得到你連到 VPN；但 VPN 業者看得到你連了哪些網域'))
ch.save()

ch = Chapter(B, '16-社交工程與釣魚')
D = Dia(560, 110, 13)
x = 16
for t, lab, c in (('https://', '協定', GREYF), ('www.bank.example', '主機名稱（最重要）', PINK), ('/login/reset', '路徑', SKY), ('?id=42', '參數', SOFT)):
    w = len(t) * 10.4 + 18
    D.box(x, 20, w, 40, r=4, fill=c).raw(f'<text x="{x + w/2}" y="46" font-size="17" text-anchor="middle" font-family="ui-monospace,Menlo,monospace">{t}</text>').text(x + w / 2, 84, lab, RED if '最' in lab else GREY, 12, bold='最' in lab)
    x += w + 4
ch.rep(2, D.save('16-url', '一個網址拆成四段：https 冒號斜線斜線是協定；www.bank.example 是主機名稱，判斷真假最重要的一段；/login/reset 是路徑；問號後面的 id 等於 42 是參數'))
ch.save()

ch = Chapter(B, '17-裝置安全更新與備份')
ch.rep(1, arch('17-life', '漏洞的一生：有人發現漏洞。好人發現會通知廠商，廠商修好後發布更新；壞人發現會偷偷利用，這時叫零時差漏洞，直到被察覺、廠商修好、發布更新。更新一發布，修補的內容也同時公開了；攻擊者研究修補內容，反推漏洞在哪裡；接著開始大量攻擊還沒更新的裝置', [N('有人發現漏洞', SOFT, br=[('好人發現', '通知廠商 → 廠商修好 → 發布更新', MINT), ('壞人發現', '偷偷利用（「零時差漏洞」）\n直到被察覺 → 廠商修好 → 發布更新', PINK)]), N('更新發布（修補內容同時也公開了）', SKY, bold=True), N('攻擊者研究修補內容，反推漏洞在哪裡', GREYF), N('開始大量攻擊「還沒更新」的裝置', PINK, bold=True)], w=620, mw=260))
ch.save()
