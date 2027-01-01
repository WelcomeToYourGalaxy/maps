from common import *
import zipfile,io
out=collections.defaultdict(dict)
def idx(cs):
    A=collections.defaultdict(set)
    for i,r in enumerate(R):
        if cs(r):
            for n in alts(r):
                if len(k1(n))>=4: A[k1(n)].add(i)
    return A
big=lambda r:(r.get('w') or {}).get('rv') or 0
# Germany
A=idx(lambda r:r['cc']=='DE' or big(r)>5000)
for x in json.load(open('de_lob.json'))['results']:
    l=x['lobbyistIdentity']
    if l['identity']!='ORGANIZATION' or not x['accountDetails'].get('activeLobbyist',True): continue
    e=x['financialExpenses'].get('financialExpensesEuro') or {}
    for i in A.get(k1(l['name']),()): out[i]['DE']=[e.get('from'),e.get('to'),x['registerEntryDetails']['detailsPageUrl'],l['name']]
# France
A=idx(lambda r:r['cc']=='FR' or big(r)>5000)
def amt(s):
    v=[int(re.sub(r'\D','',y)) for y in re.findall(r'\d[\d\s\xa0\u202f]*',s or '')]; return (v[0] if len(v)>1 or '>' in s else 0, v[-1]) if v else None
for x in json.load(open('fr_lob.json'))['publications']:
    for n in (x.get('denomination'),x.get('nomUsage')):
        for i in A.get(k1(n or ''),()):
            a=None
            for e in x.get('exercices') or []:
                p=e['publicationCourante']
                if p.get('montantDepense') and p['dateFin'][-4:]>='2023': a=(amt(p['montantDepense']),p['dateFin'][-4:],p['montantDepense'])
            out[i]['FR']=[a,x['identifiantNational'],x['denomination']]
# California, last four quarters
A=idx(lambda r:r['cc']=='US' or big(r)>1000)
z=zipfile.ZipFile('calaccess.zip'); F={}
def tsv(n): return csv.reader(io.TextIOWrapper(z.open('CalAccess/DATA/'+n),encoding='latin-1'),delimiter='\t',quoting=csv.QUOTE_NONE)
import datetime as D
rd=tsv('CVR_LOBBY_DISCLOSURE_CD.TSV'); H=next(rd); ix=[H.index(c) for c in('FILING_ID','AMEND_ID','FORM_TYPE','FILER_NAML','THRU_DATE','FILER_ID')]
for x in rd:
    if len(x)<=max(ix): continue
    f,a,t,n,d,fi=[x[j] for j in ix]
    if t!='F635' or not d: continue
    try: dt=D.datetime.strptime(d.split()[0],'%m/%d/%Y')
    except: continue
    if not D.datetime(2025,10,1)<=dt<=D.datetime(2026,9,30): continue
    h=A.get(k1(n),())
    if h: F[(f,a)]=(h,n,dt,fi)
S={}
rd=tsv('SMRY_CD.TSV'); next(rd)
for x in rd:
    if len(x)>5 and x[4]=='F635' and x[2]=='ABCD' and (x[0],x[1]) in F:
        h,n,dt,fi=F[(x[0],x[1])]; k=(fi,dt)
        if k not in S or int(x[1])>=S[k][0]: S[k]=(int(x[1]),float(x[5] or 0),h,n)
print('CA filings',len(F),len(S))
for (fi,dt),(a,v,h,n) in S.items():
    for i in h: o=out[i].setdefault('CA',[0,n,fi]); o[0]+=v
# Washington State
A2=A
for x in json.load(open('wa_lob.json')):
    if x.get('year') in('2025','2026'):
        for i in A2.get(k1(x.get('employer_name','')),()):
            o=out[i].setdefault('WA',[0,x.get('employer_name','')]); v=float(x.get('total_exp') or 0); o[0]=max(o[0],v)
# company political action committees, 2025-26
Z=zipfile.ZipFile('cm26.zip'); P={}
for l in io.TextIOWrapper(Z.open(Z.namelist()[0]),encoding='latin-1'):
    x=l.rstrip('\n').split('|')
    if x[12] in('C','') or x[12]=='C': P[x[0]]=(x[1],x[13])
Z=zipfile.ZipFile('pac26.zip')
for l in io.TextIOWrapper(Z.open(Z.namelist()[0]),encoding='latin-1'):
    x=l.rstrip('\n').split('|')
    if x[0] in P and P[x[0]][1]:
        for i in A.get(k1(P[x[0]][1]),()): o=out[i].setdefault('PAC',[0,P[x[0]][0],x[0]]); o[0]+=float(x[12] or 0)
# UK party donations
import os
A=idx(lambda r:r['cc'] in('GB',)); f='uk_don_all.csv' if os.path.getsize('uk_don_all.csv')>1500000 else 'uk_don.csv'
for x in csv.DictReader(open(f,encoding='utf-8-sig')):
    for i in A.get(k1(x['DonorName']),()):
        o=out[i].setdefault('UK',[0,x['DonorName'],9999]); o[0]+=float(re.sub(r'[^\d.]','',x['Value']) or 0); o[2]=min(o[2],int(x['AcceptedDate'][-4:]))
json.dump(out,open('lob2.json','w'),ensure_ascii=False)
print(f,len(out),{k:sum(k in v for v in out.values()) for k in('DE','FR','CA','WA','PAC','UK')})
import random; random.seed(1)
for k in('DE','FR','CA','WA','PAC','UK'): print(k,[(R[i]['n'],R[i]['cc'],v[k]) for i,v in random.sample(list(out.items()),len(out)) if k in v][:7])
print('small US', [(R[i]['n'],list(v.items())) for i,v in out.items() if R[i]['cc']=='US' and not big(R[i])][:40])
