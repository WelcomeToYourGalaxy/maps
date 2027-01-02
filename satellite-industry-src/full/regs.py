import json,re,csv,zipfile,io,bz2,time,urllib.request,urllib.parse,collections as C,os,sys
from ov1 import nz,dom,SOC,D
from res2 import ISO
R=D['R']; have={v['k'] for v in json.load(open('ovpos.json')).values()}
T=[r for r in R if r.get('pc') in(None,'t') and r['k'] not in have]
def names(r): return {v for n in [r['n']]+r.get('a',[]) for v in (nz(n),nz(re.sub(r'\(.*?\)','',n)),nz(re.sub(r',.*','',n)) if ',' in n and len(nz(re.sub(r',.*','',n)).split())>1 else '') if len(v)>=5}
NM=C.defaultdict(list); DM=C.defaultdict(list)
for r in T:
    for v in names(r): NM[v].append(r)
    if r.get('u') and dom(r['u']) not in SOC: DM[dom(r['u'])].append(r)
out=json.load(open('regs.json')) if os.path.exists('regs.json') else {}
def put(r,src,how,**k):
    out.setdefault(str(r['k']),[]).append(dict(src=src,how=how,**k))
def cc(r): return ISO.get(r.get('cn'),'')
step=sys.argv[1]
if step=='sbir':
    seen=set()
    for d in csv.DictReader(open('reg/sbir.csv',encoding='utf-8-sig',errors='ignore')):
        h=dom(d['Company Website']) if d['Company Website'] else ''; key=(d['Company'],d['Address1'],d['Zip'])
        if key in seen or not d['Address1']: continue
        seen.add(key)
        for how,L in (('site',DM.get(h,[])),('name',NM.get(nz(d['Company']),[]))):
            for r in L:
                if cc(r) in('US',''): 
                    if how=='name' and not cc(r): continue
                    put(r,'sbir',how,n=d['Company'],a=d['Address1'],a2=d['Address2'],c=d['City'],st=d['State'],z=d['Zip'][:5],yr=d['Award Year'])
if step=='ch':
    z=zipfile.ZipFile('reg/ch.zip'); f=csv.reader(io.TextIOWrapper(z.open(z.namelist()[0]),encoding='utf-8',errors='ignore')); next(f)
    for l in f:
        if len(l)<10: continue
        v=nz(l[0])
        for r in NM.get(v,[]):
            if cc(r)=='GB': put(r,'ch','name',n=l[0],id=l[1].strip(),a=', '.join(x for x in l[4:6] if x),c=l[6],z=l[9],stt=l[11])
if step=='de':
    for l in bz2.open('reg/de.bz2','rt'):
        m=re.search(r'"name":"((?:[^"\\]|\\.)*)","off',l) or re.search(r'"jurisdiction_code":"de","name":"((?:[^"\\]|\\.)*)"',l)
        if not m: continue
        for r in NM.get(nz(m[1].encode().decode('unicode_escape') if '\\u' in m[1] else m[1]),[]):
            if cc(r)=='DE':
                d=json.loads(l)
                if d.get('registered_address'): put(r,'de','name',n=d['name'],id=d['company_number'],a=d['registered_address'],stt=d.get('current_status'))
if step=='ee':
    z=zipfile.ZipFile('reg/ee.zip')
    for d in csv.DictReader(io.TextIOWrapper(z.open(z.namelist()[0]),encoding='utf-8-sig'),delimiter=';'):
        for r in NM.get(nz(d['nimi']),[]):
            if cc(r)=='EE': put(r,'ee','name',n=d['nimi'],a=d['ads_normaliseeritud_taisaadress'],z=d['indeks_ettevotja_aadressis'],stt=d['ettevotja_staatus'])
if step=='eo':
    for i in (1,2,3,4):
        for d in csv.DictReader(open(f'reg/eo{i}.csv',errors='ignore')):
            for r in NM.get(nz(d['NAME']),[]):
                if cc(r)=='US' and not re.search(r'(?i)amsat|radio|club',r['n']): put(r,'eo','name',n=d['NAME'],a=d['STREET'],c=d['CITY'],st=d['STATE'],z=d['ZIP'][:5])
def J(u):
    for i in range(3):
        try: return json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'WelcomeToYourGalaxyMaps/1.0'}),timeout=40))
        except Exception as e: err=e; time.sleep(1.5)
    print('x',u[:110],str(err)[:60])
