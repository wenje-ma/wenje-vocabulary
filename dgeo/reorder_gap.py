# -*- coding: utf-8 -*-
"""把 8 张新卡按章序重排: tag 的章号升序, 同章按 cards_gap 里的先后."""
import sys, os, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")
sys.path[0:0] = [os.path.dirname(os.path.abspath(__file__))]
sys.path[0:0] = [r"D:\Anki\app_packages", r"D:\Anki\app", r"D:\Anki"]
import anki
anki.__path__.append(r"D:\Anki\app_packages\anki")
from anki.collection import Collection
from cards_gap import CARDS

COL = r"C:\Users\wenje\AppData\Roaming\Anki2\账户 1\collection.anki2"
DECK = "微分几何"
col = Collection(COL)
byfront = {}
for nid in col.find_notes(f'deck:"{DECK}"'):
    n = col.get_note(nid)
    byfront[n["Front"].strip()] = n
items = []
for i, (tag, f, b) in enumerate(CARDS):
    n = byfront[f.strip()]
    items.append((int(tag.split("::")[1]), i, n.card_ids()[0], tag))
items.sort()
cids = [c for _, _, c, _ in items]
print([(t, c) for _, _, c, t in items])
col.sched.reposition_new_cards(cids, 1, 1, False, False)
rows = col.db.all("select c.id, c.due, c.type, c.queue, n.tags from cards c join notes n on n.id=c.nid where c.id in (%s)" % ",".join(str(c) for c in cids))
for r in sorted(rows, key=lambda r: r[1]):
    print(r)
sys.stdout.flush()
col.close()
os._exit(0)
