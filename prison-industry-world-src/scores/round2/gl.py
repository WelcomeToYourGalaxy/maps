from common import *
import zipfile,io
A,B,P=index(lambda r:True)
L=collections.defaultdict(list); z=zipfile.ZipFile('lei2.zip')
with z.open(z.namelist()[0]) as f:
    rd=csv.reader(io.TextIOWrapper(f,encoding='utf-8')); H=next(rd); a,b,c,s=[H.index(x) for x in('LEI','Entity.LegalName','Entity.LegalAddress.Country','Entity.EntityStatus')]; h2=H.index('Entity.HeadquartersAddress.Country')
    for x in rd:
        if pre(x[b]) not in P: continue
        for i in A.get(k1(x[b]),()):
            if R[i]['cc'] in(x[c],x[h2]) and x[s]=='ACTIVE': L[i].append((x[a],x[b]))
par={}; z=zipfile.ZipFile('rr.zip')
with z.open(z.namelist()[0]) as f:
    rd=csv.reader(io.TextIOWrapper(f,encoding='utf-8')); H=next(rd); s,e,t,st=[H.index(x) for x in('Relationship.StartNode.NodeID','Relationship.EndNode.NodeID','Relationship.RelationshipType','Relationship.RelationshipStatus')]
    for x in rd:
        if x[st]=='ACTIVE' and x[t] in('IS_ULTIMATELY_CONSOLIDATED_BY','IS_DIRECTLY_CONSOLIDATED_BY'):
            if x[t][3]=='U' or x[s] not in par: par[x[s]]=x[e]
def top(l):
    for _ in range(8):
        if l in par and par[l]!=l: l=par[l]
        else: break
    return l
G=collections.Counter(top(l) for l in set(par)|set(par.values()))
out={}
for i,v in L.items():
    if len({top(l) for l,_ in v})>1: continue
    t=top(v[0][0]); out[i]=(G.get(t,1)-1,v[0][0],t)
tops={t for _,_,t in out.values()}; nm={}
z=zipfile.ZipFile('lei2.zip')
with z.open(z.namelist()[0]) as f:
    rd=csv.reader(io.TextIOWrapper(f,encoding='utf-8')); next(rd)
    for x in rd:
        if x[0] in tops: nm[x[0]]=x[b]
json.dump({i:v+(nm.get(v[2],''),) for i,v in out.items()},open('gl.json','w'),ensure_ascii=False)
print(len(out),sum(v[0]>0 for v in out.values()),collections.Counter(1+sum(v[0]>=c for c in(1,3,6,11)) for v in out.values()))
import random; random.seed(1); print([(R[i]['n'],R[i]['cc'],v[0],nm.get(v[2])) for i,v in random.sample([x for x in out.items() if x[1][0]>0],30)])
