from common import *
import zipfile,io
from rapidfuzz import fuzz
Z=json.load(open('comb.size2.json'))['R']
need=[i for i,r in enumerate(Z) if not r.get('z')]
nm=lambda n:' '.join(x for x in base(cl(n)).split() if x not in {'inc','ltd','limited','ltee','corp','corporation','llc','the','pty','plc'})
def sim(a,b):
    if not a or not b: return 0
    s=fuzz.token_sort_ratio(a,b); t=fuzz.ratio(a.replace(' ',''),b.replace(' ','')); return max(s,t)
out=[]
# Canada: same first three postcode characters and a near-identical name
ca={i for i in need if R[i]['cc']=='CA'}; fsa=collections.defaultdict(set); K=collections.defaultdict(set)
for i in ca:
    for a in alts(R[i]): K[k1(a)].add(i)
with open('ca_contracts.csv',encoding='utf-8-sig',errors='ignore') as f:
    for x in csv.DictReader(f):
        p=(x['vendor_postal_code'] or '').upper().replace(' ','')[:3]
        if len(p)==3:
            for i in K.get(k1(x['vendor_name']),()): fsa[p].add(i)
print('fsa',len(set().union(*fsa.values())),len(ca))
N={i:{nm(a) for a in alts(R[i])} for i in need}
def best(c,n,thr):
    b=nm(n); r=max(((max(sim(a,b) for a in N[i]),i) for i in c),default=(0,0)); return r if r[0]>=thr and len(b.replace(' ',''))>=6 else None
seen={}
def tryc(p,names,val,src):
    c=fsa.get(p)
    if not c: return
    for n in names:
        if not n: continue
        k=(p,n)
        if k not in seen: seen[k]=best(c,n,88)
        if seen[k]: out.append((seen[k][1],src,n,val,seen[k][0])); return
for f in ('cb_new.csv','cb_old.csv'):
    with open(f,encoding='utf-8-sig',errors='ignore') as h:
        for x in csv.DictReader(h):
            e=x['supplierEmployeeCount-fournisseurNombreEmployes-eng']
            if e and e!='UNKNOWN': tryc((x['supplierAddressPostalCode-fournisseurAdresseCodePostal'] or '').upper().replace(' ','')[:3],{x['supplierLegalName-nomLegalFournisseur-eng'],x['supplierOperatingName-nomCommercialFournisseur-eng']},(x['contractAwardDate-dateAttributionContrat'][:4],e),'CB')
z=zipfile.ZipFile('qc.zip'); E={}
with z.open('Entreprise.csv') as f:
    for x in csv.DictReader(io.TextIOWrapper(f,encoding='utf-8-sig')):
        p=(x['ADR_DOMCL_LIGN4_ADR'] or '')[:3]
        if p in fsa and x['COD_INTVAL_EMPLO_QUE'] and x['COD_INTVAL_EMPLO_QUE'] in 'ABCDEFGHIJKL': E[x['NEQ']]=(p,x['COD_INTVAL_EMPLO_QUE'],x['COD_STAT_IMMAT'])
with z.open('Nom.csv') as f:
    for x in csv.DictReader(io.TextIOWrapper(f,encoding='utf-8-sig')):
        if x['NEQ'] in E: e=E[x['NEQ']]; tryc(e[0],{x['NOM_ASSUJ']},(x['NEQ'],e[1],e[2]),'QC')
z=zipfile.ZipFile('odbus.zip')
with z.open('ODBus_v1/ODBus_v1.csv') as f:
    for x in csv.DictReader(io.TextIOWrapper(f,encoding='utf-8',errors='ignore')):
        if x['total_no_employees'] not in('..','','0','0.0'): tryc((x['postal_code'] or '').upper().replace(' ','')[:3],{x['business_name'],x['alt_business_name'] if x['alt_business_name']!='..' else ''},x['total_no_employees'],'OD')
