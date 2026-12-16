# -*- coding: utf-8 -*-
import sys, os
sys.path[0:0] = [r"D:\Anki\app_packages", r"D:\Anki", r"D:\Anki\app"]
import anki
anki.__path__.append(r"D:\Anki\app_packages\anki")
from anki.collection import Collection

COL = r"C:\Users\wenje\AppData\Roaming\Anki2\账户 1\collection.anki2"
HERE = os.path.dirname(os.path.abspath(__file__))
APPLY = os.path.exists(os.path.join(HERE, "FIX3-PDE"))

col = Collection(COL)
todo = []
for cid in col.find_cards('deck:"偏微分方程"'):
    n = col.get_note(col.get_card(cid).nid)
    for fld in ("Front", "Back"):
        s = n[fld]
        if s.count("<br>") != 2 * s.count("<br><br>") or "\\," in s:
            todo.append((n.id, fld))
print("需修", len(todo))
if APPLY:
    for nid, _ in todo:
        n = col.get_note(nid)
        for fld in ("Front", "Back"):
            s = n[fld].replace("\\,", "")
            s = s.replace("<br><br>", "\x01").replace("<br>", "<br><br>").replace("\x01", "<br><br>")
            n[fld] = s
        col.update_note(n)
    print("已写回", len(set(x[0] for x in todo)))
col.close()
sys.stdout.flush()
os._exit(0)
