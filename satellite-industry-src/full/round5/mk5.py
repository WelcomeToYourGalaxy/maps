# the organisations added in the January 2027 coverage round, with the evidence for each
import json,re,sys,os,collections as C; sys.path.insert(0,'dir'); sys.path.insert(0,'.')
from match import find,R,norm,dom
from ov1 import nz
BY={r['n']:r['k'] for r in R}
CAND=json.load(open('round5/cand.json')); ON=json.load(open('round5/on.json')); W=json.load(open('round5/web5.json')); LA=json.load(open('round5/launchers.json')); NL=json.load(open('round5/lists/nlaunch.json')); REG=json.load(open('round5/regs.json'))
DUP={'Aetherflux':'Cowboy Space Corp.','Amazon Web Services':'AWS Ground Station','Elveo':'Elveo Mobile','Intersputnik':'Intersputnik Intl. Org of Space Comms.','Space Systems International Monaco (MonacoSat)':'Space Systems International - Monaco S.A.M.','Rivada Space Networks':'Rivada','Planetcast':'Planetcast Media Services','Impulse Space':'Impulse Space Propulsion','Fergani Space':'Fergani Space Technologies Info. Industry and Trade Inc','Kubos':'Xplore (Major Tom, Kubos)','Origin Space':'Shenzhen Origin Space Tech. Co. Ltd.','Yunyao Aerospace':'Yunyao Aerospace Tech Co. (Tianjin) Ltd.','Bulsatcom':'Bulsatcom AD','Claro Brasil (Claro tv+)':'Claro','CACI':'CACI NSS, LLC','Honeywell':'Honeywell Aerospace, Defense and Space Systems','Roadpost':'Roadpost USA Inc.','Tokio Marine':'Tokio Marine and Nichido Fire Insurance','Hisdesat':'Hisdesat Servicios Estrategicos SA','Eycore':'Eycore Sp z.o.o.','Indra':'Indra Sistemas','OHB Italia':'OHB-I (Compagnia Generale per lo Spazio)','Inmarsat':'International Maritime Satellite Organization Ltd, Viasat','INVAP':'Investigaciones Aplicads Sociedad del Estado (INVAP SE)','Visiona':'VISIONA Tecnologia Espacial S.A. (Embraer/Telebras)','Astrome Technologies':'Astrome','Indra Deimos':'Elecnor Deimos','OHB SE A.G.':'OHB (Orbital Hochtechnologie Bremen System GmbH)','Planetek Hellas Ltd':'Planetek Hellas EPE','TNO (Space)':'Netherlands Organisation for Applied Scientific Research','Turkish Aerospace':'Turkish Aerospace Industries Inc.','Korolev Rocket and Space Corporation Energia':'S P Korolev Rocket and Space Public Corporation Energia','i-Space (Beijing Interstellar Glory)':'Beijing Interstellar Glory Space Tech. Co. Ltd.','GMV Aerospace and Defence S.A.U':'GMV','Longshot Space':''}
DROP={'Vito nv','Jordan','PwC (PricewaterhouseCoopers Advisory)','CloudZen Innovations','Alcadia','IILS mbH','Delmec Engineering','Nadir Plasma & Polymers','Materiales GmbH','Suboptimal Research','Atum Labs','Arceon','AMTEC','AY Sensors Inc','Jotne EMP Technologies','makepath','Bentley Systems','Oracle','Spacevision','PA Consulting','Deep Spatial','IIC Technologies','ispatialtec','Woolpert','CompassCom','Geo Tech Vision','National Physical Laboratory','SIAD','BHO legal','Longshot Space','Lunr','Babcock International','Ventia','EPE','Blue Dwarf Space','MP Space','Arinna','First Resonance','OxEon Energy','Honda R&D','tree consulting','Netzero Protcol','ATRX','Madrid Space Europe','SASIC (South Australian Space Industry Centre)','Kiwi'}
NOLINK={'AVG (MobiTV)','Selfsat','Rusnavgeoset','Ruide Surveying Instrument Co. Ltd.','North Group Ltd.','Harris Geospatial Solutions UK Ltd','HZC Technology Co. Ltd','Atlanta RF Tech','Tianyu Optical & Electronic Instrument','NavCom','Star TV México','Hrvatski Telekom (MAXtv)','Satellite Tracking of People','SMAJAYU','Glorystar Satellite Systems'}
RENAME={'BT':'BT Group','Quantum':'Quantum (EARSC member)','NEO':'NEO (Netherlands Geomatics)','3CORETEL':'3Coretel','iabg':'IABG','Sharp':'Sharp','ALSO SPACE':'Also Space','GIM':'GIM','Harris Geospatial Solutions UK Ltd':'NV5 Geospatial (formerly Harris Geospatial Solutions UK)','FJ Dynamics Co., Ltd.':'FJ Dynamics','MVE':'MVE','geosys/Earthdaily Agro':'EarthDaily Agro (Geosys)'}
LYSRC='https://www.lyngsat.com/packages/'
EVL={'D':'','L':'https://www.lyngsat.com/packages/asia.html'}
LIST={l[1].strip(' :').lower():l[0] for l in json.load(open('round5/lists/lists.json')) if l[0] in('EARSC','SME4SPACE','SIAA','UKspace','WGIC','GSOA','WTA','Space Bandits')}
DIRU={'EARSC':('the members list of EARSC, the European association of Earth-observation companies','https://earsc.org/earsc-members-directory/'),'SME4SPACE':('the members list of SME4SPACE, the association of small European space firms','https://sme4space.org/members/'),'IGS':('the International GNSS Service list of satellite-navigation receivers and antennas','https://files.igs.org/pub/station/general/rcvr_ant.tab'),'Space Bandits':('the Space Bandits directory of space companies','https://www.spacebandits.io/space-companies'),'SIAA':('the members list of the Space Industry Association of Australia','https://www.spaceindustry.com.au/members/'),'UKspace':('the members list of UKspace, the British space trade association','https://www.ukspace.org/ukspace-members/'),'WGIC':('the members list of the World Geospatial Industry Council','https://wgicouncil.org/members/'),'GSOA':('the members list of the Global Satellite Operators Association','https://gsoa.space/members/'),'WTA':('the World Teleport Association rankings of teleport operators','https://satellitemarkets.com/market-trends/world-teleport-association-publishes-top-operator-rankings-2025'),'NL':('the NewSpace Index list of small launchers','https://www.newspace.im/launchers')}
GS={'Airbus Secure Communications','Elveo','Astrum Mobile','Amazon Leo (Project Kuiper)','Neo Space Group','Auden Techno','Bluwave (BW-Ant)','Global Invacom','Institute for Information Industry','Integrasys','Kratos Defense & Security Solutions','River Advisers','SaudiNet Link','SpaceBridge','SWISSto12'}
WT={'e& (Etisalat)','Telstra','du (Emirates Integrated Telecommunications)','Jordan Media City','SupremeSAT','Horizon Teleports','Satellite Mediaport Services','Milano Teleport','Vivacom'}
UK={'BT','BAE Systems','CGI','ClearSpace','Critical Software','EnerSys (ABSL)','Filtronic','Frazer-Nash Consultancy','Kudelski Labs','Starion Group','Lockton','Spirent Communications'}
def dirof(c):
    if c['what'].startswith('nl:'): return 'NL'
    if c['n'] in GS: return 'GSOA'
    if c['n'] in WT: return 'WTA'
    if c['n'] in UK: return 'UKspace'
    if c['n']=='Topcon': return 'IGS'
    for x in [c['n'],*c['al']]:
        if x.lower() in LIST: return LIST[x.lower()]
    if c['what']=='Satellite-navigation receivers or antennas' or c['n']=='Topcon' or c['n']=='Leica Geosystems': return 'IGS'
    if c['what'].startswith('Satellite or spacecraft parts'): return 'SME4SPACE'
    return 'SIAA' if c['cc']=='AU' else 'Space Bandits'
