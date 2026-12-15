# -*- coding: utf-8 -*-
"""核对 8 张缺口卡是否落库, 并补上 reposition (正确参数名). 用 run_dgeo_py.ps1 跑."""
import sys, os, io, inspect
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
print("sig:", inspect.signature(col.sched.reposition_new_cards))
did = col.decks.id(DECK)
allc = col.find_cards(f'deck:"{DECK}"')
print("deck cards:", len(allc))
byfront = {}
for nid in col.find_notes(f'deck:"{DECK}"'):
    n = col.get_note(nid)
    byfront[n["Front"].strip()] = n
cids = []
for tag, f, b in CARDS:
    n = byfront.get(f.strip())
    if not n:
        print("MISSING:", f[:40])
        continue
    cids.extend(n.card_ids())
    print("ok", tag, n.card_ids())
try:
    col.sched.reposition_new_cards(cids, 1, 1, False, False)
    print("repositioned", len(cids))
except Exception as e:
    print("reposition fail:", e)
print("new queue count:", len(col.find_cards(f'deck:"{DECK}" is:new')))
print("col.mod", col.db.scalar("select mod from col"), "ls", col.db.scalar("select ls from col"), "usn", col.db.scalar("select usn from col"))
sys.stdout.flush()
col.close()
os._exit(0)
