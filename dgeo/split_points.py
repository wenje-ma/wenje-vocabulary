# -*- coding: utf-8 -*-
"把每张小点拆成独立卡: 原笔记留第一点(保复习进度), 其余点各建一张新卡. 默认 dry-run."
import sys, os, re
sys.path[0:0] = [r"D:\Anki\app_packages", r"D:\Anki\app", r"D:\Anki"]
import anki
anki.__path__.append(r"D:\Anki\app_packages\anki")
from anki.collection import Collection

COL = r"C:\Users\wenje\AppData\Roaming\Anki2\账户 1\collection.anki2"
DECK = "微分几何"
APPLY = os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)), "SPLIT-APPLY"))

# 少数卡的正面与背面条数不齐, 按语义合并后再配 (索引从 1 起, 只合连续项)
MERGE_FRONT = {1796736848290: [(5, 6)]}
MERGE_BACK = {1796736848268: [(1, 2)]}


def norm(s):
    s = s.replace("\r\n", "\n").replace("\r", "\n")
    s = re.sub(r"[ \t]*\n[ \t]*(?=<br)", "", s)      # 裸换行紧接 <br>, 属残留, 删掉
    s = re.sub(r"<br\s*>\s*<br\s*>", "<br><br>", s)  # 统一双 br
    s = s.replace("\n", "<br><br>")
    return s.strip()


def bullets(s):
    s = norm(s)
    parts = s.split("<br><br>")
    out, cur = [], None
    for p in parts:
        if p.startswith("- "):
            if cur is not None:
                out.append(cur)
            cur = [p[2:]]
        elif cur is None:
            cur = [p]
        else:
            cur.append(p)
    if cur is not None:
        out.append(cur)
    res = ["<br><br>".join(x).strip() for x in out]
    return [re.sub(r"(<br><br>)+$", "", x).strip() for x in res]


def merge(items, groups):
    if not groups:
        return items
    drop = set()
    res = list(items)
    for i, j in groups:
        res[i - 1] = "<br><br>".join([items[k - 1] for k in range(i, j + 1)])
        drop |= set(range(i + 1, j + 1))
    return [x for k, x in enumerate(res, 1) if k not in drop]


col = Collection(COL)
did = col.decks.id(DECK)
model = col.models.get(col.get_note(col.find_notes(f'deck:"{DECK}"')[0]).mid)
print("model:", model["name"], [f["name"] for f in model["flds"]])

nids = sorted(col.find_notes(f'deck:"{DECK}"'),
              key=lambda x: (col.get_card(col.find_cards(f"nid:{x}")[0]).due, x))
plan, news, problems = [], [], []
for nid in nids:
    note = col.get_note(nid)
    f, b = note["Front"], note["Back"]
    fb = merge(bullets(f), MERGE_FRONT.get(nid))
    bb = merge(bullets(b), MERGE_BACK.get(nid))
    if len(fb) != len(bb):
        problems.append((nid, len(fb), len(bb)))
        continue
    plan.append((nid, note, list(zip(fb, bb))))

print("notes:", len(nids), "planned:", len(plan), "problems:", problems)
print("pairs:", sum(len(p[2]) for p in plan), "single-point notes:",
      sum(1 for p in plan if len(p[2]) == 1))

for nid, note, pairs in plan:
    print(f"nid {nid} {note.tags} -> {len(pairs)}")
    for i, (q, a) in enumerate(pairs, 1):
        print(f"   {i}. {q[:52]} || {a[:40]}")

if not APPLY:
    print("\nDRY-RUN, 设 SPLIT_APPLY=1 落库")
    sys.stdout.flush()
    os._exit(0)

new_cids = []
for nid, note, pairs in plan:
    old = (note["Front"], note["Back"])
    note["Front"], note["Back"] = pairs[0]
    if (note["Front"], note["Back"]) != old:
        res = col.update_note(note)
        if res is not None and hasattr(res, "count") and res.count:
            problems.append(("update", nid, res))
    for q, a in pairs[1:]:
        n = col.new_note(model)
        n["Front"], n["Back"] = q, a
        n.tags = note.tags
        col.add_note(n, did)
        new_cids.append(col.find_cards(f"nid:{n.id}")[0])

col.sched.reposition_new_cards(new_cids, starting_from=1, step=1, randomize=False, shift=False)
print("new cards:", len(new_cids), "due", min(col.get_card(c).due for c in new_cids),
      max(col.get_card(c).due for c in new_cids))
print("deck cards now:", len(col.find_cards(f'deck:"{DECK}"')))
print("problems:", problems)
sys.stdout.flush()
os._exit(0)
