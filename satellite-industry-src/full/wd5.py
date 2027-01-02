import json,re,time
import sys; sys.path.insert(0, '..')
from wd import sparql
out={}
for s in ['satellite television provider','direct broadcast satellite provider','direct-to-home satellite television','satellite TV platform company','satellite internet provider company','satellite communications company','satellite operator company','satellite communications equipment manufacturer','satellite navigation receiver company','satellite phone company','satellite radio company','satellite imagery company','satellite ground station company','satellite antenna manufacturer','satellite manufacturer company','satellite teleport operator','satellite services company','VSAT company','GNSS receiver manufacturer','Earth observation company','satellite data company','satellite broadband company','maritime satellite communications','satellite modem company','satellite dish manufacturer','satellite receiver manufacturer','set-top box satellite manufacturer']:
    q='''SELECT ?i ?iLabel ?d ?cc ?w ?art ?inst ?hq ?hco ?co ?st ?end WHERE { SERVICE wikibase:mwapi { bd:serviceParam wikibase:endpoint "www.wikidata.org"; wikibase:api "Search"; mwapi:srsearch "%s"; mwapi:srlimit "max". ?i wikibase:apiOutputItem mwapi:title. } ?i schema:description ?d FILTER(LANG(?d)="en") FILTER(REGEX(?d,"satellit|satcom|VSAT|GNSS|direct-to-home|DTH","i")) OPTIONAL{?i wdt:P17 ?k. ?k rdfs:label ?cc FILTER(LANG(?cc)="en")} OPTIONAL{?i wdt:P856 ?w} OPTIONAL{?i wdt:P31 ?t. ?t rdfs:label ?inst FILTER(LANG(?inst)="en")} OPTIONAL{?i p:P159 ?s. ?s ps:P159 ?h. ?h rdfs:label ?hq FILTER(LANG(?hq)="en") OPTIONAL{?s pq:P625 ?hco} OPTIONAL{?s pq:P6375 ?st}} OPTIONAL{?i wdt:P625 ?co} OPTIONAL{?i wdt:P576 ?end} OPTIONAL{?art schema:about ?i; schema:isPartOf <https://en.wikipedia.org/>} SERVICE wikibase:label { bd:serviceParam wikibase:language "en,mul,de,fr,es". } }'''%s
    for x in sparql(q):
        k=x['i']['value'].rsplit('/',1)[1]; o=out.setdefault(k,{'inst':[]})
        if 'inst' in x and x['inst']['value'] not in o['inst']: o['inst'].append(x['inst']['value'])
        for a in ('iLabel','d','cc','w','art','hq','hco','co','st','end'):
            if a in x: o.setdefault(a,x[a]['value'])
    print(s,len(out),flush=True); time.sleep(1.5)
json.dump(out,open('wd5.json','w'),ensure_ascii=False)
