# -*- coding: utf-8 -*-
# 把 cards_hw.CARDS 与库内 FA 卡面对齐: 仅更新背面不一致的笔记(本次仅 注 1.5.1).
import sys, os, re
sys.path[0:0] = [r"D:\Anki\app_packages", r"D:\Anki\app", r"D:\Anki"]
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import anki
anki.__path__.append(r"D:\Anki\app_packages\anki")
from anki.collection import Collection
import cards_hw

COL = r"C:\Users\wenje\AppData\Roaming\Anki2\账户 1\collection.anki2"
DECK = "泛函分析"
col = Collection(COL)
src = {(t, f): b for t, f, b in cards_hw.CARDS}
fixed = 0
for nid, tags, flds in col.db.execute(
        'select n.id, n.tags, n.flds from cards c join notes n on n.id=c.nid '
        'join decks d on d.id=c.did where d.name=?', DECK):
    f, b = flds.split('\x1f')[0], flds.split('\x1f')[1]
    tag = tags.split()[0]
    if (tag, f) in src and src[(tag, f)] != b:
        note = col.get_note(nid)
        note["Back"] = src[(tag, f)]
        col.update_note(note)
        fixed += 1
        print('fixed:', tag, f)
print('fixed total:', fixed)
col.save()
sys.stdout.flush()
os._exit(0)
