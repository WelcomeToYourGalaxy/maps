"""Writes ../legislature-members/<ISO3>.json: for each country, the description of its legislature
(from the repo's govprofile.json), its sitting members (from the repo's holders/ files, built from OpenSanctions,
with gaps filled from Wikidata) and, where a member's party could be matched, the party's positions as rated
by V-Party (V-Dem Institute, 2022 release, latest election coded to 2019).
Inputs are work files made by the fetch scripts beside this one; paths are given as arguments:
  python3 -I build_members.py WORKDIR VPARTY.RData VDEM_ROUND5.csv [FULLDIR]
Since round 6 the lists of members and the party ratings are shown on the Global Legislative Accountability Map
(repository legislative-map), not on this map. With FULLDIR given, the full files are written there, for that
map's tools/build_officials.py, and ../legislature-members/ receives the descriptions only."""
import json, re, os, sys, glob, unicodedata, collections
W, VP, V5 = sys.argv[1:4]
FULL = sys.argv[4] if len(sys.argv) > 4 else None
if FULL: os.makedirs(FULL, exist_ok=True)
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, 'legislature-members'); os.makedirs(OUT, exist_ok=True)
QI = json.load(open(W + '/qiso.json')); PARTY = json.load(open(W + '/party.json')); GAP = json.load(open(W + '/gap.json'))
GOV = json.load(open(ROOT + '/govprofile.json'))['c']
import csv
NOLEG = {r['country_text_id'] for r in csv.DictReader(open(V5, encoding='utf8')) if r['v2lgbicam'] not in ('', 'NA', 'nan') and float(r['v2lgbicam']) < 0.5}
RX = re.compile(r"\b(member|deput|senat|representative|mp\b|congress|legislat|parliamentarian|teachta|knesset)", re.I)
BAD = re.compile(r"\b(secretary|assistant|minister|speaker|president|chair|leader|clerk|whip|director|governor|mayor|ambassador|judge|commission|provincial|regional|state legislat|municipal|city|county|local|european parliament|pan-african|youth|former|committee|substitute|sami|alternate|attached|assigned|deputation|opposition member|lord temporal|board|panel|tribunal|authority|agency|polytechnic|caucus)\b|council,", re.I)
def fold(s): return re.sub(r'[^a-z0-9 ]', ' ', ''.join(c for c in unicodedata.normalize('NFD', str(s).lower()) if not unicodedata.combining(c)))
STOP = {'the', 'of', 'and', 'party', 'for', 'de', 'la', 'del', 'el', 'partido', 'parti', 'du', 'des', 'le', 'in', 'a'}
def toks(s): return {w for w in fold(s).split() if w not in STOP}
def cur_party(q):
    ps = PARTY.get(q) or []
    if not ps: return None
    live = [p for p in ps if not p[3]] or ps
    live.sort(key=lambda p: p[2] or '0000')
    p = live[-1]
    return None if re.match(r'Q\d+$', p[1]) or re.search(r'caucus|independent politician', p[1], re.I) else p[1]
# ---- members
posts = collections.defaultdict(list)
for f in sorted(glob.glob(ROOT + '/holders/Q*.json')):
    x = json.load(open(f)); iso = QI.get(x['q'])
    if not iso or iso in NOLEG: continue
    for p in x.get('p', []):
        if p['b'] != 'leg' or len(p['h']) < 8 or not RX.search(p['l']) or BAD.search(p['l']): continue
        posts[iso].append({'l': p['l'][0].upper() + p['l'][1:], 'src': 'os', 'm': [[h[0], cur_party(h[1]) if re.match(r'Q\d+$', h[1]) else None] for h in p['h']]})
for iso, ps in posts.items():   # the same chamber listed twice under two titles: keep the more specific title
    if iso == 'SGP': posts[iso] = [p for p in ps if p['l'] != 'Member of Parliament']
have = {iso: sum(len(p['m']) for p in ps) for iso, ps in posts.items()}
for iso, rows in GAP.items():
    if iso in NOLEG or iso in ('NER', 'MLI', 'BFA', 'GIN', 'SDN', 'MMR', 'AFG'): continue   # no sitting elected chamber: the lists found are of dissolved ones
    by = collections.defaultdict(list)
    for r in rows: by[r[2]].append(r)
    for lab, rs in by.items():
        if len(rs) < 8 or not RX.search(lab) or BAD.search(lab) or re.match(r'Q\d+$', lab): continue
        yrs = collections.Counter(r[5][:4] for r in rs); top = max(yrs, key=yrs.get)   # keep the latest full term only
        rs = [r for r in rs if r[5][:4] >= top]
        seen = set(); mem = []
        for r in rs:
            if r[1] in seen or re.match(r'Q\d+$', r[0]): continue
            seen.add(r[1]); mem.append([r[0], (r[3] if r[3] and not re.match(r'Q\d+$', r[3]) else None) or cur_party(r[1])])
        L = lab[0].upper() + lab[1:]
        if any(fold(p['l']) == fold(L) or (len(p['m']) > 0.6 * len(mem) and toks(p['l']) & toks(L) - {'member'} and len(toks(p['l']) & toks(L)) >= 3) for p in posts.get(iso, [])): continue
        if len(mem) >= 25 and len(mem) <= 800: posts[iso].append({'l': L, 'src': 'wd', 'm': mem})
