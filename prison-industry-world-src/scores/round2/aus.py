import json,urllib.request,datetime as D,time
from concurrent.futures import ThreadPoolExecutor
def day(d):
    u=f"https://api.tenders.gov.au/ocds/findByDates/contractPublished/{d}T00:00:00Z/{d}T23:59:59Z"; out=[]
    for page in range(60):
        for k in range(6):
            try: x=json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'CaptiveMarketMap/1.0'}),timeout=60)); break
            except Exception as e: err=str(e); time.sleep(3*(k+1))
        else: return d,'ERR '+err
        for r in x.get('releases',[]):
            sup=[(p['name'],next((a['id'] for a in p.get('additionalIdentifiers',[]) if a.get('scheme')=='AU-ABN'),''),p.get('address',{}).get('countryName','')) for p in r['parties'] if 'supplier' in p['roles']]
            for c in r.get('contracts',[]): out.append([c['id'],sup,float((c.get('value') or {}).get('amount') or 0),c.get('dateSigned','')[:10]])
        n=(x.get('links') or {}).get('next')
        if not n: break
        u=n
    return d,out
s=D.date(2024,1,1); ds=[str(s+D.timedelta(i)) for i in range((D.date(2026,12,31)-s).days)]
with ThreadPoolExecutor(5) as ex: o=list(ex.map(day,ds))
json.dump(o,open('aus.json','w')); print(len(o),sum(isinstance(x[1],str) for x in o),sum(len(x[1]) for x in o if not isinstance(x[1],str)))
