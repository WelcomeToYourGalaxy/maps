import sys,json,time,collections
sys.path.insert(0,'legislative-bodies-src/tools'); import q
LAB='SERVICE wikibase:label { bd:serviceParam wikibase:language "en,mul,fr,es,de,pt,ru,ar,zh,ja" }'
rows=q.run('SELECT ?x ?code ?ciso WHERE { ?x wdt:P300 ?code . FILTER NOT EXISTS { ?x wdt:P576 [] } OPTIONAL { ?x wdt:P17 ?c . ?c wdt:P298 ?ciso } }','wdqs',timeout=120)
print('codes',len(rows)); xs=sorted({r['x'] for r in rows}); out={}
for r in rows: out.setdefault(r['x'],{'code':r['code'],'c':[]})['c'].append(r.get('ciso',''))
for k in range(0,len(xs),200):
    v=' '.join('wd:'+x for x in xs[k:k+200])
    for r in q.run('''SELECT ?x ?xLabel ?ll ?capll ?cls ?clsLabel ?in WHERE { VALUES ?x { %s } OPTIONAL { ?x wdt:P625 ?ll } OPTIONAL { ?x wdt:P36 ?cap . ?cap wdt:P625 ?capll } OPTIONAL { ?x wdt:P31 ?cls } OPTIONAL { ?x wdt:P131 ?in } %s }'''%(v,LAB),'wdqs',timeout=120):
        o=out[r['x']]; o['n']=r.get('xLabel'); o['ll']=r.get('ll'); o['cap']=r.get('capll'); o.setdefault('cls',{})[r.get('cls','')]=r.get('clsLabel',''); o.setdefault('in',[]); 
        if r.get('in') and r['in'] not in o['in']: o['in'].append(r['in'])
    time.sleep(1.2)
    for r in q.run('''SELECT ?x ?b ?bLabel ?web ?seats ?dis WHERE { VALUES ?x { %s } { ?x wdt:P194 ?b } UNION { ?b wdt:P1001 ?x ; wdt:P31/wdt:P279* wd:Q11204 } OPTIONAL { ?b wdt:P856 ?web } OPTIONAL { ?b wdt:P1342 ?seats } OPTIONAL { ?b wdt:P576 ?dis } %s }'''%(v,LAB),'wdqs',timeout=120):
        out[r['x']].setdefault('legs',{})[r['b']]=[r.get('bLabel',''),r.get('web',''),r.get('seats',''),r.get('dis','')]
    time.sleep(1.2); print(k,flush=True)
json.dump(out,open('probe/div.json','w'),ensure_ascii=False)
