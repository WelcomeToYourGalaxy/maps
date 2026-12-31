import json,re,time,urllib.request as U,urllib.parse as P,html,os
os.makedirs('probe/law',exist_ok=True)
H={'User-Agent':'legislature-list-reader/1.0'}
def get(u):
    for k in range(3):
        try: return U.urlopen(U.Request(u,headers=H),timeout=60).read().decode('utf8','replace')
        except Exception as e:
            err=e
            if getattr(e,'code',0) in (403,404): break
            time.sleep(int((getattr(e,'headers',None) or {}).get('Retry-After') or 5+10*k))
    raise err
PAT=r"provincial (assembl|council|people|board|legislat)|people.s provincial|regional (assembl|council|legislat|people)|departmental (assembl|council)|county (assembl|council)|state (council|legislat|assembl)|governorate council|assembly of the (province|region|department|county)|(council|assembl)[a-z']* (of|in|for) (the |each |every )?(provinc|region|department|count|state|district|qark|raion|atoll|aimag|dzongkhag)|provincial government|local (people.s|representative|council|assembl)|people.s council|people.s assembl|khural|maslikhat|kengash|majlis|dzongkhag tshogdu|atoll council|district council|regional democratic|raion"
try:
    L=json.loads(get('https://www.constituteproject.org/service/constitutions?lang=en')); print('constitutions',len(L),L[0])
except Exception as e: print('list',e); L=[]
W={'Albania','Algeria','Bolivia','Cameroon','Chad','China','Congo','Congo (Democratic Republic of the)',"Cote d'Ivoire","Côte d'Ivoire",'Cuba','Djibouti','Ethiopia','Greece','Guyana','Iran','Iraq','Kazakhstan','Laos',"Lao People's Democratic Republic",'Mauritania','Moldova','Mongolia','Mozambique','Namibia','Nepal','North Korea',"Korea (Democratic People's Republic of)",'Palau','Panama','Papua New Guinea','Peru','Somalia','South Sudan','Suriname','Tajikistan','Togo','Tunisia','Turkey','Turkmenistan','Uzbekistan','Vietnam','Viet Nam','Maldives','Bhutan','Solomon Islands','Vanuatu','Micronesia','Micronesia (Federated States of)','Belgium','Cambodia','Thailand','Saudi Arabia','Sri Lanka','Zimbabwe','Burkina Faso','Mali','Niger','Gabon','Madagascar','Guinea','Sao Tome and Principe','Nicaragua','Kyrgyzstan','Bosnia and Herzegovina','Eritrea','Finland','Fiji'}
for c in L:
    n=c.get('country') or c.get('title','')
    if not any(n.startswith(x) or x in n for x in W): continue
    if c.get('in_force') is False: continue
    i=c.get('id') or c.get('cons_id')
    try: t=get('https://www.constituteproject.org/service/html?cons_id=%s&lang=en'%i)
    except Exception as e: print(n,i,'ERR',e); continue
    try: t=json.loads(t).get('html',t)
    except Exception: pass
    t=re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>',' ',t)))
    hits=[]; last=-999
    for m in re.finditer(PAT,t,re.I):
        if m.start()-last<350: continue
        last=m.start(); hits.append(t[max(0,m.start()-170):m.end()+230])
    print(n,i,len(t),len(hits)); json.dump({'n':n,'id':i,'len':len(t),'hits':hits[:30]},open('probe/law/%s.json'%re.sub(r'\W','_',str(i)),'w'),ensure_ascii=False); time.sleep(1)
WP={'BEL':'Provinces of Belgium','BIH':'Cantons of the Federation of Bosnia and Herzegovina','FJI':'Provinces of Fiji','FIN':'Wellbeing services county','PNG':'Provinces of Papua New Guinea','THA':'Provincial Administrative Organization','KHM':'Provinces of Cambodia','VUT':'Provinces of Vanuatu','SLB':'Provinces of the Solomon Islands','SAU':'Provinces of Saudi Arabia','DJI':'Regions of Djibouti','TUR':'Provincial council (Turkey)','TUR2':'Local government in Turkey','PLW':'States of Palau','FSM':'Administrative divisions of the Federated States of Micronesia','IRQ':'Governorates of Iraq','GRC':'Regions of Greece','COG':'Departments of the Republic of the Congo','TCD':'Provinces of Chad','CIV':'Regions of Ivory Coast','MRT':'Regions of Mauritania','SWE':'Regions of Sweden','VNM':"People's Council (Vietnam)",'PRK':'Provinces of North Korea','LAO':'Provinces of Laos','CMR':'Regions of Cameroon','TGO':'Regions of Togo','SOM':'Federated states of Somalia','NIC':'North Caribbean Coast Autonomous Region','PHL':'Sangguniang Panlalawigan','KAZ':'Maslikhat','IRN':'City and Village Councils of Iran','MDV':'Atolls of the Maldives','LKA':'Provincial councils of Sri Lanka','NZL':'Regions of New Zealand','CUB':'Provinces of Cuba','UZB':'Regions of Uzbekistan','PER':'Regional governments of Peru','ETH':'Regions of Ethiopia','COD':'Provincial assembly (Democratic Republic of the Congo)','PAN':'Provinces of Panama','DZA':"People's Provincial Assembly",'MOZ':'Provincial assemblies of Mozambique'}
for k,t in WP.items():
    try:
        d=json.loads(get('https://en.wikipedia.org/w/api.php?action=parse&prop=wikitext&redirects=1&format=json&formatversion=2&page='+P.quote(t)))
        x=d.get('parse',{}).get('wikitext'); print(k,t,len(x) if x else d.get('error',{}).get('info'))
        if x: open('probe/law/wp_%s.txt'%k,'w').write(x)
    except Exception as e: print(k,t,'ERR',e)
    time.sleep(3)
