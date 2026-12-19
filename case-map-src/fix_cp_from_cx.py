#!/usr/bin/env python3
"""Add to a case's `cp` (complaint offices) every office its own `cx` names. merge.py does this
for links it makes itself; 21 cases had cx rows whose office was missing from cp, from older hand
edits. Idempotent. python3 fix_cp_from_cx.py [--dry-run]"""
import json, os, sys
f = os.path.dirname(os.path.abspath(__file__)) + '/base.html'
s = open(f, encoding='utf-8').read(); d = json.JSONDecoder()
i = s.index('window.CASES = ') + 15; C, n = d.raw_decode(s[i:])
fixed = []
for c in C:
    for h in c.get('cx') or []:
        if h[0] not in c.setdefault('cp', []):
            c['cp'].append(h[0]); fixed.append((c['id'], h[0]))
print('added', len(fixed), fixed)
if '--dry-run' not in sys.argv and fixed:
    s = s[:i] + json.dumps(C, ensure_ascii=False, separators=(',', ':')) + s[i + n:]
    open(f, 'w', encoding='utf-8').write(s)
