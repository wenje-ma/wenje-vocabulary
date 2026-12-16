# -*- coding: utf-8 -*-
"""直接以 sqlite 写入泛函分析卡组: 复刻现有 note/card 结构, 保证 tsv 与库一致."""
import sqlite3, pathlib, time, hashlib, random, string

COL = r'C:\Users\wenje\AppData\Roaming\Anki2\账户 1\collection.anki2'
TSV = pathlib.Path(r'D:\Documents\wenje-anki\fa\cards.tsv')
DECK = '泛函分析'
MID = 1795778621728

rows = [l.split('\t') for l in TSV.read_text(encoding='utf-8').splitlines() if l.strip()]
print('tsv rows:', len(rows))

con = sqlite3.connect(COL)
con.create_collation('unicase', lambda a, b: (a.lower() > b.lower()) - (a.lower() < b.lower()))
did = con.execute("select id from decks where name=?", (DECK,)).fetchone()[0]
print('did', did)

def guid():
    alphabet = string.ascii_letters + string.digits + '=_-'
    return ''.join(random.choice(alphabet) for _ in range(10))

now_ms = int(time.time() * 1000)
now_s = now_ms // 1000
added = 0
for idx, (tag, front, back) in enumerate(rows):
    nid = now_ms + idx
    flds = front + '\x1f' + back
    csum = int(hashlib.md5(front.encode('utf-8')).hexdigest()[:8], 16)
    con.execute(
        'insert into notes (id, guid, mid, mod, usn, tags, flds, sfld, csum, flags, data) values (?,?,?,?,?,?,?,?,?,?,?)',
        (nid, guid(), MID, now_s, -1, tag, flds, front, csum, 0, ''))
    con.execute(
        '''insert into cards (id, nid, did, ord, mod, usn, type, queue, due, ivl, factor,
           reps, lapses, left, odue, odid, flags, data)
           values (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)''',
        (nid, nid, did, 0, now_s, -1, 0, 0, added + 1, 0, 0, 0, 0, 0, 0, 0, 0, '{}'))
    added += 1

con.commit()
print('notes/cards added:', added)
print('deck count:', con.execute('select count(*) from cards where did=?', (did,)).fetchone()[0])
con.close()
