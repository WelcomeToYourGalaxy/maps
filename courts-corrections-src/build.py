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
OKSRC = re.compile(r"^(According to (?:the specialists V-Dem asks|an? [^,]*?(?:survey|report)[^,]*|the World Justice Project survey)), (.*)$")
def okjoin(oks):
    """Say each source once, then carry on with it: 'According to X, a. It also says that b.'"""
    plain, by = [], {}
    for x in oks:
        x = x[0].upper() + x[1:]; m = OKSRC.match(x)
        if m: by.setdefault(m.group(1), []).append(m.group(2))
        else: plain.append(x + '.')
    for src, l in by.items():
        they = 'specialists' in src
        for n, t in enumerate(l):
            plain.append(('%s, %s.' % (src, t)) if n == 0 else '%s %s.' % ((('They also say that', 'They add that', 'They say too that') if they else ('It also says that', 'It adds that', 'It says too that'))[(n - 1) % 3], t))
    return ' '.join(plain)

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
for i in sorted(set(list(DP) + list(EX) + list(DS))):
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
GEO2 = json.load(open(D('geo2.json')))     # the second and third address passes (tools/geocode2.py), each read by eye
MIN = re.compile(r'(?i)minist|وزارة|inisterio|inistério|Cekani|Government building')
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
        g2 = GEO2.get(d['slug']); pn = ''
        if g2:
            g = dict(lat=g2['lat'], lon=g2['lon'], prec='address', q=g2['q'])
            hasst = bool(addr and re.search(r'(?i)\d|street|road|avenue|rue|calle|drive|square|place|prison|hala|magu|building|immeuble|edific', re.sub(r'(?i)(p\.? ?o\.? ?box|b\.? ?p\.?|private bag|caixa postal|postboks|apartado)[^,]*', '', addr)))
            if g2['cls'].startswith('highway') and 'bus_stop' not in g2['cls']: pn = 'The marker is on this street, not on the exact building.'
            elif g2['cls'] == 'highway/bus_stop': pn = 'The marker is at the stop outside.'
            elif MIN.search(g2['q'] + ' ' + g2['dn'].split(',')[0]) and not hasst: pn = 'The office gives no street address, so the marker is on the ministry it comes under.'
            elif 'prison' in g2['cls'] and not (addr and re.search(r'(?i)prison|correction|maison d|central', addr)): pn = 'The office gives no street address, so the marker is on the main prison.'
            if not addr: addr = re.sub(r'^.*?, ', '', d.get('name') or '') and ('not published by the World Prison Brief')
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
        CULP.append(dict(id='adm_' + d['slug'], n=adm, k='gov', pn=pn, iso=i, lat=round(g['lat'], 5), lon=round(g['lon'], 5), ad=ad, pl=place, m=[adm], txt=txt, src=[['World Prison Brief: ' + o['name'], d['url']]]))

# ---------------------------------------------------------------- practices covered worldwide from legal and survey sources
import worldtext as WT
import standards as ST
import round7 as R7      # adds to WT.GENS, so it comes straight after worldtext
import round8 as R8
import round9 as R9
import genuine as GN
import own as OWN
NOWN = 0
try: import arrests as AR
except ImportError: AR = None
WD = json.load(open(D('world.json')))
for _i in WT.STALE:
    if _i in WD: WD[_i].pop('ccp', None); WD[_i].pop('con', None)
    if _i in WD and _i in WT.CR.T: WD[_i]['ccp'] = WT.CR.T[_i]['ccp']; WD[_i]['con'] = WT.CR.T[_i]['con']
