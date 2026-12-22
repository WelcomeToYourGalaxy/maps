#!/usr/bin/env python3
"""Remove a case a checker cut after it was merged: python3 cut_case.py <case-id> [--dry-run]

Deletes the case from window.CASES, its levers from ENT.lv/lvwhy, and its id from every complaint
record's `cs`. The complaint records themselves stay: a cut is recorded against the lead, never by
deleting the register. Prints what it removed. Re-running on a missing id does nothing."""
import json, os, sys
cid = [a for a in sys.argv[1:] if not a.startswith('--')][0]
dry = '--dry-run' in sys.argv
f = os.path.dirname(os.path.abspath(__file__)) + '/base.html'
s = open(f, encoding='utf-8').read(); d = json.JSONDecoder()

def span(name):
    i = s.index('window.%s = ' % name) + len('window.%s = ' % name)
    v, n = d.raw_decode(s[i:]); return i, n, v

out = {}
for name in ('CASES', 'ENT', 'CMP'):
    out[name] = span(name)
C = out['CASES'][2]; E = out['ENT'][2]; M = out['CMP'][2]
before = len(C)
C[:] = [c for c in C if c['id'] != cid]
lv = E.get('lv', {}).pop(cid, None) is not None
E.get('lvwhy', {}).pop(cid, None)
unl = []
for m in M:
    if cid in (m.get('cs') or []):
        m['cs'] = [x for x in m['cs'] if x != cid]; unl.append(m['k'])
print('removed case:', before - len(C), '| levers:', lv, '| complaint records unlinked:', unl)
if not dry and before != len(C):
    for name in sorted(out, key=lambda k: -out[k][0]):   # write back from the end of the file
        i, n, v = out[name]
        s = s[:i] + json.dumps(v, ensure_ascii=False, separators=(',', ':')) + s[i + n:]
    open(f, 'w', encoding='utf-8').write(s)
