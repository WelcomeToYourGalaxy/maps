import sys; sys.path.insert(0,'legislative-bodies-src/tools'); import q
for c in 'Q13626398 Q3350075 Q2198484 Q60849925 Q2661988 Q634099'.split():
    n=q.run('SELECT ?l WHERE { wd:%s rdfs:label ?l . FILTER(LANG(?l) IN ("en","ru")) }'%c,'wdqs',timeout=60)
    k=q.run('''SELECT (COUNT(DISTINCT ?x) AS ?n) (COUNT(DISTINCT ?y) AS ?m) (COUNT(DISTINCT ?z) AS ?w) WHERE { ?x p:P31 ?s . ?s ps:P31 wd:%s . MINUS { ?s pq:P582 [] } MINUS { ?x wdt:P576 [] } OPTIONAL { ?x wdt:P625 [] . BIND(?x AS ?y) } OPTIONAL { ?x wdt:P1366 [] . BIND(?x AS ?z) } }'''%c,'wdqs',timeout=60)
    s=q.run('SELECT ?l WHERE { ?x wdt:P31 wd:%s ; rdfs:label ?l . FILTER(LANG(?l)="ru") } LIMIT 5'%c,'wdqs',timeout=60)
    print(c,[a['l'] for a in n],k,[a['l'] for a in s],flush=True)
