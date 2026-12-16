import sqlite3, sys

p = r'C:\Users\wenje\AppData\Roaming\Anki2\账户 1\collection.anki2'
con = sqlite3.connect(p)
con.create_collation('unicase', lambda a, b: (a.lower() > b.lower()) - (a.lower() < b.lower()))
did = con.execute("select id from decks where name='泛函分析'").fetchone()[0]
nids = [r[0] for r in con.execute('select nid from cards where did=?', (did,))]
print('cards to delete', len(nids), 'unique notes', len(set(nids)))
un = list(set(nids))
con.executemany('delete from cards where nid=?', [(n,) for n in un])
con.executemany('delete from notes where id=?', [(n,) for n in un])
con.commit()
print('remaining in deck', con.execute('select count(*) from cards where did=?', (did,)).fetchone()[0])
con.close()
