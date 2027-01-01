from common import *
import zipfile,io,glob
A,B,P=index(lambda r:r['cc']=='GB' or (r['cc']=='IE' and 0))
M=collections.defaultdict(lambda:collections.defaultdict(list)); num=collections.defaultdict(set)
def hits(names):
    for n in names:
        if not n or pre(n) not in P: continue
        h=[(i,1) for i in A.get(k1(n),())] or [(i,2) for i in B.get(k2(n),())]
        if h: return h,n
    return [],''
z=zipfile.ZipFile('ch.zip')
with z.open(z.namelist()[0]) as f:
    rd=csv.reader(io.TextIOWrapper(f,encoding='utf-8',errors='ignore')); H=[x.strip() for x in next(rd)]
    c=H.index('Accounts.AccountCategory'); pc=H.index('RegAddress.PostCode'); cat=H.index('CompanyCategory'); pv=[i for i,x in enumerate(H) if x.startswith('PreviousName') and x.endswith('CompanyName')]; st=H.index('CompanyStatus')
    for x in rd:
        if len(x)<50: continue
        h,n=hits([x[0]]+[x[i] for i in pv if i<len(x) and x[i]])
        for i,l in h:
            lv=l if n==x[0] else l+2
            M['CH'][i].append((lv,x[1],x[0],x[c],x[cat],x[st],x[pc]))
CN={}
for y in (2023,2024,2025):
    for x in csv.DictReader(open(f'gpg_{y}.csv',encoding='utf-8-sig')):
        if x['EmployerSize'] in('Not Provided',): continue
        h,n=hits([x['EmployerName'],x.get('CurrentName')])
        for i,l in h: M['GPG'][i].append((l,y,x['EmployerName'],x['EmployerSize'],x['CompanyNumber']))
for y in range(2022,2027):
    for x in csv.DictReader(open(f'uk/ms_{y}.csv',encoding='utf-8-sig',errors='ignore')):
        h,n=hits([x['OrganisationName']])
        for i,l in h: M['MSR'][i].append((l,y,x['OrganisationName'],x['Turnover'],x['GroupSubmission']))
json.dump({s:{i:v[:30] for i,v in m.items()} for s,m in M.items()},open('uk_m.json','w'))
need={i for i,r in enumerate(R) if r['cc']=='GB' and not r.get('z')}; tot=set()
for s,m in M.items(): print(s,len(m),len(need&set(m)),len(need&set(m)-tot)); tot|=set(m)
print(len(need),len(need&tot)); print(collections.Counter(v[0][3] for v in M['CH'].values()).most_common())
import random; random.seed(1); print([R[i]['n'] for i in random.sample(sorted(need-tot),80)])
w={i for i,r in enumerate(R) if r['cc']=='GB' and r.get('z') and r['z'][3]!='FL'}
print([(R[i]['n'],R[i]['z'][:3],M['CH'][i][0][2:5]) for i in list(w&set(M['CH']))[:25]])