LYF=json.load(open('round5/lists/lyu.json')); LYN={re.sub(r'^• ','',v).lower():k for k,v in LYF.items()}
T=json.load(open('round5/lists/ted.json')); TN={}
for k,v in T.items():
    for ns in (v.get('winner-name') or {}).values():
        for n in ns: TN.setdefault(n.strip(),[]).append(k)
WQ={(v[0] or '').lower():q for q,v in json.load(open('round5/lists/wds.json')).items()}
WQ.update({'new space intelligence':'Q135914239','satellite tracking of people':'Q140193045','ecological intelligence':'Q140042821','origingps':'Q16688694','laipac technology':'Q54912808','enveo':'Q107518283','comrod':'Q105846732','chelton':'Q138209960','ktv (falkland islands)':'Q6339297'})
TR='https://trai.gov.in/sites/default/files/2024-08/VSAT_Service_Provider_2024.pdf'; TRN="the Indian telecom regulator's list of satellite (VSAT) licence holders"
EVX={'Reliance Jio Infocomm':(TRN,TR),'BSNL':(TRN,TR),'HCL Comnet Systems & Services':(TRN,TR),'Nelco':(TRN,TR),'Saft':('the French space agency sheet on its satellite batteries','https://cnes.fr/sites/default/files/2024-06/SAFT_2020-04-14_V2.pdf'),'STMicroelectronics':('its own page on satellite chips','https://www.st.com/content/st_com/en/about/innovation-and-technology/low-earth-orbit-connectivity.html'),'UHP Networks':('a dealer page describing its satellite routers','https://www.satmarin.com/?p=865'),'LIG Nex1':('a press report on its satellite radar work','https://www.kedglobal.com/[exclusive]-aerospace-defense/newsView/ked202111220011'),'Humax':('a market research page on its satellite receivers','https://www.abiresearch.com/companies/humax')}
new=[]; upd=C.defaultdict(lambda:dict(roles=set(),s=set(),what='')); rep=C.Counter(); dropped=[]
def site(c):
    w=W.get(c['n'],{})
    if not c['u'] or c['n'] in NOLINK: return ''
    if 'dead' in w: return ('https://'+c['u'] if '//' not in c['u'] else c['u']) if w.get('code') in('403','401','429','503') else ''
    return w.get('fu','').split('?')[0].replace(':443/','/') or ''
