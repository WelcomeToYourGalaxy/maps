import json, urllib.request, time
def post(path,body):
    for i in range(4):
        try:
            req=urllib.request.Request('https://api.usaspending.gov'+path,data=json.dumps(body).encode(),headers={'Content-Type':'application/json','User-Agent':'Mozilla/5.0'})
            return json.load(urllib.request.urlopen(req,timeout=120))
        except Exception as e: print('retry',str(e)[:200],flush=True); time.sleep(6)
    return {}
TP=[{"start_date":"2007-10-01","end_date":"2026-12-31"}]
SETS={'psc':{"psc_codes":["1810","1820","1830","1850","1860"]},'naics':{"naics_codes":["517410"]}}
out={}
for k,f in SETS.items():
    rows=[]
    for page in range(1,9):
        r=post('/api/v2/search/spending_by_category/recipient',{"filters":dict(time_period=TP,award_type_codes=["A","B","C","D"],**f),"category":"recipient","limit":100,"page":page})
        res=r.get('results',[]); rows+=res
        print(k,page,len(res),res[-1] if res else None,flush=True)
        if len(res)<100 or (res and res[-1]['amount']<1e5): break
        time.sleep(1)
    out[k]=rows
json.dump(out,open('usa_raw.json','w'))
for k in out:
    print(k,len(out[k]),sum(x['amount'] for x in out[k]))
    for x in out[k][:14]: print('  ',x['name'],round(x['amount']/1e6,1))
