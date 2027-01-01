from common import *
import zipfile,io
A,B,P=index(lambda r:r['cc']=='CA')
T3=collections.defaultdict(set)
for i,r in enumerate(R):
    if r['cc']=='CA':
        for n in alts(r):
            if k3(n): T3[k3(n)].add(i)
M=collections.defaultdict(lambda:collections.defaultdict(list))  # src -> i -> [(level,value,name)]
_seen={}
def put(src,names,val):
    for n in names:
        if not n: continue
        if pre(n) not in P:
            continue
        h=[(i,1) for i in A.get(k1(n),())] or [(i,2) for i in B.get(k2(n),())] or [(i,3) for i in T3.get(k3(n),())]
        for i,l in h: M[src][i].append((l,val,n))
        if h: return
CB=collections.defaultdict(float)
for f in ('cb_new.csv','cb_old.csv'):
    with open(f,encoding='utf-8-sig',errors='ignore') as h:
        for x in csv.DictReader(h):
            e=x['supplierEmployeeCount-fournisseurNombreEmployes-eng']
            if e and e!='UNKNOWN': put('CB',{x['supplierLegalName-nomLegalFournisseur-eng'],x['supplierStandardizedName-nomNormaliseFournisseur-eng'],x['supplierOperatingName-nomCommercialFournisseur-eng']},(x['contractAwardDate-dateAttributionContrat'][:4],e))
z=zipfile.ZipFile('qc.zip'); D='ABCDEFGHIJKL'; E={}
import re
with z.open('Entreprise.csv') as f:
    for x in csv.DictReader(io.TextIOWrapper(f,encoding='utf-8-sig')):
        if x['COD_INTVAL_EMPLO_QUE'] in D and x['COD_INTVAL_EMPLO_QUE'] and re.match('[GHJ]',x['ADR_DOMCL_LIGN4_ADR'] or ''): E[x['NEQ']]=(x['COD_INTVAL_EMPLO_QUE'],x['COD_STAT_IMMAT'])
with z.open('Nom.csv') as f:
    for x in csv.DictReader(io.TextIOWrapper(f,encoding='utf-8-sig')):
        if x['NEQ'] in E: put('QC',{x['NOM_ASSUJ'],x['NOM_ASSUJ_LANG_ETRNG']},(x['NEQ'],)+E[x['NEQ']]+(x['TYP_NOM_ASSUJ'],x['STAT_NOM']))
z=zipfile.ZipFile('odbus.zip')
with z.open('ODBus_v1/ODBus_v1.csv') as f:
    for x in csv.DictReader(io.TextIOWrapper(f,encoding='utf-8',errors='ignore')):
        e=x['total_no_employees']
        if e not in('..','','0','0.0'): put('OD',{x['business_name'],x['alt_business_name']},e)
with open('van.csv',encoding='utf-8-sig') as f:
    for x in csv.DictReader(f,delimiter=';'):
        try: e=float(x['numberofemployees'] or 0)
        except: continue
        if e>=1: put('VA',{x['businessname'].split('(')[0],x['businesstradename']},(x['folderyear'],e))
for x in csv.DictReader(open('s211.csv',encoding='utf-8-sig',errors='ignore')): put('S2',{x['Title'].split(':')[0]},1)
json.dump({s:{i:v[:60] for i,v in m.items()} for s,m in M.items()},open('ca_m.json','w'),ensure_ascii=False)
need={i for i,r in enumerate(R) if r['cc']=='CA' and not r.get('z')}; tot=set()
for s,m in M.items(): print(s,len(m),len(need&set(m)),len(need&set(m)-tot)); tot|=set(m)
print('need',len(need),'found',len(need&tot))
import random; random.seed(1)
print([R[i]['n'] for i in random.sample(sorted(need-tot),150)])
