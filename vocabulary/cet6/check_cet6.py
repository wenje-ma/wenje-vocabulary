# -*- coding: utf-8 -*-
"""check_cet6.py: 只读复核「六级」牌组 (系统 Python, 不 import anki).

用临时副本查, 连 -wal 一起拷, 否则读到旧状态.
"""
import json
import os
import re
import shutil
import sqlite3
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = Path(r"C:\Users\wenje\AppData\Roaming\Anki2\账户 1")
TMP = Path(os.environ["TEMP"]) / "cet6chk"
DECK = "六级"


def main():
    if TMP.exists():
        shutil.rmtree(TMP)
    TMP.mkdir(parents=True)
    for name in ("collection.anki2", "collection.anki2-wal", "collection.anki2-shm"):
        s = SRC / name
        if s.exists():
            shutil.copy2(s, str(TMP / ("c.anki2" + name[len("collection.anki2"):])))
    db = sqlite3.connect(str(TMP / "c.anki2"))
    db.create_collation("unicase", lambda a, b: (a.lower() > b.lower()) - (a.lower() < b.lower()))

    did = db.execute("select id from decks where name=?", (DECK,)).fetchone()
    print("deck:", did)
    (did,) = did
    rows = db.execute(
        "select c.id, c.due, c.type, c.queue, n.flds, n.tags, n.usn "
        "from cards c join notes n on n.id=c.nid where c.did=? order by c.due", (did,)).fetchall()
    print("cards:", len(rows))

    cards = json.loads((HERE / "cet6.json").read_text(encoding="utf-8"))
    expect = [c["front"] for c in cards]
    got = [r[4].split("\x1f")[0] for r in rows]
    print("front match in due order:", got == expect)
    print("type/queue set:", set((r[2], r[3]) for r in rows))
    print("due range:", min(r[1] for r in rows), max(r[1] for r in rows))
    print("notes with usn=-1:", sum(1 for r in rows if r[6] == -1))

    bad_angle = bad_full = bad_br = empty_back = 0
    for r in rows:
        flds = r[4].split("\x1f")
        back = flds[1]
        if not back.strip():
            empty_back += 1
        plain = back.replace("<br>", "\n")
        if re.search(r"[\u3000-\u303f\uff01-\uff5e]", back):
            bad_full += 1
        if re.search(r"<(?!/?br>)", plain) or ">" in plain:
            bad_angle += 1
        if re.search(r"(?<!<br>)<br>(?!<br>)", back) or back.startswith("<br>") or back.endswith("<br>"):
            bad_br += 1
    print("empty back:", empty_back, "fullwidth:", bad_full, "bare angle:", bad_angle, "single br:", bad_br)

    tags = {}
    for r in rows:
        for t in r[5].split():
            tags[t] = tags.get(t, 0) + 1
    print("tags:", tags)

    total_notes = db.execute("select count(*) from notes").fetchone()[0]
    total_cards = db.execute("select count(*) from cards").fetchone()[0]
    print("library notes/cards:", total_notes, total_cards)
    for r in db.execute("select d.name, count(*) from cards c join decks d on d.id=c.did group by d.name"):
        print("  ", r)
    for r in rows[:2] + rows[-2:]:
        print(r[1], "|", r[4].split("\x1f")[0], "|", r[4].split("\x1f")[1][:70])
    db.close()
    return 0


if __name__ == "__main__":
    sys.exit(main())