for _i in ('MLI', 'TGO', 'BFA', 'TLS'): WD[_i]['ccp']['supap_6'] = 1   # a council of the judiciary chooses or proposes the judges
WD['USA'].pop('age', None)   # differs from state to state; the researched entry covers it
for i in WD: WD[i].setdefault('un', {})
UNP = ['United Nations Office on Drugs and Crime, prisoners held, by country', 'https://data.unodc.org/datareport/prison-held']
UND = ['United Nations Office on Drugs and Crime, deaths in prison, by country', 'https://data.unodc.org/datareport/prison-mortality']
BKK = ['United Nations Rules for the Treatment of Women Prisoners (the Bangkok Rules), rule 64', 'https://www.unodc.org/documents/justice-and-prison-reform/Bangkok_Rules_ENG_22032015.pdf']
TR = json.load(open(D('treaties.json'))); TX.update(TR=TR, USF=json.load(open(D('usf.json'))), WG=json.load(open(D('wgeid.json'))))
TX.update(MANDELA=C.SRC['mandela'], UN193={i for i in IND if 'dp' in IND[i]}, IND=IND, UNP=UNP, UND=UND, BKK=BKK, AGESRC=C.SRC['hrwau'], about=datatext.about)
_dr = {i: WT.deaths_rate(i, WD, TX) for i in WD}; TX['MEDDEATH'] = statistics.median([r[2] for r in _dr.values() if r]); NDEATH = sum(1 for r in _dr.values() if r)
TX['MEDFEM'] = statistics.median([IND[i]['wpb']['fem']['v'] for i in IND if 'fem' in IND[i].get('wpb', {})])
for i, r in _dr.items():
    if r and i in IND: IND[i]['dr'] = [round(r[2], 1), r[1]]
for i in WD:
    if i in IND and WD[i].get('age', {}).get('lo') is not None: IND[i]['age'] = WD[i]['age']['lo']
WCOV = {}     # practice -> countries with an answer, good or bad
def heading(mid, i):
    """a milder heading where the figures do not support the full one"""
    w = WD.get(i, {}); v = w.get('vd', {}); x = IND[i].get('wjp', {}); c = w.get('ccp') or {}
    if mid == 'jud_capture' and (x.get('8.6', 0) >= .5 if '8.6' in x else v.get('juhcind', 0) >= 2): return 'Pressure on the courts from the government'
    if mid == 'jud_bribe' and (x.get('8.5', 0) >= .5 if '8.5' in x else v.get('jucorrdc', 0) >= 2): return 'Bribes in the courts'
    if mid == 'lawyer' and min(v.get('clacjstm', 0), v.get('clacjstw', 9)) >= 2: return 'Not everyone gets a lawyer and a fair hearing'
    if mid == 'torture' and v.get('cltort', 0) >= 2: return 'Torture that still happens'
    if mid == 'status_crimes' and min(v.get('cldiscm', 0), v.get('cldiscw', 9)) >= 2: return 'Trouble for saying what you think'
    if mid == 'incommunicado': return 'Cut off from a lawyer and family after an arrest'
    if mid == 'auto_remand': return 'Bail that judges rarely give' if i in WT.I2.BAIL and WT.I2.BAIL[i][0] == 'R' else 'No release before trial for some crimes'
    if mid == 'money_bail' and i in WT.I2.BAILH: return 'Bail that people cannot afford'
    if mid == 'mand_min' and i in R7.TIP and i not in WT.FIXLIFE and 'mand_min' not in HAND.get(i, {}): return 'A minimum sentence that the law sets in advance'
    if mid == 'killed' and WD[i]['vd']['clkill'] == 2: return 'Killings by officials'
    if mid == 'badlaw' and WD[i]['vd']['cltrnslw'] == 2: return 'Officials who apply the law as they like'
    if mid == 'sexwork' and i in ('ARM', 'AZE', 'RUS'): return 'Fined for selling sex'
    if mid == 'sexwork': return 'Selling sex is against the law'
    if mid == 'debt' and 'cheque' in R8.DEBT[i][0] and i != 'JOR': return 'Prison for a cheque that the bank refuses'
    if mid == 'groups' and WD[i]['vd']['csreprss'] == 2: return 'Trouble for running a campaign group'
    if mid == 'groups' and WD[i]['vd']['csreprss'] == 0: return 'Hunted down for belonging to a group'
    if mid == 'union' and R9.RATE[i] == 3: return 'Trouble for joining a union'
    if mid == 'conscript' and i in R9.FEW: return 'Some people are called up for the army'
    if mid == 'conscript': return 'Made to serve in the army'
    if mid == 'hiv': return 'People with HIV have been prosecuted'
    if mid == 'fines_jail' and i in R9.DODGE: return 'Prison for not paying a fine on purpose'
    if mid == 'aftersent' and i in R9.AF9: return 'Prison with an end date that can move'
    if mid == 'strip_search' and i in R9.ST9: return 'Strip searches that went to court'
    if mid == 'suicide': return 'A suicide attempt is a crime'
    if mid == 'marital' and i in ('MYS', 'UGA', 'MAR', 'KWT', 'FSM', 'LBN'): return 'A gap in the law on rape in marriage'
    if mid == 'psych' and i == 'JPN': return 'Kept in a psychiatric hospital against your will'
    if mid == 'vagrancy' and i in R7.VAG: return 'Punished for begging'
    if mid == 'pay_stay' and i in R7.PAY: return 'Wages taken to pay for your own cell'
    if mid == 'strip_search' and i in R7.STRIP7 and i not in WT.I2.STRIP: return 'Made to undress for a search'
    if mid == 'strip_search': return 'Strip searches used to humiliate'
    if mid == 'private_prisons': return 'Prisons run for profit'
    if mid == 'solitary' and i in WT.IN.SOLI and i not in WT.SOLD: return 'Kept alone in a cell'
    if mid == 'sexual': return 'Sexual violence in custody'
    if mid == 'who_picks' and i == 'GNB': return 'The council that protected judges was dissolved'
    if mid == 'who_picks' and i in WT.CR.PICK: return 'Judges picked by the people in power'
    if mid == 'promises' and i in WT.CR.LEFT: return 'No constitution in use'
    if mid == 'vanish' and TX['WG'][i][0] < 20: return 'People taken away and never explained'
    if mid == 'hold': return 'Up to %d hours in a cell before a judge sees you' % WT.HR[i] if i in WT.HR else 'No time limit in the constitution for holding you'
    if mid == 'conv_rate': return 'Nearly everyone who is charged is convicted'
    if mid == 'life_nopar': return 'Decades in prison before anyone may look again' if WT.LIFE.get(i) else MECH[mid][1]
    if mid == 'solitary': return 'Alone in a punishment cell'
    if mid == 'investig' and x.get('8.1', 0) >= .45: return 'Crimes that go unsolved'
    if mid == 'unequal' and x.get('8.4', 0) >= .5: return 'Not everyone is treated alike'
    if mid == 'costs' and w['db']['cost'] < 40: return 'Going to court is slow or costs a lot'
    if mid == 'inspect' and (w.get('npm') or [None])[0]: return 'Prison inspectors promised and not appointed yet'
    if mid == 'inspect': return 'No agreement to surprise prison inspections'
    if mid == 'special_courts': return 'Soldiers as judges'
    if mid == 'blasph' and w['bl'][0] != 'Prison' and w['bl'][0] != 'Death': return 'A law against insulting religion'
    if mid == 'drugs' and 'Persons held|Acts involving controlled psycho-active substances' not in w['un']: return 'Prosecuted for having drugs'
    if mid == 'who_picks':
        a = {k for k in range(1, 8) if c.get('supnom_%d' % k) == 1 or c.get('supap_%d' % k) == 1}
        return 'No rule on who picks the top judges' if not a else 'Politicians choose the judges' if a & {4, 5} else MECH[mid][1]
    return MECH[mid][1]

