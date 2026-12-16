# -*- coding: utf-8 -*-
"把留在原卡上的 48 张复习卡重置为新卡, 191 张按章序 → 原卡序 → 小点序排 1..191. 默认 dry-run."
import sys, os, re, sqlite3
sys.path[0:0] = [r"D:\Anki\app_packages", r"D:\Anki\app", r"D:\Anki"]
import anki
anki.__path__.append(r"D:\Anki\app_packages\anki")
from anki.collection import Collection

COL = r"C:\Users\wenje\AppData\Roaming\Anki2\账户 1\collection.anki2"
PRE = r"C:\Users\wenje\AppData\Local\Doubao\User Data\Default\.doubao\agent_mode\workspace\.sessions\38460683680437506\agents\m_0cwrvNEylcc\snap\collection.anki2"
DECK = "微分几何"
APPLY = os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)), "RESET-APPLY"))
MERGE_FRONT = {1796736848290: [(5, 6)]}
MERGE_BACK = {1796736848268: [(1, 2)]}


def norm(s):
    s = s.replace("\r\n", "\n").replace("\r", "\n")
    s = re.sub(r"[ \t]*\n[ \t]*(?=<br)", "", s)
    s = re.sub(r"<br\s*>\s*<br\s*>", "<br><br>", s)
    return s.replace("\n", "<br><br>").strip()


def bullets(s):
    s = norm(s)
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


def merge(items, groups):
    if not groups:
        return items
    res, drop = list(items), set()
    for i, j in groups:
        res[i - 1] = "<br><br>".join(items[k - 1] for k in range(i, j + 1))
        drop |= set(range(i + 1, j + 1))
    return [x for k, x in enumerate(res, 1) if k not in drop]


pre = sqlite3.connect(PRE)
pre.create_collation("unicase", lambda a, b: (a.lower() > b.lower()) - (a.lower() < b.lower()))
pair_count = {}
for nid, flds in pre.execute("select id,flds from notes where tags like '%dgeo::%'"):
    f, b = flds.split("\x1f")[:2]
    fb = merge(bullets(f), MERGE_FRONT.get(nid))
    bb = merge(bullets(b), MERGE_BACK.get(nid))
    pair_count[nid] = len(fb) if len(fb) == len(bb) else -1
print("pre notes", len(pair_count), "pairs", sum(v for v in pair_count.values() if v > 0))

col = Collection(COL)
did = col.decks.id(DECK)


def chap(note):
    for t in note.tags:
        if t.startswith("dgeo::"):
            return int(t.split("::")[1])
    return 99


items = []
for cid in col.find_cards(f'deck:"{DECK}"'):
    c = col.get_card(cid)
    items.append({"cid": cid, "nid": c.nid, "due": c.due, "type": c.type, "queue": c.queue, "ch": chap(col.get_note(c.nid))})

parents = [i for i in items if i["type"] == 2]
sibs = sorted([i for i in items if i["type"] == 0], key=lambda i: i["nid"])
print("parents", len(parents), "sibs", len(sibs))

# 建卡顺序是 (due, nid) 全局排序后再逐小点建, 故分块也按这个顺序
creation = sorted(parents, key=lambda i: (i["due"], i["nid"]))
chunks, k = {}, 0
for p in creation:
    n = pair_count.get(p["nid"], 1) - 1
    chunks[p["nid"]] = [s["cid"] for s in sibs[k:k + n]]
    k += n
print("sibs used", k, "expected", sum(pair_count.get(p["nid"], 1) - 1 for p in parents))

groups = sorted(parents, key=lambda i: (i["ch"], i["due"], i["nid"]))
flat = []
for p in groups:
    flat.append(p["cid"])
    flat.extend(chunks[p["nid"]])

for p in [x for x in groups if x["nid"] in (1796736848313, 1796736848268)][:2]:
    print("组:", p["nid"], "点数", 1 + len(chunks[p["nid"]]))
    for c in [p["cid"]] + chunks[p["nid"]]:
        print("   ", col.get_note(col.get_card(c).nid)["Front"][:34])
print("flatten", len(flat))
print("chapters", {ch: sum(1 for i in flat if next(x["ch"] for x in items if x["cid"] == i) == ch) for ch in range(1, 11)})

if not APPLY:
    print("DRY-RUN")
    sys.stdout.flush()
    os._exit(0)

col.sched.forgetCards([i["cid"] for i in items if i["type"] == 2])
col.sched.reposition_new_cards(flat, 1, 1, False, False)
print("states", {(col.get_card(c).type, col.get_card(c).queue) for c in flat})
print("due", min(col.get_card(c).due for c in flat), max(col.get_card(c).due for c in flat),
      "unique", len({col.get_card(c).due for c in flat}))
print("first three:", [col.get_note(col.get_card(c).nid)["Front"][:26] for c in flat[:3]])
sys.stdout.flush()
os._exit(0)