# ---- party positions
import pyreadr
vp = list(pyreadr.read_r(VP).values())[0]
vp = vp[vp.year >= 2010].sort_values('year').groupby(['country_text_id', 'v2paid']).tail(1)
KEYS = [('v2pasalie_12', 'env'), ('v2palgbt_ord', 'lgbt'), ('v2paimmig_ord', 'immig'), ('v2pawelf_ord', 'welf'), ('v2pariglef_ord', 'lr'), ('v2paclient_ord', 'client')]
VPC = collections.defaultdict(list)
for _, r in vp.iterrows():
    rt = {}
    for col, k in KEYS:
        x = r[col]
        if x == x: rt[k] = round(float(x), 1) if k == 'env' else int(x)
    if rt: VPC[r['country_text_id']].append({'names': [r['v2paenname'], r['v2pashname'], r['v2paorname']], 'en': r['v2paenname'], 'y': int(r['year']), 'r': rt})
def match(iso, name):
    best, bs = None, 0
    fn = fold(name).strip(); tn = toks(name)
    for c in VPC.get(iso, []):
        for nm in c['names']:
            if not isinstance(nm, str) or not nm.strip(): continue
            f2 = fold(nm).strip()
            if f2 == fn: return c
            t2 = toks(nm)
            if tn and t2:
                j = len(tn & t2) / len(tn | t2)
                if j > bs: best, bs = c, j
    return best if bs >= 0.67 else None
stat = collections.Counter(); out_n = 0
for iso in sorted(set(GOV) | set(posts)):
    g = GOV.get(iso, {})
    d = {'iso': iso, 'n': g.get('n', ''), 'leg': g.get('leg', ''), 'ch': g.get('ch', []), 'p': g.get('p', []), 's': g.get('s', []), 'posts': [], 'parties': []}
    pidx = {}
    for p in sorted(posts.get(iso, []), key=lambda p: -len(p['m'])):
        mem = []
        for name, party in sorted(p['m'], key=lambda m: fold(m[0])):
            stat['members'] += 1
            if party:
                stat['with_party'] += 1
                if party not in pidx:
                    c = match(iso, party); pidx[party] = len(d['parties'])
                    d['parties'].append({'n': party, **({'vp': c['en'], 'y': c['y'], 'r': c['r']} if c else {})})
                if 'r' in d['parties'][pidx[party]]: stat['rated'] += 1
                mem.append([name, pidx[party]])
            else: mem.append([name])
        d['posts'].append({'l': p['l'], 'src': p['src'], 'm': mem})
    if FULL and (d['p'] or d['posts']): json.dump(d, open(f'{FULL}/{iso}.json', 'w', encoding='utf8'), ensure_ascii=False, separators=(',', ':'))
    if FULL: d = {k: d[k] for k in ('iso', 'n', 'leg', 'ch', 'p', 's')}
    if d['p'] or d.get('posts'):
        json.dump(d, open(f'{OUT}/{iso}.json', 'w', encoding='utf8'), ensure_ascii=False, separators=(',', ':')); out_n += 1
    elif FULL and os.path.exists(f'{OUT}/{iso}.json'): os.remove(f'{OUT}/{iso}.json')
    if posts.get(iso): stat['countries_with_members'] += 1
idx = {'built': '2026-12-28', 'files': out_n, **stat, 'c': {iso: sum(len(p['m']) for p in ps) for iso, ps in posts.items()}}
if FULL:
    json.dump(idx, open(FULL + '/index.json', 'w'), separators=(',', ':'))
    idx = {'built': idx['built'], 'files': out_n, 'note': 'Descriptions only. Member lists are on the Global Legislative Accountability Map (repository legislative-map, officials/).'}
json.dump(idx, open(OUT + '/index.json', 'w'), separators=(',', ':'))
print({k: v for k, v in idx.items() if k != 'c'}, dict(stat))
