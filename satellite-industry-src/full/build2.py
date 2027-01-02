# -*- coding: utf-8 -*-
"""Second stage: joins the catalogue entries (base.json) to the suppliers, ground stations, insurers, resellers, investors,
contractors and planned fleets (ents.json), places everything, adds satellite-only lobbying and the builder/owner pairs,
and writes src/data.json."""
import json, re, math, collections, os, zipfile
import sys; sys.path.insert(0, '..')
from wd import norm
from companies import CO
from g1 import rd
from shapely.geometry import shape, Point
from shapely.prepared import prep
from shapely.strtree import STRtree
L = lambda f: json.load(open(f))
C = collections.Counter
D = L('base.json'); R = D['R']; G = D['G']; E = L('ents2.json'); POS = L('pos.json'); POS.update(L('adv_pos.json')); POS.update(L('extra_pos.json')); HID = L('hid.json')
W8 = L('wd8.json'); UR = L('usrec.json'); GC = L('geocache.json'); W5 = L('wd5.json'); W6 = L('wd6.json'); W = L('../wd_props.json'); IV = L('wd_inv.json')
from res2 import CO as TOWN, dist, clean, key, pt, sim, ISO
from geo1 import key as ukey

# ---------------------------------------------------------------- countries, and a check that a point is in the country it claims
BF = L('downloads/bounds.geojson')['features']; GEO = [shape(f['geometry']).buffer(0) for f in BF]; TREE = STRtree(GEO)
def i3at(x, y):
    p = Point(x, y)
    for i in TREE.query(p):
        if GEO[i].contains(p): return BF[i]['properties']['iso3'], BF[i]['properties']['name']
    b = None
    for i in TREE.query(p.buffer(.6)):
        d = GEO[i].distance(p)
        if d < .6 and (b is None or d < b[0]): b = (d, BF[i]['properties']['iso3'], BF[i]['properties']['name'])
    return (b[1], b[2]) if b else ('', '')
N2I = {f['properties']['name']: f['properties']['iso3'] for f in BF}
N2I.update({r['cn']: r['i3'] for r in R if r.get('i3')}); N2I.update({"People's Republic of China": 'CHN', 'Hong Kong': 'HKG'})
SAMEC = [{'CHN', 'HKG', 'MAC', 'TWN'}, {'GBR', 'IMN', 'JEY', 'GGY', 'BMU', 'GIB'}, {'USA', 'PRI', 'GUM'}, {'FRA', 'GUF', 'REU', 'NCL', 'PYF', 'GLP', 'MTQ', 'MCO'}, {'RUS', 'UKR', 'KAZ'}]
def okc(a, b): return not a or not b or a == b or any(a in s and b in s for s in SAMEC)

# ---------------------------------------------------------------- positions: building > street > postcode > town
GN = {}; CITY = collections.defaultdict(list)
with zipfile.ZipFile('downloads/gn_allCountries.zip') as z:
    for l in z.open('allCountries.txt'):
        p = l.decode().split('\t')
        if p[9] and p[10]: GN.setdefault((p[0], p[1].replace(' ', '').upper()), (float(p[10]), float(p[9]), p[2]))
with zipfile.ZipFile('downloads/gn_cities500.zip') as z:
    for l in z.open('cities500.txt'):
        p = l.decode().split('\t')
        for n in {p[1], p[2]}: CITY[(p[8], norm(n))].append((int(p[14] or 0), float(p[5]), float(p[4]), p[1]))
ADDR = {**L('web1.json'), **L('web2.json')}
for k, v in (L('web3.json') if os.path.exists('web3.json') else {}).items():
    if (v.get('a') or v.get('city')) and 'a' not in ADDR.get(k, {}): ADDR[k] = v
W7 = L('wd7.json'); PLO = L('../../space-src/data/places.json')
OK_ = {'Shanghai Academy of Space Technology (CASC 8th Acad)': 'O:sast', 'Lockheed Martin Space Systems (Denver), Astronautics Operations': 'O:lockheed', 'Martin Marietta': 'O:lockheed', 'SpaceX': 'O:hawthorne', 'China Aerospace Corp': 'O:casc'}; GL = {**L('gleif2.json'), **L('gleif1.json')}; CUR = {c['n']: c.get('addr') for c in L('curated.json')}
import res2
def a2(c, cn):
    c = (c or '').split(',')[0].strip(); c = {'US': 'US', 'UK': 'GB', 'USA': 'US'}.get(c, c)
    return c if len(c) == 2 else ISO.get(c, '') or ISO.get(cn, '')
