# -*- coding: utf-8 -*-
# 泛函分析卡组重建: 清空旧卡, 按 cards_hw.CARDS(homework 引用环境条目) 一条目一卡写入.
import sys, os, re
sys.path[0:0] = [r"D:\Anki\app_packages", r"D:\Anki\app", r"D:\Anki"]
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import anki
anki.__path__.append(r"D:\Anki\app_packages\anki")

from anki.collection import Collection
import cards_hw

COL = r"C:\Users\wenje\AppData\Roaming\Anki2\账户 1\collection.anki2"
DECK = "泛函分析"
MID = 1795778621728

col = Collection(COL)
did = col.decks.id(DECK)

old = col.find_notes(f'deck:"{DECK}"')
print('old notes:', len(old))
if old:
    col.remove_notes(old)

model = col.models.get(MID)
print('model fields:', [f["name"] for f in model["flds"]])

def sec_key(tag):
    nums = re.findall(r'\d+', tag)
    return tuple(int(x) for x in nums)

cards = cards_hw.CARDS
ordered = sorted(enumerate(cards), key=lambda kv: (sec_key(kv[1][0]), kv[0]))

nids = []
for _, (tag, front, back) in ordered:
    note = col.new_note(model)
    note["Front"] = front
    note["Back"] = back
    note.tags = [tag]
    col.add_note(note, did)
    nids.append(note.id)

cids = []
for nid in nids:
    cids += [r[0] for r in col.db.execute("select id from cards where nid=?", nid)]

col.sched.reposition_new_cards(cids, 1, 1, False, False)
print('added:', len(cids))
print('now notes:', len(col.find_notes(f'deck:"{DECK}"')))
col.save()
sys.stdout.flush()
os._exit(0)