# where the hand entry already tells the whole story, it stands in place of the text written from data
REPLACES = {'jud_bribe'}
WRITE = {}
NSEC = NHAND = NGEN = 0; NWEAK = {}
MCOUNT = {}
for i in sorted(IND):
    gen = gen_sections(i); oks = []
    hand = HAND.get(i, {})
    if i in WD:
        for mid, f in WT.GENS.items():
            r = f(i, WD, TX)
            if r is None: continue
            WCOV.setdefault(mid, set()).add(i)
            if r[0] == 'bad': gen[mid] = (r[1], r[2])
            elif r[1]: oks.append(r[1])
        v = WD[i].get('vd', {}); ex = WT.capture_extra(i, WD, TX)
        if ex:
            if 'jud_capture' in gen: gen['jud_capture'] = (gen['jud_capture'][0][:1] + [ex[0]] + gen['jud_capture'][0][1:], gen['jud_capture'][1] + ex[1])
            elif '8.6' not in IND[i].get('wjp', {}) or v.get('juhcind', 9) <= 2: gen['jud_capture'] = ([ex[0], 'You may never notice this in an ordinary case. You see it when your case touches somebody with power: a minister\'s land, a party official\'s son, a protest. To find out how a government does this in any country, look up three things. Who appoints the judges? Who can remove them? Who decides which judge gets which case?'], ex[1])
        if 'jucorrdc' in v and '8.5' not in IND[i].get('wjp', {}):
            WCOV.setdefault('jud_bribe', set()).add(i)
            if v['jucorrdc'] <= 2:
                gen['jud_bribe'] = (['How often do people in %s pay a bribe to speed up a case or get the result they want? Specialists asked by the V-Dem project about 2025 say: %s.' % (pname(i), {0: 'always', 1: 'usually', 2: 'about half of the time'}[v['jucorrdc']]),
                    'Anyone along the way can ask for one. An officer decides whether to write down the arrest. A clerk can lose a file or find it, and a judge sets bail. If you have money it can look like a way out. If you do not, you may stay in jail on weak evidence while somebody who paid goes home. If anyone ever asks you for a bribe, write down the name, the date and the amount. A journalist or an anti-corruption body usually needs several examples with dates before they can act.'], ex[1] if ex else [WT.VD])
            else: oks.append('according to the specialists V-Dem asks, people rarely bribe the courts')
        if 'vd' in WD[i] or '8.6' in IND[i].get('wjp', {}): WCOV.setdefault('jud_capture', set()).add(i)
    if AR and i in AR.T:
        for mid, t in AR.T[i].items():
            if mid in gen and mid == 'jud_capture': gen[mid] = ([t] + gen[mid][0], [AR.src(i)] + gen[mid][1])
            elif mid not in hand or mid == 'arrest': gen[mid] = ([t], [AR.src(i)])
            WCOV.setdefault(mid, set()).add(i)
    if IND[i].get('dp') == 'A': oks.insert(0, 'the country has abolished the death penalty')
    P = overview(i)
    src = []
    if i in C.OVER and ok('over/' + i):
        P = P[:1] + [C.OVER[i]['t']]; src += srcs(C.OVER[i]['src'])
    secs = []
    for mid in MORDER:
        own = [x for x in OWN.OWN.get(i, []) if x[0] == mid]
        if mid not in gen and mid not in hand and not own: continue
        ps = []; ss = []
        g = gen.get(mid)
        # beside a researched account only the figure is kept, and for the death penalty the explanation of sentences and executions follows the account
        if g and mid not in hand: ps += g[0]; ss += g[1]
        elif g and mid not in REPLACES and mid != 'death': ps += g[0][:1]; ss += g[1]
        for x in hand.get(mid, []):
            ps += x['t']; ss += srcs(x['src'])
        if g and mid in hand and mid == 'death': ps.append(g[2]); ss += g[1]
        seen = set(); ss = [s for s in ss if not (s[1] in seen or seen.add(s[1]))]
        if own:         # written from a report on this country: takes the place of the text from worldwide data, stands beside an older researched one
            for _, hh, pp, sr in own:
                secs.append(dict(h=hh, m=mid, p=pp, g=0, src=sr)); NSEC += 1; NOWN += 1
            if mid not in hand: continue
        if mid not in hand and GN.weak(mid, i, heading(mid, i), ps[0], IND[i].get('wpb', {}).get('total', {}).get('v')):
            NWEAK[mid] = NWEAK.get(mid, 0) + 1; continue
        if mid == 'arrest' and sum((WD.get(i, {}).get('fh') or [0])) >= 12:      # a fair account of a country that mostly behaves is background, not a criticism
            P = P + [' '.join(ps)]; src += ss; continue
        if mid == 'blasph' and mid not in hand:
            ps = [ps[0] + (' A United States commission counted at least %d cases between 2014 and 2018.' % GN.BLNUM[i] if i in GN.BLNUM else ' A United States commission found that the state used it between 2014 and 2018.')] + ps[1:]; ss = ss + [GN.BLSRC]
        secs.append(dict(h=MECH[mid][1] if mid in hand else heading(mid, i), m=mid, p=ps, g=0 if mid in hand else 1, src=ss))
        NSEC += 1; NHAND += 1 if mid in hand else 0; NGEN += 0 if mid in hand else 1
    if not P and not secs: continue
    secs.sort(key=lambda s: (s['g'], MORDER.index(s['m'])))
    if 'wpb' in IND[i]: src.insert(0, WPBL(i))
    if 'dp' in IND[i]: src.append(AMNL)
    if 'wjp' in IND[i]: src.append(WJPL)
    WRITE[i] = dict(i=P, s=secs, src=src)
    if oks: WRITE[i]['ok'] = ('This country does better on some of the things this map criticises elsewhere. ' if len(oks) > 2 else 'This country does better on one or two things. ') + okjoin(oks)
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
NAR = len(AR.T) if AR else 0
CAPT = 'https://welcometoyourgalaxy.github.io/maps/prison_industry_world.html'

