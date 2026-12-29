# Slow, single-host reader of Wikipedia text through the public API. Waits as long as the site asks after any refusal.
import json,urllib.request,urllib.parse,time,sys
UA={'User-Agent':'WelcomeToYourGalaxy-maps/1.0 (https://github.com/WelcomeToYourGalaxy/maps; educational map; one-off lookup of article text)'}
mode,src,dst,budget=sys.argv[1],sys.argv[2],sys.argv[3],int(sys.argv[4])
items=json.load(open(src))
try: out=json.load(open(dst))
except Exception: out={}
def get(lang,titles,intro):
    p={'action':'query','format':'json','prop':'extracts','explaintext':1,'redirects':1,'titles':'|'.join(titles)}
    if intro: p.update(exintro=1,exlimit='20')
    else: p.update(exlimit='1')
    try: d=json.load(urllib.request.urlopen(urllib.request.Request('https://%s.wikipedia.org/w/api.php?'%lang+urllib.parse.urlencode(p),headers=UA),timeout=60))
    except Exception as e: return getattr(e,'headers',{}).get('Retry-After') or '30'
    red={r['to']:r['from'] for r in d['query'].get('redirects',[])}; nor={n['to']:n['from'] for n in d['query'].get('normalized',[])}
    for pg in d['query']['pages'].values():
        t=pg['title']; t=red.get(t,t); t=nor.get(t,t); t=nor.get(t,t); out[lang+'|'+t]=pg.get('extract','')
    return None
jobs=[]
bylang={}
for it in items:
    lang,t=(it[1][0],it[1][1]) if it[1] else ('en',it[0])
    if lang+'|'+t not in out: bylang.setdefault(lang,[]).append(t)
n=20 if mode=='intro' else 1
for l,ts in bylang.items(): jobs+=[(l,ts[i:i+n]) for i in range(0,len(ts),n)]
t0=time.time(); k=0; ref=0
while k<len(jobs) and time.time()-t0<budget:
    r=get(jobs[k][0],jobs[k][1],mode=='intro')
    if r is None:
        for t in jobs[k][1]: out.setdefault(jobs[k][0]+'|'+t,'')
        k+=1; json.dump(out,open(dst,'w'),ensure_ascii=False); time.sleep(12)
    else: ref+=1; time.sleep(max(15,int(r) if str(r).isdigit() else 30))
print('jobs',k,'of',len(jobs),'refusals',ref,'have',len(out))
