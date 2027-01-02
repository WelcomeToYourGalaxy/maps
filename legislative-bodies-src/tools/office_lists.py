#!/usr/bin/env python3
"""Audit offices, ombudsmen, election bodies, highest courts, anti-corruption agencies, parliamentary libraries, budget offices and assemblies above the country.

  python3 tools/office_lists.py data/office_lists.json

ombudsman  the directory of the International Ombudsman Institute (a PDF it remakes as members change): office, who holds it, address, website
audit      Wikipedia, "Supreme audit institution"
election   International IDEA's Electoral Management Design Database, one page a country
court      Wikipedia, "List of national supreme courts" and "Constitutional court", with Wikidata's website and location
anticorruption  Wikipedia, "Anti-corruption agency"; offices.json for the rest
research   parliaments' own front pages (library, budget office, research service); the World Directory of Library and Research Services for Parliaments; the EU fiscal institutions' network
intl       offices.json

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
# the same for courts, anti-corruption agencies, libraries and budget offices: nearly all that Wikidata ties to a city are national
REGIONAL = re.compile(r"(?i)qu[eé]|andhra|maharashtra|gujarat|punjab|kano state|zhejiang|市|sicil|карели|gilgit|australian capital|azad jammu|ho chi minh|somaliland|court of session|madras|balear|catalunya|broad-based|^(independent )?commission(er)? against corruption$|directorate of vigilance|republika srpska|constitutional court of the federation of bo|nordrhein|landes|landtag|ober?verwaltung|bayer|saarl|hamburg|berlin|brem|hess|sach|thüring|"
                      r"(constitutional court of )(north rhine|baden|the (free|state)|lower|rhineland|the saarland)|bavarian|thuringian|state constitutional|verwaltungsgerichtshof baden")
DROP2 = re.compile(r"(?i)^(court of asgardia|anticorruption angency$|bianco$|high court judge|provisional constitutional commission|supreme court of the netherlands-indies|european parliament library|supreme national tribunal|supremo tribunal de justicia para la am|prozori rady|control yuan|korea independent commission against|cour suprême de la république dém|cabo verde\. supremo|верховный суд джибути|supreme court of the sudan$|"
                   r"supreme tribunal of justice of venezuela in|المحكمة الدستورية في تركيا|supreme court of bolivia$|cour suprême$|supreme court of morocco|constitutional court of cambodia|المحكمة الاتحادية العليا|judicial committee of the privy council|portuguese court of audits|the anticorruption commission of saudi|ethiopian federal ethics|unité sig|"
                   r"(intelligence|political work|civil air defense|militia and reserve|mobilization and recruitment) bureau$|service sig de la|bureau relations avec|bureau parlement national|chauffeur service|court of justice of the european|nauru court of appeal)")
KEEP = {('GBR', 'Financial Ombudsman Service')}
ABOVE = re.compile(r"(?i)^(european (ombudsman|court of auditors|court of justice)$|inter-american commission on human|asean intergovernmental|united nations commission on the status)")
# electoral commissions dissolved or suspended in 2026 with no successor yet: Ivory Coast (6 May, closed from 7 September), Benin (July)
GONE = {'Q283004', 'Q63352251'}
# listed twice on Wikidata (Chad's supreme court, Gyeonggi's election commission), abolished in 1994 (South Africa's Supreme Court), or without an English name
GONE |= {'Q134567378', 'Q55727224', 'Q7644981'}
NAMED = {'Q12601361': 'Seoul Election Commission', 'Q16175509': 'Sejong Election Commission', 'Q141101615': 'Jeonnam-Gwangju Election Commission'}
def tidy(E):
    out = []; n = [0, 0, 0]
    for e in E:
        if e.get('q') in NAMED: e['n'] = NAMED[e['q']]
        if e.get('q') in GONE: n[0] += 1; continue
        if e['k'] in ('audit', 'ombudsman', 'election') and e.get('q'):
            if (DROP.search(e['n']) and (e['iso'], e['n']) not in KEEP) or (e['iso'] == 'USA' and e['n'] == 'Electoral Commission'): n[0] += 1; continue
            if ABOVE.search(e['n']): e['k'] = 'intl'; e['iso'] = ''; e.pop('lvl', 0)
            elif e.get('lvl') == 's' and RAISE_N.search(e['n']): e['lvl'] = 'n'; e['sub'] = ''; n[1] += 1
            elif e.get('lvl') == 'n' and LOWER.search(e['n']): e['lvl'] = 's'; n[2] += 1
        elif e['k'] in ('court', 'anticorruption', 'research', 'service') and e.get('q'):
            if DROP2.search(e['n']): n[0] += 1; continue
            if ABOVE.search(e['n']): e['k'] = 'intl'; e['iso'] = ''; e.pop('lvl', 0)
            elif e['k'] != 'service' and e['iso'] != 'USA':
                low = REGIONAL.search(e['n']) and not (e['iso'] == 'FJI' or e['iso'] == 'HKG' or e['n'].startswith('Fiji'))
                if low and e.get('lvl') == 'n': e['lvl'] = 's'; n[2] += 1
                elif not low and e.get('lvl') == 's': e['lvl'] = 'n'; e['sub'] = ''; n[1] += 1
        out.append(e)
    print('offices dropped, raised to national, lowered:', n)
    return out
# towns the councils layer has under another spelling, for regional offices
TOWNS = {'ARG': {'san juan': [-31.5375, -68.5364]}, 'BEL': {'bruxelles': [50.8467, 4.3525], 'gent': [51.0536, 3.7253]}, 'ESP': {'sevilla': [37.3886, -5.9953], 'alacant': [38.3453, -0.4831], 'parlament de catalunya': [41.3885, 2.1893]}, 'ZAF': {'johannesburg': [-26.2044, 28.0456]},
         'USA': {'dayton': [39.7589, -84.1917], 'juneau': [58.3019, -134.4197]}, 'PAK': {'muzaffarabad': [34.37, 73.4711]}, 'KOR': {'seoul': [37.5667, 126.9783]}, 'CAN': {'charlottetown': [46.2383, -63.1311]}, 'MEX': {'ciudad de mexico': [19.4333, -99.1333], 'chetumal': [18.5036, -88.3053]},
         'CMR': {'up station': [5.9631, 10.1591], 'south west region': [4.1527, 9.241]}}

SPECIAL = re.compile(r"(?i)patient|health|data|child|enfant|consumer|discriminat|financ|legal|pension|housing|work|insurance|bank|tax|milit|defen[cs]e|veteran|judiciary|dispute|correction|local gov|immigration|harass|business|entrepreneur|interior|security|service")
def sort_of(n):
    if SPECIAL.search(n) and not re.search('(?i)public service|health service', n): return ''
    if re.search(r"(?i)ombud|defensor|defender|defence of|provedor|m[eé]diat|protection (of|du) citi|protection du citoyen|authorized person|raonador|people.s advocate|parliamentary commissioner|public protector", n): return 'ombudsman'
    return 'rights' if re.search(r"(?i)human rights|droits de l.homme|droits humains|derechos humanos|direitos humanos", n) else ''

def court_sort(n):
    """what kind of highest court a name means, so that one court under two names is found"""
    for k, rx in (('constitutional', r'constitu|دستوري|конституцион'), ('administrative', r'administrat|verwaltung|الإدارية|council of state|conseil d.[eé]tat|state council'), ('audit', r'audit|accounts|comptes'), ('religious', r'shari|signatura|rota'),
                  ('military', r'militar'), ('labour', r'labou?r|social'), ('fiscal', r'fiscal|finanz|tax'), ('session', r'court of session'), ('high', r'^(the )?high court(?! of (cassation|australia))|royal court|court of appeal(?! of singapore)'),
                  ('supreme', r'supr[eê]m|cassa[tz]ion|highest|oberster|верховн|العليا|federal court|final appeal|high court of (cassation|australia)|^curia|hoge|judicature|judiciary|court of justice')):
        if re.search('(?i)' + rx, n): return k
    return ''

# ---- readers of the other lists ----
CODES = {'ALG': 'DZA', 'ANG': 'AGO', 'BAH': 'BHS', 'BAR': 'BRB', 'ROK': 'KOR', 'KOS': 'XKX', 'VAT': 'VAT'}
ALIAS = {'Democratic Republic of the Congo Congo-Kinshasa': 'COD', 'Republic of the Congo Congo-Brazzaville': 'COG', 'Vatican City/Holy See': 'VAT', 'Republic of China (Taiwan)': 'TWN', 'Republic of The Congo (Brazzaville)': 'COG', 'North Macedonia, Republic of': 'MKD', "Lao People's Dem. Republic": 'LAO', "Korea, Dem. People's Republic of": 'PRK', 'Republic of Congo': 'COG', 'Congo': 'COG', 'Republic of the Congo': 'COG', 'Congo, Republic of': 'COG', 'Democratic Republic of Congo': 'COD', 'Democratic Republic of the Congo': 'COD', 'DR Congo': 'COD', 'Congo, Democratic Republic of': 'COD', "Côte d'Ivoire": 'CIV', 'Ivory Coast': 'CIV', 'Cape Verde': 'CPV', 'Cabo Verde': 'CPV', 'Czech Republic': 'CZE', 'Czechia': 'CZE',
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
        # Afghanistan closed its commission in December 2021; for Ivory Coast and Benin see GONE; returning officers and local authorities are not one office
        if not iso or iso in ('AFG', 'CIV', 'BEN') or len(en) < 6 or re.search(r'(?i)returning officer|local authorit|not applicable|no data', en): continue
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
def wt():
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'officials-tools')); import wikitables; return wikitables
FLAG = lambda x: re.sub(r'\{\{[Ff]lag(?:u|country|icon)?\|([^{}|]+)((?:\|[^{}]*)?)\}\}', lambda m: (re.search(r'name=([^|]+)', m[2]) or [0, m[1]])[1], x)
def rec(k, iso, n, web='', src='', srcu='', **more): return dict({'k': k, 'iso': iso, 'n': n, 'head': '', 'web': web, 'adr': [], 'lvl': 'n', 'src': src, 'srcu': srcu}, **more)
def court_rows(x):
    """Wikipedia's table of national supreme courts: state, court. Courts shared by several states are left to the states' own rows."""
    out = []; WT = wt()
    for t in WT.tables(FLAG(x)):
        if 'recognised by' not in t['sec'] or 'not recognised' in t['sec']: continue
        for r in t['body']:
            iso = country(r[0]['t']) if len(r) > 1 else ''
            for n in re.split(r', (?=Supreme|Constitutional)', re.sub(r'\[[^\]]*\]|\(see below\)', '', r[1]['t'])) if iso else []:
                n = n.strip(' *†.,'); n = re.sub(r' \((?!.*of )[^)]*\)$', '', n)
                if re.search(r'(?i)court|tribunal|council|corte|cour|chamber|judicial|diwan|senate', n) and not re.search(r'(?i)privy council|caribbean|abolished|eastern carib', n): out.append(rec('court', iso, n, src='Wikipedia, List of national supreme courts', srcu='https://en.wikipedia.org/wiki/List_of_national_supreme_courts', t=next((a for a in re.findall(r'\[\[([^|\]#]+)', r[1]['v']) if n.lower() in a.lower() or a.lower() in n.lower()), '')))
    for i in ('ATG', 'DMA', 'GRD', 'KNA', 'LCA', 'VCT'): out.append(rec('court', i, 'Eastern Caribbean Supreme Court (one court shared by nine states and territories)', 'https://www.eccourts.org', 'Eastern Caribbean Supreme Court', 'https://www.eccourts.org'))
    return out if len(out) > 200 else []
def concourt_rows(x):
    out = []
    for a, c in re.findall(r'(?m)^\* *\[\[([^|\]]+)\|([^\]]+)\]\]', x):
        iso = country(re.sub(r' \(.*', '', c)); n = re.sub(r' \([^)]*\)$', '', a)
        if iso and re.search(r'(?i)court|council|tribunal|panel|chamber', n): out.append(rec('court', iso, n, src='Wikipedia, Constitutional court', srcu='https://en.wikipedia.org/wiki/Constitutional_court', t=a))
    return out if len(out) > 50 else []
ACA = re.compile(r'(?i)corrup|integrit|vigilance|supervisory commission|discipline inspection|inspection commission|administrative control|fraud office|abuse of authority|accountability|economic crime|anti-fraud|special investigation service|contre la corruption')
NOTACA = re.compile(r"(?i)defunct|^french anti-corruption agency|^central commission for discipline inspection$|^national authority for integrity and p|rule of law and anti|^iraq anti|forum$|business council|task force|action$|prosecutor|court|european union|oversight council|public integrity section|^department|central military|criminal")
def item(x):
    """A wiki list item's names with the web address each one links to."""
    WT = wt(); out = []
    for p in re.split(r'(?<=\]\])[^\[,]*, |(?<=\]), ?(?=\[)| (?=\[http)', re.sub(r'<ref.*?(?:/>|</ref>)', '', x)):
        m = re.match(r'^[^\[]*\[(https?://\S+) ([^\]]+)\]', p); i = re.search(r'\{\{ill\|([^|}]+)', p)
        n = m[2] if m else i[1] if i else WT.clean(p)
        u = m[1] if m and 'web.archive.org' not in m[1] and '#:~' not in m[1] else ''
        out.append((re.sub(r'\s+', ' ', n).strip(' .;:*'), u))
    return [o for o in out if len(o[0]) > 4]
