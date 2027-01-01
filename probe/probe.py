import unicodedata,json,re,time,gzip,html,threading,queue,ssl,urllib.request as ur,urllib.parse as up,urllib.robotparser as rp
UA='legislature-list-reader/1.0 (weekly public map build)'; D={'site':{},'ent':{},'find':{},'txt':{},'rev':[]}; N=json.load(open('probe/ho.json')); T0=time.time(); L=threading.Lock()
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
TOP=re.compile(r"(?i)deputy|vice|whip|floor leader|(majority|minority|opposition|group|caucus|bloc) leader|leader of|vicepres|vizepr|fraktion|fraction|groupe|bloque|bancada|grupo|gruppo|capogrupp|líder|lider|talman|klub|poslansk|frakcij|frakc|фракц|заместител|заступник|зам\\.|نائب|رئيس|كتلة|başkanvekil|başkan|wakil ketua|fraksi|副|부의장|원내대표|รองประธาน|phó chủ tịch|председател|голова|kryetar|potpredsjed|potpredsed|podpredsed|místopřed|elnök|aseäees|priekšsēdētāj|pirminink|seniūn|vicemarsz|presidi|presidência|αντιπρόεδρο|נשיא|יו\"ר|სპიკერ|sekretar|secretar|fulltrú|forset|formann|presidium|præsid")
GO=re.compile(r"(?i)bureau|presidium|präsidium|presid|speaker|deputy|vice|mesa|directiva|junta|whip|leader|officers|office[- ]?(bearers|holders)|fraktion|fraction|faction|groupe|group|grup|bancada|bloque|lider|líder|parliamentary part|political part|talman|vedení|vedenie|klub|kluby|uprav|rukovod|руковод|фракц|президи|керівн|başkanlık|divan|هيئة|رئاسة|مكتب|كتل|pimpinan|fraksi|의장|교섭단체|役員|会派|lãnh đạo|lanh-dao|organi[sz]ation|structure|composi|who[- ]?s[- ]?who|vadov|frakcij|juhatus|fraktsio|forset|thingflokk|þingflokk|presidium|leadership|management|conferencia|conférence|gruppi|ufficio|birou|conducere|kryesia|grupe|kolegij|predsjed|predsed|skupine")
def rob(u):
    s=up.urlsplit(u); R=rp.RobotFileParser()
    try: R.parse(one('%s://%s/robots.txt'%(s.scheme,s.netloc),10,10)[1].splitlines())
    except Exception: return lambda x: True
    return lambda x: R.can_fetch(UA,x)
def site(o):
    K=[] and [w for w in re.split(r'[^\w]+',unicodedata.normalize('NFKD',o.get('cand','')).encode('ascii','ignore').decode().lower()) if len(w)>3]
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
        out['p'].append([v,[[i,ls[i][:300]] for i in sorted(keep)][:260]]); return v,h
    r=read(u)
    if r:
        v,h=r; C={}; base=up.urlsplit(v).netloc.replace('www.','')
        for m in re.finditer(r'(?is)<a\b[^>]*?href=["\']([^"\'#]+)["\'][^>]*>(.*?)</a>',h):
            try: t=up.urljoin(v,html.unescape(m[1]).strip()); s=up.urlsplit(t)
            except ValueError: continue
            a=' '.join(lines(m[2]))[:80]
            if s.scheme not in('http','https') or s.netloc.replace('www.','')!=base or re.search(r'(?i)\.(pdf|docx?|jpe?g|png|zip|xlsx?)$',s.path) or t.rstrip('/')==v.rstrip('/'): continue
            sc=0; x=a+' '+up.unquote(s.path)
            for rx,w in((r'(?i)bureau|presidium|präsidium|vice|deputy|whip|mesa[- ]?directiva|mesa\b|fraktion|fraction|faction|groupe|group|bancada|bloque|lider|líder|leader|frakc|фракц|президи|pimpinan|fraksi|başkanlık|kluby|klub|presidência|役員|会派|의장단|교섭|هيئة|كتل',5),(r'(?i)speaker|officers|leadership|presid|organi[sz]ation|structure',3),(GO.pattern,1)):
                if re.search(rx,x): sc+=w
            if re.search(r'(?i)news|press|event|20[12]\d|tender|vacanc|job|speech|noticia|actualit|novost|article|login|faq|election-results',x): sc-=5
            if sc>0 and len(a)<70: C[t]=max(C.get(t,0),sc)
        for t in sorted(C,key=lambda t:(-C[t],len(t)))[:8]:
            if time.time()-T0>2700: break
            time.sleep(1); read(t)
    with L: D['site'][str(o['id'])]=out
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
    gzip.open('probe/ho1.json.gz','wt').write(s)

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
PRE='PREFIX wd: <http://www.wikidata.org/entity/> PREFIX p: <http://www.wikidata.org/prop/> PREFIX ps: <http://www.wikidata.org/prop/statement/> PREFIX pq: <http://www.wikidata.org/prop/qualifier/> PREFIX wdt: <http://www.wikidata.org/prop/direct/> PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#> PREFIX xsd: <http://www.w3.org/2001/XMLSchema#> '
t2q={}; TT=sorted({o['t'] for o in N if o['t']})
for i in range(0,len(TT),50):
    d=api('en.wikipedia.org',action='query',prop='pageprops',ppprop='wikibase_item',titles='|'.join(TT[i:i+50]),redirects=1).get('query',{}); m={r['from']:r['to'] for r in d.get('normalized',[])+d.get('redirects',[])}; pq={x['title']:x.get('pageprops',{}).get('wikibase_item','') for x in d.get('pages',[])}
    for t in TT[i:i+50]: u=m.get(t,t); u=m.get(u,u); t2q[t]=pq.get(u,'')
