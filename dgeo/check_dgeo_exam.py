# -*- coding: utf-8 -*-
import sys, os, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cards_dgeo_exam as cards_new

cards = cards_new.CARDS
print("cards:", len(cards))
errs = []
for i, (tag, f, b) in enumerate(cards):
    for name, s in (("front", f), ("back", b)):
        if s.count("$") % 2 != 0:
            errs.append(f"[{i}] {name} $ 不成对: {s.count('$')} :: {s[:60]}")
        if "$$" in s: errs.append(f"[{i}] {name} 含 $$")
        if "、" in s: errs.append(f"[{i}] {name} 顿号")
        if "`" in s: errs.append(f"[{i}] {name} 反引号")
        if "\\boldsymbol" in s: errs.append(f"[{i}] {name} 含 \\boldsymbol")
        stripped = re.sub(r"<br\s*/?>", "", re.sub(r"\$[^\$]*\$", "", s))
        if "<" in stripped or ">" in stripped:
            errs.append(f"[{i}] {name} 裸尖括号 :: {stripped[:60]}")
        if "<br>" in s and "<br><br>" not in s:
            errs.append(f"[{i}] {name} 单 <br>")
    if not re.match(r"^dgq::exam202[45]$", tag):
        errs.append(f"[{i}] tag 异常: {tag}")

from collections import Counter
c = Counter(t for t, _, _ in cards)
for t in sorted(c): print(f"  {t}: {c[t]}")
lens = [len(b) for _, _, b in cards]
print("back len min/avg/max:", min(lens), sum(lens)//len(lens), max(lens))

if errs:
    print("ERRORS:")
    for e in errs: print("  ", e)
    sys.exit(1)
print("static check OK")
