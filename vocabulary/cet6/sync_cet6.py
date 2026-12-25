# -*- coding: utf-8 -*-
"""sync_cet6.py: 命令行普通合并同步 (走官方 SyncAuth, 不点 GUI).

只做普通双向合并; 若服务器要求 FULL_SYNC 直接退出并打印, 不强推.
"""
import os
import pickle
import shutil
import sqlite3
import sys
import tempfile

sys.path[0:0] = [r"D:\Anki\app_packages", r"D:\Anki\app", r"D:\Anki"]
import anki  # noqa: E402

anki.__path__.append(r"D:\Anki\app_packages\anki")

from anki.collection import Collection  # noqa: E402
from anki.sync_pb2 import SyncAuth  # noqa: E402

COLL = r"C:\Users\wenje\AppData\Roaming\Anki2\账户 1\collection.anki2"
PREFS = r"C:\Users\wenje\AppData\Roaming\Anki2\prefs21.db"


def read_auth():
    tmp = os.path.join(tempfile.gettempdir(), "prefs_sync_copy.db")
    shutil.copy2(PREFS, tmp)
    db = sqlite3.connect(tmp)
    db.create_collation("unicase", lambda a, b: (a.lower() > b.lower()) - (a.lower() < b.lower()))
    row = db.execute("select data from profiles where name=?", ("账户 1",)).fetchone()
    db.close()
    d = pickle.loads(row[0])
    return d["syncKey"], d["currentSyncUrl"]


def main():
    hkey, url = read_auth()
    print("endpoint:", url)
    col = Collection(COLL)
    auth = SyncAuth(hkey=hkey, endpoint=url)
    st = col.sync_status(auth).required
    print("status before:", st)
    if int(st) != 1:
        print("non-normal status, abort normal merge")
        col.close()
        return 1
    out = col.sync_collection(auth, True)
    print("sync out host_number:", out.host_number)
    print("status after:", col.sync_status(auth).required)
    print("col.mod/ls/usn:", col.db.scalar("select mod from col"), col.db.scalar("select ls from col"),
          col.db.scalar("select usn from col"))
    pending = col.db.scalar("select count(*) from notes where usn=-1")
    print("pending notes:", pending)
    col.close()
    return 0


if __name__ == "__main__":
    sys.stdout.flush()
    code = main()
    sys.stdout.flush()
    os._exit(code)