for o in N: o['q']=t2q.get(o['t']) or o['q']
D['q']={o['id']:o['q'] for o in N}; print('q',sum(bool(o['q']) for o in N),flush=True)
ids=sorted({o['q'] for o in N if o['q']})
for i in range(0,len(ids),60):
    v=' '.join('wd:'+x for x in ids[i:i+60])
    for q in('SELECT DISTINCT ?o ?pos ?pl ?h ?l ?a ?b WHERE { VALUES ?o { %s } ?pos wdt:P361|wdt:P2389|wdt:P1001|wdt:P642 ?o . ?h p:P39 ?s . ?s ps:P39 ?pos . ?s pq:P580 ?a . FILTER(YEAR(?a) >= 2021) OPTIONAL { ?s pq:P582 ?b } OPTIONAL { ?h rdfs:label ?l . FILTER(LANG(?l)="en") } OPTIONAL { ?pos rdfs:label ?pl . FILTER(LANG(?pl)="en") } }'%v,
             'SELECT DISTINCT ?o ?pos ?pl ?h ?l ?a ?b WHERE { VALUES ?o { %s } VALUES ?pr { wdt:P361 wdt:P749 wdt:P1269 } ?g ?pr ?o . ?g p:P488 ?s . ?s ps:P488 ?h . BIND(?g AS ?pos) OPTIONAL { ?s pq:P580 ?a } OPTIONAL { ?s pq:P582 ?b } OPTIONAL { ?h rdfs:label ?l . FILTER(LANG(?l)="en") } OPTIONAL { ?g rdfs:label ?pl . FILTER(LANG(?pl)="en") } }'%v):
        try:
            r=json.loads(raw('https://qlever.dev/api/wikidata?'+up.urlencode({'query':PRE+q}),acc='application/sparql-results+json'))['results']['bindings']
            D['rev']+=[[b[k]['value'].split('/')[-1] if k in b and k in('o','pos','h') else b[k]['value'][:90] if k in b else '' for k in('o','pos','pl','h','l','a','b')] for b in r]; print('ql',i,len(r),flush=True)
        except Exception as e: print('ql',str(e)[:120],flush=True)
        time.sleep(12)
save()
M=[o for o in N if o['q']]; by={}
for i in range(0,len(M),50):
    for q,v in api('www.wikidata.org',action='wbgetentities',ids='|'.join(o['q'] for o in M[i:i+50]),props='sitelinks').get('entities',{}).items():
        for k,z in v.get('sitelinks',{}).items():
            if k.endswith('wiki') and k[:-4] in 'en es fr pt de it ru ar uk pl ro cs sk sl sr hr bg mk sq el tr fa he ka hy az uz ky tg kk id ms vi th ko ja zh nl sv no da fi is et lv lt hu ca mn sw km lo my ne si bn dz'.split(): by.setdefault(k[:-4],{})[z['title']]=q
for l in by:
    T=list(by[l])
    for i in range(0,len(T),20):
        for p in api(l+'.wikipedia.org',action='query',prop='revisions|pageprops',ppprop='wikibase_item',rvprop='content|timestamp',rvslots='main',titles='|'.join(T[i:i+20]),redirects=1).get('query',{}).get('pages',[]):
            try: c=p['revisions'][0]['slots']['main']['content']
            except Exception: continue
            ls=c.split('\n'); keep=set()
            for j,x in enumerate(ls):
                if j<70 or (TOP.search(x) and len(x)<700): keep|=set(range(max(0,j-1),j+4))
            D['txt'][l+'|'+p['title']]={'q':p.get('pageprops',{}).get('wikibase_item',''),'t':'\n'.join('%d\t%s'%(j,ls[j][:500]) for j in sorted(keep) if j<len(ls))[:24000],'d':p['revisions'][0]['timestamp'][:10]}
    if time.time()-T0>2700: break