def aca_rows(x):
    out = []
    for c, rest in re.findall(r'(?m)^\* *\{\{[Ff]lagu?\|([^}|]+)[^}]*\}\} *:? *(.+)$', x):
        iso = country(c)
        for n, u in item(rest) if iso else []:
            if ACA.search(n) and not NOTACA.search(n) and (iso, n) != ('SAU', 'National Anti-Corruption Commission'): out.append(rec('anticorruption', iso, n, u, src='Wikipedia, Anti-corruption agency', srcu='https://en.wikipedia.org/wiki/Anti-corruption_agency'))
    return out if len(out) > 40 else []
def fiscal_rows(x):
    out = []; WT = wt(); x = x[x.index('== List of fiscal councils'):]
    for l in re.findall(r'(?m)^\*([^*\n].*)$', x[:x.index('==See')]):
        t = WT.clean(l); m = re.match(r'(.+?) \(([^()]+)\)$', t); c = country(m[2].replace('Korea', 'South Korea')) if m else 'NLD' if t.startswith('Netherlands') else ''
        if c: out.append(rec('research', c, m[1] if m else t, src='Wikipedia, Fiscal council', srcu='https://en.wikipedia.org/wiki/Fiscal_council'))
    return out if len(out) > 10 else []
def enrich(rows):
    """Wikidata's record of each article named in a row: website, location, item number; a body it marks as ended is left out."""
    T = sorted({r['t'] for r in rows if r.get('t')}); W = {}
    for i in range(0, len(T), 50):
        q = {'action': 'wbgetentities', 'sites': 'enwiki', 'titles': '|'.join(T[i:i + 50]), 'props': 'claims|sitelinks', 'sitefilter': 'enwiki', 'format': 'json'}
        for k, v in json.loads(raw('https://www.wikidata.org/w/api.php?' + up.urlencode(q))).get('entities', {}).items():
            if v.get('sitelinks'): W[v['sitelinks']['enwiki']['title']] = dict(v, id=k)
        time.sleep(1.5)
    return [x for x in (wd(r, W.get(r.pop('t', ''))) for r in rows) if x]
