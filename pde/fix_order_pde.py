# -*- coding: utf-8 -*-
"把唯一未拆的坏卡(1796781503687)插回 pde::4 内正确位次, 78 张新卡重排 due 1..78."
import sys, os, sqlite3
sys.path[0:0] = [r"D:\Anki\app_packages", r"D:\Anki\app", r"D:\Anki"]
import anki
anki.__path__.append(r"D:\Anki\app_packages\anki")
from anki.collection import Collection

COL = r"C:\Users\wenje\AppData\Roaming\Anki2\账户 1\collection.anki2"
BAK = r"C:\Users\wenje\AppData\Roaming\Anki2\账户 1\collection.anki2.bak-pdepoints-20261216-1040"
DECK = "偏微分方程"
BAD = 1796781503687

db = sqlite3.connect(f"file:{BAK}?mode=ro", uri=True)
orig = {}
for nid, tags, due in db.execute("select n.id, n.tags, c.due from notes n join cards c on c.nid=n.id"):
    if "pde::" in tags:
        c = int([t for t in tags.split() if t.startswith("pde::")][0].split("::")[1])
        orig[nid] = (c, due)
db.close()
ch4 = sorted([(d, n) for n, (c, d) in orig.items() if c == 4])
rank = [n for d, n in ch4].index(BAD)
print("原 ch4 卡数", len(ch4), "坏卡序位(0基)", rank)

col = Collection(COL)
def chap(note):
    for t in note.tags:
        if t.startswith("pde::"):
            return int(t.split("::")[1])
    return 99
kp = []
for cid in col.find_cards(f'deck:"{DECK}"'):
    c = col.get_card(cid)
    note = col.get_note(c.nid)
    if any(t.startswith("pde::") for t in note.tags):
        kp.append((chap(note), c.due, cid))
kp.sort()
order = [x[2] for x in kp if col.get_card(x[2]).nid != BAD]
start = sum(1 for x in kp if x[0] < 4)
bad_cid = col.find_cards(f"nid:{BAD}")[0]
order.insert(start + rank, bad_cid)
print("kp", len(kp), "order", len(order), "插入位", start + rank)
col.sched.reposition_new_cards(order, 1, 1, False, False)
print("due", sorted(col.get_card(c).due for c in order)[:3], "...", max(col.get_card(c).due for c in order),
      "unique", len({col.get_card(c).due for c in order}))
for c in order[start:start + len(ch4) + 2]:
    print(" ", col.get_card(c).due, col.get_note(col.get_card(c).nid)["Front"][:46])
sys.stdout.flush()
os._exit(0)
