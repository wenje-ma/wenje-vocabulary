# -*- coding: utf-8 -*-
r"""反向更新 fa/cards.tsv: 以 Anki 库副本为准拉取「泛函分析」牌组, 按章节标签排位落盘.

口径对齐 dump_tsv_fa.py: 标签 \t 正面 \t 背面, 无表头, 换行替成空格, LF 行尾;
排位对齐 export_tsv.py 的章节序, 组内按 nid 稳定排序.
"""
import sqlite3, shutil, tempfile, os, sys, pathlib, datetime

sys.stdout.reconfigure(encoding="utf-8")
COL = r"C:\Users\wenje\AppData\Roaming\Anki2\账户 1\collection.anki2"
OUT = pathlib.Path(r"D:\Documents\wenje-anki\fa\cards.tsv")

ORDER = [f'faq::kp1.{i}' for i in range(1, 7)] + \
        [f'faq::kp2.{i}' for i in range(1, 6)] + \
        [f'faq::kp3.{i}' for i in range(1, 4)] + \
        [f'faq::kp4.{i}' for i in range(1, 7)] + \
        [f'faq::kp{x}' for x in ['A', 'B', 'C', 'D', 'E', 'F', 'G']]
rank = {t: i for i, t in enumerate(ORDER)}

d = tempfile.mkdtemp()
p = os.path.join(d, "c.anki2")
shutil.copy2(COL, p)
for suf in ("-wal", "-shm"):
    if os.path.exists(COL + suf):
        shutil.copy2(COL + suf, p + suf)
con = sqlite3.connect(p)
con.create_collation("unicase", lambda a, b: (a.lower() > b.lower()) - (a.lower() < b.lower()))
did = con.execute("select id from decks where name='泛函分析'").fetchone()[0]
rows = con.execute("""select n.id, n.tags, n.flds from notes n
    join cards c on c.nid=n.id where c.did=? order by n.id""", (did,)).fetchall()

cards = []
for nid, tags, flds in rows:
    parts = flds.split("\x1f")
    assert len(parts) == 2, (nid, len(parts))
    f, b = parts
    tags = " ".join(sorted(tags.split()))
    f, b = f.replace("\n", " "), b.replace("\n", " ")
    cards.append((rank.get(tags, 99), nid, tags, f, b))
con.close()

cards.sort(key=lambda c: (c[0], c[1]))

# 备份旧 tsv (gitignore: *.bak-*)
stamp = datetime.datetime.now().strftime("%Y%m%d-%H%M%S")
bak = OUT.with_name(OUT.name + f".bak-{stamp}")
if OUT.exists():
    shutil.copy2(OUT, bak)

lines = []
for _r, _nid, tags, f, b in cards:
    assert "\t" not in f and "\t" not in b, _nid
    assert f.count("$") % 2 == 0 and b.count("$") % 2 == 0, _nid
    lines.append("\t".join([tags, f, b]))

OUT.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
print("written", len(lines), "cards; backup:", bak.name)
from collections import Counter
print(Counter(c[2] for c in cards))
