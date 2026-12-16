# -*- coding: utf-8 -*-
import sys, os, collections
sys.path[0:0] = [r"D:\Anki\app_packages", r"D:\Anki", r"D:\Anki\app"]
import anki
anki.__path__.append(r"D:\Anki\app_packages\anki")
from anki.collection import Collection

COL = r"C:\Users\wenje\AppData\Roaming\Anki2\账户 1\collection.anki2"
col = Collection(COL)
rows = []
for cid in col.find_cards('deck:"偏微分方程"'):
    c = col.get_card(cid)
    n = col.get_note(c.nid)
    rows.append((c.due, sorted(n.tags)[0], c.queue, c.type, c.nid, n["Front"][:30]))
rows.sort()
cnt = collections.Counter(r[1] for r in rows)
print("总数", len(rows), "due", rows[0][0], "-", rows[-1][0])
for k in sorted(cnt):
    print(k, cnt[k])
bad = [r for i, r in enumerate(rows) if r[0] != i + 1]
print("due 不连续", len(bad))
qt = collections.Counter((r[2], r[3]) for r in rows)
print("队列/类型", dict(qt))
for r in bad[:5]:
    print(r)
col.close()
sys.stdout.flush()
os._exit(0)
