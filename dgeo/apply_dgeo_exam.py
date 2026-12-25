# -*- coding: utf-8 -*-
# 把 12 张 2024/2025 真题题卡加入「微分几何」牌组; 新卡接在现有 48 张之后重排 due.
# 默认 dry-run, APPLY=1 才落库.
import sys, os, time, sqlite3
sys.path[0:0] = [r"D:\Anki\app_packages", r"D:\Anki\app", r"D:\Anki"]
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import anki
anki.__path__.append(r"D:\Anki\app_packages\anki")
from anki.collection import Collection
import cards_dgeo_exam as cards_new

COL = r"C:\Users\wenje\AppData\Roaming\Anki2\账户 1\collection.anki2"
DECK = "微分几何"
MID = 1795778621728
APPLY = "--apply" in sys.argv or os.environ.get("DGEXAM_APPLY") == "1"

col = Collection(COL)
did = col.decks.id(DECK)
before = len(col.find_notes(f'deck:"{DECK}"'))
print("before:", before, "to add:", len(cards_new.CARDS))

# 正面去重: 已存在则跳过
existing = [col.get_note(n).fields[0] for n in col.find_notes(f'deck:"{DECK}"')]
existing_norm = [f.replace("<br><br>", " ").strip() for f in existing]

model = col.models.get(MID)
added = 0
nids = []
for tag, front, back in cards_new.CARDS:
    if front.replace("<br><br>", " ").strip() in existing_norm:
        print("skip dup:", front[:50])
        continue
    note = col.new_note(model)
    note["Front"] = front
    note["Back"] = back
    note.tags = [tag]
    col.add_note(note, did)
    nids.append(note.id)
    added += 1
existing_norm += [f.replace("<br><br>", " ").strip() for _, f, _ in cards_new.CARDS]

print("added:", added)
if APPLY:
    # 新卡按源顺序重排到牌组新卡队列末尾
    new_cids = []
    for t, f, b in cards_new.CARDS:
        if f in [x.replace("<br><br>", " ").strip() for x in existing]:
            continue
        nid = next(n for n in col.find_notes(f'deck:"{DECK}"') if col.get_note(n).fields[0] == f)
        new_cids += [r[0] for r in col.db.execute(
            f"select id from cards where nid={nid}")]
    col.sched.reposition_new_cards(new_cids, 1, 1, False, False)
    print("after:", len(col.find_notes(f'deck:"{DECK}"')))
    col.save()
else:
    print("dry-run, not saved")
sys.stdout.flush()
os._exit(0)
