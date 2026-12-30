"""Second pass over Wikidata (query.wikidata.org), run after fetch_wikidata.py.
    python3 fetch_wikidata_extra.py RAW_DIR
Writes: wd_countries.json (capital, head of state, head of government, national legislature),
        wd_places.json (coordinates and level of every jurisdiction a body names),
        wd_heads.json (people Wikidata records as holding the office that heads a body, with no end date),
        wd_search_<kind>.json (bodies found by name where Wikidata has no class for them)."""
import sys, json, os, time, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import q
RAW = sys.argv[1]
def save(name, rows): json.dump(rows, open('%s/%s.json' % (RAW, name), 'w'), ensure_ascii=False); print(name, len(rows), flush=True)
def have(name): return os.path.exists('%s/%s.json' % (RAW, name))
def batches(xs, n=250):
    xs = sorted(xs)
    for k in range(0, len(xs), n): yield ' '.join('wd:' + x for x in xs[k:k + n])
LAB = 'SERVICE wikibase:label { bd:serviceParam wikibase:language "en,mul,fr,es,de,pt,ru,ar,zh,ja" }'

if not have('wd_countries'):
    save('wd_countries', q.run("""SELECT ?c ?cLabel ?iso ?cap ?capLabel ?capll ?hos ?hosLabel ?hosoff ?hosoffLabel ?hog ?hogLabel ?hogoff ?hogoffLabel ?leg ?legLabel ?pop WHERE {
      ?c wdt:P298 ?iso . FILTER NOT EXISTS { ?c wdt:P576 [] }
      OPTIONAL { ?c wdt:P36 ?cap . OPTIONAL { ?cap wdt:P625 ?capll } }
      OPTIONAL { ?c wdt:P35 ?hos } OPTIONAL { ?c wdt:P1906 ?hosoff }
      OPTIONAL { ?c wdt:P6 ?hog } OPTIONAL { ?c wdt:P1313 ?hogoff }
      OPTIONAL { ?c wdt:P194 ?leg } OPTIONAL { ?c wdt:P1082 ?pop }
      %s }""" % LAB, 'wdqs', timeout=120))

bodies = {}
for f in glob.glob(RAW + '/wd_*.json'):
    k = os.path.basename(f)[3:-5]
    if k in ('countries', 'places', 'heads', 'classes_excluded', 'gt_coords') or k.startswith('search_'): continue
    for r in json.load(open(f)): bodies.setdefault(r['x'], []).append(r)

if not have('wd_places'):
    pl = set()
    for rs in bodies.values():
        for r in rs:
            for k in ('jur', 'adm', 'part'):
                if r.get(k, '').startswith('Q'): pl.add(r[k])
    rows = []
    for b in batches(pl):
        rows += q.run("""SELECT ?x ?xLabel ?ll ?iso ?ciso ?sub ?cap ?capll ?hqll WHERE { VALUES ?x { %s }
          OPTIONAL { ?x wdt:P625 ?ll } OPTIONAL { ?x wdt:P298 ?iso } OPTIONAL { ?x wdt:P17 ?c . ?c wdt:P298 ?ciso } OPTIONAL { ?x wdt:P300 ?sub }
          OPTIONAL { ?x wdt:P36 ?cap . ?cap wdt:P625 ?capll } OPTIONAL { ?x wdt:P159 ?hq . ?hq wdt:P625 ?hqll } %s }""" % (b, LAB), 'wdqs', timeout=120); time.sleep(1.2)
    save('wd_places', rows)

if not have('wd_heads'):
    rows = []
    for b in batches(bodies.keys(), 200):
        rows += q.run("""SELECT ?x ?pos ?posLabel ?h ?hLabel ?from WHERE { VALUES ?x { %s } ?x wdt:P2388 ?pos .
          ?h p:P39 ?st . ?st ps:P39 ?pos . FILTER NOT EXISTS { ?st pq:P582 [] } FILTER NOT EXISTS { ?h wdt:P570 [] }
          OPTIONAL { ?st pq:P580 ?from } %s }""" % (b, LAB), 'wdqs', timeout=120); time.sleep(1.2)
    save('wd_heads', rows)

