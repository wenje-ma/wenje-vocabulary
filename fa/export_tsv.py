# -*- coding: utf-8 -*-
"""把 cards_new.py 导出为 tsv: tag, 正面, 背面; 数学比较符转义, 章序重排."""
import importlib.util, re, pathlib

spec = importlib.util.spec_from_file_location('cn', r'D:\Documents\wenje-anki\fa\cards_new.py')
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)

ORDER = [f'faq::kp1.{i}' for i in range(1, 7)] + \
        [f'faq::kp2.{i}' for i in range(1, 6)] + \
        [f'faq::kp3.{i}' for i in range(1, 4)] + \
        [f'faq::kp4.{i}' for i in range(1, 7)] + \
        [f'faq::kp{x}' for x in ['A', 'B', 'C', 'D', 'E', 'F', 'G']]

rank = {t: i for i, t in enumerate(ORDER)}
cards = sorted(m.CARDS, key=lambda c: rank.get(c[2], 99))
split = sorted(getattr(m, 'SPLIT_CARDS', []), key=lambda c: rank.get(c[2], 99))

def esc(s: str) -> str:
    # 保护 <br> 标签, 其余数学比较符转义
    s = s.replace('<br>', '\x00')
    s = s.replace('<', '&lt;').replace('>', '&gt;')
    s = s.replace('\x00', '<br>')
    return s

out = pathlib.Path(r'D:\Documents\wenje-anki\fa\cards.tsv')
lines = []
for f, b, t in cards:
    f, b = esc(f), esc(b)
    assert '\t' not in f and '\t' not in b
    assert f.count('$') % 2 == 0 and b.count('$') % 2 == 0
    lines.append('\t'.join([t, f, b]))
out.write_text('\n'.join(lines) + '\n', encoding='utf-8')
print('written', len(lines), 'cards')
from collections import Counter
print(Counter(c[2] for c in cards))