Q=urllib.parse.quote
if step=='api':
    for r in T:
        c=cc(r); n=re.sub(r'\(.*?\)','',r['n']).strip()
        if c=='FR':
            d=J('https://recherche-entreprises.api.gouv.fr/search?per_page=5&q='+Q(n)) or {}; time.sleep(.2)
            for x in d.get('results',[]):
                s=x['siege']
                if {nz(x.get('nom_raison_sociale') or ''),nz(x['nom_complet']),nz(x.get('sigle') or ''),nz(re.sub(r'\(.*','',x['nom_complet']))}&names(r) and s.get('latitude'): put(r,'fr','name',n=x['nom_complet'],id=x['siren'],a=s['adresse'],xy=[float(s['longitude']),float(s['latitude'])],stt=x['etat_administratif'])
        if c=='NO':
            d=J('https://data.brreg.no/enhetsregisteret/api/enheter?size=5&navn='+Q(n)) or {}
            for x in d.get('_embedded',{}).get('enheter',[]):
                s=x.get('forretningsadresse') or {}
                if nz(x['navn']) in names(r): put(r,'no','name',n=x['navn'],id=x['organisasjonsnummer'],a=', '.join(s.get('adresse',[])),z=s.get('postnummer'),c=s.get('poststed'))
        if c=='FI':
            d=J('https://avoindata.prh.fi/opendata-ytj-api/v3/companies?name='+Q(n)) or {}
            for x in d.get('companies',[]):
                if {nz(y['name']) for y in x['names']}&names(r):
                    for s in x.get('addresses',[])[:1]: put(r,'fi','name',n=x['names'][0]['name'],id=x['businessId']['value'],a=' '.join(str(s.get(q) or '') for q in('street','buildingNumber')),z=s.get('postCode'),c=(s.get('postOffices') or [{}])[0].get('city'))
        if c=='SG':
            d=J('https://data.gov.sg/api/action/datastore_search?limit=10&resource_id=d_3f960c10fed6145404ca7b821f263b87&q='+Q(n)) or {}; time.sleep(1)
            for x in d.get('result',{}).get('records',[]):
                if nz(x['entity_name']) in names(r): put(r,'sg','name',n=x['entity_name'],id=x['uen'],a=x['reg_street_name'],z=x['reg_postal_code'],stt=x['uen_status_desc'])
        if c=='CZ':
            try: d=json.load(urllib.request.urlopen(urllib.request.Request('https://ares.gov.cz/ekonomicke-subjekty-v-be/rest/ekonomicke-subjekty/vyhledat',data=json.dumps({'obchodniJmeno':n,'pocet':10}).encode(),headers={'Content-Type':'application/json'}),timeout=30))
            except Exception as e: d={}
            for x in d.get('ekonomickeSubjekty',[]):
                if nz(x['obchodniJmeno']) in names(r): put(r,'cz','name',n=x['obchodniJmeno'],id=x['ico'],a=x['sidlo'].get('textovaAdresa'),z=str(x['sidlo'].get('psc') or ''),c=x['sidlo'].get('nazevObce'))
        if c=='IL':
            d=J('https://data.gov.il/api/3/action/datastore_search?limit=10&resource_id=f004176c-b85f-4542-8901-7b3176f9a054&q='+Q(n)) or {}
            for x in d.get('result',{}).get('records',[]):
                if any(isinstance(v,str) and nz(v) in names(r) for v in x.values()): put(r,'il','name',n=str(x),a='')
        if c=='US':
            vs=sorted({re.sub(r'[,.]','',n).upper().strip()}); base=vs[0]; core=re.sub(r'\s+(INC|LLC|CORP|CORPORATION|CO|COMPANY|LTD|LP)$','',base)
            if len(core)<5 : continue
            al=[core]+[core+s for s in(' INC',' INC.',', INC.',' LLC',', LLC',' L.L.C.',' CORPORATION',' CORP.',' CORP',', CORP.',' COMPANY',' CO.')]
            ins='('+','.join("'"+x.replace("'","''")+"'" for x in al)+')'
            for dsn,dom_,rid,f,(a,ct,st,zz) in (('co','data.colorado.gov','4ykn-tg5h','entityname',('principaladdress1','principalcity','principalstate','principalzipcode')),('tx','data.texas.gov','9cir-efmm','taxpayer_name',('taxpayer_address','taxpayer_city','taxpayer_state','taxpayer_zip'))):
                d=J(f"https://{dom_}/resource/{rid}.json?$limit=5&$where="+Q(f"upper({f}) in {ins}")) or []
                for x in d:
                    if x.get(a): put(r,dsn,'name',n=x[f],a=x[a],c=x.get(ct),st=x.get(st),z=(x.get(zz) or '')[:5],stt=x.get('entitystatus') or '')
json.dump(out,open('regs.json','w'),ensure_ascii=False,indent=0); print(step,len(out),C.Counter(x['src'] for v in out.values() for x in v))
