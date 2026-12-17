import json,urllib.request,urllib.parse,time,sys
UA={'User-Agent':'WTYG-map-build/1.0 (research map; github WelcomeToYourGalaxy)','Accept':'application/sparql-results+json'}
Q={'microfinance organisation':'{ ?i wdt:P452 wd:Q926217 }','money market fund':'{ ?i wdt:P31 wd:Q1199349 }','hedge fund or hedge fund firm':'{ ?i wdt:P452 wd:Q105611 }','asset management company':'{ ?i wdt:P452 wd:Q4230006 }'}
out={}
for name,pat in Q.items():
    q='SELECT DISTINCT ?i ?iLabel ?coord ?hqc ?countryLabel WHERE { '+pat+''' FILTER NOT EXISTS { ?i wdt:P576 ?x } OPTIONAL { ?i wdt:P625 ?coord } OPTIONAL { ?i wdt:P159 ?hq . ?hq wdt:P625 ?hqc } OPTIONAL { ?i wdt:P17 ?country } FILTER(BOUND(?coord) || BOUND(?hqc)) SERVICE wikibase:label { bd:serviceParam wikibase:language "en". } }'''
    time.sleep(66)
    for k in range(5):
        try:
            r=json.loads(urllib.request.urlopen(urllib.request.Request('https://query.wikidata.org/sparql?format=json&query='+urllib.parse.quote(q),headers=UA),timeout=120).read())['results']['bindings']
            out[name]=[(b['i']['value'].rsplit('/',1)[1], b.get('iLabel',{}).get('value'), (b.get('coord') or b.get('hqc'))['value'], b.get('countryLabel',{}).get('value','')) for b in r]; print(name,len(r)); sys.stdout.flush(); break
        except Exception as e: print('retry',e); sys.stdout.flush(); time.sleep(66)
    json.dump(out,open('data/wd_extra.json','w'))
