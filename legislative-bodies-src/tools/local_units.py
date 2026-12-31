"""Every municipality, district or county whose own law gives it a council.
    python3 local_units.py RAW_DIR      -> RAW_DIR/local_units.json
The law is ../../tools/local_bodies.json: per country, the classes of unit, the council each has and the article that says so.
Wikidata (through QLever) gives the units, with a place and a name. A level that cannot be read, or comes back 15% shorter than
the last good list, keeps that list. Levels already drawn as states or provinces (first_level.py) are left to that layer."""
import sys, os, json, re, datetime, time, collections
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import q
from first_level import LAWS
STATE = {c for r in LAWS for c in r[1]} | set('Q16110 Q150093 Q215655 Q590080 Q1776764 Q5098 Q36784 Q4925355 Q482821 Q50337 Q15057583 Q12775789'.split())
LANG = {'ALB': 'sq', 'BGR': 'bg', 'BRA': 'pt', 'PRT': 'pt', 'CZE': 'cs', 'DEU': 'de', 'FRA': 'fr', 'HRV': 'hr', 'HUN': 'hu', 'IDN': 'id', 'ITA': 'it', 'JPN': 'ja', 'KOR': 'ko', 'LTU': 'lt', 'NLD': 'nl', 'NOR': 'nb', 'POL': 'pl', 'ROU': 'ro', 'RUS': 'ru', 'SRB': 'sr', 'SVK': 'sk', 'SWE': 'sv', 'UKR': 'uk', 'AUT': 'de', 'BEL': 'nl', 'DNK': 'da', 'EST': 'et', 'FIN': 'fi', 'GEO': 'ka', 'GRC': 'el', 'ISL': 'is', 'LUX': 'fr', 'LVA': 'lv', 'MDA': 'ro', 'SVN': 'sl', 'BLR': 'be', 'TUR': 'tr', 'IRN': 'fa', 'KAZ': 'kk', 'MNG': 'mn', 'THA': 'th', 'TWN': 'zh', 'UZB': 'uz', 'DZA': 'fr', 'MAR': 'fr', 'SEN': 'fr', 'BDI': 'fr', 'MOZ': 'pt', 'STP': 'pt'}
LAST = [0.0]; SHUT = [0.0]     # when the last question was put; until when QLever asked to be left alone
SKIP = {'city of Ukraine',             # since 2020 a city's council is the council of its hromada, which is read
        'municipality of Spain'}       # Wikidata has an item for the council of every one
GONE = {'Q2661988', 'Q634099'}         # Russia's urban and rural settlements: thousands were merged away since 2020 and nothing on their items says so
MERGED = {'local government area of Queensland'}      # holds the shires merged in 2008 too: only those with a council on record are taken
def ask(x):
    """One question every ten seconds. When QLever says it has had enough, wait as long as it asks, then put the question to Wikidata's own service."""
    import urllib.request as U, urllib.parse as P
    data = P.urlencode({'query': q.PFX + x}).encode(); err = None
    for ep, wait in (('https://qlever.dev/api/wikidata', 60), ('https://qlever.dev/api/wikidata', 5), ('https://query.wikidata.org/sparql', 30), ('https://query.wikidata.org/sparql', 0)):
        if 'qlever' in ep and time.time() < SHUT[0]: continue
        time.sleep(max(0, LAST[0] + 10 - time.time())); LAST[0] = time.time()
        try:
            r = U.Request(ep, data=data, headers={'Accept': 'application/sparql-results+json', 'User-Agent': 'legislature-list-reader/1.0 (civic education map build)'})
            d = json.load(U.urlopen(r, timeout=180))
            return [{k: v['value'].replace('http://www.wikidata.org/entity/', '') for k, v in b.items()} for b in d['results']['bindings']]
        except Exception as e:
            err = e; h = getattr(e, 'headers', None) or {}; ra = h.get('Retry-After') or ''
            print('   ', ep.split('/')[2], str(e)[:80], 'Retry-After', ra, flush=True); 
            if ra.isdigit() and 'qlever' in ep and int(ra) > 60: SHUT[0] = time.time() + int(ra) + 5
            elif ra.isdigit() and int(ra) > 300: raise
            else: time.sleep(int(ra) + 1 if ra.isdigit() else wait)
    raise err