def postal(a, cn):
    """the postcode of an address that no address service could place exactly"""
    if not a or not a.get('zip') or res2.MON.search(a.get('a') or ''): return None
    c = a2(a.get('cc'), cn); z = str(a['zip']).replace(' ', '').upper(); z = z[:5] if c == 'US' else z
    for k in (z, z[:3] if c in ('CA', 'IE') else z, z[:4] if c == 'NL' else z, z[:4] + '-' + z[4:] if c == 'PT' else z, z[:3] + '-' + z[3:] if c == 'JP' else z, z[:2] + '-' + z[2:] if c == 'PL' else z):
        v = GN.get((c, k.replace(' ', '')))
        if v: return [round(v[0], 5), round(v[1], 5)], str(a.get('a') or '').strip(' ,') + ', ' + str(a['zip']) + ' ' + str(a.get('city') or v[2])
    return None
def town(a, cn):
    c = a2(a.get('cc'), cn) if a else ISO.get(cn, ''); n = (a or {}).get('city') or ''
    v = CITY.get((c, norm(n))) if n and c else None
    return ([max(v)[1], max(v)[2]], max(v)[3]) if v else None
SRCN = {'hand': 'a named site or address, confirmed in the map data', 'space': 'the companion map, checked there', 'web': 'its own website', 'wd': 'Wikidata', 'gleif': 'the global company register (GLEIF)', 'osm': 'OpenStreetMap', 'adv': 'the U.S. register of investment advisers', 'usasp': 'the U.S. contract register (USAspending.gov)'}
def place(kind, name, keys, cn, tw=None):
    near = lambda p: not tw or dist(tw, p) < 60
    v = POS.get(kind + '|' + name)
    if v and (v[1] in 'bsp' or len(v) > 5): return v[0], v[1], v[2], v[3] or '', v[4] or ''
    if kind == 'R' and name in OK_ and near(PLO[OK_[name]][:2]): return PLO[OK_[name]][:2], 'b', 'space', '', ''
    if kind == 'R' and name in W7:
        for q, l, p, d, als, km in W7[name]['c']:
            if p and max(sim(W7[name]['q'], x) for x in [l] + als.split('|') if x) >= .75 and km < 45: return p, 'b', 'wd', 'https://www.wikidata.org/wiki/' + q, ''
    if kind == 'R' and name in W8 and near(W8[name]['p']): return W8[name]['p'], 'b', 'wd', 'https://www.wikidata.org/wiki/' + W8[name]['q'], ''
    for a in UR.get(kind + '|' + name) or []:
        if a['cc'] != 'USA': continue
        g = GC.get(ukey(a['a'], a['city'], a['st'], a['zip'])); t = ', '.join(x for x in (a['a'], a['city'], a['st'], a['zip']) if x)
        if g and near(g): return g[:2], 's', 'usasp', 'https://www.usaspending.gov/recipient/' + a['id'] + '/latest', t
        q = postal(dict(a, cc='US'), 'United States')
        if q and near(q[0]): return q[0], 'p', 'usasp', 'https://www.usaspending.gov/recipient/' + a['id'] + '/latest', t
    al = [(CUR.get(k[2:]) if k[:2] == 'C:' else None, 'web') for k in keys] + [(ADDR.get(k), 'web') for k in keys] + [(GL.get(k), 'gleif') for k in keys]
    s = W8.get('ST|' + name) if kind == 'R' else None
    if s and s.get('zip'): al.append((dict(a=s['st'], zip=s['zip'], city=s.get('hq'), cc=''), 'wd'))
    al = [(a, s) for a, s in al if a and (a.get('a') or a.get('city'))]
    for a, s in al:
        q = postal(a, cn)
        if q and near(q[0]) and (tw or not cn or okc(N2I.get(cn, ''), i3at(*q[0])[0])): return q[0], 'p', s, a.get('url') or '', q[1]
    if tw: return list(tw), 't', 'gcat', '', ''
    for a, s in al:
        q = town(a, cn)
        if q and not res2.MON.search(a.get('a') or ''): return q[0], 't', s, a.get('url') or '', q[1]
    return None

