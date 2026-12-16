# -*- coding: utf-8 -*-
"把顿号换成 ', ', 把非 <br> 的裸尖括号转成实体. 默认 dry-run, FIX-PDE 标记才落库."
import sys, os, re
sys.path[0:0] = [r"D:\Anki\app_packages", r"D:\Anki", r"D:\Anki\app"]
import anki
anki.__path__.append(r"D:\Anki\app_packages\anki")
from anki.collection import Collection

COL = r"C:\Users\wenje\AppData\Roaming\Anki2\账户 1\collection.anki2"
DECK = "偏微分方程"
HERE = os.path.dirname(os.path.abspath(__file__))
APPLY = os.path.exists(os.path.join(HERE, "FIX-PDE"))
ANG = re.compile(r"<(?!br>)")

col = Collection(COL)
n0 = col.get_note(col.get_card(col.find_cards('deck:"%s"' % DECK)[0]).nid)
model = n0.note_type()
names = [f["name"] for f in model["flds"]]

changed = []
seen = set()
for cid in col.find_cards('deck:"%s"' % DECK):
    n = col.get_note(col.get_card(cid).nid)
    if n.id in seen:
        continue
    seen.add(n.id)
    old = [n[f] for f in names]

    def clean(o):
        o = o.replace("、", ", ")
        o = o.replace("<br>", "\x00")
        o = o.replace("<", "&lt;").replace(">", "&gt;")
        return o.replace("\x00", "<br>")

    new = [clean(o) for o in old]
    if new != old:
        changed.append((n.id, old, new))

print("需修笔记", len(changed))
for nid, old, new in changed:
    print(" ", nid, [sum(1 for a, b in zip(x, y) if a != b) for x, y in zip(old, new)])
if APPLY:
    for nid, old, new in changed:
        n = col.get_note(nid)
        for f, v in zip(names, new):
            n[f] = v
        col.update_note(n)
    print("已写回", len(changed))
col.close()
sys.stdout.flush()
os._exit(0)
