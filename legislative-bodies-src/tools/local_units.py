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
LANG = {'ALB': 'sq', 'BGR': 'bg', 'BRA': 'pt', 'PRT': 'pt', 'CZE': 'cs', 'DEU': 'de', 'FRA': 'fr', 'HRV': 'hr', 'HUN': 'hu', 'IDN': 'id', 'ITA': 'it', 'JPN': 'ja', 'KOR': 'ko', 'LTU': 'lt', 'NLD': 'nl', 'NOR': 'nb', 'POL': 'pl', 'ROU': 'ro', 'RUS': 'ru', 'SRB': 'sr', 'SVK': 'sk', 'SWE': 'sv', 'UKR': 'uk'}
def ask(x):
    """QLever allows a limited number of questions a minute: wait and ask again when it says so."""
    for k in range(5):
        try: return q.run(x, 'qlever', timeout=240)
        except Exception as e:
            err = e
            if getattr(e, 'code', 0) != 429: raise
            time.sleep(40 + 20 * k)
    raise err
def units(iso, cls, no):
    lang = LANG.get(iso, 'es'); out = {}
    minus = ' '.join('MINUS { ?x wdt:P31/wdt:P279* wd:%s }' % c for c in no)
    for c in cls:
        for r in ask('''SELECT DISTINCT ?x ?ll ?en ?mul ?loc ?leg WHERE { ?x p:P31 ?s . ?s ps:P31/wdt:P279* wd:%s . MINUS { ?s pq:P582 ?e1 } MINUS { ?x wdt:P576 ?e2 } %s
          OPTIONAL { ?x wdt:P625 ?ll } OPTIONAL { ?x rdfs:label ?en . FILTER(LANG(?en) = "en") } OPTIONAL { ?x rdfs:label ?mul . FILTER(LANG(?mul) = "mul") }
          OPTIONAL { ?x rdfs:label ?loc . FILTER(LANG(?loc) = "%s") } OPTIONAL { ?x wdt:P194 ?leg } }''' % (c, minus, lang)):
            u = out.setdefault(r['x'], ['', None, None, []])
            u[0] = u[0] or r.get('en') or r.get('mul') or r.get('loc') or ''
            m = re.match(r'(?i)point\(([-\d.eE]+) ([-\d.eE]+)\)', r.get('ll', ''))
            if m and u[1] is None: u[1], u[2] = round(float(m[2]), 3), round(float(m[1]), 3)
            if r.get('leg') and r['leg'] not in u[3]: u[3].append(r['leg'])
        time.sleep(4)
    return out
def inside(cls, st):
    """which of the units lie in each of these states"""
    out = collections.defaultdict(set)
    for c in cls:
        for r in ask('SELECT DISTINCT ?x ?st WHERE { VALUES ?st { %s } ?x wdt:P31/wdt:P279* wd:%s . ?x wdt:P131+ ?st }' % (' '.join('wd:' + s for s in st), c)): out[r['st']].add(r['x'])
        time.sleep(4)
    return out
def main(raw):
    p = raw + '/local_units.json'; D = json.load(open(p)) if os.path.exists(p) else {}
    law = json.load(open(os.path.join(HERE, '..', '..', 'tools', 'local_bodies.json')))['c']; tot = 0
    for iso, c in law.items():
        groups = collections.defaultdict(list)
        for n, l in enumerate(c['levels']):
            cls = tuple(x for x in l['cls'] if x not in STATE)
            if cls and l.get('c'): groups[cls, tuple(l.get('notcls') or [])].append((n, l))
        for (cls, no), ls in groups.items():
            try:
                U = units(iso, cls, no); st = sorted({s for _, l in ls for s in (l.get('in') or []) + (l.get('notin') or [])}); IN = inside(cls, st) if st else {}
            except Exception as e: print(iso, cls, 'not read:', str(e)[:200], flush=True); continue
            for n, l in ls:
                key = iso + ' ' + l['unit']
                ks = {x for x in U if U[x][0] and (not l.get('in') or any(x in IN[s] for s in l['in'])) and not any(x in IN[s] for s in l.get('notin') or [])}
                old = len(D.get(key, {}).get('units', []))
                if not ks or len(ks) < .85 * old: print(key, 'not used:', len(ks), 'units,', old, 'last time', flush=True); continue
                D[key] = {'read': datetime.date.today().isoformat(), 'units': [[int(x[1:]), *U[x]] for x in sorted(ks, key=lambda x: int(x[1:]))]}; tot += len(ks)
                print(key, len(ks), 'no place', sum(1 for x in ks if U[x][1] is None), 'with a council on Wikidata', sum(1 for x in ks if U[x][3]), flush=True)
    json.dump(D, open(p, 'w'), ensure_ascii=False, separators=(',', ':')); print('units', tot)
if __name__ == '__main__': main(sys.argv[1])
