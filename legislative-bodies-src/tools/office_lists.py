#!/usr/bin/env python3
"""National audit offices, ombudsmen and election bodies, from the lists that name one for each country.

  python3 tools/office_lists.py data/office_lists.json

ombudsman  the directory of the International Ombudsman Institute (a PDF it remakes as members change): office, who holds it, address, website
audit      Wikipedia, "Supreme audit institution"
election   International IDEA's Electoral Management Design Database, one page a country; Wikipedia, "Election commission", for the rest

assemble.py adds an office only where the map has none for that country. INTOSAI's own member list is closed to automated readers.
A list that cannot be read keeps the records of the last time it was."""
import html, io, json, os, re, sys, time, urllib.parse as up, urllib.request as ur, urllib.robotparser as rp
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
UA = 'legislature-list-reader/1.0 (weekly public map build)'
ISO = {}
def raw(u):
    for i in range(3):
        try: return ur.urlopen(ur.Request(u, headers={'User-Agent': UA, 'Accept': 'text/html,application/json,application/pdf,*/*'}), timeout=60).read()
        except Exception as e:
            err = e; w = (getattr(e, 'headers', None) or {}).get('Retry-After') or ''
            if getattr(e, 'code', 0) in (403, 404): break
            time.sleep(min(120, int(w) if w.isdigit() else 8))
    raise err
def allowed(u):
    R = rp.RobotFileParser(); s = up.urlsplit(u)
    try: R.parse(raw('https://%s/robots.txt' % s.netloc).decode('utf8', 'replace').splitlines())
    except Exception: return True
    return R.can_fetch(UA, u)
def wikitext(lang, title):
    q = {'action': 'query', 'prop': 'revisions', 'rvprop': 'content', 'rvslots': 'main', 'titles': title, 'redirects': 1, 'format': 'json', 'formatversion': 2}
    return json.loads(raw('https://%s.wikipedia.org/w/api.php?%s' % (lang, up.urlencode(q))))['query']['pages'][0]['revisions'][0]['slots']['main']['content']

def parse_ioi(t):
    """The directory's text: 'Country - Office' (up to three lines), then 'Incumbent:', 'Address:', 'Tel:', 'E-Mail:', 'Website:'."""
    L = [re.sub(r'\s+', ' ', x).strip() for x in t.split('\n')]; L = [x for x in L if x and not re.match(r'page \d+ of \d+$', x)]
    out = []; i0 = L.index('All Regions') + 1; block = []; heads = []; cur = None
    for x in L[i0:]:
        m = re.match(r'(Incumbent|Address|Tel|Fax|E-Mail|Website): ?(.*)$', x)
        if m and m[1] == 'Incumbent':
            if block:
                cur = {'head': ' '.join(block), 'inc': [], 'adr': [], 'web': ''}; out.append(cur); block = []
            if cur is not None and m[2]: cur['inc'].append(m[2])
            now = 'inc'
        elif m:
            now = m[1]
            if m[1] == 'Website' and cur: cur['web'] = m[2]; now = 'end'
        elif cur is not None and now == 'Address': cur['adr'].append(x)
        elif cur is not None and now == 'end' and not cur['web'] and not block and re.match(r'(https?://|www\.)\S+$', x): cur['web'] = x
        elif cur is not None and now == 'end': block.append(x)
        elif cur is None: block.append(x)
        elif now == 'inc' and cur['inc']: cur['inc'][-1] += ' ' + x
    return out

