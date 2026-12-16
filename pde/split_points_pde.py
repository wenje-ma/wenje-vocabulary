# -*- coding: utf-8 -*-
"PDE 知识点卡每小点拆一卡 + 卡面归一(换行/顿号/裸尖括号); 题卡只归一面不拆. 默认 dry-run."
import sys, os, re
sys.path[0:0] = [r"D:\Anki\app_packages", r"D:\Anki\app", r"D:\Anki"]
import anki
anki.__path__.append(r"D:\Anki\app_packages\anki")
from anki.collection import Collection

COL = r"C:\Users\wenje\AppData\Roaming\Anki2\账户 1\collection.anki2"
DECK = "偏微分方程"
APPLY = os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)), "PDE-APPLY"))


def norm(s):
    s = s.replace("\r\n", "\n").replace("\r", "\n")
    s = re.sub(r"[ \t]*\n[ \t]*(?=<br)", "", s)
    s = s.replace("\n", "<br><br>")
    s = re.sub(r"<br\s*>", "<br><br>", s)
    s = re.sub(r"(<br><br>)+", "<br><br>", s)
    s = re.sub(r"^(<br><br>)+|(<br><br>)+$", "", s).strip()
    s = s.replace("、", ", ").replace("<br><br>", "\x00")
    s = s.replace("<", "&lt;").replace(">", "&gt;")
    return s.replace("\x00", "<br><br>").strip()


def bullets(s):
    parts, out, cur = s.split("<br><br>"), [], None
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
    return ["<br><br>".join(x).strip() for x in out]


col = Collection(COL)
did = col.decks.id(DECK)
model = col.models.get(col.get_note(col.find_notes(f'deck:"{DECK}"')[0]).mid)


def chap(tags):
    for t in tags:
        if t.startswith("pde::"):
            return int(t.split("::")[1])
    return 99


kp, qq = [], []
for cid in col.find_cards(f'deck:"{DECK}"'):
    c, note = col.get_card(cid), col.get_note(col.get_card(cid).nid)
    rec = (c.due, cid, c.nid, c.type, c.queue, note)
    (kp if any(x.startswith("pde::") for x in note.tags) else qq).append(rec)
kp.sort(key=lambda x: (chap(x[5].tags), x[0], x[2]))
print("kp", len(kp), "题卡", len(qq), "题卡状态", {(x[3], x[4]) for x in qq})

plan, merged, bad = [], [], []
for due, cid, nid, t, q, note in kp:
    f, b = norm(note["Front"]), norm(note["Back"])
    fb, bb = bullets(f), bullets(b)
    if len(bb) > len(fb):
        bb[len(fb) - 1] = "<br><br>".join(bb[len(fb) - 1:])
        bb = bb[:len(fb)]
        merged.append(nid)
    if len(fb) != len(bb):
        bad.append((nid, len(fb), len(bb)))
        continue
    plan.append((cid, note, f, b, list(zip(fb, bb))))

print("可拆/可归一", len(plan), "坏", bad, "背面多余段并入末条", merged)
print("拆后点数", sum(len(p[4]) for p in plan), "多点卡", sum(1 for p in plan if len(p[4]) > 1))
for cid, note, f, b, pairs in plan:
    if len(pairs) > 1:
        print(f"  {note.tags} nid={note.id} -> {len(pairs)} 点 | {pairs[0][0][:40]}")

if not APPLY:
    print("DRY-RUN")
    sys.stdout.flush()
    os._exit(0)

order = []
for cid, note, f, b, pairs in plan:
    if len(pairs) > 1:
        note["Front"], note["Back"] = pairs[0]
        col.update_note(note)
        order.append(cid)
        for q_, a_ in pairs[1:]:
            n = col.new_note(model)
            n["Front"], n["Back"] = q_, a_
            n.tags = note.tags
            col.add_note(n, did)
            order.append(col.find_cards(f"nid:{n.id}")[0])
    else:
        if (note["Front"], note["Back"]) != (f, b):
            note["Front"], note["Back"] = f, b
            col.update_note(note)
        order.append(cid)

for due, cid, nid, t, q, note in qq:
    f, b = norm(note["Front"]), norm(note["Back"])
    if (note["Front"], note["Back"]) != (f, b):
        note["Front"], note["Back"] = f, b
        col.update_note(note)

col.sched.reposition_new_cards(order, 1, 1, False, False)
print("新卡", len(order), "due", min(col.get_card(c).due for c in order), max(col.get_card(c).due for c in order),
      "unique", len({col.get_card(c).due for c in order}))
print("牌组卡数", len(col.find_cards(f'deck:"{DECK}"')))
sys.stdout.flush()
os._exit(0)