# Bodies Wikidata has an item for but no dependable class: found by name, kept only if the item has a country and is not dissolved.
SEARCH = {
    'audit': ['"court of audit"', '"court of accounts"', '"court of auditors"', '"audit office"', '"auditor general"', '"comptroller general"', '"accounts chamber"', '"audit institution"', '"state audit"', '"tribunal de cuentas"', '"cour des comptes"', '"board of audit"', '"audit service"', '"contraloría general"'],
    'budget': ['"parliamentary budget office"', '"parliamentary budget officer"', '"congressional budget office"', '"budget office" parliament', '"fiscal council"', '"legislative research service"', '"congressional research service"', '"parliamentary research service"'],
    'ombudsman': ['ombudsman', '"public defender" rights', '"defensoría del pueblo"', '"human rights commission" national', '"parliamentary commissioner"', '"public protector"', '"mediator of the republic"'],
    'ethics': ['"ethics committee" parliament', '"committee on standards"', '"office of congressional ethics"', '"commissioner for standards"', '"integrity commission"', '"ethics commissioner"', '"conflict of interest" commissioner', '"lobbying" registrar'],
}
for kind, terms in SEARCH.items():
    if have('wd_search_' + kind): continue
    found = set()
    for t in terms:
        for off in (0, 50, 100, 150):
            try:
                rs = q.run("""SELECT ?x WHERE { SERVICE wikibase:mwapi { bd:serviceParam wikibase:endpoint "www.wikidata.org"; wikibase:api "Search"; mwapi:srsearch '%s haswbstatement:P17'; mwapi:srlimit "50"; mwapi:sroffset "%d"; mwapi:srnamespace "0". ?x wikibase:apiOutputItem mwapi:title . } }""" % (t.replace("'", ""), off), 'wdqs', timeout=90)
            except Exception as e:
                print('search failed', t, off, e); break
            found |= {r['x'] for r in rs}; time.sleep(1)
            if len(rs) < 50: break
    import fetch_wikidata_body as fb
    rows = []
    for b in batches({x for x in found if x.startswith('Q')}):
        rows += q.run(fb.BODY2 % b, 'wdqs', timeout=120); time.sleep(1.2)
    save('wd_search_' + kind, rows)

# Coordinates for the bodies ../govtree/ places under a legislature and gives no location: the body's own, its seat,
# or the capital or centre of the place it legislates for.
if not have('wd_gt_coords'):
    need = set()
    for f in glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'govtree', 'Q*.json')):
        g = json.load(open(f))
        if not isinstance(g.get('n'), dict): continue
        for x, n in g['n'].items():
            if n.get('b') == 'leg' and not n.get('c'): need.add(x)
    rows = []
    for b in batches(need):
        rows += q.run("""SELECT ?x ?ll ?hqll ?capll ?jll WHERE { VALUES ?x { %s }
          OPTIONAL { ?x wdt:P625 ?ll } OPTIONAL { ?x wdt:P159 ?hq . ?hq wdt:P625 ?hqll }
          OPTIONAL { ?x wdt:P1001 ?j . OPTIONAL { ?j wdt:P36 ?cap . ?cap wdt:P625 ?capll } OPTIONAL { ?j wdt:P625 ?jll } } }""" % b, 'wdqs', timeout=120); time.sleep(1.2)
    save('wd_gt_coords', rows)

# The classes whose instances are not standing bodies: legislative terms, former entities, historical items, events, elections.
if not have('wd_classes_excluded'):
    out = {}
    for name, root in [('term', 'Q15238777'), ('former', 'Q15893266'), ('hist', 'Q3024240'), ('event', 'Q1656682'), ('election', 'Q40231')]:
        out[name] = sorted(r['c'] for r in q.run('SELECT DISTINCT ?c WHERE { ?c wdt:P279* wd:%s }' % root, 'wdqs', timeout=120)); time.sleep(2)
    json.dump(out, open(RAW + '/wd_classes_excluded.json', 'w')); print('wd_classes_excluded', {k: len(v) for k, v in out.items()})
