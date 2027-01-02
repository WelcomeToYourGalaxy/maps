import json,re,time,urllib.request
from concurrent.futures import ThreadPoolExecutor
import sys; sys.path.insert(0, '..')
from wd import norm
src=open('wd7.py').read(); exec(src[:src.index('T=[r for')])
W8=json.load(open('wd8.json')); E=json.load(open('ents.json'))['new']
T=[(('R|'+r['n']),clean(r['n']),r['n']) for r in D['R'] if r['cn']=='United States' and not POS.get('R|'+r['n']) and r['n'] not in W8 and 'Unknown' not in r['n']]
T+=[('E|'+e['n'],clean(e['n']),e['n']) for e in E if not e.get('xy') and e['cn'] in('United States','') and not POS.get('E|'+e['n']) and 'u' not in e['roles']]
print(len(T))
def call(path,body=None):
    for k in range(3):
        try: return json.load(urllib.request.urlopen(urllib.request.Request('https://api.usaspending.gov'+path,data=json.dumps(body).encode() if body else None,headers={'Content-Type':'application/json','User-Agent':'Mozilla/5.0'}),timeout=60))
        except Exception as e: time.sleep(2*(k+1))
    return {}
def one(x):
    k,q,n=x
    if len(norm(q))<4: return k,None
    r=call('/api/v2/recipient/',{'keyword':q[:60],'limit':10,'page':1,'order':'desc','sort':'amount','award_type':'all'}); w=norm(q)
    c=[z for z in r.get('results',[]) if z['name'] and (norm(z['name'])==w or norm(z['name']).replace(' ','')==w.replace(' ',''))][:3]
    o=[]
    for z in c:
        d=call('/api/v2/recipient/%s/'%z['id']); l=d.get('location') or {}
        if l.get('address_line1'): o.append(dict(name=z['name'],id=z['id'],a=l['address_line1'],city=l['city_name'],st=l.get('state_code'),zip=l.get('zip'),cc=l.get('country_code')))
    return k,o or None
import os
out=json.load(open('usrec.json')) if os.path.exists('usrec.json') else {}
T=[t for t in T if t[0] not in out]; print('left',len(T),flush=True); t0=time.time()
from concurrent.futures import as_completed
for i in range(0,len(T),48):
    if time.time()-t0>500: break
    with ThreadPoolExecutor(12) as ex:
        for k,v in ex.map(one,T[i:i+48]): out[k]=v
    json.dump(out,open('usrec.json','w'),ensure_ascii=False)
json.dump(out,open('usrec.json','w'),ensure_ascii=False); print(len(out),sum(bool(v) for v in out.values()),i)
from geo1 import census,key,GC
census(list({key(a['a'],a['city'],a['st'],a['zip']):(key(a['a'],a['city'],a['st'],a['zip']),a['a'],a['city'],a['st'],a['zip']) for v in out.values() if v for a in v if a['cc']=='USA'}.values()))
