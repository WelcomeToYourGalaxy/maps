import sys,json,re,time,urllib.parse as up,urllib.request as ur,gzip
UA={'User-Agent':'legislature-list-reader/1.0','Accept-Encoding':'gzip'}
def get(u,data):
    for i in range(5):
        try:
            r=ur.urlopen(ur.Request(u,data=up.urlencode(data).encode() if data else None,headers=UA),timeout=90); b=r.read()
            return json.loads(gzip.decompress(b) if r.headers.get('Content-Encoding')=='gzip' else b)
        except Exception as e:
            w=int((getattr(e,'headers',None) or {}).get('Retry-After') or 10*(i+1)); print('retry',str(e)[:80],w,flush=True)
            if w>300: raise SystemExit('asked to stop')
            time.sleep(w)
sys.path.insert(0,'legislative-bodies-src/tools'); import q as Q
H=json.load(open('probe/houses.json')); qs=[h[0] for h in H]; T={}
for i in range(0,len(qs),300):
    for r in Q.run('SELECT ?x ?t WHERE { VALUES ?x { %s } ?a schema:about ?x ; schema:isPartOf <https://en.wikipedia.org/> ; schema:name ?t }'%' '.join('wd:'+x for x in qs[i:i+300]),'wdqs',timeout=60): T[r['x'].split('/')[-1]]=r['t']
    time.sleep(2)
print('with an English article',len(T),'of',len(qs),flush=True)
CA=json.load(open('probe/cands.json'))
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
out={}; ts=sorted(set(T.values())|{c for x in CA for c in x[2]}|{'List of legislatures by country'}); RD={}
for i in range(0,len(ts),25):
    d=get('https://en.wikipedia.org/w/api.php?'+up.urlencode(dict(action='query',prop='revisions',rvprop='content|timestamp',rvslots='main',titles='|'.join(ts[i:i+25]),redirects=1,format='json',formatversion=2)),None)
    if not d: print('no answer',i,flush=True); continue
    q=d.get('query') or {}
    for r in q.get('redirects',[])+q.get('normalized',[]): RD[r['from']]=r['to']
    for p in q.get('pages',[]):
        r=(p.get('revisions') or [{}])[0]; t=((r.get('slots') or {}).get('main') or {}).get('content') or ''
        if p['title']=='List of legislatures by country': open('probe/legislatures.txt','w').write(t)
        b=box(t)
        if b: out[p['title']]=[r.get('timestamp','')[:10],b]
    time.sleep(1.5)
json.dump({'t':T,'r':RD,'b':out},open('probe/boxes.json','w'),ensure_ascii=False,indent=0)
print('infoboxes',len(out),'with groups',sum('political_groups' in b[1] for b in out.values()),'leaders',sum('leader1' in b[1] for b in out.values()))