def alive(c): return bool(site(c))
def kw(c): return bool(W.get(c['n'],{}).get('kw'))
for c in CAND:
    if c['n'] in DROP: dropped.append((c['n'],'no satellite work shown')); continue
    if DUP.get(c['n']):
        k=BY[DUP[c['n']]]; upd[k]['roles']|=set(c['roles']); upd[k]['s'].add(c['src'] if c['src'] in 'DLT' else 'D' if c['src'] in 'NV' else 'H'); upd[k]['what']=c['what']; rep['merged']+=1; continue
    s=c['src']; ev=''; evn=''
    if c['n'] in EVX: evn,ev=EVX[c['n']]
    elif s=='H' and not kw(c): dropped.append((c['n'],'own site does not mention satellites or did not open')); continue
    if s=='W' and not kw(c) and c['n'] not in('JSC KazSat','Labuan Teleport','Satellite Network (SNET)','Local Authorities Satellite Communications Organization','MNC Vision (formerly Indovision)','K+ (Vietnam Satellite Digital Television)','KTV (Falkland Islands)','Glorystar Satellite Systems','Saorsat (RTÉ)','GAMMA Remote Sensing','ISC Kosmotras','Yuzhnoye (Pivdenne) Design Office','Satellite Tracking of People','MizarVision','Benish GPS','Satmap','OriginGPS','Technologie Satelitarne','Televes'): dropped.append((c['n'],'not confirmed')); continue
    if s=='R' : s='C'
    what=c['what']
    if s=='N': s='D'; evn,ev="NASA's survey of small-satellite parts makers",'https://www.nasa.gov/smallsat-institute/sst-soa/'
    elif s=='V':
        s='D'; evn,ev=('the exhibitors announced for the SATELLITE trade show','https://www.satshow.com/') if c['n'] not in('LAND INFO Worldwide Mapping','Telefónica Global Solutions','Intouch Holdings') else ('the Craft directory of satellite companies','https://craft.co/satellite-companies')
    elif s=='D':
        d=dirof(c); evn,ev=DIRU[d]
        if d in('SME4SPACE','SIAA','UKspace','WGIC','Space Bandits') and not kw(c) and c['n'] not in('BAE Systems','BT','Telstra','TransAstra','Hensoldt'): dropped.append((c['n'],d+': own site does not mention satellites or did not open')); continue
        if d=='NL':
            v=NL.get(what[3:]) or {}; what='Small rockets, '+{'Development':'not yet flown to orbit','Operational':'flying','Retired':'no longer flying','Retired?':'no longer flying'}.get(v.get('st'),'') if v else 'Rockets'
            if v.get('u'): ev='https://www.newspace.im/'+v['u']
    if s=='W':
        q=WQ.get(c['n'].lower()) or next((WQ[a.lower()] for a in c['al'] if a.lower() in WQ),None) or next((WQ[k_] for k_ in WQ if k_ and len(k_)>5 and k_ in c['n'].lower()),None)
        ev='https://www.wikidata.org/wiki/'+q if q else ''; evn='Wikidata'
    if s=='L':
        q=next((LYN[x.lower()] for x in [c['n'],re.sub(r'\s*\(.*','',c['n']),*c['al']] if x.lower() in LYN),None)
        if not q and not kw(c): dropped.append((c['n'],'not on the listing')); continue
        ev='https://www.lyngsat.com'+q if q else EVL['L']; evn='the LyngSat listing of television sent by satellite'
    if s=='T':
        n=what[4:]; k=TN.get(n.strip()) or []; ev='https://ted.europa.eu/en/notice/-/detail/'+k[0] if k else ''; evn='a contract notice in the EU register (TED)'; what=''
    roles=c['roles']
    new.append(dict(n=RENAME.get(c['n'],c['n']),on=c['n'],cc=c['cc'],town=c['town'],roles=roles,s=s,u=site(c),what=what,ev=ev,evn=evn,al=[a for a in dict.fromkeys(c['al']) if a and a!=c['n'] and len(a)<70]))
