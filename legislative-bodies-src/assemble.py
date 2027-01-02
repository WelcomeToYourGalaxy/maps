#!/usr/bin/env python3
"""Sort the downloads into the map's data.
    python3 -I assemble.py RAW_DIR OFFICIALS_DIR
RAW_DIR        what tools/fetch_parline.py, tools/fetch_wikidata.py and tools/fetch_wikidata_extra.py wrote
OFFICIALS_DIR  the officials/ folder beside this script (sitting members and their parties)
Writes data/world.json (read by build.py), ../legislative-bodies/<ISO3>.json (one file per country, read by the
page when a country is opened), ../legislative-bodies/councils.json and ../legislative-bodies/people.json."""
import datetime, json, os, sys, re, glob, math, collections, unicodedata, urllib.parse as up
HERE = os.path.dirname(os.path.abspath(__file__))
RAW, OFFDIR = sys.argv[1], sys.argv[2]
OUTDIR = os.path.join(HERE, '..', 'legislative-bodies')
os.makedirs(OUTDIR, exist_ok=True)
J = lambda p: json.load(open(p))
ISO = J(os.path.join(HERE, 'data', 'iso.json'))
FIX3 = {'XKS': 'XKX'}
OFFNAME = {'XKX': 'XKS'}
ISO2 = {k: FIX3.get(v, v) for k, v in ISO['iso2'].items()}
QISO = {k: FIX3.get(v, v) for k, v in ISO['q'].items()}
def pt(w):
    m = re.match(r'Point\(([-\d.eE]+) ([-\d.eE]+)\)', w or '')
    return [round(float(m.group(2)), 4), round(float(m.group(1)), 4)] if m else None
def norm(s):
    s = unicodedata.normalize('NFKD', s or '').encode('ascii', 'ignore').decode().lower()
    return re.sub(r'[^a-z0-9]+', ' ', s).strip()
def islabel(s): return bool(s) and not re.fullmatch(r'Q\d+', s)

# ---------------- countries ----------------
C = {}
for r in J(RAW + '/wd_countries.json'):
    iso = FIX3.get(r['iso'], r['iso'])
    c = C.setdefault(iso, {'q': r['c'], 'n': r.get('cLabel', iso), 'cap': '', 'll': None, 'hos': set(), 'hog': set(), 'hosoff': set(), 'hogoff': set(), 'leg': set(), 'pop': 0})
    if r.get('capll') and not c['ll']: c['ll'] = pt(r['capll']); c['cap'] = r.get('capLabel', '')
    for k in ('hos', 'hog', 'hosoff', 'hogoff'):
        if islabel(r.get(k + 'Label')): c[k].add(r[k + 'Label'])
    if r.get('leg'): c['leg'].add(r['leg'])
    try: c['pop'] = max(c['pop'], int(float(r.get('pop', 0))))
    except Exception: pass
NAMEFIX = {"People's Republic of China": 'China', 'Kingdom of the Netherlands': 'Netherlands', 'Kingdom of Denmark': 'Denmark', 'United States of America': 'United States', 'The Gambia': 'Gambia', 'The Bahamas': 'Bahamas', 'State of Palestine': 'Palestine', 'Federated States of Micronesia': 'Micronesia', 'Democratic Republic of the Congo': 'DR Congo', 'Republic of the Congo': 'Congo', 'Republic of Ireland': 'Ireland'}
for c in C.values(): c['n'] = NAMEFIX.get(c['n'], c['n'])

# ---------------- places a body names ----------------
PL = {}
for r in J(RAW + '/wd_places.json'):
    p = PL.setdefault(r['x'], {'n': r.get('xLabel', ''), 'll': None, 'iso': '', 'ciso': '', 'sub': '', 'capll': None})
    p['ll'] = p['ll'] or pt(r.get('ll')); p['capll'] = p['capll'] or pt(r.get('capll')) or pt(r.get('hqll'))
    if r.get('iso'): p['iso'] = FIX3.get(r['iso'], r['iso'])
    if r.get('ciso') and not p['ciso']: p['ciso'] = FIX3.get(r['ciso'], r['ciso'])
    if r.get('sub'): p['sub'] = r['sub']

EXC = J(RAW + '/wd_classes_excluded.json')
BADCLS = set(EXC['term']) | set(EXC['former']) | set(EXC['hist']) | set(EXC['election']) | set(EXC['event'])
BADNAME = re.compile(r'(?i)\b(legislative term|\d+(st|nd|rd|th) (parliament|congress|legislature|dail|knesset|bundestag|session|assembly|national assembly)|legislature of the|convocation|weimar|grand duchy|duchy of|kingdom of (castile|aragon|valencia|england)|\(\d{4}[–-]\d{2,4}\)|\d{4}[–-]\d{4})\b')

def load(kind, search=False):
    f = RAW + ('/wd_search_%s.json' if search else '/wd_%s.json') % kind
    if not os.path.exists(f): return {}
    B = {}
    for r in J(f):
        if search and r.get('gone'): continue
        b = B.setdefault(r['x'], {'q': r['x'], 'n': '', 'local': '', 'iso': set(), 'll': None, 'hq': None, 'web': '', 'part': {}, 'jur': {}, 'adm': {}, 'chair': set(), 'seats': None, 'cls': set(), 'clsn': set(), 'inc': '', 'desc': r.get('xDescription', '')})
        if islabel(r.get('xLabel')): b['n'] = r['xLabel']
        if r.get('any'): b['local'] = r['any']
        if r.get('iso'): b['iso'].add(FIX3.get(r['iso'], r['iso']))
        b['ll'] = b['ll'] or pt(r.get('ll')); b['hq'] = b['hq'] or pt(r.get('hqll'))
        if r.get('web') and not b['web']: b['web'] = r['web']
        for k in ('part', 'jur', 'adm'):
            if r.get(k, '').startswith('Q'): b[k][r[k]] = r.get(k + 'Label', '') if islabel(r.get(k + 'Label')) else ''
        if islabel(r.get('chairLabel')): b['chair'].add(r['chairLabel'])
        if r.get('seats'):
            try: b['seats'] = int(float(r['seats']))
            except Exception: pass
        if r.get('cls'): b['cls'].add(r['cls'])
        if islabel(r.get('clsLabel')): b['clsn'].add(r['clsLabel'])
        if r.get('inc'): b['inc'] = r['inc'][:4]
    return {x: b for x, b in B.items() if b['n'] and not (b['cls'] & BADCLS) and not BADNAME.search(b['n'])}

def country_of(b, ALL):
    """ISO3 of a body: its own country, else the country of what it is part of or has jurisdiction over."""
    for x in b['jur']:
        p = PL.get(x)
        if p and p['iso'] in C: return p['iso']
    if b['iso']: return sorted(b['iso'])[0] if len(b['iso']) == 1 else sorted(b['iso'], key=lambda i: (i not in C, i))[0]
    for k in ('jur', 'adm', 'part'):
        for x in b[k]:
            p = PL.get(x)
            if p and (p['iso'] or p['ciso']): return p['iso'] or p['ciso']
            if x in ALL and ALL[x]['iso']: return sorted(ALL[x]['iso'])[0]
    return ''
def where(b, iso, ALL, national=False):
    """[lat, lng] of a body and how it was placed."""
    if b['ll']: return b['ll'], 'own'
    if b['hq']: return b['hq'], 'seat'
    for x in b['part']:
        o = ALL.get(x)
        if o and (o['ll'] or o['hq']): return o['ll'] or o['hq'], 'parent'
    for k in ('jur', 'adm'):
        for x in b[k]:
            p = PL.get(x)
            if p and p['iso'] and C.get(p['iso'], {}).get('ll'): return C[p['iso']]['ll'], 'capital'
            if p and (p['capll'] or p['ll']): return p['capll'] or p['ll'], 'place'
    if national and C.get(iso, {}).get('ll'): return C[iso]['ll'], 'capital'
    return None, ''

W = {k: load(k) for k in ['legislature', 'committee', 'group', 'intl', 'audit', 'ombudsman', 'election', 'anticorruption', 'concourt', 'supcourt', 'library', 'council']}
S = {k: load(k, True) for k in ['audit', 'budget', 'ombudsman', 'ethics']}
ALL = {}
for d in list(W.values()) + list(S.values()): 
    for x, b in d.items(): ALL.setdefault(x, b)

E = []          # every body on the map
replaced = {}
seen = set()
def add(kind, b, iso, ll, how, sub='', head='', extra=None):
    if b['q'] in seen: return
    if ', ' in head: head = ''      # several names with no end date: a list of past holders, not a head
    seen.add(b['q'])
    e = {'k': kind, 'n': b['n'], 'iso': iso, 'll': ll, 'how': how, 'sub': sub, 'head': head, 'seats': b['seats'], 'web': b['web'], 'q': b['q'], 'local': b['local'] if b['local'] != b['n'] else '', 'inc': b['inc']}
    if extra: e.update(extra)
    E.append(e)
