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
def level(iso, cls):
    lang = LANG.get(iso, 'es'); out = {}
    for c in cls:
        for r in q.run('''SELECT ?x ?ll ?en ?mul ?loc ?leg WHERE { ?x p:P31 ?s . ?s ps:P31 wd:%s . MINUS { ?s pq:P582 ?e1 } MINUS { ?x wdt:P576 ?e2 }
          OPTIONAL { ?x wdt:P625 ?ll } OPTIONAL { ?x rdfs:label ?en . FILTER(LANG(?en) = "en") } OPTIONAL { ?x rdfs:label ?mul . FILTER(LANG(?mul) = "mul") }
          OPTIONAL { ?x rdfs:label ?loc . FILTER(LANG(?loc) = "%s") } OPTIONAL { ?x wdt:P194 ?leg } }''' % (c, lang), 'qlever', timeout=240):
            u = out.setdefault(r['x'], ['', None, None, []])
            u[0] = u[0] or r.get('en') or r.get('mul') or r.get('loc') or ''
            m = re.match(r'(?i)point\(([-\d.eE]+) ([-\d.eE]+)\)', r.get('ll', ''))
            if m and u[1] is None: u[1], u[2] = round(float(m[2]), 3), round(float(m[1]), 3)
            if r.get('leg') and r['leg'] not in u[3]: u[3].append(r['leg'])
        time.sleep(1)
    return [[int(k[1:]), *v] for k, v in sorted(out.items(), key=lambda kv: int(kv[0][1:])) if v[0]]
def main(raw):
    p = raw + '/local_units.json'; D = json.load(open(p)) if os.path.exists(p) else {}
    law = json.load(open(os.path.join(HERE, '..', '..', 'tools', 'local_bodies.json')))['c']; tot = 0
    for iso, c in law.items():
        for l in c['levels']:
            cls = [x for x in l['cls'] if x not in STATE]
            if not cls or not l.get('c'): continue
            key = iso + ' ' + '+'.join(cls)
            try:
                us = level(iso, cls); old = len(D.get(key, {}).get('units', []))
                if not us or len(us) < .85 * old: raise ValueError('%d units, %d last time' % (len(us), old))
                D[key] = {'read': datetime.date.today().isoformat(), 'units': us}; tot += len(us)
                print(key, l['unit'], len(us), 'no place', sum(1 for u in us if u[1] is None), 'with a council on Wikidata', sum(1 for u in us if u[4]), flush=True)
            except Exception as e: print(key, l['unit'], 'not read:', str(e)[:200], flush=True)
    json.dump(D, open(p, 'w'), ensure_ascii=False, separators=(',', ':')); print('units', tot)
if __name__ == '__main__': main(sys.argv[1])
