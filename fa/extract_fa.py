# -*- coding: utf-8 -*-
# 从 homework/week*.md 的引用环境(blockquote)抽取教材条目, 生成 FA 知识点卡源.
# 一条目一卡; 只收 blockquote 里列出的定义/定理/引理/推论/命题/例/注, 习题头跳过.
import re, glob, os, collections

HW = r'D:\Documents\functional-analysis\homework'
ITEMS = r'D:\Documents\wenje-codes\archive\book_ocr\data\items.txt'
OUT = r'D:\Documents\wenje-anki\fa\cards_hw.py'

head_re = re.compile(r'^> \*\*(?P<rest>.*?)\*\*\s*$')
entry_re = re.compile(
    r'^(?P<typ>定义|引理|定理|推论|命题|注记|注|例)\s+(?P<num>[0-9]+\.[0-9]+\.[0-9]+)\s*(?:\((?P<name>.*)\))?$')

index = set()
for line in open(ITEMS, encoding='utf-8'):
    for m in re.finditer(r'(定义|引理|定理|推论|命题|例|注记|注)\s*([0-9]+\.[0-9]+\.[0-9]+)', line):
        index.add((m.group(1), m.group(2)))

entries = {}
order = []

def esc_angles(s):
    s = s.replace('&lt;', '\x00L\x00').replace('&gt;', '\x00G\x00').replace('&amp;', '\x00A\x00')
    s = s.replace('<', '&lt;').replace('>', '&gt;')
    return s.replace('\x00L\x00', '&lt;').replace('\x00G\x00', '&gt;').replace('\x00A\x00', '&amp;')

def strip_md_bold(s):
    # 数学段外的 **...** 去掉星号, 保留文字
    parts = re.split(r'(\$[^$]*\$)', s)
    for i, part in enumerate(parts):
        if not part.startswith('$'):
            parts[i] = re.sub(r'\*\*(.+?)\*\*', r'\1', part)
    return ''.join(parts)

def parse_file(path):
    week = os.path.basename(path)
    lines = open(path, encoding='utf-8').read().splitlines()
    i = 0
    while i < len(lines):
        m = head_re.match(lines[i])
        if not m:
            i += 1; continue
        rest = m.group('rest')
        if rest.startswith('习题'):
            i += 1; continue
        em = entry_re.match(rest)
        if em:
            typ, num, name = em.group('typ'), em.group('num'), (em.group('name') or '').strip()
            key = (typ, num)
        else:
            fm = re.match(r'^(.*?)\s*\(([0-9.]+)\)\s*$', rest)
            name = fm.group(1).strip() if fm else rest
            typ, num, key = '公式', '', 'formula:' + name
        paras, cur = [], []
        j = i + 1
        while j < len(lines) and lines[j].startswith('>'):
            txt = lines[j][1:].strip()
            if txt == '':
                if cur: paras.append(cur); cur = []
            else:
                cur.append(txt)
            j += 1
        if cur: paras.append(cur)
        if key not in entries:
            entries[key] = {'typ': typ, 'num': num, 'name': name, 'paras': paras,
                            'weeks': [], 'names': {name}}
            order.append(key)
        e = entries[key]
        e['weeks'].append(week)
        e['names'].add(name)
        if sum(len(x) for p in paras for x in p) > sum(len(x) for p in e['paras'] for x in p):
            e['paras'], e['name'] = paras, name
        i = j

for f in sorted(glob.glob(os.path.join(HW, 'week*.md'))):
    parse_file(f)

unmatched, empty, hygiene = [], [], []
cards = []
for key in order:
    e = entries[key]
    sec = '.'.join(e['num'].split('.')[:2]) if e['num'] else '1.2'
    tag = f'faq::kp{sec}'
    body = '<br><br>'.join(' '.join(p) for p in e['paras'])
    body = strip_md_bold(body)
    body = esc_angles(body)
    if not body:
        empty.append((e['typ'], e['num'], e['name']))
    if e['typ'] == '公式':
        front = f'{e["name"]}怎么写?'
    elif e['typ'] == '定义':
        front = f'什么是 {e["name"]}（{e["typ"]} {e["num"]}）?'
    elif e['typ'] == '例':
        front = f'例 {e["num"]}（{e["name"]}）给出了什么?'
    elif e['typ'] in ('注', '注记'):
        front = f'注 {e["num"]}（{e["name"]}）补充了什么?'
    else:
        front = f'{e["typ"]} {e["num"]}（{e["name"]}）怎么陈述?'
    cards.append((tag, front, body))
    if e['typ'] != '公式' and (e['typ'], e['num']) not in index:
        unmatched.append((e['typ'], e['num'], e['name']))
    issues = []
    if '$$' in body: issues.append('display-math')
    if '、' in body: issues.append('dunhao')
    if '\\,' in body: issues.append('thin-space-kept')
    if body.count('$') % 2: issues.append('dollar-unbalanced')
    if issues: hygiene.append((e['typ'], e['num'], e['name'], issues))

print('entries:', len(cards))
for s, n in sorted(collections.Counter(t for t, _, _ in cards).items()):
    print(f'  {s}: {n}')
print('\nnot in textbook index (例/注 豁免):')
for t, n, nm in unmatched: print(f'  {t} {n} {nm}')
print('\nempty body:', empty)
print('\nhygiene:')
for row in hygiene: print(' ', row)
print('\nname variants:')
for key, e in entries.items():
    if len(e['names']) > 1:
        print(f"  {e['typ']} {e['num']}: {sorted(e['names'])}")

with open(OUT, 'w', encoding='utf-8') as f:
    f.write('# -*- coding: utf-8 -*-\n')
    f.write('# 由 homework 引用环境自动抽取, 一条目一卡. (tag, 正面, 背面).\n')
    f.write('CARDS = [\n')
    for tag, front, body in cards:
        f.write(f'    ({tag!r}, {front!r}, {body!r}),\n')
    f.write(']\n')
print('\nwrote', OUT)
