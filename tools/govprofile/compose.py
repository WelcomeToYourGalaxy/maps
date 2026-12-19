"""Compose per-country government descriptions from the joined sources.

Reads src/features.json, src/cp/topics_by_cons.json and the hand file, writes
govprofile.json. Every sentence is built from a recorded fact: the World
Factbook field, the constitution's own tagged clause, or the hand file (which
names its own source per country).
"""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
CACHE = os.environ.get('GOVPROFILE_CACHE', os.path.join(HERE, '.cache'))
import json, re, sys

F = json.load(open(os.path.join(CACHE,'features.json')))
D = json.load(open(os.path.join(CACHE,'cp/topics_by_cons.json')))
HAND = json.load(open(sys.argv[1])) if len(sys.argv) > 1 else {}
sys.path.insert(0, HERE)
from clause_reads import R as READ   # clauses read one by one; they override the automatic tags

# ---------------------------------------------------------------- titles
VOC = set('''president prime minister king queen emir amir sultan supreme leader premier chancellor
federal grand duke prince princess governor-general governor general chairman chairperson chair of the
state council executive chief captains regent co-prince crown and acting interim transitional transition
taoiseach head government pope minister-president vice sovereign commander-in-chief commission
presidency affairs secretary foreign political co-vice minister-president emperor captain'''.split())
RANKS = {'sr.', 'gen.', 'col.', 'capt.', 'lt.', 'dr.', 'sir', 'maj.', 'brig.', 'gen'}

def title_of(t):
    t = re.split(r'\(since|;|,', t or '')[0].strip()
    out = []
    for w in t.split():
        lw = w.lower()
        if lw in RANKS:
            break
        if lw in VOC or lw.strip('.') in VOC:
            out.append(w)
            continue
        break
    while out and out[-1].lower() in ('and', 'of', 'the'):
        out.pop()
    return ' '.join(out)

def plain_title(tt):
    tt = re.sub(r'\b(Acting|Interim|Transition|Transitional)\s+', '', tt or '')
    return tt.strip()

# ---------------------------------------------------------------- seats
def seats_phrase(s):
    """'151 (all appointed)' -> (151, 'all appointed')"""
    m = re.match(r'\s*(\d+)\s*(?:\((.*)\))?', s or '')
    if not m:
        return None, ''
    n = int(m.group(1)); how = (m.group(2) or '').strip()
    h = how.lower()
    if not h:
        return n, ''
    if h in ('all directly elected', 'directly elected'):
        return n, 'all elected directly by voters'
    if h == 'all appointed':
        return n, 'all appointed rather than elected'
    if h == 'all indirectly elected':
        return n, 'all chosen by other elected bodies rather than by voters directly'
    parts = []
    for seg in re.split(r';', how):
        seg = seg.strip()
        m2 = re.match(r'(\d+)\s+(directly elected|indirectly elected|appointed|elected|ex officio.*|nominated.*)', seg)
        if not m2:
            return n, ''
        k = m2.group(2)
        k = {'directly elected': 'elected directly by voters', 'indirectly elected': 'chosen by other elected bodies',
             'appointed': 'appointed', 'elected': 'elected'}.get(k, k)
        parts.append(m2.group(1) + ' ' + k)
    return n, ', '.join(parts[:-1]) + (' and ' if len(parts) > 1 else '') + parts[-1]

def seat_kind(s):
    h = (s or '').lower()
    if 'all appointed' in h: return 'appointed'
    if 'all indirectly' in h: return 'indirect'
    if 'all directly' in h or re.search(r'\(directly elected\)', h): return 'elected'
    if 'appointed' in h and 'elected' in h: return 'mixed'
    if 'indirectly' in h and 'directly' in h: return 'mixed-elected'
    return ''

# ---------------------------------------------------------------- selection
def body(x):
    x = x.lower()
    if 'electoral college' in x: return 'an electoral college'
    if re.search(r'parliament|assembly|congress|legislat|chambers|houses|diet|majles|majlis|council|storting|riigikogu|seimas|saeima|sejm|althingi|knesset|maneaba|fono|sabha', x):
        return 'the legislature'
    return ''
