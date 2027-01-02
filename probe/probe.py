import unicodedata,json,re,time,gzip,html,threading,queue,ssl,urllib.request as ur,urllib.parse as up,urllib.robotparser as rp
import urllib,urllib.error
UA='legislature-list-reader/1.0 (weekly public map build)'; D={'site':{},'ent':{},'find':{},'txt':{},'rev':[]}; N=[]; T0=time.time(); L=threading.Lock()
def one(u,timeout=20,limit=25,acc='text/html,application/json,*/*',data=None):
    t=time.time(); r=ur.urlopen(ur.Request(u,data=data,headers={'User-Agent':UA,'Accept':acc}),timeout=timeout); b=b''
    while True:
        c=r.read1(65536)
        if not c: break
        b+=c
        if len(b)>9000000 or time.time()-t>limit: break
    m=re.search(r'charset=([\w-]+)',r.headers.get('Content-Type') or '') or re.search(rb'charset=["\']?([\w-]+)',b[:3000]); cs=m[1] if m else 'utf8'; cs=cs.decode() if isinstance(cs,bytes) else cs
    try: return r.geturl(),b.decode(cs,'replace')
    except LookupError: return r.geturl(),b.decode('utf8','replace')
def lines(h):
    h=re.sub(r'(?is)<(script|style|noscript|svg).*?</\1>','',h); h=re.sub(r'(?i)<img[^>]*?\balt="([^"]{6,90})"[^>]*>',r'\n[img] \1\n',h)
    h=re.sub(r'(?i)</?(b|strong|em|i|span|font|u|sup|small)\b[^>]*>',' ',h)
    return [x for x in (re.sub(r'\s+',' ',html.unescape(y)).strip() for y in re.split(r'<[^>]+>|\n',h)) if x]
TOP=re.compile(r"(?i)deputy|vice|whip|floor leader|(majority|minority|opposition|group|caucus|bloc) leader|leader of|vicepres|vizepr|fraktion|fraction|groupe|bloque|bancada|grupo|gruppo|capogrupp|líder|lider|talman|klub|poslansk|frakcij|frakc|фракц|заместител|заступник|зам\\.|نائب|رئيس|كتلة|başkanvekil|başkan|wakil ketua|fraksi|副|부의장|원내대표|รองประธาน|phó chủ tịch|председател|голова|kryetar|potpredsjed|potpredsed|podpredsed|místopřed|elnök|aseäees|priekšsēdētāj|pirminink|seniūn|vicemarsz|presidi|presidência|αντιπρόεδρο|נשיא|יו\"ר|სპიკერ|sekretar|secretar|fulltrú|forset|formann|presidium|præsid")
GO=re.compile(r"(?i)bureau|presidium|präsidium|presid|speaker|deputy|vice|mesa|directiva|junta|whip|leader|officers|office[- ]?(bearers|holders)|fraktion|fraction|faction|groupe|group|grup|bancada|bloque|lider|líder|parliamentary part|political part|talman|vedení|vedenie|klub|kluby|uprav|rukovod|руковод|фракц|президи|керівн|başkanlık|divan|هيئة|رئاسة|مكتب|كتل|pimpinan|fraksi|의장|교섭단체|役員|会派|lãnh đạo|lanh-dao|organi[sz]ation|structure|composi|who[- ]?s[- ]?who|vadov|frakcij|juhatus|fraktsio|forset|thingflokk|þingflokk|presidium|leadership|management|conferencia|conférence|gruppi|ufficio|birou|conducere|kryesia|grupe|kolegij|predsjed|predsed|skupine")
def rob(u):
    s=up.urlsplit(u); R=rp.RobotFileParser()
    try: R.parse(one('%s://%s/robots.txt'%(s.scheme,s.netloc),10,10)[1].splitlines())
    except Exception: return lambda x: True
    return lambda x: R.can_fetch(UA,x)


import urllib.error,io,pypdf,zipfile
J=json.load(open("probe/mjobs.json")); D={'u':{},'w':{}}; R={}
import subprocess,tempfile,os
CTX={}
def chain(host):
    # some sites forget to send the certificate between theirs and the trusted root: fetch the one their own certificate names, then check everything as usual
    pem=ssl.get_server_certificate((host,443),timeout=20); c=ssl.create_default_context()
    for _ in range(3):
        t=subprocess.run(['openssl','x509','-noout','-text'],input=pem,capture_output=True,text=True).stdout; m=re.search(r'CA Issuers - URI:(http\S+)',t)
        if not m: break
        b=ur.urlopen(ur.Request(m[1],headers={'User-Agent':UA}),timeout=20).read(); pem=b.decode() if b[:5]==b'-----' else ssl.DER_cert_to_PEM_cert(b)
        tt=subprocess.run(['openssl','x509','-noout','-subject','-issuer'],input=pem,capture_output=True,text=True).stdout.splitlines()
        if tt and tt[0].split('=',1)[1]==tt[1].split('=',1)[1]: break   # a root is never added: only the built-in list is trusted
        c.load_verify_locations(cadata=pem)
    return c