ABOUT = """
<h1>About this map</h1>
<p>This map goes with the Courts and Corrections section of the Suppression page on Welcome to Your Galaxy. That section is about the United States: how its courts and prisons came to be run in a way that keeps the cells full. This map asks the same question everywhere. Which laws and everyday procedures put people in prison who would not be there otherwise, and what does it look like from the inside of a case?</p>
<p>Click a country. It opens with a short account of the place. Then come the figures: how many people are in prison, how many are still waiting for a trial, how full the buildings are and whether the state kills people. They also show how local households and lawyers score their own courts. Below the figures are the practices I have covered so far. Open any of them to read how it works, who decides, and what it does to the person caught in it.</p>
<p>The points are the offices that run each country's prisons, with an address, so you know where a letter goes. The circles show the death penalty in 2025: an open ring for the people sentenced to death and a shaded disc inside it for the people killed.</p>
<p>The companies that make money from prisons have a map of their own, <a href="%s" target="_blank" rel="noopener">The Captive Market</a>, so this one does not repeat them.</p>
<p>If you want to do something about any of it, open <b>How to change it</b>, at the top of the map. It is a guide for beginners to changing these laws and habits, and it says where that is not realistic.</p>
<p>I made this map with Claude AI. Take it as you will.</p>
""" % CAPT
USED = {x["m"] for w in WRITE.values() for x in w["s"]}; LIVE = [m for m in C.MECHS if m[0] in USED]; print("practices in use", len(LIVE), "own entries", NOWN, "| none left:", [m[0] for m in C.MECHS if m[0] not in USED])
METHOD = """
<h1>Method and sources</h1>
<p>Updated 2 January 2027. The map holds %d practices and %d country and territory pages. I researched %d write-ups one at a time, in %d countries. For %d countries there is an account of what follows an arrest, written by hand from one source. Another %d write-ups come from published data.</p>
<h2>What earns a place on a country's page</h2>
<p>Something goes on a country's page because it is wrong in that country, and never to fill a gap next to its neighbours. Until January 2027 the map did not keep to that. It also listed laws that merely exist, rights that a constitution does not mention and middling scores. I removed those. What is left from worldwide data has to show that the thing happens, or be a law that does harm by itself. The cut was made by rules for each subject and not by reading every country, so it will have taken out a few things that belong here. Reading country by country will bring them back.</p>
<h2>Why something is listed as a failing</h2>
<p>A practice is on this map because it breaks, or falls short of, a standard that governments wrote themselves: the International Covenant on Civil and Political Rights, the Convention against Torture, the Convention on the Rights of the Child, the United Nations rules for prisoners and for judges, and the convention against corruption. The last line of each write-up names the standard and says whether the country has joined the treaty, with the year, from the United Nations Treaty Collection. Rules that governments adopt together at the United Nations but do not sign one by one, such as the Mandela Rules, have no joining year. Some standards are disputed: several governments do not accept that the treaty protects gay people or people who want an abortion. For those practices the line gives the United Nations committee's reading, and the reader can weigh it.</p>
<p>How a country does on a practice is a separate question from whether the practice is wrong. The answer comes from that country's own law, from official figures or from a named survey.</p>
<h2>Write-ups researched one at a time</h2>
<p>Each lists its sources and has a set of check phrases: the figures or wording it depends on. A script opens every source and confirms the phrases are on the page. If one is missing, the map leaves the write-up out. I checked the write-ups added in January 2027 by hand against their sources instead, and looked for news up to the end of 2026 on the cases that were still going on. Fair Trials and Reuters block scripts, so I read their figures by hand. The main sources are Human Rights Watch's World Report 2026; the Council of Europe's Committee for the Prevention of Torture; Amnesty International; the United Nations Committee against Torture; national statistics offices and prison watchdogs; the US Sentencing Commission, Bureau of Justice Statistics and Pew Research Center; The Sentencing Project, the Prison Policy Initiative, the ACLU, the Brennan Center, Worth Rises and the Death Penalty Information Center; the Equal Justice Initiative; B'Tselem and HaMoked; Fair Trials; the Committee to Protect Journalists; and UNODC. %d of them, in %d countries, use a Wikipedia article for a figure that the article itself sources.</p>
<h2>What can happen to you after an arrest</h2>
<p>I wrote these by hand for each country from the rule of law section of Freedom House's Freedom in the World: the 2025 edition, or the 2024 one where the newer prints no text. So these describe 2023 and 2024, and things may have changed since. The United States government has paid for most of Freedom House's work for years. Bear that in mind when you read about that country's rivals and friends.</p>
<h2>What happens inside prisons and police stations</h2>
<p>These write-ups cover food, water and medical care, prisoners with disabilities, visits, sexual violence, strip searches, being cut off after an arrest and being held without a charge. They also include some of those on solitary confinement, deaths, prison work, bail, military courts and trials without the accused. I wrote them by hand from the United States State Department's human rights reports for 2023, in the copies kept by <a href="https://www.ecoi.net/" target="_blank" rel="noopener">ecoi.net</a>, for %d countries. The edition for 2024 left out much of this, so the map uses the older one. Where the 2023 report says nothing on a subject, the map uses the one for 2021, which went through bail, visits, access to a lawyer and the right to be at your own trial country by country. Each write-up gives the year. Most of these laws are still the same, and some will have changed. Much of what the reports say comes from local groups, United Nations experts and the press. The reports often say that something was reported, and not that it was proven. The State Department is part of a government with friends and rivals, and it does not write about the United States. For Syria the report describes the government that fell in December 2024. Where a country has no write-up on one of these subjects, it means that the report did not mention it, and not that all is well. For 17 countries the limits on isolation, the loss of visits and the rules on strip searches come from the country profiles of the charity Prison Insider.</p>
<h2>Write-ups from data</h2>
<p>The first paragraph of each says what the source records about the country. The second explains what a rule or a figure like that does in daily life. It is general, and describes what usually happens, not something a researcher saw in that country.</p>
<p><b>Prison numbers:</b> <a href="https://www.prisonstudies.org/" target="_blank" rel="noopener">World Prison Brief</a>, read in December 2026, with the date the Brief gives for each figure. It lists the parts of the United Kingdom and of Bosnia and Herzegovina separately, and the map adds them together. <b>Deaths in prison, drug cases and conviction rates:</b> United Nations Office on Drugs and Crime, latest year for each country. <b>Death penalty:</b> Amnesty International, <a href="https://www.amnesty.org/en/wp-content/uploads/2026/05/ACT5007782026ENGLISH.pdf" target="_blank" rel="noopener">Death Sentences and Executions 2025</a>. Where the report prints a plus sign, Amnesty believes there were more, and the map says "at least".</p>
<p><b>Court scores:</b> World Justice Project, Rule of Law Index 2025, for %d countries, from surveys of households and legal experts. A bigger score is always better. A write-up appears only where the score is low. <b>Torture, free speech, access to a lawyer, and discipline and dismissal of judges:</b> V-Dem, version 16, which asks several specialists on each country the same questions every year. These are informed opinions and not counts.</p>
<p><b>What constitutions say:</b> the Comparative Constitutions Project, which codes each constitution by hand up to 2023, checked against the text on <a href="https://www.constituteproject.org/" target="_blank" rel="noopener">Constitute</a>. A right is called missing only if both lack it. For %d countries the constitution has been replaced, rewritten or brought back into use since, so I read the text now in force by hand, and each write-up links to it. In Niger, Syria and Sudan that is the charter or declaration in use instead of a constitution. Afghanistan has none in use, and the map describes the criminal code issued in January 2026, from a copy published by the rights group Rawadari. Guinea-Bissau voted on a new constitution in August 2026 and Somalia changed its own in 2026; the map makes no claim about rights under either until I have read the final texts. The map leaves out countries with no single constitution. A right the constitution leaves out may still be in an ordinary law. I read the hour limits on police detention one by one.</p>
<p><b>Beatings ordered by a court:</b> End Corporal Punishment, country reports. They are written about children, so the map claims only that for countries where the law forbids it. <b>Laws against insulting religion:</b> the End Blasphemy Laws campaign. <b>Detention of migrants:</b> the Global Detention Project. <b>Same-sex relations, abortion, cannabis, life sentences and the age at which a child can be prosecuted:</b> Wikipedia's tables of laws by country, which cite a source for each entry. I did not check them one by one against those sources.</p>
<p><b>Losing the vote:</b> constitutions, and the ACE Electoral Knowledge Network, which checked its entries in different years, so each write-up gives the year. <b>Jail for an unpaid fine:</b> a 2023 comparison of national laws in the American Journal of International Law. <b>Plea deals:</b> Maximo Langer's comparison of 60 countries, published in 2021. <b>People taken away and not seen again:</b> the 2025 report of the United Nations Working Group on Enforced or Involuntary Disappearances, which counts only the cases sent to it. <b>Punishment cells:</b> Sharon Shalev's 2024 comparison of prison rules.</p>
<p><b>Being poor or homeless as a crime:</b> the Southern Africa Litigation Centre's table of African laws from January 2018. The map leaves out countries that I know have a new penal code since then, and others may have changed. For the rest of the world the map has only the countries on Wikipedia's pages on begging and vagrancy. <b>Trials without the accused:</b> for Europe, what each government told the Council of Europe in 2013, and the State Department for other countries. <b>People held after their sentence:</b> the Council of Europe's prison statistics for 31 January 2025. The map lists only countries that report such prisoners, because some that report none have them under another name. <b>People waiting to be executed:</b> Amnesty International.</p>
<p><b>Killings by the state, and laws nobody can rely on:</b> the specialists V-Dem asks, for 2025. The map counts only the three worst of the five answers.</p>
<p><b>A suicide attempt as a crime:</b> a 2024 study by United for Global Mental Health names 25 countries, and I added later changes. Other counts call the law unclear in more countries than that, so a country that is not on the list may still have a local or religious rule.</p>
<p><b>Selling sex, and rape in marriage:</b> country tables on Wikipedia. Where a page contradicts itself, I left the country without an answer.</p>
<p><b>Strikes and unions:</b> the Global Rights Index 2026 of the International Trade Union Confederation, which speaks for unions. The map counts the four worst of its six ratings. <b>Campaign groups:</b> the specialists V-Dem asks, for 2025. <b>Military service:</b> Wikipedia's table by country, with reports from the United Nations, the European Bureau for Conscientious Objection and others where they say what happens to people who refuse. <b>HIV:</b> countries where the HIV Justice Network had found at least one prosecution by the end of 2021. It counts 82 countries with a law about HIV and does not name them all, so many countries have no answer. <b>Laws on dress and gender:</b> lists by the Human Dignity Trust and Human Rights Watch. <b>Unpaid fines:</b> the law of each country, mostly as the University of Nottingham quotes it. The map lists a country only where a report says that people do go to jail for it.</p>
<p><b>Prison for debt:</b> what the constitution says, two regional treaties, and reports for single countries. I found no list for the whole world.</p>
<p><b>Psychiatric hospitals:</b> a 2025 study of European laws, and two papers from 2019 for other countries and for yearly numbers. <b>Laboratories:</b> official inquiries in five countries. Other countries have had problems too, and nobody keeps a worldwide list. <b>Paying for your own cell:</b> a 2014 thesis from Prague that compares a few European countries.</p>
<h2>Addresses</h2>
<p>Prison offices are pinned at the address the World Prison Brief gives, placed with OpenStreetMap. %d of %d are at a building or on the right street. Where the office publishes only a post box, the marker is on the ministry it comes under or on the main prison, and its card says so.</p>
<h2>Basemaps</h2>
<p>The same five basemaps as the other maps in this series.</p>
""" % (len(LIVE), len(WRITE), nhandE + NOWN, len(set(HAND) | set(OWN.OWN)), NAR, NGEN, NWIKI, NWIKIC, len(WT.US_ID), NWJP, len(WT.CR.T), sum(1 for c in CULP if not c['ad'].startswith('city-level')), len(CULP))
COMPLETE = """<h1>Why some lists are short</h1>
<p>A country's page lists what is wrong there. It does not run through the same questions for every country. So a long list next to a short one tells you little, because the long one may only mean that more has been written about that country.</p>
<p>In January 2027 I took out %s entries that were only there because a worldwide table had a row for that country. A law that nobody seems to use is not a harm by itself. Nor is a right that a constitution does not mention, or a middling score in a survey. Useful numbers from those entries are still on the colour maps and in the figures of each country.</p>
<p>Two kinds of entry are left. Some come from reports on the country itself, read one country at a time. So far that covers %d countries: %s. The others come from worldwide data, and they stay only where the source shows that the thing happens there, or where the law itself does the harm, such as a death penalty or prison for an abortion.</p>
<p>Everywhere else the reading still has to be done. So if something serious is missing from a country's page, do not take it to mean that the country is fine. If there is something it does better than most, the end of the page says so.</p>""" % (
    num(round(sum(NWEAK.values()), -1)), len(set(HAND) | set(OWN.OWN)), ', '.join(sorted(CNAME.get(i, i) for i in set(HAND) | set(OWN.OWN))))