def jurname(b): 
    for k in ('jur', 'adm'):
        for x, n in b[k].items():
            if n: return n
    return ''
def partname(b):
    for x, n in b['part'].items():
        if n: return n
    return ''

# ---------------- above the country ----------------
INTL_NAME = re.compile(r'(?i)(parliament|parliamentary assembly|inter-?parliamentary|interparliamentary|assembly)')
for x, b in W['intl'].items():
    ll, how = where(b, '', ALL)
    add('intl', b, country_of(b, ALL), ll, how, head=', '.join(sorted(b['chair'])))
for x, b in W['legislature'].items():
    if any(re.search(r'(?i)international parliament', c) for c in b['clsn']):
        ll, how = where(b, '', ALL); add('intl', b, country_of(b, ALL), ll, how, head=', '.join(sorted(b['chair'])))

# ---------------- legislatures: national, state or provincial, local ----------------
NATQ = set()
for iso, c in C.items(): NATQ |= c['leg']
SUBCLS = re.compile(r'(?i)(u\.s\. state|mexican state|brazilian states|landtag|cantonal|regional parliament|provincial|province|voivodeship|oblast|constituent state|state legislative|states-provincial|regional council|autonomous|legislature of a|prefectural|departmental council|federal subject|regional people)')
LOCCLS = re.compile(r"(?i)(municipal|city|town|raion|district council|local|sangguniang|board of supervisors|mayor|regency|village|rural|settlement|urban|community council|ayuntamiento|county|borough|commune)")
nat_wd = collections.defaultdict(list)     # iso -> Wikidata items that are a national legislature or one of its houses
subn, local, nolevel = [], [], []
LOCNAME = re.compile(r'(?i)\b(borough|city council|town council|district council|county council|municipal|municipality|parish council|village|rural district|community council|city duma|commune|regency|city)\b|^council of .* council$')
SUBNAME = re.compile(r'(?i)\b(state|region|regional|province|provincial|oblast|prefectur\w*|canton\w*|autonomous|territory|territorial|departmental)\b')
for x, b in W['legislature'].items():
    if x in seen: continue
    iso = country_of(b, ALL)
    if not iso or iso not in C: continue
    if re.search(r'Artsakh|Nagorno', b['n']): continue            # dissolved in 2023
    if re.search(r'S[áa]mi (Parliament|Assembly)', b['n']): subn.append((b, iso)); continue      # a people's own assembly, not the national house
    jur = [PL[j] for j in b['jur'] if j in PL]
    is_nat = x in NATQ or any(p in NATQ for p in b['part']) or any(p['iso'] for p in jur)
    cl = ' | '.join(sorted(b['clsn']))
    adm = [PL[j] for j in b['adm'] if j in PL]
    if x in NATQ or any(p in NATQ for p in b['part']) or (is_nat and not any(p['sub'] for p in jur)): nat_wd[iso].append(b); continue
    if LOCNAME.search(b['n']) or (LOCCLS.search(cl) and not SUBCLS.search(cl)): local.append((b, iso)); continue
    if any(p['sub'] for p in jur) or SUBCLS.search(cl) or SUBNAME.search(b['n']): subn.append((b, iso)); continue
    if jur or adm: local.append((b, iso)); continue
    nolevel.append((b, iso))    # a legislature with a country and nothing recording whether it is national, regional or local: left out

# ---------------- national chambers: IPU Parline, placed with Wikidata where the names match ----------------
PAR = J(os.path.join(HERE, 'data', 'parline.json'))
CH = collections.defaultdict(list)       # iso3 -> chambers
used_nat = set()
for iso2, pc in sorted(PAR.items()):
    iso = ISO2.get(iso2)
    if not iso: print('no ISO3 for', iso2); continue
    for ch in pc['chambers']:
        cand = nat_wd.get(iso, [])
        names = {norm(ch['n']), norm(ch.get('local', ''))} - {''}
        hit = [b for b in cand if norm(b['n']) in names or norm(b['local']) in names]
        if not hit: hit = [b for b in cand if any(n and (n in norm(b['n']) or norm(b['n']) in n) for n in names) and (b['ll'] or b['hq'])]
        b = hit[0] if hit else None
        ll, how = (where(b, iso, ALL, True) if b else (None, ''))
        if not ll or how == 'capital':
            seat = [o for o in cand if o['q'] in NATQ and (o['ll'] or o['hq'])]
            cap = C.get(iso, {}).get('ll')       # an overseas territory's assembly can hang on the country too: the nearest to the capital is meant
            if cap: seat = sorted((o for o in seat if abs((o['ll'] or o['hq'])[0] - cap[0]) + abs((o['ll'] or o['hq'])[1] - cap[1]) < 25), key=lambda o: abs((o['ll'] or o['hq'])[0] - cap[0]) + abs((o['ll'] or o['hq'])[1] - cap[1]))
            ll, how = ((seat[0]['ll'] or seat[0]['hq'], 'parliament') if seat else (C.get(iso, {}).get('ll'), 'capital'))
        if b: used_nat.add(b['q']); seen.add(b['q'])
        rec = dict(ch); rec.update({'iso': iso, 'll': ll, 'how': how, 'q': b['q'] if b else '', 'joint': []})
        CH[iso].append(rec)
        E.append({'k': 'chamber', 'n': ch['n'], 'iso': iso, 'll': ll, 'how': how, 'sub': ch['kind'], 'head': '; '.join((p['t'] + ': ' + p['n']) if p['n'] else p['t'] for p in ch['speakers']), 'seats': ch['seats'], 'web': (ch['web'] or [''])[0], 'q': b['q'] if b else '', 'pl': ch['code'], 'local': ch.get('local', ''), 'inc': ''})
    if CH[iso]: CH[iso][0]['joint'] = pc.get('joint', [])
    C.setdefault(iso, {'n': iso, 'll': None})['par'] = {k: pc.get(k) for k in ('parl', 'staff', 'bicameral', 'suspended', 'lobby', 'budget_unit')}
# national-level legislatures Wikidata has and Parline does not (territories, unrecognised states, parent bodies of two houses)
dup_nat = []
for iso, lst in nat_wd.items():
    for b in lst:
        if b['q'] in seen: continue
        if CH.get(iso): seen.add(b['q']); dup_nat.append(b['n']); continue
        ll, how = where(b, iso, ALL, True)
        add('natwd', b, iso, ll, how, sub=', '.join(sorted(b['clsn']))[:80], head=', '.join(sorted(b['chair'])))
for b, iso in subn:
    ll, how = where(b, iso, ALL); add('state', b, iso, ll, how, sub=jurname(b), head=', '.join(sorted(b['chair'])))
LOCAL = []
def addlocal(b, iso):
    if b['q'] in seen: return
    seen.add(b['q']); ll, how = where(b, iso, ALL)
    if ll: LOCAL.append([b['n'], iso, ll[0], ll[1], jurname(b), b['web'], b['q'], b['seats'] or 0])
for b, iso in local: addlocal(b, iso)
for x, b in W['council'].items():
    iso = country_of(b, ALL)
    if iso in C: addlocal(b, iso)

# ---------------- committees and party groups ----------------
def parent_chamber(b):
    for p in b['part']:
        for iso, lst in CH.items():
            for ch in lst:
                if ch['q'] == p: return ch
    return None
def is_national(b, depth=0):
    """True if a committee or group hangs, directly or through its parent committee, on a national legislature."""
    for p in b['part']:
        if p in NATQ or p in used_nat or any(o['q'] == p for lst in nat_wd.values() for o in lst): return True
        if depth < 3 and p in ALL and p != b['q'] and is_national(ALL[p], depth + 1): return True
    return False
for kind in ('committee', 'group'):
    for x, b in W[kind].items():
        if x in seen: continue
        if kind == 'group' and any(re.search(r'(?i)election|political party|alliance', c) for c in b['clsn']) and not any(re.search(r'(?i)group|caucus|faction|klub|fractie', c) for c in b['clsn']): continue
        iso = country_of(b, ALL); ch = parent_chamber(b)
        if ch: iso = ch['iso']
        ll, how = (ch['ll'], 'parent') if ch and ch['ll'] else where(b, iso, ALL, True)
        add(kind, b, iso if iso in C else '', ll, how, sub=partname(b) or (ch['n'] if ch else ''), head=', '.join(sorted(b['chair'])), extra={'nat': 1 if is_national(b) else 0, 'pq': sorted(b['part'])})
# Parline's specialised bodies (committees and caucuses on human rights, gender equality, youth, defence, finance, foreign affairs)
for iso, lst in CH.items():
    for ch in lst:
        for sb, joint in [(s, False) for s in ch['bodies']] + [(s, True) for s in ch.get('joint', [])]:
            key = (iso, norm(sb['n']))
            if any(e['iso'] == iso and e['k'] == 'committee' and norm(e['n']) == key[1] for e in E): continue
            E.append({'k': 'committee', 'n': sb['n'], 'iso': iso, 'll': ch['ll'], 'how': 'parent', 'sub': (C[iso].get('par', {}).get('parl') or ch['n']) if joint else ch['n'], 'head': ', '.join(sb['chair']), 'seats': sb['members'], 'web': (sb['web'] or [''])[0], 'q': '', 'pl': sb['code'], 'local': '', 'inc': '', 'themes': sb['themes']})

