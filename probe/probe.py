import json,re,time,gzip,urllib.request as ur,urllib.parse as up
UA='legislature-list-reader/1.0 (weekly public map build)'; D={'ent':{},'txt':{},'find':{},'tpl':{},'page':{},'ql':{}}; N=json.load(open('probe/need.json'))
T0=time.time()
def raw(u,data=None,acc='application/json,text/html,*/*',limit=60):
    if time.time()-T0>2400: raise TimeoutError('out of time')
    for i in range(4):
        try:
            t=time.time(); r=ur.urlopen(ur.Request(u,data=data,headers={'User-Agent':UA,'Accept':acc}),timeout=40); b=b''
            while True:
                c=r.read1(65536)
                if not c: return b
                b+=c
                if time.time()-t>limit: raise TimeoutError('slow')
        except Exception as e:
            er=e; w=(getattr(e,'headers',None) or {}).get('Retry-After') or ''
            if getattr(e,'code',0) in(403,404): break
            time.sleep(min(120,int(w) if w.isdigit() else 10))
    raise er
def api(h,**q):
    q.update(format='json',formatversion=2); time.sleep(.6)
    try: return json.loads(raw('https://%s/w/api.php'%h,up.urlencode(q).encode()))
    except Exception as e: print('api',h,str(e)[:90],flush=True); return {}
P=('P488','P2388','P1037','P1308','P3320','P17','P576','P571','P580','P582')
def ents(Q):
    Q=[q for q in dict.fromkeys(Q) if q and q not in D['ent']]
    for i in range(0,len(Q),50):
        for q,v in api('www.wikidata.org',action='wbgetentities',ids='|'.join(Q[i:i+50]),props='labels|claims|sitelinks',languages='en|fr|es|pt|de|mul').get('entities',{}).items():
            c={p:[[(y.get('mainsnak',{}).get('datavalue',{}).get('value')),{a:[z.get('datavalue',{}).get('value',{}).get('time') for z in b if isinstance(z.get('datavalue',{}).get('value'),dict)] for a,b in y.get('qualifiers',{}).items() if a in('P580','P582')}] for y in v.get('claims',{}).get(p,[]) if y.get('rank')!='deprecated'] for p in P if p in v.get('claims',{})}
            D['ent'][q]={'l':{k:z['value'] for k,z in v.get('labels',{}).items()},'c':c,'s':{k:z['title'] for k,z in v.get('sitelinks',{}).items() if k in('enwiki','eswiki','frwiki','ptwiki','dewiki','itwiki','ruwiki','arwiki','nlwiki','plwiki')}}
def text(lang,T):
    T=[t for t in dict.fromkeys(T) if t and lang+'|'+t not in D['txt']]
    for i in range(0,len(T),25):
        r=api(lang+'.wikipedia.org',action='query',prop='revisions|pageprops',ppprop='wikibase_item',rvprop='content|timestamp',rvslots='main',titles='|'.join(T[i:i+25]),redirects=1).get('query',{})
        back={}
        for k in('normalized','redirects'):
            for x in r.get(k,[]): back.setdefault(x['to'],[]).append(x['from'])
        for p in r.get('pages',[]):
            try: D['txt'][lang+'|'+p['title']]={'q':p.get('pageprops',{}).get('wikibase_item',''),'t':p['revisions'][0]['slots']['main']['content'][:12000],'d':p['revisions'][0]['timestamp'],'from':back.get(p['title'],[])}
            except Exception: pass
ents([n[5] for n in N]); print('ents',len(D['ent']),flush=True)
def links():
    by={}
    for q,v in D['ent'].items():
        for k in('enwiki','eswiki','frwiki','ptwiki','dewiki','itwiki','ruwiki','arwiki','nlwiki','plwiki'):
            if k in v['s']: by.setdefault(k[:2],[]).append(v['s'][k])
            if k=='enwiki' and k in v['s']: pass
    return by
for l,t in links().items(): text(l,t); print(l,len(t),len(D['txt']),flush=True)
def save(): gzip.open('probe/heads.json.gz','wt').write(json.dumps(D,ensure_ascii=False))
save()
# offices with no item: exact titles, and the links of the lists that name them
T=[]
for i,k,iso,c,n,q in N:
    if not q:
        m=re.sub(r' \(.*?\)','',n); t=[m,'%s of %s'%(m,c),'%s of the %s'%(m,c),'%s (%s)'%(m,c),'%s %s'%(c,m)]
        if k=='audit': t+=['Auditor General of '+c,'Auditor-General of '+c,'Court of Audit ('+c+')','Comptroller General of '+c]
        if k=='election': t+=['Election Commission of '+c,'Electoral Commission of '+c,'Electoral Commission ('+c+')','Election Commission ('+c+')','Central Election Commission ('+c+')','National Electoral Commission ('+c+')','Independent Electoral Commission ('+c+')','Independent National Electoral Commission ('+c+')','Central Election Commission of '+c]
        D['find'][str(i)]=t; T+=t
