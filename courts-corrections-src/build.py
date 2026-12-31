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
AMNTXT = re.sub(r'\s+', ' ', fetch(C.SRC['amn'][1]))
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
DPTXT = {'A': 'The death penalty has been abolished for all crimes.',
         'O': 'The death penalty remains in law only for exceptional crimes, such as those under military law.',
         'P': 'The death penalty is still in the law, but no one has been executed for at least ten years.',
         'R': 'The death penalty is in use.'}

def overview(i):
    d = IND[i]; w = d.get('wpb'); nm = pname(i); P = []
    if w and 'total' in w:
        s = '%s holds %s%s people in prison%s' % (Cap(nm), circa(w['total']), num(w['total']['v']), dated(w['total']))
        if 'rate' in w:
            r = w['rate']['v']; rk = rate_rank(r)
            s += ', or %s for every 100,000 residents. That is the %s among the %d prison systems the World Prison Brief lists; the middle one holds %s per 100,000.' % (
                num(r), 'highest rate' if rk == 1 else ordinal(rk) + ' highest rate', NRATE, num(MEDRATE))
            t = TREND.get(i, {}).get('rate')
            if t and t.get('y00'):
                ch = 100.0 * (r - t['y00']) / t['y00']
                if abs(ch) < 3: s += ' In 2000 the rate was about the same, at %s.' % num(t['y00'])
                else: s += ' In 2000 the rate was %s, so it has %s by %s per cent.' % (num(t['y00']), 'risen' if ch > 0 else 'fallen', num(abs(ch)))
        else: s += '.'
        if w.get('combined'): s += ' The Brief lists its jurisdictions separately; the figures here add them together.'
        P.append(s)
    s = []
    if w and 'pre' in w: s.append('Of the people held, %s%s have not been tried or finally sentenced%s.' % (circa(w['pre']), pc(w['pre']['v']), dated(w['pre'])))
    if w and 'occ' in w:
        s.append('The prisons are at %s%s of their official capacity%s%s' % (circa(w['occ']), pc(w['occ']['v']), dated(w['occ']),
                 ', which means more prisoners than places.' if w['occ']['v'] > 100 else '.'))
    if 'dp' in d:
        x = DPTXT[d['dp']]
        if d['dp'] == 'R':
            bits = [b for b in (cnt(d.get('ex'), 'execution'), cnt(d.get('ds'), 'death sentence')) if b]
            x = 'The death penalty is in use' + (': Amnesty International recorded %s there in 2025.' % ' and '.join(bits) if bits else '; Amnesty International recorded no execution or death sentence there in 2025.')
        elif d.get('ds'):
            x = x[:-1] + '; courts still passed %s in 2025.' % cnt(d['ds'], 'death sentence')
        s.append(x)
    if 'wjp' in d:
        s.append("The World Justice Project's 2025 index scores the criminal justice system %.2f out of 1, which places it %s of %d countries." % (d['wjp']['8'], ordinal(d['wjp']['r8']), NWJP))
    if s: P.append(' '.join(s))
    return P

