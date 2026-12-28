import json,re,os,time,urllib.request,urllib.parse
UA={'User-Agent':'story-map-build/1.0 (research script)','Accept':'application/sparql-results+json'}
def sparql(q,tries=4):
    for t in range(tries):
        try:
            req=urllib.request.Request('https://query.wikidata.org/sparql',data=urllib.parse.urlencode({'query':q}).encode(),headers=UA)
            return json.load(urllib.request.urlopen(req,timeout=90))['results']['bindings']
        except Exception as e:
            print('retry',t,str(e)[:80],flush=True); time.sleep(8*(t+1))
    return None
G=json.load(open('gap.json')); pp=json.load(open('party.json'))
ids=sorted({x[1] for v in G.values() for x in v if not x[3]}-set(pp)); print(len(ids),flush=True)
for k in range(0,len(ids),250):
    b=ids[k:k+250]
    r=sparql('SELECT ?p ?party ?partyLabel ?s ?e WHERE { VALUES ?p {'+' '.join('wd:'+i for i in b)+'} ?p p:P102 ?st . ?st ps:P102 ?party . OPTIONAL{?st pq:P580 ?s} OPTIONAL{?st pq:P582 ?e} SERVICE wikibase:label { bd:serviceParam wikibase:language "en,mul,es,fr,de,pt,ru" } }')
    if r is None: continue
    for i in b: pp[i]=[]
    for x in r: pp[x['p']['value'].rsplit('/',1)[1]].append([x['party']['value'].rsplit('/',1)[1],x['partyLabel']['value'],x.get('s',{}).get('value','')[:10],x.get('e',{}).get('value','')[:10]])
    json.dump(pp,open('party.json','w'),ensure_ascii=False); print(k,len(r),flush=True); time.sleep(1.5)