# ---- which offices of the directory are not national, and which are no public office of a country ----
IOI_NAMES = {'Antigua': 'ATG', "Côte d’Ivoir": 'CIV', 'China - Hong Kong': 'HKG', 'China - Macao': 'MAC', 'Korea, Republic of': 'KOR', 'Kosovo*': 'XKX', 'Maroc': 'MAR', 'Slovak Republic': 'SVK', 'Timor Leste': 'TLS', 'Taiwan': 'TWN', 'Turkey': 'TUR',
             'Trinidad & Tobago': 'TTO', 'Turks & Caicos Islands': 'TCA', 'Virgin Islands (British)': 'VGB', 'USA': 'USA', 'United Kingdom': 'GBR', 'Iran': 'IRN', 'Czech Republic': 'CZE', 'Tanzania': 'TZA', 'Moldova': 'MDA', 'Gambia': 'GMB', 'Curaçao': 'CUW',
             'Sint Maarten': 'SXM', 'Aruba': 'ABW', 'Bermuda': 'BMU', 'Cayman Islands': 'CYM', 'Cook Islands': 'COK', 'Faroe Islands': 'FRO', 'Gibraltar': 'GIB', 'Greenland': 'GRL', 'North Macedonia': 'MKD', 'Libya': 'LBY'}
PART = re.compile(r"(?i)provinc|provincia|\bstate of (?!kuwait|qatar|israel)|\bregion|regional|region[ea]\b|\bcity\b|ciudad|municipal|metropolitan|stad\b|flemish|wallonie|bruxelloise|deutschsprachig|\bcounty|alaska|autonom|"
                  r"new south wales|northern territory|south australia|tasmania|victorian|alberta|british columbia|manitoba|new brunswick|newfoundland|northwest territories|nova scotia|ontario|toronto|prince edward|québec|yukon|national de l.élève|"
                  r"san juan|madhya pradesh|emilia|gangwon|seoul|seocho|quintana roo|rotterdam|amsterdam|kashmir|balochistan|pakhtunkhwa|sindh|punjab|andaluz|ararteko|castilla|catalunya|canarias|navarra|valenciana|barcelona|girona|hospitalet|"
                  r"western cape|zurich|bernese|northern ireland|scottish|for wales|for england|schleswig")
NOTOFFICE = re.compile(r'(?i)claims against germany|hydro one|national federation|petitions committee|turkish speaking community')
def person(s):
    s = re.sub(r'\s+', ' ', s).strip(' .,')
    if re.search(r'(?i)vacan|currently|^n/?a$|deputy', s) or len(s) < 5: return ''
    s = re.sub(r'(?i)\s*\((chief|chair|municipal|substantive)[^)]*\)|^acting ombudsman |,? (kc|cbe|gaicd|esq\.?( acting ombudsman)?)(?= |$)|^(((retired )?high court )?(judge|justice)( \(rtd\))?|dr|mr|mtra|hon|adv|colonel|lt gen)\b\.?( \((ret.?d|ret|rtd)\))? ', '', re.sub(r'(?i)^(retired high court judge|colonel \(ret.d\)|lt gen \(ret\)|justice dr\.) ', '', s)).strip(' ,')
    if '(' in s: return ''
    def low(w):
        if not w.isupper() or '.' in w or len(w) < 2: return re.sub(r'^Mc([A-Z]{3,})$', lambda m: 'Mc' + m[1].title(), w)
        return w.lower() if w in ('DE', 'DA', 'DEL', 'VAN', 'DER', 'DI') else '-'.join(p[:1] + p[1:].lower() for p in w.split('-'))
    return ' '.join(map(low, s.split()))
def ioi():
    import pypdf
    u = 'https://www.theioi.org/pdf/all-regions/2'
    if not allowed(u): raise ValueError('closed to automated readers')
    t = '\n\f\n'.join(p.extract_text() for p in pypdf.PdfReader(io.BytesIO(raw(u))).pages)
    return ioi_rows(parse_ioi(t))
def ioi_rows(D):
    out = []; names = sorted(list(IOI_NAMES) + list(ISO), key=len, reverse=True)
    for d in D:
        c = next((n for n in names if d['head'].startswith(n + ' - ')), None)
        if not c or NOTOFFICE.search(d['head']): continue
        iso = IOI_NAMES.get(c) or ISO[c]; n = d['head'][len(c) + 3:].strip()
        n = re.sub(r'(?i)^(la|le) (?=m[eé]dia|d[eé]fen)| - Brazil$|,? argentina$| \(ireland\)$', '', n); n = re.sub(r'^(.*Repúlica.*)$', lambda m: m[1].replace('Repúlica', 'República'), n)
        chief = [p for p in d['inc'] if re.search(r'(?i)\(chief|\(chair', p)]
        web = d['web'].strip(); web = '' if len(web) < 5 else web if web.startswith('http') else 'https://' + web
        out.append({'k': 'ombudsman', 'iso': iso, 'n': n, 'head': '; '.join(x for x in map(person, (chief or d['inc'])[:4]) if x), 'web': web, 'adr': d['adr'][:-1][-3:], 'lvl': 's' if PART.search(d['head'].split(' - ', 1)[1]) else 'n',
                    'src': 'International Ombudsman Institute, directory of members', 'srcu': 'https://www.theioi.org/ioi-members'})
    return out if len(out) > 150 else []

