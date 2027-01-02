# -*- coding: utf-8 -*-
"""Everything beyond the catalogue: suppliers, ground stations, dish makers, resellers, insurers, investors, planned fleets.
Writes ents.json: {new: [...entities], add: {catalogue name: {fields to merge}}}"""
import json,re,collections,html
import sys; sys.path.insert(0, '..')
from wd import norm
from companies import CO
L=lambda f: json.load(open(f))
D=L('../data.json') if not __import__('os').path.exists('base.json') else L('base.json')
R=[r for r in D['R']]; G=D['G']
CC={'US':'United States','USA':'United States','UK':'United Kingdom','UAE':'United Arab Emirates','Korea':'South Korea','Czech':'Czech Republic','Czechia':'Czech Republic','Türkiye':'Turkey','UNITED STATES':'United States'}
def ctry(s):
    s=re.split(r'[,/;]| and ',s or '')
    for x in s[::-1] if len(s)>1 and s[-1].strip() in ('United Arab Emirates',) else s:
        x=x.strip(' ?')
        if x: return CC.get(x,x)
    return ''
def variants(n):
    v=[n,re.sub(r'\s*\([^)]*\)','',n)]+re.findall(r'\(([^)]{4,})\)',n); return [x for x in {norm(y) for y in v} if len(x)>2]
IX={}
for i,r in enumerate(R):
    for n in [r['n'],re.sub(r'\s*\([^)]*\)','',r['n'])]+r.get('a',[]): 
        k=norm(n)
        if len(k)>2: IX.setdefault(k,[]).append(i)
NEW=[]; NX={}; ADD=collections.defaultdict(dict)
GEN={'','space','orbit','orbital','apex','sky','ses','atlas','aurora','satellite','nasa'}
def find(n,cn,strict=False):
    for v in variants(n)[:1] if strict else variants(n):
        for i in sorted(IX.get(v,[]),key=lambda i:-R[i]['t']):
            if not cn or not R[i]['cn'] or R[i]['cn']==cn or (len(v)>9): return ('R',i)
        if v in NX and (not cn or not NEW[NX[v]]['cn'] or NEW[NX[v]]['cn']==cn or len(v)>9): return ('N',NX[v])
    for key,disp,rg,ru,_ in CO:
        if key in G and re.search(rg,n): return ('R',G[key]['ks'][0])
    return None
def merge(t,**f):
    e=ADD[R[t[1]]['n']] if t[0]=='R' else NEW[t[1]]
    for k,v in f.items():
        if v in (None,'',[],{}): continue
        if k in ('roles','s','pl','inv','prod'):
            e.setdefault(k,[]); e[k]+=[x for x in v if x not in e[k]]
        elif not e.get(k): e[k]=v
def put(n,cn,key,**f):
    n=re.sub(r'\s+',' ',n).strip(); t=find(n,cn)
    if not t:
        NEW.append(dict(n=n,cn=cn,keys=[],roles=[],s=[])); t=('N',len(NEW)-1)
        for v in variants(n): NX.setdefault(v,t[1])
    elif t[0]=='N' and key: NEW[t[1]]['keys'].append(key)
    if t[0]=='N' and key and key not in NEW[t[1]]['keys']: NEW[t[1]]['keys'].append(key)
    if t[0]=='N' and cn and not NEW[t[1]]['cn']: NEW[t[1]]['cn']=cn
    merge(t,**f); return t