MECH = {m[0]: m for m in C.MECHS}
def gen_sections(i):
    """Entries written from a published per-country figure."""
    d = IND[i]; w = d.get('wpb') or {}; nm = pname(i); out = {}
    if 'pre' in w:
        f = w['pre']
        s = 'In %s, %s%s of prisoners are awaiting trial or a final sentence%s' % (nm, circa(f), pc(f['v']), dated(f))
        if f.get('n'): s += ': %s people' % num(f['n'])
        s += '. Across the %d prison systems with a published figure, the middle value is %s per cent.' % (NPRE, num(MEDPRE, 1))
        t = TREND.get(i, {}).get('pre')
        if t and t.get('y00') is not None: s += ' In 2000 the share was %s.' % pc(t['y00'])
        out['pretrial'] = (s, [WPBL(i)])
    if 'occ' in w and w['occ']['v'] > 100:
        f = w['occ']
        s = 'The prison system of %s holds %s%s of the number it was built for%s' % (nm, circa(f), pc(f['v']), dated(f))
        if 'cap' in w and 'total' in w and not w.get('combined'):
            if abs(100.0 * w['total']['v'] / w['cap']['v'] - f['v']) <= 2:
                s += ': an official capacity of %s and a population of %s' % (num(w['cap']['v']), num(w['total']['v']))
            else:   # the Brief's occupancy figure covers part of the system, or another date
                s += ', against an official capacity of %s' % num(w['cap']['v'])
        s += '. %d of the %d prison systems with a published figure are over 100 per cent.' % (NOVER, NOCC)
        out['overcrowd'] = (s, [WPBL(i)])
    if d.get('dp') in ('O', 'P', 'R'):
        if d['dp'] == 'O': s = '%s has abolished the death penalty for ordinary crimes but keeps it for exceptional ones, such as crimes under military law.' % Cap(nm)
        elif d['dp'] == 'P': s = '%s keeps the death penalty in law for ordinary crimes such as murder. Amnesty International classes it as abolitionist in practice, because it has executed no one for at least ten years.' % Cap(nm)
        else: s = '%s retains the death penalty for ordinary crimes.' % Cap(nm)
        bits = [b for b in (cnt(d.get('ex'), 'execution'), cnt(d.get('ds'), 'death sentence')) if b]
        if bits: s += ' In 2025 Amnesty International recorded %s there.' % ' and '.join(bits)
        elif d['dp'] == 'R': s += ' Amnesty International recorded no execution or death sentence there in 2025.'
        s += ' Status as of 31 December 2025.'
        out['death'] = (s, [AMNL])
    if 'wjp' in d:
        x = d['wjp']
        if '8.5' in x:
            s = "The World Justice Project's 2025 index scores %s %.2f out of 1 on whether its criminal justice system is free of corruption, where 1 is clean. That ranks %s of %d countries." % (nm, x['8.5'], ordinal(x['r85']), NWJP)
            if '7.3' in x: s += ' For the civil courts the score is %.2f.' % x['7.3']
            out['jud_bribe'] = (s, [WJPL])
        if '8.6' in x:
            s = "On whether the criminal courts are free of improper government influence, the World Justice Project's 2025 index scores %s %.2f out of 1, %s of %d countries." % (nm, x['8.6'], ordinal(x['r86']), NWJP)
            out['jud_capture'] = (s, [WJPL])
    return out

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
FAMORDER = [f[0] for f in C.FAMS]
MORDER = [m[0] for m in C.MECHS]

CULP = []
def culp_for(i, mid):
    return [[c['id'], c['up']] for c in CULP if c['iso'] == i and c.get('mech') and mid in c['mech']]

# hand culprits: geocode once, cache
HG = D('geo_hand.json')
hgeo = json.load(open(HG)) if os.path.exists(HG) else {}
def nominatim(q):
    u = 'https://nominatim.openstreetmap.org/search?format=json&limit=1&q=' + urllib.parse.quote(q)
    r = subprocess.run(['curl', '-s', '-m', '25', '-A', 'WelcomeToYourGalaxy-maps/1.0 (github.com/WelcomeToYourGalaxy/maps)', u], capture_output=True, text=True).stdout
    time.sleep(1.1)
    j = json.loads(r)
    return [float(j[0]['lat']), float(j[0]['lon'])] if j else None
for c in C.CULP_HAND:
    if not ok('culp/' + c['id']): print('dropped culprit', c['id']); continue
    if c['id'] not in hgeo:
        hgeo[c['id']] = nominatim(c['q']); json.dump(hgeo, open(HG, 'w'))
    ll = hgeo[c['id']]
    assert ll, c['id']
    CULP.append(dict(id=c['id'], n=c['n'], k=c['k'], iso=c['iso'], lat=round(ll[0], 5), lon=round(ll[1], 5), ad=c['ad'], pl=c['pl'], m=c['m'], role=c['role'],
                     up=c['up'], txt=c['txt'], src=srcs(c['src']), mech=['private_prisons']))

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
        CULP.append(dict(id='adm_' + d['slug'], n=adm, k='gov', iso=i, lat=round(g['lat'], 5), lon=round(g['lon'], 5), ad=ad, pl=place, m=[adm], role='enables',
                         up=['Runs the prison system'], txt=txt, src=[['World Prison Brief: ' + o['name'], d['url']]]))