# in these countries the class of the law has classes beneath it (county of Texas, municipality of Catalonia) that hold the places
BELOW = set('USA DEU CAN AUS ESP PHL IND NOR ZAF SLV'.split())
def units(iso, cls, no):
    lang = LANG.get(iso, 'es'); out = {}
    minus = ' '.join('MINUS { ?x wdt:P31/wdt:P279* wd:%s }' % c for c in no)
    for c in cls:
        for r in ask('''SELECT DISTINCT ?x ?ll ?en ?mul ?loc ?leg WHERE { ?x p:P31 ?s . ?s ps:P31%s wd:%s . MINUS { ?s pq:P582 ?e1 } MINUS { ?x wdt:P576 ?e2 } %s
          OPTIONAL { ?x wdt:P625 ?ll } OPTIONAL { ?x rdfs:label ?en . FILTER(LANG(?en) = "en") } OPTIONAL { ?x rdfs:label ?mul . FILTER(LANG(?mul) = "mul") }
          OPTIONAL { ?x rdfs:label ?loc . FILTER(LANG(?loc) = "%s") } OPTIONAL { ?x wdt:P194 ?leg } }''' % ('/wdt:P279*' if iso in BELOW else '', c, minus, lang)):
            u = out.setdefault(r['x'], ['', None, None, []])
            u[0] = u[0] or r.get('en') or r.get('mul') or r.get('loc') or ''
            m = re.match(r'(?i)point\(([-\d.eE]+) ([-\d.eE]+)\)', r.get('ll', ''))
            if m and u[1] is None: u[1], u[2] = round(float(m[2]), 3), round(float(m[1]), 3)
            if r.get('leg') and r['leg'] not in u[3]: u[3].append(r['leg'])
    return out
def inside(cls, st):
    """which of the units lie in each of these states"""
    out = collections.defaultdict(set)
    for c in cls:
        for r in ask('SELECT DISTINCT ?x ?st WHERE { VALUES ?st { %s } ?x wdt:P31/wdt:P279* wd:%s . ?x wdt:P131+ ?st }' % (' '.join('wd:' + s for s in st), c)): out[r['st']].add(r['x'])
    return out
BUDGET = 25     # minutes
def main(raw):
    p = raw + '/local_units.json'; D = json.load(open(p)) if os.path.exists(p) else {}
    law = json.load(open(os.path.join(HERE, '..', '..', 'tools', 'local_bodies.json')))['c']; tot = 0
    t0 = time.time(); age = lambda iso: min([D[iso + ' ' + l['unit']]['read'] if iso + ' ' + l['unit'] in D else '' for l in law[iso]['levels'] if l['unit'] not in SKIP and not l.get('first') and any(x not in STATE for x in l['cls'])] or ['9'])
    for iso, c in sorted(law.items(), key=lambda kv: age(kv[0])):      # the oldest first; what the time does not reach is read next week
        if time.time() - t0 > BUDGET * 60: print('time is up at', iso, flush=True); break
        groups = collections.defaultdict(list)
        for n, l in enumerate(c['levels']):
            if l['unit'] in SKIP or l.get('first'): continue      # `first`: a state, province or region, which first_level.py reads
            cls = tuple(x for x in l['cls'] if x not in STATE and x not in GONE)
            if cls and l.get('c'): groups[cls, tuple(l.get('notcls') or [])].append((n, l))
        for (cls, no), ls in groups.items():
            try:
                U = units(iso, cls, no); st = sorted({s for _, l in ls for s in (l.get('in') or []) + (l.get('notin') or [])}); IN = inside(cls, st) if st else {}
            except Exception as e: print(iso, cls, 'not read:', str(e)[:200], flush=True); continue
            for n, l in ls:
                key = iso + ' ' + l['unit']
                ks = {x for x in U if U[x][0] and (not l.get('in') or any(x in IN[s] for s in l['in'])) and not any(x in IN[s] for s in l.get('notin') or [])}
                if l['unit'] in MERGED: ks = {x for x in ks if U[x][3]}
                old = len(D.get(key, {}).get('units', []))
                if not ks or len(ks) < .85 * old: print(key, 'not used:', len(ks), 'units,', old, 'last time', flush=True); continue
                D[key] = {'read': datetime.date.today().isoformat(), 'units': [[int(x[1:]), *U[x]] for x in sorted(ks, key=lambda x: int(x[1:]))]}; tot += len(ks)
                print(key, len(ks), 'no place', sum(1 for x in ks if U[x][1] is None), 'with a council on Wikidata', sum(1 for x in ks if U[x][3]), flush=True)
        json.dump(D, open(p, 'w'), ensure_ascii=False, separators=(',', ':'))
    print('units read', tot, 'held', sum(len(d['units']) for d in D.values()))
