#!/usr/bin/env python3
"""Apply a checked file's "scalar_fixes" (lat, lng, point) and "structural_fixes" (lenders_remove_names
plus companies_add) to window.CASES; neither merge.py nor merge_textfix.py can. Idempotent.
python3 apply_scalar_structural.py <checked.json> [--dry-run]"""
import json, os, sys
S = os.path.dirname(os.path.abspath(__file__)) + '/'
src = json.load(open(sys.argv[1])); dry = '--dry-run' in sys.argv
s = open(S + 'base.html', encoding='utf-8').read(); dec = json.JSONDecoder()
i = s.index('window.CASES = ') + 15; C, n = dec.raw_decode(s[i:]); by = {c['id']: c for c in C}
for cid, f in (src.get('scalar_fixes') or {}).items():
    c = by[cid]
    for k in ('lat', 'lng', 'point'):
        if k in f and c.get(k) != f[k]:
            print('%s.%s: %r -> %r' % (cid, k, str(c.get(k))[:60], str(f[k])[:60])); c[k] = f[k]
for cid, f in (src.get('structural_fixes') or {}).items():
    c = by[cid]
    for name in f.get('lenders_remove_names', []):
        before = len(c['lenders']); c['lenders'] = [x for x in c['lenders'] if x.get('name') != name]
        print('%s: removed lender %r (%d)' % (cid, name, before - len(c['lenders'])))
    have = {x['name'] for x in c.get('companies') or []}
    for co in f.get('companies_add', []):
        if co['name'] not in have:
            c.setdefault('companies', []).append(co); print('%s: added company %r' % (cid, co['name']))
if not dry:
    s = s[:i] + json.dumps(C, ensure_ascii=False, separators=(',', ':')) + s[i + n:]
    open(S + 'base.html', 'w', encoding='utf-8').write(s)
