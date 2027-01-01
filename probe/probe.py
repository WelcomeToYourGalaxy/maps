import json,re,time,gzip,html,threading,queue,ssl,urllib.request as ur,urllib.parse as up,urllib.robotparser as rp
UA='legislature-list-reader/1.0 (weekly public map build)'; D={'site':{},'ent':{},'find':{},'txt':{},'rev':[]}; N=json.load(open('probe/need2.json')); T0=time.time(); L=threading.Lock()
def one(u,timeout=20,limit=25,acc='text/html,application/json,*/*',data=None):
    t=time.time(); r=ur.urlopen(ur.Request(u,data=data,headers={'User-Agent':UA,'Accept':acc}),timeout=timeout); b=b''
    while True:
        c=r.read1(65536)
        if not c: break
        b+=c
        if len(b)>3000000 or time.time()-t>limit: break
    m=re.search(r'charset=([\w-]+)',r.headers.get('Content-Type') or '') or re.search(rb'charset=["\']?([\w-]+)',b[:3000]); cs=m[1] if m else 'utf8'; cs=cs.decode() if isinstance(cs,bytes) else cs
    try: return r.geturl(),b.decode(cs,'replace')
    except LookupError: return r.geturl(),b.decode('utf8','replace')
def lines(h):
    h=re.sub(r'(?is)<(script|style|noscript|svg).*?</\1>','',h); h=re.sub(r'(?i)<img[^>]*?\balt="([^"]{6,90})"[^>]*>',r'\n[img] \1\n',h)
    h=re.sub(r'(?i)</?(b|strong|em|i|span|font|u|sup|small)\b[^>]*>',' ',h)
    return [x for x in (re.sub(r'\s+',' ',html.unescape(y)).strip() for y in re.split(r'<[^>]+>|\n',h)) if x]
TOP=re.compile(r"(?i)chair(man|woman|person)?\b|president|presidente|président|chief justice|auditor[- ]general|comptroller|contralor|controller|commissioner|ombud|defensor|director|head of|chief elect|registrar|supervisor of elec|procurador|premier|magistrad|ministro|председатель|голова|رئيس|başkan|претседател|předsed|predsed|prezes|elnök|ketua|ประธาน|chủ tịch|主席|主任|委員長|위원장|preşedinte|președinte|директор|kryetar|tiesas|pirminink")
GO=re.compile(r"(?i)chair|president|commissioner|member|about|who[- ]we|leader|management|board|structure|organi[sz]ation|organigram|organogram|auditor|chief.?justice|judges|justices|message|director|team|composition|conseil|membres|qui[- ]sommes|pleno|integrantes|quienes|qui[ée]nes|directorio|autoridades|magistrad|consejer|institucion|nosotros|acerca|presidencia|membros|quem|composi|o[- ]nas|vedení|vedenie|kierownictwo|vezet|руковод|состав|комисси|о[- ]нас|керівн|склад|رئيس|عن |kurumsal|başkan|hakkında|profil|pimpinan|sobre|biograph|biograf|secretariat|our[- ]people|commission")
def rob(u):
    s=up.urlsplit(u); R=rp.RobotFileParser()
    try: R.parse(one('%s://%s/robots.txt'%(s.scheme,s.netloc),10,10)[1].splitlines())
    except Exception: return lambda x: True
    return lambda x: R.can_fetch(UA,x)
