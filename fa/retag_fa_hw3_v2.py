# -*- coding: utf-8 -*-
# fa 26 张按正面题号挂 fa::题号 标签(沿用用户手建的 fa::3.1-1 双冒号口径). API 落库.
import os, sys, re, collections
sys.path[0:0] = [r"D:\Anki\app_packages", r"D:\Anki\app", r"D:\Anki"]
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import anki
anki.__path__.append(r"D:\Anki\app_packages\anki")
from anki.collection import Collection

COL = r"C:\Users\wenje\AppData\Roaming\Anki2\账户 1\collection.anki2"
col = Collection(COL)
nids = col.find_notes("deck:泛函分析")
print("fa notes:", len(nids))

plan, missing = [], []
for nid in nids:
    n = col.get_note(nid)
    front = n.fields[0]
    m = re.search(r"3\.\d+-\d+", front)
    if not m:
        missing.append((nid, front[:40])); continue
    plan.append((nid, list(n.tags), f"fa::{m.group(0)}", front[:34]))

if missing:
    print("MISSING:", missing); col.close(); os._exit(1)

for nid, old, tag, head in sorted(plan, key=lambda x: x[2]):
    n = col.get_note(nid)
    if list(n.tags) != [tag]:
        n.tags = [tag]
        col.update_note(n)
        print(f"set  {old} -> {tag}  {head}")
    else:
        print(f"keep        {tag}  {head}")

dist = collections.Counter(tuple(col.get_note(i).tags) for i in nids)
print("after:", dict(dist))
print("tags.all:", col.tags.all())
print("notes usn=-1:", col.db.scalar("select count(*) from notes where usn=-1"))
col.close()
os._exit(0)