# ---------------- the bodies that check a legislature ----------------
WATCH = [('audit', 'audit'), ('ombudsman', 'ombudsman'), ('election', 'election'), ('anticorruption', 'anticorruption'), ('concourt', 'court'), ('supcourt', 'court'), ('library', 'research')]
NOTBODY = re.compile(r'(?i)(building|portal|position|public office|profession|election$|television|award|\blist\b|street|station|statutory instrument|legal case|court decision|\b(act|law|order|statute|bill|treaty|decree)\b|non-?governmental|non-?profit|advocacy|case law|scholarly|periodical|book|report)')
BADWATCH = re.compile(r'(?i)(\bv\.? |\border \d{4}|\bact \d{4}|internal audit|\bnav(y|al)\b|ancienne|comt[eé] de|association|\bformer\b|\barmy\b|\bpolice\b|defen[cs]e|^chair(man|person)? |salaries|sport|athletic|business integrity|sub-?committee|joint committee)')
def watch(kind, b, strict=None):
    if b['q'] in seen: return
    cl = ' | '.join(sorted(b['clsn']))
    if NOTBODY.search(cl) or BADWATCH.search(b['n']) or 'human' in b['clsn']: return
    if strict and not strict.search(b['n'] + ' ' + (b['local'] or '')): return
    iso = country_of(b, ALL)
    if iso not in C: return
    jur = [PL[j] for j in list(b['jur']) + list(b['adm']) if j in PL]
    national = not any(p['sub'] or (not p['iso'] and p['ll']) for p in jur)
    ll, how = where(b, iso, ALL, national)
    add(kind, b, iso, ll, how, sub='' if national else jurname(b), head=', '.join(sorted(b['chair'])), extra={'lvl': 'n' if national else 's'})
LIBNAME = re.compile(r"(?i)(parliament|legislat|congress|assembl|senate|house of|diet|knesset|bundestag|landtag|b.rgerschaft|sejm|duma|riksdag|storting|folketing|cortes|national council)")
for src, kind in WATCH:
    for x, b in W[src].items(): watch(kind, b, LIBNAME if src == 'library' else None)
STRICT = {'audit': re.compile(r"(?i)(audit|accounts|comptroller|contralor|cuentas|comptes|rechnungshof|rekenkamer|contas|conti|auditor)"),
          'budget': re.compile(r"(?i)(budget office|budget officer|fiscal council|research service|budget responsibility|fiscal advisory)"),
          'ombudsman': re.compile(r"(?i)(ombuds|defensor|defender|public protector|mediator|médiateur|human rights commission|parliamentary commissioner|provedor)"),
          'ethics': re.compile(r"(?i)(ethic|standards|integrity|conflict of interest|lobby)")}
ORGCLS = re.compile(r'(?i)(organi[sz]ation|agency|institution|court|office|commission|committee|ombudsman|authority|body|council|tribunal|department|service|government)')
for src, kind in [('audit', 'audit'), ('budget', 'research'), ('ombudsman', 'ombudsman'), ('ethics', 'ethics')]:
    for x, b in S[src].items():
        if not ORGCLS.search(' | '.join(sorted(b['clsn']))): continue
        watch(kind, b, STRICT[src])

# ---------------- heads Wikidata records for a body (no end date on the statement) ----------------
if os.path.exists(RAW + '/wd_heads.json'):
    H = collections.defaultdict(dict)
    for r in J(RAW + '/wd_heads.json'):
        if not islabel(r.get('hLabel')): continue
        H[r['x']].setdefault(r.get('posLabel', ''), set()).add(r['hLabel'])
    H = {x: {t: (sorted(v)[0], '') for t, v in d.items() if len(v) == 1} for x, d in H.items()}
    for e in E:
        if e.get('q') in H and not e['head'] and e['k'] != 'chamber':
            e['head'] = '; '.join((t + ': ' if islabel(t) else '') + v[0] for t, v in sorted(H[e['q']].items()))

# ---------------- committees each parliament publishes itself ----------------
# Where a parliament's own list was read, it replaces Wikidata's committees for that parliament's national houses:
# Wikidata keeps committees that were wound up years ago with no end date.
OFFICIAL = {}
if os.path.exists(RAW + '/official_committees.json'):
    ownlists = J(RAW + '/official_committees.json')
    READH = collections.defaultdict(set)      # the houses read, by country; a list for the whole parliament counts for all
    for rec in ownlists.values():
        for r in rec['rows']:
            if not r.get('body'): READH[r['iso']].add(norm(r.get('house') or ''))
    def unread(e):      # the committee is of a house whose own list was not read: Wikidata's record of it stays
        hs = [norm(c['n']) for c in CH.get(e['iso'], []) if norm(c['n']) and norm(c['n']) in norm(e['n'] + ' ' + e.get('sub', ''))]
        return bool(hs) and '' not in READH[e['iso']] and not any(a in h or h in a for h in hs for a in READH[e['iso']])
    for key, rec in ownlists.items():
        rows = rec['rows']; iso = rows[0]['iso']
        if any(not r.get('body') for r in rows):
            OFFICIAL[iso] = rec['read']
            stq = {e['q'] for e in E if e['iso'] == iso and e['k'] in ('state', 'natwd') and e.get('q')}
            stn = [norm(e['n']) for e in E if e['iso'] == iso and e['k'] == 'state'] + [norm(PL[j]['n']) for j in PL if PL[j]['sub'] and PL[j]['ciso'] == iso and PL[j]['n']]
            stn = [n for n in stn if len(n) > 3]
            def below(e):
                t = norm(e['n'] + ' ' + e.get('sub', ''))
                return bool(set(e.get('pq') or []) & stq) or any(n in t for n in stn)
            gone = [e for e in E if e['iso'] == iso and e['k'] == 'committee' and e.get('q') and (e.get('nat') or not below(e)) and not unread(e)]
            for e in gone: E.remove(e)
            replaced[iso] = len(gone)
        for r in rows:
            if r.get('body'):
                host = [e for e in E if e['iso'] == iso and e['k'] in ('state', 'natwd') and norm(e['n']) == norm(r['body'])]
                ll, sub = (host[0]['ll'], host[0]['n']) if host else (None, r['body'])
            else:
                hs = [c for c in CH.get(iso, []) if r.get('house') and (norm(r['house']) in norm(c['n']) or norm(c['n']) in norm(r['house']) or norm(r['house']) in norm(c.get('local', '')))]
                ch = hs[0] if hs else (CH.get(iso) or [None])[0]
                ll = ch['ll'] if ch else C[iso].get('ll')
                sub = (hs[0]['n'] if hs else (C[iso].get('par', {}).get('parl') or 'Both houses'))
            if r.get('parent'): sub += ' · ' + r['parent']
            E.append({'k': 'committee', 'n': r.get('en') or r['n'], 'local': r['n'] if r.get('en') else '', 'iso': iso, 'll': ll, 'how': 'parent', 'sub': sub, 'head': r.get('chair', ''), 'seats': r.get('members'),
                      'web': r.get('web', ''), 'q': '', 'inc': '', 'so': r['src'], 'su': r['srcu'], 'kw': r.get('kind', ''), 'email': r.get('email', ''), 'read': r.get('read', rec['read']), **({'same': r['parline']} if r.get('parline') else {})})

# Parline reports a handful of committees per house, in English, by subject. Where the parliament's own list has the same
# committee, the two become one: the parliament's name, with Parline's subjects, chair and English name.
SUBJ = [re.compile(x, re.I) for x in (
    r"foreign|exterior|extérieur|étrang|buitenland|auswärtig|иностран|международн|vanjsk|خارجية|外務|εξωτερικ|väliskom|beynəlxalq|mambo ya nje|politică extern|külügy|zunanj|zahraničn|ārlietu|međunarodn|পররাষ্ট্র|अन्तर्राष्ट्रिय|ต่างประเทศ|Արտաքին|xalqaro",
    r"defen[cs]|defensa|defesa|défense|оборон|obran|دفاع|安全保障|άμυν|riigikaitse|müdafiə|ulinzi|apărare|honvéd|obramb|odbran|aizsardzīb|প্রতিরক্ষা|ทหาร|Պաշտպանության և|mudofaa",
    r"financ|finanz|hacienda|finans|бюджет|финанс|المال|財務|οικονομικ|rahandus|bajeti|finanț|finanţ|finanč|pénzügy|finanš|অর্থ মন্ত্রণালয়|^अर्थ समिति|การเงิน|Ֆինանս|budjet|الموازنة",
    r"human rights|derechos humanos|droits (de l.homme|humains)|прав[а]? человек|ljudsk|حقوق الإنسان|δικαιωμάτων|insan hüquq|drepturile omului|drepturilor omului|ľudské práv|cilvēktiesīb|मानवअधिकार|สิทธิมนุษยชน|Մարդու իրավունք",
    r"gender|equality|igualdad|wom[ae]n|mujer|femme|женщ|ravnopravn|المرأة|qadın|género|egalitatea de şanse|महिला|মহিলা|สตรี",
    r"youth|juventud|jeunesse|молод|mlad|الشباب|gənclər|jóven|tineret|mládež|mladin|যুব|เยาวชน|yoshlar")]
