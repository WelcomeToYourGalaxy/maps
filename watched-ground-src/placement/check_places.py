import json,sys,collections,re
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from geo_lib import *
import numpy as np
from scipy.spatial import cKDTree
D=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'out','records.json')));di=D['dict'];R=D['records']
P=[];A=[]
for line in (l for f in ('US','PR','VI','GU','AS','MP') for l in open(G+f+'.txt',encoding='utf8')):
    p=line.split('\t')
    if p[6]=='P': P.append((float(p[4]),float(p[5])));A.append(p[10] if p[8]=='US' else p[8])
def xyz(la,lo):
    la=np.radians(la);lo=np.radians(lo);return np.c_[np.cos(la)*np.cos(lo),np.cos(la)*np.sin(lo),np.sin(la)]
T=cKDTree(xyz([p[0] for p in P],[p[1] for p in P]))
W=[]
C=[]
for line in open(G+'cities500.txt',encoding='utf8'):
    p=line.split('\t');C.append((float(p[4]),float(p[5])))
TC=cKDTree(xyz([c[0] for c in C],[c[1] for c in C]))
def clean(s): return re.sub(r'<!\[CDATA\[|\]\]>','',s or '').strip()
bad=[];far=collections.Counter();farl=[]
ok=[(i,r) for i,r in enumerate(R) if isinstance(r[4],(int,float)) and isinstance(r[5],(int,float)) and not(r[4]==0 and r[5]==0)]
d,ix=T.query(xyz([r[4] for i,r in ok],[r[5] for i,r in ok]),k=3)
dc,_=TC.query(xyz([r[4] for i,r in ok],[r[5] for i,r in ok]))
from place_records_helpers import parse_state
for (i,r),dd,ii,c in zip(ok,d,ix,dc):
    if di[r[6]]=='point': continue
    k=c*6371
    if di[r[3]]=='United States': k=dd[0]*6371
    if k>5: far[(di[r[6]],di[r[16]][:30])]+=1; farl.append((round(k),di[r[6]],clean(r[1])[:60],clean(r[2])[:50],di[r[3]]))
    if di[r[3]]=='United States':
        st=parse_state(r[2],None)
        if st and st not in [A[j] for j in ii] and dd[0]*6371<40:
            bad.append((clean(r[1])[:60],clean(r[2])[:50],st,A[ii[0]],di[r[6]]))
print('state mismatches',len(bad))
for b in bad[:60]: print(b)
print('far from any place >8km:',sum(far.values()))
for k,v in far.most_common(): print(v,k)
for x in sorted(farl,reverse=True)[:80]: print(x)