# ---------------------------------------------------------------- roles and sectors
# 0 owns, 1 builds, 2 both, 3 parent, 4 operator by name only, 5 parts and software, 6 ground stations, 7 dishes and terminals, 8 resellers, 9 insurers, 10 investors, 11 planned fleets, 12 launch booking, 13 U.S. contractor
RO = {'p': 5, 'g': 6, 't': 7, 'r': 8, 'i': 9, 'v': 10, 'f': 11, 'l': 12, 'u': 13, 'o': 4}; PRI = [9, 10, 7, 6, 8, 11, 5, 12, 4, 13]
SECT = D['SECT'][:10] + ["Owns satellite bodies, or an operator by name only", "Parts, equipment, software and launch booking", "Ground stations and control", "Dishes, terminals and receivers", "Sells capacity, service, television or images", "Insurance", "Investment", "Paid on U.S. satellite contracts"]
RS = {5: 11, 12: 11, 6: 12, 7: 13, 8: 14, 9: 15, 10: 16, 13: 17, 4: 10}
n0 = len(R)
by = {r['n']: r for r in R}
STAT = C()
for r in R:
    r['sec'] = [10 if s in (10, 11) else s for s in r['sec']]; r['rl'] = [r['role']]
    tw = TOWN.get(r['n']) or (None if r['role'] == 4 and not r.get('loc') else (r['x'], r['y']))
    if 'Unknown' in r['n'] and not r.get('loc'): v = None
    else: v = place('R', r['n'], ['G:' + r['n']], r['cn'], tw)
    r.pop('nt', None); r['x'] = r['y'] = None
    if v: r['x'], r['y'] = round(v[0][0], 5), round(v[0][1], 5); r['pc'] = v[1]; r['ps'] = v[2]; r['pu'] = v[3]; r['ad'] = v[4][:140]
    f = E['add'].get(r['n'])
    if f:
        for c in f.get('roles', []):
            if RO[c] not in r['rl']: r['rl'].append(RO[c])
        r['s'] += [s for s in f.get('s', []) if s not in r['s']]
        for k in ('prod', 'pl', 'ct', 'useg', 'ev', 'op', 'ftype', 'd', 'wp', 'q'):
            if f.get(k) and not r.get(k): r[k] = f[k]
        if f.get('al'): r['a'] = r.get('a', []) + [x for x in f['al'] if x not in r.get('a', []) and x != r['n']]
        if f.get('inv'): r['inv_'] = f['inv']
        if f.get('u') and not r.get('u'): r['u'] = f['u']
        if f.get('big'): r['big'] = 1