from guide import GUIDE

# ---------------------------------------------------------------- glossary: keep the terms the texts use
from glossary import MORE
GLOSS = dict(C.GLOSS); GLAUTO = list(C.GLAUTO); GLALIAS = dict(C.GLALIAS)
_all = ' '.join([t for w in WRITE.values() for t in w['i'] + [w.get('ok', '')] + [q for x in w['s'] for q in x['p']]] + [C.WORLD['p'][k] for k in range(len(C.WORLD['p']))] + C.INTL['p']).lower()
for k, (forms, d) in MORE.items():
    u = [f for f in ([] if k == 'charge' else [k]) + forms if re.search(r'\b' + re.escape(f.lower()) + r'\b', _all)]
    if not u: continue
    GLOSS[k] = d; GLAUTO += u; GLALIAS.update({f.lower(): k.lower() for f in u if f != k})
print('glossary terms', len(GLOSS), 'forms', len(GLAUTO))

# ---------------------------------------------------------------- emit
_cnt = {}
for w in WRITE.values():
    for x in w['s']:
        for t in x['p']: _cnt[t] = _cnt.get(t, 0) + 1
PARAS = sorted(t for t, n in _cnt.items() if n > 1 and len(t) > 60); _ix = {t: n for n, t in enumerate(PARAS)}
for w in WRITE.values():
    for x in w['s']: x['p'] = [_ix.get(t, t) for t in x['p']]
