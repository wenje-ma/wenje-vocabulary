import sqlite3, shutil, os, datetime
p = r'C:\Users\wenje\AppData\Roaming\Anki2\账户 1\collection.anki2'
stamp = datetime.datetime.now().strftime('%Y%m%d-%H%M')
shutil.copy2(p, p + '.bak-susp3-' + stamp)
for ext in ['-shm', '-wal']:
    q = p + ext
    if os.path.exists(q):
        shutil.copy2(q, q + '.bak-susp3-' + stamp)

con = sqlite3.connect(p)
con.create_collation('unicase', lambda a, b: (a.lower() > b.lower()) - (a.lower() < b.lower()))
did = con.execute("select id from decks where name='泛函分析'").fetchone()[0]

# queue: -1 暂停; 第三章 faq::kp3.x 保持 queue 0 (新卡)
rows = con.execute("""select c.id, n.tags from cards c join notes n on c.nid=n.id
 where c.did=?""", (did,)).fetchall()
suspend = 0
keep = 0
for cid, tag in rows:
    if tag.startswith('faq::kp3.'):
        con.execute('update cards set queue=0, type=0 where id=?', (cid,))
        keep += 1
    else:
        con.execute('update cards set queue=-1 where id=?', (cid,))
        suspend += 1
con.commit()
print('keep ch3:', keep, 'suspend:', suspend)
for r in con.execute("""select n.tags, c.queue, count(*) from cards c join notes n on c.nid=n.id
 where c.did=? group by n.tags, c.queue order by n.tags""", (did,)):
    print(r)
con.close()