def cos_selection(e):
    e = (e or '').lower()
    if 'monarchy is hereditary' in e or e.startswith('none; the monarchy'): return 'inherits the post'
    m = re.search(r'president(?: and (?:the |two |first and second )?vice[ -]presidents?)?(?: is| are)? directly elected', e)
    if m: return 'is elected by voters'
    m = re.search(r'president(?: and (?:the )?vice[ -]presidents?)? (?:is |are )?(?:indirectly )?elected by (?:the |an |a )?([a-z\' ]+?)(?: for| from|;|,|\.|$)', e)
    if m and body(m.group(1)): return 'is chosen by ' + body(m.group(1))
    return ''

def hog_selection(e):
    e = (e or '').lower()
    if re.search(r'leader of the (majority|largest) party', e) or 'majority coalition usually becomes' in e:
        return 'is usually the leader of the largest party or coalition in the legislature'
    m = re.search(r'prime minister (?:is )?(?:indirectly )?elected by (?:the |an |a )?([a-z\' ]+?)(?: for| from|;|,|\.|$)', e)
    if m and body(m.group(1)): return 'is elected by ' + body(m.group(1))
    m = re.search(r'prime minister (?:nominated|appointed|designated) by the (president|monarch|king|governor[- ]general)', e)
    if m: return 'is appointed by the ' + m.group(1)
    return ''

# ---------------------------------------------------------------- courts
def courts(c):
    items = [x.strip() for x in re.split(r';', c or '') if x.strip()]
    names = []
    for x in items:
        nm = re.split(r'\(', x)[0].strip()
        nm = re.sub(r'\s+or\s+.*$', '', nm).strip()
        nm = re.sub(r'\s*-\s*suspended.*$', '', nm)
        nm = re.sub(r'^the\s+', '', nm)
        if not nm[:1].isupper() or re.search(r'\bis the\b|\bnote\b|\bjudges\b|\bserve\b', nm, re.I):
            continue
        if 3 < len(nm) < 70 and re.search(r'court|council|tribunal|chamber|bench', nm, re.I):
            names.append(nm)
    return names

def first_admin(a):
    a = re.split(r';', a or '')[0]
    a = re.sub(r'\([^)]*\)', '', a)
    a = re.sub(r'\([^)]*$', '', a)          # a bracket the source left open
    a = a.split(':')[0]                     # "... provinces: Anhui, ..." starts the list
    w = a.split()
    for k in (3, 2, 1):                      # "... rural municipalities urban municipalities" -> drop the list label
        if len(w) > k + 1 and not w[-k][:1].isdigit():
            tail = ' '.join(w[-k:]); head = ' '.join(w[:-k])
            if tail in head:
                a = head; break
    a = a.replace('*', '')
    a = re.sub(r'\s+([,.])', r'\1', a)
    a = re.sub(r'\s+', ' ', a).strip().rstrip(',')
    if not re.match(r'^\d', a):
        return ''
    return a

# ---------------------------------------------------------------- constitution evidence
def cons_link(cid):
    return 'https://www.constituteproject.org/constitution/' + cid + '?lang=en' if cid else ''

def art(p):
    h = (p.get('h') or '').strip()
    return h if re.match(r'^(Article|Art\.|Section|Sec\.|Chapter|§)', h) else ''

NOVETO = {'ETH','KIR','SVN','CYP','AUS','NOR','ISL'}
FRAC_OK = {'ARG','CHL','CRI','DZA','EGY','USA','UZB','COL','DOM','GTM','HND','PAN','PLW','PRY','MOZ','AGO','CZE','BEN','COD','ALB','SLV','LBN'}
FRAC = r'(two[- ]thirds|three[- ]fifths|three[- ]quarters|three[- ]fourths|absolute majority|majority of (?:the )?(?:total|all)[a-z ]*members|2/3|3/5)'
def override_rule(t):
    ps = t.get('override', [])
    for p in ps:
        m = re.search(FRAC, p['t'], re.I)
        if m:
            fr = m.group(1).lower().replace('-', ' ').replace('2/3', 'two thirds').replace('3/5', 'three fifths')
            fr = fr.replace('three fourths', 'three quarters')
            return fr, art(p)
    return (None, art(ps[0])) if ps else (None, '')