J = lambda o: json.dumps(o, ensure_ascii=False, separators=(',', ':'))
STATS = dict(NJ=NJ, NRATE=NRATE, NPRE=NPRE, NOCC=NOCC, NOVER=NOVER, MEDRATE=MEDRATE, MEDPRE=MEDPRE, NWJP=NWJP, nhand=nhandE + NOWN, ngen=NGEN, nhandc=len(set(HAND) | set(OWN.OWN)))
data = '\n'.join([
 'var CNAME=' + J({i: CNAME[i] for i in sorted(CNAME)}) + ';',
 'var PNAME=' + J({i: pname(i) for i in sorted(CNAME) if pname(i) != CNAME[i]}) + ';',
 'var IND=' + J(IND) + ';',
 'var TREND=' + J(TREND) + ';',
 'var PT=' + J(PARAS) + ';',
 'var WRITE=' + J(WRITE) + ';',
 'var GWRITE=' + J(GW) + ';',
 'var CULP=' + J(CULP) + ';',
 'var RINGS=' + J(RINGS) + ';',
 'var MECHS=' + J([dict(id=m[0], n=m[1]) for m in LIVE]) + ';',
 'var MCOUNT=' + J(MCOUNT) + ';',
 'var GLOSS=' + J(GLOSS) + ';',
 'var GLAUTORAW=' + J(GLAUTO) + ';',
 'var GLALIASRAW=' + J(GLALIAS) + ';',
 'var ABOUT=' + J(ABOUT) + ';',
 'var METHOD=' + J(METHOD) + ';',
 'var COMPLETE=' + J({'h': COMPLETE}) + ';',
 'var GUIDE=' + J(GUIDE) + ';',
 'var STD=' + J({k: [v[1], v[2], v[3] or BKK[1], v[0]] for k, v in ST.STD.items()}) + ';',
 'var TR=' + J({k: {i: y for i, y in v.items()} for k, v in TR.items() if k in ('iccpr', 'cat', 'crc', 'uncac')}) + ';',
 'var UN193=' + J(sorted(TX['UN193'])) + ';',
 'var STATS=' + J(STATS) + ';',
])
head = open(os.path.join(HERE, 'shell_head.html'), encoding='utf-8').read()
app = open(os.path.join(HERE, 'app.js'), encoding='utf-8').read()
html = head + '\n\n<script>\n' + data + '\n' + app + '\n</script>\n\n</body>\n</html>\n'
out = os.path.join(HERE, '..', 'courts_corrections.html')
open(out, 'w', encoding='utf-8').write(html)
print('wrote', os.path.normpath(out), len(html), 'bytes')
print('countries', len(WRITE), '| hand entries', nhandE, 'in', len(HAND), 'countries | from data', NGEN, '| culprits', len(CULP), '| rings', len(RINGS))
print('left out as weak', sum(NWEAK.values()), NWEAK)
print('world total', WORLD_TOTAL, '| executions typed', EXTOT, '| over capacity', NOVER, 'of', NOCC, '| pre>=50%', NPRE50, 'of', NPRE)