# ---- offices Wikidata has at the wrong level, twice, or that are no public office of the country; assemble.py applies these ----
RAISE = {('audit', i) for i in 'RUS PER PAN NLD MAR GRC KOR'.split()} | {('election', i) for i in 'BLR CRI ROU GBR SLV HND NIC HKG PRI IND LBY'.split()} | {('ombudsman', i) for i in 'KGZ HKG'.split()}
RAISE_N = re.compile(r"(?i)^(accounts chamber of the russian|contralor[ií]a general de la rep[uú]blica|netherlands court of audit|court of audit of morocco|court of audit \(greece\)|board of audit and inspection|national audit office$|federal court of accounts of brazil|"
                     r"office of the comptroller general of colombia|central election commission of belarus|supreme electoral court of costa rica|permanent electoral authority|electoral commission$|tribunal supremo electoral|national electoral council of honduras|supreme electoral council of nicaragua|"
                     r"electoral affairs commission|puerto rico state commission|election commission of india|high national election commission|ombudsman of the kyrgyz|office of the ombudsman$|equality and human rights commission$)")
LOWER = re.compile(r"(?i)^((goa|assam|rajasthan|gujrat|kerala|maharashtra|odisha|uttar pradesh|west bengal|uttarakhand|sikkim|jammu & kashmir)\b.*human rights|state human rights commission tamil|(ontario|manitoba|nova scotia|saskatchewan|british columbia|northwest territories) (human rights|ombudsman)|"
                   r"human rights commission of (salt lake city|austin)|alameda county|san francisco human|court of auditors of the state of|california state auditor|office of the state auditor general, anambra|northern ireland ombudsman|scottish parliamentary|flemish ombudsman|tierschutzombuds)")
DROP = re.compile(r"(?i)^(zoom ghana|comité d'histoire|service actuariel|district audit service|juge électoral|national commission on federal election reform|electoral commission \(united states\)|(district|precinct) election commission$|regional electoral courts$|"
                  r"guatemala human rights commission|islamic human rights|asian human rights|national gay and lesbian|international ombudsman institute|ad hoc commission$|defensor del pueblo en croacia|venezuelan ombudsman|european commission of human rights|"
                  r"scottish legal services ombudsman|office of the legal services ombudsman|local government ombudsman service gov|national social justice and human rights|financial ombudsman service$|banking ombudsman scheme|agency for gender equality|private health insurance ombudsman|ombudsmann der privaten|listener and viewer)")
KEEP = {('GBR', 'Financial Ombudsman Service')}
ABOVE = re.compile(r"(?i)^(european (ombudsman|court of auditors)$|inter-american commission on human|asean intergovernmental|united nations commission on the status)")
def tidy(E):
    out = []; n = [0, 0, 0]
    for e in E:
        if e['k'] in ('audit', 'ombudsman', 'election') and e.get('q'):
            if (DROP.search(e['n']) and (e['iso'], e['n']) not in KEEP) or (e['iso'] == 'USA' and e['n'] == 'Electoral Commission'): n[0] += 1; continue
            if ABOVE.search(e['n']): e['k'] = 'intl'; e['iso'] = ''; e.pop('lvl', 0)
            elif e.get('lvl') == 's' and RAISE_N.search(e['n']): e['lvl'] = 'n'; e['sub'] = ''; n[1] += 1
            elif e.get('lvl') == 'n' and LOWER.search(e['n']): e['lvl'] = 's'; n[2] += 1
        out.append(e)
    print('offices dropped, raised to national, lowered:', n)
    return out
