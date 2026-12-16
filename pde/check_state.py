# -*- coding: utf-8 -*-
import sys, os
sys.path[0:0] = [r"D:\Anki\app_packages", r"D:\Anki", r"D:\Anki\app"]
import anki
anki.__path__.append(r"D:\Anki\app_packages\anki")
from anki.collection import Collection
col = Collection(r"C:\Users\wenje\AppData\Roaming\Anki2\账户 1\collection.anki2")
print("col.usn", col.usn(), "ls", col.db.scalar("select ls from col"), "mod", col.db.scalar("select mod from col"))
print("usn=-1 卡", col.db.scalar("select count(*) from cards where usn=-1"),
      "笔记", col.db.scalar("select count(*) from notes where usn=-1"))
for deck in ["偏微分方程", "泛函分析", "微分几何"]:
    print(deck, col.db.scalar(f'select count(*) from cards where did={col.decks.id(deck)}'))
col.close()
print("closed")
sys.stdout.flush()
os._exit(0)
