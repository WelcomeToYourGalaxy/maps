import json,re,os,time,urllib.request,urllib.parse,sys
UA={'User-Agent':'story-map-build/1.0 (research script)','Accept':'application/sparql-results+json'}
def sparql(q,tries=4):
    for t in range(tries):
        try:
            req=urllib.request.Request('https://query.wikidata.org/sparql',data=urllib.parse.urlencode({'query':q}).encode(),headers=UA)
            return json.load(urllib.request.urlopen(req,timeout=90))['results']['bindings']
        except Exception as e:
            print('retry',t,str(e)[:80],flush=True); time.sleep(8*(t+1))
    return None
QI=json.load(open('qiso.json')); IQ={v:k for k,v in QI.items()}
P=json.load(open('posts.json'))
# 1) parties for holders with Q ids
ids=sorted({h[1] for ps in P.values() for p in ps for h in p['h'] if re.match(r'Q\d+$',h[1])})
pp=json.load(open('party.json')) if os.path.exists('party.json') else {}
todo=[i for i in ids if i not in pp]; print('ids',len(ids),'todo',len(todo),flush=True)
for k in range(0,len(todo),250):
    b=todo[k:k+250]
    r=sparql('SELECT ?p ?party ?partyLabel ?s ?e WHERE { VALUES ?p {'+' '.join('wd:'+i for i in b)+'} ?p p:P102 ?st . ?st ps:P102 ?party . OPTIONAL{?st pq:P580 ?s} OPTIONAL{?st pq:P582 ?e} SERVICE wikibase:label { bd:serviceParam wikibase:language "en,mul,es,fr,de,pt,ru" } }')
    if r is None: continue
    for i in b: pp[i]=[]
    for x in r:
        pp[x['p']['value'].rsplit('/',1)[1]].append([x['party']['value'].rsplit('/',1)[1],x['partyLabel']['value'],x.get('s',{}).get('value','')[:10],x.get('e',{}).get('value','')[:10]])
    json.dump(pp,open('party.json','w'),ensure_ascii=False); print(k,len(r),flush=True); time.sleep(1.5)
# 2) countries with no members in the repo files: current holders from Wikidata
want=[a for a in sys.argv[1:]]
G=json.load(open('gap.json')) if os.path.exists('gap.json') else {}
for iso in want:
    if iso in G or iso not in IQ: continue
    r=sparql('SELECT ?p ?pLabel ?pos ?posLabel ?g ?gLabel ?s WHERE { ?pos wdt:P1001 wd:'+IQ[iso]+' ; wdt:P279* wd:Q4175034 . ?p p:P39 ?st . ?st ps:P39 ?pos ; pq:P580 ?s . FILTER(YEAR(?s)>=2019) FILTER NOT EXISTS {?st pq:P582 ?e} FILTER NOT EXISTS {?p wdt:P570 ?d} OPTIONAL{?st pq:P4100 ?g} SERVICE wikibase:label { bd:serviceParam wikibase:language "en,mul,es,fr,de,pt,ru" } }')
    if r is None: continue
    G[iso]=[[x['pLabel']['value'],x['p']['value'].rsplit('/',1)[1],x['posLabel']['value'],x.get('gLabel',{}).get('value',''),x.get('g',{}).get('value','').rsplit('/',1)[-1],x['s']['value'][:10]] for x in r]
    json.dump(G,open('gap.json','w'),ensure_ascii=False); print(iso,len(r),flush=True); time.sleep(1.5)
