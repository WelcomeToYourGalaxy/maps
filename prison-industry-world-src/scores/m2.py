from lob import *
import statistics
W=json.load(open('wd_staff.json')); D=collections.defaultdict(dict); site=collections.defaultdict(dict)
dom=lambda u: re.sub(r'^www\d?\.','',re.sub(r'^https?://','',(u or '').lower()).split('/')[0].split('?')[0])
for c,q,l,w,e in W:
    k=ck(l)
    if len(k)>=3: D[(c,k)][q]=e
    # only home pages count, so a school or branch hosted on someone's site is not taken for the company
    if w and len(re.sub(r'^https?://','',w).rstrip('/').split('/'))==1: site[dom(w)][q]=e
m=0;ms=0;amb=0;res={}
for i,r in enumerate(R):
    w=r.get('w') or {}
    if w.get('em') and w.get('rv'): continue
    c=dict(D.get((r['cc'],base(r['n'])),{})); how='name'
    if not c and w.get('w'): c=dict(site.get(dom(w['w']),{})); how='site'
    if not c: continue
    if len(c)>1: amb+=1; continue
    q,e=next(iter(c.items())); res[i]=(q,e,how)
print(len(res),collections.Counter(v[2] for v in res.values()),'amb',amb,collections.Counter(R[i]['s'][0] for i in res))
import random; random.seed(3); _v=__name__=="__main__"
for i in (random.sample(list(res),60) if _v else []): print(R[i]['n'],'|',R[i]['cc'],R[i]['s'],res[i],(R[i].get('w') or {}).get('em'))
json.dump(res,open('wdm.json','w'))
