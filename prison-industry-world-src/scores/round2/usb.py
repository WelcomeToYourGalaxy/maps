# federal "small business" marks for U.S. companies still without a size
from common import *
import urllib.request,time
from concurrent.futures import ThreadPoolExecutor
U={x[0]:x[1] for x in map(json.loads,open('usa2.jsonl')) if not isinstance(x[1],str) and x[1]}
have={y[0] for f in('us_m.json',) for y in json.load(open(f))}
I=[i for i,h in U.items() if h and h[0] and not R[i].get('z') and i not in have]
def f(i):
    h=sorted(U[i][0],key=lambda x:-x[1])[0]
    if not h[2]: return i,None
    for k in range(4):
        try:
            d=json.load(urllib.request.urlopen(f'https://api.usaspending.gov/api/v2/recipient/{h[2]}/?year=all',timeout=60)); return i,d['business_types'],h[0],h[2],(d.get('location') or {}).get('state_code')
        except Exception as e: time.sleep(3*(k+1))
    return i,None
with ThreadPoolExecutor(5) as ex: o=list(ex.map(f,I))
json.dump(o,open('usb.json','w')); print(len(I),sum(bool(x[1]) for x in o),sum('small_business' in (x[1] or []) for x in o),sum('other_than_small_business' in (x[1] or []) for x in o)); print(o[:3])
