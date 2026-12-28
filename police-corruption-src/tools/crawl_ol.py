import json, time, sys
from wdq import sparql
links=json.load(open('catlinks.json')); out={}
try: out=json.load(open('crawl_ol.json'))
except Exception: pass
n=0
for en, lst in links.items():
    for lang, name in lst:
        key=lang+'|'+name
        if key in out: continue
        q='''SELECT ?item ?title ?ns WHERE { SERVICE wikibase:mwapi { bd:serviceParam wikibase:endpoint "%s.wikipedia.org"; wikibase:api "Generator"; mwapi:generator "categorymembers"; mwapi:gcmtitle "%s"; mwapi:gcmlimit "max"; wikibase:limit 2000 .
          ?item wikibase:apiOutputItem mwapi:item . ?title wikibase:apiOutput mwapi:title . ?ns wikibase:apiOutput "@ns" . } }''' % (lang, name.replace('\\','\\\\').replace('"','\\"'))
        r=sparql(q, 2)
        out[key]={'en':en,'m':[[b['title']['value'], b.get('item',{}).get('value','').rsplit('/',1)[-1]] for b in (r or []) if b.get('ns',{}).get('value')=='0']} if r is not None else {'en':en,'m':[],'fail':1}
        n+=1
        if n%10==0: json.dump(out,open('crawl_ol.json','w'),ensure_ascii=False); print(n,len(out),flush=True)
        time.sleep(2.0)
json.dump(out,open('crawl_ol.json','w'),ensure_ascii=False); print('DONE',len(out),sum(len(v['m']) for v in out.values()),flush=True)
