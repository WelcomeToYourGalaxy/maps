import json,re,time
import sys; sys.path.insert(0, '..')
from wd import sparql
E=json.load(open('ents.json')); names=set()
dropped=['CPI Vertex Antennentechnik','Septentrio','NovAtel','Televes','Kaonmedia','Kaon Group','Safran Data Systems','Marlink','Panasonic Avionics Corporation','KT SAT','KT Sat','Navarino','Bigblu Broadband','Galaxy Broadband','Nelco','Tata Play','Sky Group','Canal+','MultiChoice','OSN','beIN Media Group','Digiturk','e-GEOS','Collecte Localisation Satellites','Kongsberg Satellite Services','RBC Signals','Infostellar','Cyta','Starr Companies','Chaucer Group','Willis Towers Watson','Lockton','USAIG','Ingosstrakh','SOGAZ','AlfaStrakhovanie','HDI Global','Inmarsat','Hytera','Anokiwave','EM Solutions','Arabsat','Foxtel','Dish TV','Sun Direct','Airtel Digital TV','Tricolor TV','NTV Plus','Viasat Ukraine','Freesat','HD+','Movistar+','Polsat Box','Cyfrowy Polsat','Nova','D-Smart','SKY Perfect JSAT','WOWOW','Astro','DStv','GOtv','StarTimes','Yes','Orbit Showtime Network','Canal Digital','Viaplay','Allente','SiriusXM','Bell Satellite TV','Shaw Direct','Orby TV','Dish Network']
for e in E['new']:
    n=e['n']
    if e.get('site') or len(n)<4: continue
    names.add(re.sub(r'\s*\([^)]*\)','',n)); 
    m=re.sub(r',?\s+(LLC|Inc\.?|Ltd\.?|Corp\.?|Corporation|Co\.?|L\.?P\.?|GmbH|Company)$','',re.sub(r',?\s+(LLC|Inc\.?|Ltd\.?|Corp\.?|Co\.?)$','',n)); names.add(m)
names|=set(dropped); L=sorted(names); out={}
for i in range(0,len(L),70):
    v=' '.join('"%s"@en'%n.replace('\\','').replace('"','') for n in L[i:i+70])
    for x in sparql('''SELECT ?i ?n ?d ?cc ?w ?art ?inst ?hq ?hco ?co ?st ?links WHERE { VALUES ?n { %s } ?i rdfs:label ?n. ?i wikibase:sitelinks ?links. OPTIONAL{?i schema:description ?d FILTER(LANG(?d)="en")} OPTIONAL{?i wdt:P17 ?k. ?k rdfs:label ?cc FILTER(LANG(?cc)="en")} OPTIONAL{?i wdt:P856 ?w} OPTIONAL{?i wdt:P31 ?t. ?t rdfs:label ?inst FILTER(LANG(?inst)="en")} OPTIONAL{?i p:P159 ?s. ?s ps:P159 ?h. ?h rdfs:label ?hq FILTER(LANG(?hq)="en") OPTIONAL{?s pq:P625 ?hco} OPTIONAL{?s pq:P6375 ?st}} OPTIONAL{?i wdt:P625 ?co} OPTIONAL{?art schema:about ?i; schema:isPartOf <https://en.wikipedia.org/>} }'''%v):
        k=x['i']['value'].rsplit('/',1)[1]; o=out.setdefault(x['n']['value'],{}).setdefault(k,{'inst':[]})
        if 'inst' in x and x['inst']['value'] not in o['inst']: o['inst'].append(x['inst']['value'])
        for a in ('d','cc','w','art','hq','hco','co','st','links'):
            if a in x: o.setdefault(a,x[a]['value'])
    time.sleep(1)
json.dump(out,open('wd4.json','w'),ensure_ascii=False); print(len(L),len(out)); 
for n in dropped:
    if n in out: print(n,'|',[(o.get('d'),o.get('hq')) for o in out[n].values()][:2])
