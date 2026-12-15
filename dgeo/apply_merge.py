# -*- coding: utf-8 -*-
"""追加合并小问到 14 张现有卡, 并把动过的卡重置为新卡.
裸 sqlite3 落库; 无 APPLY 标记文件只 dry-run.
跑法: pwsh run_dgeo_py.ps1 -Script apply_merge.py
"""
import sys, os, time, shutil, io, re, sqlite3

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))

COL = r"C:\Users\wenje\AppData\Roaming\Anki2\账户 1\collection.anki2"
DID = 1796599602482
APPLY = os.path.exists(os.path.join(HERE, "APPLY"))

from merge_cards import CARDS

FORBIDDEN = [r"\langle", r"\rangle", r"\left", r"\right", r"\,", "、"]

def plain(s):
    t = re.sub(r"<br\s*/?>", " ", s)
    t = re.sub(r"\$[^$]*\$", " ", t)
    t = re.sub(r"\*\*", "", t)
    return re.sub(r"\s+", " ", t).strip()[:100]

bad = []
for nid, fa, ba, old, new in CARDS:
    for name, txt in (("F", fa), ("B", ba), ("REPL", new)):
        if not txt:
            continue
        for pat in FORBIDDEN:
            if pat in txt:
                bad.append((nid, name, pat))
        p = re.sub(r"<br\s*/?>", "", txt)
        p = p.replace("&lt;", "").replace("&gt;", "").replace("&amp;", "")
        for ch in "<>&":
            if ch in p:
                bad.append((nid, name, "bare " + ch))
print("spec cards:", len(CARDS))
if bad:
    print("FORBIDDEN:", bad)
    sys.stdout.flush()
    os._exit(1)

if not APPLY:
    for nid, fa, ba, old, new in CARDS:
        print(nid, "F+", len(fa), "B+", len(ba), "REPL" if old else "")
    print("dry run: 建 APPLY 标记文件后才落库")
    sys.stdout.flush()
    os._exit(0)

stamp = time.strftime("%Y%m%d-%H%M%S")
for suf in ("", "-wal", "-shm"):
    src = COL + suf
    if os.path.exists(src):
        shutil.copy2(src, COL + ".bak-merge-" + stamp + suf)
print("backup:", COL + ".bak-merge-" + stamp)

con = sqlite3.connect(COL)
con.create_collation("unicase", lambda a, b: (a.lower() > b.lower()) - (a.lower() < b.lower()))
now = int(time.time() * 1000)
nids = [c[0] for c in CARDS]
touched_cids = []
changed = 0

for nid, fa, ba, old, new in CARDS:
    row = con.execute("select flds from notes where id=?", (nid,)).fetchone()
    if row is None:
        print("!! missing note", nid)
        sys.stdout.flush()
        os._exit(1)
    f, b = row[0].split("\x1f")
    if old is not None:
        if old not in b:
            print("!! replace anchor missing", nid)
            sys.stdout.flush()
            os._exit(1)
        b = b.replace(old, new)
    f = f + fa
    b = b + ba
    con.execute("update notes set flds=?, mod=?, usn=-1, sfld=? where id=?",
                 (f + "\x1f" + b, now, plain(f), nid))
    cids = [r[0] for r in con.execute("select id from cards where nid=?", (nid,))]
    touched_cids.extend(cids)
    changed += 1
    print("merged", nid, "cards", cids)

# 动过的卡退成新卡: 调度字段清零, usn=-1, 清复习日志
con.execute(
    "update cards set type=0, queue=0, ivl=0, factor=0, reps=0, lapses=0, "
    "left=0, odue=0, odid=0, usn=-1, mod=? where nid in (%s)" % ",".join("?" * len(nids)),
    [now] + nids)
con.execute("delete from revlog where cid in (%s)" % ",".join("?" * len(touched_cids)),
            touched_cids)

# 重排: queue=0 新卡按 nid 章序占 1..N; 暂停卡按原顺序顺延
new_cids = [r[0] for r in con.execute(
    "select id from cards where did=? and queue=0 order by nid", (DID,))]
for pos, cid in enumerate(new_cids, start=1):
    con.execute("update cards set due=? where id=?", (pos, cid))
susp_cids = [r[0] for r in con.execute(
    "select id from cards where did=? and queue=-1 order by due, id", (DID,))]
for pos, cid in enumerate(susp_cids, start=len(new_cids) + 1):
    con.execute("update cards set due=? where id=?", (pos, cid))

con.execute("update col set mod=?", (now,))
con.commit()

print("changed notes:", changed)
print("deck size:", con.execute("select count(*) from cards where did=?", (DID,)).fetchone()[0])
print("queue mix:", con.execute("select queue, count(*) from cards where did=? group by queue", (DID,)).fetchall())
print("new due:", con.execute("select nid, due from cards where did=? and queue=0 order by due", (DID,)).fetchall())
print("col mod/ls/usn:", con.execute("select mod,ls,usn from col").fetchone())
con.close()
sys.stdout.flush()
os._exit(0)
