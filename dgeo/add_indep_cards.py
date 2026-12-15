# -*- coding: utf-8 -*-
"""加独立知识点卡: 无 APPLY 标记文件只 dry-run 报告; 有标记才落库.
跑法: pwsh run_dgeo_py.ps1 -Script add_indep_cards.py
"""
import sys, os, time, shutil, io, re

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")
sys.path[0:0] = [os.path.dirname(os.path.abspath(__file__))]
sys.path[0:0] = [r"D:\Anki\app_packages", r"D:\Anki\app", r"D:\Anki"]
import anki
anki.__path__.append(r"D:\Anki\app_packages\anki")
from anki.collection import Collection

COL = r"C:\Users\wenje\AppData\Roaming\Anki2\账户 1\collection.anki2"
DECK = "微分几何"
NOTETYPE = "mdmath"
HERE = os.path.dirname(os.path.abspath(__file__))
APPLY = os.path.exists(os.path.join(HERE, "APPLY"))

from indep_cards import CARDS

# 卡面禁项自检
FORBIDDEN = [r"\langle", r"\rangle", r"\left", r"\right", r"\,", "、"]
bad = []
for tag, f, b in CARDS:
    for name, txt in (("F", f), ("B", b)):
        for pat in FORBIDDEN:
            if pat in txt:
                bad.append((tag, name, pat))
        # 裸尖括号与裸 & (实体写法除外, <br> 标签合法)
        plain = re.sub(r"<br\s*/?>", "", txt)
        plain = plain.replace("&lt;", "").replace("&gt;", "").replace("&amp;", "")
        for ch in "<>&":
            if ch in plain:
                bad.append((tag, name, "bare " + ch))

print("cards to add:", len(CARDS))
for tag, f, b in CARDS:
    print(" ", tag, "|", f[:46].replace("<br>", " "))
if bad:
    print("FORBIDDEN HITS:", bad)
    sys.stdout.flush()
    os._exit(1)

if not APPLY:
    print("dry run: 建 APPLY 标记文件后才落库")
    sys.stdout.flush()
    os._exit(0)

# 备份三件套
stamp = time.strftime("%Y%m%d-%H%M%S")
for suf in ("", "-wal", "-shm"):
    src = COL + suf
    if os.path.exists(src):
        shutil.copy2(src, COL + ".bak-indep-" + stamp + suf)
print("backup:", COL + ".bak-indep-" + stamp)

col = Collection(COL)
did = col.decks.id(DECK)
nt = col.models.by_name(NOTETYPE)
print("fields:", [fld["name"] for fld in nt["flds"]])

have = set()
for nid in col.find_notes(f'deck:"{DECK}"'):
    n = col.get_note(nid)
    have.add(n["Front"].strip())

added, cids = [], []
for tag, f, b in CARDS:
    if f.strip() in have:
        print("skip dup:", f[:40])
        continue
    note = col.new_note(nt)
    note["Front"] = f
    note["Back"] = b
    note.tags = [tag]
    col.add_note(note, did)
    added.append(note.id)
    cids.extend(note.card_ids())
    have.add(f.strip())

print("added notes:", len(added))
# 位置: 新知识点卡排在暂停题卡(位置 47 起)之前, 按 CARDS 章序
col.sched.reposition_new_cards(cids, 47, 1, False, True)
print("repositioned:", len(cids))
print("deck size:", len(col.find_cards(f'deck:"{DECK}"')))
print("col.mod", col.db.scalar("select mod from col"),
      "ls", col.db.scalar("select ls from col"),
      "usn", col.db.scalar("select usn from col"))
sys.stdout.flush()
col.close()
os._exit(0)
