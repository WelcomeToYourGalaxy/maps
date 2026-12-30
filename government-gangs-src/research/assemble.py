#!/usr/bin/env python3
"""Check every record against its cached source article and write ../data/cases.json."""
import sys, re, json, importlib, os, urllib.parse
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
CACHE = os.path.join(HERE, 'wiki_cache')
fn = lambda t: os.path.join(CACHE, re.sub(r'[^\w\-]+', '_', t) + '.txt')


def cached(t):
    p = fn(t)
    if not os.path.exists(p):
        return None
    s = open(p).read()
    return '' if s == 'MISSING PAGE' else s


def page_text(spec):
    st = 'UNFETCHED'
    for t in spec.split('|'):
        tx = cached(t.strip())
        if tx:
            return t.strip(), tx, 'OK'
        if tx == '':
            st = 'MISSING'
    return None, '', st


out, status = [], {}
rep = {'miss': [], 'unf': [], 'nopage': []}
for mod in ['c_africa', 'c_mena', 'c_europe', 'c_asia', 'c_americas', 'c_oceania']:
    for c in importlib.import_module(mod).CASES:
        t, tx, st = page_text(c['page']); good = True
        if not t:
            (rep['unf'] if st == 'UNFETCHED' else rep['nopage']).append((c['c'], c['page'])); good = False
        else:
            for rx in c.get('v', []):
                if not re.search(rx, tx, re.I):
                    rep['miss'].append((c['c'], t, rx)); good = False
        for pg, rx in c.get('v2', []):
            t2, tx2, st2 = page_text(pg)
            if not t2:
                (rep['unf'] if st2 == 'UNFETCHED' else rep['nopage']).append((c['c'], pg)); good = False
            elif not re.search(rx, tx2, re.I):
                rep['miss'].append((c['c'], pg, rx)); good = False
        status[c['n']] = good
        x = {k: v for k, v in c.items() if k not in ('v', 'v2', 'page')}
        if not x.get('url'):
            title = t or c['page'].split('|')[0]
            x['url'] = 'https://en.wikipedia.org/wiki/' + urllib.parse.quote(title.replace(' ', '_'), safe="_(),'")
        out.append(x)
print(len(out), 'records; every check matched for', sum(status.values()))
for k, label in (('miss', 'check did not match'), ('nopage', 'no such article'), ('unf', 'article not in the cache yet')):
    print('--', label, len(rep[k]))
    for r in rep[k]:
        print('   ', r)
json.dump(out, open(os.path.join(HERE, '..', 'data', 'cases.json'), 'w'), ensure_ascii=False, indent=1)
json.dump({'checked': sorted(n for n, g in status.items() if g), 'unchecked': sorted(n for n, g in status.items() if not g)},
          open(os.path.join(HERE, 'check_status.json'), 'w'), ensure_ascii=False, indent=1)