DROP = {'ARSAT-1', 'GPC Foreign Contractor Consolidated Reporting', 'Yes'}
seen = {}
for e in E['new']:
    if e['n'] in DROP: continue
    rl = [RO[c] for c in e['roles']]; role = next(x for x in PRI if x in rl); cl = e.get('cl', 0)
    sec = []
    for x in [role] + [y for y in PRI if y in rl and y != role]:
        for s in (e.get('psec') or [9]) if x == 11 else [RS[x]]:
            if s not in sec: sec.append(s)
    if role in (11,) and e.get('psec'): sec = e['psec'] + [s for s in sec if s not in e['psec']]
    v = (e['xy'][:2], 'b', 'wd' if 'W' in e['s'] else 'osm', ('https://www.wikidata.org/wiki/' + e['q']) if e.get('q') else 'https://www.openstreetmap.org/' + e.get('osm', ''), '') if e.get('xy') else place('E', e['n'], e['keys'], e['cn'])
    cn = e['cn']; cn = {'Nordic countries': '', 'Republic Of Korea': 'South Korea', 'Korea, South': 'South Korea'}.get(cn, cn)
    if v:
        a3, nm = i3at(*v[0])
        if cn and N2I.get(cn) and not okc(N2I[cn], a3) and v[2] not in ('usasp',): v = None; STAT['wrong country'] += 1
        elif not cn or not N2I.get(cn): cn = next((r['cn'] for r in R if r.get('i3') == a3), nm)
    rec = dict(n=e['n'], cn=cn, loc='', x=None, y=None, cl=cl, role=role, rl=sorted(set(rl), key=PRI.index), s=e['s'], sec=sec[:4], on=0, bn=0, t=0, io=0, act=0, dead=0, re=0, re5=0, mil=0, omil=0, gov=0, leo=0, deb=0, dio=0, par=-1)
    if v: rec['x'], rec['y'] = round(v[0][0], 5), round(v[0][1], 5); rec['pc'] = v[1]; rec['ps'] = v[2]; rec['pu'] = v[3]; rec['ad'] = re.sub(r'\s+', ' ', v[4])[:140]
    for k in ('d', 'u', 'wp', 'q', 'prod', 'pl', 'ct', 'useg', 'op', 'dishes', 'ftype', 'ev', 'off', 'uid'):
        if e.get(k): rec[k] = e[k]
    if e.get('big'): rec['big'] = 1
    if e.get('k2'): rec['k2'] = e['k2']
    if e.get('al'): rec['a'] = [x for x in e['al'] if x != e['n']]
    if e.get('inv'): rec['inv_'] = e['inv']
    if cl == 4: rec['site'] = 1
    if e['n'] == 'E-Space' and 'E-Space' in by:   # the French company belongs to the one in the catalogue
        rec['par'] = by['E-Space']['k']; by['E-Space'].setdefault('ch', []).append(len(R)); rec['d'] = "E-Space's European headquarters in Toulouse. The large fleets filed through France and Rwanda are listed here."
    R.append(rec); by.setdefault(e['n'], rec)
# ---------------------------------------------------------------- investors and owners recorded on Wikidata
QK = collections.defaultdict(list)
for i, r in enumerate(R):
    if r.get('q'): QK[r['q']].append(i)
NOTINV = re.compile(r'(?i)\bhuman\b|country|sovereign state|government|ministry|department|agency|university|academy|institut|research|military|armed|education|observatory|city|state system|executive branch|political|laborator|museum|broadcaster public|air force|navy|army|republic|territor|council|satellite|constellation|province|administrative')
NX = {}
for i, r in enumerate(R):
    for n in [r['n'], re.sub(r'\s*\([^)]*\)', '', r['n'])] + r.get('a', []):
        k = norm(n)
        if len(k) > 2: NX.setdefault(k, i)
hold = collections.defaultdict(list)
for q, o, lab, kind, end in IV:
    if end or q not in QK or o == q: continue
    hold[o].append((q, kind, lab))
for o, hs in hold.items():
    w = W6.get(o) or {}; lab = hs[0][2]
    tg = sorted({QK[h[0]][0] for h in hs})
    i = QK[o][0] if o in QK else NX.get(norm(lab))
    if i is None:
        if not w or NOTINV.search(' '.join(w['inst'])) or not re.search(r'(?i)compan|business|enterprise|fund|bank|firm|holding|conglomerate|corporation|group|investor|gaisha|subsidiary|manufacturer|organization', ' '.join(w['inst'])): STAT['owner not an investor'] += 1; continue
        co = w.get('hco') or w.get('co'); p = pt(co) if co else None; pc = 'b'
        if not p and w.get('hqc'): p = pt(w['hqc']); pc = 't'
        if not p or len(p) != 2: p = None
        a3, nm = i3at(*p) if p else ('', ''); cn = w.get('cc') or nm; cn = next((r['cn'] for r in R if r.get('i3') == N2I.get(cn, a3) and a3), {"People's Republic of China": 'China'}.get(cn, cn))
        rec = dict(n=lab, cn=cn, loc=w.get('hq', ''), x=p and round(p[0], 5), y=p and round(p[1], 5), cl=0, role=10, rl=[10], s=['W'], sec=[16], on=0, bn=0, t=0, io=0, act=0, dead=0, re=0, re5=0, mil=0, omil=0, gov=0, leo=0, deb=0, dio=0, par=-1, q=o, d=(w.get('d') or '')[:200], u=w.get('w'), wp=w.get('art'))
        if p: rec['pc'] = pc; rec['ps'] = 'wd'; rec['pu'] = 'https://www.wikidata.org/wiki/' + o; rec['ad'] = ''
        R.append(rec); i = len(R) - 1; NX.setdefault(norm(lab), i); QK[o].append(i)
    R[i].setdefault('hw', []); R[i]['hw'] += [t for t in tg if t != i and t not in R[i]['hw']]