# The page writes "passing it again with " + this phrase.
LEGACY_OVR = {'CZE': 'a majority of all deputies', 'LBN': 'a majority of all members', 'BEN': 'a majority of all members',
              'COD': 'a majority of all members of each chamber', 'COL': 'a majority of all members of both chambers',
              'PRY': 'a majority in each chamber', 'ALB': 'a majority of all members',
              'KAZ': 'a two-thirds vote of all members (three quarters for a constitutional law)'}
def ovr_phrase(iso, fr):
    if not fr: return None
    if iso in LEGACY_OVR: return LEGACY_OVR[iso]
    if fr.startswith(('a ', 'an ', 'the ')): return fr
    return {'two thirds': 'a two-thirds vote', 'three fifths': 'a three-fifths vote',
            'three quarters': 'a three-quarters vote'}.get(fr, fr)

def veto_reading(r, t):
    """(has veto, override phrase, who holds it, replacement sentence, article) for one country."""
    iso = r['iso3']; rd = READ.get(iso, {})
    veto = rd['veto'] if 'veto' in rd else ('override' in t and iso not in NOVETO)
    if 'ovr' in rd: ovr = rd['ovr']
    else:
        fr, _ = override_rule(t)
        ovr = ovr_phrase(iso, fr) if iso in FRAC_OK else None
    return veto, ovr, rd.get('vby'), rd.get('vtext'), rd.get('vart') or override_rule(t)[1]

def initiative(t, iso=None):
    rd = READ.get(iso, {}) if iso else {}
    if rd.get('ini') is True: return (rd.get('inin', ''), rd.get('iart', ''), '')
    if rd.get('ini') is False: return None
    return initiative_auto(t)

def initiative_auto(t):
    ps = t.get('initiat', [])
    best = None
    for p in ps:
        s = p['t']
        if not re.search(r'citizen|voter|elector|people|signature', s, re.I):
            continue
        m = re.search(r'(\d{1,3}(?:[ ,.]\d{3})+|\d+(?:\.\d+)?\s*(?:%|per ?cent|percent)|\d{3,})\s*(?:thousand\s+)?'
                      r'(?:per ?cent\s+of\s+(?:the\s+)?(?:registered\s+)?|of\s+(?:the\s+)?)?'
                      r'(citizens|voters|electors|signatures|registered voters|eligible voters)', s, re.I)
        if m and not best:
            best = (m.group(0).strip(), art(p), s[:200])
        elif not best:
            best = ('', art(p), s[:200])
    return best


# ---------------------------------------------------------------- memberships (official rosters)
CE = set('ALB AND ARM AUT AZE BEL BIH BGR HRV CYP CZE DNK EST FIN FRA GEO DEU GRC HUN ISL IRL ITA LVA LIE LTU LUX MLT MDA MCO MNE NLD MKD NOR POL PRT ROU SMR SRB SVK SVN ESP SWE CHE TUR UKR GBR'.split())
EU = set('AUT BEL BGR HRV CYP CZE DNK EST FIN FRA DEU GRC HUN IRL ITA LVA LTU LUX MLT NLD POL PRT ROU SVK SVN ESP SWE'.split())
OECD = set('AUS AUT BEL CAN CHL COL CRI CZE DNK EST FIN FRA DEU GRC HUN ISL IRL ISR ITA JPN KOR LVA LTU LUX MEX NLD NZL NOR POL PRT SVK SVN ESP SWE CHE TUR GBR USA'.split())
NCP_ONLY = set('ARG BRA BGR HRV EGY JOR KAZ MAR PER ROU TUN UKR URY'.split())
IACHR = set('ATG ARG BHS BRB BLZ BOL BRA CAN CHL COL CRI DMA DOM ECU SLV GRD GTM GUY HTI HND JAM MEX PAN PRY PER KNA LCA VCT SUR TTO USA URY'.split())
ECOWAS = set('BEN CPV CIV GMB GHA GIN GNB LBR NGA SEN SLE TGO'.split())
EAC = set('KEN UGA TZA RWA BDI SSD COD SOM'.split())
NON_UN = set('XKS TWN PSE VAT COK NIU ABW CUW SXM'.split())
def io_full(r):
    full = set()
    for it in re.split(r',\s*(?![^()]*\))', r.get('io') or ''):
        m = re.match(r'^([A-Za-z0-9\-\. ]+?)\s*(?:\((.*)\))?$', it.strip())
        if not m: continue
        note = (m.group(2) or '').lower()
        if note and not re.search(r'nonregional member|national committees|ngos', note): continue
        full.add(m.group(1).strip())
    return full