merged = 0
for e in [e for e in E if e['k'] == 'committee' and e.get('pl') and e['iso'] in OFFICIAL]:
    own = [o for o in E if o['iso'] == e['iso'] and o['k'] == 'committee' and o.get('so') and not o.get('pl') and not o.get('themes') and (o['sub'].split(' · ')[0] == e['sub'] or len(CH.get(e['iso'], [])) == 1)]
    topic = lambda n: set(norm(n).split()) - {'committee', 'standing', 'select', 'portfolio', 'permanent', 'commission', 'on', 'of', 'the', 'and', 'for', 'affairs', 'house', 'senate'}
    hit = [o for o in E if o.get('same') == e['n'] and o['iso'] == e['iso'] and (o['sub'].split(' · ')[0] == e['sub'] or len(CH.get(e['iso'], [])) == 1)] or [o for o in own if topic(o['n']) and topic(o['n']) == topic(e['n'])]
    if not hit:
        k = [i for i, x in enumerate(SUBJ) if x.search(e['n'])]
        hit = [o for o in own if k and [i for i, x in enumerate(SUBJ) if x.search(o['n'])] == k]
    if len(hit) < 1: continue
    o = min(hit, key=lambda o: len(o['n'])); merged += 1; E.remove(e)
    o['themes'] = sorted({*(o.get('themes') or []), *e.get('themes', [])}); o['head'] = o['head'] or e['head']; o['seats'] = o['seats'] or e['seats']; o['web'] = o['web'] or e['web']
    if e.get('fan'): o['fan'] = e['fan']
    if not o['local'] and norm(o['n']) != norm(e['n']) and not topic(o['n']) & topic(e['n']): o['local'] = o['n']; o['n'] = e['n']
for e in E: e.pop('same', None)
for e in E:      # Parline numbers people who share a name ("Ibou Gueye 002"), and once gives a placeholder for a name
    if e['k'] == 'committee' and e['head']: e['head'] = re.sub(r' 00\d\b', '', '' if re.match(r'(Fem|M)ale \d', e['head']) else e['head'])
print('committees on both the parliament\'s own list and Parline, made one:', merged)

# ---------------- bodies and posts of the legislature on How To Make A Law's government charts ----------------
# ../govtree/ holds, for every country and first-level division, the bodies Wikidata places under its legislature
# (tools/build_govtree.py, rebuilt weekly), and the offices that direct each one.
GT = os.path.join(HERE, '..', 'govtree')
GENERIC = re.compile(r'(?i)^(committees?|parliamentary groups?|groups?|factions?|commissions?) (of|in) |^committee of the verkhovna rada$|frakcijas$|^list of ')
COMM = re.compile(r"(?i)(committee|commission|comisi[oó]n|commissione|ausschuss|komitet|комитет|комітет|комиссия|utskott|udvalg|komite|委員会|委员会|comissão|commissie|valiokunta|nefnd|bizottság|výbor|odbor|komisja|комисия)")
GRP = re.compile(r"(?i)(parliamentary group|caucus|faction|fraktion|fractie|frakcij|фракц|groupe |grupo parlamentar|political group|club$|klub)")
HOUSE = re.compile(r"(?i)(assembly|senate|house of|legislature|parliament|council|landtag|congress|cortes|duma|sobranie|khural|chamber|diet|legislative|rada|sejmik|parlamento|asamblea|assembleia|assemblée|consiglio|conseil|maslikhat|hluttaw|sabha|parishad)")
SVC = re.compile(r"(?i)(secretariat|secretar[ií]a|\boffice\b|\bservices?\b|library|research|budget|archive|sergeant|clerk|\bbureau\b|pr[aä]sidium|presidium|\bmesa\b|administration|television|\btv\b|broadcast|press gallery|police|historian|architect|publishing|accountability office|council of (seniors|elders)|conference of presidents|verwaltung|wissenschaftliche)")
NOTSVC = re.compile(r"(?i)(^shadow |\bminister\b|^ruler of|meeting|\bfund\b|\b\d+\. |\b\d+(st|nd|rd|th)\b|youth parliament|museum|alliance)")
MEMBERPOST = re.compile(r"(?i)^(extra |deputy |substitute |alternate )*(member|councillor|councilor|deputy|senator|representative|delegate|assembly ?member|mp|mla|mlc)\b(?! (speaker|chair|president|leader))")
POSTS = collections.defaultdict(list)
GTC = {}
if os.path.exists(RAW + '/wd_gt_coords.json'):
    for r in J(RAW + '/wd_gt_coords.json'):
        p = pt(r.get('ll')) or pt(r.get('hqll')) or pt(r.get('capll')) or pt(r.get('jll'))
        if p and r['x'] not in GTC: GTC[r['x']] = p
gt_added = collections.Counter()
for f in sorted(glob.glob(GT + '/Q*.json')):
    g = J(f)
    region = not g.get('iso3')
    iso = FIX3.get(g.get('iso3'), g.get('iso3')) if not region else QISO.get(g.get('in'))
    if iso not in C or not isinstance(g.get('n'), dict): continue
    N = g['n']
    hp = {}
    hf = os.path.join(HERE, '..', 'holders', os.path.basename(f))
    if os.path.exists(hf):
        for p in J(hf)['p']:
            if p.get('q') and p.get('h'): hp[p['q']] = sorted({h[0] for h in p['h'] if h and h[0]})
    for q, n in N.items():
        if n.get('b') != 'leg': continue
        lab = n.get('l', '')
        for a in n.get('a') or []:
            al = (g.get('al') or {}).get(a)
            if islabel(al) and not MEMBERPOST.search(al): POSTS[iso].append([al, lab, hp.get(a, [])[:6] if len(hp.get(a, [])) <= 6 else []])
        if q in seen or not islabel(lab) or BADNAME.search(lab) or GENERIC.search(lab): continue
        par = N.get(n.get('p') or '', {})
        txt = lab + ' | ' + (n.get('d') or '')
        if NOTSVC.search(lab): continue
        if COMM.search(lab): kind = 'committee'
        elif SVC.search(lab) and n.get('p'): kind = 'service'
        elif COMM.search(txt): kind = 'committee'
        elif GRP.search(txt): kind = 'group'
        elif not n.get('p') or (HOUSE.search(lab) and par.get('b') == 'leg' and not par.get('p')):
            kind = 'state' if region else ('' if CH.get(iso) else 'natwd')
        else: continue      # something Wikidata hangs on the legislature that is not plainly a house, a committee, a group or a staff office
        if not kind: continue
        if kind == 'committee' and not region and iso in OFFICIAL: continue
        c = n.get('c') or par.get('c')
        ll = [round(c[1], 4), round(c[0], 4)] if c else None
        how = 'own' if n.get('c') else ('parent' if c else '')
        if not ll and (q in GTC or n.get('p') in GTC): ll, how = (GTC[q], 'place') if q in GTC else (GTC[n['p']], 'parent')
        if not ll and not region:
            ch = (CH.get(iso) or [None])[0]
            ll, how = ((ch['ll'], 'parent') if ch and ch['ll'] else (C[iso].get('ll'), 'capital'))
        seen.add(q); gt_added[kind] += 1
        E.append({'k': kind, 'n': lab, 'iso': iso, 'll': ll, 'how': how if ll else '', 'sub': par.get('l', '') if islabel(par.get('l', '')) else '', 'head': '', 'seats': None, 'web': n.get('w', ''), 'q': q, 'local': '', 'inc': '', 'nat': 0 if region else 1})
print('from the government charts:', dict(gt_added), '; posts:', sum(len(v) for v in POSTS.values()), 'with a holder:', sum(1 for v in POSTS.values() for p in v if p[2]))

LOCALLAW = J(os.path.join(HERE, '..', 'tools', 'local_bodies.json')).get('c', {})

# ---------------- the assembly of every state, province or region whose law gives it one ----------------
# tools/first_level.py reads the units themselves; where Wikidata has no item for a unit's assembly, the unit and the law stand for it.
OLD = re.compile(r"^(Canterbury|Taranaki|Wellington|Marlborough|Nelson|Auckland|Otago|Westland|Southland|Hawke's Bay) Provincial Council$|^ARMM Regional Legislative Assembly$|^People's Government of |^Région |^South Chungcheong$")
twice = {}
for e in E:      # Wikidata has some legislatures twice under one name; the item with more on it stays
    if e['k'] == 'state' and norm(e['n']): twice.setdefault((e['iso'], norm(e['n'])), []).append(e)
