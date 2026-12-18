import sqlite3
con = sqlite3.connect(r'file:C:\Users\wenje\AppData\Roaming\Anki2\账户 1\collection.anki2?mode=ro', uri=True)
con.create_collation('unicase', lambda a, b: (a.lower() > b.lower()) - (a.lower() < b.lower()))
q = """select n.tags, c.queue, count(*) from cards c join notes n on c.nid=n.id
 join decks d on c.did=d.id where d.name='泛函分析'
 group by n.tags, c.queue order by n.tags, c.queue"""
for r in con.execute(q):
    print(r)
con.close()
