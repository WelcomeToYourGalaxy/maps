"""Second look: houses still without a usable list."""
import json, os, re, sys, time, urllib.request, urllib.parse
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.dirname(HERE)
sys.path.insert(0, ROOT+'/legislative-bodies-src/tools'); import fetch_members as F
def api(lang,**k):
    k.update(format='json',formatversion='2'); return json.loads(F.get('https://%s.wikipedia.org/w/api.php?'%lang+urllib.parse.urlencode(k)))
T={
'CAF':[('fr','Élections législatives centrafricaines de 2025'),('en','2025 Central African general election National Assembly elected')],
'MOZ':[('en','List of members Assembly of the Republic Mozambique'),('pt','deputados Assembleia da República Moçambique 2025 lista')],
'GNB':[('pt','Conselho Nacional de Transição Guiné-Bissau 2025 membros')],
'NAM':[('en','List of members of the 8th National Assembly of Namibia'),('en','National Council (Namibia) members')],
'DEU':[('de','Liste der Mitglieder des deutschen Bundesrates')],'KHM':[('en','List of members Senate of Cambodia 5th legislature')],
'LBR':[('en','Senate of Liberia members 55th Legislature')],'MYS':[('en','Members of the Dewan Negara, 15th Malaysian Parliament')],
'BDI':[('fr','Sénat du Burundi sénateurs')],'MMR':[('en','List of members Pyithu Hluttaw third 2026')],
'TGO':[('en','2024 Togolese parliamentary election'),('fr','Élections législatives togolaises de 2024')],
'NGA':[('en','10th Senate of Nigeria list of senators'),('en','List of members of the Senate of Nigeria, 2023–2027')],
'SLE':[('en','2023 Sierra Leonean general election parliament members elected'),('en','Sixth Parliament of the Second Republic of Sierra Leone')],
'JAM':[('en','2025 Jamaican general election'),('en','List of members of the House of Representatives of Jamaica')],
'MWI':[('en','Members of the National Assembly of Malawi 2025–2030')],
'MDV':[('en','2024 Maldivian parliamentary election'),('en','20th People\'s Majlis')],'SYC':[('en','2025 Seychellois general election')],
'COG':[('en','2022 Republic of the Congo parliamentary election')],'DJI':[('fr','Élections législatives djiboutiennes de 2023')],
'ETH':[('en','House of the Federation (Ethiopia)')],'EGY':[('ar','مجلس الشيوخ المصري 2025 قائمة الأعضاء')],
'LCA':[('en','Senate of Saint Lucia')],'VCT':[('en','2025 Vincentian general election'),('en','House of Assembly of Saint Vincent and the Grenadines')],
'GIN':[('fr','Élections législatives guinéennes de 2026')],'TCD':[('fr','Élections législatives tchadiennes de 2024')],
'LBY':[('ar','أعضاء مجلس النواب الليبي 2014')],'GBR':[],'BLR':[('ru','Палата представителей Национального собрания Беларуси VIII созыва')],
'GEO':[('en','11th Parliament of Georgia')],'CYP':[('en','List of members of the parliament of Cyprus, 2026–2031')],
}
os.makedirs(HERE+'/out2',exist_ok=True); os.makedirs(HERE+'/wt2',exist_ok=True); os.makedirs(HERE+'/web2',exist_ok=True)
t0=time.time()
for iso,qs in T.items():
    out=[]
    for lang,s in qs:
        if time.time()-t0>1500: print('time is up at',iso); break
        try:
            ts=[x['title'] for x in api(lang,action='query',list='search',srsearch=s,srlimit='6')['query']['search']]
            pages=api(lang,action='query',prop='revisions',rvprop='content|timestamp',rvslots='main',titles='|'.join(ts))['query']['pages'] if ts else []
        except Exception as e: print(iso,lang,s,e,flush=True); continue
        for p in pages:
            if 'revisions' not in p: continue
            x=p['revisions'][0]['slots']['main']['content']; tb=[]
            try: tb=[{'sec':t['sec'],'heads':t['heads'][:9],'n':len(t['body']),'ex':[[c['t'][:40] for c in r[:8]] for r in t['body'][3:5]]} for t in F.WT.tables(x) if len(t['body'])>=8]
            except Exception as e: pass
            fn='%s_%s_%03d'%(iso,lang,len(out)); out.append({'lang':lang,'t':p['title'],'ts':p['revisions'][0]['timestamp'][:10],'li':len(re.findall(r'^[*#]+\s*.*\[\[',x,re.M)),'tables':tb,'f':fn})
            if len(x)<600000: open(HERE+'/wt2/'+fn+'.txt','w').write(x)
    json.dump(out,open(HERE+'/out2/%s.json'%iso,'w'),ensure_ascii=False,indent=0); print(iso,len(out),flush=True)
WEB={'YEM':['https://parliament-ye.com/index.php/category/members-of-parliament/','https://parliament-ye.com/index.php/category/members-of-parliament/page/2/'],
'BRN':['https://www.majlis-mesyuarat.gov.bn/keahlian-mmn/'],'MOZ':['https://www.parlamento.mz/?page_id=13574'],'NGA':['https://nass.gov.ng/mps/members','https://nass.gov.ng/mps/senators'],
'CUB':['https://www.parlamentocubano.gob.cu/diputados'],'TCD':['https://data.ipu.org/app/uploads/Chad_List-of-Deputies-2025-2029.pdf'],'WSM':['https://palemene.ws/members-of-parliament/'],'GIN':['https://assembleenationale.gov.gn/deputes/']}
for iso,us in WEB.items():
    for k,u in enumerate(us):
        try: b=F.get(u); open(HERE+'/web2/%s_%d%s'%(iso,k,'.pdf' if b[:4]==b'%PDF' else '.html'),'wb').write(b[:2500000]); print(iso,u,len(b),flush=True)
        except Exception as e: print(iso,u,e,flush=True)
# run 3
