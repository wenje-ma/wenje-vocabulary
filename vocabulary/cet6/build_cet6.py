# -*- coding: utf-8 -*-
"""从 ECDICT 生成六级大纲词汇卡面 tsv.

口径: 取 tag 含 cet4 或 cet6 的词 (六级大纲全量, 5805 词), 一卡一词,
卡面只留单词, 音标, 中文释义; 释义丢领域标签, 全角标点降半角, 顿号换 ", ";
新卡顺序按 COCA 词频 (frq) 升序, 缺失的排在末尾.
只读 ECDICT, 不碰 Anki 库.
"""
import csv
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE.parent / "data" / "ecdict.csv"
OUT_TSV = HERE / "cet6.tsv"
OUT_JSON = HERE / "cet6.json"

FULL2HALF = {
    "，": ", ", "。": ". ", "；": "; ", "：": ": ", "！": "! ", "？": "? ",
    "（": "(", "）": ")", "【": "[", "】": "]", "、": ", ",
    "“": '"', "”": '"', "‘": "'", "’": "'", "《": "\"", "》": "\"",
    "〈": "<", "〉": ">", "—": "-", "－": "-", "～": "~", "…": "...",
    "　": " ",
}

DOMAIN = re.compile(r"\[[^\[\]]{1,6}\]")


def norm_punct(s):
    for k, v in FULL2HALF.items():
        s = s.replace(k, v)
    s = re.sub(r"[ \t]+", " ", s)
    s = re.sub(r",\s*,", ",", s)
    s = s.strip(" ,;.")
    return s.strip()


def clean_translation(raw):
    """单行释义 -> 段落列表."""
    text = raw.replace("\\n", "\n")
    lines = []
    for ln in text.split("\n"):
        ln = DOMAIN.sub("", ln).strip()
        if not ln:
            continue
        ln = norm_punct(ln)
        if not ln:
            continue
        lines.append(ln)
    return lines


def phonetic_fmt(p):
    p = p.strip().strip("/")
    if not p:
        return ""
    return "/%s/" % p


def main():
    rows = []
    with open(SRC, encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            tags = (row.get("tag") or "").split()
            if "cet6" not in tags and "cet4" not in tags:
                continue
            rows.append((row, tags))

    seen = set()
    cards = []
    skipped = []
    for row, tags in rows:
        word = row["word"].strip()
        key = re.sub(r"\s+", "", word).lower()
        if key in seen:
            continue
        seen.add(key)
        lines = clean_translation(row["translation"])
        lines = [ln.replace("<", "&lt;").replace(">", "&gt;") for ln in lines]
        if not lines:
            skipped.append((word, "no translation"))
            continue
        back_parts = []
        ph = phonetic_fmt(row["phonetic"])
        if ph:
            back_parts.append(ph)
        back_parts.extend(lines)
        back = "<br><br>".join(back_parts)

        tag_list = ["cet6"]
        if "cet4" in tags:
            tag_list.append("cet4")

        def intval(k):
            v = (row.get(k) or "").strip()
            return int(v) if v.isdigit() and int(v) > 0 else 10 ** 9

        cards.append({
            "word": word,
            "front": word,
            "back": back,
            "phonetic": row["phonetic"].strip(),
            "tags": " ".join(tag_list),
            "frq": intval("frq"),
            "bnc": intval("bnc"),
            "in4": "cet4" in tags,
        })

    cards.sort(key=lambda c: (c["frq"], c["bnc"], c["word"].lower()))

    for i, c in enumerate(cards, 1):
        c["due"] = i

    with open(OUT_TSV, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, delimiter="\t", quoting=csv.QUOTE_MINIMAL)
        w.writerow(["单词", "音标", "释义", "标签", "牌组", "顺序"])
        for c in cards:
            w.writerow([c["front"], c["phonetic"], c["back"], c["tags"], "六级", c["due"]])

    with open(OUT_JSON, "w", encoding="utf-8") as f:
        json.dump(cards, f, ensure_ascii=False, indent=1)

    print("cards:", len(cards))
    print("cet6-only:", sum(1 for c in cards if not c["in4"]))
    print("in cet4:", sum(1 for c in cards if c["in4"]))
    print("no phonetic:", sum(1 for c in cards if not c["phonetic"]))
    print("no frq:", sum(1 for c in cards if c["frq"] == 10 ** 9))
    print("skipped:", skipped)
    print("max back len:", max(len(c["back"]) for c in cards))
    print("fullwidth left:", sum(1 for c in cards if re.search(r"[\u3000-\u303f\uff00-\uffef]", c["back"])))
    for c in cards[:3]:
        print(c["due"], c["front"], "|", c["back"])
    for c in cards[-2:]:
        print(c["due"], c["front"], "|", c["back"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
