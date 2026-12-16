# -*- coding: utf-8 -*-
"""把背面里的旧设问清单换成新版第三章正面; 其余章保持暂停."""
import sqlite3, pathlib, hashlib, shutil, datetime

COL = r'C:\Users\wenje\AppData\Roaming\Anki2\账户 1\collection.anki2'
TSV = pathlib.Path(r'D:\Documents\wenje-anki\fa\cards.tsv')
DECK = '泛函分析'

rows = [l.split('\t') for l in TSV.read_text(encoding='utf-8').splitlines() if l.strip()]
by_tag = {}
for t, f, b in rows:
    by_tag.setdefault(t, []).append((f, b))

con = sqlite3.connect(COL)
con.create_collation('unicase', lambda a, b: (a.lower() > b.lower()) - (a.lower() < b.lower()))
did = con.execute("select id from decks where name=?", (DECK,)).fetchone()[0]

# 收集第三章现有 note, 按 tag 分组
cur = con.execute("""select c.nid, n.tags, n.flds from cards c join notes n on c.nid=n.id
 where c.did=? and n.tags like 'faq::kp3.%'""", (did,)).fetchall()
groups = {}
for nid, tag, flds in cur:
    tag = tag.strip()
    groups.setdefault(tag, []).append((nid, flds))

reused = 0
for tag, items in groups.items():
    tag = tag.strip()
    targets = by_tag.get(tag, [])
    for i, (nid, flds) in enumerate(items):
        if i < len(targets):
            f, b = targets[i]
            csum = int(hashlib.md5(f.encode('utf-8')).hexdigest()[:8], 16)
            con.execute('update notes set tags=?, flds=?, sfld=?, csum=? where id=?',
                        (tag, f + '\x1f' + b, f, csum, nid))
            reused += 1
        else:
            # 多余旧卡: 暂停并清空正面引用, 留待后续
            con.execute("update cards set queue=-1 where nid=?", (nid,))
con.commit()
print('ch3 reused:', reused)
for r in con.execute("""select n.tags, c.queue, count(*) from cards c join notes n on c.nid=n.id
 where c.did=? group by n.tags, c.queue order by n.tags""", (did,)):
    print(r)
con.close()