# ---- what the lists still hold that has no council of its own today: old units nobody dated, plans, and second items for one place
EE = {t + ' Rural Municipality' for t in """Anija Harku Jõelähtme Kiili Kose Kuusalu Lääne-Harju Raasiku Rae Saku Saue Viimsi Hiiumaa Alutaguse Jõhvi Lüganuse Toila Jõgeva Mustvee Põltsamaa
 Järva Türi Lääne-Nigula Vormsi Haljala Kadrina Rakvere Tapa Vinni Viru-Nigula Väike-Maarja Kanepi Põlva Räpina Häädemeeste Kihnu Lääneranna Põhja-Pärnumaa Saarde Tori Kehtna Kohila
 Märjamaa Rapla Muhu Ruhnu Saaremaa Elva Kambja Kastre Luunja Nõo Peipsiääre Tartu Otepää Tõrva Valga Mulgi Põhja-Sakala Viljandi Antsla Rõuge Setomaa Võru""".split()} | {
 t + ' City' for t in 'Keila Loksa Maardu Tallinn Kohtla-Järve Narva Narva-Jõesuu Sillamäe Paide Haapsalu Rakvere Pärnu Tartu Viljandi Võru'.split()} | {'Tallinn'}     # the 79 since the reform of 2017
SHIRE = set('Cambridgeshire Derbyshire Devon Essex Gloucestershire Hampshire Hertfordshire Kent Lancashire Leicestershire Lincolnshire Norfolk Nottinghamshire Oxfordshire Staffordshire Suffolk Surrey Warwickshire Worcestershire'.split()) | {'East Sussex', 'West Sussex'}
ONLY = {'municipality of Estonia': lambda u: u[1] in EE,
        'district or unitary area of England': lambda u: u[4],      # the rest are areas planned for 2028
        'county of England with a county council': lambda u: u[1] in SHIRE,
        'county of Ireland': lambda u: u[4],                         # the rest are the two old Tipperaries and the like
        'council area of Scotland': lambda u: u[0] < 131000000,
        'territorial authority of New Zealand': lambda u: 'Borough' not in u[1] and u[0] not in (124733914, 86771569)}
# Turkey's list of municipalities holds hundreds of small towns turned into neighbourhoods in 2014, undated: only its metropolitan ones are taken
METRO = set('Adana Ankara Antalya Aydın Balıkesir Bursa Denizli Diyarbakır Erzurum Eskişehir Gaziantep Hatay İstanbul Istanbul İzmir Kahramanmaraş Kayseri Kocaeli Konya Malatya Manisa Mardin Mersin Muğla Ordu Sakarya Samsun Şanlıurfa Tekirdağ Trabzon Van'.split())
ONLY['municipality of Turkey'] = lambda u: re.sub(r' (Metropolitan Municipality|Metropolitan|Municipality|Province)$', '', u[1]) in METRO
ONE = {'EST', 'NZL', 'TUR', 'GHA'}      # one place may have two items there; the one kept has a council on record, a position, and is the newer
def tidy(D):
    out = {}; near = lambda a, b: a[2] is None or b[2] is None or abs(a[2] - b[2]) + abs(a[3] - b[3]) < .7
    seen = collections.defaultdict(list)
    def core(n):
        n = 'Lower Hutt City' if n == 'Hutt City Council' else n
        for x in ('council|municipality|province', 'district|city|municipal|metropolitan', 'municipal|metropolitan'): n = re.sub(r'(?i)\s+(%s)$' % x, '', n)
        return n.strip().lower()
    for key in sorted(D, key=lambda k: 'district centre' not in k):
        d = D[key]; iso, unit = key.split(' ', 1); us = [u for u in d['units'] if unit not in ONLY or ONLY[unit](u)]
        if iso in ONE:
            keep = []
            for u in sorted(us, key=lambda u: (not u[4], u[2] is None, -u[0])):
                k = (iso, u[1].lower() if iso == 'EST' else core(u[1]))
                if any(iso == 'NZL' or near(u, v) for v in seen[k]): continue
                seen[k].append(u); keep.append(u)
            us = sorted(keep)
        if iso == 'NZL': us = [[u[0], {'Rotorua Lakes Council': 'Rotorua Lakes District', 'Hutt City Council': 'Lower Hutt City'}.get(u[1], re.sub(' Council$', '', u[1])), *u[2:]] for u in us]
        out[key] = {**d, 'units': us}
    return out
if __name__ == '__main__': main(sys.argv[1])
