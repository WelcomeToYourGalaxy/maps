import sys, json, urllib.request, urllib.parse, time
PFX = """PREFIX wd: <http://www.wikidata.org/entity/>
PREFIX wdt: <http://www.wikidata.org/prop/direct/>
PREFIX p: <http://www.wikidata.org/prop/>
PREFIX ps: <http://www.wikidata.org/prop/statement/>
PREFIX pq: <http://www.wikidata.org/prop/qualifier/>
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
PREFIX schema: <http://schema.org/>
PREFIX wikibase: <http://wikiba.se/ontology#>
PREFIX bd: <http://www.bigdata.com/rdf#>
PREFIX mwapi: <https://www.mediawiki.org/ontology#API/>
"""
def run(q, ep='qlever', timeout=300):
    url = {'qlever': 'https://qlever.dev/api/wikidata', 'wdqs': 'https://query.wikidata.org/sparql'}[ep]
    data = urllib.parse.urlencode({'query': PFX + q}).encode()
    for k in range(4):
        try:
            r = urllib.request.Request(url, data=data, headers={'Accept': 'application/sparql-results+json', 'User-Agent': 'WelcomeToYourGalaxy-maps/1.0 (civic education map build)'})
            d = json.load(urllib.request.urlopen(r, timeout=timeout))
            out = []
            for b in d['results']['bindings']:
                out.append({k: v['value'].replace('http://www.wikidata.org/entity/', '') for k, v in b.items()})
            return out
        except Exception as e:
            err = e; time.sleep(3 + 5 * k)
    raise err
if __name__ == '__main__':
    q = sys.stdin.read(); rows = run(q, sys.argv[1] if len(sys.argv) > 1 else 'qlever')
    print(len(rows)); print(json.dumps(rows[:int(sys.argv[2]) if len(sys.argv) > 2 else 40], ensure_ascii=False, indent=0))
