# -*- coding: utf-8 -*-
import sys, os
sys.path[0:0] = [r"D:\Anki\app_packages", r"D:\Anki", r"D:\Anki\app"]
import anki
anki.__path__.append(r"D:\Anki\app_packages\anki")
from anki.collection import Collection

COL = r"C:\Users\wenje\AppData\Roaming\Anki2\账户 1\collection.anki2"
col = Collection(COL)
for cid in col.find_cards('deck:"偏微分方程"'):
    n = col.get_note(col.get_card(cid).nid)
    f, b = n["Front"], n["Back"]
    for name, s in (("F", f), ("B", b)):
        if s.count("<br>") == 1:
            i = s.find("<br>")
            print("单br", n.id, name, repr(s[max(0, i - 60):i + 60]))
        if "\\," in s:
            i = s.find("\\,")
            print("thin", n.id, name, repr(s[max(0, i - 60):i + 60]))
col.close()
sys.stdout.flush()
os._exit(0)