def site(o):
    u=o['web'] if o['web'].startswith('http') else 'http://'+o['web']; out={'p':[]}
    try: ok=rob(u)
    except Exception: ok=lambda x:True
    def read(u):
        if not ok(u): out['p'].append([u,'robots']); return None
        try: v,h=one(u)
        except Exception as e: out['p'].append([u,'err '+str(e)[:70]]); return None
        ls=lines(h); keep=set()
        for i,x in enumerate(ls):
            if TOP.search(x) and len(x)<400: keep|=set(range(max(0,i-3),i+4))
        out['p'].append([v,[[i,ls[i][:300]] for i in sorted(keep)][:220]]); return v,h
    r=read(u)
    if r:
        v,h=r; C={}; base=up.urlsplit(v).netloc.replace('www.','')
        for m in re.finditer(r'(?is)<a\b[^>]*?href=["\']([^"\'#]+)["\'][^>]*>(.*?)</a>',h):
            try: t=up.urljoin(v,html.unescape(m[1]).strip()); s=up.urlsplit(t)
            except ValueError: continue
            a=' '.join(lines(m[2]))[:80]
            if s.scheme not in('http','https') or s.netloc.replace('www.','')!=base or re.search(r'(?i)\.(pdf|docx?|jpe?g|png|zip|xlsx?)$',s.path) or t.rstrip('/')==v.rstrip('/'): continue
            sc=0; x=a+' '+up.unquote(s.path)
            for rx,w in((r"(?i)chair|president|chief.?justice|auditor.?general|commissioners|pimpinan|başkan|руковод|رئيس|contralor|magistrad|consejer|председател|голова",5),(r"(?i)members|membres|integrantes|leadership|board|composi|состав|склад|judges|justices|management|directorio|autoridades|membros|structure|vedení|kierown",4),(GO.pattern,1)):
                if re.search(rx,x): sc+=w
            if re.search(r'(?i)news|press|event|20[12]\d|tender|vacanc|job|speech|noticia|actualit|novost|article|login|faq|election-results',x): sc-=5
            if sc>0 and len(a)<70: C[t]=max(C.get(t,0),sc)
        for t in sorted(C,key=lambda t:(-C[t],len(t)))[:5]:
            if time.time()-T0>2700: break
            time.sleep(1); read(t)
    with L: D['site'][str(o['i'])]=out
Q=queue.Queue(); hosts={}
for o in N:
    if o['web']: hosts.setdefault(up.urlsplit(o['web'] if '//' in o['web'] else 'http://'+o['web']).netloc,[]).append(o)
for h in hosts.values(): Q.put(h)
def work():
    while time.time()-T0<2640:
        try: h=Q.get_nowait()
        except queue.Empty: return
        for o in h:
            try: site(o)
            except Exception as e: print('site',o['web'],str(e)[:80],flush=True)
W=[threading.Thread(target=work,daemon=True) for _ in range(24)]
for t in W: t.start()
def save():
    with L: s=json.dumps(D,ensure_ascii=False)
    gzip.open('probe/lead2.json.gz','wt').write(s)
# ---- Wikidata and Wikipedia in every language, for the offices without a leader
def raw(u,data=None,acc='application/json'):
    for i in range(4):
        try: return one(u,40,60,acc,data)[1]
        except Exception as e:
            er=e; w=(getattr(e,'headers',None) or {}).get('Retry-After') or ''
            if getattr(e,'code',0) in(403,404): break
            time.sleep(min(120,int(w) if w.isdigit() else 10))
    raise er
def api(h,**q):
    q.update(format='json',formatversion=2); time.sleep(.7)
    try: return json.loads(raw('https://%s/w/api.php'%h,up.urlencode(q).encode()))
    except Exception as e: print('api',h,str(e)[:90],flush=True); return {}
M=[o for o in N if not o['head']]
for o in M:
    if o['q'] or time.time()-T0>900: continue
    G={'election':'electoral commission ','audit':'auditor general ','anticorruption':'anti-corruption ','ombudsman':'human rights commission ','court':'supreme court '}[o['k']]
    got=[]
    for s in(re.sub(r' \(.*?\)','',o['n'])+('' if o['c'] in o['n'] else ' '+o['c']),G+o['c'],re.sub(r' \(.*?\)','',o['n'])):
        for x in api('www.wikidata.org',action='wbsearchentities',search=s[:120],language='en',uselang='en',limit=5,type='item').get('search',[]): got.append([x['id'],x.get('label',''),x.get('description','')])
    D['find'][str(o['i'])]=got
print('searched',len(D['find']),int(time.time()-T0),flush=True); save()
def ents(ids,props='labels|claims|sitelinks|descriptions'):
    ids=[q for q in dict.fromkeys(ids) if q and q not in D['ent']]
    for i in range(0,len(ids),50):
        for q,v in api('www.wikidata.org',action='wbgetentities',ids='|'.join(ids[i:i+50]),props=props).get('entities',{}).items():
            c={}
            for p in('P17','P31','P576','P488','P1037','P2388','P856','P3975','P169','P1001','P570','P2389','P1308','P35','P2828'):
                for y in v.get('claims',{}).get(p,[]):
                    if y.get('rank')=='deprecated': continue
                    z=y.get('mainsnak',{}).get('datavalue',{}).get('value'); z=z.get('id') or z.get('time') if isinstance(z,dict) else z
                    c.setdefault(p,[]).append([z,{a:[(t.get('datavalue',{}).get('value') or {}).get('time') for t in b if isinstance(t.get('datavalue',{}).get('value'),dict)] for a,b in y.get('qualifiers',{}).items() if a in('P580','P582')}])
            lb=v.get('labels',{}); D['ent'][q]={'l':lb.get('en',lb.get('mul',{})).get('value',''),'d':v.get('descriptions',{}).get('en',{}).get('value',''),'c':c,'s':{k[:-4]:z['title'] for k,z in v.get('sitelinks',{}).items() if k.endswith('wiki') and k!='commonswiki'}}