# towns the councils layer has under another spelling, for regional offices
TOWNS = {'ARG': {'san juan': [-31.5375, -68.5364]}, 'BEL': {'bruxelles': [50.8467, 4.3525], 'gent': [51.0536, 3.7253]}, 'ESP': {'sevilla': [37.3886, -5.9953], 'alacant': [38.3453, -0.4831]}, 'ZAF': {'johannesburg': [-26.2044, 28.0456]},
         'USA': {'dayton': [39.7589, -84.1917], 'juneau': [58.3019, -134.4197]}, 'PAK': {'muzaffarabad': [34.37, 73.4711]}, 'KOR': {'seoul': [37.5667, 126.9783]}, 'CAN': {'charlottetown': [46.2383, -63.1311]}, 'MEX': {'ciudad de mexico': [19.4333, -99.1333], 'chetumal': [18.5036, -88.3053]},
         'CMR': {'up station': [5.9631, 10.1591], 'south west region': [4.1527, 9.241]}}

SPECIAL = re.compile(r"(?i)patient|health|data|child|enfant|consumer|discriminat|financ|legal|pension|housing|work|insurance|bank|tax|milit|defen[cs]e|veteran|judiciary|dispute|correction|local gov|immigration|harass|business|entrepreneur|interior|security|service")
def sort_of(n):
    if SPECIAL.search(n) and not re.search('(?i)public service|health service', n): return ''
    if re.search(r"(?i)ombud|defensor|defender|defence of|provedor|m[eé]diat|protection (of|du) citi|protection du citoyen|authorized person|raonador|people.s advocate|parliamentary commissioner|public protector", n): return 'ombudsman'
    return 'rights' if re.search(r"(?i)human rights|droits de l.homme|droits humains|derechos humanos|direitos humanos", n) else ''

# ---- readers of the other lists ----
CODES = {'ALG': 'DZA', 'ANG': 'AGO', 'BAH': 'BHS', 'BAR': 'BRB', 'ROK': 'KOR', 'KOS': 'XKX', 'VAT': 'VAT'}
ALIAS = {'Republic of The Congo (Brazzaville)': 'COG', 'North Macedonia, Republic of': 'MKD', "Lao People's Dem. Republic": 'LAO', "Korea, Dem. People's Republic of": 'PRK', 'Republic of Congo': 'COG', 'Congo': 'COG', 'Republic of the Congo': 'COG', 'Congo, Republic of': 'COG', 'Democratic Republic of Congo': 'COD', 'Democratic Republic of the Congo': 'COD', 'DR Congo': 'COD', 'Congo, Democratic Republic of': 'COD', "Côte d'Ivoire": 'CIV', 'Ivory Coast': 'CIV', 'Cape Verde': 'CPV', 'Cabo Verde': 'CPV', 'Czech Republic': 'CZE', 'Czechia': 'CZE',
         'Türkiye': 'TUR', 'Turkey': 'TUR', 'Great Britain': 'GBR', 'United Kingdom': 'GBR', 'Palestine': 'PSE', 'State of Palestine': 'PSE', 'Republic of Korea': 'KOR', 'South Korea': 'KOR', 'Korea, Republic of': 'KOR', "Korea, Democratic People's Republic of": 'PRK', 'North Korea': 'PRK', 'Timor-Leste': 'TLS', 'Timor Leste': 'TLS', 'East Timor': 'TLS', 'Gambia': 'GMB', 'The Gambia': 'GMB', 'Gambia, The': 'GMB', 'Bahamas': 'BHS', 'The Bahamas': 'BHS',
         'Syria': 'SYR', 'Syrian Arab Republic': 'SYR', 'Iran': 'IRN', 'Iran, Islamic Republic of': 'IRN', 'Laos': 'LAO', "Lao People's Democratic Republic": 'LAO', 'Viet Nam': 'VNM', 'Vietnam': 'VNM', 'Russia': 'RUS', 'Russian Federation': 'RUS', 'Moldova': 'MDA', 'Moldova, Republic of': 'MDA', 'Republic of Moldova': 'MDA', 'Tanzania': 'TZA', 'Tanzania, United Republic of': 'TZA', 'Bolivia': 'BOL', 'Venezuela': 'VEN', 'Brunei': 'BRN', 'Brunei Darussalam': 'BRN', 'Swaziland': 'SWZ',
         'Eswatini': 'SWZ', 'North Macedonia': 'MKD', 'Macedonia': 'MKD', 'Kosovo': 'XKX', 'Micronesia': 'FSM', 'Micronesia, Federated States of': 'FSM', 'Federated States of Micronesia': 'FSM', 'Taiwan': 'TWN', 'Hong Kong': 'HKG', 'Burma': 'MMR', 'Myanmar': 'MMR', 'Saint Kitts and Nevis': 'KNA', 'Saint Lucia': 'LCA', 'Saint Vincent and the Grenadines': 'VCT', 'Sao Tome and Principe': 'STP', 'São Tomé and Príncipe': 'STP', 'United States': 'USA', 'United States of America': 'USA', 'Netherlands': 'NLD', 'Kyrgyzstan': 'KGZ',
         'Holy See': 'VAT', 'Holy See (Vatican City State)': 'VAT', 'China': 'CHN', 'Curacao': 'CUW', 'Slovakia': 'SVK', 'Bosnia and Herzegovina': 'BIH', 'Guinea-Bissau': 'GNB', 'Guinea Bissau': 'GNB', 'Virgin Islands, British': 'VGB', 'Falkland Islands (Malvinas)': 'FLK', 'Falkland Islands': 'FLK'}