# roles: p parts/equipment/software, g ground stations, t dishes and terminals, r resellers, i insurers, v investors, o operator by name only, f planned fleets, l launch booking, u U.S. contractor
# ---- curated firms, each confirmed on its own website or in a cited source
BAD={'Norsk Data Satcube','Avantech Satcom (EM Solutions)','Ball Kinetics (Farsounder)','Toyo Communication (NEC)','SES Space and Defense terminals (DRS)','Datron Advanced Technologies (L3Harris)','Elisa Santa Claus (Arctic Space Centre)','NewtecST','Viasat Antenna Systems','Telespazio Fucino (Telespazio)','Viasat Real-Time Earth','Precious Payload Insurance','SCISYS (CGI)','Satellogic reseller SkyWatch','RigNet (Viasat Energy)','Brown and Brown Space (Price Forbes)','Hytera','Anokiwave','NJRC (New Japan Radio)'}
REN={'KT SAT':'KT SAT','MBS (Media Broadcast Satellite)':'Media Broadcast Satellite'}
EV={'AXA XL':('Sells space insurance, including launch and in-orbit cover.','https://axaxl.com/fast-fast-forward/articles/adapting-to-a-new-era_how-the-space-insurance-market-is-transforming'),
 'Munich Re':('Insures satellites. Launched a new satellite cover in January 2026.','https://newspaceeconomy.ca/2026/03/29/the-orbital-insurance-market-how-underwriters-are-pricing-constellation-scale-risk/'),
 'Brit Insurance':('Led a group of space insurers for more than 25 years. Left the space market in November 2023.','https://www.reedsmith.com/articles/out-of-this-world-policyholders-in-orbit/'),
 'Canopius':('Insured satellites until it left the space market in September 2023.','https://www.reedsmith.com/articles/out-of-this-world-policyholders-in-orbit/'),
 'Allianz Commercial':('Insured satellites for many years through its French business. Reported to have left the space market in 2022.','https://seradata.com/more-space-insurers-head-for-the-exit-allianz-aspen-re-and-dale-underwriting'),
 'AIG':('Insured satellites. Reported to have cut back or left the space market in 2023.','https://www.insurancebusinessmag.com/us/news/breaking-news/satellite-insurance-in-freefall-as-space-risks-multiply--report-540870.aspx'),
 'Tata AIG':('Sells insurance for satellites in India since 2024.','https://www.marketsandmarkets.com/Market-Reports/space-insurance-market-32432837.html'),
 'Intellian Technologies':('Makes satellite terminals and antennas for ships, aircraft and fixed sites.','https://www.rfwireless-world.com/vendors/intellian-technologies-satellite-company'),
 'Satcube':('Makes portable flat-panel satellite terminals.','https://www.analysysmason.com/research/content/reports/fpa-satellite-antennas-forecast-nsi148/'),
 'Hanwha Phasor':('Makes flat-panel satellite antennas.','https://satellitemarkets.com/market-trends/flat-panel-antennas-market'),
 'Starwin':('Makes flat-panel satellite antennas.','https://satellitemarkets.com/market-trends/flat-panel-antennas-market'),
 'MBS (Media Broadcast Satellite)':('Runs satellite uplink stations. Ranked among the top ten independent operators of 2024.','https://satnews.com/2025/02/03/world-teleport-association-publishes-top-operator-rankings-for-2024/'),
 'CETel':('Runs satellite ground stations and resells capacity.','https://satnews.com/2019/01/13/wta-publishes-their-top-teleport-operators-of-2018-rankings/'),
 'Elara Comunicaciones':('Runs satellite ground stations and resells capacity.','https://satnews.com/2019/01/13/wta-publishes-their-top-teleport-operators-of-2018-rankings/')}
DES={'T':'Makes dishes, terminals or receivers for satellite signals, or the electronics in them.','R':'Sells satellite capacity, connections, television or images that come from satellites it does not own.','G':'Runs ground stations that talk to satellites, or makes the systems for them.','I':'Insurer or broker with cover for satellites.'}
KD={'T':'t','R':'r','G':'g','I':'i'}
cur=L('curated.json'); drop=[]
for c in cur:
    if c['n'] in BAD: continue
    ev=EV.get(c['n'])
    if not ev and not c['hits']: drop.append(c['n']); continue
    if not ev and c['kind']=='I' and not re.search(r'(?i)satellit|space (insur|risk)|aviation (and|&) space|spacecraft',c['ev']): drop.append(c['n']); continue
    put(REN.get(c['n'],c['n']),CC.get(c['cc'],c['cc']),'C:'+c['n'],roles=[KD[c['kind']]],s=['H'],d=ev[0] if ev else DES[c['kind']],u=c['web'],ev=ev[1] if ev else c.get('evurl'))
print('curated dropped',len(drop),drop)

# ---- firms Wikidata describes as satellite businesses
SEEN=set()
def wdput(k,o,n):
    d=o.get('d') or ''; inst=' '.join(o.get('inst') or [])
    if k in SEEN or not re.search(r'(?i)compan|business|enterprise|operator|provider|manufactur|corporation|platform|broadcaster',inst+' '+d): return
    if re.search(r'(?i)television (channel|station)|TV channel|satellite channel|radio station|television program|series|natural satellite|spacecraft|fleet of|family|building|(communications?|observation|artificial|weather) satellite (of|built|launched|owned)',inst+' '+d): return
    if not re.search(r'(?i)satellit|satcom|VSAT|GNSS|direct-to-home|DTH',d): return
    SEEN.add(k)
    r='g' if re.search(r'(?i)ground station|teleport',d) else 't' if re.search(r'(?i)(antenna|receiver|terminal|equipment|component|modem|navigation)',d) else 'r' if re.search(r'(?i)televis|broadcast|TV|internet|broadband|service|imagery|data|ISP|phone|telecom',d) else 'p' if re.search(r'(?i)manufactur|parts',d) else 'o'
    put(n,CC.get(o.get('cc',''),o.get('cc','')),'D:'+k,roles=[r],s=['W'],d=d[:1].upper()+d[1:],u=o.get('w'),wp=o.get('art'),q=k,off=1 if o.get('end') or 'former' in d or 'defunct' in inst else 0)
