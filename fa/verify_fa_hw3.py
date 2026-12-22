# -*- coding: utf-8 -*-
# 系统 Python 复核: 库三件套副本对照 cards_fa_hw3 源, 核字段/标签/队列/其他牌组未动.
import sqlite3, shutil, tempfile, os, sys, re, collections, pathlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.stdout.reconfigure(encoding="utf-8")
import cards_fa_hw3

COL = r"C:\Users\wenje\AppData\Roaming\Anki2\账户 1\collection.anki2"
d = tempfile.mkdtemp(); p = os.path.join(d, "c.anki2")
shutil.copy2(COL, p)
for suf in ("-wal", "-shm"):
    if os.path.exists(COL + suf):
        shutil.copy2(COL + suf, p + suf)
con = sqlite3.connect(p)
con.create_collation("unicase", lambda a, b: (a.lower() > b.lower()) - (a.lower() < b.lower()))

did = con.execute("select id from decks where name='泛函分析'").fetchone()[0]
rows = con.execute("""select c.id, c.due, c.queue, c.type, n.tags, n.flds, n.id
    from cards c join notes n on n.id=c.nid where c.did=? order by c.due""", (did,)).fetchall()
print("fa cards:", len(rows))

BAD = ["\\,", "\\boldsymbol", "\\langle", "\\rangle", "\\dfrac", "\\tfrac",
       "\\qquad", "\\lfloor", "\\rfloor", "\\lvert", "\\rvert", "\\lVert", "\\rVert",
       "\\mathbf", "\\widehat", "\\widetilde", "$$", "、", "`"]
src = {(f, b): tag for tag, f, b in cards_fa_hw3.CARDS}
errs = []
seen = set()
for cid, due, queue, ctype, tags, flds, nid in rows:
    parts = flds.split("\x1f")
    if len(parts) != 2:
        errs.append((cid, "字段数", len(parts))); continue
    a, b = parts
    tag = tags.split()[0]
    key = (a, b)
    if key not in src:
        errs.append((cid, "与源不匹配", tag, a[:40])); continue
    if src[key] != tag:
        errs.append((cid, f"tag 不符 {tag} vs {src[key]}"))
    seen.add(key)
    if queue != 0 or ctype != 0:
        errs.append((cid, f"队列态 queue={queue} type={ctype}"))
    if not (1 <= due <= 26):
        errs.append((cid, f"due={due}"))
    for name, s in (("f", a), ("b", b)):
        if not s.strip(): errs.append((cid, name, "空字段"))
        if s.count("$") % 2: errs.append((cid, name, "$ 不成对"))
        for bad in BAD:
            if bad in s: errs.append((cid, name, f"禁项 {bad}"))
        st = re.sub(r"<br\s*/?>", "", s).replace("&lt;", "").replace("&gt;", "").replace("&amp;", "")
        if "<" in st or ">" in st: errs.append((cid, name, "裸尖括号"))
        if "<br>" in s and "<br><br>" not in s: errs.append((cid, name, "单 <br>"))

missing = set(src) - seen
if missing:
    errs.append(("source", "源卡未落库", len(missing)))

# 其他牌组未动: 总笔记数与各牌组计数
total = con.execute("select count(*) from notes").fetchone()[0]
print("total notes:", total)
for name, n in con.execute("""select d.name, count(*) from cards c join decks d on d.id=c.did
    group by d.name order by d.name"""):
    print("  deck:", name, n)
print("revlog rows:", con.execute("select count(*) from revlog").fetchone()[0])

if errs:
    print("ERRORS:")
    for e in errs: print("  ", e)
    sys.exit(1)
print("DB verification OK; source cards all present:", len(seen))