ents([o['q'] for o in M]+[g[0] for v in D['find'].values() for g in v]); print('ents',len(D['ent']),int(time.time()-T0),flush=True); save()
# posts that direct these offices, and people whose record of a post names the office
PRE='PREFIX wd: <http://www.wikidata.org/entity/> PREFIX p: <http://www.wikidata.org/prop/> PREFIX ps: <http://www.wikidata.org/prop/statement/> PREFIX pq: <http://www.wikidata.org/prop/qualifier/> PREFIX wdt: <http://www.wikidata.org/prop/direct/> PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#> '
ids=list(D['ent'])
for i in range(0,len(ids),120):
    v=' '.join('wd:'+x for x in ids[i:i+120])
    for q in('SELECT ?o ?pos ?pl ?h ?l ?a ?b ?d WHERE { VALUES ?o { %s } ?pos wdt:P2389 ?o . ?h p:P39 ?s . ?s ps:P39 ?pos . OPTIONAL { ?s pq:P580 ?a } OPTIONAL { ?s pq:P582 ?b } OPTIONAL { ?h wdt:P570 ?d } OPTIONAL { ?h rdfs:label ?l . FILTER(LANG(?l)="en") } OPTIONAL { ?pos rdfs:label ?pl . FILTER(LANG(?pl)="en") } }'%v,
             'SELECT ?o ?pos ?pl ?h ?l ?a ?b ?d WHERE { VALUES ?o { %s } ?s pq:P642|pq:P2389|pq:P361|pq:P108 ?o . ?h p:P39 ?s . ?s ps:P39 ?pos . OPTIONAL { ?s pq:P580 ?a } OPTIONAL { ?s pq:P582 ?b } OPTIONAL { ?h wdt:P570 ?d } OPTIONAL { ?h rdfs:label ?l . FILTER(LANG(?l)="en") } OPTIONAL { ?pos rdfs:label ?pl . FILTER(LANG(?pl)="en") } }'%v):
        if time.time()-T0>1900: break
        try:
            r=json.loads(raw('https://qlever.dev/api/wikidata?'+up.urlencode({'query':PRE+q}),acc='application/sparql-results+json'))['results']['bindings']
            D['rev']+=[[b[k]['value'].split('/')[-1] if k in b and k in('o','pos','h') else b[k]['value'][:80] if k in b else '' for k in('o','pos','pl','h','l','a','b','d')] for b in r]; print('ql',i,len(r),flush=True)
        except Exception as e: print('ql',str(e)[:120],flush=True)
        time.sleep(11)
save()
by={}
for q,v in D['ent'].items():
    for k,t in v['s'].items(): by.setdefault(k,[]).append(t)
for l in sorted(by,key=lambda l:(l not in('en','es','fr','pt','de','it','ru','ar','uk','pl'),-len(by[l]))):
    if time.time()-T0>2700 or len(by[l])<2: break
    for i in range(0,len(by[l]),25):
        for p in api(l.replace('_','-')+'.wikipedia.org',action='query',prop='revisions|pageprops',ppprop='wikibase_item',rvprop='content|timestamp',rvslots='main',titles='|'.join(by[l][i:i+25]),redirects=1).get('query',{}).get('pages',[]):
            try: D['txt'][l+'|'+p['title']]={'q':p.get('pageprops',{}).get('wikibase_item',''),'t':p['revisions'][0]['slots']['main']['content'][:7000],'d':p['revisions'][0]['timestamp'][:10]}
            except Exception: pass
print('txt',len(D['txt']),int(time.time()-T0),flush=True); save()
for t in W: t.join(max(1,2950-(time.time()-T0)))
save(); print('sites',len(D['site']),'of',sum(len(h) for h in hosts.values()),int(time.time()-T0),flush=True)
import os; os._exit(0)