# funds: the companies in each fund's published portfolio that are on the map
for i, r in enumerate(R):
    if r.get('inv_'):
        ks = []; rest = []
        for n in r.pop('inv_'):
            j = NX.get(norm(n)) if norm(n) else None
            if j is None: j = next((k for k, x in enumerate(R) if x['role'] != 10 and norm(x['n']).startswith(norm(n) + ' ') and len(norm(n)) > 5), None)
            if j is not None and j != i: ks.append(j)
            else: rest.append(n)
        r['hp'] = sorted(set(ks)); r['hr'] = rest
for i, r in enumerate(R): r['k'] = i
back = collections.defaultdict(list)
for r in R:
    for j in sorted(set(r.get('hp', []) + r.get('hw', []))): back[j].append(r['k'])
for j, ks in back.items(): R[j]['bk'] = ks
# ---------------------------------------------------------------- builder and owner pairs
UC = {}
b0 = L('../gcat_orgs.json')['rows']; order_ = [r for r in R[:len(b0)]]
for g, r in zip(b0, order_):
    assert re.sub(r'\s+', ' ', g['nm']).strip() == r['n'], (g['nm'], r['n']); UC[g['u']] = r['k']
for u, k in UC.items():
    s = [[UC[b], n, m] for b, n, m in HID['sup'].get(u, []) if b in UC][:8]; c = [[UC[b], n, m] for b, n, m in HID['cust'].get(u, []) if b in UC][:8]
    if s: R[k]['su'] = s
    if c: R[k]['cu'] = c
    if HID['unc'].get(u): R[k]['qo'] = HID['unc'][u]
    if HID['uncb'].get(u): R[k]['qb'] = HID['uncb'][u]
# ---------------------------------------------------------------- planned fleets
for r in R:
    if r.get('pl'):
        if r.get('big'): r['pl'] = [p for p in r['pl'] if 'planet4589' in p[6]]
        n = sum(max(0, (p[1] or 0)) for p in r['pl'] if not p[7]);
        if n: r['pn'] = n
        r['pl'] = [[p[0], p[1], p[2], p[3], p[4], p[5], p[6], p[7]] for p in r['pl']]
        if 11 not in r['rl']: r['rl'].append(11)
    r.pop('big', None)
# ---------------------------------------------------------------- satellite-only lobbying
LD = L('ldasat.json'); RX = re.compile(r'(?i)satellit|starlink|kuiper|low.earth orbit'); last = {}
for f in LD.values():
    hit = [a for a in f['acts'] if RX.search(a[2] or '')]
    if not hit or f['filing_type'][:1] == 'R': continue
    k = (f['reg'], f['client'], f['filing_period'])
    if k not in last or f['dt_posted'] > last[k]['dt_posted']: last[k] = dict(f, hit=hit)
AL = {'AMAZON.COM SERVICES': 'amazon', 'AMAZON.COM': 'amazon', 'AMAZON CORPORATE': 'amazon', 'SPACE EXPLORATION TECHNOLOGIES': 'spacex', 'SPACEX': 'spacex', 'RTX CORPORATION': 'rtx', 'BOEING': 'boeing', 'LOCKHEED MARTIN': 'lockheed', 'BAE SYSTEMS': 'bae', 'AIRBUS AMERICAS': 'airbus', 'L3HARRIS': 'l3harris', 'L3 HARRIS': 'l3harris', 'PLANET LABS': 'planet', 'HAWKEYE 360': 'hawkeye', 'VIASAT': 'viasat', 'VANTOR': 'maxar', 'MAXAR': 'maxar', 'CAPELLA': 'capella', 'ASTRANIS': 'astranis',
      'ICEYE': 'iceye', 'IRIDIUM': 'iridium', 'INTELSAT': 'ses', 'SES ': 'ses', 'EUTELSAT': 'eutelsat', 'DISH': 'echostar', 'KEPLER': 'kepler', 'YORK SPACE': 'york', 'THALES': 'thales', 'UMBRA': 'umbra', 'SIRIUS': 'sirius', 'K2 SPACE': 'k2', 'ROCKET LAB': 'rocketlab'}
