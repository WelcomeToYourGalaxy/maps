"""Round eighty-seven: draws a fixed random sample of dated claims from the map's written text, for a source check that sets an
error rate. 25 sentences each from four kinds of text: border-change notes (data/moves*.js), state histories (data/states*.js),
country histories (data/hand*.js), and accounts (data/events*.js and data/revise*.js). A claim is one sentence with a year in it that says
something about history (sentences about the border data itself, or about how the text was written, are left out).
Seed 87, so the same sample comes out every time. Writes mvaudit/sample100.txt."""
import re, glob, random, json
def strings(files):
    out = []
    for f in files:
        t = open(f, encoding='utf-8').read()
        for m in re.finditer(r'"((?:[^"\\]|\\.){60,})"', t):
            s = m.group(1).encode().decode('unicode_escape', errors='ignore') if '\\u' in m.group(1) else m.group(1)
            out.append((f.split('/')[-1], s.replace('\\"', '"').replace("\\'", "'")))
    return out
def sents(items):
    out = []
    for f, s in items:
        for x in re.split(r'(?<=[.!?])\s+(?=[A-Z])', s):
            if re.search(r'\b(1[0-9]{3}|20[0-2][0-9]|[1-9][0-9]{2})\b', x) and 40 <= len(x) <= 300 and '<' not in x and '|' not in x and not re.search(r'border data|the data\b|data\'s|This history is written|writer knows|record does not|labels? (?:is|are)', x): out.append((f, x.strip()))
    return out
random.seed(87)
groups = [
 ('border note', glob.glob('data/moves*.js')),
 ('state history', glob.glob('data/states*.js')),
 ('country history', glob.glob('data/hand*.js')),
 ('account', glob.glob('data/events*.js') + glob.glob('data/revise*.js')),
]
lines = []
for name, files in groups:
    pool = sents(strings(sorted(files)))
    for f, s in random.sample(pool, 25): lines.append('%s\t%s\t%s' % (name, f, s))
open('mvaudit/sample100.txt', 'w').write('\n'.join('%d\t%s' % (i + 1, l) for i, l in enumerate(lines)))
print(len(lines))