def country(n):
    n = html.unescape(n).replace('’', "'").replace('\xa0', ' ').strip(' :*')
    if n in ALIAS or n in ISO: return ALIAS.get(n) or ISO[n]
    low = {k.lower(): v for k, v in list(ISO.items()) + list(ALIAS.items())}
    return low.get(n.lower(), '')
def sai_rows(x):
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'officials-tools')); import wikitables as WT
    x = WT.strip(x); x = x[re.search(r'==\s*List of', x).end():]; out = []
    for m in re.finditer(r'(?m)^\*+ *(?:\{\{(\w+)\}\}|\{\{flag\|([^}|]+)[^}]*\}\}) *:? *(.+)$', x):
        iso = CODES.get(m[1], m[1]) if m[1] else country(m[2]); n = WT.clean(m[3]).strip(' .;:-–')
        n = re.sub(r'\s*\(.*(merged|defunct|abolished|dissolved).*$', ' #', n, flags=re.I)
        if not iso or '#' in n or len(n) < 5: continue
        out.append({'k': 'audit', 'iso': iso, 'n': n, 'head': '', 'web': '', 'adr': [], 'lvl': 'n', 'src': 'Wikipedia, Supreme audit institution', 'srcu': 'https://en.wikipedia.org/wiki/Supreme_audit_institution'})
    return out if len(out) > 120 else []
def ganhri_rows(h):
    out = []
    for m in re.finditer(r'(?s)<li>\s*<strong>([^<]+?):?\s*</strong>:?(.*?)</li>', h):
        iso = country(re.sub(r'\s+', ' ', html.unescape(m[1])).strip(' :').title().replace("D'I", "d'I").replace('D’I', "d'I").replace(' Of ', ' of ').replace(' And ', ' and ').replace(' The ', ' the '))
        t = html.unescape(re.sub(r'<[^>]+>', ' ', m[2])); g = re.search(r'\[([AB])\]', t); u = re.search(r'href="(https?://[^"]+)"', m[2])
        n = re.sub(r'\s+', ' ', t.split('[')[0].split('|')[0]).strip(' :-–'); en = n.split(' / ')
        if not iso or not g or len(n) < 6: continue
        out.append({'k': 'ombudsman', 'iso': iso, 'n': en[0], 'local': en[1] if len(en) == 2 else '', 'head': '', 'web': u[1] if u else '', 'adr': [], 'lvl': 'n', 'src': 'Global Alliance of National Human Rights Institutions, members (accredited %s)' % g[1], 'srcu': 'https://ganhri.org/membership/'})
    return out if len(out) > 80 else []