def raw(u,timeout=40,limit=90):
    t=time.time(); p=up.urlsplit(u); u=up.urlunsplit((p.scheme,p.netloc,up.quote(p.path,safe="/%:@'(),"),up.quote(p.query,safe='=&%'),''))
    for k in range(2):
        try:
            r=ur.urlopen(ur.Request(u,headers={'User-Agent':UA,'Accept':'*/*'}),timeout=timeout,context=CTX.get(p.netloc)); b=b''
            while True:
                c=r.read1(65536)
                if not c: break
                b+=c
                if len(b)>25000000 or time.time()-t>limit: break
            return r.geturl(),r.headers.get('Content-Type') or '',b
        except urllib.error.HTTPError as e:
            if e.code!=429 and e.code<500: raise
        except Exception as e:
            if 'unable to get local issuer' in str(e) and p.netloc not in CTX: CTX[p.netloc]=chain(p.netloc); time.sleep(3); continue
            if k: raise
        time.sleep(15)
    raise Exception('server error')
def text(ct,b,u):
    if b[:5]==b'%PDF-': return '\n'.join('[page]\n'+(p.extract_text(extraction_mode='layout') or '') for p in pypdf.PdfReader(io.BytesIO(b)).pages)
    if b[:2]==b'PK': return re.sub(r'<[^>]+>','',re.sub(r'</w:(p|tc)>','\n',zipfile.ZipFile(io.BytesIO(b)).read('word/document.xml').decode()))
    m=re.search(r'charset=([\w-]+)',ct); s=b.decode(m[1] if m else 'utf8','replace')
    if 'html' not in ct: return s
    links=sorted({a+' | '+re.sub(r'<[^>]+>|\s+',' ',t).strip()[:80] for a,t in re.findall(r'(?is)<a[^>]+href="([^"#]+)"[^>]*>(.*?)</a>',s) if re.search(r'(?i)deput|diput|member|membre|senat|sénat|mps?\b|نواب|أعضاء|شيوخ|list|composi',a+t)})
    return '\n'.join(lines(s))+'\n\n[links]\n'+'\n'.join(links[:150])
def grp(h,us):
    for iso,u in us:
        try:
            if h not in R: R[h]=rob(u)
            if not R[h](u): D['u'][u]=[iso,'robots']; continue
            g,ct,b=raw(u); D['u'][u]=[iso,'ok',g,text(ct,b,u)[:900000]]+([b.decode('utf8','replace')[:3000000]] if 'rep.et' in u or 'nass.gov' in u else [])
        except Exception as e: D['u'][u]=[iso,'ERR '+repr(e)[:160]]
        print(iso,u[:90],D['u'][u][1][:120],len(D['u'][u][-1]),flush=True); time.sleep(3)
H={}
for iso,u in J['u']: H.setdefault(up.urlsplit(u).netloc,[]).append((iso,u))
def wiki():
    for l,ts in J['w'].items():
        for i in range(0,len(ts),50):
            for k in range(4):
                try: d=json.loads(one('https://%s.wikipedia.org/w/api.php?'%l+up.urlencode(dict(action='query',prop='revisions',rvprop='content|timestamp',rvslots='main',titles='|'.join(ts[i:i+50]),redirects=1,format='json',formatversion=2)),40,60)[1]).get('query',{}); break
                except Exception as e: print(l,repr(e)[:80],flush=True); time.sleep(min(300,int(getattr(e,'headers',{}).get('Retry-After') or 0) or 30*(k+1))); d={}
            for p in d.get('pages',[]):
                if p.get('revisions'): r=p['revisions'][0]; D['w'][l+':'+p['title']]=[r['timestamp'][:10],r['slots']['main']['content']]; print(l,p['title'],r['timestamp'][:10],len(r['slots']['main']['content']),flush=True)
                else: print(l,'none',p['title'],flush=True)
            time.sleep(3)
