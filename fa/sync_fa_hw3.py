# -*- coding: utf-8 -*-
# 普通合并同步到 AnkiWeb; 不强推. 先 sync_status, 再 sync_collection(auth, True), 前后打统计.
import os, sys, time
sys.path[0:0] = [r"D:\Anki\app_packages", r"D:\Anki\app", r"D:\Anki"]
import anki
anki.__path__.append(r"D:\Anki\app_packages\anki")
from anki.collection import Collection
from anki.sync_pb2 import SyncAuth

COL = r"C:\Users\wenje\AppData\Roaming\Anki2\账户 1\collection.anki2"

def stats(db, label):
    print(label,
          "mod", db.scalar("select mod from col"),
          "ls", db.scalar("select ls from col"),
          "usn", db.scalar("select usn from col"),
          "notes usn=-1", db.scalar("select count(*) from notes where usn=-1"),
          "cards usn=-1", db.scalar("select count(*) from cards where usn=-1"))

col = Collection(COL)
stats(col.db, "before:")
auth = SyncAuth(hkey=r"LBc(>o-OudE:}xt`", endpoint="https://sync35.ankiweb.net/")
try:
    st = col.sync_status(auth)
    print("status:", st)
    out = col.sync_collection(auth, True)
    print("normal sync out:", out)
except Exception as e:
    print("ERR", type(e).__name__, e)
stats(col.db, "after:")
sys.stdout.flush()
col.close()
os._exit(0)
