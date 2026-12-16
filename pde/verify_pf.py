# -*- coding: utf-8 -*-
"PDE/FA 收尾自检: 残留格式问题 + 多点卡 + 抽样"
import sys, os, re
sys.path[0:0] = [r"D:\Anki\app_packages", r"D:\Anki\app", r"D:\Anki"]
import anki
anki.__path__.append(r"D:\Anki\app_packages\anki")
from anki.collection import Collection

COL = r"C:\Users\wenje\AppData\Roaming\Anki2\账户 1\collection.anki2"
col = Collection(COL)

for deck in ["偏微分方程", "泛函分析"]:
    bad = dict(single_br=0, dunhao=0, thin=0, angle=0, lead=0, multi=0, newline=0)
    samples = []
    for cid in col.find_cards(f'deck:"{deck}"'):
        n = col.get_note(col.get_card(cid).nid)
        for fld in ("Front", "Back"):
            s = n[fld]
            if re.search(r"<br>", s):
                bad["single_br"] += 1
            if "、" in s:
                bad["dunhao"] += 1
            if "\\," in s:
                bad["thin"] += 1
            if "<" in s.replace("<br>", "") or ">" in s.replace("<br>", ""):
                bad["angle"] += 1
            if s.startswith("<br>") or s.endswith("<br>"):
                bad["lead"] += 1
            if "\n" in s:
                bad["newline"] += 1
        if n["Front"].count("<br><br>- ") >= 1:
            bad["multi"] += 1
            samples.append(n["Front"][:150])
    print(deck, bad, "多点卡样例", len(samples))
    for s in samples[:2]:
        print("   ", s)
sys.stdout.flush()
os._exit(0)
