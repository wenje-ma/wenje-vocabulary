# -*- coding: utf-8 -*-
"勘察 PDE 题卡(pdeq::*)的题面/思路分段结构"
import sys, os, re
sys.path[0:0] = [r"D:\Anki\app_packages", r"D:\Anki", r"D:\Anki\app"]
import anki
anki.__path__.append(r"D:\Anki\app_packages\anki")
from anki.collection import Collection
from collections import Counter

COL = r"C:\Users\wenje\AppData\Roaming\Anki2\账户 1\collection.anki2"
col = Collection(COL)


def bullets(s):
    parts, out, cur = s.split("<br><br>"), [], None
    for p in parts:
        if p.startswith("- "):
            if cur is not None:
                out.append(cur)
            cur = [p[2:]]
        elif cur is None:
            cur = [p]
        else:
            cur.append(p)
    if cur is not None:
        out.append(cur)
    return ["<br><br>".join(x).strip() for x in out]


pat = Counter()
samples = {}
for cid in col.find_cards('deck:"偏微分方程"'):
    n = col.get_note(col.get_card(cid).nid)
    if not any(t.startswith("pdeq::") for t in n.tags):
        continue
    f, b = bullets(n["Front"]), bullets(n["Back"])
    pat[(len(f), len(b))] += 1
    samples.setdefault((len(f), len(b)), cid)

print("(正面段, 背面段) 分布:", sorted(pat.items(), key=lambda x: -x[1]))
for k, cid in list(samples.items())[:6]:
    n = col.get_note(col.get_card(cid).nid)
    print("=" * 20, k, n.tags)
    for i, p in enumerate(n["Front"].split("<br><br>"), 1):
        print(f"  F{i}: {p[:100]}")
    for i, p in enumerate(n["Back"].split("<br><br>"), 1):
        print(f"  B{i}: {p[:100]}")
sys.stdout.flush()
os._exit(0)
