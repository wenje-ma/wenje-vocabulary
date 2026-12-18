# -*- coding: utf-8 -*-
# 泛函分析: 只留第三章 faq::kp3.1/3.2/3.3 为新卡, 其余暂停(queue=-1, type=0, due=0).
# 裸 sqlite 离线写库, Anki 必须已退出; 先备份主库与 wal/shm.
import sqlite3, shutil, os, datetime, re

P = r"C:\Users\wenje\AppData\Roaming\Anki2\账户 1\collection.anki2"
stamp = "20261217"
shutil.copy2(P, P + ".bak-susp3-" + stamp)
for ext in ("-shm", "-wal"):
    q = P + ext
    if os.path.exists(q):
        shutil.copy2(q, q + ".bak-susp3-" + stamp)

con = sqlite3.connect(P)
con.create_collation("unicase", lambda a, b: (a.lower() > b.lower()) - (a.lower() < b.lower()))
did = con.execute("select id from decks where name='泛函分析'").fetchone()[0]

rows = con.execute("""
select c.id, c.nid, n.tags, c.due, c.queue, c.type
from cards c join notes n on n.id=c.nid where c.did=?""", (did,)).fetchall()

def sec(tag):
    nums = re.findall(r"\d+", tag)
    return tuple(int(x) for x in nums)

active, suspend = [], []
for cid, nid, tags, due, queue, ctype in rows:
    tag = tags.split()[0] if tags else ""
    if tag.startswith("faq::kp3."):
        active.append((sec(tag), cid, nid))
    else:
        suspend.append((cid, nid))

for cid, nid in suspend:
    con.execute("update cards set queue=-1, type=0, due=0, usn=-1 where id=?", (cid,))
    con.execute("update notes set usn=-1 where id=?", (nid,))

active.sort()
for i, (_, cid, nid) in enumerate(active, start=1):
    con.execute("update cards set queue=0, type=0, due=?, usn=-1 where id=?", (i, cid))
    con.execute("update notes set usn=-1 where id=?", (nid,))

con.commit()
print("active ch3:", len(active), "suspended:", len(suspend))
for r in con.execute("""
select n.tags, c.queue, c.type, count(*) from cards c join notes n on n.id=c.nid
where c.did=? group by n.tags, c.queue, c.type order by n.tags""", (did,)):
    print(r)
con.close()
