# -*- coding: utf-8 -*-
"FA 卡面归一(换行/顿号/裸尖括号), 不做拆分; 顺带打印新卡排序状态. 默认 dry-run."
import sys, os, re
sys.path[0:0] = [r"D:\Anki\app_packages", r"D:\Anki\app", r"D:\Anki"]
import anki
anki.__path__.append(r"D:\Anki\app_packages\anki")
from anki.collection import Collection

COL = r"C:\Users\wenje\AppData\Roaming\Anki2\账户 1\collection.anki2"
DECK = "泛函分析"
APPLY = os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)), "FA-APPLY"))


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


col = Collection(COL)
rows, changed = [], 0
for cid in col.find_cards(f'deck:"{DECK}"'):
    c, note = col.get_card(cid), col.get_note(col.get_card(cid).nid)
    f, b = norm(note["Front"]), norm(note["Back"])
    diff = (note["Front"], note["Back"]) != (f, b)
    changed += diff
    rows.append((c.type, c.queue, c.due, cid, note.id, note.tags, diff))
print("卡数", len(rows), "需改面", changed)
print("新卡", sum(1 for r in rows if r[2] == 0 and r[1] == 0), "暂停", sum(1 for r in rows if r[1] == -1))
new = sorted([r[0:5] for r in rows if r[1] == 0 and r[2] == 0], key=lambda x: x[2])
print("新卡 due", [r[2] for r in new])
print("新卡章", [t for r in rows if r[1] == 0 and r[2] == 0 for t in r[5] if t.startswith("fa")][:40])

if not APPLY:
    print("DRY-RUN")
    sys.stdout.flush()
    os._exit(0)

for cid in col.find_cards(f'deck:"{DECK}"'):
    note = col.get_note(col.get_card(cid).nid)
    f, b = norm(note["Front"]), norm(note["Back"])
    if (note["Front"], note["Back"]) != (f, b):
        note["Front"], note["Back"] = f, b
        col.update_note(note)
print("已归一")

news = sorted([(col.get_card(c).due, c) for c in col.find_cards(f'deck:"{DECK}"')
               if col.get_card(c).queue == 0], key=lambda x: x[0])
col.sched.reposition_new_cards([c for _, c in news], 1, 1, False, False)
print("新卡 due", min(col.get_card(c).due for _, c in news), max(col.get_card(c).due for _, c in news))
sys.stdout.flush()
os._exit(0)
