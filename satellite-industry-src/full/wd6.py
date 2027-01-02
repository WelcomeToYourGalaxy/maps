import json,time,collections
import sys; sys.path.insert(0, '..')
from wd import sparql
IV=json.load(open('wd_inv.json')); Q=sorted({a[1] for a in IV}); out={}
for i in range(0,len(Q),120):
    v=' '.join('wd:'+x for x in Q[i:i+120])
    for x in sparql('''SELECT ?i ?l ?d ?cc ?w ?art ?inst ?hq ?hco ?co ?st ?hqc WHERE { VALUES ?i { %s } ?i rdfs:label ?l FILTER(LANG(?l)="en") OPTIONAL{?i schema:description ?d FILTER(LANG(?d)="en")} OPTIONAL{?i wdt:P17 ?k. ?k rdfs:label ?cc FILTER(LANG(?cc)="en")} OPTIONAL{?i wdt:P856 ?w} OPTIONAL{?i wdt:P31 ?t. ?t rdfs:label ?inst FILTER(LANG(?inst)="en")} OPTIONAL{?i p:P159 ?s. ?s ps:P159 ?h. ?h rdfs:label ?hq FILTER(LANG(?hq)="en") OPTIONAL{?s pq:P625 ?hco} OPTIONAL{?s pq:P6375 ?st} OPTIONAL{?h wdt:P625 ?hqc}} OPTIONAL{?i wdt:P625 ?co} OPTIONAL{?art schema:about ?i; schema:isPartOf <https://en.wikipedia.org/>} }'''%v):
        k=x['i']['value'].rsplit('/',1)[1]; o=out.setdefault(k,{'inst':[]})
        if 'inst' in x and x['inst']['value'] not in o['inst']: o['inst'].append(x['inst']['value'])
        for a in ('l','d','cc','w','art','hq','hco','co','st','hqc'):
            if a in x: o.setdefault(a,x[a]['value'])
    time.sleep(1)
json.dump(out,open('wd6.json','w'),ensure_ascii=False); print(len(out),sum('hco' in o or 'co' in o for o in out.values())); print(collections.Counter(i for o in out.values() for i in o['inst']).most_common(60))
