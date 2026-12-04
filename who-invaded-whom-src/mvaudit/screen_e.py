"""Round eighty-one: screen the unclassified border changes for the marks of a false record, so the hand reading starts with the
likely ones. Writes mvaudit/F.txt (the flagged ones, with the reason and the note) and prints the counts.
Signals, all read off borders.json itself:
  far   the change lies far from any outline the gainer has within 50 years (distance in km to its nearest record centre)
  tiny  the area is under 400 km2 (the border data's outlines are too coarse for a change that small to be real)
  solo  the gainer has three or fewer records in the whole border data (a label that appears once and goes)
  late  the change's year is outside the gainer's own span of records
  flood the same gainer and loser pair has eight or more changes, which is how a redrawn outline looks
"""
import json,re,glob,math
K=json.loads(re.search(r'WI\.mvkind = (\{.*\});',open('data/mvkind.js').read(),re.S).group(1))
B=json.load(open('borders.json'));N=B['names'];R=B['recs']
W={}
for f in glob.glob('data/moves*.js'):
    for m in re.finditer(r'^"(-?\d+\|[^"]*)"\s*:\s*"((?:[^"\\]|\\.)*)"',open(f).read(),re.M):W[m.group(1)]=m.group(2)
by={}
for r in R: by.setdefault(r[0],[]).append(r)
span={s:(min(r[1] for r in v),max(r[2] for r in v),len(v)) for s,v in by.items()}
def km(lo1,la1,lo2,la2):
    p=math.radians;x=(p(lo2)-p(lo1))*math.cos(p((la1+la2)/2));y=p(la2)-p(la1);return 6371*math.hypot(x,y)
pair={}
for m in B['moves']: pair[(m[1],m[2])]=pair.get((m[1],m[2]),0)+1
out=[]
for m in sorted(B['moves'],key=lambda m:m[0]):
    k=f"{m[0]}|{N[m[1]]}|{N[m[2]]}"
    if k in K: continue
    g=by.get(m[1],[]);why=[]
    near=[r for r in g if r[1]-50<=m[0]<=r[2]+50]
    d=min((km(m[3],m[4],r[3],r[4]) for r in near),default=None)
    if d is not None and d>1800: why.append(f"far {int(d)}km")
    if m[5]<400: why.append("tiny")
    if span.get(m[1],(0,0,99))[2]<=3: why.append("solo")
    s=span.get(m[1])
    if s and not (s[0]-1<=m[0]<=s[1]+1): why.append("late")
    if pair.get((m[1],m[2]),0)>=8: why.append(f"flood {pair[(m[1],m[2])]}")
    if why: out.append((k,m[5],",".join(why),W.get(k,"")))
open('mvaudit/F.txt','w').write(''.join(f"{i} {k} {a} [{w}] :: {t}\n" for i,(k,a,w,t) in enumerate(out)))
from collections import Counter
c=Counter(w for _,_,ws,_ in out for w in ws.split(','))
print(len(out),'flagged of',sum(1 for m in B['moves'] if f"{m[0]}|{N[m[1]]}|{N[m[2]]}" not in K))
print(Counter(w.split(' ')[0] for w in c.elements()))
