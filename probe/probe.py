import sys,json,re,time,gzip,io,urllib.request as ur,urllib.robotparser as rp,urllib.parse as up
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
def one(n,u,pdf=False):
    try:
        if not ok(u): print(n,'robots say no'); return
        b=raw(u)
        if pdf:
            import pypdf; D[n]='\n\f\n'.join(p.extract_text() for p in pypdf.PdfReader(io.BytesIO(b)).pages)
        else: D[n]=b.decode('utf8','replace')
        print(n,len(D[n]),flush=True)
    except Exception as e: print(n,str(e)[:150],flush=True)
    time.sleep(2)
def wp(l,t):
    try:
        q={'action':'query','prop':'revisions','rvprop':'content','rvslots':'main','titles':t,'redirects':1,'format':'json','formatversion':2}
        x=json.loads(raw('https://%s.wikipedia.org/w/api.php?%s'%(l,up.urlencode(q))))['query']['pages'][0]
        D['wp|%s|%s'%(l,t)]=x['revisions'][0]['slots']['main']['content']; print(t,len(D['wp|%s|%s'%(l,t)]),flush=True)
    except Exception as e: print(t,str(e)[:120],flush=True)
    time.sleep(2)
for l,t in [('en','Australian House of Representatives committees'),('en','Australian Senate committees'),('en','52nd National Assembly of Bulgaria'),('es','Comisiones de las Cortes Generales'),('en','List of committees of the Parliament of India'),('en','New Zealand House of Representatives committees'),('en','List of Philippine House of Representatives committees'),('en','List of Philippine Senate committees'),('ru','Комитеты Государственной думы IX созыва'),('ru','Комитеты Государственной думы VIII созыва'),('en','Parliamentary committees of Thailand'),('es','Comisiones de la Asamblea Nacional de Venezuela'),('en','Supreme audit institution'),('en','Election commission'),('en','Ombudsman'),('en','Ombudsmen by country'),('en','International Ombudsman Institute'),('en','International Organization of Supreme Audit Institutions'),('en','Association of World Election Bodies'),('en','African Organisation of Supreme Audit Institutions'),('fr','Commission électorale'),('fr','Médiateur (institution)'),('fr','Cour des comptes'),('es','Defensor del Pueblo'),('es','Entidad fiscalizadora superior')]: wp(l,t)
OI=json.load(gzip.open('probe/offices.json.gz','rt'))['idea']
ids=sorted(set(re.findall(r'country\?country=(\d+)[^"]*"[^>]*>\s*([^<]+)',OI)),key=lambda x:x[1])
base='https://www.idea.int/data-tools/data/country?country=%s&database_theme=308'
if ok(base%ids[0][0]):
    bad=0
    for i,(c,n) in enumerate(ids):
        try: h=raw(base%c).decode('utf8','replace')
        except Exception as e:
            print(n,str(e)[:80],flush=True); bad+=1
            if bad>5: break
            continue
        t=re.sub(r'(?s)<(script|style|header|nav|footer).*?</\1>','',h); D['idea|%s|%s'%(c,n.strip())]=re.sub(r'\s*\n\s*','\n',re.sub(r'<[^>]+>','\n',t))
        if i==2 and not any('ommission' in v or 'inistry' in v for k,v in D.items() if k.startswith('idea|')): print('no names there'); break
        time.sleep(3)
else: print('idea: robots say no')
print(len(D)); gzip.open('probe/offices2.json.gz','wt').write(json.dumps(D,ensure_ascii=False))
