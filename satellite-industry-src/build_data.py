# -*- coding: utf-8 -*-
"""Merges the catalogue counts, Wikidata, contract and lobbying figures into data.json for the map."""
import json, re, math, collections
from g1 import rd
from wd import norm
from companies import CO
C = collections.Counter
org = rd('orgs.tsv'); ORG = {r['Code']: r for r in org}
GD = json.load(open('gcat_orgs.json')); G = GD['rows']; TOT = GD['tot']
W = json.load(open('wd_props.json')); MATCH = json.load(open('wd_match.json')); EX = json.load(open('wd_ex.json'))
COQ = json.load(open('co_q.json')); LDA = json.load(open('lda.json')); USA = json.load(open('usa_raw.json'))
ENT = json.load(open('../space-src/data/entities.json'))['rows']
IND = json.load(open('../space-src/data/industry.json'))['rows']
import sys; sys.path.insert(0, '../space-src'); import audit as AU
nz = lambda x: '' if x in ('-', '', None) else x
BND = json.load(open('iso3.json'))   # country name to three-letter code, from the boundaries file the maps share

# ---- countries
CYN = {}
for o in org:
    if o['Type'] in ('CY', 'IGO', 'CYP', 'AP'): CYN[o['Code']] = nz(o['ShortEName']) or nz(o['EName']) or nz(o['ShortName'])
FIXN = {'USA': 'United States', 'UK': 'United Kingdom', 'UAE': 'United Arab Emirates', 'USSR': 'Soviet Union', 'China(Hong Kong)': 'Hong Kong', 'Phillipines': 'Philippines', 'PR Bulgaria': 'Bulgaria', 'Balaeric Is.': 'Spain', 'Neth. Antilles': 'Curaçao', 'Solomon Is.': 'Solomon Islands'}
def cname(st): n = CYN.get(st, st); return FIXN.get(n, n)
B3 = {"People's Republic of China": 'CHN', 'United States': 'USA', 'United Kingdom': 'GBR', 'Soviet Union': 'RUS', 'Russia': 'RUS', 'South Korea': 'KOR', 'North Korea': 'PRK', 'Czech Republic': 'CZE', 'Taiwan': 'TWN', 'Iran': 'IRN', 'Vietnam': 'VNM', 'Laos': 'LAO', 'Moldova': 'MDA', 'Turkey': 'TUR', 'United Arab Emirates': 'ARE', 'Hong Kong': 'HKG'}
def iso3(cn):
    if cn in B3: return B3[cn]
    return BND.get(cn, '')

# ---- sectors (what their satellites do)
SECT = ["Communications", "Earth imaging", "Signals spying and missile warning", "Navigation", "Weather and Earth science", "Space science and astronomy",
        "Technology tests and training", "Calibration spheres and radar targets", "Weapons and weapon targets", "Other or not recorded", "Owns satellite organisations", "Named as an operator only"]
CAT2 = {'COM': 0, 'IMG': 1, 'IMG-R': 1, 'SIG': 2, 'EW': 2, 'NAV': 3, 'MET': 4, 'MET-RO': 4, 'EOSCI': 4, 'GEOD': 4, 'SCI': 5, 'AST': 5, 'BIO': 5, 'MGRAV': 5,
        'TECH': 6, 'EDU': 6, 'CAL': 7, 'WEAPON': 8, 'TARG': 8, 'MISC': 9, 'INF': 9}
CLS = {'B': 0, 'C': 1, 'D': 2, 'A': 3}

R = []; IDX = {}
def add(rec): rec['k'] = len(R); R.append(rec); return rec['k']
def tidy(n): return re.sub(r'\s+', ' ', n).strip()
def fam(lst):
    out = C()
    for n, c in lst:
        n = re.sub(r'\s+(No\.|Group|V|F|L)$', '', n).strip() or n
        out[n] += c
    return [[n, c] for n, c in out.most_common(4)]
for r in G:
    sec = C()
    for c, n in r['cat']: sec[CAT2.get(c, 9)] += n
    secs = [s for s, n in sec.most_common() if n >= max(1, 0.1 * r['t'])] or [9]
    on, bn = r.get('on', 0), r.get('bn', 0)
    former = []
    for code, nm, t0, t1, hn in r['phases']:
        if nm and nm != r['nm'] and nm not in former: former.append(nm)
    rec = dict(n=tidy(r['nm']), a=[tidy(x) for x in former[-4:]], cc=r['st'], cn=cname(r['st']), loc=nz(r['loc']).replace(':', ', '), x=float(r['lon']), y=float(r['lat']),
               cl=CLS.get(r['cls'], 0), role=2 if (on and bn) else (0 if on else 1), s=['G'], sec=secs,
               on=on, bn=bn, t=r['t'], io=r['io'], act=r['act'], dead=r['dead'], re=r['re'], re5=r.get('re5', 0), mil=r['mil'], omil=r.get('omil', 0), gov=r.get('gov', 0), leo=r['leo'],
               deb=r.get('deb', 0), dio=r.get('deb_io', 0), y0=r['y0'], y1=r['y1'], fam=fam(r['fam']), u_=r['u'], par_=nz(r['par']), since=nz(r['ts']), until=nz(r['te']))
    IDX[r['u']] = add(rec)
