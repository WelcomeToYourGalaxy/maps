import collections, json, re
from g1 import rd
C=collections.Counter
sat=rd('satcat.tsv')+rd('satcat100k.tsv')+rd('tmpcat.tsv'); aux=rd('auxcat.tsv'); ps=rd('psatcat.tsv')+rd('pauxcat.tsv')+rd('psatcat100k.tsv')+rd('ptmpcat.tsv'); org=rd('orgs.tsv'); cur=rd('currentcat.tsv'); act=rd('active.tsv')
OBJ={}
for r in sat+aux: OBJ[r['JCAT']]=r      # last phase wins
PS={r['JCAT']:r for r in ps}
CUR={r['JCAT']:r for r in cur}
ACT={r['JCAT'] for r in act}
ORG={r['Code']:r for r in org}
def ucode(c):
    o=ORG.get(c); return o['UCode'] if o else None
unk=C()
def owners(s):
    out=[]
    for c in re.split(r'[/,]',s or ''):
        c=c.strip().rstrip('?')
        if not c or c=='-': continue
        u=ucode(c)
        if u: out.append(u)
        else: unk[c]+=1
    return out
def inorbit(j):
    c=CUR.get(j); return bool(c) and c['ExpandedStatus'].startswith('In Earth orbit')
SKIP={'SS','PLAN','RV','RB'}
A=collections.defaultdict(lambda: C()); CAT=collections.defaultdict(C); YR=collections.defaultdict(list); NM=collections.defaultdict(C)
tot=C()
PAY={}
for j,r in OBJ.items():
    if r['Type'][:1]!='P': continue
    p=PS.get(j)
    cat=(p['Category'] if p else '').rstrip('*?'); cats=[x.rstrip('*?') for x in cat.split('/') if x]
    if cats and all(x in SKIP for x in cats): tot['skipped_'+cats[0]]+=1; continue
    cls=p['Class'] if p else ''
    ow=owners(r['Owner']); mf=owners(r['Manufacturer'])
    io=inorbit(j); ac=j in ACT
    cu=CUR.get(j); orb=(cu or {}).get('OpOrbit','')
    leo=io and orb[:3] in ('LEO','LLE','VLE','SSO')
    es=(cu or {}).get('ExpandedStatus','')
    re_=es.startswith('Reentered') or es.startswith('Deorbited')
    y=r['LDate'][:4]
    tot['pay']+=1; tot['leo']+=leo; tot['re5']+=(re_ and y.isdigit() and int(y)>=2019); tot['io']+=io; tot['act']+=ac; tot['dead']+=(io and not ac); tot['re']+=re_; tot['mil']+=('D' in cls)
    PAY[j]=(ow,mf)
    for role,L in (('o',ow),('b',mf)):
        for u in set(L):
            a=A[u]; a[role+'n']+=1; a[role+'io']+=io; a[role+'act']+=ac; a[role+'dead']+=(io and not ac); a[role+'re']+=re_; a[role+'mil']+=('D' in cls); a[role+'leo']+=leo; a[role+'gov']+=('D' in cls or 'C' in cls)
            if y.isdigit(): YR[u].append(int(y))
            if role=='o': NM[u][re.split(r'[\s\-_/(]*\d',(r['PLName'] if r['PLName'] not in('-','') else r['Name']))[0].strip() or r['Name']]+=1
    both=set(ow)|set(mf)
    for u in both:
        for c2 in cats[:1]: CAT[u][c2]+=1
        a=A[u]; a['t']+=1; a['io']+=io; a['act']+=ac; a['dead']+=(io and not ac); a['re']+=re_; a['mil']+=('D' in cls); a['leo']+=leo; a['gov']+=('D' in cls or 'C' in cls); a['re5']+=(re_ and y.isdigit() and int(y)>=2019)
# debris: objects D or C in orbit, walk parents to a payload
def root(j,depth=0):
    r=OBJ.get(j)
    if not r or depth>12: return None
    if r['Type'][:1]=='P': return j
    if r['Type'][:1]=='R': return 'R'
    p=r['Parent'].split()[0] if r['Parent'] else ''
    return root(p,depth+1) if p and p!='-' else None
for j,r in OBJ.items():
    if r['Type'][:1] not in 'DC': continue
    rt=root(j); io=inorbit(j)
    tot['deb']+=1; tot['deb_io']+=io
    if rt=='R': tot['deb_rocket']+=1; tot['deb_rocket_io']+=io
    elif rt in PAY:
        tot['deb_pay']+=1; tot['deb_pay_io']+=io
        ow,mf=PAY[rt]
        for u in set(ow)|set(mf):
            A[u]['deb']+=1; A[u]['deb_io']+=io
        for u in set(ow): A[u]['odeb']+=1; A[u]['odeb_io']+=io
    else: tot['deb_other']+=1; tot['deb_other_io']+=io
tot['rb_io']=sum(1 for j,r in OBJ.items() if r['Type'][:1]=='R' and inorbit(j))
print(dict(tot)); print('unknown org codes',len(unk),unk.most_common(10)); print('orgs with satellites',len(A))
nz=lambda x:'' if x in('-','') else x
rows=[]
for u,a in A.items():
    o=ORG[u]
    # latest phase for display
    ph=[x for x in org if x['UCode']==u]
    live=[x for x in ph if x['TStop'] in ('-','')] or ph
    d=live[-1]
    ys=YR[u]
    rows.append(dict(u=u,code=d['Code'],nm=nz(d['EName']) or nz(d['Name']) or nz(d['ShortName']),hn=nz(d['Name']),sn=nz(d['ShortEName']) or nz(d['ShortName']),un=nz(d['UName']),st=d['StateCode'],cls=d['Class'],typ=d['Type'],loc=d['Location'],lon=d['Longitude'],lat=d['Latitude'],err=d['Error'],par=d['Parent'],ts=ph[0]['TStart'],te=d['TStop'],
        y0=min(ys) if ys else None,y1=max(ys) if ys else None,cat=CAT[u].most_common(8),fam=NM[u].most_common(5),**a,phases=[[x['Code'],nz(x['EName']) or nz(x['Name']) or nz(x['ShortName']),x['TStart'],x['TStop'],nz(x['Name'])] for x in ph]))
rows.sort(key=lambda r:-r['t'])
EV=C(); EVio=C()
for j,r in OBJ.items():
    if r['Type'][:1] in 'DC':
        rt=root(j)
        if rt and rt!='R': EV[rt]+=1; EVio[rt]+=inorbit(j)
ev=[[OBJ[j]['Name'],OBJ[j]['LDate'][:4],n,EVio[j],OBJ[j]['Owner']] for j,n in EV.most_common(12)]
yr=C(); 
for j in PAY: 
    y=OBJ[j]['LDate'][:4]
    if y.isdigit(): yr[y]+=1
json.dump(dict(tot=dict(tot),rows=rows,ev=ev,yr=dict(yr)),open('gcat_orgs.json','w'),ensure_ascii=False)
for r in rows[:45]: print(r['u'],'|',r['nm'][:38],'|',r['st'],r['cls'],'| own',r.get('on',0),'built',r.get('bn',0),'io',r['io'],'act',r['act'],'dead',r['dead'],'deb_io',r.get('deb_io',0),'mil',r['mil'],'|',r['loc'][:20],r['lon'],r['lat'],r['par'])
print(C(r['cls'] for r in rows)); print('no coords',sum(1 for r in rows if r['lon'] in('','-')))
import statistics; print('n>=1',len(rows),'n>=5',sum(r['t']>=5 for r in rows),'n>=20',sum(r['t']>=20 for r in rows))