BANKS = [('IBRD', 'World Bank (Inspection Panel)'), ('AfDB', 'African Development Bank (Independent Recourse Mechanism)'),
         ('ADB', 'Asian Development Bank (Accountability Mechanism)'), ('IADB', 'Inter-American Development Bank (MICI)'),
         ('EBRD', 'European Bank for Reconstruction and Development (Independent Project Accountability Mechanism)')]
AFRICA = None
def memberships(r):
    global AFRICA
    if AFRICA is None:
        J = json.load(open(os.path.join(CACHE,'joined.json')))
        AFRICA = {k for k, v in J.items() if v.get('fb') and '/africa/' in v['fb']} | {'EGY'}
    iso = r['iso3']; full = io_full(r)
    return {'ce': iso in CE, 'eu': iso in EU, 'oecd': iso in OECD, 'ncp': iso in OECD or iso in NCP_ONLY,
            'iachr': iso in IACHR, 'au': iso in AFRICA, 'ecowas': iso in ECOWAS, 'eac': iso in EAC,
            'un': iso not in NON_UN, 'ilo': 'ILO' in full,
            'banks': [nm for k, nm in BANKS if k in full and not (k == 'IBRD' and iso in OECD and iso not in ('CHL','COL','CRI','MEX','TUR'))]}

# ---------------------------------------------------------------- systems
THE = {'USA','GBR','NLD','PHL','BHS','GMB','DOM','CAF','COD','COG','MHL','SLB','COM','MDV','SYC','ARE','FSM'}
NAMEFIX = {'COD':'Democratic Republic of the Congo','COG':'Republic of the Congo','DOM':'Dominican Republic',
  'CAF':'Central African Republic','FSM':'Federated States of Micronesia','CZE':'Czechia','CHN':'China','AGO':'Angola',
  'NLD':'Netherlands','PRK':'North Korea','KOR':'South Korea','GMB':'Gambia','BHS':'Bahamas'}
def disp(r):
    n = NAMEFIX.get(r['iso3']) or r.get('short') or r['name']
    if not n or n.lower() == 'none' or not n[:1].isupper(): n = r['name']
    return ('the ' + n) if r['iso3'] in THE and not n.lower().startswith('the ') else n
def cap(x): return x[:1].upper() + x[1:] if x else x
def system_sentence(r):
    g = r['govtype'].lower(); n = cap(disp(r))
    cos = plain_title(title_of(r['cos'])); hog = plain_title(title_of(r['hog']))
    same = r['cos'].split('(')[0].strip() == r['hog'].split('(')[0].strip() and r['cos']
    realm = (r['iso3'] != 'GBR') and 'republic' not in g and ('commonwealth realm' in g or 'represented by governor' in r['cos'].lower())
    fed = ('federal' in g or 'federation' in g)
    if realm:
        s = (n + ' is a parliamentary democracy whose head of state is the British monarch, '
             'represented here by a Governor-General. The government is formed from the legislature and '
             'depends on its support, and it is led by the ' + (hog or 'Prime Minister') + '.')
    elif 'semi-presidential' in g:
        s = (n + ' is a semi-presidential republic: an elected president shares executive power with a '
             + (hog.lower() if hog else 'prime minister') + ', who needs the backing of the legislature to stay in office.')
    elif 'presidential' in g or 'constitutional federal republic' in g:
        if same and cos_selection(r['elect']) == 'is chosen by the legislature':
            s = (n + ' is a republic in which the legislature elects the president, who is head of state and also leads the government.')
        elif same:
            s = (n + ' is a presidential republic: the president is head of state and also leads the government, '
                 'and is chosen separately from the legislature, so each can check the other.')
        else:
            s = (n + ' is a presidential republic: the president holds executive power and is chosen separately '
                 'from the legislature, and a ' + (hog.lower() if hog else 'prime minister') +
                 ' runs the government day to day.')
    elif ('parliamentary' in g and 'monarchy' in g) or ('monarchy' in g and 'constitutional' in g):
        s = (n + ' is a constitutional monarchy with a parliamentary government: the ' + (cos or 'monarch').lower() +
             ' is head of state, and the government, led by the ' + (hog or 'Prime Minister') +
             ', is formed from the legislature and depends on its support.')
    elif 'parliamentary' in g or 'republic' in g:
        if same and cos.lower().startswith('president'):
            s = (n + ' is a parliamentary republic in which the legislature elects the president, who is both '
                 'head of state and head of the government.')
        else:
            s = (n + ' is a parliamentary republic: the government is formed from the legislature and depends on '
                 'its support, and it is led by the ' + (hog or 'Prime Minister') + '. The ' +
                 (cos.lower() if cos else 'president') + ' is head of state, with a mostly formal role.')
    else:
        return ''
    if fed:
        a = first_admin(r['admin'])
        if len(a) > 45: a = ''
        s += (' It is federal: its ' + re.sub(r'^\d+\s+', '', a) if a else ' It is federal: its regions') + \
             ' have governments and law-making powers of their own.'
    return s