print('txt',len(D['txt']),int(time.time()-T0),flush=True); save()
OPEN="""https://dadosabertos.camara.leg.br/api/v2/legislaturas/57/mesa
https://dadosabertos.camara.leg.br/api/v2/legislaturas/57/lideres
https://dadosabertos.camara.leg.br/api/v2/legislaturas/58/mesa
https://legis.senado.leg.br/dadosabertos/composicao/mesaSF.json
https://legis.senado.leg.br/dadosabertos/composicao/lideranca.json
https://api.sejm.gov.pl/sejm/term10/clubs
https://data.stortinget.no/eksport/presidentskapet?format=json
https://data.stortinget.no/eksport/stortingsperioder?format=json
https://members-api.parliament.uk/api/Posts/GovernmentPosts
https://members-api.parliament.uk/api/Posts/OppositionPosts
https://members-api.parliament.uk/api/Posts/SpeakerAndDeputies/2027-01-01
https://www.ourcommons.ca/Members/en/party-leaders
https://www.ourcommons.ca/members/en/house-officers
https://www.ourcommons.ca/Parliamentarians/en/officers
https://unitedstates.github.io/congress-legislators/legislators-current.json
https://data.riksdagen.se/personlista/?utformat=json&rdlstatus=tjanst
https://apps.lrs.lt/sip/p2b.ad_seimo_frakcijos
https://apps.lrs.lt/sip/p2b.ad_seimo_nariai
https://api.riigikogu.ee/api/factions
https://api.riigikogu.ee/api/plenary-members
https://www.althingi.is/altext/xml/thingflokkar/
https://www.althingi.is/altext/xml/thingmenn/
https://knesset.gov.il/Odata/ParliamentInfo.svc/KNS_Position?$format=json
https://knesset.gov.il/Odata/ParliamentInfo.svc/KNS_PersonToPosition?$format=json&$filter=IsCurrent%20eq%20true&$top=100
https://data.oireachtas.ie/v1/members?date_start=2026-12-01&limit=300
https://opendata.congreso.cl/wscamaradiputados.asmx
https://avoindata.eduskunta.fi/api/v1/tables/
https://ws-old.parlament.ch/factions?format=json
https://ws-old.parlament.ch/councillors/basicdetails?format=json
https://data.assemblee-nationale.fr/acteurs/deputes-en-exercice
https://data.assemblee-nationale.fr/static/openData/repository/17/amo/deputes_actifs_mandats_actifs_organes/AMO10_deputes_actifs_mandats_actifs_organes.json.zip
https://data.senat.fr/data/senateurs/ODSEN_BUR.json
https://data.senat.fr/data/senateurs/ODSEN_GENERAL.json
https://www.bundestag.de/parlament/praesidium
https://www.psp.cz/sqw/organy.sqw
https://data.gov.ua/dataset
https://data.rada.gov.ua/open/data/mps
https://www.aph.gov.au/Senators_and_Members/Members/Members_Leadership
https://www.aph.gov.au/About_Parliament/Parliamentary_Departments/Parliamentary_Library/Research/Parliamentary_Handbook/Current_Parliamentarians/Party_leadership
https://www.congreso.es/es/mesa
https://www.camara.it/leg19/46
https://www.senato.it/composizione/il-consiglio-di-presidenza/composizione
https://www.sejm.gov.pl/Sejm10.nsf/page.xsp/prezydium
https://www.shugiin.go.jp/internet/itdb_annai.nsf/html/statics/syu/yakuin_eng.htm
https://www.sangiin.go.jp/eng/member/index.htm
https://www.sansad.in/api_ls/member/presidingOfficers?locale=en
https://sansad.in/ls/presiding-officer/deputy-speaker
https://congress.gov.ph/leadership/
https://senate.gov.ph/senators/leadership""".split('\n')
D['open']={}
for u in OPEN:
    try: v,h=one(u,40,60); D['open'][u]=h[:200000] if not h.lstrip().startswith('<!') else '\n'.join(lines(h))[:30000]; print(len(h),u,flush=True)
    except Exception as e: D['open'][u]='ERR '+str(e)[:100]; print('ERR',u,str(e)[:80],flush=True)
    time.sleep(1)
for t in W: t.join(max(1,2950-(time.time()-T0)))
save(); print('sites',len(D['site']),int(time.time()-T0),flush=True)
import os; os._exit(0)
