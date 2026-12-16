import sqlite3
con = sqlite3.connect(r'file:C:\Users\wenje\AppData\Roaming\Anki2\账户 1\collection.anki2?mode=ro', uri=True)
con.create_collation('unicase', lambda a, b: (a.lower() > b.lower()) - (a.lower() < b.lower()))
q = """select c.queue, count(*) from cards c join decks d on c.did=d.id
 where d.name='泛函分析' group by c.queue"""
for r in con.execute(q):
    print('queue', r[0], 'count', r[1])
ch3 = con.execute("""select count(*) from cards c join notes n on c.nid=n.id
 join decks d on c.did=d.id where d.name='泛函分析' and n.tags like 'faq::kp3.%' and c.queue=0""").fetchone()[0]
print('active ch3:', ch3)
con.close()