# ---- parents that have no satellites of their own
def ucode(c): o = ORG.get(c); return o['UCode'] if o else None
changed = True
while changed:
    changed = False
    for rec in list(R):
        p = rec.get('par_'); pu = ucode(p) if p else None
        if not pu or pu in IDX: continue
        o = ORG[pu]
        if o['Type'] in ('CY', 'IGO', 'CYP', 'AP') or not nz(o['Longitude']): rec['par_'] = ''; continue
        ph = [x for x in org if x['UCode'] == pu]; d = ([x for x in ph if x['TStop'] in ('-', '')] or ph)[-1]
        nm = nz(d['EName']) or nz(d['Name']) or nz(d['ShortName'])
        IDX[pu] = add(dict(n=tidy(nm), a=[], cc=d['StateCode'], cn=cname(d['StateCode']), loc=nz(d['Location']).replace(':', ', '), x=float(d['Longitude']), y=float(d['Latitude']),
                           cl=CLS.get(d['Class'], 0), role=3, s=['G'], sec=[10], on=0, bn=0, t=0, io=0, act=0, dead=0, re=0, re5=0, mil=0, omil=0, gov=0, leo=0, deb=0, dio=0, y0=None, y1=None, fam=[],
                           u_=pu, par_=nz(d['Parent']), since=nz(ph[0]['TStart']), until=nz(d['TStop'])))
        changed = True
for rec in R:
    pu = ucode(rec['par_']) if rec.get('par_') else None
    rec['par'] = IDX[pu] if pu in IDX and IDX[pu] != rec['k'] else -1
NG = len(R)

# ---- Wikidata
def latest(lst):
    lst = [x for x in lst if x[0]]; lst.sort(key=lambda x: x[1] or '0'); return lst[-1] if lst else None
FX = {'United States dollar': 1, 'euro': 1.1, 'pound sterling': 1.3, 'Japanese yen': 0.0067, 'renminbi': 0.14, 'Canadian dollar': 0.72, 'Indian rupee': 0.012, 'South Korean won': 0.0007,
      'Russian ruble': 0.012, 'Swedish krona': 0.1, 'Norwegian krone': 0.095, 'Swiss franc': 1.2, 'Australian dollar': 0.65, 'Danish krone': 0.15, 'New Taiwan dollar': 0.031, 'Israeli new shekel': 0.28, 'Brazilian real': 0.18}
NOLIST = {COQ.get('directv'), COQ.get('maxar')}
def wdfacts(q):
    w = W.get(q) or {}; out = {}
    if not w: return out
    out['q'] = q
    if w.get('w'): out['u'] = w['w']
    if w.get('wp'): out['wp'] = w['wp']
    if w.get('d'): out['d'] = w['d']
    rv = latest(w.get('rev', []))
    if rv and rv[2] in FX and float(rv[0]) * FX[rv[2]] >= 1e5: out['rv'] = [round(float(rv[0]) * FX[rv[2]] / 1e6, 1), rv[1][:4], rv[2], float(rv[0])]
    em = latest(w.get('emp', []))
    if em and float(em[0]) > 0: out['emp'] = [int(float(em[0])), em[1][:4]]
    ex = [e for e in EX.get(q, []) if not e[2]]
    if ex and q not in NOLIST: out['pub'] = [ex[0][0], ex[0][1]]
    ow = [[o[0], o[1]] for o in (w.get('par', []) + w.get('own', [])) if not o[2]]
    seen = set(); out['ow'] = [o for o in ow if not (o[0] in seen or seen.add(o[0]))][:6]
    return out
Q2K = collections.defaultdict(list)
for rec in R[:NG]:
    q = MATCH.get(rec['u_'])
    if q:
        rec.update(wdfacts(q)); rec['s'].append('W'); Q2K[q].append(rec['k'])
        lab = W[q].get('itemLabel', '')
        if lab and norm(lab) != norm(rec['n']) and lab not in rec['a']: rec['a'].insert(0, lab)
# ---- company groups: company-wide figures repeated on each dot of the group
rec_amt = C()
for k in USA:
    for x in USA[k]:
        if x['name']: rec_amt[x['name']] += x['amount']
