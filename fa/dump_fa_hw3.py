# -*- coding: utf-8 -*-
# 从库三件套副本回写 fa/cards.tsv: 标签 \t 正面 \t 背面, 按 due 序, LF 行尾无表头.
import sqlite3, shutil, tempfile, os, sys, pathlib
sys.stdout.reconfigure(encoding="utf-8")
COL = r"C:\Users\wenje\AppData\Roaming\Anki2\账户 1\collection.anki2"
OUT = pathlib.Path(r"D:\Documents\wenje-anki\fa\cards.tsv")

d = tempfile.mkdtemp(); p = os.path.join(d, "c.anki2")
shutil.copy2(COL, p)
for suf in ("-wal", "-shm"):
    if os.path.exists(COL + suf):
        shutil.copy2(COL + suf, p + suf)
con = sqlite3.connect(p)
con.create_collation("unicase", lambda a, b: (a.lower() > b.lower()) - (a.lower() < b.lower()))
did = con.execute("select id from decks where name='泛函分析'").fetchone()[0]
rows = con.execute("""select c.due, n.tags, n.flds from cards c
    join notes n on n.id=c.nid where c.did=? order by c.due""", (did,)).fetchall()

lines = []
for due, tags, flds in rows:
    f, b = flds.split("\x1f")
    tag = " ".join(sorted(tags.split()))
    assert "\t" not in f and "\t" not in b
    lines.append("\t".join([tag, f.replace("\n", " "), b.replace("\n", " ")]))
con.close()

OUT.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
print("tsv rows:", len(lines), "->", OUT.name)
