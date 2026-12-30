"""What each source holds about sitting members, for the countries the map is short of. Output: probe/out/<ISO3>.json"""
import json, os, re, sys, time, urllib.request, urllib.parse
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.dirname(HERE)
sys.path.insert(0, ROOT+'/legislative-bodies-src/officials-tools'); sys.path.insert(0, ROOT+'/legislative-bodies-src/tools')
import wikitables, q
UA={'User-Agent':'WelcomeToYourGalaxy-maps/1.0 (civic education map build)'}
def api(lang,**k):
    k.update(format='json',formatversion='2',maxlag='5'); u='https://%s.wikipedia.org/w/api.php?'%lang+urllib.parse.urlencode(k)
    err=None
    for t in range(5):
        try:
            d=json.load(urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=60))
            if 'error' in d: raise Exception(d['error'].get('code'))
            time.sleep(.25); return d
        except Exception as e: err=e; time.sleep(3*(t+1))
    print('api fail',lang,k.get('srsearch') or k.get('titles','')[:60],err); return {}
T={
'CUB':[('es','diputados Asamblea Nacional del Poder Popular Cuba X legislatura'),('en','List of members National Assembly of People\'s Power Cuba')],
'YEM':[('ar','قائمة أعضاء مجلس النواب اليمني'),('ar','أعضاء مجلس الشورى اليمني'),('en','members House of Representatives Yemen')],
'LBY':[('ar','قائمة أعضاء مجلس النواب الليبي'),('en','members House of Representatives Libya')],
'NER':[('fr','Conseil consultatif de la refondation Niger membres')],'MLI':[('fr','Conseil national de transition Mali liste des membres')],
'BFA':[('fr','Assemblée législative de transition Burkina Faso liste des membres')],'GNB':[('pt','Conselho Nacional de Transição Guiné-Bissau membros'),('pt','deputados Assembleia Nacional Popular Guiné-Bissau')],
'SYR':[('en','List of members People\'s Assembly Syria 2026'),('ar','قائمة أعضاء مجلس الشعب السوري')],
'SSD':[('en','members Transitional National Legislative Assembly South Sudan'),('en','Council of States South Sudan members')],
'ETH':[('en','List of members House of Peoples\' Representatives Ethiopia 2026'),('en','House of Federation Ethiopia members')],
'EGY':[('ar','قائمة أعضاء مجلس الشيوخ المصري'),('en','List of members Senate Egypt')],
'MOZ':[('pt','Lista de deputados Assembleia da República Moçambique legislatura'),('en','List of members Assembly of the Republic Mozambique')],
'SRB':[('en','List of members of the National Assembly of Serbia'),('sr','Списак народних посланика Народне скупштине Србије сазив')],
'IRN':[('en','List of members 12th Islamic Consultative Assembly Iran'),('fa','فهرست نمایندگان دوره دوازدهم مجلس شورای اسلامی')],
'GIN':[('fr','Liste des députés Guinée 2026 Assemblée nationale'),('fr','sénateurs Guinée 2026')],
'COG':[('fr','Liste des députés République du Congo législature 2022'),('fr','Liste des sénateurs République du Congo')],
'MWI':[('en','List of members National Assembly Malawi 2025'),('en','2025 Malawian parliament members constituencies')],
'ESP':[('es','Anexo diputados XV legislatura de España'),('en','List of members Congress of Deputies 15th')],
'TCD':[('fr','Liste des députés Tchad législature 2024')],
'MRT':[('fr','Liste des députés Mauritanie 2023'),('ar','قائمة أعضاء الجمعية الوطنية الموريتانية 2023')],
'GNQ':[('es','diputados Cámara de los Diputados Guinea Ecuatorial'),('es','senadores Guinea Ecuatorial')],
'SLE':[('en','List of members of the Parliament of Sierra Leone 2023'),('en','6th Parliament of Sierra Leone members')],
'HTI':[('fr','Liste des députés Haïti législature')],'UKR':[('uk','Список народних депутатів України 9 скликання'),('en','List of members Verkhovna Rada 9th convocation')],
'CAF':[('fr','Liste des députés République centrafricaine 2025 législature'),('en','List of members National Assembly Central African Republic')],
'COD':[('fr','Liste des sénateurs République démocratique du Congo 2024')],
'ZAF':[('en','List of National Council of Provinces members of the 28th Parliament of South Africa')],
'PNG':[('en','Members of the National Parliament of Papua New Guinea 2022–2027')],'MDV':[('en','List of members 20th People\'s Majlis')],
'NAM':[('en','List of members of the 8th National Assembly of Namibia'),('en','List of members of the National Council of Namibia')],
'NGA':[('en','List of members of the House of Representatives of Nigeria, 2023–2027'),('en','List of members of the Senate of Nigeria 10th')],
'BLR':[('ru','Список депутатов Палаты представителей Белоруссии 8 созыв'),('be','Дэпутаты Палаты прадстаўнікоў 8 склікання')],
'DOM':[('es','diputados República Dominicana 2024-2028'),('en','List of members Chamber of Deputies Dominican Republic')],
'TGO':[('fr','sénateurs Togo 2025 liste'),('fr','Liste des députés Togo 2024')],'DEU':[('de','Liste der Mitglieder des deutschen Bundesrates')],
'HRV':[('hr','Zastupnici Hrvatski sabor 11. saziv popis'),('en','List of members of the Sabor, 2024–present')],
'TJK':[('ru','Депутаты Маджлиси намояндагон 2025 список')],'DJI':[('fr','Liste des députés Djibouti 2023')],
'KHM':[('en','List of members Senate Cambodia 2024')],'JAM':[('en','List of members Parliament of Jamaica 2025 House of Representatives')],
'GEO':[('ka','საქართველოს მე-11 მოწვევის პარლამენტის წევრების სია'),('en','List of members Parliament of Georgia 2024')],
'BRN':[('en','Legislative Council of Brunei members'),('ms','Ahli Majlis Mesyuarat Negara Brunei')],'LSO':[('en','Senate of Lesotho members')],
'SYC':[('en','List of members National Assembly of Seychelles 2025')],'COM':[('fr','Liste des députés Comores 2025')],
'ZMB':[('en','List of members of the National Assembly of Zambia 2026')],
'WSM':[('en','List of members of the Legislative Assembly of Samoa (2025–2030)')],'LBR':[('en','Senate of Liberia current senators 55th Legislature')],
'CYP':[('en','List of members House of Representatives Cyprus 2026'),('el','Κατάλογος βουλευτών Κύπρου 2026')],
'VCT':[('en','members House of Assembly Saint Vincent and the Grenadines 2025')],'BEN':[('fr','sénateurs Bénin 2026')],
'MYS':[('en','Members of the Dewan Negara 15th Malaysian Parliament')],
'ZWE':[('en','List of members of the 10th Parliament of Zimbabwe')],'MDG':[('fr','sénateurs Madagascar')],'ATG':[('en','Senate of Antigua and Barbuda members')],
'LCA':[('en','Senate of Saint Lucia members')],'BDI':[('fr','sénateurs Burundi 2025')],'DNK':[('da','Folketingsmedlemmer valgt i 2026'),('en','List of members of the Folketing, 2026–present')],
'DMA':[('en','members House of Assembly of Dominica 2022')],'PLW':[('en','Senate of Palau members')],'MMR':[('en','List of members Pyithu Hluttaw 2026'),('en','members Amyotha Hluttaw')],
'CMR':[('fr','Liste des sénateurs Cameroun')],'DZA':[('ar','قائمة أعضاء مجلس الأمة الجزائري')],
}
for d in ('out','wt','web'): os.makedirs(HERE+'/'+d,exist_ok=True)
for iso,qs in T.items():
    out=[]; seen=set()
    for lang,s in qs:
        r=api(lang,action='query',list='search',srsearch=s,srlimit='8',srnamespace='0|104')
        ts=[x['title'] for x in r.get('query',{}).get('search',[]) if (lang,x['title']) not in seen][:8]
        if not ts: print(iso,lang,'no hits'); continue
        seen|={(lang,t) for t in ts}
        d=api(lang,action='query',prop='revisions',rvprop='content|timestamp',rvslots='main',titles='|'.join(ts))
        for p in d.get('query',{}).get('pages',[]):
            try: rv=p['revisions'][0]; x=rv['slots']['main']['content']
            except Exception: continue
            tb=[]
            try:
                for t in wikitables.tables(x):
                    if len(t['body'])>=8: tb.append({'sec':t['sec'],'heads':t['heads'][:9],'n':len(t['body']),'ex':[[c['t'][:40] for c in r[:8]] for r in t['body'][3:6]]})
            except Exception as e: tb=[{'err':str(e)}]
            li=len(re.findall(r'^[*#]+\s*.*\[\[',x,re.M))
            out.append({'lang':lang,'t':p['title'],'ts':rv['timestamp'][:10],'size':len(x),'li':li,'tables':tb})
            if (sum(t.get('n',0) for t in tb)>=20 or li>=20) and len(x)<900000:
                fn=re.sub(r'\W+','_',iso+'_'+lang+'_'+p['title'])[:60]; open(HERE+'/wt/'+fn+'.txt','w').write(x); out[-1]['f']=fn
    json.dump(out,open(HERE+'/out/%s.json'%iso,'w'),ensure_ascii=False,indent=0); print(iso,len(out),flush=True)
