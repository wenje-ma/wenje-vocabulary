# -*- coding: utf-8 -*-
# 清掉已删卡片残留的孤立 revlog 行 (cids 已不在 cards 表); Anki 已退出, 裸 sqlite 直写.
import sqlite3, sys, os
DB = r"C:\Users\wenje\AppData\Roaming\Anki2\账户 1\collection.anki2"
APPLY = "--apply" in sys.argv or os.environ.get("PURGE_APPLY") == "1"
con = sqlite3.connect(DB)
orphan = con.execute("select count(*) from revlog where cid not in (select id from cards)").fetchone()[0]
print("orphan revlog:", orphan)
if APPLY and orphan:
    con.execute("delete from revlog where cid not in (select id from cards)")
    con.commit()
    print("deleted:", con.execute("select changes()").fetchone()[0])
print("revlog left:", con.execute("select count(*) from revlog").fetchone()[0])
con.close()