def follow(iso,u,rx,depth=2,seen=None):
    seen=seen if seen is not None else set()
    try:
        g,ct,b=raw(u); s=b.decode('utf8','replace'); H=re.findall(r'(?is)<a[^>]+href="([^"#]+)"[^>]*>(.*?)</a>',s)
        D['u'].setdefault(u,[iso,'ok',g,text(ct,b,u)[:400000]]); print('F',iso,u[:110],len(H),flush=True)
        for a,t in H:
            a=up.urljoin(g,html.unescape(a))
            if re.search(rx,a+' '+re.sub(r'<[^>]+>|\s+',' ',t)) and a not in seen and len(seen)<14 and a.startswith('http') and not re.search(r'facebook|twitter|whatsapp|t\.me',a):
                seen.add(a); time.sleep(3)
                if re.search(r'(?i)\.pdf',a):
                    try: g2,c2,b2=raw(a); D['u'][a]=[iso,'ok',g2,text(c2,b2,a)[:900000]]; print('F pdf',a[:150],len(D['u'][a][3]),flush=True)
                    except Exception as e: print('F ERR',a[:120],repr(e)[:120],flush=True)
                elif depth>1: follow(iso,a,rx,depth-1,seen)
                else: D['u'][a]=[iso,'link',re.sub(r'<[^>]+>|\s+',' ',t)[:120]]
    except Exception as e: print('F ERR',u[:110],repr(e)[:140],flush=True)
def gitdata():
    import glob
    p=subprocess.run(['git','clone','-q','--depth','1','https://github.com/frectonz/rep.et','/tmp/rep'],capture_output=True,text=True); print('clone',p.returncode,p.stderr[:200],flush=True)
    for d,_,fs in os.walk('/tmp/rep'):
        if '/.git' in d: continue
        for f in fs:
            q=os.path.join(d,f); z=os.path.getsize(q)
            if z>15000 or re.search(r'(?i)licen|readme',f): print('G',q,z,flush=True)
            if re.search(r'\.(json|csv|tsv|toml|sql|ya?ml)$',f) and 15000<z<6000000 and 'lock' not in f: D['u']['git:'+q]=['ETH','ok',q,open(q,encoding='utf8',errors='replace').read()]

def mwi():
    b0='https://mec.org.mw/GEResults2025/results?tab=parliamentary'; ok=rob(b0)
    if not ok(b0): print('MWI robots'); return
    s=raw(b0)[2].decode('utf8','replace'); D['u'][b0]=['MWI','ok',b0,s[:1500000]]
    L2=sorted({up.urljoin(b0,html.unescape(a)) for a in re.findall(r'(https?://[^"\'\s<>]*constituency_id=\d+[^"\'\s<>]*|\?tab=parliamentary[^"\'\s<>]*constituency_id=\d+[^"\'\s<>]*)',s)})
    print('MWI links',len(L2),flush=True)
    for k,a in enumerate(L2):
        try: g,ct,b=raw(a); t=b.decode('utf8','replace'); D['u'][a]=['MWI','ok',g,'\n'.join(lines(t))[:20000]]; 
        except Exception as e: print('MWI',a[-60:],repr(e)[:80],flush=True)
        if k==0: D['u'][a].append(t[:200000])
        time.sleep(2)
    print('MWI done',flush=True)
def ocr():
    for iso,u in J['o']:
        try:
            if not rob(u)(u): print('ocr robots',u[:90]); continue
            b=raw(u)[2]; d=tempfile.mkdtemp(); open(d+'/a.pdf','wb').write(b); subprocess.run(['pdftoppm','-r','170','-gray','-png',d+'/a.pdf',d+'/p'],check=True); out=[]
            fs=sorted(os.listdir(d)); fs=[f for f in fs if f.endswith('.png')]; t0=time.time()
            for f in fs:
                if time.time()-t0>1100: print('ocr stopped at',f); break
                out.append('[page]\n'+subprocess.run(['tesseract',d+'/'+f,'-','-l','fra','--psm','6'],capture_output=True,text=True).stdout)
            D['u'][u]=[iso,'ok',u,'\n'.join(out)]; print('ocr',iso,len(fs),len(D['u'][u][3]),flush=True)
        except Exception as e: print('ocr ERR',u[:90],repr(e)[:160],flush=True)
T=[threading.Thread(target=mwi,daemon=True)]+[threading.Thread(target=ocr,daemon=True)]+[threading.Thread(target=grp,args=x,daemon=True) for x in H.items()]
for t in T: t.start()
for t in T: t.join(2600)
gzip.open('probe/m5.json.gz','wt').write(json.dumps(D,ensure_ascii=False))