IDEA = 'https://www.idea.int/data-tools/data/country?country=%s&database_theme=308'
MINISTRY = re.compile(r'(?i)minist|department of|not applicable|no data|president of|municipal|local ')
def idea_names(t):
    """The first column of the page's table 'Electoral Management Bodies': the names, each followed by five cells."""
    L = [re.sub(r'\s+', ' ', html.unescape(x)).strip() for x in t.split('\n')]; L = [x for x in L if x]
    if 'Name of EMB' not in L: return []
    i = L.index('Name of EMB'); L = L[i + 6:]; L = L[:next((j for j, x in enumerate(L) if x in ('Export', 'Cookie Notice')), 0)]
    return L[::6] if len(L) % 6 == 0 else L[:1]
def idea_row(cid, name, names):
    iso = country(name); out = []
    for n in names:
        m = re.match(r'^(.{6,}?) ?\(([^()]{6,})\)(?: ?\([A-Z]+\))?$', n); en, loc = (m[1], m[2]) if m else (n, '')
        # Afghanistan closed its commission in December 2021; returning officers and local authorities are not one office
        if not iso or iso == 'AFG' or len(en) < 6 or re.search(r'(?i)returning officer|local authorit|not applicable|no data', en): continue
        out.append({'k': 'election', 'iso': iso, 'n': en.strip(' .;'), 'local': loc, 'head': '', 'web': '', 'adr': [], 'lvl': 'n', 'gov': bool(MINISTRY.search(en)), 'src': 'International IDEA, Electoral Management Design Database', 'srcu': IDEA % cid})
    return out
def textof(h): return re.sub(r'\s*\n\s*', '\n', re.sub(r'<[^>]+>', '\n', re.sub(r'(?s)<(script|style|header|nav|footer).*?</\1>', '', h)))
def idea():
    front = raw('https://www.idea.int/data-tools/question-view/130365').decode('utf8', 'replace'); out = []; bad = 0
    ids = sorted(set(re.findall(r'country\?country=(\d+)[^"]*"[^>]*>\s*([^<]+)', front)))
    if not allowed(IDEA % 1): raise ValueError('closed to automated readers')
    for cid, name in ids:
        try: out += idea_row(cid, name.strip(), idea_names(textof(raw(IDEA % cid).decode('utf8', 'replace')))); bad = 0
        except Exception:
            bad += 1
            if bad > 5: break
        time.sleep(3)
    return out if len({r['iso'] for r in out}) > 150 else []
LISTS = {'ioi': ioi, 'ganhri': lambda: ganhri_rows(raw('https://ganhri.org/membership/').decode('utf8', 'replace')) if allowed('https://ganhri.org/membership/') else [],
         'sai': lambda: sai_rows(wikitext('en', 'Supreme audit institution')), 'idea': idea}
EVERY = {'idea': 28}      # days between readings: the database changes a few times a year and takes 215 pages
def main(path):
    try: old = json.load(open(path))
    except Exception: old = {}
    here = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); world = json.load(open(os.path.join(here, 'data', 'world.json')))
    ISO.update({c['n']: i for i, c in world['C'].items()})
    today = time.strftime('%Y-%m-%d'); kept = {r: [x for x in old.get('rows', []) if x.get('list') == r] for r in LISTS}; rows = []
    for key, fn in LISTS.items():
        was = kept[key]
        if was and key in EVERY and was[0]['read'] > time.strftime('%Y-%m-%d', time.gmtime(time.time() - EVERY[key] * 86400)): rows += was; continue
        try: got = [dict(r, list=key, read=today) for r in fn()]
        except Exception as e: got = []; print(key, 'not read:', str(e)[:120], flush=True)
        if len(got) < .7 * len(was): got = []
        print(key, len(got) or 'kept %d' % len(was), flush=True); rows += got or was
    json.dump({'rows': rows}, open(path, 'w'), ensure_ascii=False, separators=(',', ':'))
if __name__ == '__main__': main(sys.argv[1])
