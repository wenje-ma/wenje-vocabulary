# -*- coding: utf-8 -*-
"""删掉微分几何牌组全部 dgq::* 暂停题卡 (2026-12-15 用户确认).
走 API remove_notes, graves 由集合自己写. 跑法: run_dgeo_py.ps1 -Script del_dgq.py
"""
import os, sys, io
from collections import Counter

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")
sys.path[0:0] = [r"D:\Anki\app_packages", r"D:\Anki\app", r"D:\Anki"]
import anki
anki.__path__.append(r"D:\Anki\app_packages\anki")
from anki.collection import Collection

COLL = r"C:\Users\wenje\AppData\Roaming\Anki2\账户 1\collection.anki2"
DECK = "微分几何"

HERE = os.path.dirname(os.path.abspath(__file__))
APPLY = os.path.exists(os.path.join(HERE, "APPLY-delq"))

col = Collection(COLL)
nids = []
for nid in col.find_notes("deck:%s" % DECK):
    n = col.get_note(nid)
    if any(t.startswith("dgq") for t in n.tags):
        nids.append(nid)

print("to delete:", len(nids), "APPLY" if APPLY else "dry-run")
for nid in nids:
    n = col.get_note(nid)
    print(nid, "|", ",".join(n.tags), "|", n.fields[0][:50].replace("\n", " "))

if not APPLY:
    col.close()
    sys.stdout.flush()
    os._exit(0)

col.remove_notes(nids)

did = col.decks.id(DECK)
total = col.db.scalar("select count(*) from cards where did=?", did)
q = Counter(r[0] for r in col.db.all("select queue from cards where did=?", did))
print("deck total after:", total, "queue:", dict(q))

leftover = [nid for nid in col.find_notes("deck:%s" % DECK)
            if any(t.startswith("dgq") for t in col.get_note(nid).tags)]
print("leftover dgq:", len(leftover))

col.close()
sys.stdout.flush()
os._exit(0)