def wd(r, v):
    if not v: return r
    get = lambda p: [c['mainsnak'].get('datavalue', {}).get('value') for c in v.get('claims', {}).get(p, []) if c.get('rank') != 'deprecated']
    if get('P576') or get('P1366'): return None
    r['q'] = v['id']; pt = next((p for p in get('P625') if p), None); r['web'] = r.get('web') or next((x for x in get('P856') if x), '')
    if pt and not r.get('ll'): r['ll'] = [round(pt['latitude'], 4), round(pt['longitude'], 4)]
    return r
def picked():
    """Offices no list names, each confirmed by hand (tools/offices.json). Weekly: those on Wikidata are read again there, the rest keep the date their site last opened."""
    P = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'offices.json'))); W = {}; Q = sorted({r['q'] for r in P if r.get('q')}); out = []
    for i in range(0, len(Q), 50):
        W.update(json.loads(raw('https://www.wikidata.org/w/api.php?' + up.urlencode({'action': 'wbgetentities', 'ids': '|'.join(Q[i:i + 50]), 'props': 'claims', 'format': 'json'}))).get('entities', {})); time.sleep(1.5)
    for r in P:
        r = wd(rec(r['k'], r['iso'], r['n'], r['web'], r['src'], r['srcu'], **{k: r[k] for k in ('ll', 'q') if r.get(k)}), W.get(r.get('q')))
        if r: out.append(r)
    return out
