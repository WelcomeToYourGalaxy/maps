"""Re-place the non-device records of records_v8.json.gz (Watched Ground version 11).

Needs, in GEO_DIR (default ./geo): GeoNames US.txt, PR.txt, VI.txt, GU.txt, AS.txt, MP.txt, cities500.txt,
admin2Codes.txt, countryInfo.txt, and the US Census 2024 Gazetteer place, county-subdivision and county files.
addr_cache.json holds US Census geocoder results for the Ring partner street addresses; districts.json the
city each federal district court sits in (Wikipedia infobox); manual.json four hand-checked placements.
Writes out/records.json; build.py reads ../records.json.gz.
"""
import gzip, json, re, sys, csv, io, collections, pathlib, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from geo_lib import *

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, '..', 'records_v8.json.gz')
D = json.load(gzip.open(SRC)); di = D['dict']; R = D['records']
gz = Gaz()
OUT = pathlib.Path(HERE) / 'out'; OUT.mkdir(exist_ok=True)

def did(s):
    if s not in di: di.append(s)
    return di.index(s)

def clean(s): return re.sub(r'<!\[CDATA\[|\]\]>', '', s or '').strip()

ADDR = json.load(open(os.path.join(HERE, 'addr_cache.json'))) if pathlib.Path(os.path.join(HERE, 'addr_cache.json')).exists() else {}
DISTRICT = json.load(open(os.path.join(HERE, 'districts.json'))) if pathlib.Path(os.path.join(HERE, 'districts.json')).exists() else {}
MANUAL = json.load(open(os.path.join(HERE, 'manual.json'))) if pathlib.Path(os.path.join(HERE, 'manual.json')).exists() else {}

KEY = r'\s+(Police|Fire|Sheriff|Sheriffs|Department|Dept|Public Saf|Department of Public Safety|Emergency|Volunteer|Rescue|Marshal|Office|Division|Bureau|District Attorney|DA|Constable|Ambulance|EMS|Prosecutor|Prosecutors|Animal|Harbor|Park|Parks|Board|Code|Unified|Municipal|PD|SO|Water|Airport|Housing|Transit|Schools?|Independent|Public)\b'

def parse_state(place, country):
    """Return state abbreviation from a place string."""
    p = clean(place)
    m = re.search(r',\s*([A-Z]{2})(\s+\d{5}(-\d{4})?)?\s*$', p)
    if m and m.group(1) in STATES: return m.group(1)
    if p.strip() in STATES: return p.strip()
    low = p.lower().strip()
    for nm, st in sorted(NAME2ST.items(), key=lambda x: -len(x[0])):
        if low == nm or low.endswith(', ' + nm) or low.endswith(' ' + nm): return st
    return None

def agency_part(name):
    n = clean(name).split(':')[0].strip()
    return n

def county_in(text, st):
    m = re.search(r"([A-Za-z.'\- ]+?)\s+(County|Parish|Couny|Cty|Co\.)\b", clean(text))
    if not m: return None
    nm = m.group(1).strip()
    nm = re.sub(r'^(the|of)\s+', '', nm, flags=re.I)
    cf = gz.county_fips(st, nm)
    if not cf:
        # drop leading words one at a time ("Columbia Metropolitan ... Richland County" etc.)
        w = nm.split()
        for i in range(1, len(w)):
            cf = gz.county_fips(st, ' '.join(w[i:]))
            if cf: break
    return cf

def muni_from_agency(name):
    n = agency_part(name)
    n = re.sub(r'^(The\s+)?(City|Town|Village|Township|Borough|Municipality)\s+of\s+', r'', n, flags=re.I)
    m = re.split(KEY, n, maxsplit=1, flags=re.I)
    x = m[0].strip(" ,-")
    if x == n.strip() and not re.search(r'\b(township|city|town|village|borough)\b', n, re.I): return None
    return x or None

log = []
moves = collections.Counter()

