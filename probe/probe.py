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

for n,u in (('ia1','https://www.iaaca.net/about-iaaca/membership'),('ia2','https://iaaca.net/index.php/about-iaaca/membership'),('ia3','https://iaaca.net/en/about-iaaca/membership'),('ia0','https://iaaca.net/')): one(n,u)
print([x for x in re.findall(r'href="([^"]*)"',D.get('ia0','')+D.get('ia1','')) if 'member' in x][:10])
base='https://api.data.ipu.org/v1/parliaments?page%5Bsize%5D=100&page%5Bnumber%5D='
k={}
for p in (1,2):
    try:
        for r in json.loads(raw(base+str(p)))['data']:
            for a,v in r['attributes'].items():
                if re.search('(?i)librar|research|budget|site|analysis|secretar|structure|body|unit',a): k.setdefault(a,[]).append([r['id'],v])
            k.setdefault('_keys',sorted(r['attributes']))
    except Exception as e: print(e)
D['parl']=json.dumps(k); print({a:len(v) for a,v in k.items()})
for c in ('Brazil','Uganda'): one('bcn_'+c,'https://www.bcn.cl/wdlrsp/list?country='+c)
gzip.open('probe/offices4.json.gz','wt').write(json.dumps(D,ensure_ascii=False))
