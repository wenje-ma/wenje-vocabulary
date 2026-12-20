# -*- coding: utf-8 -*-
# 用 Anki 内嵌 python 跑: 删掉 微分几何 全部旧笔记, 按 cards_dgeo_big 重建 46 张大卡, 全部重置为新卡并清 revlog.
import sys, os, time, sqlite3
sys.path[0:0] = [r"D:\Anki\app_packages", r"D:\Anki\app", r"D:\Anki"]
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import anki
anki.__path__.append(r"D:\Anki\app_packages\anki")
from anki.collection import Collection
import cards_dgeo_big as cards_new

COL = r"C:\Users\wenje\AppData\Roaming\Anki2\账户 1\collection.anki2"
DECK = "微分几何"
MID = 1795778621728

col = Collection(COL)
did = col.decks.id(DECK)
old = col.find_notes(f'deck:"{DECK}"')
print("old notes:", len(old))
col.remove_notes(old)
print("after remove:", len(col.find_notes(f'deck:"{DECK}"')))

notetype = col.models.get(MID)
added = 0
for tag, front, back in cards_new.CARDS:
    note = col.new_note(notetype)
    note["Front"] = front
    note["Back"] = back
    note.tags = [tag]
    col.add_note(note, did)
    added += 1

col.save()
print("added:", added)

# 裸 sqlite: 重置全部新卡状态, 清 revlog, 置 usn=-1 待同步
con = sqlite3.connect(COL)
con.create_collation("unicase", lambda a, b: (a > b) - (a < b))
cur = con.cursor()
cids = [r[0] for r in cur.execute("SELECT id FROM cards WHERE did=?", (did,))]
print("cards:", len(cids))
cur.execute("DELETE FROM revlog WHERE cid IN (%s)" % ",".join("?" * len(cids)), cids)
cur.execute("""UPDATE cards SET type=0, queue=0, ivl=0, factor=0, reps=0, lapses=0,
  left=0, odue=0, odid=0, due=0, usn=-1 WHERE did=?""", (did,))
cur.execute("UPDATE notes SET usn=-1 WHERE id IN (SELECT nid FROM cards WHERE did=?)", (did,))
now = int(time.time() * 1000)
cur.execute("UPDATE col SET mod=?", (now,))
con.commit()
print("revlog after:", cur.execute("SELECT COUNT(*) FROM revlog WHERE cid IN (%s)" % ",".join("?" * len(cids)), cids).fetchone()[0])
q = cur.execute("SELECT type, queue, COUNT(*) FROM cards WHERE did=? GROUP BY type, queue", (did,)).fetchall()
print("type/queue:", q)
con.close()
sys.stdout.flush()
os._exit(0)