UPPER = json.load(open(os.path.join(HERE,'upper_houses.json')))

def clean_leg(nm):
    nm = re.split(r'\s\(', nm or '')[0].strip()
    if re.match(r'^L[ée]gislature nationale', nm): nm = 'National Legislature'
    if ' - ' in nm:
        parts = [x.strip() for x in nm.split(' - ')]
        eng = [x for x in parts if re.search(r'Parliament|Assembly|Congress|Council', x)]
        nm = eng[0] if eng else parts[0]
    if re.match(r'^Parlement de ', nm): nm = 'Parliament'
    nm = re.sub(r'^The\s+', '', nm)
    return nm
def legislature_sentence(r):
    nm = clean_leg(r['legname'])
    st = r['legstruct']
    if not nm and not r['parline']:
        return '', nm
    if st == 'unicameral':
        n, how = seats_phrase(r['seats'])
        s = 'Laws are passed by the ' + nm + ', a single chamber'
        if n: s += ' of ' + str(n) + ' members'
        if how: s += ', ' + how
        return s + '.', nm
    if st == 'bicameral':
        ch = [dict(c, name=re.sub(r'^The\s+', '', c['name'])) for c in r['parline'] if c.get('name')]
        if len(ch) >= 2:
            a, b = ch[0], ch[1]
            fa = 'the ' + a['name'] + (' (' + str(a['seats']) + ' members)' if a.get('seats') else '')
            fb = 'the ' + b['name'] + (' (' + str(b['seats']) + ' members)' if b.get('seats') else '')
            s = 'Laws are passed by the ' + (nm or 'legislature') + ', which has two chambers: ' + fa + ' and ' + fb + '.'
            up = UPPER.get(r['iso3'])
            if up:
                s += ' Members of the ' + a['name'] + ' are elected by voters; ' + up['p'].replace('{U}', b['name']) + '.'
            return s, nm
        return 'Laws are passed by the ' + (nm or 'legislature') + ', which has two chambers.', nm
    return '', nm

def lawmaking_sentence(r, t, legnm, cls):
    cos = plain_title(title_of(r['cos'])) or 'head of state'
    out = []
    if READ.get(r['iso3'], {}).get('vby') == 'hog':
        out.append('A bill becomes law once the legislature has passed it and the head of government has signed it.')
    elif cls in ('parl', 'realm', 'parl-mon'):
        out.append('Most bills that pass are introduced by the government, because it commands a majority in the '
                   'legislature; a bill becomes law once the legislature has passed it and the head of state has '
                   'formally signed it.')
    else:
        out.append('A bill becomes law once the legislature has passed it and the ' + cos.lower() + ' has signed it.')
    fr, a = override_rule(t)
    veto, ovr, vby, vtext, vart = veto_reading(r, t)
    if veto and cls not in ('realm', 'parl-mon'):
        who = cos.lower()
        if vby == 'hog': who = (plain_title(title_of(r['hog'])) or 'head of government').lower()
        if vtext: out.append(vtext)
        else:
            out.append('The ' + who + ' can send a bill back instead of signing it (a veto), and the legislature can '
                       'overturn that by passing the bill again' + (' with ' + ovr if ovr else '') + '.')
    ini = initiative(t, r['iso3'])
    itext = READ.get(r['iso3'], {}).get('itext')
    if ini and itext:
        out.append(itext)
    elif ini:
        if ini[0]:
            out.append('Citizens can also put a proposal to the legislature themselves, with ' + ini[0] + '.')
        else:
            out.append('The constitution also lets citizens put a proposal forward themselves.')
    return ' '.join(out), {'override': ovr, 'override_art': vart, 'initiative': ini, 'veto': veto, 'vby': vby, 'vtext': vtext}

