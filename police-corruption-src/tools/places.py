# Finds a town or city for cases that have no coordinates: reads a place name out of the Wikidata description or the
# DBpedia infobox fields (location, place, death place), then looks that name up as an English Wikipedia title on Wikidata.
import json,re,time,urllib.parse
from wdq import sparql
c=json.load(open('crawl2.json'))['arts']; D=json.load(open('det.json')); D2=json.load(open('det2.json'))
o=json.load(open('ol_arts.json'))['arts']; DO=json.load(open('det_ol.json')); DO2=json.load(open('det2_ol.json')); L=json.load(open('lab_ol.json')); DB=json.load(open('dbp2.json'))
rows={}
for t,a in c.items(): rows[t]=(D.get(a.get('q') or '',{}) or {}, D2.get(a.get('q') or '',{}) or {})
for q,a in o.items(): rows[L.get(q,{}).get('en') or ('#'+q)]=(DO.get(q,{}) or {}, DO2.get(q,{}) or {})
def clean(s):
    s=re.sub(r'\s+',' ',s.replace('\xa0',' ')).strip(' .;'); s=re.sub(r',? (U\.S\.A?\.?|USA|United States|US)$','',s); return s
cand={}; direct={}
for t,(d,d2) in rows.items():
    if d.get('coord') or d.get('loc') or d.get('adm') or d.get('pod') or d2.get('work') or d2.get('emp') or d2.get('res'): continue
    names=[]
    for p,v,la,lo in DB.get(t,[]):
        if p in ('deathPlace','location','place','city'):
            if v.startswith('http://dbpedia.org/resource/'): names.append(urllib.parse.unquote(v.rsplit('/',1)[1]).replace('_',' '))
            elif len(v)<70: names.append(clean(v))
    m=re.search(r"\b(?:in|at|near|of) ((?:[A-Z][\w'’.-]+ ?){1,3}(?:, (?:[A-Z][\w'’.-]+ ?){1,3}){0,2})", (d.get('desc') or '').replace('\xa0',' '))
    if m: names.append(clean(m.group(1)))
    names=[n for n in names if n and not re.match(r'^(the|a|an)\b',n,re.I)]
    names.sort(key=lambda n: 0 if n.split(', ')[0] in t or n.split(', ')[0] in (d.get('desc') or '') else 1)
    if names: cand[t]=names
allnames=set()
for ns in cand.values():
    for n in ns:
        allnames.add(n); p=n.split(', ')
        if len(p)>2: allnames.add(', '.join(p[:2]))
        if len(p)>1: allnames.add(p[0])
allnames=sorted(allnames); res={}
for i in range(0,len(allnames),80):
    b=allnames[i:i+80]
    r=sparql('''SELECT ?t ?c ?iso ?pop WHERE { VALUES ?t { %s } ?a schema:name ?t; schema:isPartOf <https://en.wikipedia.org/>; schema:about ?item . ?item wdt:P625 ?c .
       OPTIONAL { ?item wdt:P17 ?cc . ?cc wdt:P298 ?iso } OPTIONAL { ?item wdt:P31/wdt:P279* wd:Q486972 . BIND(1 AS ?pop) } }''' % ' '.join('"%s"@en'%n.replace('\\','').replace('"','') for n in b))
    for x in r or []:
        m=re.match(r'Point\(([-\d.eE]+) ([-\d.eE]+)\)',x['c']['value'])
        if m and x['t']['value'] not in res: res[x['t']['value']]=[round(float(m.group(1)),4),round(float(m.group(2)),4),x.get('iso',{}).get('value',''),1 if 'pop' in x else 0]
    time.sleep(1.5)
fix=dict(direct); 
for t,ns in cand.items():
    iso=rows[t][0].get('iso') or rows[t][0].get('cit') or ''
    for n in ns:
        p=n.split(', '); tries=[n]+([', '.join(p[:2])] if len(p)>2 else [])+([p[0]] if len(p)>1 else [])
        hit=None
        for k,tr in enumerate(tries):
            r=res.get(tr)
            if not r: continue
            full=(tr==n) or (', ' in tr)
            # a bare first word ("Paris") is accepted only when its country matches the case's country
            if full and (r[3] or ', ' in tr) and (not iso or not r[2] or r[2]==iso): hit=r+[tr]; break
            if not full and iso and r[2]==iso and r[3]: hit=r+[tr]; break
        if hit: fix[t]=[hit[0],hit[1],hit[4]]; break
json.dump(fix,open('placefix.json','w'),ensure_ascii=False)
print('no coords before',sum(1 for t,(d,d2) in rows.items() if not(d.get('coord') or d.get('loc') or d.get('adm') or d.get('pod') or d2.get('work') or d2.get('emp') or d2.get('res'))),'dbpedia direct',len(direct),'names tried',len(allnames),'resolved',len(res),'fixed',len(fix))
import random; random.seed(1)
for t in random.sample(sorted(fix),25): print(t,'|',fix[t],'|',(rows[t][0].get('desc') or '')[:70])
