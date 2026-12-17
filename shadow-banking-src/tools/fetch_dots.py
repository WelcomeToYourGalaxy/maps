import json,urllib.request,urllib.parse,time,sys
UA={'User-Agent':'WTYG-map-build/1.0 (research map; github WelcomeToYourGalaxy)','Accept':'application/sparql-results+json'}
KINDS=[('hedge fund or hedge fund firm',['Q105611','Q131922919'],['Q105611']),
 ('private equity firm or fund',['Q5418962','Q5978114'],['Q476115']),
 ('asset management company',['Q4230006'],[]),
 ('investment company',['Q1752459'],[]),
 ('money market fund',['Q1199349'],[]),
 ('family office',['Q751314'],[]),
 ('business development company',['Q5001711'],[]),
 ('trust company',['Q8303885'],[]),
 ('pawnbroker',['Q176637'],[]),
 ('microfinance organisation',[],['Q926217'])]
def run(q):
    u='https://query.wikidata.org/sparql?format=json&query='+urllib.parse.quote(q)
    for k in range(5):
        try: return json.loads(urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=120).read())['results']['bindings']
        except Exception as e: print('retry',e,file=sys.stderr); time.sleep(15)
    return None
out={}
for name,cls,ind in KINDS:
    parts=[]
    if cls: parts.append('{ VALUES ?c {'+' '.join('wd:'+c for c in cls)+'} ?i wdt:P31/wdt:P279* ?c . }')
    if ind: parts.append('{ VALUES ?d {'+' '.join('wd:'+c for c in ind)+'} ?i wdt:P452 ?d . }')
    q='SELECT DISTINCT ?i ?iLabel ?coord ?hqc ?countryLabel WHERE { '+' UNION '.join(parts)+''' 
      FILTER NOT EXISTS { ?i wdt:P576 ?x }
      OPTIONAL { ?i wdt:P625 ?coord }
      OPTIONAL { ?i wdt:P159 ?hq . ?hq wdt:P625 ?hqc }
      OPTIONAL { ?i wdt:P17 ?country }
      FILTER(BOUND(?coord) || BOUND(?hqc))
      SERVICE wikibase:label { bd:serviceParam wikibase:language "en". } }'''
    r=run(q)
    print(name, None if r is None else len(r)); sys.stdout.flush()
    out[name]=[(b['i']['value'].rsplit('/',1)[1], b.get('iLabel',{}).get('value'), (b.get('coord') or b.get('hqc'))['value'], b.get('countryLabel',{}).get('value','')) for b in (r or [])]
    time.sleep(3)
json.dump(out,open('data/wd_dots.json','w'))