def exec_sentence(r):
    cos = plain_title(title_of(r['cos'])) or ('head of state' if r['cos'] else ''); hog = plain_title(title_of(r['hog']))
    if not hog and r['hog'] and 'semi-presidential' in r['govtype'].lower(): hog = 'Prime Minister'
    same = r['cos'].split('(')[0].strip() == r['hog'].split('(')[0].strip()
    cs = cos_selection(r['elect']); hs = hog_selection(r['elect'])
    if not cos:
        return ''
    if cos == 'head of state' and not same:
        return ('The head of state is chosen by the legislature. ' if 'legislative assembly' in (r['elect'] or '').lower() else '') + \
            ('The ' + hog.lower() + ' leads the government' + (' and ' + hs if hs else '') + '.' if hog else '')
    if same:
        return 'The ' + cos.lower() + (' ' + cs + ',' if cs else '') + ' leads the government and appoints the ministers who run its departments.'
    mon = 'inherits' in cs
    s = '' if mon else ('The ' + cos.lower() + ' is head of state' + (' and ' + cs if cs else '') + '.')
    if hog:
        s += ' The ' + hog.lower() + ' leads the government' + (' and ' + hs if hs else '') + '.'
    return s.strip()

def court_sentence(r, t):
    names = courts(r['court'])
    if not names:
        return ''
    con = [x for x in names if re.search(r'constitutional', x, re.I)]
    top = names[:2]
    if len(top) == 1:
        s = 'At the top of the courts is the ' + top[0] + '.'
    else:
        s = 'At the top of the courts are the ' + top[0] + ' and the ' + top[1] + '.'
    if 'uncon' in t:
        if con:
            s += ' The ' + con[0] + ' can set aside laws that break the constitution.'
        else:
            s += ' The courts can set aside laws that break the constitution.'
    return s

# ---------------------------------------------------------------- regional and local heads (round thirty-six)
SUB = json.load(open(os.path.join(HERE, 'subnational.json')))
sys.path.insert(0, HERE)
from sub_hand import SUB_HAND   # round thirty-seven: hand readings, applied over V-Dem
def sub_facts(iso, cls):
    """{'reg','loc','rg','lg'} from V-Dem, or None where the page should say nothing:
    countries V-Dem does not cover, and military rule unless a hand reading says what happened.
    A SUB_HAND entry wins over both and carries its own sentence ('text')."""
    h = SUB_HAND.get(iso)
    if h:
        sf = {k: h[k] for k in ('rg', 'reg', 'lg', 'loc') if h.get(k) is not None}
        sf['text'] = h['text']
        return sf
    v = SUB['c'].get(iso)
    if not v: return None
    if cls == 'mil' and not v.get('hand'): return None
    # One-party states: V-Dem codes their single-list councils inconsistently (Vietnam and North Korea
    # "elected" at both levels, China at neither), and the hand texts already describe them.
    if cls == 'party': return None
    sf = {k: v[k] for k in ('rg', 'reg', 'lg', 'loc') if v.get(k) is not None}
    if iso in HAND_SAYS_REG: sf.pop('reg', None); sf['rg'] = None
    return sf

# The hand-written "Below" sentence already says how these countries' regional heads are chosen.
HAND_SAYS_REG = {'KAZ', 'SAU', 'AFG'}