WRITE = {}
NSEC = NHAND = NGEN = 0
MCOUNT = {}
for i in sorted(IND):
    gen = gen_sections(i) if True else {}
    hand = HAND.get(i, {})
    P = overview(i)
    src = []
    if i in C.OVER and ok('over/' + i):
        P.append(C.OVER[i]['t']); src += srcs(C.OVER[i]['src'])
    secs = []
    for mid in MORDER:
        if mid not in gen and mid not in hand: continue
        m = MECH[mid]; ps = []; ss = []
        if mid in gen: ps.append(gen[mid][0]); ss += gen[mid][1]
        for x in hand.get(mid, []):
            ps.append(x['t']); ss += srcs(x['src'])
        seen = set(); ss = [s for s in ss if not (s[1] in seen or seen.add(s[1]))]
        secs.append(dict(h=m[2], m=mid, f=m[1], d=m[3], p=ps, how=m[4], g=0 if mid in hand else 1, cul=culp_for(i, mid), src=ss))
        NSEC += 1; NHAND += 1 if mid in hand else 0; NGEN += 0 if mid in hand else 1
    if not P and not secs: continue
    secs.sort(key=lambda s: (s['g'], MORDER.index(s['m'])))
    if 'wpb' in IND[i]: src.insert(0, WPBL(i))
    if 'dp' in IND[i]: src.append(AMNL)
    if 'wjp' in IND[i]: src.append(WJPL)
    WRITE[i] = dict(t='Courts and prisons in ' + pname(i), i=P, s=secs, c=[], src=src)
    MCOUNT[i] = len(secs)

# ---------------------------------------------------------------- rings: executions and death sentences, 2025
cent = json.load(open(D('centroids.json')))
CENTFIX = {'USA': [-98.5, 39.5], 'RUS': [60, 58], 'CAN': [-100, 57], 'CHN': [104, 35], 'IDN': [113.9, -0.8], 'MYS': [102.2, 4.2], 'JPN': [138.3, 36.2],
           'VNM': [107.8, 14.3], 'SOM': [45.8, 4.5], 'TWN': [121, 23.7], 'SGP': [103.82, 1.35], 'BHR': [50.55, 26.03], 'MDV': [73.5, 4.2], 'COM': [43.35, -11.7],
           'TTO': [-61.25, 10.45]}
cent.update(CENTFIX)
RINGS = []
def ring(kind, rows, noun, off):
    for i, x in rows.items():
        if i not in cent: print('  no centroid for ring', i); continue
        n = x['n']
        RINGS.append(dict(id='%s_%s' % (kind, i), k=kind, iso=i, n=n, p=x['p'], t=x['t'], lon=round(cent[i][0] + off, 3), lat=cent[i][1],
                          lab=Cap(cnt(x, noun))))
ring('X', EX, 'execution', 0); ring('S', DS, 'death sentence', 0)

