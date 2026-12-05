"""Writes data/mvkind.js: what kind of record each border change is, where it is not an ordinary change of hands.
Run from who-invaded-whom-src after audit_moves.py has written mvaudit/audit.json.
  s  the same land under a new name, a new ruling house or a new government; no land was taken from another state
  o  the two outlines overlap: the losing state still holds this land in the border data after the change, so nothing passed
  x  no such change happened, by what is known (the border data's outline or label is wrong here)
  l  a real change, but the border data names the wrong state on one side
  d  doubtful: the record is thin, or the change may not have happened as drawn
Order of precedence when several apply: x, o, s, l, d."""
import json, re, glob, sys
sys.path.insert(0, 'mvaudit'); from decisions import *
B = json.load(open('borders.json')); N = B['names']
A = json.load(open('mvaudit/audit.json'))
W = {}
for f in glob.glob('data/moves*.js'):
    for m in re.finditer(r'^"(-?\d+\|[^"]*)"\s*:\s*"((?:[^"\\]|\\.)*)"', open(f).read(), re.M): W[m.group(1)] = m.group(2)
def lines(fn): return [l.split(' ', 1)[1].split(' ::')[0].rsplit(' ', 1)[0] if fn == 'S' else l.split(' ', 1)[1].split(' ::')[0] for l in open('mvaudit/%s.txt' % fn).read().splitlines()]
SL, XL = lines('S'), lines('X')
K = {}
def put(k, c):
    order = 'xosld'
    if k not in K or order.index(c) < order.index(K[k]): K[k] = c
for i, k in enumerate(SL):
    if i not in S_KEEP: put(k, 's')
for i, k in enumerate(XL):
    if i in X_X: put(k, 'x')
    elif i in X_S: put(k, 's')
    elif i in X_L: put(k, 'l')
    elif i in X_D: put(k, 'd')
for k, v in A.items():
    if v['kept'] >= 0.5: put(k, 'o')
# Round seventy-seven: the lists A.txt, B.txt and C.txt, written once by list_a.py and the round's own listing and kept as files
# Round eighty-five: F.txt carries an area and a flag of one or two words after the key, so the key is cut at the area instead
def keysF():
    return [re.sub(r' \d+ \[.*$', '', l.split(' ', 1)[1].split(' ::')[0]) for l in open('mvaudit/F.txt').read().splitlines()]
def keys2(fn, drop): return [l.split(' ', 1)[1].split(' ::')[0].rsplit(' ', drop)[0] if drop else l.split(' ', 1)[1].split(' ::')[0] for l in open('mvaudit/%s.txt' % fn).read().splitlines()]
for fn, drop, sets in (('A', 2, (A_S, A_X, A_L, A_D)), ('B', 3, (B_S, B_X, B_L, B_D)), ('C', 0, (C_S, C_X, C_L, C_D)), ('D', 1, (set(), D_X, D_L, D_D)), ('E', 0, (set(), E_X, E_L, set())), ('H', 2, (H_S, H_X, H_L, H_D))):
    kk = keys2(fn, drop)
    for st, c in zip(sets, 'sxld'):
        for i in st: put(kk[i], c)
    if fn == 'H':
        for i in H_O: put(kk[i], 'o')   # the Hyksos and the Fifteenth Dynasty are one state drawn twice, so the second change is a double count
    assert not (sets[0] & sets[1]) and not ((sets[0] | sets[1]) & (sets[2] | sets[3])) and not (sets[2] & sets[3]), fn
kk = keysF()
for st, c in zip((F_S, F_X, F_L, F_D), 'sxld'):
    for i in st: put(kk[i], c)
assert not (F_S & F_X) and not ((F_S | F_X) & (F_L | F_D)) and not (F_L & F_D)
# round eighty-six: the note screen over the changes nobody had looked at (mvaudit/screen_notes.py); keys, not line numbers
for st, c in ((G_S, 's'), (G_X, 'x'), (G_L, 'l'), (G_D, 'd')):
    for k in st: put(k, c)
for k, t in W.items():
    if k in XL or k in K: continue
    bd = ' '.join(s for s in re.findall(r'[^.]*\.', t) if re.search(r'border data|record|relabel', s, re.I))
    if re.search(r'relabell?ing', bd, re.I): put(k, 's')
    elif re.search(r'doubtful|record[^.]{0,40}thin|is thin', bd, re.I): put(k, 'd')
keys = {f"{m[8] if len(m) > 8 and m[8] != '' else m[0]}|{N[m[1]]}|{N[m[2]]}" for m in B['moves']}   # round 87: index 8 holds the key year of a retimed change
# round 89: after a rebuild, a change whose key changed carries its old key (data/mvalias.js, written by build_borders.py --old)
import json as _j
ALIAS = _j.loads(re.search(r'WI\.mvalias = (\{.*?\});', open('data/mvalias.js').read(), re.S).group(1))
keys = {ALIAS.get(k, k) for k in keys}
bad = [k for k in K if k not in keys]
assert not bad, bad[:5]
from collections import Counter
print(Counter(K.values()), len(K))
out = '/* Round seventy-six: what kind of record each border change is, where it is not an ordinary change of hands. Built by\n   mvaudit/build_mvkind.py from the outline audit (mvaudit/audit_moves.py) and hand decisions (mvaudit/decisions.py). Codes:\n   s same land under a new name or ruling house; o outlines overlap, nothing passed; x no such change happened; l real change,\n   wrong state named; d doubtful. Keys as in data/moves*.js. */\nWI.mvkind = ' + json.dumps(dict(sorted(K.items())), ensure_ascii=False, indent=0) + ';\n'
open('data/mvkind.js', 'w').write(out)
