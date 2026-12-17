#!/usr/bin/env python3
"""檢查章節格式與書裡的關鍵數字。有問題會列出來並以非 0 結束。
    python3 scripts/check.py
數字本身由 scripts/calc.py 算出；這裡只確認書裡寫的和算出來的一致。
"""
import pathlib
import re
import sys
import unicodedata

src = pathlib.Path(__file__).resolve().parent.parent / "src"
problems = []


def width(s):
    return sum(2 if unicodedata.east_asian_width(c) in "WF" else 1 for c in s)


HEADS = ["## 本章目標", "## 開場", "## 核心概念", "## 動手做", "## 用工具看看",
         "## 常見錯誤與迷思", "## 想一想", "## 本章小結", "## 名詞表"]
BANNED = ["StyTrix", "stytrix", "Makalot", "聚陽", "水溝"]

for md in sorted(src.glob("*.md")):
    text = md.read_text(encoding="utf-8")
    name = md.name
    for b in BANNED:
        if b in text:
            problems.append(f"{name}: 出現不該放在公開書裡的字「{b}」")
    # 程式碼區塊每行寬度
    in_code = False
    for i, line in enumerate(text.splitlines(), 1):
        if line.startswith("```"):
            in_code = not in_code
            continue
        if in_code and width(line) > 64:
            problems.append(f"{name}:{i} 程式碼區塊超過 64 欄（{width(line)}）")
        if in_code and re.search(r"[┌┐└┘│─├┤┬┴┼]", line):
            problems.append(f"{name}:{i} 用了框線字元")
    if in_code:
        problems.append(f"{name}: 程式碼區塊沒有關閉")
    # details 前後空行
    lines = text.splitlines()
    for i, line in enumerate(lines):
        if line.startswith("<details>"):
            if i == 0 or lines[i - 1].strip() or lines[i + 1].strip():
                problems.append(f"{name}:{i + 1} <details> 前後要空行")
        if line.startswith("</details>"):
            if lines[i - 1].strip() or (i + 1 < len(lines) and lines[i + 1].strip()):
                problems.append(f"{name}:{i + 1} </details> 前後要空行")
    if text.count("<details>") != text.count("</details>"):
        problems.append(f"{name}: details 標籤不成對")

    m = re.match(r"(\d\d)-", name)
    if not m or m.group(1) in ("00", "11"):
        continue
    ch = int(m.group(1))
    # 固定段落與順序
    pos = [text.find(h) for h in HEADS]
    if -1 in pos:
        problems.append(f"{name}: 缺段落 {[h for h, p in zip(HEADS, pos) if p == -1]}")
    elif pos != sorted(pos):
        problems.append(f"{name}: 段落順序不對")
    acts = re.findall(rf"^### 活動 {ch}-\d+：", text, re.M)
    if len(acts) < 2:
        problems.append(f"{name}: 活動少於 2 個")
    for field in ["**材料／工具**", "**步驟**", "**你應該看到／得到**", "**觀察與記錄**"]:
        if text.count(field) < len(acts):
            problems.append(f"{name}: 活動缺欄位 {field}")
    goals = text.split("## 本章目標", 1)[1].split("## ", 1)[0]
    n = len(re.findall(r"^- ", goals, re.M))
    if not 3 <= n <= 5:
        problems.append(f"{name}: 本章目標 {n} 條（要 3–5）")
    think = text.split("## 想一想", 1)[1].split("## 本章小結", 1)[0]
    q = len(re.findall(r"^\d+\. ", think, re.M))
    a = think.count("<details><summary>參考答案</summary>")
    if not 4 <= q <= 6 or q != a:
        problems.append(f"{name}: 想一想 {q} 題、{a} 個答案")
    summ = text.split("## 本章小結", 1)[1].split("## 名詞表", 1)[0]
    n = len(re.findall(r"^- ", summ, re.M))
    if not 5 <= n <= 8:
        problems.append(f"{name}: 本章小結 {n} 條（要 5–8）")
    myths = text.split("## 常見錯誤與迷思", 1)[1].split("## 想一想", 1)[0]
    for line in myths.splitlines():
        if line.startswith("- ") and (not line.startswith("- **「") or line.count(" → ") != 2):
            problems.append(f"{name}: 迷思格式不對：{line[:30]}")

# 名詞表重複
seen = {}
for md in sorted(src.glob("[0-9][0-9]-*.md")):
    text = md.read_text(encoding="utf-8")
    if "## 名詞表" not in text:
        continue
    for line in text.split("## 名詞表", 1)[1].splitlines():
        m = re.match(r"\|\s*(.+?)\s*\|\s*(.+?)\s*\|", line)
        if not m or m.group(1) in ("中文", "---") or set(m.group(1)) <= set("-: "):
            continue
        for key in (m.group(1), m.group(2).lower()):
            if key in seen:
                problems.append(f"{md.name}: 名詞「{key}」和 {seen[key]} 重複")
            seen[key] = md.name

# 關鍵數字（和 scripts/calc.py 的輸出對照）
EXPECT = {
    "01-機器怎麼學.md": ["只答對 5 張", "答對 7 張", "答對 9 張", "10 張全對"],
    "02-猜得準不準.md": ["44.5 ÷ 5 = 8.9", "| 平均誤差 | | | 10 | | 1.2 | | 0.28 |", "40 ÷ 4 = 10", "8 ÷ 4 = 2"],
    "03-加權總分.md": ["7、5、6、4、9、4", "3、2、1、1、2、−1", "5、3、2、1、3、−2", "32 + 54 = 86"],
    "04-一條線的預測.md": ["| 平均誤差 | | | 3.1 | | 0.34 | | 2.9 |", "約 0.602", "約 0.04", "7.5 × 10 + 12 = 87"],
    "05-一點一點調.md": ["5.9375", "第 36 題", "8 → 5 → 6.5 → 5.75 → 6.125", "10 → 2 → 10 → 2 → 10",
                    "12 → −3 → 19.5", "0.364", "大約是 0.593", "0.464", "0.62、0.59、0.617、0.59、0.608"],
    "06-背答案還是真的懂.md": ["17 ÷ 20 = 0.85", "| 會飛就是鳥 | 5 張全對 | 0 張對 |",
                        "| 會飛就是鳥 | 對 2 張 | 對 3 張 |", "| 兩隻腳就是鳥 | 對 4 張 | 5 張全對 |"],
    "07-把東西變成數字.md": ["| 小晴 | 2 | 美術社 |", "| 小安 | 9 | 田徑社 |",
                       "小凱 3、阿哲 3、小宇 5、小晴 5、小安 6、小蓉 6、小美 8、阿倫 8", "0.01 + 6 = 6.01"],
    "08-圖片也是數字.md": ["224 × 224 = 50,176", "150,528", "36,000,000", "| 丙 | 14 | 10 |", "| 甲 | 3 | 13 |",
                      "0 0 6 0 0 5 0", "0 0 3 0 7"],
    "09-猜下一個詞.md": ["| 喜歡 | 吃 4、玩 2、睡覺 1 | 7 |", "42 種句子", "另外 32 種", "大約 35%",
                     "4/10 × 1/4 × 2/3 = 8/120 = 1/15", "37 張"],
    "10-疊很多層.md": ["640 + 20 + 12 = 672", "12 + 4 + 5 = 21", "約 8 萬"],
}
for fname, needles in EXPECT.items():
    text = (src / fname).read_text(encoding="utf-8")
    for s in needles:
        if s not in text:
            problems.append(f"{fname}: 找不到預期的數字「{s}」")

if problems:
    print("\n".join(problems))
    sys.exit(1)
print("檢查通過")
