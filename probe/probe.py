"""Find each house's committee pages, starting from the address the house itself gives, and keep the links on them."""
import concurrent.futures as cf, html, json, os, re, sys, time, urllib.parse as up, urllib.request, urllib.robotparser as rp
HERE=os.path.dirname(os.path.abspath(__file__)); UA='legislature-list-reader/1.0'
W=re.compile(r"committee|commission|comit[eé]|comisi[oó]n|comiss[aã]o|comiss[oõ]es|commissie|ausschu|ausschü|utskott|udvalg|valiokun|bizotts|komisj|komise|komisij|komisja|výbor|odbor|одбор|комите|комисси|комісі|комиси|επιτροπ|لجان|لجنة|اللجان|ועד|komisyon|komit|komite|komisi|panitia|委員|위원|กรรมาธิการ|комитет|хороо|կոմիտե|կոմիս|კომიტეტ|समिति|কমিটি|կանձնա|guddi|kamati|pwyllgor|comitat|nefnd|komisjon",re.I)
NO=re.compile(r'\.(pdf|docx?|jpg|png|zip|mp4|xlsx?)(\?|$)|facebook|twitter|youtube|instagram|mailto:|javascript:|/news/|election-?commission',re.I)
def get(u):
    r=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':UA,'Accept':'text/html,*/*'}),timeout=25); b=r.read(4000000); cs=r.headers.get_content_charset() or (re.search(rb'charset=["\']?([\w-]+)',b[:3000]) or [0,b'utf8'])[1]
    return r.geturl(), b.decode(cs if isinstance(cs,str) else cs.decode(),'replace')
def links(base,b):
    b=re.sub(r'(?is)<(script|style|svg)[^>]*>.*?</\1>','',b); out=[]
    for m in re.finditer(r'(?is)<a\b[^>]*?href\s*=\s*["\']?([^"\'\s>]+)[^>]*>(.*?)</a>',b):
        t=re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',m[2]))).strip()
        try: out.append([t[:160],up.urljoin(base,html.unescape(m[1])).split('#')[0]])
        except ValueError: pass
    return out,b
def house(h):
    iso,n,web=h; r={'iso':iso,'n':n,'web':web,'pages':[]}; t0=time.time()
    try:
        host=up.urlsplit(web); bot=rp.RobotFileParser()
        try: bot.parse(get('%s://%s/robots.txt'%(host.scheme,host.netloc))[1].splitlines())
        except Exception: bot=None
        todo=[(0,web)]; seen=set()
        while todo and len(r['pages'])<5 and time.time()-t0<150:
            todo.sort(key=lambda x:x[0]); d,u=todo.pop(0)
            if u in seen: continue
            seen.add(u)
            if bot and not bot.can_fetch(UA,u): r['pages'].append({'u':u,'err':'robots'}); continue
            time.sleep(1)
            try: base,b=get(u)
            except Exception as e: r['pages'].append({'u':u,'err':str(e)[:150]}); continue
            L,clean=links(base,b); c=[l for l in L if (W.search(l[0]) or W.search(up.unquote(l[1])))]
            text=[x.strip() for x in html.unescape(re.sub(r'<[^>]+>','\n',clean)).split('\n')]; tx=list(dict.fromkeys(x[:200] for x in text if 6<len(x)<220 and W.search(x)))
            r['pages'].append({'u':base,'d':d,'n':len(L),'c':list(map(list,dict.fromkeys(map(tuple,c))))[:260],'tx':tx[:260]})
            if d<2:
                for t,v in c:
                    if up.urlsplit(v).netloc.split('.')[-2:]==up.urlsplit(base).netloc.split('.')[-2:] and not NO.search(v) and v not in seen: todo.append((d+1+(0 if len(t)<34 else .5),v))
                if d==0 and not c:
                    for t,v in L:
                        if re.search(r'^(en|english|eng)$|english',t,re.I): todo.append((.5,v))
    except Exception as e: r['err']=str(e)[:200]
    return r
S="""PHL|House|https://www.congress.gov.ph/committees/
PHL|House|https://www.congress.gov.ph/house-members/committees/
PHL|Senate|https://web.senate.gov.ph/committee/
PHL|Senate|https://senate.gov.ph/committee/list.asp
IND|LS|https://sansad.in/ls/committee
IND|LSapi|https://sansad.in/api_ls/committee/getAllCommittees?locale=en
IND|RS|https://sansad.in/rs/committees
MEX|Dip|https://web.diputados.gob.mx/inicio/comisiones
MEX|Dip|http://sitl.diputados.gob.mx/LXVI_leg/listado_de_comisioneslxvi.php?tct=1
MEX|Sen|https://www.senado.gob.mx/66/comisiones/ordinarias
MEX|Sen|https://www.senado.gob.mx/66/comisiones
PAK|NA|https://na.gov.pk/en/committees.php
PAK|NA|https://na.gov.pk/en/committees.php?type=1
PAK|Sen|https://senate.gov.pk/en/all_committees.php?id=-1&catid=90&subcatid=85&cattitle=Committees
AUT|NR|https://www.parlament.gv.at/recherchieren/ausschuesse/
AUT|NR|https://www.parlament.gv.at/verstehen/das-hohe-haus/ausschuesse/
ROU|CD|https://www.cdep.ro/co/sedinte.lista?tip=0
ROU|CD|https://www.cdep.ro/pls/parlam/structura2015.co?idl=1
ROU|Sen|https://www.senat.ro/EnumComisii.aspx?Permanenta=1
CAN|HC|https://www.ourcommons.ca/Committees/en/List
CAN|Sen|https://sencanada.ca/en/committees/
URY|Rep|https://parlamento.gub.uy/camarasycomisiones/representantes/comisiones
URY|Sen|https://parlamento.gub.uy/camarasycomisiones/senadores/comisiones
HRV|Sab|https://www.sabor.hr/hr/radna-tijela
HRV|Sab|https://www.sabor.hr/en/committees
SVN|DZ|https://www.dz-rs.si/wps/portal/en/Home/about/workingBodies
SVN|DZ|https://www.dz-rs.si/wps/portal/Home/odz/telesa
GTM|Con|https://www.congreso.gob.gt/comisiones
HND|Con|https://congresonacional.hn/comisiones/
CHL|Sen|https://www.senado.cl/comisiones
CHL|Sen|https://www.senado.cl/actividad-legislativa/comisiones
BGR|NS|https://www.parliament.bg/api/v1/coll-list/bg/3
BGR|NS|https://www.parliament.bg/bg/parliamentarycommittees
SVK|NR|https://www.nrsr.sk/web/?sid=vybory
GRC|V|https://www.hellenicparliament.gr/en/Koinovouleftikes-Epitropes/Katigories/
HUN|OGY|https://www.parlament.hu/web/guest/bizottsagok
HUN|OGY|https://www.parlament.hu/web/house-of-the-national-assembly/standing-committees
MLT|P|https://www.parlament.mt/en/14th-leg/standing-committees/
MLT|P|https://www.parlament.mt/en/menues/committees/
LTU|S|https://apps.lrs.lt/sip/p2b.ad_seimo_komitetai
LTU|S|https://apps.lrs.lt/sip/p2b.ad_seimo_komisijos
LTU|S|https://www.lrs.lt/sip/portal.show?p_r=35733&p_k=2
NZL|P|https://www3.parliament.nz/en/pb/sc/
PRT|AR|https://www.parlamento.pt/sites/com/Paginas/default.aspx
PRT|AR|https://www.parlamento.pt/Paginas/Comissoes.aspx
BRB|P|https://www.barbadosparliament.com/committee
CRI|AL|https://www.asamblea.go.cr/ca/Lists/Consultas%20Biblioteca/Comisiones.aspx
CRI|AL|https://www.asamblea.go.cr/Diputados/SitePages/Comisiones.aspx
PAN|AN|https://www.asamblea.gob.pa/comisiones
ECU|AN|https://www.asambleanacional.gob.ec/es/comisiones-asamblea
BOL|Dip|https://diputados.gob.bo/comisiones/
BOL|Sen|https://web.senado.gob.bo/comisiones
VEN|AN|https://www.asambleanacional.gob.ve/comisiones
MKD|S|https://www.sobranie.mk/rabotni-tela.nspx
MNE|S|https://www.skupstina.me/me/radna-tijela
ALB|K|https://www.parlament.al/struktura/komisionet
MDA|P|https://www.parlament.md/StructuraParlamentului/Comisiipermanente/tabid/84/language/ro-RO/Default.aspx
TUN|ARP|https://www.arp.tn/ar_SY/commissions
LBN|P|https://www.lp.gov.lb/Committees
ARM|NA|http://www.parliament.am/committees.php?lang=eng
AZE|MM|https://meclis.gov.az/cat-komite.php?cat=9&lang=az
AZE|MM|https://meclis.gov.az/?/en/content/27
UZB|LC|https://parliament.gov.uz/committees
SEN|AN|https://www.assemblee-nationale.sn/commissions
LBR|HR|https://www.legislature.gov.lr/house/committees
LBR|Sen|https://www.senate.gov.lr/committees
SWZ|HA|https://www.parliament.gov.sz/committees/
ZWE|NA|https://parlzim.gov.zw/portfolio-committees/
ZWE|NA|https://parlzim.gov.zw/committees/
ZMB|NA|https://www.parliament.gov.zm/committees
UGA|P|https://www.parliament.go.ug/committees
UGA|P|https://www.parliament.go.ug/page/standing-committees
UGA|P|https://www.parliament.go.ug/page/sectoral-committees
NPL|HR|https://hr.parliament.gov.np/en/committees
NPL|NA|https://na.parliament.gov.np/en/committees
JPN|HC|https://www.sangiin.go.jp/japanese/kon_kokkaijyoho/index.htm
JPN|HC|https://www.sangiin.go.jp/eng/guide/committee/index.htm
JAM|HR|https://japarliament.gov.jm/index.php/committees
NAM|NA|https://www.parliament.na/committees/
BWA|NA|https://www.parliament.gov.bw/index.php/committees
RWA|CD|https://www.parliament.gov.rw/chamber-of-deputies/committees
JOR|HR|https://representatives.jo/Ar/Pages/اللجان_الدائمة
DZA|APN|https://www.apn.dz/fr/organes-de-l-apn/les-commissions-permanentes
EGY|HR|https://www.parliament.gov.eg/committees.aspx
IRQ|CR|https://iq.parliament.iq/اللجان-النيابية/
MDG|AN|https://www.assemblee-nationale.mg/commissions/
GRD|P|https://grenadaparliament.gd/committees/
BLZ|HR|https://www.nationalassembly.gov.bz/committees-of-the-house/
PLW|S|https://palauoek.net/senate/senate-committees/
PLW|H|https://www.palauoek.net/house/committees/
RUS|GD|http://duma.gov.ru/duma/committees/
RUS|GD|http://duma.gov.ru/duma/commissions/
LKA|P|https://www.parliament.lk/en/business-of-parliament/committees-type/oversight-committees
LKA|P|https://www.parliament.lk/en/committees/list-of-committees
BEL|CR|https://www.lachambre.be/kvvcr/showpage.cfm?section=/comm&language=fr&cfm=/site/wwwcfm/comm/LstCom.cfm
BEL|Sen|https://www.senate.be/www/?MIval=/index_senate&MENUID=12100&LANG=fr
SGP|P|https://www.parliament.gov.sg/about-us/structure/select-committees
KAZ|M|https://www.parlam.kz/ru/mazhilis/committees
KGZ|JK|https://kenesh.kg/ru/committee/list
MNG|P|https://www.parliament.mn/standing-committees
NIC|AN|https://www.asamblea.gob.ni/comisiones/
SLV|AL|https://www.asamblea.gob.sv/asamblea/comisiones
DEU|BR|https://www.bundesrat.de/DE/bundesrat/ausschuesse/ausschuesse-node.html
TZA|NA|https://www.parliament.go.tz/committee-types-list
GEO|P|https://parliament.ge/en/parliament/committees
SAU|S|https://www.shura.gov.sa/wps/wcm/connect/ShuraEn/internet/Committees
AGO|AN|https://www.parlamento.ao/comissoes
CMR|AN|https://www.assnat.cm/index.php/en/committees
TON|LA|https://parliament.gov.to/parliamentary-business/committees
WSM|LA|https://palemene.ws/parliamentary-business/committees/
FJI|P|https://www.parliament.gov.fj/committees/
MWI|NA|https://www.parliament.gov.mw/committees
SLE|P|https://www.parliament.gov.sl/committees.html
CIV|AN|https://www.assnat.ci/?commissions-permanentes
BGD|JS|https://www.parliament.gov.bd/committees
BGD|JS|http://www.parliament.gov.bd/index.php/en/parliamentary-business/committees
THA|HR|https://www.parliament.go.th/ewtcommittee/ewt/committee/
MAR|CR|https://www.chambredesrepresentants.ma/fr/les-commissions-permanentes
KHM|NA|https://nac.org.kh/commissions
VNM|QH|https://quochoi.vn/hoidongdantoc"""

def quoted(u): return up.quote(u,safe=":/?=&%#+,;@!$'()*~[]")
_g=get
def get(u): return _g(quoted(u))
D=HERE+'/out3'; os.makedirs(D,exist_ok=True); os.makedirs(HERE+'/wt3',exist_ok=True)
WQ=[('en', 'Committees of the Philippine House'), ('en', 'List of Philippine Senate committees'), ('en', 'List of Indian parliamentary committees'), ('en', 'Committees of the Parliament of India standing'), ('en', 'Committees of the National Assembly of Pakistan'), ('en', 'Committees of the Senate of Nigeria'), ('en', 'Committees of the House of Representatives of Nigeria'), ('en', 'Australian House of Representatives committees'), ('en', 'List of Australian Senate committees'), ('en', 'Committees of the Parliament of Bangladesh Jatiya Sangsad standing committees'), ('en', 'Committees of the Parliament of Romania'), ('en', 'Committees of the National Assembly of Thailand'), ('en', 'Committees of the Parliament of Eswatini'), ('en', 'Committees of the Legislature of Liberia'), ('en', 'New Zealand select committees'), ('en', 'Committees of the State Duma'), ('en', 'Committees of the Parliament of Zimbabwe'), ('en', 'Committees of the National Assembly of Hungary'), ('en', 'Standing committees Grand National Assembly of Turkey'), ('en', 'Committees of the Croatian Parliament'), ('en', 'Parliamentary committees Hellenic Parliament'), ('en', 'Standing committees of Majlis Iran'), ('en', 'Committees of the National Assembly (Bulgaria)'), ('en', 'Committees House of Commons of Canada list'), ('en', 'Standing committees Riksdag'), ('en', 'Committees of the Parliament of Uganda'), ('es', 'Anexo:Comisiones de la Cámara de Diputados de México'), ('es', 'Comisiones del Senado de la República México LXVI Legislatura'), ('es', 'Comisiones Congreso de los Diputados XV legislatura'), ('es', 'Comisiones Cámara de Diputados Argentina'), ('es', 'Comisiones Asamblea Legislativa Costa Rica'), ('es', 'Comisiones Senado Chile permanentes'), ('es', 'Comisiones Congreso de Guatemala'), ('es', 'Comisiones Asamblea Nacional Venezuela'), ('de', 'Ausschüsse Nationalrat Österreich Gesetzgebungsperiode'), ('de', 'Ausschüsse des Bundesrates Deutschland'), ('ro', 'Comisiile Camerei Deputaților'), ('ro', 'Comisiile Senatului României'), ('th', 'คณะกรรมาธิการสามัญประจำสภาผู้แทนราษฎร'), ('ru', 'Комитеты Государственной думы VIII созыва'), ('ru', 'Комитеты Государственной думы IX созыва'), ('ja', '参議院 常任委員会 一覧'), ('bn', 'জাতীয় সংসদের স্থায়ী কমিটি'), ('fr', 'Commissions permanentes Chambre des représentants Belgique')]
def wiki():
    for k,(lang,q) in enumerate(WQ):
        a='https://%s.wikipedia.org/w/api.php?'%lang
        for t in range(4):
            try:
                time.sleep(2)
                d=json.loads(get(a+up.urlencode(dict(action='query',generator='search',gsrsearch=q,gsrlimit=4,prop='revisions',rvprop='content|timestamp',rvslots='main',format='json',formatversion=2)))[1])
                for p in d.get('query',{}).get('pages',[]):
                    x=p['revisions'][0]['slots']['main']['content']
                    if len(x)<400000: open(HERE+'/wt3/%02d_%s_%s.txt'%(k,lang,re.sub(r'\W+','_',p['title'])[:60]),'w').write(p['title']+' | '+p['revisions'][0]['timestamp']+'\n'+x)
                print('wiki',lang,q,[p['title'][:50] for p in d.get('query',{}).get('pages',[])],flush=True); break
            except Exception as e: err=e; time.sleep(20*(t+1))
        else: print('wiki',lang,q,err,flush=True)
H=[l.split('|',2) for l in S.split('\n')]
with cf.ThreadPoolExecutor(26) as ex:
    f=ex.submit(wiki)
    for k,r in enumerate(ex.map(house,H)):
        json.dump(r,open(D+'/%s_%s_%03d.json'%(r['iso'],r['n'],k),'w'),ensure_ascii=False,indent=0)
        print(r['iso'],r['n'],r.get('err',''),[(p.get('err','')[:50] or len(p['c'])) for p in r['pages']],r['web'],flush=True)
    f.result()
