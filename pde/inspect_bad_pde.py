# -*- coding: utf-8 -*-
"查看并归一 PDE 未拆的坏卡 1796781503687"
import sys, os, re
sys.path[0:0] = [r"D:\Anki\app_packages", r"D:\Anki\app", r"D:\Anki"]
import anki
anki.__path__.append(r"D:\Anki\app_packages\anki")
from anki.collection import Collection

COL = r"C:\Users\wenje\AppData\Roaming\Anki2\账户 1\collection.anki2"
BAD = 1796781503687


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
note = col.get_note(BAD)
print("== FRONT ==")
for i, p in enumerate(note["Front"].split("<br><br>"), 1):
    print(i, p[:110])
print("== BACK ==")
for i, p in enumerate(note["Back"].split("<br><br>"), 1):
    print(i, p[:110])
f, b = norm(note["Front"]), norm(note["Back"])
note["Front"], note["Back"] = f, b
col.update_note(note)
print("归一后 FRONT 首 60:", note["Front"][:60])
sys.stdout.flush()
os._exit(0)
