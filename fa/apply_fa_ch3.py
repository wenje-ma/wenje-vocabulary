# -*- coding: utf-8 -*-
# FA 第三章重制: 只删除旧 faq::kp3.* 旧卡, 其余章暂停卡原样保留;
# 按 cards_fa_ch3.CARDS 重建第三章自造小例子卡(19 张)为新卡, 重排 due 1..N.
import sys, os, re
sys.path[0:0] = [r"D:\Anki\app_packages", r"D:\Anki\app", r"D:\Anki"]
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import anki
anki.__path__.append(r"D:\Anki\app_packages\anki")

from anki.collection import Collection
import cards_fa_ch3

COL = r"C:\Users\wenje\AppData\Roaming\Anki2\账户 1\collection.anki2"
DECK = "泛函分析"
MID = 1795778621728

col = Collection(COL)
did = col.decks.id(DECK)

all_nids = col.find_notes(f'deck:"{DECK}"')
old, kept = [], []
for nid in all_nids:
    n = col.get_note(nid)
    tag = n.tags[0] if n.tags else ""
    if tag.startswith("faq::kp3."):
        old.append(nid)
    else:
        kept.append(nid)
print("old ch3 notes:", len(old), "kept suspended:", len(kept))
if old:
    col.remove_notes(old)

model = col.models.get(MID)
nids = []
for tag, front, back in cards_fa_ch3.CARDS:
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
print("now notes:", len(col.find_notes(f'deck:"{DECK}"')))
for cid in cids:
    c = col.get_card(cid)
    n = col.get_note(c.nid)
    print("due=", c.due, "queue=", c.queue, "tag=", n.tags[0])
col.save()
sys.stdout.flush()
os._exit(0)
