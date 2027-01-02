"""Bring the lists of sitting members up to date from ../holders/, which its own job rebuilds every Sunday from OpenSanctions.

  python3 -I refresh_members.py HOLDERS_DIR OFFICIALS_DIR

Changes officials/<ISO3>.json in place, before assemble.py reads them:
  - a list marked "os" takes the names now under the same post in holders/. Parties are carried over by name. Someone who
    is no longer listed moves to the earlier members.
  - a post that holders/ now has and the file lacks replaces a list from another source (Wikidata, Wikipedia, a
    parliament's page) for the same country, if the file has no "os" list and the new list is longer.
  - a new list with fewer than 60% of the names of the old one is taken for a fault in the source, and the old one stays.
Then the houses in data/members_read.json, which tools/fetch_members.py reads each week, replace the lists they name.
Any other list is left as it is: it was read once, in December 2026."""
import glob, json, os, re, sys, unicodedata
HOLD, OFF = sys.argv[1:3]
HERE = os.path.dirname(os.path.abspath(__file__))
Q = json.load(open(os.path.join(HERE, 'data', 'iso.json'), encoding='utf8'))['q']
RX = re.compile(r"^(member of (the )?(parliament|national assembly|house|senate|chamber|congress|legislative assembly|legislature|council of)|deputy|senator)", re.I)
BAD = re.compile(r"\b(committee|commission|regional|provincial|state legislat|city|municipal|local|european|pan-african|speaker|president|minister|deputation|board|former|alternate|deputy (speaker|president|chair|minister|prime|spokes|director|secretary|leader|whip|governor|head|commissioner|attorney))\b", re.I)
def fold(s): return ''.join(c for c in unicodedata.normalize('NFD', str(s).lower()) if not unicodedata.combining(c))
def key(s): return ' '.join(sorted(w for w in re.sub(r'[^\w ]', ' ', fold(s)).split() if len(w) > 1))
built = json.load(open(os.path.join(HOLD, 'index.json'), encoding='utf8'))['built']
N = dict(lists=0, kept=0, gone=0, came=0, new_lists=0, missing=0)
for f in sorted(glob.glob(os.path.join(HOLD, 'Q*.json'))):
    h = json.load(open(f, encoding='utf8')); iso = Q.get(h['q'])
    path = os.path.join(OFF, {'XKX': 'XKS'}.get(iso, iso or '') + '.json')
    if not iso or not os.path.exists(path): path = os.path.join(OFF, str(iso) + '.json')
    if not iso or not os.path.exists(path): continue
    d = json.load(open(path, encoding='utf8'))
    posts = {}
    for p in h.get('p', []):
        if p['b'] == 'leg': posts.setdefault(p['l'].lower(), {}).update({key(x[0]) or x[0]: x[0] for x in p['h']})
    label = {p['l'].lower(): p['l'] for p in h.get('p', [])}
    changed = False; left = []
    has_os = any(p['src'] == 'os' for p in d['cur'])
    for p in d['cur']:
        if p['src'] != 'os': continue
        now = posts.get(p['l'].lower())
        if now is None: N['missing'] += 1; print('post not found, list kept:', iso, p['l']); continue
        old = {key(m[0]) or m[0]: m for m in p['m']}
        if len(now) < 0.6 * len(old): N['kept'] += 1; print('too few names, list kept:', iso, p['l'], len(old), len(now)); continue
        gone = [m for k, m in old.items() if k not in now]; came = len([k for k in now if k not in old])
        N['lists'] += 1; N['gone'] += len(gone); N['came'] += came; p['read'] = built; changed = True
        if gone: left.append({'l': p['l'], 'src': 'os', 'note': 'on an earlier list, not on that of ' + built, 'm': [[m[0], d['parties'][m[1]]['n'] if m[1] >= 0 else '', '', ''] for m in gone]})
        p['m'] = sorted(([n, old[k][1] if k in old else -1] for k, n in now.items()), key=lambda m: fold(m[0]))
    if not has_os:
        cand = [k for k in posts if RX.search(k) and not BAD.search(k) and len(posts[k]) >= 25]
        total = sum(len(p['m']) for p in d['cur'])
        if cand and sum(len(posts[k]) for k in cand) > total:
            old = {key(m[0]): m[1] for p in d['cur'] for m in p['m']}
            print('new list:', iso, [(label[k], len(posts[k])) for k in cand], 'in place of', total)
            d['cur'] = [{'l': label[k][:1].upper() + label[k][1:], 'src': 'os', 'read': built, 'm': sorted(([n, old.get(x, -1)] for x, n in posts[k].items()), key=lambda m: fold(m[0]))} for k in cand]
            N['new_lists'] += len(cand); changed = True
    if not changed: continue
    sit = {key(m[0]) for p in d['cur'] for m in p['m']} - {''}
    d['past'] = left + d['past']
    for part in ('past', 'cand'):
        for p in d[part]: p['m'] = [m for m in p['m'] if key(m[0]) not in sit]
        d[part] = [p for p in d[part] if p['m']]
    json.dump(d, open(path, 'w', encoding='utf8'), ensure_ascii=False, separators=(',', ':'))
# the houses read by tools/fetch_members.py from Wikipedia and parliaments' own pages
READ = os.path.join(HERE, 'data', 'members_read.json')
for x in (json.load(open(READ, encoding='utf8')) if os.path.exists(READ) else []):
    path = os.path.join(OFF, x['iso'] + '.json')
    if not os.path.exists(path): print('no country file:', x['iso']); continue
    d = json.load(open(path, encoding='utf8'))
    out = [p for p in d['cur'] if p['l'] == x['l'] or re.search(x['replaces'], p['l'], re.I)]
    if sum(len(p['m']) for p in out) > len(x['m']): print('shorter than the list in place, not used:', x['iso'], x['l'], len(x['m'])); continue
    at = {p['n']: i for i, p in enumerate(d['parties'])}; was = {key(m[0]): m[1] for p in out for m in p['m']}; mem = []
    for n, party in x['m']:
        if party and party not in at: at[party] = len(d['parties']); d['parties'].append({'n': party})
        mem.append([n, at[party] if party else was.get(key(n), -1)])
    d['cur'] = [p for p in d['cur'] if p not in out] + [{'l': x['l'], 'src': x['src'], 'on' if 'until' in x else 'read': x['read'], 'url': x['url'], 'm': mem}]
    sit = {key(m[0]) for p in d['cur'] for m in p['m']} - {''}
    latin = lambda m: any('a' <= c <= 'z' for a in m for c in key(a[0]))      # names in another script cannot be compared
    left = [] if out and latin(mem) != latin(out[0]['m']) else [{'l': p['l'], 'src': p['src'], 'note': 'on an earlier list, not on that of ' + x['read'], 'm': [[m[0], d['parties'][m[1]]['n'] if m[1] >= 0 else '', '', ''] for m in p['m']]} for p in out]
    d['past'] = left + d['past']
    for part in ('past', 'cand'):
        for p in d[part]: p['m'] = [m for m in p['m'] if key(m[0]) not in sit]
        d[part] = [p for p in d[part] if p['m']]
    json.dump(d, open(path, 'w', encoding='utf8'), ensure_ascii=False, separators=(',', ':')); N['read'] = N.get('read', 0) + 1
print('officeholders of', built, N)
if N['lists'] < 100: sys.exit('fewer than 100 lists refreshed: the officeholder files are not as expected')