twice = {id(e) for v in twice.values() for e in sorted(v, key=lambda e: -sum(bool(e.get(k)) for k in ('web', 'seats', 'll', 'sub', 'inc')))[1:]}
E = [e for e in E if not (e['k'] == 'state' and (OLD.search(e['n']) or e['sub'] == 'States General')) and id(e) not in twice]      # New Zealand's were abolished in 1876, ARMM's in 2019; the last is an executive
FIRST = {}
UNITW = r"(?i)^(province|municipality|department|region|state) of (the )?| (autonomous region|regional state|province|region|county|governorate|department|prefecture|state|district|oblast)$"
stem = lambda n: re.sub(UNITW, '', n.strip()) or n
if os.path.exists(RAW + '/first_level.json'):
    LW = {}
    for iso, c in LOCALLAW.items():
        for l in c['levels']:
            for q in l.get('cls', []): LW[iso, q] = (l.get('law') or [{}])[0]
    for iso, d in J(RAW + '/first_level.json').items():
        if iso not in C: continue
        law = (next((LW[iso, q] for q in d['cls'] if (iso, q) in LW), None) or {'l': '', 'u': ''}) if d['src'] == 'local_bodies' else {'l': d['src'], 'u': d['url']}
        kw = [w for w in re.findall(r'[A-Z][a-z]+', re.sub(r'%[sS]', '', d['en'])) if w not in ('Provincial', 'Regional', 'People', 'Of')][-1:]      # Council, Assembly ...
        ST = [e for e in E if e['iso'] == iso and e['k'] == 'state']; LO = [l for l in LOCAL if l[1] == iso]
        t = collections.Counter()
        for u in d['units']:
            t['units'] += 1; sn = norm(stem(u['n']))
            byq = [e for e in ST if e['q'] in u['legs']]
            same = lambda n, sub: norm(stem(sub)) == sn if sub else norm(re.sub(r'(?i)\b(council|assembly|provincial|regional|departmental|county|legislative|legislature|state|board|oblast|m.slihat|maslikhat|congress|people.?s|general|of|the)\b', ' ', n)) == sn
            body = d['en'].replace('%S', u['n']).replace('%s', stem(u['n']))
            hit = byq or [e for e in ST if (not e.get('first') and same(e['n'], e['sub'])) or norm(e['n']) == norm(body)]
            if hit:
                t['had'] += 1
                for e in hit: e['sub'] = e['sub'] or u['n']
                continue
            loc = [l for l in LO if l[6] in u['legs']] or [l for l in LO if norm(l[0]) == norm(body)]
            ll, how = pt(u['ll']), 'place'
            e = {'k': 'state', 'n': body, 'iso': iso, 'll': ll, 'how': how, 'sub': u['n'], 'head': '', 'seats': None, 'web': '', 'q': '', 'local': d['loc'], 'inc': '', 'so': law.get('l', ''), 'su': law.get('u', ''), 'read': d['read'], 'first': 1}
            if loc:
                l = loc[0]; LOCAL.remove(l); LO.remove(l); t['moved'] += 1
                e.update(ll=[l[2], l[3]], how='own', web=l[5], q=l[6], seats=l[7] or None, so='', su='')
                if re.search(r'(?i)council|assembly|congress\b|board|legislat|parliament', l[0]): e['n'] = l[0]
                else: e['local'] = l[0]
            else: t['added'] += 1
            E.append(e); ST.append(e)
        FIRST[iso] = dict(t)
    ft = collections.Counter()
    for t in FIRST.values(): ft.update(t)
    print('first-level assemblies:', dict(ft), 'in', len(FIRST), 'countries')

# ---------------- the council of every municipality, district or county whose law gives it one ----------------
# tools/local_units.py reads the units; a unit whose council has its own item is already in LOCAL. Kept as columns, a file of their own.
LAWC = {'l': [], 'u': []}
LAWBY = collections.Counter()
if os.path.exists(RAW + '/local_units.json'):
    sys.path.insert(0, os.path.join(HERE, 'tools')); import local_units
    UN = local_units.tidy(J(RAW + '/local_units.json'))
    # Ukraine merged its village, town and city councils into hromadas by 2020; Wikidata still has some 4,500 of the old ones as if they sat
    hro = UN.get('UKR hromada of Ukraine', {}).get('units', [])
    if len(hro) > 1300:
        now = {x for u in hro for x in u[4]}; was = len(LOCAL)
        LOCAL[:] = [l for l in LOCAL if l[1] != 'UKR' or l[6] in now]; print('abolished councils of Ukraine left out:', was - len(LOCAL))
    legs = {l[6] for l in LOCAL} | {e['q'] for e in E if e.get('q')}
    taken = set(); twin = set()
    NOCOUNCIL = {2844}       # Brasília: the Federal District has a legislature and no municipal chamber
    KOSOVO = set('Rahovec Suhareka Malishevë Deçan Klina Viti Drenas Podujeva Gora Istog Skenderaj Kaçanik Kamenica Štrpce Leposavić Zvečan Ferizaj Prizren Peja Gjilan Dragash Prishtina Gjakova Vushtrri Obiliq Shtime Lipjan'.split()) | {'Fushë Kosovë', 'Zubin Potok', 'Novo Brdo'}
    core = lambda n: re.sub(r'^(municipality|city|town|county|district) of | (municipality|city|town|county|district|regency|raion|hromada|urban hromada)$', '', norm(n))
    ends = collections.defaultdict(list)
    for l in LOCAL: ends[l[1]].append((core(l[4]) if l[4] else '', norm(l[0]), l))
    KNOWN = {i: collections.defaultdict(list) for i in ends}
    for i, v in ends.items():
        for j, n, l in v:
            if j: KNOWN[i][j].append(l)
            else:
                m = re.search(r'(?:council|assembly|board|chamber|corporation|rada|commission) of (?:the )?(.+)$', n) or re.match(r'(.+?) (?:city |town |county |district |borough |municipal |regency |village )*(?:council|assembly|board|corporation|commission|regional house)', n)
                if m: KNOWN[i][core(m[1])].append(l)
    for iso, c in LOCALLAW.items():
        if iso not in C: continue
        for lv in c['levels']:
            d = UN.get(iso + ' ' + lv['unit'])
            if not d or not lv.get('c'): continue
            cols = [[], [], [], []]
            for q, n, la, ln, lg in d['units']:
                if q in taken or la is None or any(x in legs for x in lg) or q in NOCOUNCIL: continue
                if iso == 'SRB':      # Kosovo's municipalities are under Kosovo's law, not Serbia's; and some towns are on Wikidata twice
                    if n.split(' Municipality')[0] in KOSOVO: continue
                    if (core(re.sub(' City| Municipality', '', n)), round(la, 1)) in twin: continue
                    twin.add((core(re.sub(' City| Municipality', '', n)), round(la, 1)))
                if any(abs(l[2] - la) < .25 and abs(l[3] - ln) < .4 for l in KNOWN.get(iso, {}).get(core(n), [])): continue
                taken.add(q)
                for col, v in zip(cols, (n, round(la * 1000), round(ln * 1000), q)): col.append(v)
            if not cols[0]: continue
            art = (lv.get('law') or [{}])[0]; LAWBY[iso] += len(cols[0])
            LAWC['l'].append([iso, re.sub(r' \(.*', '', lv['c']['en']), lv['c'].get('loc', ''), lv['unit'], art.get('l', ''), art.get('u', '')])
            LAWC['u'].append([cols[0], cols[1], cols[2], [b - a for a, b in zip([0] + cols[3], cols[3])]])
    print('councils from the law:', sum(LAWBY.values()), 'in', len(LAWBY), 'countries; Wikidata councils:', len(LOCAL))