def euifis_rows(h):
    out = []
    for c, n, rest in re.findall(r'(?s)<h3>([^<]+)</h3>\s*<h5>([^<]+)</h5>(.*?)</ul>', h):
        iso = country(re.sub(r'\s+', ' ', c)); n = re.sub(r'\s+', ' ', html.unescape(n)).strip(); u = re.search(r'Website: *</strong><a href="([^"]+)"', rest)
        if iso and not re.search(r'(?i)audit office|council of state|raad van state', n): out.append(rec('research', iso, n, u[1] if u else '', 'Network of EU Independent Fiscal Institutions, members', 'https://euifis.eu/pages/members'))
    return out if len(out) > 20 else []
WDL = 'https://www.bcn.cl/wdlrsp/list?country='
def bcn_rows(h, c):
    """One country's table in the World Directory of Library and Research Services for Parliaments."""
    out = []; iso = country(c); f = lambda x: re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', x))).strip()
    for r in re.findall(r'(?s)<tr[^>]*>(.*?)</tr>', h):
        d = [f(x) for x in re.findall(r'(?s)<td[^>]*>(.*?)</td>', r)]
        if len(d) < 8 or not iso or re.search(r'(?i)andino|european parliament', d[2]): continue
        d[1] = d[1].split(': ')[0].replace('Sweish', 'Swedish'); part = d[0] == 'R' and 'national assembly of the republic' not in d[2].lower(); n, body, what = d[1:4]; body = body.title() if body.isupper() else body
        if not re.search(r'(?i)librar|bibliot|research|informa|document|records|gesti', n): n = '%s, %s' % ('Library and research service' if 'Comb' in what else what, n if re.search(r'(?i)parl|assembl|house|junta', n) else body)
        elif not re.search(r'(?i)parl|assembl|house|senat|deput|congre|commons|legisl|riksdag|bundestag|oireachtas', n): n = '%s, %s' % (n, body)
        head = re.sub(r'(?i)^(dr|phdr)\.? |\. director.*|, coordinad.*| ph\.? ?d\.?$|\([^)]*\)', '', d[7]).strip(' .,')
        head = '; '.join(person(x.strip()) for x in head.split(',')) if head and not re.search(r'(?i)library|bibliot|jefa|service', head) else ''
        out.append(rec('research', iso, n, '', 'World Directory of Library and Research Services for Parliaments (IFLA)', WDL + up.quote(c), **({'lvl': 's', 'adr': [body]} if part else {}), **({'head': head} if head else {})))
    return out
