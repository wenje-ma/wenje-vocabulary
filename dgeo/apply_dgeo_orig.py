# -*- coding: utf-8 -*-
# 内嵌 python: 删当前 dgeo::1..10 概念卡(46), 按 cards_dgeo_orig 建 10 张章节大卡; 保留 dgeo::hw::* 69 张.
import sys, os, sqlite3, re
sys.path[0:0] = [r"D:\Anki\app_packages", r"D:\Anki\app", r"D:\Anki"]
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import anki
anki.__path__.append(r"D:\Anki\app_packages\anki")
from anki.collection import Collection
import cards_dgeo_orig as cards_new

COL = r"C:\Users\wenje\AppData\Roaming\Anki2\账户 1\collection.anki2"
DECK = "微分几何"
MID = 1795778621728

col = Collection(COL)
did = col.decks.id(DECK)

# 删概念卡: tag 形如 dgeo::N (非 hw)
nids = col.find_notes(f'deck:"{DECK}"')
to_del = []
keep = []
for n in nids:
    note = col.get_note(n)
    if any(re.match(r"^dgeo::\d+$", t) for t in note.tags):
        to_del.append(n)
    else:
        keep.append(n)
print("del concept:", len(to_del), " keep hw:", len(keep))
col.remove_notes(to_del)

notetype = col.models.get(MID)
added = 0
for tag, front, back in cards_new.CARDS:
    note = col.new_note(notetype)
    note["Front"] = front
    note["Back"] = back
    note.tags = [tag]
    col.add_note(note, did)
    added += 1
print("added:", added, "deck now:", len(col.find_notes(f'deck:"{DECK}"')))
sys.stdout.flush()
os._exit(0)