NAMEC = {'GARMIN INTERNATIONAL, INC.': 'Garmin', 'UNIVERSITY OF COLORADO': 'University of Colorado', 'ORORATECH': 'Orora Technologies GmbH', 'CESIUMASTRO, INC.': 'CesiumAstro', 'NORTHWOOD SPACE': 'Northwood Space', 'SATCOM DIRECT GOVERNMENT LLC': 'Satcom Direct', 'LOGOS SPACE SERVICES, INC.': 'Logos Space', 'NEC CORPORATION OF AMERICA': 'NEC', 'TOMORROW.IO': 'Tomorrow.io (The Tomorrow Companies Inc.)'}
LS = {}; offmap = C(); LT = C()
for f in last.values():
    amt = float(f['income'] or f['expenses'] or 0); sh = amt * len(f['hit']) / max(1, len(f['acts'])); c = f['client'].upper()
    LT['n'] += 1; LT['amt'] += amt; LT['est'] += sh
    g = next((v for k, v in AL.items() if c.startswith(k)), None); t = ('g', g) if g in G else None
    if not t:
        j = next((by[v]['k'] for k, v in NAMEC.items() if (c.startswith(k) or k in c) and v in by), None)
        if j is None:
            for v in (norm(c), norm(re.sub(r'\(.*', '', c)), norm(c.split(' F/K/A')[0]), norm(c.split('ON BEHALF OF')[-1])):
                if v in NX: j = NX[v]; break
        if j is not None: t = ('g', R[j]['g']) if R[j].get('g') in G else ('k', j)
    if not t: offmap[f['client']] += sh; continue
    o = LS.setdefault(t, dict(n=0, amt=0, est=0, hit=0, tot=0, ex='', url='')); o['n'] += 1; o['amt'] += amt; o['est'] += sh; o['hit'] += len(f['hit']); o['tot'] += len(f['acts'])
    if not o['ex'] or len(f['hit'][0][2]) < len(o['ex']) : o['ex'] = re.sub(r'\s+', ' ', f['hit'][0][2])[:260]; o['url'] = f['filing_document_url']
for (k, v), o in LS.items():
    z = [round(o['amt']), round(o['est']), o['n'], o['hit'], o['tot'], o['ex'], o['url']]
    (G[v] if k == 'g' else R[v])['ls'] = z
D['LT'] = dict(n=LT['n'], amt=round(LT['amt']), est=round(LT['est']), cl=len({f['client'] for f in last.values()}), on=len(LS), off=[[a, round(b)] for a, b in offmap.most_common(80)])
# ---------------------------------------------------------------- scores (harm score removed at the map owner's request)
def band(v, cuts): return 1 + sum(v >= c for c in cuts)
FX = {'United States dollar': 1, 'euro': 1.1, 'pound sterling': 1.3, 'Japanese yen': .0067, 'renminbi': .14, 'Canadian dollar': .72, 'Indian rupee': .012, 'South Korean won': .0007, 'Swiss franc': 1.2, 'Australian dollar': .65}
for r in R:
    r.pop('h', None); g = G.get(r.get('g') or '', {})
    if r['k'] < n0:
        i = r['i']; links = i[5] + len(set(r.get('hp', []) + r.get('hw', [])) - set(r.get('ch', []) + [r['par']])); iT = band(links, [1, 2, 5, 10]); r['i'] = [i[1] + iT + i[3], i[1], iT, i[3], i[4], links] + i[6:]
    else:
        links = len(set(r.get('hp', []) + r.get('hw', []))); ct = r.get('ct') or 0; iL = band((r.get('ls') or [0])[0], [1, 100000, 1000000, 5000000]); iT = band(links, [1, 2, 5, 10]); iG = band(ct, [1e-6, 10, 100, 1000]); r['i'] = [iL + iT + iG, iL, iT, iG, 0, links, ct, 0]
    r['i3'] = (N2I.get(r['cn']) or '') if r['cn'] else ''
