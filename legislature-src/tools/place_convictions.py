"""Round 8: one list of legislators with a conviction on record, each at a place tied to the person.
Inputs: the Wikidata read (fetch_convictions.py), GovTrack's misconduct.yaml, the congress-legislators YAML files,
and the country outlines kept at the root of the repository (used to check that a place lies in the person's country).
Place, in order of preference: the constituency named on the seat, a state or province the seat belongs to,
the place of birth when it lies in the country, and last the capital (a state capital for members of the US Congress).
Usage: python3 -I place_convictions.py <wikidata_r8.json> <misconduct.yaml> <legislators-historical.yaml> <legislators-current.yaml> <country_outlines.json.gz> <out.json>"""
import sys, json, re, gzip, math, time, urllib.request, urllib.parse, yaml, pycountry
wd_f, mis_f, hist_f, cur_f, out_f_outl, out_f = sys.argv[1:7]
KEEP = re.compile(r'corrupt|fraud|brib|embezzl|launder|misappropriat|\btax|abuse of (power|office|authority)|illegal advantage|influence peddling|campaign finance|breach of trust|misuse of corporate|racketeer|insider trading|expenses|malfeasance|extortion|illegal interest|conflict of interest|kickback|vote buying|escroquerie|favou?ritism|graft|misconduct in public office', re.I)
UA = {'User-Agent': 'story-map-build/1.0 (research script)', 'Accept': 'application/sparql-results+json'}
def sparql(q, tries=5):
    for k in range(tries):
        try:
            req = urllib.request.Request('https://query.wikidata.org/sparql', data=urllib.parse.urlencode({'query': q}).encode(), headers=UA)
            return json.load(urllib.request.urlopen(req, timeout=180))['results']['bindings']
        except Exception as e:
            print('retry', k, str(e)[:120], file=sys.stderr); time.sleep(8 * (k + 1))
    raise SystemExit('query failed')
def pt(s):
    m = re.match(r'Point\(([-\d.eE]+) ([-\d.eE]+)\)', s or ''); return (float(m.group(1)), float(m.group(2))) if m else None

OUTL = {}
for a2, rings in json.load(gzip.open(out_f_outl)).items():
    c = pycountry.countries.get(alpha_2=a2); OUTL[c.alpha_3 if c else ('XKX' if a2 == 'XK' else a2)] = rings
def inside(iso, p):
    x, y = p; hit = False
    for ring in OUTL.get(iso, []):
        n = len(ring); j = n - 1
        for i in range(n):
            xi, yi = ring[i][0], ring[i][1]; xj, yj = ring[j][0], ring[j][1]
            if (yi > y) != (yj > y) and x < (xj - xi) * (y - yi) / (yj - yi) + xi: hit = not hit
            j = i
    return hit
def near(iso, p, deg=0.6):
    """Inside the outline, or close to it (outlines are simplified and coastal towns can fall just outside)."""
    if inside(iso, p): return True
    return any(abs(pp[0] - p[0]) < deg and abs(pp[1] - p[1]) < deg for ring in OUTL.get(iso, []) for pp in ring[::3])

out = []; seen = set()
for d in sorted(json.load(open(wd_f, encoding='utf8')), key=lambda d: d.get('n', '')):
    crimes = [c for c in d['cr'] if KEEP.search(c)]
    if not crimes or not d.get('n') or re.match(r'^Q\d+$', d['n']) or (d.get('dob') or '0') < '1925': continue
    iso = next((i for i in d.get('iso', []) if i in OUTL and i in d.get('cap', {})), None)
    if not iso: continue
    cname = d['c'][d['iso'].index(iso)]
    place = None
    s = d.get('seat'); p = pt(s[1]) if s else None
    if p and near(iso, p): place = (p, s[0], 'seat')
    if not place:
        for pos, jl, jc in d.get('pos', []):
            p = pt(jc)
            if p and jl and jl != cname and jl not in d['c'] and inside(iso, p) and not re.search(r'Europe|Union|Soviet|Empire|Kingdom of|Republic', jl): place = (p, jl, 'region'); break
    if not place:
        b = d.get('birth'); p = pt(b[1]) if b else None
        if p and near(iso, p): place = (p, b[0], 'birth')
    if not place: place = (pt(d['cap'][iso]), '', 'capital')
    desc = (d.get('d') or '').strip()
    out.append({'id': 'wd_' + d['q'], 'q': d['q'], 'n': d['n'], 'cr': crimes, 'iso': iso, 'lng': place[0][0], 'lat': place[0][1], 'pl': place[1], 'kind': place[2],
                'desc': desc if len(desc) < 90 else '', 'url': d.get('art') or ('https://www.wikidata.org/wiki/' + d['q']), 'art': bool(d.get('art')), 'src': 'wd',
                'seatof': (d.get('seat') or ['', '', ''])[2] or next((x[0] for x in d.get('pos', []) if x[0]), '')})
    seen.add(d['q'])
