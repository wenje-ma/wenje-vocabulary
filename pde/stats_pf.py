# -*- coding: utf-8 -*-
import sys, os
sys.path[0:0] = [r"D:\Anki\app_packages", r"D:\Anki\app", r"D:\Anki"]
import anki
anki.__path__.append(r"D:\Anki\app_packages\anki")
from anki.collection import Collection
col = Collection(r"C:\Users\wenje\AppData\Roaming\Anki2\账户 1\collection.anki2")
for deck in ["偏微分方程", "泛函分析", "微分几何"]:
    cards = [col.get_card(c) for c in col.find_cards(f'deck:"{deck}"')]
    from collections import Counter
    print(deck, len(cards), sorted(Counter((c.type, c.queue) for c in cards).items()))
    news = sorted([c for c in cards if c.queue == 0], key=lambda c: c.due)
    print("  新卡 due 范围", [news[0].due, news[-1].due] if news else None, "数量", len(news))
sys.stdout.flush()
os._exit(0)
