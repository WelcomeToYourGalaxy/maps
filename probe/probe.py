import json,re,time,urllib.parse as up,urllib.request as ur,gzip
UA={'User-Agent':'legislature-list-reader/1.0','Accept-Encoding':'gzip'}
def get(u,data):
    for i in range(5):
        try:
            r=ur.urlopen(ur.Request(u,data=up.urlencode(data).encode(),headers=UA),timeout=90); b=r.read()
            return json.loads(gzip.decompress(b) if r.headers.get('Content-Encoding')=='gzip' else b)
        except Exception as e:
            w=int((getattr(e,'headers',None) or {}).get('Retry-After') or 10*(i+1)); print('retry',str(e)[:80],w,flush=True)
            if w>300: raise SystemExit('asked to stop')
            time.sleep(w)
H=json.load(open('probe/houses.json')); qs=[h[0] for h in H]; T={}
for i in range(0,len(qs),50):
    d=get('https://www.wikidata.org/w/api.php',dict(action='wbgetentities',ids='|'.join(qs[i:i+50]),props='sitelinks',sitefilter='enwiki',format='json',maxlag=5))
    for q,e in (d.get('entities') or {}).items():
        t=((e.get('sitelinks') or {}).get('enwiki') or {}).get('title')
        if t: T[q]=t
    time.sleep(1)
print('with an English article',len(T),'of',len(qs),flush=True)
def box(s):
    m=re.search(r'\{\{\s*Infobox[ _]+(legislature|legislative|parliament)',s,re.I)
    if not m: return ''
    d=0; i=m.start()
    while i<len(s):
        if s[i:i+2]=='{{': d+=1; i+=2; continue
        if s[i:i+2]=='}}':
            d-=1; i+=2
            if d==0: break
            continue
        i+=1
    return s[m.start():i]
out={}; ts=sorted(set(T.values()))
for i in range(0,len(ts),50):
    d=get('https://en.wikipedia.org/w/api.php',dict(action='query',prop='revisions',rvprop='content|timestamp',rvslots='main',titles='|'.join(ts[i:i+50]),redirects=1,format='json',formatversion=2,maxlag=5))
    q=d.get('query') or {}; back={r['to']:r['from'] for r in q.get('redirects',[])}
    for p in q.get('pages',[]):
        r=(p.get('revisions') or [{}])[0]; b=box(((r.get('slots') or {}).get('main') or {}).get('content') or '')
        if b: out[back.get(p['title'],p['title'])]=[r.get('timestamp','')[:10],b]
    time.sleep(1)
json.dump({'t':T,'b':out},open('probe/boxes.json','w'),ensure_ascii=False,indent=0)
print('infoboxes',len(out),'with groups',sum('political_groups' in b[1] for b in out.values()),'leaders',sum('leader1' in b[1] for b in out.values()))
