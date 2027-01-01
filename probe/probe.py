import signal,sys,json,re,time,gzip,io,urllib.request as ur,urllib.robotparser as rp,urllib.parse as up
UA='legislature-list-reader/1.0 (weekly public map build)'; D={}
def raw(u):
    for i in range(3):
        try: return ur.urlopen(ur.Request(u,headers={'User-Agent':UA,'Accept':'text/html,application/json,*/*'}),timeout=60).read()
        except Exception as e:
            er=e; w=(getattr(e,'headers',None) or {}).get('Retry-After') or ''; time.sleep(min(90,int(w) if w.isdigit() else 8))
            if getattr(e,'code',0) in(403,404): break
    raise er
def ok(u):
    R=rp.RobotFileParser(); s=up.urlsplit(u)
    try: R.parse(raw('https://%s/robots.txt'%s.netloc).decode('utf8','replace').splitlines())
    except Exception: return True
    return R.can_fetch(UA,u)
class Late(BaseException): pass
def boom(*a): raise Late('took too long')
signal.signal(signal.SIGALRM,boom)
def one(n,u,pdf=False):
    signal.alarm(60)
    try:
        if not ok(u): print(n,'robots say no'); return
        b=raw(u)
        if pdf:
            import pypdf; D[n]='\n\f\n'.join(p.extract_text() for p in pypdf.PdfReader(io.BytesIO(b)).pages)
        else: D[n]=b.decode('utf8','replace')
        print(n,len(D[n]),flush=True)
    except (Exception,Late) as e: print(n,str(e)[:150],flush=True)
    signal.alarm(0); time.sleep(2)
def wp(l,t):
    try:
        q={'action':'query','prop':'revisions','rvprop':'content','rvslots':'main','titles':t,'redirects':1,'format':'json','formatversion':2}
        x=json.loads(raw('https://%s.wikipedia.org/w/api.php?%s'%(l,up.urlencode(q))))['query']['pages'][0]
        D['wp|%s|%s'%(l,t)]=x['revisions'][0]['slots']['main']['content']; print(t,len(D['wp|%s|%s'%(l,t)]),flush=True)
    except Exception as e: print(t,str(e)[:120],flush=True)
    time.sleep(2)

def api(l,**q):
    q.update(format='json',formatversion=2); h='www.wikidata.org' if l=='wd' else l+'.wikipedia.org'
    time.sleep(1); return json.loads(raw('https://%s/w/api.php?%s'%(h,up.urlencode(q))))
def cat(l,t,depth=1,seen=None):
    seen=seen if seen is not None else set(); out={}
    if t in seen: return out
    seen.add(t); c={}
    while 1:
        r=api(l,action='query',generator='categorymembers',gcmtitle=t,gcmlimit=500,prop='pageprops',ppprop='wikibase_item',**c)
        for p in r.get('query',{}).get('pages',[]):
            if p['ns']==0 and p.get('pageprops'): out[p['pageprops']['wikibase_item']]=[p['title'],t]
            elif p['ns']==14 and depth: 
                for k,v in cat(l,p['title'],depth-1,seen).items(): out.setdefault(k,v)
        if 'continue' not in r: break
        c=r['continue']
    return out
for k,l,t,d in [('aca','en','Category:Anti-corruption agencies',1),('lib','en','Category:Legislative libraries',1),('lib2','en','Category:Parliamentary libraries',1),('fis','en','Category:Fiscal councils',1),('pbo','en','Category:Parliamentary budget offices',1),('sup','en','Category:National supreme courts',1),('con','en','Category:Constitutional courts',1),('aca_fr','fr','Catégorie:Organisme de lutte contre la corruption',1),('lib_fr','fr','Catégorie:Bibliothèque parlementaire',1),('lib_de','de','Kategorie:Parlamentsbibliothek',1),('aca_es','es','Categoría:Organizaciones contra la corrupción',1),('ipi','en','Category:Parliamentary assemblies',1),('ipi2','en','Category:Supranational legislatures',0),('eth','en','Category:Ethics commissions',1)]:
    try: D['cat|'+k]=cat(l,t,d); print(k,len(D['cat|'+k]),flush=True)
    except BaseException as e: print(k,str(e)[:100],flush=True)
ids=sorted({q for k in D if k.startswith('cat|') for q in D[k]}); print(len(ids)); W={}
for i in range(0,len(ids),50):
    try: r=api('wd',action='wbgetentities',ids='|'.join(ids[i:i+50]),props='labels|descriptions|claims',languages='en|fr|es|de|mul')
    except Exception as e: print(e); continue
    for q,v in r.get('entities',{}).items():
        W[q]={'l':{a:b['value'] for a,b in v.get('labels',{}).items()},'d':(v.get('descriptions',{}).get('en')or{}).get('value',''),'c':{p:[(c['mainsnak'].get('datavalue')or{}).get('value') for c in v.get('claims',{}).get(p,[])] for p in('P17','P31','P576','P856','P625','P159','P1001','P1366','P361','P131') if p in v.get('claims',{})}}
D['wd']=W; print(len(W))
for n,u in (('uncac','https://unodc.org/compauth_uncac/en/index.html'),('uncac2','https://www.unodc.org/compauth_uncac/en/index.html')): one(n,u)
print([x for x in re.findall(r'(?:href|src)="([^"]*)"',D.get('uncac','')+D.get('uncac2','')) if 'compauth' in x or '.js' in x][:40])
for c in re.findall(r'list\?country=([^"]+)"',json.load(gzip.open('probe/offices3.json.gz','rt'))['bcn_inst']):
    u='https://www.bcn.cl/wdlrsp/list?country='+up.quote(c.replace('&amp;','&')); one('bcn|'+c,u)
for x in sorted({x for k in D if k.startswith('bcn|') for x in re.findall(r'view_institution\?id_register=(\d+)',D[k])}): one('bcni|'+x,'https://www.bcn.cl/wdlrsp/view_institution?id_register='+x)
gzip.open('probe/offices5.json.gz','wt').write(json.dumps(D,ensure_ascii=False))
