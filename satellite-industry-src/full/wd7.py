import json,re,time,math,sys,os
import sys; sys.path.insert(0, '..')
from wd import sparql,norm
from res1 import CO,pt,dist
D=json.load(open('base.json')); POS=json.load(open('pos.json')); out=json.load(open('wd7.json')) if os.path.exists('wd7.json') else {}
AB=[(r'\bInst\.?(?=\s|$|,)','Institute'),(r'\bInsitute\b|\bInstiute\b','Institute'),(r'\bUniv\.?(?=\s|$|,)|\bUni\.?(?=\s|$|,)|\bU\. ','University '),(r'\bTech\.?(?=\s|$|,)','Technology'),(r'\bSci\.?(?=\s|$|,)','Science'),(r'\bRes\.?(?=\s|$|,)','Research'),(r'\bLabs?\.?(?=\s|$|,)','Laboratory'),(r'\bSat\.(?=\s|$|,)','Satellite'),(r'\bElec\.?(?=\s|$|,)','Electronics'),(r'\bDaigaku\b','University'),(r'\bComm?\.(?=\s|$|,)','Communications'),(r'\bAcad\.?(?=\s|$|,)','Academy'),(r'\bMin\.?(?=\s|$|,)','Ministry'),(r'\bCtr\.?(?=\s|$|,)','Center'),(r'\bNatl?\.?(?=\s|$|,)','National'),(r'\bAF\b','Air Force'),(r'\bUSAF\b','United States Air Force'),(r'\bDefense and Space\b','Defence and Space'),(r'Phillipin','Philippin'),(r'\bMass\.','Massachusetts')]
def clean(n):
    n=re.sub(r'\([^)]*\)','',n); n=re.sub(r'(?i),?\s+(inc|ltd|llc|corp|co|gmbh|s\.?a\.?s?|srl|s\.p\.a|ag|b\.?v\.?|pty|plc|as|ab|oy|k\.?k)\.?(?=\s|$|,)','',n)
    for a,b in AB: n=re.sub(a,b,n)
    return re.sub(r'[^\w\s&-]',' ',n.split('/')[0] if len(n.split('/')[0])>7 else n.replace('/',' ')).strip()
T=[r for r in D['R'] if not POS.get('R|'+r['n']) and r['role']<4 and 'Unknown' not in r['n'] and r['n'] not in out]; T.sort(key=lambda r:-r['t']); print(len(T),flush=True); t0=time.time()
for i,r in enumerate(T):
    if time.time()-t0>float(sys.argv[1]): break
    q=re.sub(r'\s+',' ',clean(r['n']))[:80].replace('"','')
    res=sparql('''SELECT ?i ?l ?co ?hco ?st ?d (GROUP_CONCAT(DISTINCT ?al;separator="|") AS ?als) WHERE { SERVICE wikibase:mwapi { bd:serviceParam wikibase:endpoint "www.wikidata.org"; wikibase:api "Search"; mwapi:srsearch "%s"; mwapi:srlimit "8". ?i wikibase:apiOutputItem mwapi:title. } ?i rdfs:label ?l FILTER(LANG(?l)="en") OPTIONAL{?i wdt:P625 ?co} OPTIONAL{?i p:P159 ?s. OPTIONAL{?s pq:P625 ?hco} OPTIONAL{?s pq:P6375 ?st}} OPTIONAL{?i schema:description ?d FILTER(LANG(?d)="en")} OPTIONAL{?i skos:altLabel ?al FILTER(LANG(?al)="en")} FILTER(BOUND(?co)||BOUND(?hco)||BOUND(?st)) } GROUP BY ?i ?l ?co ?hco ?st ?d'''%q,tries=2)
    t=CO.get(r['n']) or (r['x'],r['y']); o=[]
    for x in res:
        c=x.get('hco') or x.get('co'); 
        if c: 
            p=pt(c['value'])
            if len(p)==2 and dist(t,p)<45: o.append([x['i']['value'].rsplit('/',1)[1],x['l']['value'],p,x.get('d',{}).get('value',''),x.get('als',{}).get('value','')[:300],round(dist(t,p),1)])
        elif 'st' in x: o.append([x['i']['value'].rsplit('/',1)[1],x['l']['value'],None,x['st']['value'],x.get('als',{}).get('value','')[:300],0])
    out[r['n']]=dict(q=q,c=o); time.sleep(.35)
    if i%40==0: json.dump(out,open('wd7.json','w'),ensure_ascii=False)
json.dump(out,open('wd7.json','w'),ensure_ascii=False); print(i,len(out),sum(bool(v['c']) for v in out.values()))
