"""Ask Wikidata (query.wikidata.org) for every body of each kind the map shows.
    python3 fetch_wikidata.py RAW_DIR [kind ...]
One file per kind is written to RAW_DIR as wd_<kind>.json. Nothing is filtered here except bodies Wikidata
records as dissolved, abolished or replaced; build.py does the sorting."""
import sys, json, os, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import q
RAW = sys.argv[1]
# kind -> the Wikidata classes whose instances (and instances of their subclasses) are asked for
KINDS = {
    'legislature': ['Q11204'],
    'committee': ['Q2986700', 'Q7447671', 'Q112967657', 'Q139796288', 'Q28169384'],
    'group': ['Q848197', 'Q14565252', 'Q751892', 'Q2052852', 'Q16802107'],
    'intl': ['Q97374157', 'Q2627141'],
    'audit': ['Q43306178', 'Q43306197'],
    'ombudsman': ['Q169180', 'Q4806410', 'Q3511443'],
    'election': ['Q935741'],
    'anticorruption': ['Q4774348'],
    'concourt': ['Q32766'],
    'supcourt': ['Q190752'],
    'library': ['Q2052886'],
    'council': ['Q701632', 'Q3154693', 'Q3505887', 'Q17353587', 'Q48996593', 'Q44849838', 'Q2647159'],
}
IDS = """SELECT DISTINCT ?x WHERE { ?x wdt:P31/wdt:P279* wd:%s .
  FILTER NOT EXISTS { ?x wdt:P576 [] } FILTER NOT EXISTS { ?x wdt:P1366 [] } FILTER NOT EXISTS { ?x wdt:P582 [] } FILTER NOT EXISTS { ?x wdt:P2669 [] } }"""
BODY = """
SELECT ?x ?xLabel ?cls ?clsLabel ?any ?iso ?ll ?hqll ?web ?part ?partLabel ?jur ?jurLabel ?juriso ?chair ?chairLabel ?seats ?inc ?adm ?admLabel WHERE {
  VALUES ?x { %s }
  OPTIONAL { ?x wdt:P31 ?cls }
  OPTIONAL { ?x wdt:P1705 ?any }
  OPTIONAL { ?x wdt:P17 ?c . ?c wdt:P298 ?iso }
  OPTIONAL { ?x wdt:P625 ?ll }
  OPTIONAL { ?x wdt:P159 ?hq . ?hq wdt:P625 ?hqll }
  OPTIONAL { ?x wdt:P856 ?web }
  OPTIONAL { ?x wdt:P361 ?part }
  OPTIONAL { ?x wdt:P1001 ?jur . OPTIONAL { ?jur wdt:P298 ?juriso } }
  OPTIONAL { ?x wdt:P488 ?chair }
  OPTIONAL { ?x wdt:P1342 ?seats }
  OPTIONAL { ?x wdt:P571 ?inc }
  OPTIONAL { ?x wdt:P131 ?adm }
  SERVICE wikibase:label { bd:serviceParam wikibase:language "en,mul,fr,es,de,pt,ru,ar,zh,ja" }
}"""
for kind in (sys.argv[2:] or list(KINDS)):
    if os.path.exists('%s/wd_%s.json' % (RAW, kind)): continue
    xs = set()
    for root in KINDS[kind]:
        xs |= {r['x'] for r in q.run(IDS % root, 'wdqs', timeout=120)}; time.sleep(1)
    xs = sorted(x for x in xs if x.startswith('Q'))
    rows = []
    for k in range(0, len(xs), 250):
        rows += q.run(BODY % ' '.join('wd:' + x for x in xs[k:k + 250]), 'wdqs', timeout=120); time.sleep(1.5)
    json.dump(rows, open('%s/wd_%s.json' % (RAW, kind), 'w'), ensure_ascii=False)
    print(kind, len(xs), len(rows), flush=True)
