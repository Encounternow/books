#!/usr/bin/env python3
"""把章節裡每段 ```python 抽出來實際跑一次。用法：python3 scripts/run_code_blocks.py [章節檔名片段]
區塊第一行若有「# 需要網路」或以「# 片段」開頭，只做語法檢查不執行。"""
import re, subprocess, sys, pathlib, tempfile, time
root = pathlib.Path(__file__).resolve().parent.parent / "src"
pat = re.compile(r"```python\n(.*?)```", re.S)
only = next((a for a in sys.argv[1:] if not a.startswith("-")), "")
fail = 0
for md in sorted(root.glob("*.md")):
    if only and only not in md.name: continue
    for i, code in enumerate(pat.findall(md.read_text(encoding="utf-8")), 1):
        tag = f"{md.name} #{i}"
        first = code.split("\n")[0]
        if "# 需要網路" in first or first.startswith("# 片段"):
            try: compile(code, tag, "exec"); print(f"[語法 OK，未執行] {tag}")
            except SyntaxError as e: fail += 1; print(f"[語法錯誤] {tag}: {e}")
            continue
        with tempfile.NamedTemporaryFile("w", suffix=".py", delete=False, encoding="utf-8") as f:
            f.write(code); path = f.name
        t0 = time.time()
        r = subprocess.run([sys.executable, path], capture_output=True, text=True, timeout=300)
        dt = time.time() - t0
        if r.returncode:
            fail += 1; print(f"[失敗] {tag}\n{r.stderr[-800:]}")
        else:
            print(f"[OK {dt:.1f}s] {tag}")
            if "-v" in sys.argv: print(r.stdout[-1500:])
print("失敗數：", fail); sys.exit(1 if fail else 0)