print('wikidata', len(out), file=sys.stderr)

# ---------- GovTrack: members of the United States Congress convicted or pleading guilty since 1950, corruption, financial and campaign offences ----------
LEG = {}
for f in (hist_f, cur_f):
    for p in yaml.safe_load(open(f, encoding='utf8')):
        g = p['id'].get('govtrack')
        if g: LEG[g] = p
gt = {}
for x in yaml.safe_load(open(mis_f, encoding='utf8')):
    cons = [c for c in (x.get('consequences') or []) if set((c.get('tags') or '').split()) & {'conviction', 'plea'}]
    tags = set((x.get('tags') or '').split())
    if not cons or not (tags & {'corruption', 'elections'} or KEEP.search(x.get('allegation') or '')): continue
    yr = max(int(str(c['date'])[:4]) for c in cons)
    if yr < 1950 or x['person'] not in LEG: continue
    e = gt.setdefault(x['person'], {'al': [], 'yr': yr, 'text': x.get('text') or ''}); e['al'].append(re.sub(r'\s+', ' ', x.get('allegation') or '').strip()); e['yr'] = max(e['yr'], yr)
qids = {LEG[g]['id'].get('wikidata'): g for g in gt if LEG[g]['id'].get('wikidata')}
BIRTH = {}
ql = sorted(q for q in qids if q)
for i in range(0, len(ql), 150):
    for b in sparql('SELECT ?p ?bLabel ?bc WHERE { VALUES ?p {' + ' '.join('wd:' + q for q in ql[i:i + 150]) + '} ?p wdt:P19 ?b . ?b wdt:P625 ?bc . SERVICE wikibase:label { bd:serviceParam wikibase:language "en" } }'):
        BIRTH.setdefault(b['p']['value'].rsplit('/', 1)[-1], (b['bLabel']['value'], b['bc']['value']))
STCAP = {}
for b in sparql('SELECT ?code ?capLabel ?cc WHERE { ?s wdt:P31 wd:Q35657 ; wdt:P300 ?code ; wdt:P36 ?cap . ?cap wdt:P625 ?cc . SERVICE wikibase:label { bd:serviceParam wikibase:language "en" } }'):
    STCAP.setdefault(b['code']['value'][3:], (b['capLabel']['value'], b['cc']['value']))
print('state capitals', len(STCAP), 'births', len(BIRTH), file=sys.stderr)
ngt = 0
for g, e in sorted(gt.items()):
    p = LEG[g]; q = p['id'].get('wikidata') or ''
    if q in seen: continue
    term = p['terms'][-1]; st = term['state']; name = (p['name'].get('official_full') or (p['name']['first'] + ' ' + p['name']['last']))
    b = BIRTH.get(q); bp = pt(b[1]) if b else None
    if bp and inside('USA', bp): place = (bp, b[0], 'birth')
    elif st in STCAP: place = (pt(STCAP[st][1]), STCAP[st][0], 'statecap')
    else: continue
    text = re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1', e['text']); text = re.sub(r'\s+', ' ', text).strip()
    out.append({'id': 'gt_' + str(g), 'q': q, 'n': name, 'cr': e['al'][:2], 'iso': 'USA', 'lng': place[0][0], 'lat': place[0][1], 'pl': place[1], 'kind': place[2], 'desc': '', 'url': 'https://www.govtrack.us/misconduct', 'art': True, 'src': 'gt',
                'seatof': ('Senator for ' if term['type'] == 'sen' else 'Representative for ') + st, 'yr': e['yr'], 'text': text[:600]})
    ngt += 1
print('govtrack added', ngt, 'of', len(gt), file=sys.stderr)
# points that share a place are fanned out a little, so that each can be selected
by = {}
for r in out: by.setdefault((round(r['lng'], 2), round(r['lat'], 2)), []).append(r)
for grp in by.values():
    for k, r in enumerate(grp):
        if k:
            rad, a = 0.16 * math.sqrt(k), k * 2.39996
            r['lat'] = max(-80, min(80, r['lat'] + rad * math.sin(a))); r['lng'] = r['lng'] + rad * math.cos(a) / max(0.3, math.cos(math.radians(r['lat'])))
        r['lat'] = round(r['lat'], 3); r['lng'] = round(r['lng'], 3)
json.dump(out, open(out_f, 'w', encoding='utf8'), ensure_ascii=False, indent=0)
import collections
print(len(out), collections.Counter(r['kind'] for r in out), collections.Counter(r['iso'] for r in out).most_common(12), file=sys.stderr)
