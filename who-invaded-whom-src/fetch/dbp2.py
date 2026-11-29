import subprocess, json, sys, time
PRE = "PREFIX dbo: <http://dbpedia.org/ontology/> PREFIX dbp: <http://dbpedia.org/property/> PREFIX geo: <http://www.w3.org/2003/01/geo/wgs84_pos#> PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#> PREFIX foaf: <http://xmlns.com/foaf/0.1/> "
def q(body, name):
    rows, off = [], 0
    while True:
        query = PRE + "SELECT * WHERE { { SELECT DISTINCT " + body + " } } LIMIT 10000 OFFSET %d" % off
        for t in range(4):
            r = subprocess.run(["curl", "-s", "-m", "170", "-G", "https://dbpedia.org/sparql", "--data-urlencode", "format=application/sparql-results+json", "--data-urlencode", "timeout=120000", "--data-urlencode", "query=" + query], capture_output=True, text=True)
            try: b = json.loads(r.stdout)["results"]["bindings"]; break
            except Exception as e: print("retry", name, off, r.stdout[:200], file=sys.stderr); time.sleep(8); b = None
        if b is None: raise SystemExit("failed " + name)
        rows += [{k: v["value"] for k, v in x.items()} for x in b]
        print(name, off, len(b), file=sys.stderr)
        if len(b) < 10000: break
        off += 10000
    json.dump(rows, open(name + ".json", "w"))
    return rows
A = "?b a dbo:MilitaryConflict . "
q("?b ?res WHERE { " + A + "?b dbo:result ?res } ORDER BY ?b", "a_res")
q("?b ?w ?wl WHERE { " + A + "?b dbo:isPartOfMilitaryConflict ?w . OPTIONAL { ?w rdfs:label ?wl FILTER(lang(?wl)='en') } } ORDER BY ?b ?w", "a_part")
q("?b ?c WHERE { " + A + "?b dbo:combatant ?c } ORDER BY ?b ?c", "a_comb")
