# -*- coding: utf-8 -*-
# 清空「泛函分析」牌组全部旧卡, 按 cards_fa_hw3.CARDS 落 26 张 ch03 习题卡, 全新卡重排 due 1..26.
# 不带 --apply 只报告计划, 不写库.
import sys, os
sys.path[0:0] = [r"D:\Anki\app_packages", r"D:\Anki\app", r"D:\Anki"]
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import anki
anki.__path__.append(r"D:\Anki\app_packages\anki")

from anki.collection import Collection
import cards_fa_hw3

COL = r"C:\Users\wenje\AppData\Roaming\Anki2\账户 1\collection.anki2"
DECK = "泛函分析"
MID = 1795778621728
APPLY = "--apply" in sys.argv or os.environ.get("FAHW3_APPLY") == "1"

col = Collection(COL)
did = col.decks.id(DECK)
all_nids = col.find_notes(f'deck:"{DECK}"')
print("deck notes before:", len(all_nids))
print("cards to add:", len(cards_fa_hw3.CARDS))

if not APPLY:
    for tag, f, b in cards_fa_hw3.CARDS:
        print("  plan:", f[:60])
    col.close()
    sys.stdout.flush()
    os._exit(0)

if all_nids:
    col.remove_notes(all_nids)

model = col.models.get(MID)
nids = []
for tag, front, back in cards_fa_hw3.CARDS:
    note = col.new_note(model)
    note["Front"] = front
    note["Back"] = back
    note.tags = [tag]
    col.add_note(note, did)
    nids.append(note.id)

cids = []
for nid in nids:
    cids += [r[0] for r in col.db.execute("select id from cards where nid=?", nid)]
cids.sort(key=lambda c: col.get_card(c).nid)
col.sched.reposition_new_cards(cids, 1, 1, False, False)

print("added cards:", len(cids))
print("deck notes after:", len(col.find_notes(f'deck:"{DECK}"')))
for cid in cids:
    c = col.get_card(cid)
    n = col.get_note(c.nid)
    print("due=", c.due, "queue=", c.queue, "type=", c.type, "tag=", n.tags[0])
col.save()
sys.stdout.flush()
os._exit(0)
