"""Round eighty-nine: no longer needed. build_borders.py now makes both checks itself while it works out the changes, and
reproduces the borders.json this script made, change for change. Kept for the record.

Round eighty-two: recomputes borders.json's list of border changes with the check the first build missed.

build_borders.py decided who lost land by intersecting a state's new outline with its neighbours' outlines OF THE YEAR BEFORE.
It never asked whether the loser's own outline in the year of the change still covered that land. Where it does, the two outlines
simply overlap and nothing passed. This script reads borders.json back, rebuilds every outline from its rings, and for each
change subtracts the loser's outline in the year of the change from the land said to have passed:
  - under 400 km2 left (the same floor the first build used): the loser still holds it, so the change is not a change. It is
    kept in the file with a kind letter 'o' at index 7, so the page can still list it behind the switch under On the map, and
    leaves it out of the marks, the spreading, the even pace and the state summaries.
  - land left: the change stands, and its area and point are recomputed from what actually passed.
It makes a second check the first build missed: one piece of land cannot be lost by two states at once. Where two changes of the
same year to the same gainer claim the same ground (the source outlines overlap each other), the smaller is the double count and
is marked 'o' too.
Names, outlines, dates and the keys of the changes (year|gainer|loser) are untouched, so every hand-written note, hand link and
mark in data/ carries over. Nothing is deleted from the border data.
Run: python3 rebuild_moves.py borders.json
"""
import json,sys,math,collections
import shapely
from shapely.geometry import Polygon,MultiPolygon
from shapely.strtree import STRtree

path=sys.argv[1] if len(sys.argv)>1 else 'borders.json'
B=json.load(open(path));N=B['names'];R=B['recs'];RINGS=B['rings']
if any(len(m)>8 for m in B['moves']): sys.exit('borders.json has been retimed (round 87): run this on borders.before_retime.json, then retime.py again')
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
    if not ps: return shapely.geometry.GeometryCollection()
    return shapely.make_valid(MultiPolygon(ps) if len(ps)>1 else ps[0])
G=[geom(r) for r in R]
def km2(g):
    if g is None or g.is_empty: return 0.0
    return g.area*math.cos(math.radians(max(-85,min(85,g.centroid.y))))*12392.0
byname=collections.defaultdict(list)
for i,r in enumerate(R): byname[r[0]].append(i)
def at(nm,y):
    for i in byname[nm]:
        if R[i][1]<=y<=R[i][2]: return i
    return -1
kept=[];over=[];moved=0
for m in B['moves']:
    f,g,l=m[0],m[1],m[2]
    j=at(l,f)
    if j<0: kept.append(m+['']); continue           # the loser has no outline that year: it really gave the land up
    # the land said to have passed, as the first build worked it out: the gainer's gain that year inside the loser's old outline
    gi=at(g,f);gp=at(g,f-1);jp=at(l,f-1)
    if gi<0 or jp<0: kept.append(m+['']); continue
    gained=G[gi] if gp<0 else G[gi].difference(G[gp])
    try: part=gained.intersection(G[jp])
    except Exception: kept.append(m+['']); continue
    if part.is_empty: kept.append(m+['']); continue
    try: left=part.difference(G[j])
    except Exception: kept.append(m+['']); continue
    ar=km2(left)
    if ar<400:
        over.append(m+['o']);continue
    if ar<km2(part)*0.98:                           # part of it stayed with the loser: keep the change, but only for what passed
        big=max(getattr(left,'geoms',[left]),key=lambda x:x.area)
        c=big.representative_point()
        m=[m[0],m[1],m[2],round(c.x,2),round(c.y,2),int(round(ar)),m[6]];moved+=1
    kept.append(m+[''])
# one piece of land cannot be lost by two states at once
grp=collections.defaultdict(list)
for m in kept: grp[(m[0],m[1])].append(m)
dup=0
for (f,g),ms in grp.items():
    if len(ms)<2: continue
    gi=at(g,f);gp=at(g,f-1)
    if gi<0: continue
    gained=G[gi] if gp<0 else G[gi].difference(G[gp])
    parts={}
    for m in ms:
        jp=at(m[2],f-1)
        if jp<0: continue
        try: p=gained.intersection(G[jp])
        except Exception: continue
        if not p.is_empty: parts[m[2]]=(p,km2(p),m)
    ks=list(parts)
    for a in range(len(ks)):
        for b in range(a+1,len(ks)):
            pa,aa,ma=parts[ks[a]];pb,ab,mb=parts[ks[b]]
            if ma[7] or mb[7]: continue
            try: inter=km2(pa.intersection(pb))
            except Exception: continue
            if inter>400 and inter>0.6*min(aa,ab):
                (ma if aa<ab else mb)[7]='o';dup+=1
print('double counts marked o',dup)
B['moves']=sorted(kept+over,key=lambda m:(m[0],N[m[1]],N[m[2]]))
json.dump(B,open(path,'w'),ensure_ascii=False,separators=(',',':'))
print('changes',len(kept),'of which rewritten to the land that really passed',moved,'| overlaps now marked o',len(over))