# ---------------------------------------------------------------- world and international write-ups
EXTOT = sum(x['n'] for x in EX.values() if x['n'])
assert EXTOT + 8 == 2707, EXTOT   # Amnesty counts each '+'-only country as two
top_rate = sorted([(IND[i]['wpb']['rate']['v'], i) for i in IND if 'wpb' in IND[i] and 'rate' in IND[i]['wpb']], reverse=True)[:5]
top_pre = sorted([(IND[i]['wpb']['pre']['v'], i) for i in IND if 'wpb' in IND[i] and 'pre' in IND[i]['wpb']], reverse=True)[:5]
top_occ = sorted([(IND[i]['wpb']['occ']['v'], i) for i in IND if 'wpb' in IND[i] and 'occ' in IND[i]['wpb']], reverse=True)[:5]
lst = lambda rows, f: ', '.join('%s (%s)' % (pname(i), f(v)) for v, i in rows)
NPRE50 = sum(1 for v in PRES if v >= 50)
wj8 = sorted([(o['8'], i) for i, o in WJ.items()])
GW = {}
GW['world'] = dict(
 t='Courts and Prisons Worldwide: What Most Countries Share',
 i=['The %d prison systems listed by the World Prison Brief hold %s people between them, on the latest figure published for each. The United Nations Office on Drugs and Crime put the world total at an estimated 11.5 million in 2022, or 144 of every 100,000 people alive. A prison population rate counts prisoners per 100,000 residents, so that a small country can be compared with a large one. The five highest are %s.' % (NJ, num(WORLD_TOTAL), lst(top_rate, lambda v: num(v))),
    'This map does not ask whether a country has courts and prisons, because every country does. It asks what the rules are: who can be locked up before any verdict, how a conviction is obtained, who the judges answer to, what a sentence costs the person serving it, and who is paid when the cells are full. Click a country for its figures and for the rules recorded there. The sections below are the patterns that recur.'],
 s=[
  dict(h='A third of the world\'s prisoners have not been convicted', p=[
   'Around 3.5 million of the people in prison worldwide in 2022 were in pre-trial detention, up from 3.1 million in 2012, and their share of all prisoners has stayed at about 30 per cent for a decade, UNODC reports. Africa and Oceania have the highest share, 36 per cent each.',
   'In %d of the %d prison systems with a published figure, people awaiting trial or sentence are at least half of everyone held. The highest shares are in %s.' % (NPRE50, NPRE, lst(top_pre, lambda v: num(v, 1) + '%'))],
   how='In much of the world the usual prisoner is a person no court has found guilty. They wait in a cell for months or years, and many would have been released sooner if they had simply been convicted.', src=[C.SRC['unodc'], C.SRC['wpb']]),
  dict(h='The trial is disappearing', p=[
   'Fair Trials and the law firm Freshfields studied 90 countries and found that 66 had a formal system for encouraging suspects to admit guilt and give up a full trial. In 1990 only 19 did. Once such a system exists it takes over: in Georgia the share of cases settled by plea bargain went from 12.7 per cent in 2005 to 87.8 per cent in 2012. In the United States federal courts, 89.5 per cent of defendants pleaded guilty in fiscal year 2022 and 0.4 per cent were acquitted at trial.'],
   how='In most countries a criminal conviction is now the result of a negotiation in which one side can threaten years in prison. The public trial, where evidence is tested, has become the exception.', src=[C.SRC['ft'], C.SRC['pew23']]),
  dict(h='Sentences fixed before the judge sees the case', p=[
   'Some 137 countries, 81 per cent, have a mandatory minimum sentence requirement, a 2015 review by the Center for Prison Reform found; 31 of them allow the minimum to be lowered. In the United States federal courts, 24.3 per cent of all cases sentenced in fiscal year 2024 carried one.'],
   how='In most countries there are offences where the judge has no choice about the least a person will serve. Whoever chooses the charge chooses the sentence.', src=[C.SRC['cpr'], C.SRC['ussc']]),
  dict(h='More prisoners than places', p=[
   '%d of the %d prison systems with a published occupancy figure hold more people than their own governments say they were built for. The most crowded are %s.' % (NOVER, NOCC, lst(top_occ, lambda v: num(v, 1) + '%'))],
   how='In most of the world a prison sentence means sharing a cell built for fewer people, with what follows for sleep, food, disease and violence.', src=[C.SRC['wpb']]),
  dict(h='Killing by court order is concentrated in a few states', p=[
   'Amnesty International recorded at least %s executions in 2025 in 17 countries, the highest total it has recorded since 1981. Iran carried out at least 2,159 of them and Saudi Arabia at least 356. The total leaves out China, where the figure is a state secret and Amnesty believes executions run into the thousands, and Viet Nam and North Korea. By the end of 2025, 113 countries had abolished the death penalty for all crimes and 145 had abolished it in law or in practice; 54 retained it.' % num(EXTOT + 8),
   'Thirty-four countries keep the death penalty for drug offences, Harm Reduction International counts.'],
   how='Most of the world has stopped executing people. A small number of governments account for nearly all of it, and several of them will not say how many they kill.', src=[C.SRC['amn'], C.SRC['amnff'], C.SRC['hri']]),
  dict(h='Where the courts themselves are distrusted', p=[
   "The World Justice Project surveys households and legal experts in %d countries and scores each criminal justice system from 0 to 1 on seven tests, among them whether it is free of corruption, free of improper government influence, and whether it respects due process. The lowest overall scores in its 2025 index are %s. Choose a World Justice Project measure under Shading to see every country." % (NWJP, lst(wj8[:5], lambda v: '%.2f' % v))],
   how='In many countries the people who use the courts say that the result of a case depends on money or on what the government wants.', src=[C.SRC['wjp']]),
 ], c=[], src=[C.SRC['wpb'], C.SRC['unodc'], C.SRC['amn'], C.SRC['wjp'], C.SRC['ft']])
