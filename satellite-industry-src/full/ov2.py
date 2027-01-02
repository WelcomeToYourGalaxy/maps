import json,re,collections as C,math
from ov1 import nz,dom,SOC,D
from res2 import ISO
from difflib import SequenceMatcher as SM
P=[x for i in range(16) for x in json.load(open(f'ov/{i}.json'))]
bn=C.defaultdict(list); bd=C.defaultdict(list)
for p in P: bn[p[11]].append(p); bd[p[12]].append(p)
def dist(a,b): 
    return 111.2*math.hypot(a[1]-b[1],(a[0]-b[0])*math.cos(math.radians((a[1]+b[1])/2)))
def sim(a,b):
    a,b=nz(a),nz(b)
    if not a or not b: return 0
    if a==b: return 1
    A,B=set(a.split()),set(b.split()); j=len(A&B)/min(len(A),len(B)) if A&B and max(map(len,A&B))>=4 else 0
    return max(SM(None,a,b).ratio(),.9*j)
BADC=re.compile(r'(?i)restaurant|bar\b|cafe|salon|hotel|church|beauty|clothing|grocery|pharmacy|dentist|hair|gym|spa\b|food|atm|parking|pizza|bakery|fashion|gas_station|apartment|pub\b|nail|massage|bus_|veterin|florist|jewel|pet_|tattoo')
ok={}; log=[]
def best(r,c): return max(c,key=lambda p:(round(max(sim(n,p[0]) for n in [r['n']]+r.get('a',[])),1),bool(p[2] and re.search(r'\d',p[2])),p[9]))
def clusters(c):
    L=[]
    for p in c:
        for l in L:
            if dist(p[7:9],l[0][7:9])<15: l.append(p); break
        else: L.append([p])
    return sorted(L,key=len,reverse=True)
for r in D['R']:
    if r.get('pc') not in (None,'t'): continue
    cc=ISO.get(r.get('cn')); ring=r.get('pc')=='t'; ns={nz(n) for n in [r['n']]+r.get('a',[])}|{nz(re.sub(r'\(.*?\)','',n)) for n in [r['n']]+r.get('a',[])}
    d=dom(r['u']) if r.get('u') else ''; c1=bd.get(d,[]) if d and d not in SOC else []; c2=[p for n in ns if len(n)>=4 for p in bn.get(n,[]) if not BADC.search(p[10] or '')]
    c1=[p for p in c1 if not cc or p[6]==cc]; c2=[p for p in c2 if not cc or p[6]==cc]
    if ring:
        n1=[p for p in c1 if dist((r['x'],r['y']),p[7:9])<25]; n2=[p for p in c2 if dist((r['x'],r['y']),p[7:9])<25]
        if n1: 
            p=best(r,n1); s=max(sim(n,p[0]) for n in [r['n']]+r.get('a',[]))
            if s>=.6 or len(bd[d])<=3: ok[r['k']]=('site',p); continue
        if n2: ok[r['k']]=('name',best(r,n2))
    else:
        if c1:
            L=clusters(c1)
            g=[l for l in L if any(sim(r['n'],p[0])>=.6 for p in l)] or (L if len(L)==1 else [])
            if len(g)==1 or (g and len(g[0])>=2*len(g[1])): ok[r['k']]=('site',best(r,g[0])); continue
            log.append((r['n'],r['cn'],'multi',[(p[0],p[3],p[6]) for l in L[:4] for p in l[:1]]))
        if c2 and cc:
            L=clusters(c2)
            if len(L)==1 : ok[r['k']]=('nameonly',best(r,c2))
            else: log.append((r['n'],r['cn'],'name multi',[(p[0],p[3],p[6]) for l in L[:4] for p in l[:1]]))
if __name__=='__main__':
    R=D['R']; print(C.Counter((v[0],R[k].get('pc')) for k,v in ok.items()))
    for t in ('site','name','nameonly'):
        print('=====',t)
        for k,v in ok.items():
            r=R[k]; p=v[1]
            if v[0]==t and (t=='nameonly' or k%6==0): print(r['n'][:40],'|',r.get('loc') or r.get('cn'),'|',p[0][:40],'|',(p[2] or '')[:40],p[3],p[6],p[10],p[12][:28] if p[12] else '')
    print('LOG',len(log)); [print(x) for x in log[:60]]
