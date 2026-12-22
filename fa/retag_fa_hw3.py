# -*- coding: utf-8 -*-
# fa 26 张习题卡标签: faq::hw::3 -> fa:<题号> (按正面精确匹配). 裸 sqlite, 默认 dry-run.
import sqlite3, sys, os, time, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.stdout.reconfigure(encoding="utf-8")
import cards_fa_hw3

DB = r"C:\Users\wenje\AppData\Roaming\Anki2\账户 1\collection.anki2"
DECK = "泛函分析"
APPLY = "--apply" in sys.argv or os.environ.get("FARETAG_APPLY") == "1"
now = int(time.time() * 1000)

con = sqlite3.connect(DB)
con.create_collation("unicase", lambda a, b: (a.lower() > b.lower()) - (a.lower() < b.lower()))
did = con.execute("select id from decks where name=?", (DECK,)).fetchone()[0]
rows = con.execute("""select n.id, n.tags, n.flds from notes n
    join cards c on c.nid=n.id where c.did=?""", (did,)).fetchall()
by_front = {}
for nid, tags, flds in rows:
    f = flds.split("\x1f")[0]
    by_front[f] = (nid, tags)

plan, missing = [], []
for tag, front, back in cards_fa_hw3.CARDS:
    if front not in by_front:
        missing.append(front[:50]); continue
    nid, old = by_front[front]
    plan.append((nid, old, tag, front[:45]))

print("deck notes:", len(rows), "source:", len(cards_fa_hw3.CARDS), "matched:", len(plan))
if missing:
    print("MISSING:"); [print("  ", m) for m in missing]; sys.exit(1)

for nid, old, tag, head in plan:
    print(f"  {old} -> {tag}  {head}")

if not APPLY:
    print("dry-run, 未写库")
    con.close(); sys.exit(0)

for nid, old, tag, _ in plan:
    con.execute("update notes set tags=?, mod=?, usn=-1 where id=?", (tag, now, nid))
    con.execute("insert or ignore into tags (tag, usn, collapsed, config) values (?, -1, 1, NULL)", (tag,))
# 旧标签若无引用则删定义
left = con.execute("select count(*) from notes where tags like '%faq::hw::3%'").fetchone()[0]
if left == 0:
    con.execute("delete from tags where tag='faq::hw::3'")
    print("removed stale tag def faq::hw::3")
con.commit()

# 复核
after = con.execute("""select n.tags from notes n join cards c on c.nid=n.id
    where c.did=?""", (did,)).fetchall()
import collections
print("after tag dist:", collections.Counter(t.split()[0] for (t,) in after))
bad = [t for (t,) in after if not re.match(r"^fa:3\.\d+-\d+$", t.split()[0])]
print("bad tags:", bad)
con.close()
print("written" if APPLY else "dry-run")
