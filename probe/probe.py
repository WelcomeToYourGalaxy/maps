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

U="""https://www.bundestag.de/parlament/fraktionen/cducsu
https://www.bundestag.de/parlament/fraktionen
https://www.bundesrat.de/DE/bundesrat/praesidium/praesidium-node.html
https://www.camera.it/leg19/46
https://www.camera.it/leg19/217
https://www.camera.it/leg19/28
https://www.senato.it/composizione/gruppi-parlamentari
https://www.senato.it/leg/19/BGT/Schede/Gruppi/Grp.htm
https://www.senato.it/composizione/il-presidente-e-il-consiglio-di-presidenza
https://www.congreso.es/es/grupos/composicion-en-la-legislatura
https://www.congreso.es/es/junta-de-portavoces
https://www.congreso.es/es/organos/composicion-en-la-legislatura
https://www.senado.es/web/composicionorganizacion/gruposparlamentarios/index.html
https://www.senado.es/web/composicionorganizacion/organossenado/juntaportavoces/index.html
https://www.assemblee-nationale.fr/dyn/les-groupes-politiques
https://www2.assemblee-nationale.fr/17/les-groupes-politiques
https://www2.assemblee-nationale.fr/17/le-bureau-de-l-assemblee-nationale
https://www.assemblee-nationale.fr/dyn/17/organes/conference-des-presidents
https://www.senat.fr/vos-senateurs/groupes-politiques.html
https://www.senat.fr/vos-senateurs/organisation-interne/conference-des-presidents.html
https://gegevensmagazijn.tweedekamer.nl/OData/v4/2.0/FractieZetelPersoon?$filter=Verwijderd%20eq%20false%20and%20TotEnMet%20eq%20null%20and%20Functie%20ne%20'Lid'&$expand=Persoon,FractieZetel($expand=Fractie)
https://www.tweedekamer.nl/kamerleden-en-commissies/presidium
https://www.eerstekamer.nl/fracties
https://www.eerstekamer.nl/fractievoorzitters
https://www.eerstekamer.nl/college_van_voorzitter_en
https://www.dekamer.be/kvvcr/showpage.cfm?section=/depute&language=nl&cfm=/site/wwwcfm/depute/cvlist54.cfm?sorttype=group
https://www.lachambre.be/kvvcr/showpage.cfm?section=/none&language=fr&cfm=/site/wwwcfm/rajoe/presidence.cfm
https://www.lachambre.be/kvvcr/showpage.cfm?section=/organisation&language=fr
https://www.parlament.gv.at/verstehen/das-hohe-haus/parlamentarische-klubs/
https://www.parlament.gv.at/recherchieren/personen/nationalrat/praesidium
https://www.parlament.gv.at/recherchieren/personen/bundesrat/praesidium
https://www.psp.cz/sqw/snem.sqw?o=10
https://www.psp.cz/sqw/organy2.sqw?k=1
https://www.psp.cz/eknih/cdrom/opendata/index.htm
https://www.senat.cz/organy/index.php?lng=cz&O=15
https://www.senat.cz/senatori/index.php?lng=cz&par_2=2
https://www.nrsr.sk/web/default.aspx?sid=poslanci/kluby/zoznam
https://www.nrsr.sk/web/?sid=poslanci/kluby
https://www.senat.gov.pl/sklad/kluby-i-kolo/
https://www.senat.gov.pl/sklad/prezydium-senatu/
https://www.parlamento.pt/DeputadoGP/Paginas/GruposParlamentares.aspx
https://www.parlamento.pt/sites/com/Paginas/default.aspx
https://www.parlamento.pt/Parlamento/Paginas/Conferencia-Lideres.aspx
https://www.parlamento.pt/Parlamento/Paginas/mesa-da-assembleia.aspx
https://www.cdep.ro/pls/parlam/structura2015.gp?idl=1
https://www.cdep.ro/pls/parlam/structura2015.bp?idl=1
https://www.senat.ro/ComponentaGrupuri.aspx
https://www.senat.ro/componentabiroupermanent.aspx
https://www.parliament.bg/api/v1/coll-list/bg/2
https://www.parliament.bg/en/parliamentarygroups
http://www.parlament.gov.rs/narodna-skupstina-/sastav/poslanicke-grupe.910.html
https://www.parlament.gov.rs/national-assembly/composition/parliamentary-groups.912.html
https://www.skupstina.me/me/poslanici/poslanicki-klubovi
https://www.parlament.md/en/parliamentary-factions
https://www.parlament.md/StructuraParlamentului/Fractiuniparlamentare/tabid/83/language/ro-RO/Default.aspx
https://www.saeima.lv/en/about-saeima/parliamentary-groups
https://www.saeima.lv/lv/par-saeimu/prezidijs
https://www.saeima.lv/lv/par-saeimu/frakcijas
https://www.riigikogu.ee/riigikogu/fraktsioonid/
https://www.riigikogu.ee/en/parliament-of-estonia/factions/
https://www.chd.lu/fr/groupes
https://www.chd.lu/fr/groupes-politiques
https://w1.c1.rada.gov.ua/pls/site2/p_fractions
http://w1.c1.rada.gov.ua/pls/site2/p_fractions
http://duma.gov.ru/duma/factions/
http://duma.gov.ru/duma/factions/72100024/
http://council.gov.ru/structure/council/
https://www.sangiin.go.jp/japanese/joho1/kousei/giin/221/kaiha.htm
https://www.sangiin.go.jp/japanese/aramashi/yakuin.html
https://www.shugiin.go.jp/internet/itdb_annai.nsf/html/statics/syu/yakuin.htm
https://www.ft.dk/da/medlemmer/gruppeformaend
https://www.ft.dk/da/partier
https://www.ft.dk/da/organisation/praesidium
https://www.stortinget.no/no/Representanter-og-komiteer/Partiene/
https://www.stortinget.no/no/Representanter-og-komiteer/Partiene/Partienes-gruppestyrer/
https://www.eduskunta.fi/EN/kansanedustajat/eduskuntaryhmat/Pages/default.aspx
https://parliament.ge/en/parliament/factions
https://parliament.ge/en/parliament-members/leaders
https://web.diputados.gob.mx/inicio/mesaDirectiva
https://web.diputados.gob.mx/inicio/juntaCoordinacionPolitica
https://www.chambredesrepresentants.ma/fr/groupes-et-groupements-parlementaires
https://www.chambredesrepresentants.ma/fr/bureau
https://www.chambredesconseillers.ma/ar/تركيبة-مكتب-مجلس-المستشارين
https://www.assnat.ci/?-vice-presidence-
https://www.assnat.cm/index.php/fr/bureau
https://www.assemblee-nationale.sn/bureau
https://www.apn.dz/
https://www.majliselouma.dz/
https://www.parlamento.mz/
https://www.asamblea.gob.ni/junta-directiva/
https://www.asambleanacional.gob.ec/es/contenido/jefes-de-bancada
https://www.asamblea.go.cr/Diputados/SitePages/Inicio.aspx
https://www.asamblea.go.cr/p/jefaturas_fraccion.aspx
https://www.congreso.gob.pe/GruposParlamentarios/
https://www.dz-rs.si/wps/portal/en/Home/dz/predsednik
https://www.parl.na/
https://www.parliament.go.tz/
https://www.parlzim.gov.zw/
https://www.parliament.gov.sg/mps/leadership
https://www.house.gov/leadership
https://www.senate.gov/senators/leadership.htm
https://www.oireachtas.ie/en/members/office-holders/
https://www.parliament.al/kryesia
https://www.sobranie.mk/koordinatori-na-prateni-ki-grupi.nspx
https://www.althingi.is/thingmenn/thingflokkar/
https://www.althingi.is/thingmenn/forsaetisnefnd/
https://www.parliament.cy/en/composition/parliamentary-groups
https://house.mn/
https://parliament.am/deputies.php?lang=eng&sel=factions
http://www.parliament.am/factions.php?lang=eng
https://www.camara.gov.co/mesa-directiva
https://www.senado.gov.co/index.php/el-senado/mesa-directiva
https://www.asamblea.gob.sv/asamblea/grupos-parlamentarios
https://www.asamblea.gob.pa/
https://www.congreso.gob.gt/bloques_legislativos
https://www.congreso.gob.gt/junta_directiva
https://www.congresonacional.hn/
https://www.asambleanacional.gob.ve/diputados
https://www.parlamento.tl/
https://www.hluttaw.mm/
https://www.nationalassembly.gov.la/
https://www.parliament.gov.rw/chamber-of-deputies
https://senat.cd/
https://www.assemblee-nationale.cd/""".split('\n')
D={}
RX=re.compile(r"(?i)group|grup|klub|frac\w|frak|фракц|bureau|presid|mesa|bancada|bloque|portavo|vice|talman|whip|leader|líder|biro|kaiha|会派|役員|هيئة|مكتب")
H={}
for u in U: H.setdefault(up.urlsplit(u).netloc,[]).append(u)
def asc(u):
    s=up.urlsplit(u); return up.urlunsplit((s.scheme,s.netloc,up.quote(s.path,safe="/%():@,;=+'$"),up.quote(s.query,safe="/%():@,;=+&'$?"),''))
