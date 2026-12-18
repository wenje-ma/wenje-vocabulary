# -*- coding: utf-8 -*-
import sys, os, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cards_fa_ch3

cards = cards_fa_ch3.CARDS
print("cards:", len(cards))
errs = []
BAD = ["\\,", "\\boldsymbol", "\\langle", "\\rangle", "\\dfrac", "\\tfrac",
       "\\qquad", "\\epsilon", "\\phi", "\\lfloor", "\\rfloor", "\\lvert", "\\rvert",
       "\\lVert", "\\rVert", "\\mathbf", "\\overline", "\\hat", "\\tilde"]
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
        # 矩阵行分隔 \\ 豁免: 剥掉 pmatrix 块再查双反斜杠
        stripped_m = re.sub(r"\\begin\{pmatrix\}.*?\\end\{pmatrix\}", "", s)
        if re.search(r"\\\\", stripped_m):
            errs.append(f"[{i}] {name} 含双反斜杠")
        stripped = s.replace("<br><br>", "")
        if "<" in stripped.replace("&lt;", "").replace("&gt;", "").replace("&amp;", "") or \
           ">" in stripped.replace("&lt;", "").replace("&gt;", "").replace("&amp;", ""):
            errs.append(f"[{i}] {name} 含裸尖括号")
        if "<br>" in s and "<br><br>" not in s:
            errs.append(f"[{i}] {name} 出现单 <br>")
        for bad in BAD:
            if bad in s:
                errs.append(f"[{i}] {name} 含禁项 {bad}")
        if re.search(r"\\big(?![a-z])", s):
            errs.append(f"[{i}] {name} 含尺寸命令 \\big")
    if not re.match(r"^faq::kp3\.\d+$", tag):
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