for k,o in L('wd5.json').items(): wdput(k,o,o.get('iLabel') or k)
w4=L('wd4.json')
for n in [x for x in w4 if not any(e['n']==x for e in NEW)]:
    for k,o in w4[n].items(): wdput(k,o,n)
# ---- insurers, funds and ground firms already placed for the space map
M=L('../../space-src/data/more.json'); M=M['rows'] if isinstance(M,dict) else M
I=L('../../space-src/data/industry.json')['rows']
for x in M:
    if x['k']=='f': put(x['n'],CC.get(x['c'],x['c']),'P:'+x['n'],roles=['v' if re.search('fund|investor',x['d']) else 'i'],s=['P'],d=x['d'],u=x.get('u'))
for x in I+M:
    if x['k']!='f' and x['k'] not in 'uejnqlityva' and re.search(r'(?i)satellit|antenna|ground station|earth station|solar (panel|array|cell)|star track|reaction wheel',x['d']):
        put(x['n'],CC.get(x['c'],x['c']),'P:'+x['n'],roles=['g' if re.search(r'(?i)ground station|antenna|earth station',x['d']) else 'p'],s=['P'],d=x['d'],u=x.get('u'))
# ---- CubeSat suppliers (Nanosats Database)
for x in L('nano.json'):
    pr=[p.strip() for p in re.sub(r'\([^)]*\)','',x['prod']).split(',') if p.strip()]; roles=set()
    for p in pr:
        if re.search(r'(?i)ground station|satellite operations|mission operations|optical ground',p): roles.add('g')
        elif re.search(r'(?i)insurance',p): roles.add('i')
        elif re.search(r'(?i)launch|deployer',p): roles.add('l')
        elif re.search(r'(?i)GNSS\s+receiver',p): roles.add('p')
        else: roles.add('p')
    if not roles: roles={'p'}
    put(x['n'],ctry(x['cc']),'N:'+x['n'],roles=sorted(roles,key='pgltriv'.index),s=['N'],prod=pr[:14],u=x['web'],off=1 if x['act']=='Inactive' else 0)
# ---- planned and flying fleets (NewSpace Index), and the very large ones (McDowell's list)
FIELD=[(r'(?i)internet|IoT|M2M|direct-to|relay|voice|broadcast|AIS|ADS-B|VDES|cellular|broadband',0),(r'(?i)signals|RF |SIGINT|missile',2),(r'(?i)earth obs|optical|SAR|hyperspec|thermal|video|imag',1),(r'(?i)PNT|navig|GNSS',3),(r'(?i)weather|radio occ|climate|greenhouse|methane|atmos',4),(r'(?i)astronom|space situ|SSA|debris',5)]
def num(s):
    s=s.replace(',',''); m=re.search(r'\d+',s); return int(m.group()) if m else None
MCD={'SpaceX (Starlink)':[('Starlink, first filing',4408,4714),('Starlink, second filing',30456,8363),('SpaceX third-generation filing',100000,0),('SpaceX Starmind',1198120,0)],
 'Amazon':[('Kuiper, first filing',3232,498),('Kuiper, second filing',4504,0),('Amazon direct-to-device',11045,0)]}
MC=[('Starlink, first filing','SpaceX (Seattle)',4408,4714),('Starlink, second filing','SpaceX (Seattle)',30456,8363),('SpaceX third generation','SpaceX (Seattle)',100000,0),('SpaceX Starmind','SpaceX (Seattle)',1198120,0),('Starshield','SpaceX (Seattle)',1600,276),
 ('Kuiper, first filing','Kuiper Systems LLC',3232,498),('Kuiper, second filing','Kuiper Systems LLC',4504,0),('Amazon direct-to-device','Kuiper Systems LLC',11045,0),('OneWeb','Eutelsat One Web (Network Access Associates Ltd.)',588,692),('Eutelsat next fleet','Eutelsat SA',528,0),
 ('Xingwang (GuoWang)','China Satellite Network Group Co. Ltd.',960,306),('Xingwang, second part','China Satellite Network Group Co. Ltd.',12992,0),('Qianfan','Shanghai Spacecom Satellite Technology Ltd',16000,276),('Telesat Lightspeed','Telesat Canada (Loral)',300,0),('Globalstar third generation','Globalstar Inc.',1946,0)]
