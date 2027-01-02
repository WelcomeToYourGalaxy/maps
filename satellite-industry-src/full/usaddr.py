import json,urllib.request,time,collections
from concurrent.futures import ThreadPoolExecutor
U=json.load(open('usa_raw.json')); ids={}
for k in U:
    for x in U[k]:
        if x['recipient_id'] and x['name']: ids.setdefault(x['recipient_id'],dict(name=x['name'],amt=collections.Counter()))['amt'][k]+=x['amount']
def g(i):
    for t in range(4):
        try: return i,json.load(urllib.request.urlopen(urllib.request.Request('https://api.usaspending.gov/api/v2/recipient/%s/'%i,headers={'User-Agent':'Mozilla/5.0'}),timeout=60))
        except Exception as e: time.sleep(3*(t+1))
    return i,None
out={}
with ThreadPoolExecutor(4) as ex:
    for i,d in ex.map(g,ids):
        if d: out[i]=dict(name=ids[i]['name'],amt=dict(ids[i]['amt']),loc=d.get('location'),parent=d.get('parent_name'),uei=d.get('uei'),types=d.get('business_types'),alt=(d.get('alternate_names') or [])[:12])
json.dump(out,open('usa_addr.json','w')); print(len(ids),len(out))
