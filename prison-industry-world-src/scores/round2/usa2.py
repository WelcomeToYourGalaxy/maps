from common import *
import urllib.request,time
from concurrent.futures import ThreadPoolExecutor
I=[i for i,r in enumerate(R) if r.get('w')]
def post(n,s,e):
    b=json.dumps({"filters":{"recipient_search_text":[n],"time_period":[{"start_date":s,"end_date":e}]},"limit":50,"page":1}).encode()
    for k in range(5):
        try: return json.load(urllib.request.urlopen(urllib.request.Request("https://api.usaspending.gov/api/v2/search/spending_by_category/recipient/",b,{"content-type":"application/json"}),timeout=90))['results']
        except Exception as ex: err=str(ex); time.sleep(4*(k+1))
    return 'ERR '+err
def f(i):
    r=R[i]; n=re.sub(r"\(.*?\)|, The\b","",r['n']).strip()[:90]; ks={k1(x) for x in alts(r)}
    o=[]
    for s,e in (("2007-10-01","2026-12-31"),("2023-10-01","2026-09-30")):
        x=post(n,s,e)
        if isinstance(x,str): return i,x
        h=[(y['name'],y['amount'],y.get('recipient_id')) for y in x if y.get('name') and k1(y['name']) in ks and y['amount']>0]
        o.append(h)
        if not h: break
    return i,o
t=time.time()
with ThreadPoolExecutor(6) as ex, open('usa2.jsonl','w') as fo:
    for c,o in enumerate(ex.map(f,I)):
        fo.write(json.dumps(o)+'\n')
        if c%300==0: print(c,int(time.time()-t),flush=True); fo.flush()
print('DONE')