GW['intl'] = dict(
 t='The International Level: What Crosses Borders',
 i=['Criminal law is national, and no international body runs a prison. What crosses borders is models and companies: a way of obtaining convictions without trials, a business of running prisons under contract, and drug laws that carry the death penalty. The treaties that set limits, such as the UN standard that no one be held in solitary confinement for more than 15 days, bind only the states that choose to follow them.'],
 s=[
  dict(h='Plea bargaining, exported', m='plea', p=[
   'Formal trial waiver systems existed in 19 of the 90 countries Fair Trials studied in 1990 and in 66 by 2017. Russia\'s use of plea deals rose from 37 per cent of cases in 2008 to 64 per cent in 2014.'],
   how='A practice built in one country\'s courts has been copied into most of the world\'s in a single generation, usually sold as a way to clear backlogs cheaply.', src=[C.SRC['ft']]),
  dict(h='Prison companies that operate across borders', m='private_prisons', p=[
   'At least 11 countries, in North America, South America, Europe, Africa and Oceania, have privatised some of their prisons, The Sentencing Project found in 2013. Outside the United States the market is dominated by three firms: The GEO Group, of Florida, and two British companies, G4S and Serco. Australia held 19 per cent of its prisoners privately, Scotland 17 per cent and England and Wales about 14 per cent. Immigration detention is privatised further still: 73 per cent of detainees in the United Kingdom were held by private firms, and Australia\'s system is wholly private.'],
   how='The same few companies sell imprisonment to governments on several continents, and are paid by the number of people held.',
   cul=[['us_geo', ['Private prisons']], ['gb_serco', ['Private prisons']], ['fr_sodexo', ['Private prisons']]], src=[C.SRC['igt']]),
  dict(h='The death penalty for drugs', m='death', p=[
   'Thirty-four countries retain the death penalty for drug offences. Amnesty International recorded 1,257 executions for drug offences in 2025, close to half of all the executions it recorded, in five countries: China, Iran, Kuwait, Saudi Arabia and Singapore.'],
   how='Nearly half of the people known to have been executed in 2025 were killed over drugs.', src=[C.SRC['hri'], C.SRC['amnff']]),
 ], c=[], src=[C.SRC['ft'], C.SRC['igt'], C.SRC['hri'], C.SRC['amnff']])
for w in GW.values():
    for s in w['s']: s.setdefault('cul', []); s.setdefault('m', None)

# ---------------------------------------------------------------- about, method, completeness
nfull = sum(1 for i in WRITE if any(not s['g'] for s in WRITE[i]['s']))
nhandE = sum(len(v) for h in HAND.values() for v in h.values())
WIKIKEYS = {k for k in C.SRC if k.endswith('wiki')}
WIKIE = [x for x in C.E if ok('%s/%s' % (x['m'], x['iso'])) and WIKIKEYS & set(x['src'])]
NWIKI, NWIKIC = len(WIKIE), len({x['iso'] for x in WIKIE})

