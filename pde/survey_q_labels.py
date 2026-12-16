# -*- coding: utf-8 -*-
"勘察 PDE 题卡: 正面小问标号 vs 背面逐条标号的配对情况"
import sys, os, re
sys.path[0:0] = [r"D:\Anki\app_packages", r"D:\Anki", r"D:\Anki\app"]
import anki
anki.__path__.append(r"D:\Anki\app_packages\anki")
from anki.collection import Collection
from collections import Counter

COL = r"C:\Users\wenje\AppData\Roaming\Anki2\账户 1\collection.anki2"
CN = "一二三四五六七八九十"
LBL = re.compile(r"^\s*(?:<br><br>)?\s*(?:[-*]\s*)?[（(]\s*([一二三四五六七八九十]+|\d+)\s*[)）]")
col = Collection(COL)

stat = Counter()
detail = []
for cid in col.find_cards('deck:"偏微分方程"'):
    n = col.get_note(col.get_card(cid).nid)
    if not any(t.startswith("pdeq::") for t in n.tags):
        continue
    fl = [m.group(1) for p in n["Front"].split("<br><br>") for m in [LBL.match(p)] if m]
    bl = []
    for p in n["Back"].split("<br><br>"):
        m = re.match(r"^\s*-\s*[（(]\s*([一二三四五六七八九十]+|\d+)\s*[)）]", p)
        if m:
            bl.append(m.group(1))
    key = ("F%d" % len(fl), "B%d" % len(bl), "齐" if fl and fl == bl else "不齐")
    stat[key] += 1
    detail.append((cid, n.id, key, " ".join(sorted(n.tags)), n["Front"][:60]))
print("分布:")
for k, v in sorted(stat.items(), key=lambda x: -x[1]):
    print("  ", k, v)
print("明细(前 25):")
for d in detail[:25]:
    print("  ", d[2], d[3], d[4].replace("<br>", " "))
sys.stdout.flush()
os._exit(0)