for n,en,k,src,roles,what,u in ON:
    if src in 'NV': upd[k]['s'].add('D'); continue
    if src in('D','L','T'): upd[k]['s'].add(src); upd[k]['roles']|=set() if src=='D' and what.startswith(('nl:',)) else (set(roles) if src!='D' or not what.startswith('Satellite or') else set())
# registers
ACR={'VSAT','GPS','TV','UK','USA','LLC','LP','LLP','PLC','GMBH','AST','ITC','EMS','MDA','SCS','MO','NET','IP','SOS','SA','SETIPP','R','C','I','IT','WLL','AL','II','III','UPS','SES','SAS','COM'}
LOW={'DE','LA','A','LE','EN','DEL','Y','AND','OF','POR','DU'}
def tc(s):
    o=[]
    for i,w in enumerate(s.split()):
        c=re.sub(r'[^A-Za-z0-9&]','',w).upper()
        o.append(w.upper() if c in ACR and not(c in('NET','COM','SAT','AL') and len(s.split())>2 and i and not c=='SAT') else w.lower() if c in LOW and i else w[:1].upper()+w[1:].lower() if w[:1]!='(' else '('+(w[1:].upper() if c in ACR else w[1:].capitalize()))
    return ' '.join(o).replace('Satcom.com','satcom.com')
USK={'SPACE EXPLORATION','INMARSAT','SES SPACE','IRIDIUM','INTELSAT','BOEING','MDA GEO','ECHOSTAR','BLACKSKY','ISIS -','PLANET SAT','G2 SAT','COMTECH SAT','LANTERIS','ALEUT','SPACE DATA ASS','UNIVERSAL SPACE','EUTELSAT'}
AD=json.load(open('round5/usaddr5.json')) if os.path.exists('round5/usaddr5.json') else {}
seen=set()
for n,i,a,h in REG['us']:
    if h or any(n.startswith(x) for x in USK if x not in('EUTELSAT','SES SPACE')) or n.startswith('INMARSAT'): continue
    if n in seen: continue
    seen.add(n); l=(AD.get(i) or {}).get('loc') or {}
    new.append(dict(n=tc(n),cc=l.get('country_code','USA')[:3],town=(l.get('city_name') or '').title(),roles='u',s='S',u='',what='',ev='https://www.usaspending.gov/recipient/'+i+'/latest',evn='the U.S. contract register',al=[],ct=round(a/1e6,3),addr=dict(a=l.get('address_line1') or '',city=l.get('city_name') or '',st=l.get('state_code') or '',zip=(l.get('zip') or '')[:5],us=l.get('country_code')=='USA')))
UKS={'AMAZON KUIPER UK','AVANTI HYLAS','AVANTI SPACE 3','AVANTI SPACE LIMITED','AVANTI BROADBAND','DBSD','INMARSAT','EUTELSAT UK','VIASAT','AST SPACEMOBILE UK','GLOBECAST UK','GROUND CONTROL','SPIRE GLOBAL UK','IRIDIUM SATELLITE UK','INTELLIAN LIMITED','AND GROUP','FIBRE WORKS','INFRASTRUCTURE NETWORKS','MOBIL INFORMATION','GLOBAL RADIODATA COMMUNICATIONS HOLDINGS','CELESTIA TECH','APPLIED SATELLITE TECH','PACE OVERSEAS','INTELSAT GLOBAL'}
for n,i,a,acc,h in REG['uk']:
    if h or any(n.startswith(x) for x in UKS): continue
    new.append(dict(n=tc(n),cc='GB',town=a[2].title(),roles='r',s='C',u='',what='',ev='https://find-and-update.company-information.service.gov.uk/company/'+i,evn="Britain's company register, where satellite telecommunications is its only declared business",al=[],addr=dict(a=', '.join(x for x in a[:2] if x).title(),city=a[2].title(),zip=a[5],uk=1)))
