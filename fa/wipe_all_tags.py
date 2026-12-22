# -*- coding: utf-8 -*-
# 全库清空所有笔记标签并清除未用标签定义. 走 Collection API, 写完置待传.
import os, sys, collections
sys.path[0:0] = [r"D:\Anki\app_packages", r"D:\Anki\app", r"D:\Anki"]
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import anki
anki.__path__.append(r"D:\Anki\app_packages\anki")
from anki.collection import Collection

COL = r"C:\Users\wenje\AppData\Roaming\Anki2\账户 1\collection.anki2"

col = Collection(COL)
nids = col.find_notes("")
print("total notes:", len(nids))

before = collections.Counter()
for nid in nids:
    n = col.get_note(nid)
    before[tuple(n.tags)] += 1
print("before:", dict(before))

wiped = 0
for nid in nids:
    n = col.get_note(nid)
    if n.tags:
        n.tags = []
        n.flush()
        wiped += 1

col.tags.clear_unused_tags()
print("wiped notes:", wiped)
print("tags left:", col.tags.all())

after = collections.Counter(tuple(col.get_note(i).tags) for i in nids)
print("after:", dict(after))
print("notes usn=-1:", col.db.scalar("select count(*) from notes where usn=-1"))
print("col:", col.db.scalar("select mod, ls, usn from col"))
col.close()
os._exit(0)
