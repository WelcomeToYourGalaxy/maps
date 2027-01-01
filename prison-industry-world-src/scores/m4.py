from lob import *
import pycountry
FIX={'UNITED KINGDOM':'GB','UNITED STATES':'US','CZECH REPUBLIC':'CZ','CZECHIA':'CZ','KOREA, REPUBLIC OF':'KR','SOUTH KOREA':'KR','TURKEY':'TR','RUSSIA':'RU','TAIWAN':'TW'}
def c2(n):
    n=n.upper()
    if n in FIX: return FIX[n]
    try: return pycountry.countries.lookup(n).alpha_2
    except LookupError: return ''
E=collections.defaultdict(list)
for x in json.load(open('eutr.json')):
    for nm in {x[0]}: E[ck(nm)].append((c2(x[3]),c2(x[4]),x))
out={};amb=[]
for i,r in enumerate(R):
    b=base(r['n']); 
    if len(b)<3: continue
    c=[x for h,e,x in E.get(b,[]) if h==r['cc'] or (r.get('w') and (r['w'].get('rv') or 0)>5000)]
    if len(c)==1: out[i]=c[0]
    elif c: amb.append(r['n'])
json.dump(out,open('eum.json','w'),ensure_ascii=False)
print(len(out),amb); print([(R[i]['n'],R[i]['cc'],x[0],x[2][:12],x[6],x[7]) for i,x in out.items()])
miss=[r['n'] for i,r in enumerate(R) if i not in out and r.get('w') and (r['w'].get('rv') or 0)>20000 ]; print(miss)