# ---------------- audit offices, ombudsmen and election bodies from the lists that name one for each country ----------------
# tools/office_lists.py reads them. An office already on the map takes the list's name of who heads it; a country without one gets it.
sys.path.insert(0, os.path.join(HERE, 'tools')); import office_lists
E[:] = office_lists.tidy(E)
OFFICES = collections.Counter()
if os.path.exists(RAW + '/office_lists.json'):
    OL = J(RAW + '/office_lists.json')
    host = lambda u: re.sub(r'^www\d?\.', '', re.sub(r'^https?://', '', u or '').split('/')[0].lower())
    words = lambda n: set(norm(n).split()) - {'of', 'the', 'de', 'la', 'del', 'and', 'for', 'office', 'republic', 'republica', 'republique', 'national', 'commission', 'institution'}
    places = collections.defaultdict(dict)       # names of places in each country, to put a regional office at its own address
    for l, u in zip(LAWC['l'], LAWC['u']):
        for n, a, b in zip(u[0], u[1], u[2]): places[l[0]].setdefault(re.sub(r' (municipality|city|town|county|district)$', '', norm(n)), [a / 1000, b / 1000])
    for l in LOCAL:
        for n in (l[4], re.sub(r'(?i) (city|town|municipal) council$|^city council of |^municipal council of ', '', l[0])):
            if n: places[l[1]].setdefault(norm(n), [l[2], l[3]])
    for i, d in office_lists.TOWNS.items(): places[i].update(d)
    for i, c in C.items():
        if c.get('cap') and c.get('ll'): places[i][norm(c['cap'])] = c['ll']
    states = collections.defaultdict(list); house = {}
    for e in E:
        if e['k'] == 'state' and e['ll'] and e.get('sub'): states[e['iso']].append((norm(e['sub']).replace(' ', ''), e))
        if e['k'] in ('chamber', 'natwd') and e['ll']: house.setdefault(e['iso'], e['ll'])
    def town(iso, adr):
        for line in reversed(adr):
            w = norm(re.sub(r'\d+', ' ', line)).split()
            for size in (4, 3, 2, 1):
                for i in range(len(w) - size + 1):
                    n = ' '.join(w[i:i + size])
                    if len(n) > 3 and n in places[iso]: return places[iso][n]
        return None
    # the independent body before the ministry; a ministry is added only where nothing else runs elections
    for o in sorted(OL['rows'], key=lambda o: bool(o.get('gov'))):
        iso = o['iso']
        if o['k'] == 'intl':
            had = [e for e in E if e['k'] == 'intl' and (e.get('q') and e.get('q') == o.get('q') or norm(e['n']) == norm(o['n']))]
            for e in had[:1]:
                e['n'] = o['n']; e['web'] = e['web'] or o['web']
                if not e['ll'] and o.get('ll'): e['ll'], e['how'] = o['ll'], 'seat'
            if not had:
                E.append({'k': 'intl', 'n': o['n'], 'iso': '', 'll': o.get('ll'), 'how': 'seat' if o.get('ll') else '', 'sub': '', 'head': '', 'seats': None, 'web': o['web'], 'q': o.get('q', ''), 'local': '', 'inc': '', 'so': o['src'], 'su': o['srcu'], 'read': o['read']}); OFFICES['intl'] += 1
            continue
        if iso not in C: continue
        same = [e for e in E if e['k'] == o['k'] and e['iso'] == iso]
        a = words(o['n']) - words(C[iso]['n'])
        hit = [e for e in same if host(o['web']) and host(e['web']) == host(o['web'])] or [e for e in same if a and len(a & (words(e['n']) - words(C[iso]['n']))) >= .7 * len(a | (words(e['n']) - words(C[iso]['n'])))]
        nat = [e for e in same if e.get('lvl') == 'n']
        if o['k'] == 'court':
            t = office_lists.court_sort(o['n']); hit = [e for e in nat if t and office_lists.court_sort(e['n']) == t] or [e for e in hit if e in nat]
        elif o['k'] == 'research': hit = [e for e in (nat if o['lvl'] == 'n' else same) if office_lists.same_research(e['n'], o['n']) and (o['lvl'] == 'n' or e in hit)] or [e for e in hit if e in nat and not office_lists.research_sort(o['n'])[0]]
        elif o['k'] == 'anticorruption': hit = [e for e in hit if e in nat]
        if o.get('q') and o['k'] in ('research', 'anticorruption'): hit = [e for e in hit if not e.get('q')]      # another Wikidata item is another office
        if o.get('q'): hit = [e for e in E if e.get('q') == o['q']] or hit
        if not hit and o['k'] != 'ombudsman' and nat and (o['k'] == 'audit' or o['k'] == 'election' and (o.get('gov') or any(e.get('q') for e in nat))): continue
        if not hit and o['k'] == 'ombudsman' and o['lvl'] == 'n':      # the same office under another name: one general ombudsman, one rights commission
            t = office_lists.sort_of(o['n'])
            hit = [e for e in nat if t and office_lists.sort_of(e['n']) == t and (o['list'] == 'ganhri' or not e.get('so'))]
        if hit:
            e = hit[0]; OFFICES['matched'] += 1
            if o.get('head') and not e.get('pl'): e['head'] = o['head']; e['so'] = o['src']; e['su'] = o['srcu']; e['read'] = o['read']
            e['web'] = e['web'] or o['web']
            if o['lvl'] == 'n' and e.get('lvl') == 's' and o['k'] == 'ombudsman': e['lvl'] = 'n'; e['sub'] = ''
            continue
        ll, how, sub = (o['ll'], 'own', '') if o.get('ll') else (house.get(iso), 'parliament', '') if o['k'] == 'research' and house.get(iso) else (C[iso].get('ll') or house.get(iso), 'capital', '')
        if o['lvl'] == 's':
            st = max((s for s in states[iso] if len(s[0]) > 3 and s[0] in norm(o['n']).replace(' ', '')), key=lambda s: len(s[0]), default=None)
            t = town(iso, o.get('adr') or []) or town(iso, [o['n']])
            if st and t and max(abs(t[0] - st[1]['ll'][0]), abs(t[1] - st[1]['ll'][1])) > 4: t = None      # a town of the same name in another state
            ll, how, sub = (t or (st and st[1]['ll']) or None, 'place', st[1]['sub'] if st else '')
        E.append({'k': o['k'], 'n': o['n'] + (' (runs the elections)' if o.get('gov') else ''), 'iso': iso, 'll': list(ll) if ll else None, 'how': how, 'sub': sub, 'head': o.get('head', ''), 'seats': None, 'web': o['web'], 'q': o.get('q', ''), 'local': o.get('local', ''), 'inc': '', 'lvl': o['lvl'], 'so': o['src'], 'su': o['srcu'], 'read': o['read']})
        OFFICES[o['k'] + ' ' + o['lvl']] += 1
print('offices added from lists:', dict(OFFICES), {k: len({e['iso'] for e in E if e['k'] == k and e.get('lvl') == 'n'}) for k in ('audit', 'ombudsman', 'election', 'court', 'anticorruption', 'research')}, 'countries with a national one')

# ---------------- who leads each court, audit office, election body, ombudsman and anti-corruption agency ----------------
# tools/leaders.py reads them. The ombudsmen's own association, read above, comes first where it names someone.
LED = collections.Counter()
if os.path.exists(RAW + '/leaders.json'):
    BYQ, BYN = {}, {}
    for e in E:
        if e['k'] in ('court', 'audit', 'election', 'ombudsman', 'anticorruption'):
            if e.get('q'): BYQ.setdefault((e['k'], e['q']), e)
            BYN.setdefault((e['k'], e['iso'], norm(e['n'])), e)
    for r in J(RAW + '/leaders.json')['rows']:
        if r['n']: e = BYQ.get((r['k'], r['q'])) if r['q'] else BYN.get((r['k'], r['iso'], norm(r['n'])))
        else:      # an association names the country's one audit office without its name
            own = [x for x in E if x['k'] == r['k'] and x['iso'] == r['iso'] and x.get('lvl') == 'n']; e = next((x for x in own if x.get('so')), own[0] if own else None)
        if not e and not r['n'] and r['iso'] in C:      # the association lists an audit office that no other list gives
            ll = C[r['iso']].get('ll') or house.get(r['iso'])
            e = {'k': 'audit', 'n': 'Audit office of ' + C[r['iso']]['n'], 'iso': r['iso'], 'll': list(ll) if ll else None, 'how': 'capital' if ll else '', 'sub': '', 'head': '', 'seats': None, 'web': '', 'q': '', 'local': '', 'inc': '', 'lvl': 'n', 'so': r['src'], 'su': r['srcu'], 'read': r['read']}
            E.append(e); LED['audit offices added'] += 1
        if not e: LED['no office'] += 1; continue
        if e['head'] and e.get('so'): LED['already named'] += 1; continue
        t = ('Acting ' + r['t'][:1].lower() + r['t'][1:] if r['t'] else 'Acting head') if r['acting'] else r['t']
        e['head'] = (t + ': ' if t else '') + r['head']; e['hs'] = r['src'] + ('' if r['n'] else ', read ' + r['read']); e['hu'] = r['srcu']; LED[r['k']] += 1
print('leaders named:', dict(LED))

# Wikidata's record of who chairs or heads a body carries no end date in most cases, so a person who left years ago still
# reads as the head. Those names are not shown. Heads are kept only where IPU Parline gives them.
for e in E:
    if not e.get('pl') and not e.get('so') and not e.get('hs'): e['head'] = ''

