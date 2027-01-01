import json,re,time,gzip,html,urllib.request as ur
from concurrent.futures import ThreadPoolExecutor
UA='legislature-list-reader/1.0 (weekly public map build)'; out=[]
def go(l):
    k,iso,n,u=l.split('|'); r=[k,iso,n,u,'','','']
    for a in (u,u.replace('://www.','://') if '://www.' in u else u.replace('://','://www.')):
        try:
            t0=time.time(); p=ur.urlopen(ur.Request(a,headers={'User-Agent':UA,'Accept':'text/html,*/*'}),timeout=20); b=b''
            while len(b)<4e5 and time.time()-t0<40:
                c=p.read1(65536)
                if not c: break
                b+=c
            b=b.decode('utf8','replace'); m=re.search(r'(?is)<title[^>]*>(.*?)</title>',b); t=re.sub(r'\s+',' ',html.unescape(re.sub(r'(?is)<(script|style).*?</\1>|<[^>]+>',' ',b))).strip()
            r[4:]=[p.geturl(),re.sub(r'\s+',' ',html.unescape(m[1])).strip()[:120] if m else '',t[:500]]; break
        except Exception as e: r[4]='!'+str(e)[:60]
    out.append(r)
with ThreadPoolExecutor(12) as ex: list(ex.map(go,open('probe/check.txt').read().strip().split('\n')))
out.sort(); gzip.open('probe/offices7.json.gz','wt').write(json.dumps(out,ensure_ascii=False)); print(len(out),sum(not r[4].startswith('!') for r in out))