GROUPS = {}
for key, disp, rg, ru, lda in CO:
    ks = [r['k'] for r in R[:NG] if re.search(rg, r['n']) or any(re.search(rg, a) for a in r['a'])]
    if not ks: continue
    amt = sum(a for n, a in rec_amt.items() if re.search(ru, n))
    g = dict(key=key, n=disp, ks=ks, ct=round(amt / 1e6, 1), lb=int(LDA.get(key, {}).get('total', 0)))
    q = COQ.get(key)
    if q: g.update(wdfacts(q))
    GROUPS[key] = g
    for k in ks: R[k]['g'] = key
# contracts for single organisations outside the groups: exact normalised name
nrec = C()
for n, a in rec_amt.items(): nrec[norm(n)] += a
for rec in R[:NG]:
    if rec.get('g'): continue
    a = nrec.get(norm(rec['n']), 0)
    if a > 0: rec['ct'] = round(a / 1e6, 2)
# ---- organisations named as satellite operators on Wikidata (from the space map's files), not in the catalogue
gnames = {}
for rec in R[:NG]:
    for n in [rec['n']] + rec['a']: gnames.setdefault(norm(n), rec['k'])
WDQ = set(MATCH.values())
extra = 0
CC3 = {}
for o in ENT:
    if o['k'] != 'operator' or o.get('lng') is None: continue
    if o.get('q') in WDQ or norm(o['n']) in gnames: continue
    if any(x['n'] == o['n'] for x in R[NG:]): continue
    rec = dict(n=o['n'], a=[], cc='', cn=o.get('c') or '', loc=o.get('hq') or '', x=o['lng'], y=o['lat'], cl=0, role=4, s=['W'], sec=[11], on=0, bn=0, t=0, io=0, act=0, dead=0, re=0, re5=0, mil=0, omil=0, gov=0, leo=0,
               deb=0, dio=0, y0=None, y1=None, fam=[], par=-1, since=str(o['y']) if o.get('y') else '', until='')
    if o.get('q'): rec.update(wdfacts(o['q'])); rec['q'] = o['q']
    if o.get('u') and 'u' not in rec: rec['u'] = o['u']
    if o.get('d') and 'd' not in rec: rec['d'] = o['d']
    ty = (W.get(o.get('q'), {}).get('types') or '').lower()
    rec['cl'] = 3 if re.search(r'universit|college|institute of technology|school|amateur|nonprofit|non-profit', ty + ' ' + o['n'].lower()) else (2 if re.search(r'air force|navy|army|armed forces|military|squadron|ministry of defen|defense|defence', ty + ' ' + o['n'].lower()) else (1 if re.search(r'agency|government|ministry|national', ty) else 0))
    add(rec); extra += 1
for o in IND:
    if o['n'] not in AU.SATS or o.get('lng') is None: continue
    if norm(o['n']) in gnames or any(x['n'] == o['n'] for x in R[NG:]): continue
    rec = dict(n=o['n'], a=[], cc='', cn=o.get('c') or '', loc=o.get('city') or '', x=o['lng'], y=o['lat'], cl=0, role=4, s=['S'], sec=[11], on=0, bn=0, t=0, io=0, act=0, dead=0, re=0, re5=0, mil=0, omil=0, gov=0, leo=0,
               deb=0, dio=0, y0=None, y1=None, fam=[], par=-1, since='', until='', d=o.get('d') or '')
    if o.get('u'): rec['u'] = o['u']
    if o.get('q'): rec.update({k: v for k, v in wdfacts(o['q']).items() if k not in rec or not rec[k]})
    add(rec); extra += 1

# ---- ownership: children, descendants, and Wikidata owners that are themselves on the map
kids = collections.defaultdict(list)
for rec in R:
    if rec.get('par', -1) >= 0: kids[rec['par']].append(rec['k'])
def desc(k, seen=None):
    seen = seen or set(); out = []
    for c in kids.get(k, []):
        if c in seen: continue
        seen.add(c); out.append(c); out += desc(c, seen)
    return out
for rec in R:
    rec['ch'] = kids.get(rec['k'], [])
    ow2 = []
    for qo, lab in rec.get('ow', []):
        ks = [k for k in Q2K.get(qo, []) if k != rec['k'] and k != rec.get('par')]
        ow2.append([ks[0] if ks else -1, lab])
    rec['ow'] = ow2