MN=[('Yinhe','Galaxy Space','China',2004,8),('Hanwha network','Hanwha Systems','South Korea',2000,0),('Starcloud','Starcloud','United States',88001,1),('TeraWave','Blue Origin','United States',5438,0),('Project Sunrise','Blue Origin','United States',51600,0),('Stampede','Cowboy Space','United States',20000,0),('HVNET','Echostar/Hughes Satellite Systems Corp','United States',1440,0),('Meridian Space','SpinLaunch','United States',1190,1),
 ('Honghu-3','Hongqing Technology','China',10000,0),('Semaphore-C','E-Space','France',116640,0),('Cinnamon (filed by Rwanda)','E-Space','France',337323,9),('Orbital data centres','Orbital','United States',100000,0),('Warfighter network (PWSA)','Space Development Agency','United States',1000,111),('Tianqi, third generation','Guodian Gaoke','China',1132,0),('Logos','Logos Space','United States',4178,0),('China Mobile network','China Mobile','China',2664,0)]
CONU='https://planet4589.org/space/con/conlist.html'
for x in L('nsi.json'):
    base=re.sub(r'\s*\([^)]*\)','',x['n']).strip(); base={'China SatNet, Guo Wang, Xingwang':'China Satellite Network Group Co. Ltd.','Hughes':'Echostar/Hughes Satellite Systems Corp'}.get(base,base); inner=re.findall(r'\(([^)]+)\)',x['n']); lp=x['lp'].split('/')
    la=num(lp[0]) or 0; pn=num(lp[1]) if len(lp)>1 else None
    dead=bool(re.search(r'(?i)cancel',(x['y'] or '')+' '+(x.get('status') or '')))
    sec=[v for rx,v in FIELD if re.search(rx,x['field'])][:2] or [9]
    pl=[[inner[0] if inner else base,pn,la,x['y'],x['field'],x.get('status') or '', 'https://www.newspace.im/'+x['h'],1 if dead else 0]]
    put(base,ctry(x.get('cc')),'I:'+x['n'],roles=['f'],s=['X'],pl=pl,u=x.get('web'),d=x.get('one') and '',psec=sec)
for nm,on,pn,la in MC:
    i=[i for i,r in enumerate(R) if r['n']==on]; assert i,on
    merge(('R',i[0]),pl=[[nm,pn,la,'','','',CONU,0]],s=['M'],big=1)
for nm,on,cn,pn,la in MN:
    t=put(on,cn,None,roles=['f'],s=['M']); merge(t,pl=[[nm,pn,la,'','','',CONU,0]],big=1)
# ---- investors (NewSpace Index funding list)
for x in L('funds.json'):
    put(x['n'],'','F:'+x['n'],roles=['v'],s=['F'],d=x['d'],u=x['web'],inv=[p.strip() for p in x['port'].split(',') if p.strip()],ftype=x['type'])
# ---- U.S. government contractors (USAspending recipients)
U=collections.OrderedDict()
for i,v in L('usa_addr.json').items():
    if re.search(r'(?i)UNDISCLOSED|MISCELLANEOUS FOREIGN|GPC |CONSOLIDATED REPORTING|REDACTED|PRIVATE INDIVIDUAL',v['name']): continue
    k=norm(v['name']); e=U.setdefault(k,dict(name=v['name'],amt=collections.Counter(),loc=v['loc'],types=v['types'] or [],id=i,top=0)); s=sum(v['amt'].values())
    for a,b in v['amt'].items(): e['amt'][a]+=b
    if s>e['top']: e['top']=s; e['loc']=v['loc']; e['id']=i
def tcase(s):
    s=s.title() if s.isupper() else s
    return re.sub(r"\b(Llc|Inc|Usa|Us|Ii|Iii|Lp|Llp|Plc|Gmbh|Ag|Sa|Nv|Bv|Kvh|Drs|Caci|Nss|Cpi|Asrc|Ltd|Arinc|Mit|Ge|Itt|Saic|Ses|Sdl|Ng|Dba|Tv)\b",lambda m:{'Gmbh':'GmbH','Inc':'Inc','Llc':'LLC','Ltd':'Ltd'}.get(m.group(),m.group().upper()),s).replace("'S","'s").replace(' Of ',' of ').replace(' And ',' and ').replace(' The ',' the ')
