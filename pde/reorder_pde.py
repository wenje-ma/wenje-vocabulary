# -*- coding: utf-8 -*-
# 按 nid 升序(=CARDS 设计顺序)把 17 张 PDE 新卡重排 due 1..17.
import sys, os
sys.path[0:0] = [r"D:\Anki\app_packages", r"D:\Anki\app", r"D:\Anki"]
import anki
anki.__path__.append(r"D:\Anki\app_packages\anki")
from anki.collection import Collection

COL = r"C:\Users\wenje\AppData\Roaming\Anki2\账户 1\collection.anki2"
DECK = "偏微分方程"
col = Collection(COL)
cids = [col.get_card(cid).id for cid in col.find_cards(f'deck:"{DECK}"')]
cids.sort(key=lambda c: col.get_card(c).nid)
print("cards:", len(cids))
col.sched.reposition_new_cards(cids, 1, 1, False, False)
for cid in cids:
    c = col.get_card(cid); n = col.get_note(c.nid)
    print("due=", c.due, "tag=", n.tags[0], "|", n["Front"][:20])
sys.stdout.flush()
os._exit(0)
