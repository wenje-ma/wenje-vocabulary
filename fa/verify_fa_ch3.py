import sqlite3, re, sys
con = sqlite3.connect(r'file:C:\Users\wenje\AppData\Roaming\Anki2\账户 1\collection.anki2?mode=ro', uri=True)
con.create_collation('unicase', lambda a, b: (a.lower() > b.lower()) - (a.lower() < b.lower()))
rows = con.execute("""
select n.id, n.tags, n.flds from notes n join cards c on c.nid=n.id
 join decks d on c.did=d.id where d.name='泛函分析'
 order by c.due""").fetchall()
rows = [r for r in rows if r[1].split()[0].startswith("faq::kp3.")]
print("new ch3 notes:", len(rows))
errs = []
for nid, tags, flds in rows:
    parts = flds.split('\x1f')
    front, back = parts[0], parts[1]
    for name, s in (("front", front), ("back", back)):
        if s.count("$") % 2:
            errs.append((nid, name, "$ 不成对"))
        if "$$" in s:
            errs.append((nid, name, "含 $$"))
        if "、" in s:
            errs.append((nid, name, "含顿号"))
        st = re.sub(r"<br\s*/?>", "", s)
        if "<" in st or ">" in st:
            errs.append((nid, name, "裸尖括号"))
        if "<br>" in s and "<br><br>" not in s:
            errs.append((nid, name, "单 <br>"))
    print("due tag=", tags.strip(), "|", front[:26])
susp = con.execute("""select count(*) from cards c join notes n on c.nid=n.id
 join decks d on c.did=d.id where d.name='泛函分析' and c.queue=-1""").fetchone()[0]
active = con.execute("""select count(*) from cards c join notes n on c.nid=n.id
 join decks d on c.did=d.id where d.name='泛函分析' and c.queue=0""").fetchone()[0]
print("suspended:", susp, "active new:", active)
print("ERRORS:", errs if errs else "none")
con.close()
sys.exit(1 if errs else 0)
