# -*- coding: utf-8 -*-
# 内嵌 python: 把 69 张作业题卡加入微分几何牌组, 全部重置为新卡, 清 revlog, 重排 due.
import sys, os, time, sqlite3
sys.path[0:0] = [r"D:\Anki\app_packages", r"D:\Anki\app", r"D:\Anki"]
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import anki
anki.__path__.append(r"D:\Anki\app_packages\anki")
from anki.collection import Collection
import cards_dgeo_hw as cards_new

COL = r"C:\Users\wenje\AppData\Roaming\Anki2\账户 1\collection.anki2"
DECK = "微分几何"
MID = 1795778621728

col = Collection(COL)
did = col.decks.id(DECK)
before = len(col.find_notes(f'deck:"{DECK}"'))
print("before:", before)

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
print("added:", added, "after:", len(col.find_notes(f'deck:"{DECK}"')))

# 离线裸 sqlite: 新卡状态重置 + 清 revlog + due 重排
con = sqlite3.connect(COL)
con.create_collation("unicase", lambda a, b: (a > b) - (a < b))
cur = con.cursor()
cids = [r[0] for r in cur.execute("SELECT id FROM cards WHERE did=?", (did,))]
print("total cards:", len(cids))
cur.execute("DELETE FROM revlog WHERE cid IN (%s)" % ",".join("?" * len(cids)), cids)
cur.execute("""UPDATE cards SET type=0, queue=0, ivl=0, factor=0, reps=0, lapses=0,
  left=0, odue=0, odid=0, due=0, usn=-1 WHERE did=?""", (did,))
cur.execute("UPDATE notes SET usn=-1 WHERE id IN (SELECT nid FROM cards WHERE did=?)", (did,))

# 重排: 概念卡(dgeo::章)在前, 作业卡(dgeo::hw::章)在后, 各按源顺序
import re, importlib.util
spec = importlib.util.spec_from_file_location("big", r"D:\Documents\wenje-anki\dgeo\cards_dgeo_big.py")
big = importlib.util.module_from_spec(spec); spec.loader.exec_module(big)
big_fronts = [f for _, f, _ in big.CARDS]
hw_fronts = [f for _, f, _ in cards_new.CARDS]

def chap(tags):
    m = re.search(r"dgeo::(?:hw::)?(\d+)", tags); return int(m.group(1)) if m else 99
rows = list(cur.execute("SELECT c.id, n.tags, n.flds FROM cards c JOIN notes n ON n.id=c.nid WHERE c.did=?", (did,)))
def front(f): return f.split("\x1f")[0]
def key(r):
    tags = r[1]; f = front(r[2])
    if "dgeo::hw::" in tags:
        return (1, chap(tags), hw_fronts.index(f) if f in hw_fronts else 999)
    return (0, chap(tags), big_fronts.index(f) if f in big_fronts else 999)
rows.sort(key=key)
for i, (cid, _, _) in enumerate(rows, 1):
    cur.execute("UPDATE cards SET due=? WHERE id=?", (i, cid))
now = int(time.time() * 1000)
cur.execute("UPDATE col SET mod=?", (now,))
con.commit()
rev = cur.execute("SELECT COUNT(*) FROM revlog WHERE cid IN (%s)" % ",".join("?" * len(cids)), cids).fetchone()[0]
print("revlog:", rev)
print("type/queue:", cur.execute("SELECT type,queue,COUNT(*) FROM cards WHERE did=? GROUP BY type,queue", (did,)).fetchall())
print("due range:", cur.execute("SELECT MIN(due),MAX(due) FROM cards WHERE did=?", (did,)).fetchone())
con.close()
sys.stdout.flush()
os._exit(0)
