# -*- coding: utf-8 -*-
"从库回写 PDE/FA 的 cards.tsv(三列: 标签 \\t 正面 \\t 背面), 并做残留格式统计"
import sys, os, re
sys.path[0:0] = [r"D:\Anki\app_packages", r"D:\Anki", r"D:\Anki\app"]
import anki
anki.__path__.append(r"D:\Anki\app_packages\anki")
from anki.collection import Collection

COL = r"C:\Users\wenje\AppData\Roaming\Anki2\账户 1\collection.anki2"
OUT = {"偏微分方程": r"D:\Documents\wenje-anki\pde\cards.tsv",
       "泛函分析": r"D:\Documents\wenje-anki\fa\cards.tsv"}


def key(tags, due, nid):
    t = sorted(tags)[0] if tags else "zzz"
    if t.startswith("pde::") or t.startswith("faq::kp"):
        num = re.findall(r"\d+", t)
        return (0, [int(x) for x in num] or [99], due, nid)
    num = re.findall(r"\d+", t)
    return (1, [int(x) for x in num] if num else [99], t, nid)


col = Collection(COL)
for deck, path in OUT.items():
    rows, stat = [], {"br_single": 0, "thin": 0, "dunhao": 0, "angle": 0, "multi": 0}
    for cid in col.find_cards(f'deck:"{deck}"'):
        c = col.get_card(cid)
        n = col.get_note(c.nid)
        tag = sorted(n.tags)[0] if n.tags else "zzz"
        rows.append((key(n.tags, c.due, c.nid), tag, n["Front"].replace("\t", " "), n["Back"].replace("\t", " ")))
        for fld in ("Front", "Back"):
            s = n[fld]
            pairs = s.count("<br><br>")
            if s.count("<br>") != 2 * pairs:
                stat["br_single"] += 1
            stat["thin"] += s.count("\\,")
            stat["dunhao"] += s.count("、")
            if "<" in s.replace("<br>", "") or ">" in s.replace("<br>", ""):
                stat["angle"] += 1
        if n["Front"].count("<br><br>- ") >= 1:
            stat["multi"] += 1
    rows.sort(key=lambda r: r[0])
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        for _, tag, f, b in rows:
            fh.write(f"{tag}\t{f}\t{b}\n")
    print(deck, "行数", len(rows), "首行标签", rows[0][1], "末行标签", rows[-1][1], stat,
          "→", os.path.basename(path))
sys.stdout.flush()
os._exit(0)