def go(us):
    try: ok=rob(us[0])
    except Exception: ok=lambda x:True
    seen=set(); extra={}
    def rd(u,depth):
        if u in seen or time.time()-T0>2400: return
        seen.add(u)
        if not ok(u): D[u]='robots'; return
        try: v,h=one(asc(u),40,60)
        except Exception as e: D[u]='err '+str(e)[:80]; return
        if h.lstrip()[:1] in '{[': D[u]=h[:900000]; return
        D[u]=[x[:220] for x in lines(h)][:900]
        if depth==0:
            base=up.urlsplit(v).netloc
            for m in re.finditer(r'(?is)<a\b[^>]*?href=["\']([^"\'#]+)["\'][^>]*>(.*?)</a>',h):
                try: t=up.urljoin(v,html.unescape(m[1]).strip())
                except ValueError: continue
                a=' '.join(lines(m[2]))[:80]
                if up.urlsplit(t).netloc!=base or not RX.search(a) or len(a)>70 or re.search(r'(?i)\.(pdf|docx?|zip)$|news|press',t): continue
                extra.setdefault(t,(a,u))
        time.sleep(1)
    for u in us: rd(u,0)
    D['links '+up.urlsplit(us[0]).netloc]=[[t,a] for t,(a,_) in extra.items()][:150]
    strong=re.compile(r"(?i)klub|frac|frak|фракц|group|grup|bancada|bloque|portavo|vice|bureau|mesa|whip|leader|presid")
    for t in sorted(extra,key=lambda t:-len(strong.findall(extra[t][0]+' '+t)))[:14]: rd(t,1)
