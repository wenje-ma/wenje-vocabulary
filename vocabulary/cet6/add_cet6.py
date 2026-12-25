# -*- coding: utf-8 -*-
"""把 cet6.json 的词灌进牌组「六级」.

走官方 API: Collection -> decks.id -> new_note -> add_note.
按正面去重, 已存在的跳过. 落库后按 JSON 里的 due 顺序重排新卡.
默认 dry-run, 环境变量 CET6_APPLY=1 才写库.
"""
import json
import os
import re
import sys
from pathlib import Path

sys.path[0:0] = [r"D:\Anki\app_packages", r"D:\Anki\app", r"D:\Anki"]
import anki  # noqa: E402

anki.__path__.append(r"D:\Anki\app_packages\anki")

from anki.collection import Collection  # noqa: E402

HERE = Path(__file__).resolve().parent
DATA = HERE / "cet6.json"
COLL = r"C:\Users\wenje\AppData\Roaming\Anki2\账户 1\collection.anki2"
DECK = "六级"
MODEL = "mdmath"
APPLY = os.environ.get("CET6_APPLY") == "1"


def key(s):
    s = s.replace("<br>", " ")
    s = re.sub(r"\s+", "", s)
    return s.lower()


def main():
    cards = json.loads(DATA.read_text(encoding="utf-8"))
    col = Collection(COLL)
    nt = col.models.by_name(MODEL)
    if nt is None:
        print("model missing:", MODEL)
        return 2
    flds = [f["name"] for f in nt["flds"]]
    print("model fields:", flds)
    did = col.decks.id(DECK)
    print("deck:", DECK, did)

    existing = set()
    for nid in col.find_notes("deck:\"%s\"" % DECK):
        note = col.get_note(nid)
        existing.add(key(note.fields[0]))
    print("existing notes in deck:", len(existing))

    todo = [c for c in cards if key(c["front"]) not in existing]
    print("to add:", len(todo), "of", len(cards))
    if not APPLY:
        print("dry-run, sample:", todo[:2])
        col.close()
        return 0

    added = 0
    for c in todo:
        note = col.new_note(nt)
        note.fields[0] = c["front"]
        note.fields[1] = c["back"]
        note.tags = c["tags"].split()
        col.add_note(note, did)
        added += 1
        if added % 500 == 0:
            print("added", added)
    print("added total:", added)

    rows = col.db.all(
        "select c.id, n.flds from cards c join notes n on n.id=c.nid "
        "join decks d on d.id=c.did where d.name=? and c.type=0 and c.queue=0", DECK)
    order = {key(c["front"]): c["due"] for c in cards}
    pairs = []
    for cid, flds in rows:
        front = flds.split("\x1f")[0]
        pairs.append((order.get(key(front), 10 ** 9), cid))
    pairs.sort()
    cids = [cid for _, cid in pairs]
    print("new cards to reposition:", len(cids))
    if cids:
        col.sched.reposition_new_cards(cids, 1, 1, False, False)
        col.sched.reset()
    print("done")
    col.close()
    return 0


if __name__ == "__main__":
    sys.stdout.flush()
    code = main()
    sys.stdout.flush()
    os._exit(code)
