# -*- coding: utf-8 -*-
import sys, os, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cards_new

cards = cards_new.CARDS
print("cards:", len(cards))
errs = []
for i, (tag, f, b) in enumerate(cards):
    for name, s in (("front", f), ("back", b)):
        if s.count("$") % 2 != 0:
            errs.append(f"[{i}] {name} 公式 $ 不成对: {s.count('$')}")
        if "$$" in s:
            errs.append(f"[{i}] {name} 含 $$")
        if "、" in s:
            errs.append(f"[{i}] {name} 含顿号")
        if "`" in s:
            errs.append(f"[{i}] {name} 含反引号")
        # 裸尖括号: 排除 <br> 与 <br><br>
        stripped = re.sub(r"<br\s*/?>", "", s)
        if "<" in stripped or ">" in stripped:
            errs.append(f"[{i}] {name} 含裸尖括号")
        # 单 br 检测
        if "<br>" in s and "<br><br>" not in s:
            errs.append(f"[{i}] {name} 出现单 <br>")
    if not re.match(r"^pde::\d+$", tag):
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
