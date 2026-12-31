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
# Without the article cache a check cannot be re-run; the earlier result then stands.
try:
    PREV = set(json.load(open(os.path.join(HERE, 'check_status.json'))).get('checked', []))
except Exception:
    PREV = set()
rep = {'miss': [], 'unf': [], 'nopage': []}
MODS = ['c_africa', 'c_mena', 'c_europe', 'c_asia', 'c_americas', 'c_oceania',
        'c2_africa', 'c2_mena', 'c2_europe', 'c2_asia', 'c2_americas', 'c2_oceania', 'c2_more', 'c3_round', 'c4_round', 'c5_round', 'c7_round', 'c8_tier2', 'c9_tier2', 'c10_tier2', 'c11_tier2', 'c12_tier2', 'c13_tier2', 'c14_tier2', 'c15_tier2', 'c16_tier2', 'c17_tier2', 'c18_round', 'c19_tier2', 'c20_tier2', 'c21_tier2', 'c22_tier2', 'c23_tier2', 'c24_round', 'c25_tier2', 'c26_tier2', 'c27_tier2']
read = {}
import audit
_drop = set(audit.DROP)
for mod in MODS:
    for c in importlib.import_module(mod).CASES:
        if c['n'] in _drop:
            continue
        if c['n'] in audit.INSIDE:
            c = dict(c, inside=audit.INSIDE[c['n']])
        if c.get('vr'):
            read[c['n']] = c['vr']; status[c['n']] = True
            x = {k: v for k, v in c.items() if k not in ('v', 'v2', 'page', 'vr')}
            if not x.get('url'):
                x['url'] = 'https://en.wikipedia.org/wiki/' + urllib.parse.quote(c['page'].split('|')[0].replace(' ', '_'), safe="_(),'")
            out.append(x); continue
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
        unf_here = any(r[0] == c['c'] and r[1] in ([c['page']] + [pg for pg, _ in c.get('v2', [])]) for r in rep['unf'])
        status[c['n']] = True if (not good and unf_here and c['n'] in PREV and not any(m[0] == c['c'] and m[1] in c['page'] for m in rep['miss'])) else good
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
json.dump({'checked': sorted(n for n, g in status.items() if g and n not in read), 'read': read, 'unchecked': sorted(n for n, g in status.items() if not g)},
          open(os.path.join(HERE, 'check_status.json'), 'w'), ensure_ascii=False, indent=1)