def setpos(r, lat, lon, prec, why):
    old = (r[4], r[5])
    r[4], r[5] = round(lat, 5), round(lon, 5); r[6] = did(prec)
    if isinstance(old[0], (int, float)) and isinstance(old[1], (int, float)):
        d = km(old[0], old[1], lat, lon)
    else: d = -1
    moves[(di[r[16]][:30], prec, why)] += 1
    log.append((round(d, 1), di[r[16]][:40], clean(r[1])[:70], clean(r[2])[:60], prec, why))

def us_record(i, r):
    prec = di[r[6]]
    place = clean(r[2]); name = clean(r[1])
    st = parse_state(place, di[r[3]])
    if name + '|' + place in MANUAL:
        m = MANUAL[name + '|' + place]
        setpos(r, m[0], m[1], m[2], 'manual: ' + m[3]); return
    if di[r[6]] == 'national' or (not st and norm(place) in ('united states', 'us', 'usa')):
        if prec == 'national': country_record(i, r)
        return
    if not st: return
    # 1. street address published by the source
    if re.match(r'^\s*\d+[A-Za-z]?\s+\S', place) and place in ADDR:
        a = ADDR[place]; setpos(r, a[0], a[1], 'address', 'census geocoder'); return
    cf = county_in(place, st) or None
    first = place.split(',')[0].strip()
    first = re.sub(r'^\d+.*?\s(?=[A-Z][a-z])', '', first) if re.match(r'^\d', first) else first
    # locality named in the place field (Ring: "street, Town, ST zip")
    parts = [x.strip() for x in place.split(',')]
    loc = None
    if re.match(r'^\s*\d', place) and len(parts) >= 3: loc = parts[-2]
    elif re.match(r'^\s*\d', place) and len(parts) == 2:
        mm = re.match(r'^(.*?)\s+([A-Z]{2})\s+\d{5}', parts[1]); loc = None
    elif len(parts) >= 2 and not re.search(r'\b(County|Parish|Couny)\b', parts[0]) and parts[0] not in STATES and norm(parts[0]) != norm(STATES.get(st, '')):
        loc = parts[0]
    old = (r[4], r[5]) if isinstance(r[4], (int, float)) and isinstance(r[5], (int, float)) else None
    cfa = county_in(agency_part(name), st) if re.search(r'\b(County|Parish)\b', agency_part(name)) else None
    if prec in ('city', 'zip'):
        if not loc: return
        t = gz.town(st, loc, cfa, near=old)
        if not t and cfa:
            s = gz.county_seat(st, cfa)
            if s: setpos(r, s[0], s[1], 'seat', 'county seat %s (%s); named town not in the county' % (s[2], s[3])); return
        if not t: return
        d = km(old[0], old[1], t[0], t[1]) if old else 999
        if d < 2: return
        if prec == 'zip' and d < 25 and t[3] == 'gn':
            # registration address ZIP -> town centre, unless the ZIP is clearly somewhere else
            setpos(r, t[0], t[1], 'city', 'town centre for registration town'); return
        if prec == 'city' and d < 8: return
        if d > 60 and cfa:
            setpos(r, t[0], t[1], 'city', 'town in the agency county (earlier match was a same-name town elsewhere)'); return
        if d > 60:
            log.append(('REVIEW', di[r[16]][:40], name[:70], place[:60], prec, 'match %s %.0f km away' % (t[2], d))); return
        setpos(r, t[0], t[1], 'city', 'gazetteer town (%s)' % t[3]); return
    # county / state / region / blank: try the agency's own jurisdiction first
    if cfa:
        t = gz.town(st, loc, cfa) if loc else None
        if t: setpos(r, t[0], t[1], 'city', 'town in the agency county'); return
        s = gz.county_seat(st, cfa)
        if s: setpos(r, s[0], s[1], 'seat', 'county seat %s (%s)' % (s[2], s[3])); return
    mu = muni_from_agency(name)
    if mu and not re.search(r'\b(County|Parish|State|University|College|Nation|Tribe|Tribal|Band|Department|Commission|Authority|District|Regional|Federal|US|U\.S\.|United States)\b', mu, re.I) and norm(mu) != norm(STATES.get(st, '')):
        t = gz.town(st, mu, cf, near=None)
        if t and (t[4] == 1 or cf):
            setpos(r, t[0], t[1], 'city', 'agency town from its name'); return
    if loc:
        t = gz.town(st, loc, cf, near=None)
        if t and (t[4] == 1 or cf):
            setpos(r, t[0], t[1], 'city', 'town from place field'); return
    for cand in ([loc] if loc else []) + ([mu] if mu else []):
        for part in ([cand] + cand.split('-') if '-' in cand else [cand]):
            t = gz.town(st, part, cf)
            if t and (t[4] == 1 or cf):
                setpos(r, t[0], t[1], 'city', 'town from hyphenated name' if part != cand else 'town'); return
        if not re.search(r'\b(District|Department|Authority|Fire Protection|Valley|Nation|Sector)\b', cand):
            f = gz.fuzzy(st, cand)
            if f: setpos(r, f[0], f[1], 'city', 'spelling-corrected town %s' % f[5]); return
    if re.search(r'\b(University|College)\b', name):
        u = gz.institution(st, re.split(r':', name)[0])
        if u: setpos(r, u[0], u[1], 'city', 'campus (GeoNames)'); return
    cf2 = cf or county_in(name, st)
    if cf2:
        s = gz.county_seat(st, cf2)
        if s: setpos(r, s[0], s[1], 'seat', 'county seat %s (%s)' % (s[2], s[3])); return
    if prec in ('state', '', 'region', 'national') and st in gz.cap:
        if prec == 'region' and not re.search(r'state courts|statewide|^%s$' % re.escape(STATES[st]), place + ' ' + name, re.I) and place.lower().strip() not in (STATES[st].lower(), st.lower()):
            return
        c = gz.cap[st]; setpos(r, c[0], c[1], 'capital', 'state capital %s' % c[2]); return

