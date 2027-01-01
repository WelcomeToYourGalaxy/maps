import unicodedata,json,re,time,gzip,html,threading,queue,ssl,urllib.request as ur,urllib.parse as up,urllib.robotparser as rp
UA='legislature-list-reader/1.0 (weekly public map build)'; D={'site':{},'ent':{},'find':{},'txt':{},'rev':[]}; N=json.load(open('probe/need3.json')); T0=time.time(); L=threading.Lock()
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
    K=[w for w in re.split(r'[^\w]+',unicodedata.normalize('NFKD',o.get('cand','')).encode('ascii','ignore').decode().lower()) if len(w)>3]
    F=lambda x: unicodedata.normalize('NFKD',x).encode('ascii','ignore').decode().lower()
    u=o['web'] if o['web'].startswith('http') else 'http://'+o['web']; out={'p':[]}
    try: ok=rob(u)
    except Exception: ok=lambda x:True
    def read(u):
        if not ok(u): out['p'].append([u,'robots']); return None
        try: v,h=one(u)
        except Exception as e: out['p'].append([u,'err '+str(e)[:70]]); return None
        ls=lines(h); keep=set()
        for i,x in enumerate(ls):
            if (TOP.search(x) and len(x)<400) or (K and len(x)<1500 and any(k in F(x) for k in K)): keep|=set(range(max(0,i-3),i+4))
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
        for t in sorted(C,key=lambda t:(-C[t],len(t)))[:8]:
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
    gzip.open('probe/lead3.json.gz','wt').write(s)
for t in W: t.join(max(1,2950-(time.time()-T0)))
save(); print('sites',len(D['site']),int(time.time()-T0),flush=True)
import os; os._exit(0)
