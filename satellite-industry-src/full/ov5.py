import json,re,acc,ov2,ov4
from ov1 import D,dom,SOC
R=D['R']; out={}
src=lambda p: 'https://overturemaps.org/' 
def add(k,p7,ad,loc,pc,w): out[R[k]['n']+'|'+str(k)]=dict(k=k,x=p7[0],y=p7[1],ad=', '.join(x for x in (ad,pc,loc) if x),w=w or '')
for k,(how,p) in ov2.ok.items():
    r=R[k]
    if r['n'] in acc.NAMEX or any(r['n'].startswith(x) for x in ('Regents of','ATSB')): continue
    if how=='site':
        s=max(ov2.sim(n,p[0]) for n in [r['n']]+r.get('a',[]))
        if r.get('pc')=='t' and s<.6: continue
    add(k,p[7:9],p[2],p[3],p[4],p[1])
for k,(s,p,u) in ov4.ok.items():
    if k not in acc.OKX: add(k,p[9:11],p[4],p[5],p[6],p[3])
for k,s,p,u in ov4.mid:
    if k in acc.MIDOK: add(k,p[9:11],p[4],p[5],p[6],p[3])
# branches, shops and namesakes found on reading the list through
SHOP={251,2564,1897,643,1958,2006,2021,2221,3065,1239,1721,2204,922,2132,2244,2350,930,736,1846}
out={a:v for a,v in out.items() if v['k'] not in SHOP}
json.dump(out,open('ovpos.json','w'),ensure_ascii=False,indent=0); print(len(out),sum(R[v['k']].get('pc')=='t' for v in out.values()))
