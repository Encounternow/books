#!/usr/bin/env python3
"""從各章的「## 名詞表」產生 src/appendix-D.md。改了任何一章的名詞表就重跑。"""
import re, pathlib
src = pathlib.Path(__file__).resolve().parent.parent / "src"
rows, seen = [], {}
for md in sorted(src.glob("[0-9][0-9]-*.md")):
    ch = int(md.name[:2])
    text = md.read_text(encoding="utf-8")
    if "## 名詞表" not in text: continue
    for line in text.split("## 名詞表", 1)[1].splitlines():
        m = re.match(r"\|\s*(.+?)\s*\|\s*(.+?)\s*\|\s*(.+?)\s*\|\s*$", line)
        if not m or m.group(1) in ("中文", "---") or set(m.group(1)) <= set("-: "): continue
        zh, en, desc = m.groups()
        key = en.lower()
        if key in seen: continue          # 同一個英文詞只留第一次出現的那一章
        seen[key] = ch
        rows.append((re.sub(r"[^a-z0-9]", "", key), zh, en, desc, ch))
rows.sort()
out = ["# 附錄 D　名詞對照表", "",
       "依英文字母排序。「章」是第一次詳細介紹的章節。同一個名詞在多章出現時，只列第一次。", "",
       "| 中文 | 英文 | 一句話解釋 | 章 |", "|---|---|---|---|"]
out += [f"| {zh} | {en} | {desc} | {ch} |" for _, zh, en, desc, ch in rows]
(src / "appendix-D.md").write_text("\n".join(out) + "\n", encoding="utf-8")
print("名詞數：", len(rows))