ABOUT = """
<h1>About this map</h1>
<p>This map goes with the Courts and Corrections section of the Suppression page on Welcome to Your Galaxy. That section describes how courts and prisons in the United States came to be organised around keeping caseloads and prison populations high. This map takes the practices it names (mandatory minimum sentences, plea bargaining, money bail, elected judges, private prisons with occupancy guarantees, prison labour, pay-to-stay fees and the rest) and shows where each is recorded around the world, with the figures.</p>
<h2>Reading a country</h2>
<p>Click a country. The panel opens with its <b>measured outcomes</b>: how many people are in prison, how that has changed since 2000, how many have not been tried, how full the prisons are, whether the state executes people, and how the World Justice Project scores its courts. Below that is a short <b>overview</b>, then the <b>rules and practices</b> recorded there, each closed by default. Open one for the definition, the record for that country, what it means for a person caught in it, and the sources.</p>
<p>Entries marked <b>from data</b> are written directly from a published figure for that country. The others were researched one at a time.</p>
<h2>Points and rings</h2>
<p>Each <b>point</b> is a body that runs or profits from imprisonment: the prison administration of every country, pinned at the address the World Prison Brief publishes for it, and the companies named in the write-ups. Each <b>ring</b> is a country where Amnesty International recorded executions or death sentences in 2025, sized by the number.</p>
<h2>What it is for</h2>
<p>To let a reader see that these are rules somebody wrote and somebody administers, and to give the name and address of who that is.</p>
<p>I made this map with Claude AI. Take it as you will.</p>
"""
METHOD = """
<h1>Method and sources</h1>
<p>Built 30 December 2026. The map holds %d rules and practices in %d families; %d country and territory panels; %d hand-researched entries in %d countries; %d entries written from published data; %d mapped bodies; and %d rings.</p>
<h2>The no-fabrication rule</h2>
<p>Every hand-researched entry carries its sources and a set of check strings: the specific figures or phrases the entry relies on. A script fetches each source and confirms those strings are on the page. An entry that fails is left out of the map. A few sources refuse automated fetching: Amnesty International, Fair Trials and Reuters. Their figures were read off the published reports by hand, and Amnesty's annex tables are transcribed into this map's data files so they can be checked line by line.</p>
<h2>Prison figures</h2>
<p><a href="https://www.prisonstudies.org/" target="_blank" rel="noopener">World Prison Brief</a>, Institute for Crime and Justice Policy Research, Birkbeck, University of London: one page per prison system, read in December 2026. Prison population total, rate per 100,000, pre-trial share, female, juvenile and foreign shares, number of establishments, official capacity and occupancy, each with the date the Brief gives; the 2000 and 2010 figures from its trend tables; and the ministry, prison administration, address and head of administration it lists. The Brief lists England and Wales, Scotland and Northern Ireland separately, and the two entities of Bosnia and Herzegovina; the map adds them together for the country figure and shows each below it. Dates differ by country, and some national figures leave out police cells or particular kinds of detention; the Brief's own page for each country says which.</p>
<h2>Death penalty</h2>
<p>Amnesty International, <a href="https://www.amnesty.org/en/wp-content/uploads/2026/05/ACT5007782026ENGLISH.pdf" target="_blank" rel="noopener">Death Sentences and Executions 2025</a>: the status of each country at 31 December 2025 (Annex II) and the executions and death sentences recorded in 2025 (Annex I). A plus sign in the report means Amnesty confirmed that number and believes there were more; the map says "at least".</p>
<h2>Court scores</h2>
<p>World Justice Project, Rule of Law Index 2025, factors 7 (civil justice) and 8 (criminal justice) with their sub-factors, for %d countries, taken from the World Bank's Data360 service. Scores run from 0 to 1 and come from household and expert surveys. They measure how the system is experienced, which is different from what the law says.</p>
<h2>Hand-researched entries</h2>
<p>Each lists its own sources. The main ones are Human Rights Watch's World Report 2026 country chapters; the US Sentencing Commission, Bureau of Justice Statistics and Pew Research Center; The Sentencing Project, the Prison Policy Initiative, the ACLU, the Brennan Center, In the Public Interest, Worth Rises and the Death Penalty Information Center; the Inter-American Court of Human Rights; the German Bundestag; B'Tselem and HaMoked; Fair Trials; Harm Reduction International; and UNODC. %d entries, in %d countries, cite a Wikipedia article for a figure that the article itself sources; they say so.</p>
<h2>Addresses</h2>
<p>Prison administrations are pinned at the address the World Prison Brief gives, placed with OpenStreetMap's geocoder. Where the address could not be placed on a street, or the Brief gives none, the point sits in the city or capital and its card says so. Company addresses are from US Securities and Exchange Commission filings where the company files there.</p>
<h2>Basemaps</h2>
<p>The same five basemaps as the other maps in this series.</p>
""" % (len(C.MECHS), len(C.FAMS), len(WRITE), nhandE, len(HAND), NGEN, len(CULP), len(RINGS), NWJP, NWIKI, NWIKIC)
COMPLETE = """<h1>How complete is this map?</h1>
<p>Every country with published prison figures has a panel, so counting countries would say little. What matters is depth.</p>
<table class='kv cmp'><tr><th>Question</th><td>Depth</td><td>Measured against</td></tr>
<tr><th>Measured outcomes</th><td>%d</td><td>Prison systems with World Prison Brief figures, out of %d the Brief lists. Death penalty status for 199 countries; court scores for %d.</td></tr>
<tr><th>Rules written from data</th><td>%d</td><td>Country entries generated from a published figure: pre-trial share, overcrowding, death penalty, and the two World Justice Project corruption and influence scores.</td></tr>
<tr><th>Rules researched by hand</th><td>%d</td><td>Entries in %d countries. The United States has the most (%d), because the section this map goes with is about it. Most countries have none yet, and for them the panel shows figures only.</td></tr>
<tr><th>Who runs it</th><td>%d</td><td>Prison administrations with a published name, of which %d are pinned at a street address and the rest in the right city. %d companies.</td></tr></table>
<p>An empty list of rules for a country means nothing has been written up yet. It does not mean nothing operates there. Not yet covered at all: court fees and legal aid, forensic evidence, parole and probation, police powers (which have their own map), and sentencing for particular offences country by country.</p>""" % (
    sum(1 for i in IND if 'wpb' in IND[i]), NJ, NWJP, NGEN, nhandE, len(HAND), sum(len(v) for v in HAND.get('USA', {}).values()),
    sum(1 for c in CULP if c['k'] == 'gov'), sum(1 for c in CULP if c['k'] == 'gov' and not c['ad'].startswith('city-level')), sum(1 for c in CULP if c['k'] == 'corp'))

# ---------------------------------------------------------------- emit
J = lambda o: json.dumps(o, ensure_ascii=False, separators=(',', ':'))
STATS = dict(NJ=NJ, NRATE=NRATE, NPRE=NPRE, NOCC=NOCC, NOVER=NOVER, MEDRATE=MEDRATE, MEDPRE=MEDPRE, NWJP=NWJP, nhand=nhandE, ngen=NGEN, nhandc=len(HAND))
data = '\n'.join([
 'var CNAME=' + J({i: CNAME[i] for i in sorted(CNAME)}) + ';',
 'var IND=' + J(IND) + ';',
 'var TREND=' + J(TREND) + ';',
 'var WRITE=' + J(WRITE) + ';',
 'var GWRITE=' + J(GW) + ';',
 'var CULP=' + J(CULP) + ';',
 'var RINGS=' + J(RINGS) + ';',
 'var FAMS=' + J(C.FAMS) + ';',
 'var GROUPS=' + J(C.GROUPS) + ';',
 'var MECHS=' + J([dict(id=m[0], f=m[1], n=m[2]) for m in C.MECHS]) + ';',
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
