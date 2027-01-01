from common import *
A,B,P=index(lambda r:r['cc']=='CA'); H={}
for x in csv.DictReader(open('cra_id.csv',encoding='utf-8-sig',errors='ignore')):
    for n in (x['Legal Name'],x['Account Name']):
        for i in A.get(k1(n),()): H.setdefault(x['BN'],set()).add(i)
M={}
for x in csv.DictReader(open('cra_fin.csv',encoding='utf-8-sig',errors='ignore')):
    if x['BN'] in H and x['4700']: 
        for i in H[x['BN']]: M.setdefault(i,{})['rev']=float(x['4700'])
for x in csv.DictReader(open('cra_c.csv',encoding='utf-8-sig',errors='ignore')):
    if x['BN'] in H:
        for i in H[x['BN']]: M.setdefault(i,{})['ft']=int(float(x['300'] or 0))
json.dump(M,open('cra_m.json','w')); c=json.load(open('ca_m.json')); ind=json.load(open('indiv.json'))
have={int(i) for v in c.values() for i in v}|{int(i) for i in ind}; need={i for i,r in enumerate(R) if r['cc']=='CA' and not r.get('z')}
print(len(M),len(set(M)&need-have),'left',len(need-have-set(M)),[(R[i]['n'],M[i]) for i in list(M)[:12]])
