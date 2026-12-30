"""Round 8: legislators whose Wikidata entry lists a conviction, with a place tied to the person.
Writes data/wikidata_convictions_r8.json. For each person: the crimes listed, country codes, the English article,
and three kinds of place with coordinates: the constituency named on the seat (P768), the place of birth (P19)
and the capital of the country. The build uses the first that exists.
Usage: python3 fetch_convictions.py <out.json>"""
import json, sys, time, urllib.request, urllib.parse
UA = {'User-Agent': 'story-map-build/1.0 (research script)', 'Accept': 'application/sparql-results+json'}
def sparql(q, tries=5):
    for k in range(tries):
        try:
            req = urllib.request.Request('https://query.wikidata.org/sparql', data=urllib.parse.urlencode({'query': q}).encode(), headers=UA)
            return json.load(urllib.request.urlopen(req, timeout=180))['results']['bindings']
        except Exception as e:
            print('retry', k, str(e)[:120], file=sys.stderr); time.sleep(8 * (k + 1))
    raise SystemExit('query failed')
def v(b, k): return b[k]['value'] if k in b else ''
def q(u): return u.rsplit('/', 1)[-1]

rows = sparql('SELECT DISTINCT ?p ?crime WHERE { ?p wdt:P1399 ?crime ; wdt:P39 ?pos . ?pos wdt:P279* wd:Q4175034 . }')
P = {}
for b in rows: P.setdefault(q(v(b, 'p')), {'cr': set()})['cr'].add(q(v(b, 'crime')))
print(len(P), 'people', file=sys.stderr)
ids = sorted(P)
crimes = sorted({c for d in P.values() for c in d['cr']})
CL = {}
for i in range(0, len(crimes), 200):
    for b in sparql('SELECT ?c ?cLabel WHERE { VALUES ?c {' + ' '.join('wd:' + c for c in crimes[i:i + 200]) + '} SERVICE wikibase:label { bd:serviceParam wikibase:language "en,mul,fr,es,de,pt,it" } }'):
        CL[q(v(b, 'c'))] = v(b, 'cLabel')
for i in range(0, len(ids), 150):
    vals = ' '.join('wd:' + x for x in ids[i:i + 150])
    for b in sparql('SELECT ?p ?pLabel ?pDescription ?dob ?dod ?art ?iso ?cLabel ?cap WHERE { VALUES ?p {' + vals + '} OPTIONAL{?p wdt:P569 ?dob} OPTIONAL{?p wdt:P570 ?dod} '
                    'OPTIONAL{?art schema:about ?p ; schema:isPartOf <https://en.wikipedia.org/>} OPTIONAL{?p wdt:P27 ?c . ?c wdt:P298 ?iso . OPTIONAL{?c wdt:P36 ?k . ?k wdt:P625 ?cap}} '
                    'SERVICE wikibase:label { bd:serviceParam wikibase:language "en,mul,fr,es,de,pt,it" } }'):
        d = P[q(v(b, 'p'))]
        d['n'] = v(b, 'pLabel'); d['d'] = v(b, 'pDescription'); d['dob'] = v(b, 'dob')[:4]; d['dod'] = v(b, 'dod')[:4]; d['art'] = v(b, 'art')
        if v(b, 'iso'):
            d.setdefault('iso', []); d.setdefault('c', []); d.setdefault('cap', {})
            if v(b, 'iso') not in d['iso']: d['iso'].append(v(b, 'iso')); d['c'].append(v(b, 'cLabel'))
            if v(b, 'cap'): d['cap'].setdefault(v(b, 'iso'), v(b, 'cap'))
    for b in sparql('SELECT ?p ?bLabel ?bc WHERE { VALUES ?p {' + vals + '} ?p wdt:P19 ?b . ?b wdt:P625 ?bc . SERVICE wikibase:label { bd:serviceParam wikibase:language "en,mul,fr,es,de,pt,it" } }'):
        P[q(v(b, 'p'))].setdefault('birth', [v(b, 'bLabel'), v(b, 'bc')])
    for b in sparql('SELECT ?p ?dLabel ?dc ?posLabel WHERE { VALUES ?p {' + vals + '} ?p p:P39 ?st . ?st ps:P39 ?pos ; pq:P768 ?d . ?pos wdt:P279* wd:Q4175034 . ?d wdt:P625 ?dc . SERVICE wikibase:label { bd:serviceParam wikibase:language "en,mul,fr,es,de,pt,it" } }'):
        P[q(v(b, 'p'))].setdefault('seat', [v(b, 'dLabel'), v(b, 'dc'), v(b, 'posLabel')])
    for b in sparql('SELECT ?p ?posLabel ?jLabel ?jc WHERE { VALUES ?p {' + vals + '} ?p wdt:P39 ?pos . ?pos wdt:P279* wd:Q4175034 . OPTIONAL { ?pos wdt:P1001 ?j . ?j wdt:P625 ?jc } SERVICE wikibase:label { bd:serviceParam wikibase:language "en,mul,fr,es,de,pt,it" } }'):
        d = P[q(v(b, 'p'))]; d.setdefault('pos', [])
        e = [v(b, 'posLabel'), v(b, 'jLabel'), v(b, 'jc')]
        if e not in d['pos']: d['pos'].append(e)
    print(i, file=sys.stderr); time.sleep(1.5)
out = []
for k, d in P.items():
    d['q'] = k; d['cr'] = sorted(CL.get(c, c) for c in d['cr']); out.append(d)
json.dump(out, open(sys.argv[1], 'w'), ensure_ascii=False)
print(len(out), 'written', file=sys.stderr)