# ---------------- people ----------------
LEGBODY = r"(parliament|senate|assembl|congress|house of (representatives|commons|lords|councillors|councilors|peoples|the people|elders|federation|assembly|delegates|keys|chiefs)|chamber of (deputies|representatives|senators|counsellors|councillors|nationalities)|legislat|council of (states|representatives|the federation|the republic|the nation)|federal council|state duma|\bduma\b|majlis|majilis|mazhilis|knesset|sejm|riksdag|storting|folketing|bundestag|bundesrat|\bdiet\b|cortes|d[aá]il|seanad|shura council|jogorku|khural|eduskunta|althing|saeima|seimas|riigikogu|sabor|skup[sš]tina|verkhovna|\brada\b|oireachtas|lok sabha|rajya sabha|people's council|supreme council|states general|supreme people's assembly)"
LEGWORD = LEGBODY[:-1] + r"|committee|caucus|parliamentary group)"
OFF = [
 ('Committee chairs and officers', re.compile(r"(?i)(chair(man|woman|person)?|vice[- ]chair(man|woman|person)?|president|vice[- ]president|rapporteur|convener|convenor|first secretary|second secretary|spokesperson)\b.*\b(committee|commission)\b|\bcommittee (chair|chairman|chairwoman|chairperson)\b")),
 ('Presiding officers and their deputies', re.compile(r"(?i)^(first |second |third |fourth |deputy |vice[- ]|acting )*(speaker|president|chair(man|woman|person)?|presiding officer|marshal)\b.*" + LEGBODY)),
 ('Floor leaders and whips', re.compile(r"(?i)(\bwhip\b|leader of the (house|senate|opposition|majority|minority|official opposition)|(majority|minority|floor|house|opposition) leader|leader of government business|parliamentary (group )?leader|caucus chair)")),
 ('Clerks and secretaries general', re.compile(r"(?i)(secretary[- ]general|clerk|sergeant[- ]at[- ]arms|quaestor)\b.*" + LEGBODY)),
]
NOTLEG = re.compile(r"(?i)(minist|university|provost|\bbank\b|court|tribunal|prosecutor|army|police|embassy|ambassador|central committee|party congress|municipal|city council|county|commissioner of|commission on elections|chamber of commerce|chamber of accounts|judicial|olympic|federation of|trade union|church|social service|national committee|standing committee of the (political|central)|politburo|military|director|executive|parliamentary affairs|sovereign council|national group|state commission|procurement|\bboard\b|authority|agency|institute|corporation|company|\(.*\b(moh|moe|mnd|mot|mas|pmo|mha|mti|mccy|mddi|mse|minlaw)\b)")
def officers(iso):
    q = C[iso].get('q'); f = os.path.join(HERE, '..', 'holders', '%s.json' % q)
    out = collections.OrderedDict((k, []) for k in ('Presiding officers and their deputies', 'Floor leaders and whips', 'Committee chairs and officers', 'Clerks and secretaries general'))
    if not q or not os.path.exists(f): return out, 0
    n = 0
    for p in J(f)['p']:
        l = p.get('l', ''); hs = p.get('h') or []
        if not hs or len(hs) > 30 or NOTLEG.search(l): continue
        for k, rx in OFF:
            if rx.search(l) and (p.get('b') == 'leg' or re.search(LEGBODY, l, re.I)):
                names = sorted({h[0] for h in hs if h and h[0]})
                out[k].append([l, names]); n += len(names); break
    return out, n

KIND_ORDER = ['intl', 'chamber', 'natwd', 'committee', 'group', 'service', 'state', 'audit', 'ombudsman', 'election', 'anticorruption', 'court', 'research', 'ethics']
people = []      # [name, iso, role] for the search box
stats = collections.Counter()
by_iso = collections.defaultdict(list)
for i, e in enumerate(E): by_iso[e['iso']].append(e)
allmembers = 0
weekly = 0       # members on lists that refresh_members.py brings up to date
offc = {}
for iso in sorted(C):
    c = C[iso]
    es = by_iso.get(iso, [])
    off, noff = officers(iso)
    mem, parties, nmem = [], [], 0
    f = os.path.join(OFFDIR, OFFNAME.get(iso, iso) + '.json')
    if os.path.exists(f):
        o = J(f); parties = [p.get('n', '') for p in o.get('parties', [])]
        cnt = collections.Counter()
        for g in o.get('cur', []):
            mem.append(dict({'l': g['l'], 'src': g.get('src', ''), 'm': g['m']}, **({'on': g['on'], 'url': g['url']} if g.get('on') else {}))); nmem += len(g['m'])
            if g.get('read'): weekly += len(g['m'])      # refresh_members.py dates the lists it brings up to date
            for m in g['m']:
                people.append([m[0], iso, g['l']]); cnt[m[1]] += 1
        parties = [[n, cnt.get(i, 0)] for i, n in enumerate(parties)]
    if not (es or CH.get(iso) or nmem or noff or POSTS.get(iso)): continue
    allmembers += nmem
    for k, lst in off.items():
        for l, names in lst:
            for n in names: people.append([n, iso, l])
    for p in POSTS.get(iso, []):
        for n in p[2]: people.append([n, iso, p[0]])
    for ch in CH.get(iso, []):
        for p in ch['speakers'] + ch['sg']:
            if p['n']: people.append([p['n'], iso, p['t'] + ', ' + ch['n']])
    for e in es:
        if e['head'] and e['k'] != 'chamber':
            for h in re.split(r';\s*', e['head']):
                nm = h.split(': ')[-1]
                if nm: people.append([nm, iso, ('Head of ' if ': ' not in h else h.split(': ')[0] + ', ') + e['n']])
    top = {'hos': sorted(c.get('hos', [])), 'hog': sorted(c.get('hog', [])), 'hosoff': sorted(c.get('hosoff', []))[:1], 'hogoff': sorted(c.get('hogoff', []))[:1]}
    for t, k in (('hosoff', 'hos'), ('hogoff', 'hog')):
        for n in top[k]: people.append([n, iso, (top[t][0] if top[t] else ('Head of state' if k == 'hos' else 'Head of government'))])
    nloc = sum(1 for l in LOCAL if l[1] == iso) + LAWBY[iso]
    shard = {'iso': iso, 'n': c['n'], 'top': top, 'chambers': CH.get(iso, []), 'officers': [[k, v] for k, v in off.items() if v], 'members': mem, 'parties': parties,
             'local': nloc, 'posts': sorted(POSTS.get(iso, []), key=lambda p: (p[1], p[0])), 'locallaw': (LOCALLAW.get(iso) or {}).get('levels', [])}
    json.dump(shard, open(os.path.join(OUTDIR, iso + '.json'), 'w'), ensure_ascii=False, separators=(',', ':'))
    offc[iso] = noff
    c['sum'] = {'mem': nmem, 'off': noff + sum(len(ch['speakers']) + len(ch['sg']) for ch in CH.get(iso, [])), 'loc': nloc, 'par': len([p for p in parties if p[1]])}
    stats['countries'] += 1

# co-located bodies are fanned out round their shared point so each can be clicked
groups = collections.defaultdict(list)
for e in E:
    if e['ll']: groups[(round(e['ll'][0], 3), round(e['ll'][1], 3))].append(e)
for key, lst in groups.items():
    if len(lst) < 2: continue
    lst.sort(key=lambda e: (KIND_ORDER.index(e['k']), e['n']))
    for k, e in enumerate(lst):
        if k == 0: continue
        r = 0.0032 * math.sqrt(k); a = k * 2.399963
        e['ll'] = [round(e['ll'][0] + r * math.sin(a), 5), round(e['ll'][1] + r * math.cos(a) / max(0.2, math.cos(math.radians(e['ll'][0]))), 5)]
        e['fan'] = 1
nocountry = [e for e in E if not e['iso'] and e['k'] != 'intl']
E = [e for e in E if e['iso'] or e['k'] == 'intl']
placed = [e for e in E if e['ll']]
unplaced = [e for e in E if not e['ll']]
kc = collections.Counter(e['k'] for e in E)
# ---------------- party groups with their seats, and officers, from each legislature's fact box on Wikipedia ----------------
# tools/house_boxes.py reads them; data/house_titles.json says which article is which house. Kept in a file of their own, by house.
HOUSES, hcount = {}, collections.Counter()
if os.path.exists(RAW + '/house_boxes.json'):
    BX = J(RAW + '/house_boxes.json'); TT = J(os.path.join(HERE, 'data', 'house_titles.json'))
    uses = collections.Counter(t for ts in TT.values() for t in ts)
    SUSP = {(iso, ch['n']) for iso, lst in CH.items() for ch in lst if ch.get('suspended')}
    upper = lambda n: bool(re.search(r"(?i)senat|council|upper|elders|lords|nationalit|peoples", n))
    for e in E:
        if e['k'] not in ('chamber', 'natwd', 'state') or not e['iso'] or (e['k'] == 'chamber' and (e['iso'], e['n']) in SUSP): continue
        ts = TT.get(e['iso'] + '|' + e['n']) or TT.get(e.get('q') or '')
        t = next((t for t in ts or [] if t in BX), None)
        if not t: continue
        x = BX[t]; g, o = x['groups'], x['officers']; tags = {r[0] for r in g if r[0]}
        if uses[t] > 1 and e['k'] == 'chamber':       # one article for both houses
            g = [r for r in g if r[0] and upper(r[0]) == upper(e['n'])] if len(tags) > 1 else []
            o = [r for r in o if upper(r[0]) == upper(e['n'])]
        g = [r[1:] + ([r[0]] if len({y[0] for y in g}) > 1 else []) for r in g]
        if not g and not o: continue
        rec = {'a': x['a'], 'e': x['edited'], 'g': g, 'o': o}
        HOUSES[e.get('q') or e['iso'] + '|' + e['n']] = rec
        if e['k'] == 'chamber': HOUSES[e['iso'] + '|' + e['n']] = rec
        lvl = 'nat' if e['k'] != 'state' else 'sub'; hcount['houses'] += 1; hcount['groups_' + lvl] += len(g); hcount['officers_' + lvl] += len(o); hcount['with_groups'] += bool(g); hcount['with_groups_' + lvl] += bool(g); hcount['with_officers'] += bool(o)
        known = {frozenset(norm(p['n']).split()) for ch in CH.get(e['iso'], []) if ch['n'] == e['n'] for p in ch['speakers'] + ch['sg'] if p['n']} if e['k'] == 'chamber' else set()
        for post, n, party in o:
            if frozenset(norm(n).split()) not in known: people.append([n, e['iso'], post + ', ' + e['n']]); hcount['officers_new'] += 1
    print('from the fact boxes:', dict(hcount))
