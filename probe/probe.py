import sys,json,re,time,gzip,html,urllib.request as ur,urllib.robotparser as rp,urllib.parse as up
from concurrent.futures import ThreadPoolExecutor,wait
UA='legislature-list-reader/1.0 (weekly public map build)'; D={'site':{},'page':{},'hit':{},'wd':{}}
def raw(u,limit=40):
    t=time.time(); r=ur.urlopen(ur.Request(u,headers={'User-Agent':UA,'Accept':'text/html,application/json,*/*'}),timeout=15); b=b''
    while len(b)<4e6:
        c=r.read1(65536)
        if not c: break
        b+=c
        if time.time()-t>limit: raise TimeoutError('slow')
    return b,r.geturl()
def ok(u):
    s=up.urlsplit(u); R=rp.RobotFileParser()
    try: R.parse(raw('%s://%s/robots.txt'%(s.scheme,s.netloc),20)[0].decode('utf8','replace').splitlines())
    except Exception: return True
    return R.can_fetch(UA,u)
RX=re.compile(r"(?i)librar|biblioth|bibliot|knjižni|kütüphane|könyvtár|raamatukogu|библиот|бібліот|кітапхан|مكتبة|المكتبة|کتابخانه|thư viện|perpustakaan|ห้องสมุด|図書館|도서관|图书馆|kirjasto|bókasafn|գրադարան|ბიბლიოთეკ|βιβλιοθ|номын сан|kitabxana|kutubxona|research|budget|fiscal|estudios|études|investigaci|recherche|pesquisa|wissenschaft")
def links(b,base):
    out=[]
    for a,t in re.findall(r'(?is)<a\b([^>]*)>(.*?)</a>',b):
        h=re.search(r'''href\s*=\s*["']?([^"' >]+)''',a); t=re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',t))).strip()
        if h and (RX.search(t) or re.search('(?i)librar|bibliot',h[1])) and len(t)<140: out.append([t,up.urljoin(base,html.unescape(h[1]))])
    return [list(x) for x in dict.fromkeys(map(tuple,out))][:40]
def site(it):
    u,iso=it
    try:
        if not ok(u): D['site'][u]={'iso':iso,'e':'robots'}; return
        b,g=raw(u); b=b.decode('utf8','replace'); r={'iso':iso,'u':g,'n':len(b),'l':links(b,g)}
        en=next((up.urljoin(g,html.unescape(h)) for h,t in re.findall(r'''(?is)<a\b[^>]*href=["']([^"']+)["'][^>]*>(.*?)</a>''',b) if re.sub(r'<[^>]+>|\s','',t).lower() in('en','eng','english')),None)
        if en and en.startswith('http') and up.urlsplit(en).netloc==up.urlsplit(g).netloc and en!=g:
            time.sleep(2)
            try: b2,g2=raw(en); r['en']=g2; r['l']+=[x for x in links(b2.decode('utf8','replace'),g2) if x not in r['l']]
            except Exception as e: r['en']=str(e)[:60]
        D['site'][u]=r
    except Exception as e: D['site'][u]={'iso':iso,'e':str(e)[:90]}
def one(k,u):
    try:
        if ok(u): D['page'][k]=raw(u)[0].decode('utf8','replace'); print(k,len(D['page'][k]),flush=True)
        else: print(k,'robots')
    except Exception as e: print(k,str(e)[:100],flush=True)
    time.sleep(2)
def api(h,q):
    for i in range(3):
        try: return json.loads(raw('https://%s/w/api.php?%s'%(h,up.urlencode(dict(q,format='json',formatversion=2))))[0])
        except Exception as e:
            w=(getattr(e,'headers',None) or {}).get('Retry-After') or ''; time.sleep(min(90,int(w) if w.isdigit() else 10)); er=e
    print('api',str(er)[:90]); return {}
ex=ThreadPoolExecutor(14); fs=[ex.submit(site,i) for i in json.load(open('probe/sites.json')).items()]
one('globe','https://globenetwork.unodc.org/'); one('globe2','https://globenetwork.unodc.org/globenetwork/en/members.html'); one('globe3','https://globenetwork.unodc.org/globenetwork/en/index.html')
one('euifis','https://www.euifis.eu/'); one('euifis2','https://www.euifis.eu/members'); one('euifis3','https://euifis.eu/pages/members')
for t in('EU Independent Fiscal Institutions Network','Parliamentary Budget Office','Parliamentary library','Legislative library','Congressional Budget Office','Anti-corruption','Network of Corruption Prevention Authorities'):
    r=api('en.wikipedia.org',{'action':'query','prop':'revisions','rvprop':'content','rvslots':'main','titles':t,'redirects':1})
    try: D['page']['wp|'+t]=r['query']['pages'][0]['revisions'][0]['slots']['main']['content']; print(t,len(D['page']['wp|'+t]))
    except Exception: print(t,'none')
    time.sleep(1)
for s in ('parliament library','parliamentary library','library of the national assembly','library of parliament','bibliothèque assemblée nationale','biblioteca congreso nacional','biblioteca parlamento','legislative library','parliamentary budget office','legislative budget office','fiscal council','conseil budgétaire','consejo fiscal','parliamentary research service',
          'anti-corruption commission','anti-corruption agency','anti-corruption bureau','anti-corruption authority','lutte contre la corruption','anticorrupción','anticorrupção','integrity commission','corruption prevention','oficina anticorrupción','financial crimes commission','parliamentary assembly','interparliamentary','inter-parliamentary union','integrity agency'):
    q={'action':'query','list':'search','srsearch':s,'srlimit':100}; r=api('www.wikidata.org',q); D['hit'][s]=[x['title'] for x in r.get('query',{}).get('search',[])]; time.sleep(1.5)
Q=sorted({q for v in D['hit'].values() for q in v if q.startswith('Q')}); print('items',len(Q))
for i in range(0,len(Q),50):
    r=api('www.wikidata.org',{'action':'wbgetentities','ids':'|'.join(Q[i:i+50]),'props':'labels|descriptions|claims|sitelinks','languages':'en|fr|es|pt|de|mul'})
    for q,v in r.get('entities',{}).items():
        c={}
        for p in('P17','P31','P576','P856','P625','P159','P1001','P1366','P361','P131','P582'):
            x=[y.get('mainsnak',{}).get('datavalue',{}).get('value') for y in v.get('claims',{}).get(p,[]) if y.get('rank')!='deprecated']
            if x: c[p]=[(y.get('id') if isinstance(y,dict) and 'id' in y else y) for y in x]
        D['wd'][q]={'l':{k:z['value'] for k,z in v.get('labels',{}).items()},'d':{k:z['value'] for k,z in v.get('descriptions',{}).items()},'c':c,'s':sorted(v.get('sitelinks',{}))[:60]}
    time.sleep(1.5)
wait(fs,timeout=900)
S=D['site']; print('sites',len(S),'read',sum('l' in v for v in S.values()),'with links',sum(bool(v.get('l')) for v in S.values())); print('wd',len(D['wd']))
gzip.open('probe/offices6.json.gz','wt').write(json.dumps(D,ensure_ascii=False))
sys.stdout.flush(); import os; os._exit(0)