Q=queue.Queue(); [Q.put(v) for v in H.values()]
def work():
    while 1:
        try: x=Q.get_nowait()
        except queue.Empty: return
        try: go(x)
        except Exception as e: print('go',x[0],str(e)[:80],flush=True)
W=[threading.Thread(target=work,daemon=True) for _ in range(24)]
for t in W: t.start()
for u in ['https://data.riksdagen.se/personlista/?utformat=json&rdlstatus=tjanst']:
    try:
        P=json.loads(one(u,60,120)[1])['personlista']['person']; out=[]
        for p in P:
            x=(p.get('personuppdrag') or {}).get('uppdrag') or []; x=x if isinstance(x,list) else [x]
            for q in x:
                if re.search(r'(?i)gruppled|talman',json.dumps([q.get('roll_kod'),q.get('uppgift')],ensure_ascii=False)) and q.get('tom','')>='2026-12': out.append([p['tilltalsnamn'],p['efternamn'],p['parti'],p['status'],q])
        D['riksdag']=out; print('riksdag',len(P),len(out),flush=True)
    except Exception as e: print('riksdag',str(e)[:100],flush=True)
for n in ('FRA','x'):
    if n=='FRA':
        R=json.loads(one('https://data.senat.fr/data/senateurs/ODSEN_GENERAL.json',60,120)[1])['results']; D['senatfr']=[r for r in R if r['Etat']=='ACTIF' and (r.get('Fonction_au_Bureau_du_Senat') or r.get('Type_d_app_au_grp_politique') not in(None,'Membre'))]; print('senatfr',len(D['senatfr']),flush=True)
for t in W: t.join(max(1,2700-(time.time()-T0)))
for k in D: print(k[:130],len(D[k]) if not isinstance(D[k],str) else D[k][:60])
gzip.open('probe/ho2.json.gz','wt').write(json.dumps(D,ensure_ascii=False))
import os; os._exit(0)
