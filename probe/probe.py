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


J=json.load(open('probe/jobs.json')); D={}
KW={'court':r'supreme court|chief justice|constitutional c|cour (supr|constit|de cass)|conseil (d.état|constitut)|corte (supr|constit)|tribunal (supr|const|super)|верховн\w* суд|конституц\w* суд|المحكمة|مجلس الدولة|court of (appeal|cass)|high court|cassation|supreme judicial|hooggerecht|high court',
'audit':r'audit|cour des comptes|comptroller|contralor|tribunal de contas|счетн\w* палат|ديوان|accounts chamber|inspection générale',
'election':r'elect\w* (comm|counc|auth|comit|trib)|commission[^.]{0,20}élect|ceni\b|cne\b|supervisor of elections|electoral|избират|الانتخابات|comiss\w+ .{0,15}eleiç',
'anticorruption':r'corrup|integrity comm|коррупц|الفساد|النزاهة|transparen',
'ombudsman':r'human rights (comm|counc|inst|cent|nat)|ombuds|droits de l.homme|derechos humanos|defensor|прав человека|حقوق الإنسان|control yuan',
'deputy':r'deputy (speaker|president|chair)|vice[- ]?(speaker|president)|vice-président|vicepresident|vice-presidente|вице-спикер|نائب رئيس|نائب الرئيس'}
HEAD=re.compile(r"(?i)president|chair|head|chief|director|auditor|commissioner|présiden|directeur|directrice|procur|presid|председател|رئيس|speaker|supervisor|ombuds|appoint|sworn|elected|nomm|élu|élue|elegid|designad|nombrad|назнач|избран|تعيين|انتخاب|спикер")
def gd(q,n=20):
    u='https://api.gdeltproject.org/api/v2/doc/doc?'+up.urlencode({'query':q,'mode':'ArtList','maxrecords':n,'format':'json','startdatetime':'20251001000000','enddatetime':'20270102000000','sort':'HybridRel'})
    for t in range(3):
        try: return json.loads(one(u,30,40)[1],strict=False).get('articles',[])
        except ValueError: return []
        except Exception as e:
            x=str(e); time.sleep(20 if '429' in x else 6)
    return None
R={}; RL=threading.Lock()
def allowed(u):
    h=up.urlsplit(u).netloc
    with RL: x=R.get(h)
    if x is None:
        x=rob(u)
        with RL: R[h]=x
    return x(u)
Q=queue.Queue()
def work():
    while 1:
        o,a=Q.get()
        try:
            if not allowed(a['url']): r='robots'
            else:
                h=one(a['url'],12,15)[1]; h=re.sub(r'(?i)</?(a|span|b|strong|em|i|font|sup|small|br)\b[^>]*>',' ',h); ls=[x for x in lines(h) if len(x)>60]; rx=re.compile('(?i)'+KW[o['k']]); r=[]
                for x in ls:
                    for s in re.split(r'(?<=[.!?؟])\s+(?=[^a-z])',x):
                        if rx.search(s) and HEAD.search(s) and len(s)>35 and s[:320] not in r: r.append(s[:320])
                r=r[:5]
        except Exception as e: r='err '+str(e)[:40]
        with L: D[o['i']]['a'].append([a.get('seendate','')[:8],a['title'][:160],a['url'],r])
        Q.task_done()
for _ in range(40): threading.Thread(target=work,daemon=True).start()
def save():
    with L: gzip.open('probe/gd.json.gz','wt').write(json.dumps(D,ensure_ascii=False))
bad=0
for n,o in enumerate(J):
    if time.time()-T0>3000: break
    A=gd(o['c']+' ('+' OR '.join(o['p'])+')'); time.sleep(5.2)
    D[o['i']]={'a':[],'n':None if A is None else len(A)}
    if A is None:
        bad+=1
        if bad>12 and bad>n*.6: print('gdelt refuses'); break
        continue
    seen=set(); k=0
    for a in A:
        t=re.sub(r'\W+','',a['title'].lower())[:50]
        if t in seen: continue
        seen.add(t); k+=1
        if k<=8: Q.put((o,a))
    if n%40==0: print(n,o['i'],len(A),int(time.time()-T0),flush=True); save()
t=time.time()
while Q.unfinished_tasks and time.time()-t<150: time.sleep(2)
save(); print('done',len(D),'empty',sum(1 for v in D.values() if not v['n']),'failed',bad,int(time.time()-T0),flush=True)
import os; os._exit(0)