FRS={'GROUPE CANAL+','MBC FRANCE'}
for n,i,a,x,y,h in REG['fr']:
    if h or n in FRS: continue
    new.append(dict(n=tc(re.sub(r'\s*\(.*','',n)) if n!='SETIPP (S.E.T.I.P.P.)' else 'SETIPP',cc='FR',town='',roles='r',s='C',u='',what='',ev='https://annuaire-entreprises.data.gouv.fr/entreprise/'+i,evn="France's company register, where satellite telecommunications is its main declared business",al=[],xy=[float(x),float(y)] if x else None,addr=dict(a=tc(a or ''))))
MX=json.load(open('reg/mx5174.json')); m={}
for r in MX:
    n=r['RAZ_SOCIAL'].strip()
    if n and (n not in m or r['PER_OCU']>m[n]['PER_OCU']): m[n]=r
MXS={'ELARA','OFICINAS SA','SATELITES MEXICANOS'}
for n,r in m.items():
    if r['PER_OCU'].startswith('0 a 5') or any(n.startswith(x) for x in MXS): continue
    nn=re.sub(r'\b(S\.?A\.?P?I?\.? ?(B )?DE C\.?V\.?|S DE RL( DE CV| MI)?)\s*$','',n).strip()
    new.append(dict(n=tc(nn),cc='MX',town=r['MUNICIPIO'],roles='r',s='C',u='',what='',ev='https://www.inegi.org.mx/app/mapa/denue/',evn="Mexico's national directory of businesses, where its activity is satellite telecommunications",al=[n],xy=[float(r['LONGITUD']),float(r['LATITUD'])],addr=dict(a=' '.join(x for x in (r['TIPO_VIAL'],r['NOM_VIAL'],r['NUMERO_EXT']) if x and x!='0').title()+', '+r['COD_POSTAL'])))
# launch agencies of the satellite catalogue
CCG={'US':'US','RU':'RU','CN':'CN','J':'JP','D':'DE','KR':'KR','I-ELDO':'FR'}
NN={norm(x):e for e in new for x in [e['n'],e.get('on',''),*e['al']]}
AK={'CAS Space':'ZKYT','OneSpace':'LYK','Space One':'SPONE','Firefly Aerospace':'FFLY','Isar Aerospace':'ISAR','ABL Space Systems':'ABLSS','Relativity Space':'RELSP','INNOSPACE':'INNOSP','ISC Kosmotras':'KTRAS'}
IV={v:k for k,v in AK.items()}
for e in LA:
    lv=[e['n'],e['f'],e['y'][0],e['y'][1],e['lv']]
    if 'k' in e: upd[e['k']]['roles'].add('L'); upd[e['k']].setdefault('lv',[]).append(lv); continue
    o=e['o']; t=next((x for x in new if x['n']==IV.get(e['u'])),None)
    if t: t['lv']=lv; t['cat']=[float(o[10]),float(o[11])]; 
    else: new.append(dict(n=o[15] if o[15] not in('','-') else o[8],cc=CCG.get(o[2],''),town=o[9].split(':')[0],roles='L',s='G',u='',what='',ev='https://planet4589.org/space/gcat/',evn='the launch list of the satellite catalogue',al=[o[7]] if o[7]!='-' else [],lv=lv,cat=[float(o[10]),float(o[11])],cls=o[4]))
TWN={}
for l in open('round5/towns.txt'):
    a,b,c_=l.rstrip('\n').split('|'); TWN[a]=(b,c_)
for e in new:
    for k_ in (e['n'],e.get('on')):
        if k_ in TWN: e['cc'],e['town']=TWN[k_][0],TWN[k_][1]
# one entry per name
U={}
for e in new:
    k=norm(e['n'])
    if k in U: rep['repeat']+=1; continue
    U[k]=e
new=list(U.values())
print('W without item',[e['n'] for e in new if e['s']=='W' and not e['ev']])
json.dump(dict(new=new,upd={str(k):dict(roles=sorted(v['roles']),s=sorted(v['s']),what=v['what'],lv=v.get('lv')) for k,v in upd.items()}),open('round5/new5.json','w'),ensure_ascii=False,indent=0)
print(len(new),'new;',len(upd),'updated',dict(rep)); print(C.Counter(e['s'] for e in new),C.Counter(x for e in new for x in e['roles'])); print('DROPPED',len(dropped),dropped)
