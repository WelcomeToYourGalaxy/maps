import json,re,collections as C
from ov1 import nz,dom,SOC,D
import ov2,ov3
from ov2 import dist,sim,BADC
from difflib import SequenceMatcher as SM
R=D['R']; cand=C.defaultdict(list)
for i in range(16):
    for p in json.load(open(f'ov3/{i}.json')): cand[p[0]].append(p[1:])
CJK=re.compile(r'[\u3040-\u30ff\u4e00-\u9fff\uac00-\ud7af]')
cl=lambda s: re.sub(r'(股份|责任)?有限(责任)?公司|株式会社|주식회사|集团|公司|\W','',re.sub(r'[\u0300-\u036f]','',s.lower()))
def score(r,p,u):
    s=max(sim3(n,p[2]) for n in [r['n']]+r.get('a',[]))
    if u:
        a,b=cl(u),cl(p[2] or '')
        # names often carry both scripts: compare with the part in the same script
        if CJK.search(a): b=''.join(CJK.findall(b)) or b
        v=SM(None,a,b).ratio()
        if a and len(a)>=4 and a in b and len(a)/max(1,len(b))>.6: v=max(v,.92)
        s=max(s,v)
    return s
def sim3(a,b):
    a,b=nz(a),nz(b or '')
    if not a or not b: return 0
    A,B=a.split(),b.split(); return max(SM(None,a,b).ratio(),SM(None,' '.join(sorted(A)),' '.join(sorted(B))).ratio())
ok={}; mid=[]
for k,L in cand.items():
    r=R[k]; u=ov3.native(r); L=[p for p in L if p[2] and not BADC.search(p[12] or '') and dist((r['x'],r['y']),p[9:11])<20]
    if not L: continue
    L=[(score(r,p,u),p) for p in L]; L.sort(key=lambda x:(-round(x[0],2),-(1 if x[1][4] else 0),-(x[1][11] or 0)))
    s,p=L[0]
    (ok if s>=.86 else {}).setdefault(k,(s,p,u))
    if .68<=s<.86: mid.append((k,s,p,u))
if __name__=='__main__':
    import sys
    print(len(cand),len(ok),len(mid))
    f=lambda k,s,p,u:print(k,'|',R[k]['n'][:44],'|',(u or '')[:26],'|',p[2][:46],'|',p[5],'|',p[12],'|%.2f'%s)
    if 'ok' in sys.argv: [f(k,*v) for k,v in list(ok.items())]
    if 'mid' in sys.argv: [f(*m) for m in sorted(mid,key=lambda x:-x[1])]
