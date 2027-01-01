#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build ../courts_corrections.html (Built to Convict).

Inputs, all in this folder:
  shell_head.html      page shell, styles and basemap module shared with inequality.html
  app.js               the map application
  content.py           hand-researched mechanisms, entries, culprits, glossary
  data/wpb.json        World Prison Brief country pages, parsed (tools/parse_wpb.py)
  data/geo_wpb.json    geocoded prison administration addresses (tools/geocode.py)
  data/wjp.json        World Justice Project Rule of Law Index factors 7 and 8 (World Bank Data360)
  data/amnesty_*.json  Amnesty International, Death Sentences and Executions 2025
  data/verify.json     result of verify.py; entries that failed are left out
"""
import json, re, os, sys, statistics, subprocess, time, urllib.parse
import pycountry
import content as C

HERE = os.path.dirname(os.path.abspath(__file__))
D = lambda *a: os.path.join(HERE, 'data', *a)
wpb = json.load(open(D('wpb.json'), encoding='utf-8'))
geo = json.load(open(D('geo_wpb.json'), encoding='utf-8'))
wjp = json.load(open(D('wjp.json')))
amn = json.load(open(D('amnesty_status_2025.json'), encoding='utf-8'))
ver = json.load(open(D('verify.json')))
names = json.load(open(D('names.json'), encoding='utf-8'))
CNAME, PNAME = names['CNAME'], names['PNAME']

# ---------------------------------------------------------------- jurisdictions -> ISO3
SPECIAL = {'kosovokosova': 'XKX', 'democratic-republic-congo': 'COD', 'virgin-islands-usa': 'VIR',
           'virgin-islands-united-kingdom': 'VGB'}
def iso3_of(slug, d):
    if slug in SPECIAL: return SPECIAL[slug]
    if d['iso2'] == 'dg': return 'COD'
    if d['iso2'] == 'ko': return 'XKX'
    c = pycountry.countries.get(alpha_2=d['iso2'][:2].upper())
    return c.alpha_3 if c else None
BY = {}
for slug, d in wpb.items():
    i = iso3_of(slug, d)
    assert i, slug
    d['slug'] = slug; d['url'] = 'https://www.prisonstudies.org/country/' + slug
    BY.setdefault(i, []).append(d)
ORDER = {'GBR': ['united-kingdom-england-wales', 'united-kingdom-scotland', 'united-kingdom-northern-ireland'],
         'BIH': ['bosnia-herzegovina-federation', 'bosnia-herzegovina-republika-srpska']}
for i, o in ORDER.items(): BY[i].sort(key=lambda d: o.index(d['slug']))
assert all(len(v) == 1 or k in ORDER for k, v in BY.items()), [k for k, v in BY.items() if len(v) > 1]

WPBNAME = {}
for i, ds in BY.items():
    n = re.sub(r'\s+', ' ', ds[0]['name']).strip()
    n = re.sub(r':.*$', '', n)
    WPBNAME[i] = n
for i in BY:
    if i not in CNAME: CNAME[i] = WPBNAME[i]
CNAME.update({'XKX': 'Kosovo', 'COD': CNAME.get('COD', 'Congo, Dem. Rep.')})
FIX = {'TUR': 'Turkey', 'CIV': "Cote d'Ivoire", 'KOR': 'South Korea', 'PRK': 'North Korea', 'RUS': 'Russia', 'SYR': 'Syria', 'IRN': 'Iran',
       'VEN': 'Venezuela', 'EGY': 'Egypt', 'YEM': 'Yemen', 'LAO': 'Laos', 'KGZ': 'Kyrgyzstan', 'SVK': 'Slovakia', 'BHS': 'the Bahamas',
       'GMB': 'the Gambia', 'COD': 'the Democratic Republic of the Congo', 'COG': 'the Republic of the Congo', 'USA': 'the United States',
       'GBR': 'the United Kingdom', 'NLD': 'the Netherlands', 'PHL': 'the Philippines', 'ARE': 'the United Arab Emirates', 'CZE': 'the Czech Republic',
       'DOM': 'the Dominican Republic', 'CAF': 'the Central African Republic', 'MDV': 'the Maldives', 'SLB': 'the Solomon Islands',
       'MHL': 'the Marshall Islands', 'COM': 'the Comoros', 'SYC': 'the Seychelles', 'CYM': 'the Cayman Islands', 'HKG': 'Hong Kong',
       'MAC': 'Macao', 'FSM': 'the Federated States of Micronesia', 'VIR': 'the US Virgin Islands', 'VGB': 'the British Virgin Islands',
       'BRN': 'Brunei', 'CPV': 'Cabo Verde', 'STP': 'Sao Tome and Principe', 'KNA': 'Saint Kitts and Nevis', 'LCA': 'Saint Lucia',
       'VCT': 'Saint Vincent and the Grenadines', 'TZA': 'Tanzania', 'BOL': 'Bolivia', 'MDA': 'Moldova', 'MKD': 'North Macedonia', 'VNM': 'Vietnam',
       'TWN': 'Taiwan', 'PSE': 'Palestine', 'IMN': 'the Isle of Man', 'CUW': 'Curacao', 'SXM': 'Sint Maarten', 'XKX': 'Kosovo', 'SDN': 'Sudan',
       'FRO': 'the Faroe Islands', 'COK': 'the Cook Islands', 'MNP': 'the Northern Mariana Islands', 'SWZ': 'Eswatini', 'SOM': 'Somalia'}
def pname(i):
    if i in FIX: return FIX[i]
    if i in PNAME: return PNAME[i]
    n = CNAME.get(i, i)
    if ',' in n: n = n.split(',')[0].strip()
    n = re.sub(r'\s*\(.*?\)', '', n).strip()
    return n
def Cap(s): return s[0].upper() + s[1:]
# display names: the plain country name, without the World Bank's inverted forms ("Egypt, Arab Rep.")
for _i in list(CNAME):
    CNAME[_i] = Cap(re.sub(r'^the ', '', pname(_i)))

# ---------------------------------------------------------------- World Prison Brief figures
MONTHS = 'January|February|March|April|May|June|July|August|September|October|November|December'
def when(note):
    """The first date the Brief gives in its note for a figure."""
    if not note: return ''
    best = None
    for rx in (r'\b\d{1,2}\.\d{1,2}\.(?:19|20)\d\d\b', r'\b(?:%s)\s+(?:19|20)\d\d\b' % MONTHS, r'\b(?:19|20)\d\d\b'):
        m = re.search(rx, note)
        if m and (best is None or m.start() < best.start()): best = m
    return best.group(0) if best else ''
def year(note):
    m = re.search(r'(?:19|20)\d\d', when(note))
    return int(m.group(0)) if m else None
def fig(d, k):
    x = d.get(k)
    if not x or x.get('v') is None: return None
    return {'v': x['v'], 'c': 1 if x.get('c') else 0, 'y': when(x.get('note', ''))}
def trend_at(tr, y, col):
    for r in tr:
        if r[0] == y and r[col] is not None: return r[col]
    return None

IND, TREND = {}, {}
def one(d):
    o = {'name': re.sub(r'\s+', ' ', d['name']).strip(), 'url': d['url']}
    for k in ('total', 'rate', 'pre', 'fem', 'juv', 'for', 'est', 'cap', 'occ'):
        f = fig(d, k)
        if f: o[k] = f
    if 'rate' in o and not o['rate']['y'] and 'total' in o: o['rate']['y'] = o['total']['y']
    for k in ('min', 'adm', 'head'):
        if d.get(k): o[k] = d[k][0]
    if d.get('addr'): o['addr'] = ', '.join(d['addr'])
    if d.get('web'): o['web'] = d['web'][0]
    return o
for i, ds in BY.items():
    parts = [one(d) for d in ds]
    if len(parts) == 1:
        w = dict(parts[0])
    else:
        # the Brief lists these jurisdictions separately; combine totals, derive the rate from the implied populations
        w = {'name': WPBNAME[i], 'url': parts[0]['url'], 'combined': 1}
        tot = sum(p['total']['v'] for p in parts if 'total' in p)
        pop = sum(p['total']['v'] / p['rate']['v'] for p in parts if 'total' in p and 'rate' in p)
        w['total'] = {'v': tot, 'c': 1, 'y': parts[0]['total']['y']}
        w['rate'] = {'v': round(tot / pop), 'c': 1, 'y': parts[0]['total']['y']}
        if all('pre' in p for p in parts):
            w['pre'] = {'v': round(sum(p['pre']['v'] * p['total']['v'] for p in parts) / tot, 1), 'c': 1, 'y': parts[0]['pre']['y']}
        if all('cap' in p for p in parts):
            cap = sum(p['cap']['v'] for p in parts)
            w['cap'] = {'v': cap, 'c': 1, 'y': parts[0]['cap']['y']}
            w['occ'] = {'v': round(100 * tot / cap, 1), 'c': 1, 'y': parts[0]['cap']['y']}
        for k in ('min', 'adm', 'head', 'addr', 'web'):
            if k in parts[0]: w[k] = parts[0][k]
    IND[i] = {'wpb': w}
    if len(parts) > 1: IND[i]['parts'] = parts
    # then and now
    t = {}
    if len(ds) == 1:
        tr = ds[0].get('trend') or []
        for key, col in (('tot', 1), ('rate', 2)):
            now = w.get('total' if key == 'tot' else 'rate')
            e = {'y00': trend_at(tr, 2000, col), 'y10': trend_at(tr, 2010, col), 'now': now['v'] if now else None, 'ny': now['y'] if now else ''}
            if e['now'] is not None and (e['y00'] is not None or e['y10'] is not None): t[key] = e
        pt = ds[0].get('pretrend') or []
        if 'pre' in w and pt:
            e = {'y00': trend_at(pt, 2000, 2), 'y10': trend_at(pt, 2010, 2), 'now': w['pre']['v'], 'ny': w['pre']['y']}
            if e['y00'] is not None or e['y10'] is not None: t['pre'] = e
            last = pt[-1]
            if last[1] and last[2] is not None and abs(last[2] - w['pre']['v']) < 0.05: w['pre']['n'] = int(last[1])
    if t: TREND[i] = t

# ranks and medians across every jurisdiction the Brief lists separately
ALLJ = [one(d) for d in wpb.values()]
RATES = sorted([j['rate']['v'] for j in ALLJ if 'rate' in j], reverse=True)
PRES = [j['pre']['v'] for j in ALLJ if 'pre' in j]
OCCS = [j['occ']['v'] for j in ALLJ if 'occ' in j]
NJ, NRATE, NPRE, NOCC = len(ALLJ), len(RATES), len(PRES), len(OCCS)
MEDRATE, MEDPRE = statistics.median(RATES), round(statistics.median(PRES), 1)
NOVER = sum(1 for v in OCCS if v > 100)
def rate_rank(v): return 1 + sum(1 for r in RATES if r > v)
WORLD_TOTAL = sum(j['total']['v'] for j in ALLJ if 'total' in j)

# ---------------------------------------------------------------- death penalty (Amnesty)
ALIAS = {'Cabo Verde': 'CPV', 'Congo': 'COG', "Côte d’Ivoire": 'CIV', 'Czech Republic': 'CZE', 'Kosovo': 'XKX', 'Micronesia': 'FSM', 'Moldova': 'MDA',
         'Türkiye': 'TUR', 'Vatican City': 'VAT', 'Venezuela': 'VEN', 'Bolivia': 'BOL', 'Brunei Darussalam': 'BRN', 'Laos': 'LAO',
         'Morocco/Western Sahara': 'MAR', 'Russia': 'RUS', 'South Korea': 'KOR', 'Tanzania': 'TZA', 'Democratic Republic of the Congo': 'COD',
         'Iran': 'IRN', 'North Korea': 'PRK', 'Palestine (State of)': 'PSE', 'Syria': 'SYR', 'Taiwan': 'TWN', 'United States of America': 'USA',
         'USA': 'USA', 'Viet Nam': 'VNM', 'Gambia': 'GMB', 'Bahamas': 'BHS', 'Sao Tome and Principe': 'STP', 'Eswatini': 'SWZ', 'Timor-Leste': 'TLS',
         'United Arab Emirates': 'ARE', 'Niue': 'NIU', 'Cook Islands': 'COK', 'Central African Republic': 'CAF', 'Saint Kitts and Nevis': 'KNA',
         'Saint Lucia': 'LCA', 'Saint Vincent and the Grenadines': 'VCT', 'Trinidad and Tobago': 'TTO', 'North Macedonia': 'MKD'}
def a2i(n):
    n = n.strip()
    if n in ALIAS: return ALIAS[n]
    try: return pycountry.countries.lookup(n).alpha_3
    except LookupError: raise SystemExit('no ISO for ' + n)
DP = {}
for k, lst in amn.items():
    for n in lst: DP[a2i(n)] = k
assert len(DP) == 199, len(DP)
sys.path.insert(0, os.path.join(HERE, 'tools'))
from g import fetch
# Amnesty's site refuses automated fetching, so the annex figures below are transcribed from the
# report and checked against it by hand. If the report can be fetched, amn_check re-checks them.
_al = os.path.join(HERE, '.cache', 'amnesty_2025_local.txt')   # a copy saved by hand; the site refuses scripts
AMNTXT = re.sub(r'\s+', ' ', open(_al, encoding='utf-8').read() if os.path.exists(_al) else fetch(C.SRC['amn'][1]))
AMNOK = 'ABOLITIONIST' in AMNTXT.upper()
# Annex I, typed from the report and checked against its text below. n=None with plus: figure not given ("+" or "1,000s")
EX25 = [('China', None, 1, '1,000s'), ('Iran', 2159, 1), ('Saudi Arabia', 356, 1), ('Yemen', 51, 1), ('USA', 47, 0), ('Egypt', 23, 0), ('Somalia', 17, 1),
        ('Kuwait', 17, 0), ('Singapore', 17, 0), ('Afghanistan', 6, 0), ('United Arab Emirates', 3, 0), ('Japan', 1, 0), ('South Sudan', 1, 0),
        ('Taiwan', 1, 0), ('Iraq', None, 1), ('North Korea', None, 1), ('Viet Nam', None, 1)]
DS25 = [('China', None, 1, '1,000s'), ('Egypt', 492, 0), ('Democratic Republic of the Congo', 359, 1), ('Nigeria', 243, 1), ('Bangladesh', 185, 1),
        ('Viet Nam', 138, 1), ('India', 128, 0), ('Thailand', 119, 0), ('Yemen', 94, 1), ('Sudan', 87, 1), ('Iraq', 79, 1), ('Indonesia', 68, 1),
        ('Pakistan', 68, 1), ('Sri Lanka', 49, 1), ('Mauritania', 31, 1), ('USA', 23, 0), ('Tunisia', 18, 1), ('Kuwait', 15, 0), ('Malaysia', 15, 0),
        ('Libya', 13, 1), ('Somalia', 13, 1), ('Algeria', 11, 0), ('Mali', 10, 0), ('Tanzania', 8, 1), ('Jordan', 6, 1), ('Laos', 6, 1),
        ('Myanmar', 6, 1), ('Niger', 6, 1), ('Ethiopia', 5, 1), ('Qatar', 4, 1), ('Gambia', 3, 0), ('Maldives', 3, 0), ('United Arab Emirates', 3, 0),
        ('Comoros', 2, 1), ('Kenya', 2, 0), ('Singapore', 2, 0), ('Taiwan', 2, 0), ('Syria', 1, 1), ('Bahrain', 1, 0), ('Japan', 1, 0), ('Lebanon', 1, 0),
        ('Morocco/Western Sahara', 1, 0), ('Trinidad and Tobago', 1, 0), ('Afghanistan', None, 1), ('Iran', None, 1), ('North Korea', None, 1),
        ('Saudi Arabia', None, 1)]
def amn_check(rows, label):
    if not AMNOK:
        print('  amnesty report not fetchable (%d %s rows left as transcribed)' % (len(rows), label)); return
    for r in rows:
        nm, n, plus = r[0], r[1], r[2]
        if n is None: continue
        s = '%s %s%s' % (nm, format(n, ','), '+' if plus else '')
        if nm == 'Democratic Republic of the Congo': s = 'Congo %s+' % n
        if s not in AMNTXT: print('  amnesty annex mismatch (%s): %r' % (label, s))
amn_check(EX25, 'executions'); amn_check(DS25, 'death sentences')
def amn_rows(rows):
    o = {}
    for r in rows:
        o[a2i(r[0])] = {'n': r[1], 'p': r[2], 't': (r[3] if len(r) > 3 else None)}
    return o
EX, DS = amn_rows(EX25), amn_rows(DS25)
def cnt(x, noun):
    if x is None: return None
    if x['n'] is None: return ('thousands of %ss (the figure is a state secret)' % noun) if x['t'] else ('%ss, with no reliable figure' % noun)
    return '%s%s %s%s' % ('at least ' if x['p'] else '', format(x['n'], ','), noun, '' if x['n'] == 1 else 's')
for i in set(list(DP) + list(EX) + list(DS)):
    IND.setdefault(i, {})
    if i in DP: IND[i]['dp'] = DP[i]
    if i in EX: IND[i]['ex'] = EX[i]
    if i in DS: IND[i]['ds'] = DS[i]

# ---------------------------------------------------------------- World Justice Project 2025
WK = ['8', '8.1', '8.2', '8.3', '8.4', '8.5', '8.6', '8.7', '7', '7.1', '7.3', '7.4', '7.5']
WJ = {}
for i, d in wjp.items():
    o = {k: d[k]['2025'] for k in WK if k in d and '2025' in d[k]}
    if o: WJ[i] = o
NWJP = len(WJ)
def wrank(k, i):
    v = WJ[i][k]
    return 1 + sum(1 for o in WJ.values() if k in o and o[k] > v)
for i, o in WJ.items():
    IND.setdefault(i, {})['wjp'] = dict(o, r8=wrank('8', i), r85=wrank('8.5', i), r86=wrank('8.6', i), r87=wrank('8.7', i))
for i in IND:
    if i not in CNAME:
        c = pycountry.countries.get(alpha_3=i); CNAME[i] = c.name if c else i

# ---------------------------------------------------------------- text helpers
def num(v, dp=0):
    if dp == 0: return format(int(round(v)), ',')
    s = ('%.' + str(dp) + 'f') % v
    return s[:-2] if s.endswith('.0') else s
def ordinal(n):
    if 10 <= n % 100 <= 20: suf = 'th'
    else: suf = {1: 'st', 2: 'nd', 3: 'rd'}.get(n % 10, 'th')
    return '%d%s' % (n, suf)
def pc(v): return num(v, 1) + ' per cent'
def circa(f): return 'about ' if f.get('c') else ''
def dated(f): return ' (%s)' % f['y'] if f.get('y') else ''
WPBL = lambda i: ['World Prison Brief: ' + IND[i]['wpb']['name'], IND[i]['wpb']['url']]
AMNL = C.SRC['amn']; WJPL = C.SRC['wjp']
# ---------------------------------------------------------------- regions, for comparisons
import country_converter
REGNAME = {'Southern Europe': 'southern Europe', 'Northern Europe': 'northern Europe', 'Western Europe': 'western Europe', 'Eastern Europe': 'eastern Europe',
           'Western Asia': 'western Asia', 'Southern Asia': 'southern Asia', 'South-eastern Asia': 'south-east Asia', 'Eastern Asia': 'eastern Asia', 'Central Asia': 'central Asia',
           'Northern Africa': 'northern Africa', 'Western Africa': 'western Africa', 'Middle Africa': 'central Africa', 'Eastern Africa': 'eastern Africa', 'Southern Africa': 'southern Africa',
           'Caribbean': 'the Caribbean'}
_cc = country_converter.CountryConverter().data
REG = {a: REGNAME.get(r, r) for a, r in zip(_cc['ISO3'], _cc['UNregion']) if isinstance(r, str)}   # the United Nations regions
def region_mid(i, k):
    r = REG.get(i)
    if not r: return None
    v = [IND[j]['wpb'][k]['v'] for j in IND if REG.get(j) == r and k in IND[j].get('wpb', {})]
    return (r, round(statistics.median(v), 1)) if len(v) >= 5 else None
def region_ends(i, k):
    r = REG.get(i)
    if not r: return None
    v = sorted((WJ[j][k], j) for j in WJ if REG.get(j) == r and k in WJ[j])
    return (r, (v[-1][1], v[-1][0]), (v[0][1], v[0][0])) if len(v) >= 4 else None
import datatext
TX = dict(Cap=Cap, num=num, pc=pc, circa=circa, dated=dated, ordinal=ordinal, rate_rank=rate_rank, NRATE=NRATE, MEDRATE=MEDRATE, MEDPRE=MEDPRE, NWJP=NWJP, TREND=TREND,
          WPBL=WPBL, WJPL=WJPL, AMNL=AMNL, ICCPR=C.SRC['iccpr'], region_mid=region_mid, region_ends=region_ends, pname=pname)
def overview(i): return datatext.overview(i, IND[i], pname(i), TX)
def gen_sections(i): return datatext.sections(i, IND[i], pname(i), TX)
MECH = {m[0]: m for m in C.MECHS}

# ---------------------------------------------------------------- assemble country write-ups
def ok(key): return ver.get(key, {}).get('ok')
HAND = {}
dropped = []
for x in C.E:
    key = '%s/%s' % (x['m'], x['iso'])
    if not ok(key): dropped.append(key); continue
    HAND.setdefault(x['iso'], {}).setdefault(x['m'], []).append(x)
if dropped: print('dropped (failed verification):', dropped)
def srcs(keys): return [C.SRC[k] for k in keys]
MORDER = [m[0] for m in C.MECHS]

CULP = []
# prison administrations, from the World Prison Brief
# the capital lookup placed Reunion's Saint-Denis at the Paris suburb of the same name
geo['reunion-france'].update(lat=-20.8789, lon=55.4481)
for i, ds in BY.items():
    for d in ds:
        g = geo.get(d['slug'])
        if not g: continue
        o = one(d)
        adm = o.get('adm') or o.get('min')
        if not adm: continue
        nm = pname(i) if len(ds) == 1 else o['name']
        place = re.sub(r'\s*\(.*?\)', '', o['name']).strip()
        addr = o.get('addr')
        if addr: addr = re.sub(r'(\b[\w .]+), \1$', r'\1', addr.strip(' .'))
        if g['prec'] == 'address': ad = addr
        elif addr and re.search(r'\d', addr): ad = 'city-level: the Brief gives the address as ' + addr
        elif g['prec'] in ('capital', 'country'): ad = 'city-level: pinned in the capital, %s; the Brief gives no street address' % g['q']
        else: ad = 'city-level: ' + (addr or g['q'])
        txt = 'Runs the prisons of %s' % nm
        if o.get('min') and o.get('adm') and o['min'] != o['adm']: txt += ', under the %s' % re.sub(r'^[Tt]he ', '', o['min'])
        txt += '.'
        if o.get('head'): txt += ' Head of the administration as listed by the World Prison Brief: %s.' % o['head'].strip(' .')
        if 'total' in o: txt += ' It holds %s%s people%s.' % (circa(o['total']), num(o['total']['v']), dated(o['total']))
        if o.get('web'): txt += ' Website: %s' % o['web']
        CULP.append(dict(id='adm_' + d['slug'], n=adm, k='gov', iso=i, lat=round(g['lat'], 5), lon=round(g['lon'], 5), ad=ad, pl=place, m=[adm], txt=txt, src=[['World Prison Brief: ' + o['name'], d['url']]]))

# where the hand entry already tells the whole story, it stands in place of the text written from data
REPLACES = {'jud_bribe'}
WRITE = {}
NSEC = NHAND = NGEN = 0
MCOUNT = {}
for i in sorted(IND):
    gen = gen_sections(i)
    hand = HAND.get(i, {})
    P = overview(i)
    src = []
    if i in C.OVER and ok('over/' + i):
        P = P[:1] + [C.OVER[i]['t']]; src += srcs(C.OVER[i]['src'])
    secs = []
    for mid in MORDER:
        if mid not in gen and mid not in hand: continue
        ps = []; ss = []
        g = gen.get(mid)
        # beside a researched account only the figure is kept, and for the death penalty the explanation of sentences and executions follows the account
        if g and mid not in hand: ps += g[0]; ss += g[1]
        elif g and mid not in REPLACES and mid != 'death': ps += g[0][:1]; ss += g[1]
        for x in hand.get(mid, []):
            ps += x['t']; ss += srcs(x['src'])
        if g and mid in hand and mid == 'death': ps.append(g[2]); ss += g[1]
        seen = set(); ss = [s for s in ss if not (s[1] in seen or seen.add(s[1]))]
        secs.append(dict(h=MECH[mid][1], m=mid, p=ps, g=0 if mid in hand else 1, src=ss))
        NSEC += 1; NHAND += 1 if mid in hand else 0; NGEN += 0 if mid in hand else 1
    if not P and not secs: continue
    secs.sort(key=lambda s: (s['g'], MORDER.index(s['m'])))
    if 'wpb' in IND[i]: src.insert(0, WPBL(i))
    if 'dp' in IND[i]: src.append(AMNL)
    if 'wjp' in IND[i]: src.append(WJPL)
    WRITE[i] = dict(i=P, s=secs, src=src)
    MCOUNT[i] = len(secs)

# ---------------------------------------------------------------- rings: executions and death sentences, 2025
cent = json.load(open(D('centroids.json')))
CENTFIX = {'USA': [-98.5, 39.5], 'RUS': [60, 58], 'CAN': [-100, 57], 'CHN': [104, 35], 'IDN': [113.9, -0.8], 'MYS': [102.2, 4.2], 'JPN': [138.3, 36.2],
           'VNM': [107.8, 14.3], 'SOM': [45.8, 4.5], 'TWN': [121, 23.7], 'SGP': [103.82, 1.35], 'BHR': [50.55, 26.03], 'MDV': [73.5, 4.2], 'COM': [43.35, -11.7],
           'TTO': [-61.25, 10.45]}
cent.update(CENTFIX)
RINGS = []
for i in sorted(set(EX) | set(DS)):
    if i not in cent: print('  no centroid for ring', i); continue
    RINGS.append(dict(iso=i, lon=round(cent[i][0], 3), lat=cent[i][1], X=EX.get(i), S=DS.get(i),
                      labX=Cap(cnt(EX[i], 'execution')) if i in EX else None, labS=Cap(cnt(DS[i], 'death sentence')) if i in DS else None))

# ---------------------------------------------------------------- world and international write-ups
EXTOT = sum(x['n'] for x in EX.values() if x['n'])
assert EXTOT + 8 == 2707, EXTOT   # Amnesty counts each '+'-only country as two
def lst(rows, f):
    o = ['%s (%s)' % (pname(i), f(v)) for v, i in rows]
    return ', '.join(o[:-1]) + ' and ' + o[-1]
big = lambda i: IND[i]['wpb'].get('total', {}).get('v', 0) >= 1000   # the essay names only systems holding at least 1,000 people
top_rate = sorted([(IND[i]['wpb']['rate']['v'], i) for i in IND if 'wpb' in IND[i] and 'rate' in IND[i]['wpb']], reverse=True)[:5]
top_pre = sorted([(IND[i]['wpb']['pre']['v'], i) for i in IND if 'wpb' in IND[i] and 'pre' in IND[i]['wpb'] and big(i)], reverse=True)[:5]
top_occ = sorted([(IND[i]['wpb']['occ']['v'], i) for i in IND if 'wpb' in IND[i] and 'occ' in IND[i]['wpb']], reverse=True)[:5]
NPRE50 = sum(1 for v in PRES if v >= 50)
wj8 = sorted([(o['8'], i) for i, o in WJ.items()])
jprate = num(IND['JPN']['wpb']['rate']['v'])
FILL = dict(npre50=NPRE50, npre=NPRE, toppre=lst(top_pre, lambda v: num(v, 1) + '%'), nover=NOVER, nocc=NOCC, topocc=lst(top_occ, lambda v: num(v) + '%'),
            nwjp=NWJP, lowwj=', '.join(pname(i) for v, i in wj8[:4]) + ' and ' + pname(wj8[4][1]), extot=num(EXTOT + 8), nrate=NRATE,
            toprate='%s in %s' % (num(top_rate[0][0]), pname(top_rate[0][1])), jprate=jprate)
GW = {}
for k, e in (('world', C.WORLD), ('intl', C.INTL)):
    assert ok('essay/' + k), 'essay failed verification: ' + k
    GW[k] = dict(t=e['title'], p=[re.sub(r'\{(\w+)\}', lambda m: str(FILL[m.group(1)]), x) for x in e['p']], src=srcs(e['src']))

# ---------------------------------------------------------------- about, method, completeness
nhandE = sum(len(v) for h in HAND.values() for v in h.values())
WIKIKEYS = {k for k in C.SRC if k.endswith('wiki')}
WIKIE = [x for x in C.E if ok('%s/%s' % (x['m'], x['iso'])) and WIKIKEYS & set(x['src'])]
NWIKI, NWIKIC = len(WIKIE), len({x['iso'] for x in WIKIE})
# coverage: every practice in every country would be one write-up
NCELL = len(C.MECHS) * len(WRITE)
handcells = {(i, m) for i in HAND for m in HAND[i]}
PH = 100.0 * len(handcells) / NCELL; PG = 100.0 * (NHAND + NGEN) / NCELL
NGAP = len(C.GAPS); PT = 100.0 * len(C.MECHS) / (len(C.MECHS) + NGAP)
CAPT = 'https://welcometoyourgalaxy.github.io/maps/prison_industry_world.html'

ABOUT = """
<h1>About this map</h1>
<p>This map goes with the Courts and Corrections section of the Suppression page on Welcome to Your Galaxy. That section is about the United States: how its courts and prisons came to be run in a way that keeps the cells full. Here the same question is asked everywhere. Which laws and everyday procedures put people in prison who would not be there otherwise, and what does it look like from the inside of a case?</p>
<p>Click a country. It opens with a short account of the place. Then come the figures: how many people are locked up, how many are still waiting for a trial, how full the buildings are, whether the state kills people, and how the courts score when local households and lawyers are asked about them. Below the figures are the practices written up so far. Open any of them to read how it works, who decides, and what it does to the person caught in it.</p>
<p>The points are the offices that run each country's prisons, with an address, so you know where a letter goes. The circles show the death penalty in 2025: an open ring for the people sentenced to death and a shaded disc inside it for the people killed.</p>
<p>The companies that make money from prisons have a map of their own, <a href="%s" target="_blank" rel="noopener">The Captive Market</a>, so they are not repeated here.</p>
<p>I made this map with Claude AI. Take it as you will.</p>
""" % CAPT
METHOD = """
<h1>Method and sources</h1>
<p>Updated 31 December 2026. The map holds %d practices, %d country and territory panels, %d write-ups researched by hand in %d countries, %d more written from published figures, and the prison administrations of %d systems.</p>
<h2>Two kinds of write-up</h2>
<p>The first kind was researched one at a time. Each lists its sources, and each has a set of check phrases: the figures or wording it depends on. A script opens every source and confirms the phrases are on the page. If one is missing, the write-up is left out of the map. Fair Trials and Reuters block scripts, so their figures were read by hand.</p>
<p>The second kind is written from a country's published figures: prisoners still awaiting trial, overcrowding, the death penalty, bribery in the courts and government pressure on them. The numbers and the comparisons with other countries in these are specific to the country. The explanation of what a figure like that means in daily life is general, and describes what usually happens at that level, not something a researcher saw in that particular prison. The write-ups on bribery and government pressure appear only for countries scoring below 0.65 out of 1. Every country's score is in its table of figures whatever it is.</p>
<h2>Prison figures</h2>
<p><a href="https://www.prisonstudies.org/" target="_blank" rel="noopener">World Prison Brief</a>, Institute for Crime and Justice Policy Research, Birkbeck, University of London, read in December 2026, with the date the Brief gives for each figure. The Brief lists England and Wales, Scotland and Northern Ireland separately, and the two entities of Bosnia and Herzegovina. The map adds them together and shows each below the country figure. Some countries leave police cells or particular kinds of detention out of their numbers, and the Brief's page for each country says which.</p>
<h2>Death penalty</h2>
<p>Amnesty International, <a href="https://www.amnesty.org/en/wp-content/uploads/2026/05/ACT5007782026ENGLISH.pdf" target="_blank" rel="noopener">Death Sentences and Executions 2025</a>: the legal position of each country at 31 December 2025, and the sentences and executions recorded during the year. Where the report prints a plus sign, Amnesty confirmed that number and believes there were more, and the map says "at least".</p>
<h2>Court scores</h2>
<p>World Justice Project, Rule of Law Index 2025, for %d countries, taken from the World Bank's Data360 service. The scores come from surveys of households and legal experts, so they measure how the system is experienced, which can be different from what the law says.</p>
<h2>Write-ups researched by hand</h2>
<p>The main sources are Human Rights Watch's World Report 2026; the US Sentencing Commission, Bureau of Justice Statistics and Pew Research Center; The Sentencing Project, the Prison Policy Initiative, the ACLU, the Brennan Center, Worth Rises and the Death Penalty Information Center; the Equal Justice Initiative; B'Tselem and HaMoked; Fair Trials; the Committee to Protect Journalists; and UNODC. %d of them, in %d countries, use a Wikipedia article for a figure that the article itself sources. Cases that were still moving were checked again in December 2026.</p>
<h2>Addresses</h2>
<p>Prison administrations are pinned at the address the World Prison Brief gives, placed with OpenStreetMap's geocoder. Where no street could be found, the point sits in the city or the capital and its card says so.</p>
<h2>Basemaps</h2>
<p>The same five basemaps as the other maps in this series.</p>
""" % (len(C.MECHS), len(WRITE), nhandE, len(HAND), NGEN, len(CULP), NWJP, NWIKI, NWIKIC)
COMPLETE = """<h1>How complete is this map?</h1>
<p>Roughly 5 to 10 per cent of the whole subject. Here is how that is worked out.</p>
<p>Think of a grid with every practice down the side and every country across the top. With %d practices and %d countries and territories it has about %s squares. So far %d of them have been researched by hand, which is about %.1f per cent. Another %d are filled from published figures, which brings the total to about %d per cent, but those are thinner, because a figure tells you how bad something is and not how the local law does it.</p>
<p>The list of practices is itself incomplete. These %d are not covered anywhere on the map yet: %s. Counting them, the map covers about %d in every 100 of the practices it ought to.</p>
<table class='kv cmp'><tr><th>What</th><td>How many</td><td>What is missing</td></tr>
<tr><th>Prison figures</th><td>%d</td><td>Countries and territories with World Prison Brief figures, which is nearly all of them. It has none for North Korea or Eritrea, for example.</td></tr>
<tr><th>Court scores</th><td>%d</td><td>Countries the World Justice Project surveys. It does not cover the rest.</td></tr>
<tr><th>Researched by hand</th><td>%d</td><td>Write-ups in %d countries. The United States has %d of them, because this map started from a section about it. Most countries have none yet.</td></tr>
<tr><th>Prison offices</th><td>%d</td><td>%d at a street address, the rest in the right city.</td></tr></table>
<p>If a country has a short list, it means the research has not been done. It does not mean the country has few problems.</p>""" % (
    len(C.MECHS), len(WRITE), num(round(NCELL, -2)), len(handcells), PH, NGEN, round(PG), NGAP, ', '.join(C.GAPS[:-1]) + ' and ' + C.GAPS[-1], round(PT),
    sum(1 for i in IND if 'wpb' in IND[i]), NWJP, nhandE, len(HAND), sum(len(v) for v in HAND.get('USA', {}).values()),
    len(CULP), sum(1 for c in CULP if not c['ad'].startswith('city-level')))

# ---------------------------------------------------------------- emit
J = lambda o: json.dumps(o, ensure_ascii=False, separators=(',', ':'))
STATS = dict(NJ=NJ, NRATE=NRATE, NPRE=NPRE, NOCC=NOCC, NOVER=NOVER, MEDRATE=MEDRATE, MEDPRE=MEDPRE, NWJP=NWJP, nhand=nhandE, ngen=NGEN, nhandc=len(HAND))
data = '\n'.join([
 'var CNAME=' + J({i: CNAME[i] for i in sorted(CNAME)}) + ';',
 'var PNAME=' + J({i: pname(i) for i in sorted(CNAME) if pname(i) != CNAME[i]}) + ';',
 'var IND=' + J(IND) + ';',
 'var TREND=' + J(TREND) + ';',
 'var WRITE=' + J(WRITE) + ';',
 'var GWRITE=' + J(GW) + ';',
 'var CULP=' + J(CULP) + ';',
 'var RINGS=' + J(RINGS) + ';',
 'var MECHS=' + J([dict(id=m[0], n=m[1]) for m in C.MECHS]) + ';',
 'var MCOUNT=' + J(MCOUNT) + ';',
 'var GLOSS=' + J(C.GLOSS) + ';',
 'var GLAUTORAW=' + J(C.GLAUTO) + ';',
 'var GLALIASRAW=' + J(C.GLALIAS) + ';',
 'var ABOUT=' + J(ABOUT) + ';',
 'var METHOD=' + J(METHOD) + ';',
 'var COMPLETE=' + J({'h': COMPLETE}) + ';',
 'var STATS=' + J(STATS) + ';',
])
head = open(os.path.join(HERE, 'shell_head.html'), encoding='utf-8').read()
app = open(os.path.join(HERE, 'app.js'), encoding='utf-8').read()
html = head + '\n\n<script>\n' + data + '\n' + app + '\n</script>\n\n</body>\n</html>\n'
out = os.path.join(HERE, '..', 'courts_corrections.html')
open(out, 'w', encoding='utf-8').write(html)
print('wrote', os.path.normpath(out), len(html), 'bytes')
print('countries', len(WRITE), '| hand entries', nhandE, 'in', len(HAND), 'countries | from data', NGEN, '| culprits', len(CULP), '| rings', len(RINGS))
print('world total', WORLD_TOTAL, '| executions typed', EXTOT, '| over capacity', NOVER, 'of', NOCC, '| pre>=50%', NPRE50, 'of', NPRE)
