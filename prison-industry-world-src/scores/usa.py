import json,re,urllib.request,time
from concurrent.futures import ThreadPoolExecutor
R=[r for r in json.load(open('/home/claude/glob/combined.json'))['R'] if r.get('w')]
def f(r):
    nm=re.sub(r"\(.*?\)|, The\b","",r['n']).strip()
    body=json.dumps({"keyword":nm[:90],"award_type":"all","limit":50,"order":"desc","sort":"amount"}).encode()
    for k in range(5):
        try:
            d=json.load(urllib.request.urlopen(urllib.request.Request("https://api.usaspending.gov/api/v2/recipient/",body,{"content-type":"application/json"}),timeout=60))
            return r['w']['i'],nm,[[x['name'],x['recipient_level'],x['amount'],x['id']] for x in d['results'] if x['amount']]
        except Exception as e: err=str(e); time.sleep(4*(k+1))
    return r['w']['i'],nm,'ERR '+err
with ThreadPoolExecutor(6) as ex: o=list(ex.map(f,R))
json.dump(o,open('usa.json','w')); print(len(o),sum(isinstance(x[2],str) for x in o),sum(bool(x[2]) for x in o))
