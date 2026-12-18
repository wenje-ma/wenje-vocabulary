# -*- coding: utf-8 -*-
import sys, os
sys.path[0:0] = [r"D:\Anki\app_packages", r"D:\Anki\app", r"D:\Anki"]
import anki
anki.__path__.append(r"D:\Anki\app_packages\anki")
from anki.collection import Collection
COL = r"C:\Users\wenje\AppData\Roaming\Anki2\账户 1\collection.anki2"
col = Collection(COL)
for cid in col.find_cards('deck:"偏微分方程"'):
    c = col.get_card(cid); n = col.get_note(c.nid)
    print(c.nid, "due=", c.due, "tag=", n.tags[0], "|", n["Front"][:18])
sys.stdout.flush(); os._exit(0)
