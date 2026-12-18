# -*- coding: utf-8 -*-
import sqlite3, re, sys, os
sys.path.insert(0, r"D:\Documents\wenje-anki\fa")
import cards_fa_ch3

DB = r"C:\Users\wenje\AppData\Roaming\Anki2\账户 1\collection.anki2"
con = sqlite3.connect("file:" + DB + "?mode=ro", uri=True)
con.create_collation("unicase", lambda a, b: (a.lower() > b.lower()) - (a.lower() < b.lower()))

rows = con.execute("""
select c.id, c.due, c.queue, n.tags, n.flds from cards c join notes n on n.id=c.nid
 join decks d on c.did=d.id where d.name='泛函分析' and n.tags like '%faq::kp3.%'
 order by c.due""").fetchall()
print("kp3 notes:", len(rows))

BAD = ["\\,", "\\boldsymbol", "\\langle", "\\rangle", "\\dfrac", "\\tfrac", "\\qquad",
       "\\epsilon", "\\lfloor", "\\rfloor", "\\lvert", "\\rvert", "\\mathbf",
       "\\overline", "\\hat", "\\tilde", "`"]
src = {(f, b): tag for tag, f, b in cards_fa_ch3.CARDS}
errs = []
seen = set()
for cid, due, queue, tags, flds in rows:
    parts = flds.split("\x1f")
    if len(parts) < 2:
        errs.append((cid, "字段数不足")); continue
    a, b = parts[0], parts[1]
    tag = tags.split()[0]
    # 按内容匹配源三元组 (字段存储顺序可能与 Front/Back 相反)
    match = None
    for (sf, sb), st in src.items():
        if (a == sf and b == sb) or (a == sb and b == sf):
            match = (st, sf, sb); break
    if not match:
        errs.append((cid, "与源不匹配", tag)); continue
    if match[0] != tag:
        errs.append((cid, f"tag 不符 {tag} vs {match[0]}"))
    seen.add((match[1], match[2]))
    for name, s in (("f", a), ("b", b)):
        if not s.strip():
            errs.append((cid, name, "空字段"))
        if s.count("$") % 2:
            errs.append((cid, name, "$ 不成对"))
        if "$$" in s:
            errs.append((cid, name, "含 $$"))
        if "、" in s:
            errs.append((cid, name, "含顿号"))
        sm = re.sub(r"\\begin\{pmatrix\}.*?\\end\{pmatrix\}", "", s)
        if re.search(r"\\\\", sm):
            errs.append((cid, name, "双反斜杠"))
        st = re.sub(r"<br\s*/?>", "", sm)
        st = st.replace("&lt;", "").replace("&gt;", "").replace("&amp;", "")
        if "<" in st or ">" in st:
            errs.append((cid, name, "裸尖括号"))
        if "<br>" in s and "<br><br>" not in s:
            errs.append((cid, name, "单 <br>"))
        for bad in BAD:
            if bad in s:
                errs.append((cid, name, f"禁项 {bad}"))
        if re.search(r"\\big(?![a-z])", s):
            errs.append((cid, name, "尺寸命令 \\big"))

missing = set(src) - seen
if missing:
    errs.append(("source", "源卡未落库", len(missing)))

susp = con.execute("""select count(*) from cards c join notes n on n.id=c.nid
 join decks d on c.did=d.id where d.name='泛函分析' and c.queue=-1""").fetchone()[0]
active = con.execute("""select count(*) from cards c join notes n on n.id=c.nid
 join decks d on c.did=d.id where d.name='泛函分析' and c.queue=0""").fetchone()[0]
dues = [r[1] for r in rows]
print("due 序列:", dues)
print("suspended:", susp, "active new:", active)
from collections import Counter
print(Counter(r[3].split()[0] for r in rows))
if errs:
    print("ERRORS:")
    for e in errs: print(" ", e)
    sys.exit(1)
print("DB verification OK")
