# -*- coding: utf-8 -*-
"拆卡后的排期修复: 把新增的新卡按建卡顺序(章序+小点序)排到队首."
import sys, os
sys.path[0:0] = [r"D:\Anki\app_packages", r"D:\Anki\app", r"D:\Anki"]
import anki
anki.__path__.append(r"D:\Anki\app_packages\anki")
from anki.collection import Collection

COL = r"C:\Users\wenje\AppData\Roaming\Anki2\账户 1\collection.anki2"
DECK = "微分几何"
APPLY = os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)), "SPLIT-APPLY"))

col = Collection(COL)
did = col.decks.id(DECK)
cids = col.find_cards(f'deck:"{DECK}"')
new = [c for c in cids if col.get_card(c).type == 0 and col.get_card(c).queue == 0]
def chapter(note):
    m = [t for t in note.tags if t.startswith("dgeo::")]
    return int(m[0].split("::")[1]) if m else 99


new.sort(key=lambda c: (chapter(col.get_note(col.get_card(c).nid)), c))
print("cards:", len(cids), "new:", len(new),
      "due range:", min(col.get_card(c).due for c in new), max(col.get_card(c).due for c in new))

if APPLY:
    col.sched.reposition_new_cards(new, 1, 1, False, False)
    for i, c in enumerate(new[:3], 1):
        print(i, col.get_card(c).due, col.get_note(col.get_card(c).nid)["Front"][:40])
    print("after: due", min(col.get_card(c).due for c in new), max(col.get_card(c).due for c in new))
sys.stdout.flush()
os._exit(0)