def sub_sentence(sf, party=None):
    if not sf: return ''
    if sf.get('text'): return sf['text']
    R0 = 'run by appointed officials; no office at that level is elected'
    out = []
    reg = sf.get('reg') if sf.get('rg') == 1 else None
    loc = sf.get('loc') if sf.get('lg') == 1 else None
    # V-Dem's "no regional government" is not shown: countries it codes that way still have regions with
    # councils of their own (New Zealand's regional councils, Nicaragua's autonomous regions).
    if reg is not None and reg == loc:
        out.append({0: 'Regional and local governments are run by appointed officials; none of their offices is elected.',
                    2: 'Regional and local councils are elected, but the heads of regional and local governments are appointed, not elected.',
                    5: 'Regional and local councils are elected, and so are the heads of regional and local governments, either by voters or by the council.'}.get(reg, ''))
    else:
        if reg is not None:
            out.append({0: 'Regional governments are ' + R0 + '.',
                        2: 'Regional councils are elected, but the head of each regional government is appointed, not elected.',
                        5: 'Regional councils are elected, and so are the heads of the regional governments, either by voters or by the council.'}.get(reg, ''))
        if loc is not None:
            out.append({0: 'Local governments are ' + R0 + '.',
                        2: 'Local councils are elected, but the head of each local government is appointed, not elected.',
                        5: 'Local councils are elected, and so are mayors and other local heads, either by voters or by the council.'}.get(loc, ''))
    if party and ((reg or 0) > 0 or (loc or 0) > 0):
        out.append('Candidates are approved through the ' + party + '.')
    return ' '.join(x for x in out if x)

def below_sentence(r, t):
    a = first_admin(r['admin'])
    if not a:
        return ''
    s = 'Below the national government, the country is divided into ' + a + '.'
    return s

def classify(r):
    g = r['govtype'].lower()
    if r['iso3'] == 'GBR': return 'parl-mon'
    if 'constitutional federal republic' in g: return 'pres'
    if 'commonwealth realm' in g and 'republic' not in g or 'represented by governor' in r['cos'].lower(): return 'realm'
    if 'semi-presidential' in g: return 'semi'
    if 'presidential' in g: return 'pres'
    if 'monarchy' in g: return 'parl-mon'
    if 'parliamentary' in g or 'republic' in g: return 'parl'
    return 'other'

def facts(r, t, cls, extra):
    sk = seat_kind(r['seats'])
    parties = r['parties'].lower()
    f = {'cls': cls,
         'legislature': sk or ('elected' if r['legstruct'] == 'bicameral' else ''),
         'parties': 'none' if re.match(r'^(none|note: (organized )?political parties are (banned|prohibited)|political parties are banned)', parties) else 'multi',
         'veto': extra.get('veto'), 'override': extra.get('override'), 'vart': extra.get('override_art') or None,
         'vby': extra.get('vby'), 'vtext': extra.get('vtext'),
         'initiative': bool(extra.get('initiative')), 'referendum': 'referen' in t,
         'review': 'uncon' in t, 'ombud': 'ombuds' in t, 'petition': 'petition' in t,
         'mem': memberships(r), 'ini': (extra.get('initiative') or [None])[0], 'ini_art': (extra.get('initiative') or [None, None])[1],
         'municipal': 'mun' in t, 'pr_only': bool(re.search(r'proportional', r.get('electoral', '') or '') and not re.search(r'plurality|majority|mixed', r.get('electoral', '') or '')),
         }
    return f

def ev(t, key):
    out = []
    for p in t.get(key, [])[:2]:
        a = art(p)
        out.append({'a': a, 't': p['t'][:400]})
    return out

