import json,re,time,urllib.request,urllib.parse,sys
from concurrent.futures import ThreadPoolExecutor
import types
src=open('wd7.py').read(); exec(src[:src.index('T=[r for')])
T=[r for r in D['R'] if not POS.get('R|'+r['n']) and r['role']<4 and 'Unknown' not in r['n']]; print(len(T))
def sim(a,b):
    A=set(norm(a).split())-{'of','for','and','de','in'}; B=set(norm(b).split())-{'of','for','and','de','in'}; return len(A&B)/max(1,min(len(A),len(B))) if len(A&B)>1 or A==B else len(A&B)/max(1,len(A|B))
def one(r):
    q=re.sub(r'\s+',' ',clean(r['n'])); t=CO.get(r['n']) or (r['x'],r['y'])
    for k in range(3):
        try:
            d=json.load(urllib.request.urlopen(urllib.request.Request('https://api.ror.org/v2/organizations?'+urllib.parse.urlencode({'query':q}),headers={'User-Agent':'WelcomeToYourGalaxyMaps/1.0'}),timeout=40)); break
        except Exception as e: time.sleep(3*(k+1)); d={'items':[]}
    for it in (d.get('items') or [])[:8]:
        g=[l['geonames_details'] for l in it.get('locations',[])]; near=[x for x in g if dist(t,(x['lng'],x['lat']))<45]
        if not near: continue
        nm=[n['value'] for n in it['names']]; s=max(sim(q,n) for n in nm)
        if s<.75: continue
        w=[e.get('preferred') or (e.get('all') or [None])[0] for e in it.get('external_ids',[]) if e['type']=='wikidata']; u=[l['value'] for l in it.get('links',[]) if l['type']=='website']
        return r['n'],dict(q=q,name=[n['value'] for n in it['names'] if 'ror_display' in n['types']][0],w=w[0] if w else None,u=u[0] if u else None,s=round(s,2),id=it['id'],types=it['types'])
    return r['n'],None
with ThreadPoolExecutor(5) as ex: out={k:v for k,v in ex.map(one,T) if v}
json.dump(out,open('ror.json','w'),ensure_ascii=False); print(len(out),sum(bool(v['w']) for v in out.values()))
print([(k[:34],v['name'][:40],v['s']) for k,v in list(out.items())[:70]])
