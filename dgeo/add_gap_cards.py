# -*- coding: utf-8 -*-
"""补 8 张缺口知识点卡: python add_gap_cards.py [--apply]
不加 --apply 只报数量, 不动库. 用 Anki 内嵌 CPython 跑 (run_dgeo_py.ps1).
"""
import sys, os, time, shutil, io

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")
sys.path[0:0] = [os.path.dirname(os.path.abspath(__file__))]
sys.path[0:0] = [r"D:\Anki\app_packages", r"D:\Anki\app", r"D:\Anki"]
import anki
anki.__path__.append(r"D:\Anki\app_packages\anki")
from anki.collection import Collection

COL = r"C:\Users\wenje\AppData\Roaming\Anki2\账户 1\collection.anki2"
DECK = "微分几何"
NOTETYPE = "mdmath"
apply = ("--apply" in sys.argv) or os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)), "APPLY"))

from cards_gap import CARDS

print("cards to add:", len(CARDS))
for tag, f, b in CARDS:
    print(" ", tag, "|", f[:40].replace("<br>", " "))

if not apply:
    print("dry run, 加 --apply 才落库")
    sys.stdout.flush()
    os._exit(0)

# 备份三件套
stamp = time.strftime("%Y%m%d-%H%M%S")
for suf in ("", "-wal", "-shm"):
    src = COL + suf
    if os.path.exists(src):
        shutil.copy2(src, COL + ".bak-gapcards-" + stamp + suf)
print("backup:", COL + ".bak-gapcards-" + stamp)

col = Collection(COL)
did = col.decks.id(DECK)
nt = col.models.by_name(NOTETYPE)
print("fields:", nt["flds"] and [f["name"] for f in nt["flds"]])

have = set()
for nid in col.find_notes(f'deck:"{DECK}"'):
    n = col.get_note(nid)
    have.add(n["Front"].strip())

added, cids = [], []
for tag, f, b in CARDS:
    if f.strip() in have:
        print("skip dup:", f[:40])
        continue
    note = col.new_note(nt)
    note["Front"] = f
    note["Back"] = b
    note.tags = [tag]
    col.add_note(note, did)
    added.append(note.id)
    cids.extend(note.card_ids())
    have.add(f.strip())

print("added notes:", len(added))
col.sched.reposition_new_cards(cids=cids, starting_from=1, step_size=1,
                               randomize=False, shift_existing=False)
print("repositioned:", len(cids))
print("deck size:", len(col.find_cards(f'deck:"{DECK}"')))
print("col.mod", col.db.scalar("select mod from col"), "ls", col.db.scalar("select ls from col"),
      "usn", col.db.scalar("select usn from col"))
sys.stdout.flush()
col.close()
os._exit(0)
