# -*- coding: utf-8 -*-
import sys, os
sys.path[0:0] = [r"D:\Anki\app_packages", r"D:\Anki", r"D:\Anki\app"]
import anki
anki.__path__.append(r"D:\Anki\app_packages\anki")
from anki.collection import Collection

COL = r"C:\Users\wenje\AppData\Roaming\Anki2\账户 1\collection.anki2"
HERE = os.path.dirname(os.path.abspath(__file__))
APPLY = os.path.exists(os.path.join(HERE, "FIX2-PDE"))

col = Collection(COL)
todo = []
for cid in col.find_cards('deck:"偏微分方程"'):
    n = col.get_note(col.get_card(cid).nid)
    for fld in ("Front", "Back"):
        s = n[fld]
        pairs = s.count("<br><br>")
        if s.count("<br>") != 2 * pairs:
            i = s.find("<br>")
            print("奇数br", n.id, fld, repr(s[max(0, i - 70):i + 70]))
            todo.append(n.id)
        if "\\," in s:
            todo.append(n.id)
todo = sorted(set(todo))
print("需修", len(todo))
if APPLY:
    for nid in todo:
        n = col.get_note(nid)
        for fld in ("Front", "Back"):
            s = n[fld].replace("\\,", "")
            while s.count("<br><br>") * 2 != s.count("<br>"):
                s = s.replace("<br><br><br>", "<br><br>").replace("<br><br>", "<br><br>")
                break
            n[fld] = s
        col.update_note(n)
    print("已写回")
col.close()
sys.stdout.flush()
os._exit(0)