P=json.load(open(ROOT+'/legislative-bodies-src/data/parline.json')); ISO=json.load(open(ROOT+'/legislative-bodies-src/data/iso.json'))['iso2']
web=[]
for a,v in P.items():
    iso=ISO.get(a,a)
    if iso not in T: continue
    for c in v['chambers']:
        if c['suspended']: continue
        for u in (c['members_url'] or [])+(c['web'] or []):
            try:
                r=urllib.request.urlopen(urllib.request.Request(urllib.parse.quote(u,safe=':/?&=%#.,;+@~!()*'),headers=UA),timeout=25); b=r.read(3000000).decode('utf8','replace')
                fn=re.sub(r'\W+','_',iso+'_'+c['code']+'_'+u[8:])[:70]
                open(HERE+'/web/'+fn+'.html','w').write(b[:500000])
                web.append([iso,c['code'],c['n'],u,r.status,len(b),b.count('<a '),b.count('<img'),fn])
            except Exception as e: web.append([iso,c['code'],c['n'],u,str(e)[:90]])
            print(web[-1],flush=True)
json.dump(web,open(HERE+'/web.json','w'),ensure_ascii=False,indent=0)
try:
    rows=q.run('''SELECT ?pos (SAMPLE(?pl) AS ?l) ?c (COUNT(DISTINCT ?p) AS ?n) (MAX(?s) AS ?last) WHERE { ?pos wdt:P279+ wd:Q4175034 . ?pos wdt:P1001 ?c . ?c wdt:P31 wd:Q3624078 . ?p p:P39 ?st . ?st ps:P39 ?pos . MINUS { ?st pq:P582 ?e } MINUS { ?p wdt:P570 ?d } ?st pq:P580 ?s . FILTER(YEAR(?s)>=2018) OPTIONAL { ?pos rdfs:label ?pl . FILTER(LANG(?pl)="en") } } GROUP BY ?pos ?c ORDER BY DESC(?n)''')
    json.dump(rows,open(HERE+'/wd.json','w'),ensure_ascii=False,indent=0); print('wd',len(rows))
except Exception as e: print('wd failed',e)