# ---------------------------------------------------------------- positions found in the January 2027 address round (round3.py)
RD = L('round3_pos.json'); badc = []; gone = []; K2 = {r.get('k2', r['k']) if r['k'] < n0 or r.get('k2') else r['n']: r for r in R}
def old(k, n): return K2.get(int(k)) if int(k) < n0 or (int(k) in K2) else K2.get(n)
for k, (n, cn) in RD['cn'].items():
    r = old(k, n); assert r['n'] == n; r['cn'] = cn; r['i3'] = N2I.get(cn, '')
for k, v in RD['pos'].items():
    r = old(k, v['n'])
    if not r: gone.append(v['n']); continue   # merged into another entry by dedupe.py
    assert r['n'] == v['n'], (k, r['n'], v['n'])
    a3, nm = i3at(v['x'], v['y'])
    if r['i3'] and a3 and not okc(r['i3'], a3) and v['ps'] != 'fix': badc.append((r['k'], r['n'], r['cn'], nm, v['ps'], v['ad'][:50])); continue
    r['x'], r['y'], r['pc'], r['ps'], r['pu'], r['ad'] = v['x'], v['y'], v['pc'], v['ps'], v['pu'], v['ad']
    if not r['i3'] and a3: r['i3'] = a3; r['cn'] = next((q['cn'] for q in R if q.get('i3') == a3 and q['cn']), nm)
print('round 3: in another country, so left out', badc, 'merged', len(gone))
for r in R: r.pop('k2', None)
I3 = {}
for r in R:
    if r['i3']: I3.setdefault(r['i3'], r['cn'])
for r in R:
    if r.get('cn') and r['i3']: r['cn'] = I3[r['i3']]
# ---------------------------------------------------------------- organisations at exactly the same place
sp = collections.defaultdict(list)
for r in R:
    if r['x'] is not None: sp[(round(r['x'], 3), round(r['y'], 3))].append(r)
for l in sp.values():
    l.sort(key=lambda r: -r['t'])
    for r in l: r['x'], r['y'] = l[0]['x'], l[0]['y']
    if len(l) > 1:
        for r in l: r['sp'] = l[0]['k']
UFIX = {'EarthDaily Analytics': 'https://earthdaily.com/', 'Ooredoo': 'https://www.ooredoo.qa/', 'Astranis': 'https://www.astranis.com/'}   # wrong or dead links in the source lists
for r in R:
    if r['n'] in UFIX: r['u'] = UFIX[r['n']]
def site(u): return bool(u) and re.match(r'https?://', u)
for r in R:
    for k in ('d', 'u', 'wp', 'pu', 'ad', 'op', 'loc', 'prod', 'hp', 'hw', 'hr', 'bk', 'off', 'ct'):
        if r.get(k) in (None, '', [], 0): r.pop(k, None)
    if r.get('u') and not site(r['u']): r.pop('u')
    if r['x'] is None: r.pop('x'); r.pop('y')
    for k in ('on', 'bn', 'io', 'act', 'dead', 're', 're5', 'mil', 'omil', 'gov', 'leo', 'deb', 'dio'):
        if r.get(k) == 0: r.pop(k, None)
    if r.get('par') == -1: r.pop('par')
D['SPXOWN'] = 11107  # SpaceX as owner, working satellites (gcat_orgs.json, oact)
D.update(R=R, G=G, SECT=SECT, I3=I3, NG=n0, MB=HID['milbiz'])
json.dump(D, open('data_stage2.json', 'w'), ensure_ascii=False, separators=(',', ':'))
pc = C(r.get('pc', '-') for r in R[:n0]); pe = C(r.get('pc', '-') for r in R[n0:])
print('records', len(R), 'catalogue', n0, 'bytes', os.path.getsize('data_stage2.json')); print('catalogue placing', pc); print('new placing', pe, dict(STAT)); print('roles', C(x for r in R for x in r['rl'])); print('sources', C(s for r in R for s in r['s'])); print('planned', sum('pn' in r for r in R), sorted([(r['pn'], r['n'][:30]) for r in R if 'pn' in r])[-14:])
print('lobby', D['LT']['n'], D['LT']['amt'], D['LT']['est'], 'clients', D['LT']['cl'], 'matched', len(LS), D['LT']['off'][:30])
print('same spot', C(len(l) for l in sp.values()).most_common(8), max(len(l) for l in sp.values()))
