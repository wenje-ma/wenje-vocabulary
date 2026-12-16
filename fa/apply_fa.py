# -*- coding: utf-8 -*-
# 泛函分析卡组重建: 按 cards_new.py 全部知识点卡写入「泛函分析」牌组.
import sys, os
sys.path[0:0] = [r"D:\Anki\app_packages", r"D:\Anki\app", r"D:\Anki"]
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import anki
anki.__path__.append(r"D:\Anki\app_packages\anki")

from anki.collection import Collection
import cards_new

COL = r"C:\Users\wenje\AppData\Roaming\Anki2\账户 1\collection.anki2"
DECK = "泛函分析"
MID = 1795778621728

col = Collection(COL)
did = col.decks.id(DECK)
notetype = col.models.get(MID)
print("model fields:", [f["name"] for f in notetype["flds"]])

added = 0
for tag, front, back in cards_new.CARDS:
    note = col.new_note(notetype)
    note["Front"] = front
    note["Back"] = back
    note.tags = [tag]
    col.add_note(note, did)
    added += 1

print("added:", added)
print("now notes:", len(col.find_notes(f'deck:"{DECK}"')))
col.save()
sys.stdout.flush()
os._exit(0)