# ---- scores, each part 1 to 5, totals 3 to 15
def band(v, cuts): return 1 + sum(v >= c for c in cuts)
for rec in R:
    ds = desc(rec['k']); fam_ = [rec] + [R[d] for d in ds]
    S = lambda f: sum(x[f] for x in fam_)
    tt, io, junk, mil, gov = S('t'), S('io'), S('dead') + S('dio'), S('mil'), S('gov')
    rec['agg'] = [tt, io, junk, mil, gov] if ds else None
    g = GROUPS.get(rec.get('g') or '', {})
    rv = rec.get('rv') or g.get('rv'); emp = rec.get('emp') or g.get('emp')
    ct = rec.get('ct') or g.get('ct') or 0; lb = g.get('lb', 0)
    if tt:
        h = [band(junk, [1, 10, 50, 200]), band(io, [1, 10, 100, 1000]), band(mil, [1, 10, 50, 200])]
        rec['h'] = [sum(h)] + h + [junk, io, mil]
    parts = []
    if tt: parts.append(band(tt, [5, 20, 100, 1000]))
    zr = band(rv[0], [10, 100, 1000, 10000]) if rv else 0
    ze = band(emp[0], [50, 500, 5000, 50000]) if emp else 0
    if zr: parts.append(zr)
    if ze: parts.append(ze)
    if parts: rec['z'] = [round(3 * sum(parts) / len(parts)), band(tt, [5, 20, 100, 1000]) if tt else 0, zr, ze, tt]
    links = (1 if rec.get('par', -1) >= 0 else 0) + len(rec['ch']) + sum(1 for o in rec['ow'] if o[0] >= 0)
    iL = band(lb, [1, 100000, 1000000, 5000000])
    iT = band(links, [1, 2, 5, 10])
    iG = max(band(ct, [0.000001, 10, 100, 1000]), band(gov, [1, 5, 20, 100]))
    rec['i'] = [iL + iT + iG, iL, iT, iG, lb, links, ct, gov]

# ---- dots in the same town are fanned out around it, biggest at the centre
spots = collections.defaultdict(list)
for rec in R: spots[(round(rec['x'], 2), round(rec['y'], 2))].append(rec)
GA = math.pi * (3 - math.sqrt(5))
for (x, y), lst in spots.items():
    lst.sort(key=lambda r: -r['t'])
    for i, rec in enumerate(lst):
        rec['px'], rec['py'] = rec['x'], rec['y']
        if i:
            rad = 0.045 * math.sqrt(i); ang = i * GA
            rec['x'] = round(x + rad * math.cos(ang) / max(0.3, math.cos(math.radians(y))), 4); rec['y'] = round(y + rad * math.sin(ang), 4)
        rec['nt'] = len(lst)
for rec in R:
    rec['i3'] = iso3(rec['cn'])
    for f in ('u_', 'par_', 'px', 'py'): rec.pop(f, None)
    for f in ('y0', 'y1', 'agg', 'd', 'u', 'wp', 'q', 'rv', 'emp', 'pub', 'g', 'ct', 'h', 'z', 'since', 'until'):
        if rec.get(f) in (None, '', 0): rec.pop(f, None)
    if not rec['a']: rec.pop('a')
    if not rec['fam']: rec.pop('fam')
    if not rec['ch']: rec.pop('ch')
    if not rec['ow']: rec.pop('ow')
for g in GROUPS.values(): g.pop('ow', None)
noi3 = C(r['cn'] for r in R if not r['i3'])
I3 = {}
for r in R:
    if r['i3']: I3.setdefault(r['i3'], r['cn'])
CT_ALL = round(sum(rec_amt.values()) / 1e6, 1)
D = dict(CT_N=len(nrec), CT_ALL=CT_ALL, R=R, SECT=SECT, G=GROUPS, T=TOT, EV=GD['ev'], YR=GD['yr'], NG=NG, I3=I3, ASOF="1 January 2027")
json.dump(D, open('full/base.json', 'w'), ensure_ascii=False, separators=(',', ':'))
print('records', len(R), 'catalogue', NG, 'extra', extra, 'bytes', len(json.dumps(D, ensure_ascii=False, separators=(',', ':'))))
print('no iso3:', noi3.most_common(12))
print('roles', C(r['role'] for r in R), 'class', C(r['cl'] for r in R))
print('harm', C(r['h'][0] for r in R if 'h' in r).most_common(), 'none', sum('h' not in r for r in R))
print('size', sorted(C(r['z'][0] for r in R if 'z' in r).items()), 'none', sum('z' not in r for r in R))
print('infl', sorted(C(r['i'][0] for r in R).items()))
print('rev', sum('rv' in r or GROUPS.get(r.get('g', ''), {}).get('rv') is not None for r in R), 'ct', sum(bool(r.get('ct') or GROUPS.get(r.get('g', ''), {}).get('ct')) for r in R), 'pub', sum('pub' in r for r in R), 'links', sum(r.get('par', -1) >= 0 for r in R))
for r in sorted(R, key=lambda r: -(r.get('h', [0])[0] * 100 + r['i'][0]))[:14]: print(r['n'][:40], r.get('h'), r.get('z'), r['i'][:4])
