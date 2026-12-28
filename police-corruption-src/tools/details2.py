import json, sys, time, re
from wdq import sparql
qs_file, out = sys.argv[1], sys.argv[2]
qs = json.load(open(qs_file))
try: det = json.load(open(out))
except Exception: det = {}
qs = [q for q in qs if q not in det]
print('to fetch', len(qs), flush=True)
def pt(w):
    m = re.match(r'Point\(([-\d.eE]+) ([-\d.eE]+)\)', w or ''); return [round(float(m.group(1)), 4), round(float(m.group(2)), 4)] if m else None
for i in range(0, len(qs), 80):
    b = qs[i:i + 80]
    q = '''SELECT ?item (SAMPLE(?wl) AS ?work) (SAMPLE(?ec) AS ?emp) (SAMPLE(?eh) AS ?emph) (SAMPLE(?ea) AS ?empa) (SAMPLE(?rc) AS ?res) (SAMPLE(?bc) AS ?birth) (MIN(?cv) AS ?conv) (MIN(?ev) AS ?evt) (MIN(?en) AS ?end) (SAMPLE(?lab) AS ?label) (SAMPLE(?enw) AS ?entitle) WHERE {
      VALUES ?item { %s }
      OPTIONAL { ?item wdt:P937 ?w . ?w wdt:P625 ?wl } OPTIONAL { ?item wdt:P108 ?e . OPTIONAL { ?e wdt:P625 ?ec } OPTIONAL { ?e wdt:P159 ?h . ?h wdt:P625 ?eh } OPTIONAL { ?e wdt:P131 ?a . ?a wdt:P625 ?ea } }
      OPTIONAL { ?item wdt:P551 ?r . ?r wdt:P625 ?rc } OPTIONAL { ?item wdt:P19 ?bp . ?bp wdt:P625 ?bc }
      OPTIONAL { ?item p:P1399 ?cs . ?cs pq:P585 ?cv } OPTIONAL { ?item p:P793 ?es . ?es pq:P585 ?ev } OPTIONAL { ?item wdt:P582 ?en }
      OPTIONAL { ?item rdfs:label ?lab FILTER(LANG(?lab) = "en") } OPTIONAL { ?sl schema:about ?item ; schema:isPartOf <https://en.wikipedia.org/> ; schema:name ?enw } } GROUP BY ?item''' % ' '.join('wd:' + x for x in b)
    r = sparql(q)
    if r is None: print('FAIL', i, flush=True); continue
    for x in r:
        k = x['item']['value'].rsplit('/', 1)[1]; g = lambda n: x.get(n, {}).get('value')
        y = lambda n: (g(n) or '')[:4] if re.match(r'\d{4}', g(n) or '') else ''
        det[k] = {'work': pt(g('work')), 'emp': pt(g('emp')) or pt(g('emph')) or pt(g('empa')), 'res': pt(g('res')), 'birth': pt(g('birth')), 'conv': y('conv'), 'evt': y('evt'), 'end': y('end'), 'label': g('label'), 'entitle': g('entitle')}
    for k in b: det.setdefault(k, {})
    json.dump(det, open(out, 'w')); print(i, len(det), flush=True); time.sleep(2)