# ---- countries ----
CAPS = {}
cc_by_name = {}
for line in open(G + 'countryInfo.txt', encoding='utf8'):
    if line.startswith('#'): continue
    p = line.rstrip('\n').split('\t')
    cc_by_name[norm(p[4])] = p[0]; CAPS[p[0]] = p[5]
ALIAS = {'netherlands': 'NL', 'the netherlands': 'NL', 'bosnia': 'BA', 'bosnia and herzegovina': 'BA', 'burma myanmar': 'MM', 'drc': 'CD', 'micronesia federated states of': 'FM', 'uae': 'AE', 'united arab emirates': 'AE', 'congo democratic republic of the': 'CD', 'congo': 'CG', 'south korea': 'KR', 'north korea': 'KP', 'russia': 'RU', 'czech republic': 'CZ', 'czechia': 'CZ', 'iran': 'IR', 'syria': 'SY', 'laos': 'LA', 'vietnam': 'VN', 'bolivia': 'BO', 'venezuela': 'VE', 'tanzania': 'TZ', 'ivory coast': 'CI', 'cote divoire': 'CI', 'macedonia': 'MK', 'north macedonia': 'MK', 'moldova': 'MD', 'taiwan': 'TW', 'palestine': 'PS', 'brunei': 'BN', 'kyrgyzstan': 'KG', 'myanmar': 'MM', 'burma': 'MM', 'eswatini': 'SZ', 'swaziland': 'SZ', 'the gambia': 'GM', 'gambia': 'GM', 'bahamas': 'BS', 'the bahamas': 'BS', 'micronesia': 'FM', 'cape verde': 'CV', 'east timor': 'TL', 'timor leste': 'TL', 'vatican': 'VA', 'hong kong': 'HK', 'macau': 'MO', 'macao': 'MO', 'kosovo': 'XK', 'uk': 'GB', 'great britain': 'GB', 'england and wales': 'GB', 'usa': 'US', 'us': 'US', 'united states of america': 'US', 'republic of the congo': 'CG', 'democratic republic of the congo': 'CD', 'sao tome and principe': 'ST', 'turkiye': 'TR', 'jersey': 'JE', 'guernsey': 'GG', 'isle of man': 'IM', 'scotland': 'GB', 'northern ireland': 'GB', 'wales': 'GB', 'england': 'GB'}
cc_by_name.update(ALIAS)
CAP = {}; BIG = []
for line in open(G + 'cities500.txt', encoding='utf8'):
    p = line.rstrip('\n').split('\t')
    if p[7] == 'PPLC' and p[8] not in CAP: CAP[p[8]] = (float(p[4]), float(p[5]), p[1])
    if int(p[14] or 0) >= 50000: BIG.append((float(p[4]), float(p[5])))
