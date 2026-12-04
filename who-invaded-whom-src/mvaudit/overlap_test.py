"""Round eighty-one: the check build_borders.py never made. It decides who lost land by intersecting a state's new outline with
its neighbours' outlines OF THE YEAR BEFORE, and never looks at the loser's own outline in the year of the change. So this script
reads borders.json back, rebuilds every outline from its rings, and for each change asks two questions of the loser:
  stays   does the loser's own outline in the year of the change still cover the spot that is said to have passed?
  grew    is the loser's whole area in that year no smaller than the year before?
A change where the loser still covers the spot is land that never passed: the two outlines simply overlap there.
Writes mvaudit/G.txt (year|gainer|loser, area, flags, note) for the unclassified changes that fail, and prints counts for all."""
import json,re,glob,math,sys
from shapely.geometry import Polygon,MultiPolygon,Point
from shapely.ops import unary_union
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
        try: p=Polygon(sh,[RP[h] for h in poly[1:] if len(RP[h])>=4])
        except Exception: continue
        ps.append(p)
    if not ps: return None
    g=MultiPolygon([p for p in ps if p.is_valid or True]) if len(ps)>1 else ps[0]
    return shapely.make_valid(g)
G=[geom(r) for r in R]
def km2(g):
    if g is None or g.is_empty: return 0.0
    return g.area*math.cos(math.radians(max(-85,min(85,g.centroid.y))))*12392.0
A=[km2(g) for g in G]
by={}
for i,r in enumerate(R): by.setdefault(r[0],[]).append(i)
def at(s,y):
    for i in by.get(s,[]):
        if R[i][1]<=y<=R[i][2]: return i
    return -1
rows=[];cnt={'stays':0,'grew':0,'both':0,'tested':0}
for m in sorted(B['moves'],key=lambda m:m[0]):
    k=f"{m[0]}|{N[m[1]]}|{N[m[2]]}"
    j=at(m[2],m[0]);jp=at(m[2],m[0]-1)
    if j<0: continue
    cnt['tested']+=1
    pt=Point(m[3],m[4])
    stays=G[j] is not None and G[j].buffer(0).contains(pt)
    grew=jp>=0 and A[j]>=A[jp]-1
    if stays: cnt['stays']+=1
    if grew: cnt['grew']+=1
    if stays and grew: cnt['both']+=1
    if stays and k not in K:
        rows.append((k,m[5],'stays'+(',grew' if grew else ''),W.get(k,'')))
open('mvaudit/G.txt','w').write(''.join(f"{i} {k} {a} [{w}] :: {t}\n" for i,(k,a,w,t) in enumerate(rows)))
print(cnt,'unclassified failing the stays test:',len(rows))
