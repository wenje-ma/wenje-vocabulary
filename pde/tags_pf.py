# -*- coding: utf-8 -*-
import sys, os
sys.path[0:0] = [r"D:\Anki\app_packages", r"D:\Anki\app", r"D:\Anki"]
import anki
anki.__path__.append(r"D:\Anki\app_packages\anki")
from anki.collection import Collection
from collections import Counter
col = Collection(r"C:\Users\wenje\AppData\Roaming\Anki2\账户 1\collection.anki2")
for deck in ["偏微分方程", "泛函分析"]:
    tags = []
    for cid in col.find_cards(f'deck:"{deck}"'):
        n = col.get_note(col.get_card(cid).nid)
        tags.append(" ".join(n.tags))
    c = Counter(tags)
    print(deck, len(c))
    for t, k in c.most_common():
        print("   ", t, k)
sys.stdout.flush()
os._exit(0)
