# -*- coding: utf-8 -*-
# 体检 8 张新卡: 公式内是否残留空格 ($...$ 里任何空白都算).
import sys, os, io, re
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")
sys.path[0:0] = [os.path.dirname(os.path.abspath(__file__))]
sys.path[0:0] = [r"D:\Anki\app_packages", r"D:\Anki\app", r"D:\Anki"]
import anki
anki.__path__.append(r"D:\Anki\app_packages\anki")
from anki.collection import Collection
from cards_gap import CARDS

COL = r"C:\Users\wenje\AppData\Roaming\Anki2\账户 1\collection.anki2"
col = Collection(COL)
byfront = {}
for nid in col.find_notes('deck:"微分几何"'):
    n = col.get_note(nid)
    byfront[n["Front"].strip()] = n
n_bad = 0
for tag, f, b in CARDS:
    n = byfront[f.strip()]
    for side in ("Front", "Back"):
        t = n[side]
        for m in re.findall(r"\$[^$]*\$", t):
            if re.search(r"\s", m):
                n_bad += 1
                print(tag, side, "SPACE:", m[:90])
print("space issues:", n_bad)
sys.stdout.flush()
col.close()
os._exit(0)