CN = []
for line in open(G + 'cities500.txt', encoding='utf8'):
    p = line.rstrip('\n').split('\t')
    if p[8] == 'CN' and int(p[14] or 0) > 200000:
        for nm in {norm(p[1]), norm(p[2])} | {norm(a) for a in p[3].split(',') if a and a.isascii()}:
            CN.append((float(p[4]), float(p[5]), nm, int(p[14] or 0)))
CAP['US'] = (38.89511, -77.03637, 'Washington'); CAP['GB'] = (51.50853, -0.12574, 'London')
CAP['IL'] = (31.76904, 35.21633, 'Jerusalem'); CAP['PS'] = (31.89964, 35.20422, 'Ramallah')
import numpy as np
from scipy.spatial import cKDTree
def xyz(la, lo):
    la = np.radians(la); lo = np.radians(lo); return np.c_[np.cos(la) * np.cos(lo), np.cos(la) * np.sin(lo), np.sin(la)]
BT = cKDTree(xyz([b[0] for b in BIG], [b[1] for b in BIG]))
def near_big(la, lo):
    d, _ = BT.query(xyz([la], [lo])); return d[0] * 6371

def country_record(i, r):
    prec = di[r[6]]
    if prec not in ('national',): return
    if not isinstance(r[4], (int, float)): return
    nm = norm(di[r[3]]); cc = cc_by_name.get(nm)
    if not cc:
        log.append(('REVIEW', di[r[16]][:40], clean(r[1])[:70], di[r[3]], prec, 'no country code')); return
    if cc not in CAP: log.append(('REVIEW', di[r[16]][:40], clean(r[1])[:70], di[r[3]], prec, 'no capital')); return
    if near_big(r[4], r[5]) < 5: return   # already placed at a named city
    c = CAP[cc]; setpos(r, c[0], c[1], 'capital', 'national capital %s' % c[2])

def region_record(i, r):
    place = clean(r[2])
    m = re.match(r'Federal court district: (.+)$', place)
    if m and m.group(1) in DISTRICT:
        c = DISTRICT[m.group(1)]; setpos(r, c[0], c[1], 'seat', 'district court seat %s' % c[2]); return True
    return False

for i, r in enumerate(R):
    prec = di[r[6]]
    if prec == 'point': continue
    if di[r[16]].startswith('WIRED'): continue
    if di[r[3]] == 'United States':
        if prec == 'region' and region_record(i, r): continue
        us_record(i, r)
    else:
        if di[r[16]].startswith('Comparitech') and di[r[3]] == 'China':
            nm = re.sub(r'\s+(CCTV|Safe|camera).*$', '', clean(r[1]))
            hit = [c for c in CN if c[2] in (norm(nm), norm(nm.replace(' ', ''))) ]
            hit = [c for c in hit if km(c[0], c[1], r[4], r[5]) < 40]
            if hit:
                c = max(hit, key=lambda c: c[3]); setpos(r, c[0], c[1], 'city', 'GeoNames city centre'); continue
        country_record(i, r)
        country_record(i, r)

json.dump(log, open(OUT / 'log.json', 'w'), indent=0)
for k, v in moves.most_common(60): print(v, k)
print('REVIEW', sum(1 for x in log if x[0] == 'REVIEW'))
D['dict'] = di
open(OUT / 'records.json', 'w').write(json.dumps(D, ensure_ascii=False, separators=(',', ':')))
