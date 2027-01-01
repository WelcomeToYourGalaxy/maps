# company-size flags that buyers wrote in EU and UK award notices
from lob import *
idx=collections.defaultdict(list)
for i,r in enumerate(R): idx[key(r['n'])].append(i)
    
for i,r in enumerate(R):
    if r.get('n2'): idx[key(r['n2'])].append(i)
pns={i:{c[5] for c in r.get('C',[])} for i,r in enumerate(R)}
F=collections.defaultdict(list)
def put(nm,pn,f,src):
    c=[i for i in idx.get(key(nm),[]) if src in R[i]['s']]
    c=list(dict.fromkeys(c))
    if len(c)>1: c=[i for i in c if pn in pns[i]]
    if len(c)==1: F[c[0]].append(f)
for pn,n in json.load(open('sz.json')).items():
    s=n.get('winner-size') or []; w=n.get('winner-name') or {}
    nms=next(iter(w.values())) if isinstance(w,dict) and w else []
    if not s or not nms: continue
    if len(s)==len(nms): prs=zip(nms,s)
    elif len(set(s))==1: prs=[(x,s[0]) for x in nms]
    else: continue
    for a,b in set(prs): put(a,pn,b,'EU')
for nm,v in json.load(open('sme_old.json')).items():
    a=nm.split('---')
    for pn,f in v:
        b=f.split('---')
        if len(a)==len(b): prs=zip(a,b)
        elif len(set(b))==1: prs=[(x,b[0]) for x in a]
        else: continue
        for x,y in set(prs): put(x,pn,{'Y':'sme','N':'large'}.get(y,''),'EU')
for nid,aw in json.load(open('/home/claude/glob/uk_awards.json')).items():
    for a in aw:
        if a.get('awardedToSME') and a.get('supplierName'): put(a['supplierName'],nid,'sme','UK')
out={}; conf=0
for i,f in F.items():
    f=[x for x in f if x]
    if not f: continue
    big=f.count('large'); small=len(f)-big
    if big and small and max(big,small)<2*min(big,small): conf+=1; continue   # records disagree
    if big>small: out[i]=('large',len(f))
    else:
        ex=collections.Counter(x for x in f if x in('micro','small','medium')).most_common()
        out[i]=(ex[0][0] if ex else 'sme',len(f))
json.dump(out,open('flag.json','w')); print(len(out),collections.Counter(v[0] for v in out.values()),'conflict',conf)
wd=json.load(open('wdm.json'))
print([(R[int(i)]['n'],v[1],out[int(i)]) for i,v in wd.items() if int(i) in out][:60])
