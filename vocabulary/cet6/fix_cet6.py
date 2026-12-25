# -*- coding: utf-8 -*-
"""fix_cet6.py: 按 cet6.json 覆盖牌组「六级」已存在卡的背面 (按正面匹配).

用于卡面生成规则改过之后同步库内文本; 只改背面, 不动正反面以外字段与调度.
默认 dry-run, 环境变量 CET6_FIX=1 才写库.
"""
import json
import os
import re
import sys
from pathlib import Path

sys.path[0:0] = [r"D:\Anki\app_packages", r"D:\Anki\app", r"D:\Anki"]
import anki  # noqa: E402

anki.__path__.append(r"D:\Anki\app_packages\anki")

from anki.collection import Collection  # noqa: E402

HERE = Path(__file__).resolve().parent
DATA = HERE / "cet6.json"
COLL = r"C:\Users\wenje\AppData\Roaming\Anki2\账户 1\collection.anki2"
DECK = "六级"
APPLY = os.environ.get("CET6_FIX") == "1"


def key(s):
    return re.sub(r"\s+", "", s.replace("<br>", " ")).lower()


def main():
    cards = {key(c["front"]): c["back"] for c in json.loads(DATA.read_text(encoding="utf-8"))}
    col = Collection(COLL)
    changed = 0
    missing = 0
    for nid in col.find_notes("deck:\"%s\"" % DECK):
        note = col.get_note(nid)
        want = cards.get(key(note.fields[0]))
        if want is None:
            missing += 1
            continue
        if note.fields[1] != want:
            changed += 1
            print("fix:", note.fields[0])
            if APPLY:
                note.fields[1] = want
                col.update_note(note)
    print("changed:", changed, "unmatched:", missing)
    col.close()
    return 0


if __name__ == "__main__":
    sys.stdout.flush()
    code = main()
    sys.stdout.flush()
    os._exit(code)