# deputy speakers and group leaders the English article leaves out (tools/house_officers.py): the parliament's own list first,
# then the same house's article in another language, and that one only when it names the speaker the map names
if os.path.exists(RAW + '/house_officers.json'):
    import difflib
    OX = J(RAW + '/house_officers.json'); OT = J(os.path.join(HERE, 'data', 'house_officer_titles.json')); HAND = J(os.path.join(HERE, 'data', 'house_officers_hand.json')); toks = lambda n: set(norm(n.replace('-', ' ')).split())
    year_ago = (datetime.date.today() - datetime.timedelta(days=365)).isoformat(); seats = collections.defaultdict(dict)
    for n, iso, role in people: seats[iso].setdefault(n, toks(n))
    DEPUTY = re.compile(r"(?i)deputy|vice|pro temp|provisional president|leas-|chairman of ways")
    LEADS = re.compile(r"(?i)whip|(group|floor|majority|minority|opposition|caucus|fraction|faction) leader|leader of")
    def spelled(n, iso):
        """one word spelled a little differently from the only member it fits takes the member list's spelling"""
        t = toks(n); cut = .7 if len(t) > 2 else .8
        if len(t) < 2 or any(t <= k for k in seats[iso].values()): return n
        fit = [(m, k) for m, k in seats[iso].items() if len(k & t) == len(t) - 1 and difflib.get_close_matches(next(iter(t - k)), k - t, 1, cut)]
        if len(fit) != 1: return n
        m, k = fit[0]; bad = next(iter(t - k)); good = difflib.get_close_matches(bad, k - t, 1, cut)[0]; w = next((x for x in m.replace('-', ' ').split() if norm(x) == good), '')
        return ' '.join(w if w and norm(x) == bad else x for x in n.split())
    for e in E:
        if e['k'] != 'chamber' or (e['iso'], e['n']) in SUSP: continue
        h = e['iso'] + '|' + e['n']; rec = HOUSES.get(h) or {'a': '', 'e': '', 'g': [], 'o': []}; add = []
        chief = [p['n'] for ch in CH.get(e['iso'], []) if ch['n'] == e['n'] for p in ch['speakers'] if p['n']]
        has = lambda rx: any(rx.search(r[0]) for r in rec['o'])
        own = OX.get('sites', {}).get(h)
        if own:
            new_dep = any(DEPUTY.search(r[0]) for r in own['o']); keep = [r for r in own['o'] if DEPUTY.search(r[0]) or not has(LEADS)]
            if new_dep: rec['o'] = [r for r in rec['o'] if not DEPUTY.search(r[0]) or LEADS.search(r[0])]
            if keep: add.append({'s': own['s'], 'u': own['u'], 'e': own['read'], 'o': [[a, n, p] for a, n, p in keep]})
        x = HAND.get(h)        # names confirmed by hand where nothing can be re-read: they lapse at the end of the term
        if x and x['end'] >= datetime.date.today().isoformat() and not has(DEPUTY) and not any(DEPUTY.search(r[0]) for y in add for r in y['o']):
            add.append({'s': x['s'], 'u': x['u'], 'e': x['e'], 'h': 1, 'o': [[a, spelled(n, e['iso']), p] for a, n, p in x['o']]}); hcount['added_hand'] += 1
        elif x and x['end'] < datetime.date.today().isoformat(): print('  deputy speakers to look up again:', h)
        if not has(DEPUTY) and not any(DEPUTY.search(r[0]) for x in add for r in x['o']):
            heads = [toks(n) for n in chief + ([r[1] for r in rec['o'][:1]])]
            for t in OT.get(h, []):
                x = OX.get('wiki', {}).get(t)
                if not x or not x['o'] or x['edited'] < year_ago: continue
                hs = toks(' '.join(x['heads']))
                if heads and not any(len(k & hs) >= min(2, len(k)) for k in heads if k): continue
                o = [[a, spelled(n, e['iso']), p] for a, n, p in x['o'] if not any(toks(n) == k for k in heads)]
                if o: add.append({'s': 'Wikipedia', 'l': t.split('|')[0], 'u': 'https://%s.wikipedia.org/wiki/%s' % (t.split('|')[0], up.quote(t.split('|', 1)[1].replace(' ', '_'))), 'e': x['edited'], 'o': o}); break
        if not add: continue
        rec['x'] = add; HOUSES[h] = rec
        if e.get('q'): HOUSES[e['q']] = rec
        hcount['added_houses'] += 1
        for x in add:
            for post, n, party in x['o']:
                hcount['added_deputies' if DEPUTY.search(post) else 'added_leaders'] += 1; hcount['officers_nat'] += 1
                if not any(toks(n) == toks(c) for c in chief): people.append([n, e['iso'], post + ', ' + e['n']])
    nat = [HOUSES.get(e['iso'] + '|' + e['n']) for e in E if e['k'] == 'chamber']; every = lambda r: [y for y in r['o'] + [z for x in r.get('x', []) for z in x['o']]] if r else []
    hcount['deputy_houses'] = sum(any(DEPUTY.search(y[0]) for y in every(r)) for r in nat); hcount['leader_houses'] = sum(any(LEADS.search(y[0]) for y in every(r)) for r in nat)
    print('deputy speakers and group leaders:', {k: v for k, v in hcount.items() if k.startswith(('added', 'deputy', 'leader'))}, 'of', len(nat))
world = {'C': {iso: {'n': c['n'], 'cap': c.get('cap', ''), 'll': c.get('ll'), 'par': c.get('par'), 'sum': c['sum'], 'pop': c.get('pop', 0), 'ch': [{k: ch.get(k) for k in ('n', 'kind', 'seats', 'sitting', 'committees', 'groups', 'staff', 'suspended')} for ch in CH.get(iso, [])]} for iso, c in C.items() if c.get('sum')},
         'E': E, 'counts': dict(kc), 'placed': len(placed), 'unplaced': len(unplaced), 'local': len(LOCAL) + sum(LAWBY.values()), 'local_law': sum(LAWBY.values()), 'local_iso': len(LAWBY), 'members': allmembers, 'weekly': weekly, 'people': len(people),
         'off_holders': sum(offc.values()), 'off_top': max(offc.items(), key=lambda kv: kv[1]),
         'first': FIRST, 'boxes': dict(hcount),
         'official': OFFICIAL, 'replaced': replaced, 'posts': sum(len(v) for v in POSTS.values()), 'posts_held': sum(1 for v in POSTS.values() for p in v if p[2]), 'locallaw': len(LOCALLAW),
         'left_out': {'nolevel': len(nolevel), 'nocountry': dict(collections.Counter(e['k'] for e in nocountry)), 'dup_national': len(dup_nat)},
         'local_by': dict((collections.Counter(l[1] for l in LOCAL) + LAWBY).most_common())}
json.dump(world, open(os.path.join(HERE, 'data', 'world.json'), 'w'), ensure_ascii=False, separators=(',', ':'))
json.dump(LOCAL, open(os.path.join(OUTDIR, 'councils.json'), 'w'), ensure_ascii=False, separators=(',', ':'))
json.dump(HOUSES, open(os.path.join(OUTDIR, 'houses.json'), 'w'), ensure_ascii=False, separators=(',', ':'))
json.dump(LAWC, open(os.path.join(OUTDIR, 'councils_law.json'), 'w'), ensure_ascii=False, separators=(',', ':'))
people.sort(key=lambda p: (norm(p[0]), p[1]))
json.dump(people, open(os.path.join(OUTDIR, 'people.json'), 'w'), ensure_ascii=False, separators=(',', ':'))
print('bodies', len(E), dict(kc)); print('placed', len(placed), 'unplaced', len(unplaced), 'local councils', len(LOCAL), 'members', allmembers, 'people index', len(people), 'countries', stats['countries'])
print('chambers placed by', collections.Counter(e['how'] for e in E if e['k'] == 'chamber'))
