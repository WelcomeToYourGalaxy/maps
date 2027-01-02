import unicodedata,json,re,time,gzip,html,threading,queue,ssl,urllib.request as ur,urllib.parse as up,urllib.robotparser as rp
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


J=json.load(open("probe/jobs.json")); D={}
KW={'court':r'supreme court|chief justice|constitutional c|cour (supr|constit|de cass)|conseil (d.état|constitut)|corte (supr|constit)|tribunal (supr|const|super)|верховн\w* суд|конституц\w* суд|المحكمة|مجلس الدولة|court of (appeal|cass)|high court|cassation|supreme judicial|hooggerecht|high court',
'audit':r'audit|cour des comptes|comptroller|contralor|tribunal de contas|счетн\w* палат|ديوان|accounts chamber|inspection générale',
'election':r'elect\w* (comm|counc|auth|comit|trib)|commission[^.]{0,20}élect|ceni\b|cne\b|supervisor of elections|electoral|избират|الانتخابات|comiss\w+ .{0,15}eleiç',
'anticorruption':r'corrup|integrity comm|коррупц|الفساد|النزاهة|transparen',
'ombudsman':r'human rights (comm|counc|inst|cent|nat)|ombuds|droits de l.homme|derechos humanos|defensor|прав человека|حقوق الإنسان|control yuan',
'deputy':r'deputy (speaker|president|chair)|vice[- ]?(speaker|president)|vice-président|vicepresident|vice-presidente|вице-спикер|نائب رئيس|نائب الرئيس'}
HEAD=re.compile(r"(?i)president|chair|head|chief|director|auditor|commissioner|présiden|directeur|directrice|procur|presid|председател|رئيس|speaker|supervisor|ombuds|appoint|sworn|elected|nomm|élu|élue|elegid|designad|nombrad|назнач|избран|تعيين|انتخاب|спикер")

W=json.load(open('probe/cn.json'))   # iso -> {lang: [titles]}
def api(lang,**q):
    for t in range(4):
        try: return json.loads(one('https://%s.wikipedia.org/w/api.php?'%lang+up.urlencode({**q,'format':'json','formatversion':2}),40,60)[1])
        except Exception as e: print(lang,str(e)[:60],flush=True); time.sleep(20*(t+1))
    return {}
def plain(s):
    s=re.sub(r'(?is)<!--.*?-->|<ref[^>]*/>|<ref.*?</ref>','',s)
    for _ in range(4): s=re.sub(r'\{\{[^{}]*\}\}',' ',s)
    s=re.sub(r'\[\[(?:[^\]|]*\|)?([^\]]*)\]\]',r'\1',s); return re.sub(r"'{2,}",'',s)
want={}
for iso,x in W.items():
    for l,ts in x.items():
        for t in ts: want.setdefault(l,{}).setdefault(t,set()).add(iso)
kinds={}
for o in J: k,iso,_=o['i'].split('|',2); kinds.setdefault(iso,set()).add(k)
for l,T in want.items():
    ks=sorted(T)
    for i in range(0,len(ks),25):
        d=api(l,action='query',prop='revisions',rvprop='content|timestamp',rvslots='main',titles='|'.join(ks[i:i+25]),redirects=1).get('query',{}); time.sleep(1.5)
        to={x['from']:x['to'] for x in d.get('normalized',[])+d.get('redirects',[])}; P={p['title']:p['revisions'][0] for p in d.get('pages',[]) if p.get('revisions')}
        for t in ks[i:i+25]:
            u=to.get(t,t); u=to.get(u,u)
            if u not in P: continue
            r=P[u]; raw_=r['slots']['main']['content']; txt=plain(raw_); ed=r['timestamp'][:10]; year=re.search(r'20(2[4-7])',t)
            for iso in T[t]:
                for k in kinds.get(iso,()):
                    rx=re.compile('(?i)'+KW[k]); out=[]
                    for x in re.split(r'\n|(?<=[.!?])\s+(?=[A-ZÀ-Ý])',txt):
                        if 30<len(x)<700 and rx.search(x) and HEAD.search(x): out.append(x.strip()[:330])
                    if out: D.setdefault(iso,{}).setdefault(k,[]).append([l,t,ed,out[:14]])
    print(l,len(ks),len(D),int(time.time()-T0),flush=True)
gzip.open('probe/wy.json.gz','wt').write(json.dumps(D,ensure_ascii=False))