def compose(iso, r):
    t = (D.get(r['cons']) or {}).get('topics', {}) if r['cons'] else {}
    cls = classify(r)
    sys_s = system_sentence(r)
    leg_s, legnm = legislature_sentence(r)
    law_s, extra = lawmaking_sentence(r, t, legnm, cls)
    exe_s = exec_sentence(r)
    cou_s = court_sentence(r, t)
    bel_s = below_sentence(r, t)
    rec = {'name': r['name'], 'disp': disp(r), 'q': r['q'], 'iso2': r['iso2'],
           'cls': cls, 'leg': legnm, 'cos': plain_title(title_of(r['cos'])), 'hog': plain_title(title_of(r['hog'])),
           'parts': [x for x in [sys_s, leg_s, law_s, exe_s, cou_s, bel_s] if x],
           'facts': facts(r, t, cls, extra),
           'ev': {k: ev(t, k) for k in ('legapp', 'override', 'initiat', 'uncon', 'ombuds', 'petition', 'mun') if t.get(k)},
           'src': [{'l': 'CIA World Factbook (public domain), Government section', 'u': 'https://github.com/factbook/factbook.json'}]}
    if r['cons']:
        rec['src'].append({'l': 'Constitution: ' + (r.get('cons_title') or r['cons']) + ', via the Constitute Project',
                           'u': cons_link(r['cons'])})
    h = HAND.get(iso) or {}
    if h.get('rename'):
        for a, b in h['rename'].items():
            rec['parts'] = [x.replace('the ' + a, 'the ' + b) for x in rec['parts']]
    if h.get('courts'):
        rec['parts'] = [h['courts'] if x.startswith('At the top of the courts') else x for x in rec['parts']]
        rec['parts'] = [x for x in rec['parts'] if not x.startswith('The courts can strike') ]
    if h.get('sys'):
        h['sys'] = h['sys'].replace('{N}', cap(rec['disp']))
        rec['parts'] = [h['sys']] + [x for x in rec['parts'][1:] if not re.match(r'^The (vice president|president|prime minister|president of council|chairman|head of state) (is|leads)', x)]
    if h.get('add'):
        rec['parts'] = [x + ' ' + h['add'] if x.startswith(('Most bills', 'A bill becomes')) else x for x in rec['parts']]
    if h.get('below'):
        rec['parts'] = [x for x in rec['parts'] if not x.startswith('Below the national')] + [h['below']]
    if h.get('legsent'):
        rec['parts'] = [h['legsent'] if x.startswith('Laws are passed') else x for x in rec['parts']]
    if h.get('parts'):
        rec['parts'] = h['parts']; rec['hand'] = True
    if h.get('cls'):
        rec['cls'] = h['cls']; rec['facts']['cls'] = h['cls']
    for k, v in (h.get('facts_hand') or {}).items():
        if k == 'ch': rec['ch'] = v; continue
        if k == 'leg': rec['leg'] = v; continue   # the legislature's name, where the Factbook's is out of date
        rec['facts'][k] = v
    for x in h.get('src_extra') or []:
        rec['src'].append(x)
    rd = READ.get(iso, {}); f = rec['facts']
    if rd.get('src') and rd['src'] not in rec['src']: rec['src'].append(rd['src'])
    if 'veto' in rd: f['veto'] = rd['veto']
    if 'ovr' in rd: f['override'] = rd['ovr']
    elif f.get('override'): f['override'] = ovr_phrase(iso, f['override'])
    for k, fk in (('vart', 'vart'), ('vby', 'vby'), ('vtext', 'vtext')):
        if rd.get(k): f[fk] = rd[k]
    if rd.get('ini') is True: f.update(initiative=True, ini=rd.get('inin'), ini_art=rd.get('iart'))
    if rd.get('ini') is False: f.update(initiative=False, ini=None, ini_art=None)
    if rd.get('itext'): f.update(itext=rd['itext'], ini=None)
    for k in ('vby', 'vtext', 'vart', 'itext'):
        if not f.get(k): f.pop(k, None)
    sf = sub_facts(iso, rec['cls'])
    st = sub_sentence(sf, f.get('party') if rec['cls'] == 'party' else None)
    if st:
        f['sub'] = {k: v for k, v in sf.items() if k != 'text'}; f['subtext'] = st
        i = next((n for n, x in enumerate(rec['parts']) if x.startswith('Below the ')), None)
        if i is None: rec['parts'].append(st)
        else: rec['parts'][i] = rec['parts'][i] + ' ' + st
        if iso in SUB_HAND:
            rec['src'].extend(x for x in SUB_HAND[iso]['src'] if x not in rec['src'])
            if iso in SUB['c']:
                src = dict(SUB['src']); src['l'] += ', read against national sources (round thirty-seven)'
                rec['src'].append(src)
        else:
            src = dict(SUB['src'])
            if (SUB['c'].get(iso) or {}).get('hand'): src['l'] += ', corrected by hand'
            rec['src'].append(src)
    return rec

if __name__ == '__main__':
    out = {iso: compose(iso, r) for iso, r in F.items()}
    json.dump(out, open(sys.argv[2] if len(sys.argv) > 2 else os.path.join(CACHE,'govprofile.json'), 'w'),
              ensure_ascii=False, indent=0)
    print(len(out))
