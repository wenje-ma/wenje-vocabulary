import sqlite3, pathlib, hashlib

COL = r'C:\Users\wenje\AppData\Roaming\Anki2\账户 1\collection.anki2'
TSV = pathlib.Path(r'D:\Documents\wenje-anki\fa\cards.tsv')
DECK = '泛函分析'
rows = [l.split('\t') for l in TSV.read_text(encoding='utf-8').splitlines() if l.strip()]

con = sqlite3.connect(COL)
con.create_collation('unicase', lambda a, b: (a.lower() > b.lower()) - (a.lower() < b.lower()))
did = con.execute("select id from decks where name=?", (DECK,)).fetchone()[0]
existing_front = {r[0].split('\x1f')[0] for r in con.execute(
    "select n.flds from cards c join notes n on c.nid=n.id where c.did=?", (did,))}
print('residual front present?', '- 什么是疏朗集?<br><br>- 什么是第一纲集?<br><br>- 什么是第二纲集?' in existing_front)
missing = [(t, f, b) for t, f, b in rows if f not in existing_front]
print('missing:', [(t, f[:30]) for t, f, b in missing])

cur = con.execute("""select c.nid, n.tags, n.flds from cards c join notes n on c.nid=n.id
 where c.did=? and replace(trim(n.tags), ' ', '') like '%kp3.%'""", (did,)).fetchall()
fixed = 0
for nid, tag, flds in cur:
    tag = tag.strip()
    oldf = flds.split('\x1f')[0]
    is_old = oldf.startswith('- ')
    if is_old:
        cand = [m for m in missing if m[0].strip() == tag.strip()]
        print('residual', nid, repr(tag), repr(oldf[:30]), 'cand', len(cand))
        if cand:
            t, f, b = cand.pop(0)
            csum = int(hashlib.md5(f.encode('utf-8')).hexdigest()[:8], 16)
            con.execute('update notes set tags=?, flds=?, sfld=?, csum=? where id=?',
                        (t, f + '\x1f' + b, f, csum, nid))
            fixed += 1
con.commit()
print('fixed:', fixed)
con.close()
