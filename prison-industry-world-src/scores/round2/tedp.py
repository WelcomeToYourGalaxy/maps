from common import *
L=[json.loads(x) for x in open('tedco.jsonl')]
bad=[x for x in L if x[2] is None]; print(len(L),'bad',len(bad),bad[:2])
need={i for i,r in enumerate(R) if 'EU' in r['s'] and not r.get('z')}
out={};C=collections.Counter();ids={};flat=collections.Counter()
for i,n,tot,ns in L:
    if tot is None: continue
    ks={k1(x) for x in alts(R[i])}; f=[];idc=collections.Counter();m=0;val=0;buy=set();ys=set()
    for x in ns:
        w=x.get('winner-name') or []; s=x.get('winner-size') or []
        mine=[y for y in w if k1(y) in ks]
        if not mine: continue
        m+=1; ys.add((x.get('publication-date') or '')[:4]); buy|=set((x.get('buyer-name') or [])[:1])
        if len({k1(y) for y in w})==1:
            if s and len(set(s))==1: f.append(s[0])
            for d in x.get('winner-identifier') or []: idc[d]+=1
            tv=x.get('total-value')
            if tv and x.get('total-value-cur'): val+=0
    out[i]=dict(m=m,tot=tot,f=collections.Counter(f),ids=idc.most_common(2),buy=len(buy),ys=sorted(ys))
json.dump(out,open('tedp.json','w'),ensure_ascii=False)
g={i for i in need if i in out and out[i]['f']}; print('need',len(need),'labels',len(g),'with id',sum(1 for i in need if i in out and out[i]['ids']))
print(collections.Counter(R[i]['cc'] for i in need-g).most_common(20)); print(collections.Counter(R[i]['cc'] for i in need-g if i in out and out[i]['ids']).most_common(20))
import random; random.seed(1)
print([(R[i]['n'],R[i]['cc'],out.get(i,{}).get('ids')) for i in random.sample(sorted(need-g),60)])
