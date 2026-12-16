# -*- coding: utf-8 -*-
"清空偏微分牌组(全部重写用). 默认 dry-run, DEL-ALL-PDE 标记才落库."
import sys, os
sys.path[0:0] = [r"D:\Anki\app_packages", r"D:\Anki", r"D:\Anki\app"]
import anki
anki.__path__.append(r"D:\Anki\app_packages\anki")
from anki.collection import Collection

COL = r"C:\Users\wenje\AppData\Roaming\Anki2\账户 1\collection.anki2"
DECK = "偏微分方程"
HERE = os.path.dirname(os.path.abspath(__file__))
APPLY = os.path.exists(os.path.join(HERE, "DEL-ALL-PDE"))

col = Collection(COL)
cids = col.find_cards('deck:"%s"' % DECK)
nids = sorted({col.get_card(c).nid for c in cids})
print("牌组卡", len(cids), "笔记", len(nids))
if not APPLY:
    print("DRY-RUN")
    col.close(); sys.stdout.flush(); os._exit(0)
col.remove_notes(nids)
print("清空后 牌组卡数", len(col.find_cards('deck:"%s"' % DECK)),
      "全库卡", col.db.scalar("select count(*) from cards"),
      "笔记", col.db.scalar("select count(*) from notes"),
      "graves", col.db.scalar("select count(*) from graves"))
col.close()
sys.stdout.flush()
os._exit(0)