print('CA',len({o[0] for o in out}))
# United States: same ZIP (address on file) or same state, near-identical name
from us import stt
us=[i for i in need if R[i]['cc']=='US' and R[i].get('w')]; zp=collections.defaultdict(set); sp=collections.defaultdict(set)
for i in us:
    m=re.findall(r'\b(\d{5})(?:-\d{4})?\b',str(R[i]['w'].get('ad') or ''))
    if m: zp[m[-1]].add(i)
    for a in N[i]:
        if stt[i]: sp[(stt[i],a.replace(' ','')[:4])].add(i)
s2={}
def tryu(n,zs,sts,v,src):
    for q in zs:
        c=zp.get(q[:5])
        if c:
            k=(q[:5],n)
            if k not in s2: s2[k]=best(c,n,84)
            if s2[k]: out.append((s2[k][1],src,n,v,s2[k][0],'zip')); return
    b=nm(n).replace(' ','')[:4]
    for s in set(sts):
        c=sp.get((s,b))
        if c:
            k=(s,n)
            if k not in s2: s2[k]=best(c,n,93)
            if s2[k]: out.append((s2[k][1],src,n,v,s2[k][0],'st')); return
for f in ['ppp_big.csv']+[f'ppp_{i}.csv' for i in range(1,13)]:
    with open(f,encoding='latin-1') as h:
        rd=csv.reader(h); H=next(rd); a,b,c,j,z1,z2=[H.index(x) for x in ('BorrowerName','BorrowerState','ProjectState','JobsReported','BorrowerZip','ProjectZip')]
        for x in rd:
            if len(x)>j and x[j]: tryu(x[a],{x[z1],x[z2]},(x[b],x[c]),int(float(x[j])),'PP')
for f,cs in (('f5500.zip',('SPONSOR_DFE_NAME','SPONS_DFE_MAIL_US_STATE','SPONS_DFE_MAIL_US_ZIP','TOT_ACTIVE_PARTCP_CNT')),('f5500sf.zip',('SF_SPONSOR_NAME','SF_SPONS_US_STATE','SF_SPONS_US_ZIP','SF_TOT_ACT_PARTCP_BOY_CNT'))):
    z=zipfile.ZipFile(f); rd=csv.reader(io.TextIOWrapper(z.open(z.namelist()[0]),encoding='latin-1')); H=next(rd); a,b,c,j=[H.index(x) for x in cs]
    for x in rd:
        if len(x)>j and x[j].isdigit() and int(x[j])>0: tryu(x[a],{x[c]},(x[b],),int(x[j]),'55')
print('US',len({o[0] for o in out if R[o[0]]['cc']=='US'}),len(us))
# United Kingdom: company register, near-identical names
gb=[i for i in need if R[i]['cc']=='GB']; gp=collections.defaultdict(set)
for i in gb:
    for a in N[i]: gp[a.replace(' ','')[:4]].add(i)
z=zipfile.ZipFile('ch.zip'); s3={}
with z.open(z.namelist()[0]) as f:
    rd=csv.reader(io.TextIOWrapper(f,encoding='utf-8',errors='ignore')); H=[x.strip() for x in next(rd)]; c=H.index('Accounts.AccountCategory')
    for x in rd:
        if len(x)<50: continue
        q=gp.get(re.sub('[^a-z0-9]','',x[0].lower())[:4])
        if q:
            r=best(q,x[0],93)
            if r: out.append((r[1],'CH',x[0],(x[1],x[c]),r[0]))
print('GB',len({o[0] for o in out if R[o[0]]['cc']=='GB'}),len(gb))
json.dump(out,open('fz.json','w'),ensure_ascii=False)
import random; random.seed(5)
for cc in('CA','US','GB'): 
    l=list({(o[0],o[2]):o for o in out if R[o[0]]['cc']==cc}.values()); print(cc); [print('  ',R[o[0]]['n'],'|',o[2],o[3],int(o[4]),o[5:] ) for o in random.sample(l,min(28,len(l)))]
