"""Write the compact govprofile.json the page reads."""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
CACHE = os.environ.get('GOVPROFILE_CACHE', os.path.join(HERE, '.cache'))
import json, re, sys, datetime
P = json.load(open(os.path.join(CACHE,'govprofile.json')))
F = json.load(open(os.path.join(CACHE,'features.json')))
out = {'built': datetime.date.today().isoformat(),
       'about': 'How each government is organised, written from the CIA World Factbook (public domain), each country’s '
                'constitution as published by the Constitute Project, the Inter-Parliamentary Union’s Parline chamber list, '
                'and hand corrections for the systems those sources describe out of date or too generally. Built by tools/build_govprofile.py.',
       'c': {}, 'byq': {}}
for iso, r in P.items():
    f = dict(r['facts'])
    f.pop('pr_only', None)
    ch = r.get('ch') or [c['name'] for c in F[iso]['parline'] if c.get('name')][:2]
    # The page writes "the " before each chamber; Parline gives Liberia's as "The Liberian Senate" (round 37).
    ch = [re.sub(r'^The ', '', c) for c in ch]
    rec = {'n': r['disp'], 'cls': r['cls'], 'leg': r['leg'], 'cos': r['cos'], 'hog': r['hog'], 'ch': ch,
           'p': r['parts'], 'f': f, 's': r['src']}
    out['c'][iso] = rec
    if r.get('q'): out['byq'][r['q']] = iso
json.dump(out, open(sys.argv[1], 'w'), ensure_ascii=False, separators=(',', ':'))
import os; print(os.path.getsize(sys.argv[1]), 'bytes')
