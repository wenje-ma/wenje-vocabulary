# -*- coding: utf-8 -*-
import sys, os, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cards_dgeo_big as cards_new

cards = cards_new.CARDS
print("cards:", len(cards))
errs = []
for i, (tag, f, b) in enumerate(cards):
    for name, s in (("front", f), ("back", b)):
        if s.count("$") % 2 != 0:
            errs.append(f"[{i}] {name} 公式 $ 不成对: {s.count('$')} :: {s[:60]}")
        if "$$" in s:
            errs.append(f"[{i}] {name} 含 $$")
        if "、" in s:
            errs.append(f"[{i}] {name} 含顿号")
        if "`" in s:
            errs.append(f"[{i}] {name} 含反引号")
        stripped = re.sub(r"<br\s*/?>", "", s)
        # 数学环境内的裸尖括号 (不等式/矩阵上下标) 不算 HTML 标签
        stripped = re.sub(r"\$[^\$]*\$", "", stripped)
        if "<" in stripped or ">" in stripped:
            errs.append(f"[{i}] {name} 含裸尖括号 :: {stripped[:60]}")
        if "<br>" in s and "<br><br>" not in s:
            errs.append(f"[{i}] {name} 出现单 <br>")
    if not re.match(r"^dgeo::\d+$", tag):
        errs.append(f"[{i}] tag 格式异常: {tag}")

for t in sorted(set(t for t, _, _ in cards)):
    n = sum(1 for x in cards if x[0] == t)
    print(f"  {t}: {n}")

if errs:
    print("ERRORS:")
    for e in errs:
        print("  ", e)
    sys.exit(1)
print("static check OK")