def bcn():
    if not allowed(WDL + 'Chile'): raise ValueError('closed to automated readers')
    out = []; bad = 0
    for c in sorted({html.unescape(x) for x in re.findall(r'list\?country=([^"&]+)', raw('https://www.bcn.cl/wdlrsp/home').decode('utf8', 'replace'))}):
        c = up.unquote_plus(c)
        try: out += bcn_rows(raw(WDL + up.quote(c)).decode('utf8', 'replace'), c); bad = 0
        except Exception:
            bad += 1
            if bad > 3: break
        time.sleep(3)
    return out if len(out) > 20 else []
LIBW = r"librar|biblioth|bibliot|knjižni|kütüphane|könyvtár|raamatukogu|библиот|бібліот|кітапхан|مكتبة|المكتبة|کتابخانه|thư viện|perpustakaan|ห้องสมุด|図書館|도서관|图书馆|kirjasto|bókasafn|գրադարան|ბიბლიოთეკ|βιβλιοθ|номын сан|kitabxana|kutubxona"
NOTLIB = r"media|image|photo|video|e-lib|digital|virtual|online|ψηφ|libraries|search|visit|catal|katalog|collection|trust|committee|broadcast|find out|زيارة|البحث|polo |library of congress|installation|publicaç"
def service_of(t, h):
    """What a link on a parliament's own front page leads to: its library, budget office or research service, or nothing of the kind."""
    t = t.strip()
    if re.search(r'(?i)library (and|&) research( service|$)', t) and len(t) < 90: return 'library and research service'
    own = re.match(r'https?://(library|libraryhub|biblioteca|bibliotheque|perpustakaan|lib|parlib)\.', h)
    if re.search('(?i)' + LIBW, t) and (own or len(t) < 60 and not re.search('(?i)' + NOTLIB, t)): return 'library'
    if re.search(r'(?i)^(parliamentary |national assembly |legislative |about the )?budget (and research )?office|budget and research office|^instituição fiscal independente|^oficina de presupuesto', t): return 'budget office'
    if re.search(r'(?i)^((houses|parliamentary|legislative|library and)\b.{0,40} )?research (service|directorate|department|division|centre|center)s?\b(?! committee)|^wissenschaftliche dienste$|^parliamentary research$', t): return 'research service'
    return ''