for c in sorted({n[3] for n in N}): T+=[x%c for x in('Chief Justice of %s','Chief Justice of the %s','President of the Supreme Court of %s','President of the Constitutional Court of %s','Auditor General of %s','Auditor-General of %s','Comptroller General of %s','Supreme Court of %s','Constitutional Court of %s','List of chief justices of %s')]
text('en',T); print('titles',len(T),len(D['txt']),flush=True); save()
# articles on the posts themselves, which carry the sitting holder
time.sleep(20)
for s in ('"chief justice"','"president of the supreme court"','"president of the constitutional court"','"auditor general"','comptroller','"court of audit"','"election commissioner"','"electoral commission"','"election commission"','"chief electoral officer"','ombudsman','"president of the court"','"court of cassation"','"chairman of the constitutional court"','"prosecutor"'):
    T=[]
    for off in (0,100,200):
        time.sleep(12)
        r=api('en.wikipedia.org',action='query',list='search',srsearch='hastemplate:"Infobox official post" intitle:%s'%s,srlimit=100,sroffset=off,srprop='').get('query',{}).get('search',[]); T+=[x['title'] for x in r]
        if len(r)<100: break
    D['tpl'][s]=T; print(s,len(T),flush=True)
text('en',[t for v in D['tpl'].values() for t in v]); save()
text('en',['Chief justice','Lists of supreme court justices','Auditor general','Comptroller','European Organization of Supreme Audit Institutions','Association of World Election Bodies','List of current Indian chief justices','Supreme audit institution'])
# who holds the posts, from Wikidata, with the dates
pos=[x[0]['id'] for v in D['ent'].values() for x in v['c'].get('P2388',[]) if isinstance(x[0],dict) and x[0].get('id')]+[D['txt'][k]['q'] for k in D['txt'] if k.startswith('en|') and any(k[3:] in v for v in D['tpl'].values())]
pos=[p for p in dict.fromkeys(pos) if p]; ents(pos); print('posts',len(pos),flush=True)
for i in range(0,len(pos),150):
    q='PREFIX wd: <http://www.wikidata.org/entity/> PREFIX p: <http://www.wikidata.org/prop/> PREFIX ps: <http://www.wikidata.org/prop/statement/> PREFIX pq: <http://www.wikidata.org/prop/qualifier/> PREFIX wdt: <http://www.wikidata.org/prop/direct/> PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#> SELECT ?pos ?h ?l ?a ?b ?d WHERE { VALUES ?pos { %s } ?h p:P39 ?s . ?s ps:P39 ?pos . OPTIONAL { ?s pq:P580 ?a } OPTIONAL { ?s pq:P582 ?b } OPTIONAL { ?h wdt:P570 ?d } OPTIONAL { ?h rdfs:label ?l . FILTER(LANG(?l)="en") } }'%' '.join('wd:'+x for x in pos[i:i+150])
    try:
        r=json.loads(raw('https://qlever.dev/api/wikidata?'+up.urlencode({'query':q}),acc='application/sparql-results+json'))['results']['bindings']
        for b in r: D['ql'].setdefault(b['pos']['value'].split('/')[-1],[]).append([b[k]['value'].split('/')[-1] if k in b and k=='h' else b[k]['value'][:60] if k in b else '' for k in('h','l','a','b','d')])
        print('ql',i,len(r),flush=True); save()
    except Exception as e: print('ql',str(e)[:120],flush=True)
    time.sleep(10)
hq=[x[0]['id'] for v in D['ent'].values() for p in('P488','P1037','P1308') for x in v['c'].get(p,[]) if isinstance(x[0],dict) and x[0].get('id')]; D['hol']={}
hq=list(dict.fromkeys(hq))
for i in range(0,len(hq),50):
    for q,v in api('www.wikidata.org',action='wbgetentities',ids='|'.join(hq[i:i+50]),props='labels|claims',languages='en|fr|es|pt|de|mul').get('entities',{}).items(): D['hol'][q]=[{k:z['value'] for k,z in v.get('labels',{}).items()},'P570' in v.get('claims',{})]
for k,u in (('eurosai','https://www.eurosai.org/en/about-us/members/'),('eurosai2','https://www.eurosai.org/en/about-us/about-eurosai/members/'),('olacefs','https://olacefs.com/miembros/'),('olacefs2','https://olacefs.com/en/members/'),('pasai','https://www.pasai.org/members'),('pasai2','https://www.pasai.org/about-pasai'),('asosai','https://www.asosai.org/asosai/member'),('asosai2','https://www.asosai.org/'),('afrosai','https://afrosai-e.org.za/members/'),('afrosai2','https://afrosai.org/'),('carosai','https://carosai.org/members'),('aweb','http://www.aweb.org/eng/member/member01.do'),('aweb2','http://www.aweb.org/eng/main.do')):
    try: D['page'][k]=raw(u,limit=30).decode('utf8','replace'); print(k,len(D['page'][k]),flush=True)
    except Exception as e: print(k,str(e)[:80],flush=True)
gzip.open('probe/heads.json.gz','wt').write(json.dumps(D,ensure_ascii=False))
