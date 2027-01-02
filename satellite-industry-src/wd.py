import json, re, time, urllib.request, urllib.parse, sys, unicodedata
UA={'User-Agent':'WelcomeToYourGalaxyMaps/1.0 (https://welcometoyourgalaxy.github.io/maps/; satellite industry map build)','Accept':'application/sparql-results+json'}
def sparql(q,tries=4):
    for i in range(tries):
        try:
            req=urllib.request.Request('https://query.wikidata.org/sparql',data=urllib.parse.urlencode({'query':q}).encode(),headers=UA)
            return json.load(urllib.request.urlopen(req,timeout=90))['results']['bindings']
        except Exception as e:
            print('retry',i,str(e)[:100],flush=True); time.sleep(8*(i+1))
    return []
def norm(s):
    s=unicodedata.normalize('NFKD',s).encode('ascii','ignore').decode().lower()
    s=re.sub(r'[^a-z0-9 ]',' ',s.replace('&',' and '))
    s=re.sub(r'\b(inc|incorporated|corp|corporation|co|company|ltd|limited|llc|plc|gmbh|ag|sa|s a|srl|spa|bv|nv|as|ab|oy|kk|pte|pty|the|jsc|ojsc|pjsc|holdings|holding|group)\b',' ',s)
    return re.sub(r'\s+',' ',s).strip()
if __name__=='__main__':
    G=json.load(open('gcat_orgs.json'))['rows']
    ENT=json.load(open('../space-src/data/entities.json'))['rows']
    names={}
    for r in G:
        for n in [r['nm'],r['un'],r.get('hn','')]+[p[1] for p in r['phases']]+[p[4] for p in r['phases']]:
            if n and n!='-' and len(n)>3: names.setdefault(n,set()).add(r['u'])
    L=sorted(names); print(len(L),'names',flush=True)
    cand={}   # qid -> set(names)
    for i in range(0,len(L),60):
        b=L[i:i+60]
        vals=' '.join('"%s"@en'%n.replace('\\','').replace('"','') for n in b)
        q='SELECT ?item ?n WHERE { VALUES ?n { %s } { ?item rdfs:label ?n } UNION { ?item skos:altLabel ?n } }'%vals
        for x in sparql(q):
            cand.setdefault(x['item']['value'].rsplit('/',1)[1],set()).add(x['n']['value'])
        if i%600==0: print(i,len(cand),flush=True)
        time.sleep(1.2)
    for o in ENT:
        if o.get('q'): cand.setdefault(o['q'],set())
    json.dump({k:sorted(v) for k,v in cand.items()},open('wd_cand.json','w'))
    Q=sorted(cand); out={}
    for i in range(0,len(Q),120):
        vals=' '.join('wd:'+x for x in Q[i:i+120])
        q='''SELECT ?item ?itemLabel ?cc ?countryLabel (GROUP_CONCAT(DISTINCT ?t;separator="|") AS ?types) (SAMPLE(?web) AS ?w) (SAMPLE(?inc) AS ?y) (SAMPLE(?coord) AS ?co) (SAMPLE(?hqLabel) AS ?hq) (SAMPLE(?art) AS ?wp) (SAMPLE(?desc) AS ?d)
        (GROUP_CONCAT(DISTINCT ?exL;separator="|") AS ?ex) (GROUP_CONCAT(DISTINCT ?tick;separator="|") AS ?tk) WHERE { VALUES ?item { %s }
          OPTIONAL { ?item wdt:P17 ?country. ?country wdt:P297 ?cc. ?country rdfs:label ?countryLabel FILTER(LANG(?countryLabel)="en") }
          OPTIONAL { ?item wdt:P31 ?t0. ?t0 rdfs:label ?t FILTER(LANG(?t)="en") }
          OPTIONAL { ?item wdt:P856 ?web } OPTIONAL { ?item wdt:P571 ?inc } OPTIONAL { ?item wdt:P625 ?coord }
          OPTIONAL { ?item wdt:P159 ?hq0. ?hq0 rdfs:label ?hqLabel FILTER(LANG(?hqLabel)="en") }
          OPTIONAL { ?art schema:about ?item; schema:isPartOf <https://en.wikipedia.org/> }
          OPTIONAL { ?item schema:description ?desc FILTER(LANG(?desc)="en") }
          OPTIONAL { ?item p:P414 ?exs. ?exs ps:P414 ?ex0. ?ex0 rdfs:label ?exL FILTER(LANG(?exL)="en") OPTIONAL { ?exs pq:P249 ?tick } }
          ?item rdfs:label ?itemLabel FILTER(LANG(?itemLabel)="en") } GROUP BY ?item ?itemLabel ?cc ?countryLabel'''%vals
        for x in sparql(q):
            k=x['item']['value'].rsplit('/',1)[1]; out.setdefault(k,{}).update({a:b['value'] for a,b in x.items() if a!='item'})
        # statements with qualifiers: revenue, employees, parents, owners
        q2='''SELECT ?item ?p ?v ?vLabel ?date ?unitLabel WHERE { VALUES ?item { %s } VALUES (?pp ?ps ?p) { (p:P2139 psv:P2139 "rev") (p:P1128 psv:P1128 "emp") }
          ?item ?pp ?s. ?s ?ps ?vn. ?vn wikibase:quantityAmount ?v. OPTIONAL { ?vn wikibase:quantityUnit ?unit. ?unit rdfs:label ?unitLabel FILTER(LANG(?unitLabel)="en") } OPTIONAL { ?s pq:P585 ?date } }'''%vals
        for x in sparql(q2):
            k=x['item']['value'].rsplit('/',1)[1]; out.setdefault(k,{}).setdefault(x['p']['value'],[]).append([x['v']['value'],x.get('date',{}).get('value','')[:10],x.get('unitLabel',{}).get('value','')])
        q3='''SELECT ?item ?p ?o ?oLabel ?end WHERE { VALUES ?item { %s } VALUES (?pp ?ps ?p) { (p:P749 ps:P749 "par") (p:P127 ps:P127 "own") }
          ?item ?pp ?s. ?s ?ps ?o. ?o rdfs:label ?oLabel FILTER(LANG(?oLabel)="en") OPTIONAL { ?s pq:P582 ?end } }'''%vals
        for x in sparql(q3):
            k=x['item']['value'].rsplit('/',1)[1]; out.setdefault(k,{}).setdefault(x['p']['value'],[]).append([x['o']['value'].rsplit('/',1)[1],x['oLabel']['value'],x.get('end',{}).get('value','')[:10]])
        print('props',i,len(out),flush=True); time.sleep(1.5)
    json.dump(out,open('wd_props.json','w'),ensure_ascii=False)
    print('done',len(out))
