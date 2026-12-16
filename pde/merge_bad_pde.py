# -*- coding: utf-8 -*-
"PDE 1796781503687: 前两问共用同一答案 -> 合并为一点再拆成 3 张, 全部新卡重排 due 1..80"
import sys, os, re
sys.path[0:0] = [r"D:\Anki\app_packages", r"D:\Anki\app", r"D:\Anki"]
import anki
anki.__path__.append(r"D:\Anki\app_packages\anki")
from anki.collection import Collection

COL = r"C:\Users\wenje\AppData\Roaming\Anki2\账户 1\collection.anki2"
DECK = "偏微分方程"
BAD = 1796781503687
MERGE_FRONT = [(0, 1)]          # 第1,2小问同一答案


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


def chap(note):
    for t in note.tags:
        if t.startswith("pde::"):
            return int(t.split("::")[1])
    return 99


col = Collection(COL)
did = col.decks.id(DECK)
note = col.get_note(BAD)
model = col.models.get(note.mid)
fb, bb = bullets(norm(note["Front"])), bullets(norm(note["Back"]))
print("F", len(fb), "B", len(bb))

fq = [fb[0] + "; " + fb[1]] + fb[2:]
order = [0, 2, 3]
print("合并后点数", len(fq), "答案数", len(bb))
assert len(fq) == len(bb), (len(fq), len(bb))

note["Front"], note["Back"] = fq[0], bb[0]
col.update_note(note)
new = []
for q_, a_ in zip(fq[1:], bb[1:]):
    n = col.new_note(model)
    n["Front"], n["Back"] = q_, a_
    n.tags = note.tags
    col.add_note(n, did)
    new.append(col.find_cards(f"nid:{n.id}")[0])
    print("新增", q_[:44])

kp = []
for cid in col.find_cards(f'deck:"{DECK}"'):
    c = col.get_card(cid)
    nt = col.get_note(c.nid)
    if any(t.startswith("pde::") for t in nt.tags):
        kp.append((chap(nt), c.due, cid, c.nid))
kp.sort()
seq = []
for ch, due, cid, nid in kp:
    if nid == BAD:
        seq += [cid] + new
    elif cid not in new:
        seq.append(cid)
print("kp", len(kp), "seq", len(seq))
col.sched.reposition_new_cards(seq, 1, 1, False, False)
print("due 唯一", len({col.get_card(c).due for c in seq}), "最大", max(col.get_card(c).due for c in seq))
print("牌组卡数", len(col.find_cards(f'deck:"{DECK}"')))
for cid in seq[30:36]:
    c = col.get_card(cid)
    print(" ", c.due, col.get_note(c.nid)["Front"][:50])
sys.stdout.flush()
os._exit(0)
