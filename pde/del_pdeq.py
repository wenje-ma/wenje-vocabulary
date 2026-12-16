# -*- coding: utf-8 -*-
"删除偏微分牌组里的 pdeq::* 题卡(题面已有 md 版). 默认 dry-run, 有 PDE-DEL 标记才落库."
import sys, os
sys.path[0:0] = [r"D:\Anki\app_packages", r"D:\Anki", r"D:\Anki\app"]
import anki
anki.__path__.append(r"D:\Anki\app_packages\anki")
from anki.collection import Collection
from collections import Counter

COL = r"C:\Users\wenje\AppData\Roaming\Anki2\账户 1\collection.anki2"
DECK = "偏微分方程"
APPLY = os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)), "PDE-DEL"))

col = Collection(COL)
nids, tags = [], Counter()
for cid in col.find_cards(f'deck:"{DECK}"'):
    n = col.get_note(col.get_card(cid).nid)
    if any(t.startswith("pdeq::") for t in n.tags):
        nids.append(n.id)
        for t in n.tags:
            if t.startswith("pdeq::"):
                tags[t] += 1
print("待删笔记", len(nids), dict(tags))
if not APPLY:
    print("DRY-RUN")
    sys.stdout.flush()
    os._exit(0)

col.remove_notes(nids)
print("删除后 牌组卡数", len(col.find_cards(f'deck:"{DECK}"')),
      "卡", col.db.scalar("select count(*) from cards"),
      "笔记", col.db.scalar("select count(*) from notes"))
print("graves", col.db.scalar("select count(*) from graves"))
col.close()
sys.stdout.flush()
os._exit(0)
