# -*- coding: utf-8 -*-
"审计: 讲义 md 每个条目是否已有对应卡(按条目标题里的关键词在卡面正背中找)"
import re, io, os, json

MD = r"D:\Documents\partial-differential-equations\textbooks\handout"
TSV = r"D:\Documents\wenje-anki\pde\cards.tsv"

cards = []
for line in io.open(TSV, encoding="utf-8"):
    line = line.rstrip("\n")
    if not line:
        continue
    f = line.split("\t")
    cards.append({"tag": f[0], "front": f[-2], "back": f[-1], "idx": len(cards) + 1})

HEAD = re.compile(r"^\*\*((?:定义|定理|推导|命题|注记|引理|例|证明)\s[\d.]+.*?)\*\*[:：]?\s*$")

items = []
for name in ["ch00.md", "ch01.md", "ch02.md", "ch03.md", "ch04.md", "ch05.md"]:
    path = os.path.join(MD, name)
    if not os.path.exists(path):
        continue
    lines = io.open(path, encoding="utf-8").read().split("\n")
    for i, l in enumerate(lines):
        m = HEAD.match(l.strip())
        if m:
            items.append({"file": name, "line": i + 1, "title": m.group(1)})

def keys(title):
    # 取括号内的中文短语, 以及整条标题去掉编号后的词
    par = re.findall(r"[（(]([^）)]*)[）)]", title)
    k = []
    for p in par:
        for seg in re.split(r"[,，:：、;；]", p):
            seg = seg.strip()
            seg = re.sub(r"\$[^$]*\$", "", seg).strip()
            if len(seg) >= 2:
                k.append(seg)
    return k

rows = []
for it in items:
    ks = keys(it["title"])
    hit = None
    for k in ks:
        for c in cards:
            if k in c["front"] + c["back"]:
                hit = c["idx"]
                break
        if hit:
            break
    rows.append((it["file"], it["title"], ks, hit))

ok = sum(1 for r in rows if r[3])
print("条目总数", len(rows), "关键词命中", ok, "未命中", len(rows) - ok)
cur = None
for f, t, ks, hit in rows:
    if f != cur:
        cur = f
        tot = sum(1 for r in rows if r[0] == f)
        h = sum(1 for r in rows if r[0] == f and r[3])
        print("\n== %s  条目 %d 命中 %d" % (f, tot, h))
    print("  %-52s %s" % (t[:52], ("卡#%d" % hit) if hit else "—  未命中"))
