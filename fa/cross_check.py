import sqlite3, pathlib
con = sqlite3.connect(r'file:C:\Users\wenje\AppData\Roaming\Anki2\账户 1\collection.anki2?mode=ro', uri=True)
con.create_collation('unicase', lambda a, b: (a.lower() > b.lower()) - (a.lower() < b.lower()))
db = {}
q = ("""select n.tags, n.flds from cards c join notes n on c.nid=n.id
 join decks d on c.did=d.id where d.name='泛函分析'""")
for t, f in con.execute(q):
    parts = f.split('\x1f')
    db[parts[0]] = parts[1]
tsv = [l.split('\t') for l in pathlib.Path(r'D:\Documents\wenje-anki\fa\cards.tsv').read_text(encoding='utf-8').splitlines() if l.strip()]
print('db', len(db), 'tsv', len(tsv))
tsv_f = {x[1] for x in tsv}
miss = [x[1] for x in tsv if x[1] not in db]
extra = [f for f in db if f not in tsv_f]
print('missing', len(miss), 'extra', len(extra))
diff = 0
for t, f, b in tsv:
    if db.get(f) != b:
        diff += 1
        print('DIFF', f[:30])
print('back diffs', diff)
con.close()
