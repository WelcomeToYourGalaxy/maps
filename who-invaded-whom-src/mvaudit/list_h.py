"""Round eighty-one: writes mvaudit/H.txt, the unclassified changes that fail one of two mechanical tests on borders.json.
  grew   the loser's own outline in the year of the change is no smaller than the year before: the gainer is shown taking land
         while the loser loses none, which is what a redrawn outline looks like, not a conquest.
  swap   the gainer has no earlier outline, the loser has none afterwards, and the land is more than 60 per cent of the loser
         (build_borders.py's own flags 1, 2 and 4 together): the shape of a state renamed, not conquered.
Both lists are for reading by hand; decisions go in mvaudit/decisions.py as H_S, H_X, H_O, H_L by line number in H.txt."""
import json,re,glob,math
from shapely.geometry import Polygon,MultiPolygon
import shapely
B=json.load(open('borders.json'));N=B['names'];R=B['recs'];RINGS=B['rings']
K=json.loads(re.search(r'WI\.mvkind = (\{.*\});',open('data/mvkind.js').read(),re.S).group(1))
W={}
for f in glob.glob('data/moves*.js'):
    for m in re.finditer(r'^"(-?\d+\|[^"]*)"\s*:\s*"((?:[^"\\]|\\.)*)"',open(f).read(),re.M):W[m.group(1)]=m.group(2)
def dec(s):
    out=[];x=y=0;i=0
    while i<len(s):
        for which in (0,1):
            sh=0;res=0
            while True:
                b=ord(s[i])-63;i+=1;res|=(b&0x1f)<<sh;sh+=5
                if b<0x20: break
            d=~(res>>1) if res&1 else (res>>1)
            if which==0: x+=d
            else: y+=d
        out.append((x/100,y/100))
    return out
RP=[dec(r) for r in RINGS]
def geom(rec):
    ps=[]
    for poly in rec[6]:
        sh=RP[poly[0]]
        if len(sh)<4: continue
        try: ps.append(Polygon(sh,[RP[h] for h in poly[1:] if len(RP[h])>=4]))
        except Exception: pass
    if not ps: return None
    return shapely.make_valid(MultiPolygon(ps) if len(ps)>1 else ps[0])
G=[geom(r) for r in R]
def km2(g): return 0.0 if g is None or g.is_empty else g.area*math.cos(math.radians(max(-85,min(85,g.centroid.y))))*12392.0
A=[km2(g) for g in G]
by={}
for i,r in enumerate(R): by.setdefault(r[0],[]).append(i)
def at(s,y):
    for i in by.get(s,[]):
        if R[i][1]<=y<=R[i][2]: return i
    return -1
rows=[]
for m in sorted(B['moves'],key=lambda m:m[0]):
    k=f"{m[0]}|{N[m[1]]}|{N[m[2]]}"
    if k in K: continue
    why=[]
    j,jp=at(m[2],m[0]),at(m[2],m[0]-1)
    if j>=0 and jp>=0 and A[j]>=A[jp]-1: why.append("grew")
    if (m[6]&1) and (m[6]&2) and (m[6]&4): why.append("swap")
    if why: rows.append((k,m[5],",".join(why),W.get(k,'')))
open('mvaudit/H.txt','w').write(''.join(f"{i} {k} {a} [{w}] :: {t}\n" for i,(k,a,w,t) in enumerate(rows)))
from collections import Counter
print(len(rows),Counter(w for _,_,ws,_ in rows for w in ws.split(',')))