def page(u, limit=40):
    t = time.time(); r = ur.urlopen(ur.Request(u, headers={'User-Agent': UA, 'Accept': 'text/html,*/*'}), timeout=15); b = b''
    while len(b) < 4e6 and time.time() - t < limit:
        c = r.read1(65536)
        if not c: break
        b += c
    return b.decode('utf8', 'replace'), r.geturl()
def links(h, base):
    out = []
    for a, t in re.findall(r'(?is)<a\b([^>]*)>(.*?)</a>', h):
        m = re.search(r'''href\s*=\s*["']?([^"' >]+)''', a); t = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', t))).strip()
        if m and t and len(t) < 140: out.append((t, up.urljoin(base, html.unescape(m[1]))))
    return list(dict.fromkeys(out))
HOST = lambda u: re.sub(r'^www\d?\.', '', up.urlsplit(u).hostname or '')
def house_services(e, ls):
    got = {}
    for t, h in ls:
        k = service_of(t, h); s = up.urlsplit(h)
        if k and h.startswith('http') and not (HOST(h) == HOST(e['web']) and s.path in ('', '/') and not s.query): got.setdefault(k, (t, h.replace(':443/', '/')))
    if 'library and research service' in got: got = {k: v for k, v in got.items() if k not in ('library', 'research service')}
    return [(e, k, t, h) for k, (t, h) in got.items()]
def name_services(found):
    """One record for each service; one that both chambers link to, or whose link names the whole parliament, belongs to the parliament."""
    out = []; names = {v: k for k, v in reversed(list(ISO.items()))}; whole = re.compile(r'(?i)congres|national|parliament|oireachtas|parlam|assembl|عمان|nabro')
    for e, k, t, h in found:
        twin = [x for x in found if x[0]['iso'] == e['iso'] and x[1] == k and x[0] is not e]
        shared = e.get('two') or whole.search(t) and e['two_houses'] or any(HOST(x[3]) == HOST(h) and HOST(h) != HOST(e['web']) for x in twin)
        n = '%s, %s' % ('Parliamentary ' + k, names.get(e['iso'], e['iso'])) if shared else '%s, %s' % (k.capitalize(), e['n'])
        if not any(r['iso'] == e['iso'] and r['n'] == n for r in out): out.append(rec('research', e['iso'], n, h, "the parliament's own website", e['web'], local=t if len(t) > 12 else ''))
    return out
HOUSES = []
def sites():
    """The front page of every national parliament, and its English front page, read once every four weeks."""
    from concurrent.futures import ThreadPoolExecutor
    def one(e):
        try:
            v = up.urlsplit(e['web']); R = rp.RobotFileParser()
            try: R.parse(page('%s://%s/robots.txt' % v[:2], 15)[0].splitlines())
            except ur.HTTPError: R.allow_all = True
            if not R.allow_all and not R.can_fetch(UA, e['web']): return []
            h, u = page(e['web']); ls = links(h, u); en = next((x for t, x in ls if t.lower() in ('en', 'eng', 'english') and up.urlsplit(x).netloc == up.urlsplit(u).netloc and x != u), None)
            if en: time.sleep(2); ls += links(*page(en))
            return house_services(e, ls)
        except Exception: return []
    with ThreadPoolExecutor(12) as ex: out = name_services([r for rs in ex.map(one, HOUSES) for r in rs])
    return out if len(out) > 25 else []
