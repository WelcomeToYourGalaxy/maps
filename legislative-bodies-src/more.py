#!/usr/bin/env python3
"""Earlier members, candidates and ratings for each country's card.
    python3 -I more.py [OFFICIALS_DIR]      (default: officials/ beside this file)
Writes ../legislative-bodies/more/<ISO3>.json, read by the page when a country is opened:
  past   earlier members who are not sitting now, by chamber and term
  cand   people recorded as candidates since 2015 who are not sitting now
  rated  members scored on their own recorded votes, where a chamber publishes them
  pr     parties with ratings from V-Party
The sitting members themselves go into the country's main file through assemble.py."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
OFFDIR = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, 'officials')
OUT = os.path.join(HERE, '..', 'legislative-bodies', 'more')
OFFNAME = {}
os.makedirs(OUT, exist_ok=True)
tot = {'past': 0, 'cand': 0, 'rated': 0, 'files': 0}
for fn in sorted(os.listdir(OFFDIR)):
    if len(fn) != 8 or not fn.endswith('.json') or fn == 'XKS.json': continue      # Kosovo's fuller file is XKX
    o = json.load(open(os.path.join(OFFDIR, fn), encoding='utf-8'))
    m = {'past': o.get('past', []), 'cand': o.get('cand', []), 'rated': o.get('rated', []),
         'pr': [[p['n'], p['r']] for p in o.get('parties', []) if p.get('r')]}
    if not (m['past'] or m['cand'] or m['rated'] or m['pr']): continue
    iso = fn[:3]
    json.dump(m, open(os.path.join(OUT, OFFNAME.get(iso, iso) + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    tot['files'] += 1
    tot['past'] += sum(len(g['m']) for g in m['past']); tot['cand'] += sum(len(g['m']) for g in m['cand']); tot['rated'] += sum(len(g['m']) for g in m['rated'])
json.dump(tot, open(os.path.join(OUT, 'index.json'), 'w'))
print(tot)
