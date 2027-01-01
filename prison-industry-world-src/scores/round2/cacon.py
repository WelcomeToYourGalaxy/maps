from common import *
A,B,P=index(lambda r:r['cc'] in('CA','US','GB'))
T=collections.defaultdict(dict)
with open('ca_contracts.csv',encoding='utf-8-sig',errors='ignore') as f:
    for x in csv.DictReader(f):
        n=x['vendor_name']
        if pre(n) not in P: continue
        h=[i for i in A.get(k1(n),())]
        ca=[i for i in h if R[i]['cc']=='CA']
        try: v=float(x['contract_value'] or 0)
        except: continue
        if x['instrument_type']=='SOSA': continue
        d=x['contract_date'][:10]; k=(x['owner_org'],x['procurement_id'] or x['reference_number'])
        for i in ca or []:
            o=T[i].get(k)
            if not o or v>o[1]: T[i][k]=(min(d,o[0]) if o else d,v)
out={}
for i,c in T.items():
    rec=sum(v for d,v in c.values() if '2023-10-01'<=d<='2026-09-30'); out[i]=(round(sum(v for d,v in c.values())),round(rec/3),len(c),len({k[0] for k in c}))
json.dump(out,open('cacon.json','w')); print(len(out),sum(r['cc']=='CA' for r in R)); import statistics
print(collections.Counter(1+sum(v[1]>=c for c in(1,1e6,5e7,5e8)) for v in out.values())); print([(R[i]['n'],v) for i,v in sorted(out.items(),key=lambda x:-x[1][1])[:15]])
