import json,urllib.request,urllib.parse,time,re,sys
import sys; sys.path.insert(0, '..')
from wd import norm
def get(n,cc):
    q={'filter[fulltext]':n,'page[size]':8}
    if cc: q['filter[entity.legalAddress.country]']=cc
    for t in range(4):
        try: return json.load(urllib.request.urlopen(urllib.request.Request('https://api.gleif.org/api/v1/lei-records?'+urllib.parse.urlencode(q),headers={'Accept':'application/vnd.api+json','User-Agent':'WTYG-maps/1.0'}),timeout=40))['data']
        except Exception as e: time.sleep(5*(t+1))
    return []
todo=json.load(open(sys.argv[1])); out={}
for i,(k,names,cc) in enumerate(todo):
    for n in names[:2]:
        hit=None
        for d in get(n,cc):
            e=d['attributes']['entity']; nn={norm(e['legalName']['name'])}|{norm(o['name']) for o in e.get('otherNames',[])}|{norm(o['name']) for o in e.get('transliteratedOtherNames',[])}
            if norm(n) in nn: 
                h=e['headquartersAddress']; hit=dict(lei=d['id'],ln=e['legalName']['name'],a=', '.join(h['addressLines']),city=h['city'],st=h.get('region'),zip=h.get('postalCode'),cc=h['country'],status=e['status'])
                if e['status']=='ACTIVE': break
        time.sleep(1.05)
        if hit: out[k]=hit; break
    if i%100==0: json.dump(out,open(sys.argv[2],'w'),ensure_ascii=False); print(i,len(out),flush=True)
json.dump(out,open(sys.argv[2],'w'),ensure_ascii=False); print('done',len(out),len(todo))