for k,v in U.items():
    if any(key in G and re.search(ru,v['name']) for key,_,_,ru,_ in CO): continue
    l=v['loc'] or {}; cn=CC.get((l.get('country_name') or '').title(),(l.get('country_name') or '').title()) or 'United States'; cn={'Korea, South':'South Korea','Korea, Republic Of':'South Korea'}.get(cn,cn)
    tele=v['amt'].get('naics',0); par=v['amt'].get('psc',0); ty=' '.join(v['types'])
    cl=3 if re.search('higher_education|nonprofit|educational',ty) else 1 if re.search('government|national_interest',ty) else 0
    put(tcase(v['name']),cn,'U:'+v['id'],roles=['u'],s=['U'],ct=round((tele+par)/1e6,4),useg=[round(tele/1e6,4),round(par/1e6,4)],uid=v['id'],cl=cl)
# ---- ground stations (Wikidata, OpenStreetMap)
GS=L('wd_gs.json'); pt=lambda s:[round(float(z),5) for z in re.findall(r'-?\d+\.?\d*',s)][:2]
SKG={'AWS Ground Station'}
n0=len(NEW); GP=[]
for q,g in GS.items():
    if not ({'ground station','teleport'}&set(g['cls'])) or 'co' not in g or g.get('iLabel') in SKG: continue
    nm=g.get('iLabel') or ''; 
    if re.match(r'Q\d+$',nm) or not nm: nm='Ground station'+(' of '+g['op'] if g.get('op') else '')
    p=pt(g['co'])
    NEW.append(dict(n=nm,cn=CC.get(g.get('cn',''),{'People\'s Republic of China':'China'}.get(g.get('cn',''),g.get('cn',''))),keys=[],roles=['g'],s=['W'],site=1,xy=p+['b'],op=g.get('op',''),d=(g.get('d') or ''),u=g.get('w',''),wp=g.get('art',''),q=q,cl=4,off=1 if g.get('end') else 0)); GP.append(p)
import math
def near(a,b,km): return 6371*math.hypot(math.radians(a[0]-b[0])*math.cos(math.radians(a[1])),math.radians(a[1]-b[1]))<km
OS=L('downloads/osm_gs.json'); cl=[]
NOP=re.compile(r'(?i)^(T-Com|RTL|SWR|RMF|ABE|TVN|MTVA|CSX|COMTECO|SPLANG|Trinity|KLSR|BBC|Serco|University|DishTV|telkomsel|Emitel|Socket)')
for e in OS:
    t=e['tags']; op=t.get('operator','').strip(); nm=(t.get('name:en') or t.get('name') or '').strip(); c=[e.get('lon') or (e.get('center') or {}).get('lon'),e.get('lat') or (e.get('center') or {}).get('lat')]
    if c[0] is None: continue
    sat=t.get('communication:satellite')=='yes' or 'ground_station' in (t.get('building'),t.get('man_made'),t.get('telecom'),t.get('industrial')) or t.get('man_made')=='satellite_earth_station' or re.search(r'(?i)satellite|earth station|erdfunk|starlink|teleport|tracking station',nm)
    good=(op and not NOP.match(op)) or re.search(r'(?i)satellite|earth station|ground station|erdfunk|starlink|tracking station|gateway',nm)
    if not sat or not good or re.search(r'(?i)^(satellite dish|satellite antenna|sattelite|satellite$)',nm) and not op: continue
    for k in cl:
        if near(k['c'],c,3) and (k['op']==op or not op or not k['op']): k['m']+=1; k['op']=k['op'] or op; k['n']=k['n'] or nm; break
    else: cl.append(dict(c=[round(c[0],5),round(c[1],5)],op=op,n=nm,m=1,id='%s/%s'%(e['type'],e['id'])))
k0=0
for k in cl:
    if any(near(k['c'],p,3) for p in GP): continue
    op={'SpaceX':'Starlink'}.get(k['op'],k['op']); nm=k['n'] if re.search(r'(?i)station|gateway|erdfunk|teleport',k['n']) and not re.match(r'(?i)(ground station|gateway earth station|teleport|earth station)\b.{0,3}$',k['n']) else (op+' ground station' if op else k['n'])
    if nm.lower() in('teleport','ground station',''): continue
    NEW.append(dict(n=nm,cn='',keys=[],roles=['g'],s=['O'],site=1,xy=k['c']+['b'],op=op,d='',u='',osm=k['id'],dishes=k['m'],cl=4)); k0+=1
print('ground stations',len(NEW)-n0,'from OSM',k0)
# ---- investors and owners recorded on Wikidata for organisations on the map
json.dump(dict(new=NEW,add=ADD),open('ents.json','w'),ensure_ascii=False)
c=collections.Counter(r for e in NEW for r in e['roles']); print('new',len(NEW),c,'merged into catalogue entries',len(ADD))
print('no country',sum(not e['cn'] for e in NEW),'sample add',list(ADD.items())[:2])
