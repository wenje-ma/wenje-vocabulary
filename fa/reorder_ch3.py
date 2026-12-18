# -*- coding: utf-8 -*-
# 第三章 20 张新卡按条目编号重排 due 1–20; 其余暂停卡不动.
import sqlite3, re

P = r"C:\Users\wenje\AppData\Roaming\Anki2\账户 1\collection.anki2"
con = sqlite3.connect(P)
con.create_collation("unicase", lambda a, b: (a.lower() > b.lower()) - (a.lower() < b.lower()))
did = con.execute("select id from decks where name='泛函分析'").fetchone()[0]

rows = con.execute("""
select c.id, n.tags, n.flds from cards c join notes n on n.id=c.nid
where c.did=? and c.queue=0""", (did,)).fetchall()

def entry_num(front):
    m = re.search(r"(\d+)\.(\d+)\.(\d+)", front)
    return tuple(int(x) for x in m.groups()) if m else (99, 99, 99)

cards = []
for cid, tags, flds in rows:
    front = flds.split('\x1f')[0]
    cards.append((entry_num(front), cid, front))
cards.sort()
for i, (_, cid, front) in enumerate(cards, start=1):
    con.execute("update cards set due=? where id=?", (i, cid))
con.commit()
for i, (num, _, front) in enumerate(cards, start=1):
    print(i, num, front)
con.close()
