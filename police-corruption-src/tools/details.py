import json, sys, time, re
from wdq import sparql
src = sys.argv[1]; out = sys.argv[2]
arts = json.load(open(src))['arts']
try: det = json.load(open(out))
except Exception: det = {}
qs = sorted({a['q'] for a in arts.values() if a.get('q') and a['q'].startswith('Q')} - set(det))
print('to fetch', len(qs), flush=True)
def pt(w):
    m = re.match(r'Point\(([-\d.eE]+) ([-\d.eE]+)\)', w or ''); return [round(float(m.group(1)), 4), round(float(m.group(2)), 4)] if m else None
for i in range(0, len(qs), 120):
    b = qs[i:i + 120]
    q = '''SELECT ?item ?desc (SAMPLE(?c1) AS ?coord) (SAMPLE(?iso1) AS ?iso) (SAMPLE(?lc1) AS ?loc) (SAMPLE(?ad1) AS ?adm) (SAMPLE(?pd1) AS ?pod) (SAMPLE(?ci1) AS ?cit) (MIN(?t1) AS ?t) (MIN(?s1) AS ?s) (MIN(?d1) AS ?dod) (SAMPLE(?in1) AS ?inst) WHERE {
      VALUES ?item { %s }
      OPTIONAL { ?item wdt:P625 ?c1 } OPTIONAL { ?item wdt:P17 ?cc . ?cc wdt:P298 ?iso1 }
      OPTIONAL { ?item wdt:P276 ?l . ?l wdt:P625 ?lc1 } OPTIONAL { ?item wdt:P131 ?a . ?a wdt:P625 ?ad1 }
      OPTIONAL { ?item wdt:P20 ?p . ?p wdt:P625 ?pd1 } OPTIONAL { ?item wdt:P27 ?ct . ?ct wdt:P298 ?ci1 }
      OPTIONAL { ?item wdt:P585 ?t1 } OPTIONAL { ?item wdt:P580 ?s1 } OPTIONAL { ?item wdt:P570 ?d1 } OPTIONAL { ?item wdt:P31 ?in1 }
      OPTIONAL { ?item schema:description ?desc FILTER(LANG(?desc) = "en") } } GROUP BY ?item ?desc''' % ' '.join('wd:' + x for x in b)
    r = sparql(q)
    if r is None: print('FAIL batch', i, flush=True); continue
    got = set()
    for x in r:
        k = x['item']['value'].rsplit('/', 1)[1]; got.add(k); g = lambda n: x.get(n, {}).get('value')
        det[k] = {'desc': g('desc'), 'coord': pt(g('coord')), 'iso': g('iso'), 'loc': pt(g('loc')), 'adm': pt(g('adm')), 'pod': pt(g('pod')), 'cit': g('cit'),
                  't': (g('t') or '')[:4], 's': (g('s') or '')[:4], 'dod': (g('dod') or '')[:4], 'inst': (g('inst') or '').rsplit('/', 1)[-1]}
    for k in b:
        if k not in got: det[k] = {}
    json.dump(det, open(out, 'w')); print(i, len(det), flush=True); time.sleep(1.5)
