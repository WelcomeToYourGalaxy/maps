import json,re,sys,time,urllib.parse,urllib.request,collections
from concurrent.futures import ThreadPoolExecutor
import web_addr as WA
from res2 import ISO
D=json.load(open('../data.json')); E=json.load(open('ents.json'))['new']; K={e['n']:e['keys'][0] for e in E if e['keys']}
def fetch(u):
    try:
        with urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":"Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/129.0 Safari/537.36","Accept":"text/html,*/*","Accept-Language":"en-US,en;q=0.9"}),timeout=15) as r:
            b=r.read(1500000); return b.decode(r.headers.get_content_charset() or "utf-8","ignore"),r.geturl()
    except Exception: return "",u
WA.fetch=fetch
import zipfile
import sys; sys.path.insert(0, '..')
from wd import norm
CITY=collections.defaultdict(dict); CN=json.load(open('I3.json')) if 0 else None
with zipfile.ZipFile('downloads/gn_cities500.zip') as z:
    for l in z.open('cities500.txt'):
        p=l.decode().split('\t')
        if int(p[14] or 0)>3000: CITY[p[8]].setdefault(p[2],int(p[14])); CITY[p[8]].setdefault(p[1],int(p[14]))
SHORT={'US':'United States','GB':'United Kingdom'}
def city(t,cc):
    m=re.findall(r"(?:based|headquarter\w*|located|offices?|HQ|headquarters)\s+(?:is\s+|are\s+)?(?:in|:|at)?\s*(?:downtown\s+)?([A-Z][\w\u00c0-\u024f.'-]+(?:\s[A-Z][\w\u00c0-\u024f.'-]+){0,2})(?:,\s*([A-Z][\w .]+))?",t)
    us=re.findall(r"\b([A-Z][a-z]+(?:[ .-][A-Z][a-z]+){0,2}),\s*("+"|".join(sorted(WA.ST))+r")\b",t) if cc in('US','') else []
    if us:
        c=collections.Counter(x for x in us if x[0] in CITY['US']); 
        if c: return dict(city=c.most_common(1)[0][0][0],st=c.most_common(1)[0][0][1],cc='US')
    for a,b in m:
        for w in (a,' '.join(a.split()[:2]),a.split()[0]):
            for c in ([cc] if cc else [ISO.get(b.strip(' .'),'') or ('US' if b.strip(' .') in WA.SN else '')]):
                if c and w in CITY[c]: return dict(city=w,cc=c)
    if cc and cc!='US':
        nm=[k for k,v in ISO.items() if v==cc][0]; c=collections.Counter(w for w in re.findall(r"([A-Z][\w\u00c0-\u024f.'-]+(?:[ -][A-Z][\w\u00c0-\u024f.'-]+)?),?\s*(?:\||,)?\s*(?:[A-Z]{1,2}\d\S*\s)?"+nm,t) if w in CITY[cc])
        if c: return dict(city=c.most_common(1)[0][0],cc=cc)
T=[]
for r in D['R']:
    if 'pc' not in r and r.get('u') and r['n'] in K: T.append((K[r['n']],r['u'],{'United States':'US','United Kingdom':'UK'}.get(r['cn'],r['cn']),ISO.get(r['cn'],'')))
print(len(T),sum('pc' not in r for r in D['R']))
def one(x):
    import signal
    def h_(a,b): raise TimeoutError
    signal.signal(signal.SIGALRM,h_); signal.alarm(40)
    try: return one_(x)
    except TimeoutError: return x[0],dict(slow=1)
    except Exception as e: return x[0],dict(err=str(e)[:60])
    finally: signal.alarm(0)
def one_(x):
    k,u,cn,cc=x; h,fu=fetch(u)
    if not h: return k,dict(dead=1)
    p=urllib.parse.urlsplit(fu); base=p.scheme+'://'+p.netloc; ls=[]
    for l in re.findall(r'href="([^"#]+)"',h):
        if re.search(r'(?i)contact|impressum|imprint|about|kontakt|location|legal|privacy|terms|career|team|company|offices',l):
            l=urllib.parse.urljoin(fu,l)
            if l.startswith(base) and l not in ls: ls.append(l)
    ls.sort(key=lambda l:0 if re.search(r'(?i)contact|kontakt|impressum|imprint|location',l) else 1); C=None
    for l in [fu]+ls[:7]+([base+'/contact',base+'/about'] if not ls else []):
        if l!=fu: h,_=fetch(l)
        if not h: continue
        t=WA.text(h); t=t if len(t)<50000 else t[:25000]+' | '+t[-25000:]; a=WA.jsonld(h) or WA.find(t,cn)
        if a and not re.search(r'(?i)january|february|march|april|june|july|august|september|october|november|december|copyright|©',a['a']): a['url']=l; return k,a
        if not C:
            C=city(t,cc)
            if C: C['url']=l
    return k,C and dict(C,a='',how='city') or dict(live=1)
import os
out=json.load(open('web3.json')) if os.path.exists('web3.json') else {}
T=[t for t in T if t[0] not in out]; t0=time.time()
import multiprocessing as mp
p=mp.Pool(28)
for n,(k,v) in enumerate(p.imap_unordered(one,T)):
    out[k]=v
    if n%60==0: json.dump(out,open('web3.json','w'),ensure_ascii=False); print(n,flush=True)
    if time.time()-t0>480: break
json.dump(out,open('web3.json','w'),ensure_ascii=False); print(collections.Counter(v.get('how','dead' if 'dead' in v else 'none') for v in out.values())); print([(k,v['city'],v.get('st') or v['cc']) for k,v in out.items() if v.get('how')=='city'][:40])

sys.stdout.flush(); os._exit(0)
