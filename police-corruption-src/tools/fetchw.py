# Reads the lead section's wiki source (which holds the information box) for many articles per request, slowly.
import json,urllib.request,urllib.parse,time,sys
UA={'User-Agent':'WelcomeToYourGalaxy-maps/1.0 (https://github.com/WelcomeToYourGalaxy/maps; educational map; one-off lookup of article lead sections)'}
src,dst,budget=sys.argv[1].split(','),sys.argv[2],int(sys.argv[3])
try: out=json.load(open(dst))
except Exception: out={}
by={}
for f in src:
    for it in json.load(open(f)):
        lang,t=(it[1][0],it[1][1]) if it[1] else ('en',it[0])
        if lang!='book' and lang+'|'+t not in out and t not in by.setdefault(lang,[]): by[lang].append(t)
jobs=[(l,ts[i:i+40]) for l,ts in by.items() for i in range(0,len(ts),40)]
def get(lang,titles):
    p={'action':'query','format':'json','prop':'revisions','rvprop':'content','rvslots':'main','rvsection':'0','redirects':1,'titles':'|'.join(titles)}
    try: d=json.load(urllib.request.urlopen(urllib.request.Request('https://%s.wikipedia.org/w/api.php?'%lang+urllib.parse.urlencode(p),headers=UA),timeout=90))
    except Exception as e: return getattr(e,'headers',{}).get('Retry-After') or '30'
    red={r['to']:r['from'] for r in d['query'].get('redirects',[])}; nor={n['to']:n['from'] for n in d['query'].get('normalized',[])}
    for pg in d['query']['pages'].values():
        t=pg['title']; t=red.get(t,t); t=nor.get(t,t)
        try: out[lang+'|'+t]=pg['revisions'][0]['slots']['main']['*']
        except Exception: out[lang+'|'+t]=''
    return None
t0=time.time(); k=0; ref=0
while k<len(jobs) and time.time()-t0<budget:
    r=get(*jobs[k])
    if r is None:
        for t in jobs[k][1]: out.setdefault(jobs[k][0]+'|'+t,'')
        k+=1; json.dump(out,open(dst,'w'),ensure_ascii=False); time.sleep(12)
    else: ref+=1; time.sleep(max(15,int(r) if str(r).isdigit() else 30))
print('jobs',k,'of',len(jobs),'refusals',ref,'have',len(out),sum(1 for v in out.values() if v))