def research_sort(n):
    """kind of service, and the chamber it belongs to, so that one service under two names is found and two chambers' are kept apart"""
    k = 'library' if re.search('(?i)' + LIBW, n) else 'council' if re.search(r'(?i)(fiscal|budget|stability|public finances?|finan[cz]|responsib).*(council|commission|committee|board|consejo|comité|authority)|(council|commission|committee|board|consejo|comité|authority|conseil|conselho).*(fiscal|budget|stability|finan[cz])|fiskalrat|economic (policy )?council|fiscal council', n) else 'budget' if re.search(r'(?i)budget|presupuesto|fiscal|finanzas', n) else 'research' if re.search(r'(?i)research|analysis department|estudios|information service', n) else ''
    h = 'upper' if re.search(r"(?i)senat|\blords\b|councillors|state council|elders", n) else 'lower' if re.search(r"(?i)deputies|deputad|diputados|deputados|commons|house of representatives|sejm|lok sabha|assemblée nationale$", n) else ''
    return k, h
def same_research(a, b):
    (k, h), (l, g) = research_sort(a), research_sort(b)
    if re.search('(?i)library.{1,9}research', a + '|' + b) and {k, l} == {'library', 'research'}: l = k
    return k != '' and k == l and not (h and g and h != g)
W = lambda fn, t: lambda: enrich(fn(wikitext('en', t)))
LISTS = {'ioi': ioi, 'ganhri': lambda: ganhri_rows(raw('https://ganhri.org/membership/').decode('utf8', 'replace')) if allowed('https://ganhri.org/membership/') else [],
         'sai': lambda: sai_rows(wikitext('en', 'Supreme audit institution')), 'idea': idea,
         'courts': W(court_rows, 'List of national supreme courts'), 'concourts': W(concourt_rows, 'Constitutional court'), 'picked': picked, 'aca': W(aca_rows, 'Anti-corruption agency'),
         'euifis': lambda: euifis_rows(raw('https://euifis.eu/pages/members').decode('utf8', 'replace')) if allowed('https://euifis.eu/pages/members') else [], 'fiscal': W(fiscal_rows, 'Fiscal council'), 'bcn': bcn, 'sites': sites}
EVERY = {'idea': 28, 'bcn': 28, 'sites': 28}      # days between readings: the two directories change a few times a year, and a library's page rarely moves
def main(path):
    try: old = json.load(open(path))
    except Exception: old = {}
    here = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); world = json.load(open(os.path.join(here, 'data', 'world.json')))
    ISO.update({c['n']: i for i, c in world['C'].items()})
    houses = [e for e in world['E'] if e['k'] in ('chamber', 'natwd') and (e.get('web') or '').startswith('http')]
    for e in houses:      # two chambers of one country, and two chambers on one website
        o = [x for x in houses if x['iso'] == e['iso'] and x is not e]; e['two_houses'] = bool(o); e['two'] = any(HOST(x['web']) == HOST(e['web']) for x in o)
    HOUSES[:] = list({e['web']: e for e in houses}.values())
    today = time.strftime('%Y-%m-%d'); kept = {r: [x for x in old.get('rows', []) if x.get('list') == r] for r in LISTS}; rows = []
    for key, fn in LISTS.items():
        was = kept[key]
        if was and key in EVERY and was[0]['read'] > time.strftime('%Y-%m-%d', time.gmtime(time.time() - EVERY[key] * 86400)): rows += was; continue
        try: got = [dict(r, list=key, read=today) for r in fn()]
        except Exception as e: got = []; print(key, 'not read:', str(e)[:120], flush=True)
        if len(got) < .7 * len(was): got = []
        print(key, len(got) or 'kept %d' % len(was), flush=True); rows += got or was
    rows = [r for r in rows if not (r['k'] == 'election' and r['iso'] in ('CIV', 'BEN') and not r.get('q'))]      # see GONE; lists read before that day still hold them
    json.dump({'rows': rows}, open(path, 'w'), ensure_ascii=False, separators=(',', ':'))
if __name__ == '__main__': main(sys.argv[1])
