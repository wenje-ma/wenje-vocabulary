# -*- coding: utf-8 -*-
import sys, os, re, importlib.util
sys.path.insert(0, r"D:\Documents\wenje-anki\dgeo")
spec = importlib.util.spec_from_file_location("orig", r"D:\Documents\wenje-anki\dgeo\cards_dgeo_orig.py")
orig = importlib.util.module_from_spec(spec); spec.loader.exec_module(orig)
cards = orig.CARDS
print("cards:", len(cards))
errs=[]
for i,(tag,f,b) in enumerate(cards):
    for nm,s in (("f",f),("b",b)):
        if s.count("$")%2: errs.append(f"[{i}] $ 不成对 {nm}")
        if "、" in s: errs.append(f"[{i}] 顿号 {nm}")
        st=re.sub(r"<br\s*/?>","",re.sub(r"\$[^\$]*\$","",s))
        if "<" in st or ">" in st: errs.append(f"[{i}] 尖括号 {nm} :: {st[:40]}")
    if not re.match(r"^dgeo::\d+$", tag): errs.append(f"[{i}] tag {tag}")
# 每条小节都应以 "- " 起头
for tag,f,b in cards:
    for seg in f.split("<br><br>"):
        if not seg.startswith("- "): errs.append(f"front 小节非 -: {seg[:30]}")
    for seg in b.split("<br><br>"):
        if not seg.startswith("- "): errs.append(f"back 小节非 -: {seg[:30]}")
print("errs:", len(errs))
for e in errs[:20]: print(" ", e)
print("--- 样例 dgeo::1 正面 ---")
print(cards[0][1][:300])
