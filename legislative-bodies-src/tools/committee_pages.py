"""Committees read from the page on which a parliament lists them, or from Wikipedia's list where the parliament's site
refuses automated reading. fetch_official.py runs these beside its open-data adapters, with the same weekly routine.

PAGES has one row per house: country, words of the house's name ('' for joint or for a parliament with one house), the
address, how to read it, and the fewest committees that make a believable list. A page that gives fewer is not used and
the last good list stays. When a new term moves a page, change its address here."""
import html, os, re, sys, time, urllib.parse as up
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(os.path.dirname(HERE), 'officials-tools'))
import wikitables as WT
import committee_chairs
get = None      # fetch_official.py puts its own reader here

def page(url):
    b = get(up.quote(url, safe=":/?=&%#+,;@!$'()*~[]"), 'text/html,*/*'); m = re.search(rb'charset=["\']?([\w-]+)', b[:3000])
    s = None
    for enc in ([m[1].decode()] if m else []) + ['utf8', 'cp1252']:
        try: s = b.decode(enc); break
        except (LookupError, UnicodeDecodeError): pass
    if s is None: s = b.decode('utf8', 'replace')
    return re.sub(r'(?is)<(script|style|svg|noscript)[^>]*>.*?</\1>', '', s)
def flat(s): return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', s))).strip()
def links(href, cut=None, want=r'.', skip=r'$^', sub=''):
    """The text of each link whose address matches href; cut is removed from it."""
    def go(url):
        out = {}
        for m in re.finditer(r'(?is)<a\b[^>]*?href\s*=\s*["\']?([^"\'\s>]+)[^>]*>(.*?)</a>', page(url)):
            u = up.urljoin(url, html.unescape(m[1])).split('#')[0]; t = flat(m[2])
            if cut: t = re.sub(cut, sub, t).strip(' .;:-–>')
            if re.search(href, up.unquote(u)) and 3 < len(t) < 220 and re.search(want, t) and not re.search(skip, t): out.setdefault(t.lower(), (t, u))
        return list(out.values())
    return go
def lines(want, skip=r'$^', cut=None, start=None, stop=None):
    """Each line of text on the page that matches want."""
    def go(url):
        L = [flat(x) for x in re.sub(r'(?i)<(?!/?(b|strong|em|i|span|br|font)\b)[^>]+>', '\n', re.sub(r'\s+', ' ', page(url))).split('\n')]; out = {}
        if start: L = L[next(i for i, x in enumerate(L) if re.search(start, x)) + 1:]
        if stop: L = L[:next((i for i, x in enumerate(L) if re.search(stop, x)), len(L))]
        for t in L:
            if cut: t = re.sub(cut, '', t)
            t = t.strip(' .;:-–•')
            if 3 < len(t) < 200 and re.search(want, t) and not re.search(skip, t): out.setdefault(t.lower(), (t, url))
        return list(out.values())
    return go
def wikitext(url):
    import json
    p = up.urlsplit(url); q = {'action': 'query', 'prop': 'revisions', 'rvprop': 'content', 'rvslots': 'main', 'titles': up.unquote(p.path[6:]), 'redirects': 1, 'format': 'json', 'formatversion': 2}
    time.sleep(2)
    return json.loads(get('https://%s/w/api.php?%s' % (p.netloc, up.urlencode(q))))['query']['pages'][0]['revisions'][0]['slots']['main']['content']
CHAIRCOL = re.compile(r'(?i)^(current )?(chair(man|person|woman)?s?|president[ea]?|presidencia|председатель)\b(?!.*(vice|deputy))')
def wtable(sec, col, skip=r'$^', pre='', chair=False):      # chair: the table is of the term now sitting, so its chairs are shown
    def go(url):
        out = {}
        for t in WT.tables(wikitext(url)):
            i = [k for k, h in enumerate(t['heads']) if re.search(col, h, re.I)]
            if not i or not re.search(sec, t['sec'], re.I): continue
            c = [k for k, h in enumerate(t['heads']) if chair and CHAIRCOL.search(h) and k != i[0]]
            for r in t['body']:
                n = re.sub(r'\([^)]*\)$|\[[^\]]*\]', '', r[i[0]]['t']).strip(' /') if len(r) > i[0] else ''
                if 3 < len(n) < 200 and not re.fullmatch(r'[\d\W]+', n) and not re.search(skip, n) and len({c['t'] for c in r}) > 1:
                    ch = next((v for v in (committee_chairs.name(re.sub(r'^.*\d+px |^\w+=\S* ', '', r[k]['t']), '') for k in c if len(r) > k and r[k]['t'] != r[i[0]]['t']) if v), '')      # a colour cell may come first
                    out.setdefault(n.lower(), (pre + n, url, ch))
        return list(out.values())
    return go
def wlist(start, stop, skip=r'$^', pre=''):
    def go(url):
        x = WT.strip(wikitext(url)); x = x[re.search(start, x).end():]; m = re.search(stop, x); x = x[:m.start()] if m else x
        N = [WT.clean(re.sub(r'^[*#]+', '', l)).strip(' .;') for l in x.split('\n') if re.match(r'[*#]+ *\S', l)]
        return [(pre + n, url) for n in dict.fromkeys(N) if 3 < len(n) < 200 and not re.search(skip, n)]
    return go
def wheads(want):      # a section per committee
    return lambda url: [(n, url) for n in dict.fromkeys(WT.clean(h).strip() for h in re.findall(r'(?m)^==+ *(.*?) *==+ *$', wikitext(url))) if re.search(want, n)]
def aus_senate(url):
    x = wikitext(url); x = x[x.index('==List of committees=='):]; x = x[x.index('Standing committees'):]
    m = re.search(r'\n! *colspan=6', x); x = x[:m.start()] if m else x
    return [(WT.clean(n).strip(), url) for n in re.findall(r'\n! *colspan=2 *\|(.+)', x)]
def text(url): return [x for x in (flat(x) for x in re.sub(r'(?i)<(?!/?(b|strong|em|i|span|br|font)\b)[^>]+>', '\n', re.sub(r'\s+', ' ', page(url))).split('\n')) if x]
def pages(fn, n, more='?page=%d'):      # the same reader over the numbered pages of a list
    def go(url):
        out = {}
        for k in range(1, n + 1):
            got = fn(url if k == 1 else url + more % k); new = [x for x in got if x[0].lower() not in out]
            if not new: break
            for x in new: out[x[0].lower()] = x
        return list(out.values())
    return go
def first(fn, n): return lambda url: fn(url)[:n]
def pak_senate(url):
    rows = [[flat(c) for c in re.findall(r'(?is)<td[^>]*>(.*?)</td>', t)] for t in re.findall(r'(?is)<tr[^>]*>(.*?)</tr>', page(url))]
    return [(c[1] if 'ommittee' in c[1] else c[1] + ' (' + c[2] + ')', url, c[3]) for c in rows if len(c) > 4 and re.fullmatch(r'\d+', c[0])]
def nga_house(url):  # the document "Leadership of the Standing Committees"; its chairs are left out, as it is not dated
    import io, pypdf
    t = re.sub(r'\s+', ' ', ' '.join(p.extract_text() for p in pypdf.PdfReader(io.BytesIO(get(url, '*/*'))).pages))
    return [('House Committee on ' + m[1].strip(), url) for m in re.finditer(r'(?:^| )\d{1,3}\. +([A-Z][^.]{2,110}?) +Hon\.', t)]
# The Senate's list is a scan (dated 7 August 2023, the 10th Senate, to 2027), typed out here once. The names stand until a new Senate sits.
NGA_SENATE = """Selection|\
Rules and Business|\
Senate Services|\
Ethics, Code of Conduct and Public Petitions|\
Public Accounts|\
National Security and Intelligence|\
Legislative Compliance|\
Media and Public Affairs|\
Agricultural Colleges and Institutions|\
Agricultural Production, Services and Rural Development|\
Air Force|\
Army|\
Anti-Corruption and Financial Crimes|\
Appropriations|\
Aviation|\
Banking, Insurance and Other Financial Institutions|\
Capital Market|\
Communications|\
Co-operation and Integration in Africa and NEPAD|\
Culture and Tourism|\
Customs and Excise|\
Defence|\
Diaspora and Non-Governmental Organization|\
Drugs and Narcotics|\
Downstream Petroleum Sector|\
Ecology and Climate Change|\
Education (Basic and Secondary)|\
Electoral Matters|\
Employment, Labour and Productivity|\
Environment|\
Establishment and Public Service|\
Federal Capital Territory|\
Federal Character and Inter Governmental Affairs|\
Federal Road Maintenance Agency|\
Finance|\
Foreign Affairs|\
Gas Resources|\
Health (Secondary and Tertiary)|\
Housing|\
Host Community|\
I.C.T. and Cyber-Crime|\
Information and National Orientation|\
Interior|\
Inter-Parliamentary Affairs|\
Industries|\
Judiciary, Human Rights and Legal Matters|\
Land Transport|\
Local and Foreign Debts|\
Local Content|\
Marine Transport|\
National Agency for Sciences and Engineering Infrastructure|\
National Identity Card and National Population|\
National Planning and Economic Affairs|\
Nigerian Navy|\
Niger Delta Affairs|\
Niger Delta Development Commission|\
Police Affairs|\
Power|\
Poverty Alleviation and Social Welfare|\
Public Procurement|\
Primary Health Care and Communicable Diseases|\
Privatization|\
Science and Technology|\
Solid Minerals|\
Special Duties|\
Sports and Youth Development|\
Sustainable Development Goals|\
States and Local Government|\
Tertiary Institutions and Tetfund|\
Trade and Investment|\
Upstream Petroleum Resources|\
Water Resources|\
Women Affairs|\
Works"""
def nga_senate(url): return [('Senate Committee on ' + n, url) for n in NGA_SENATE.split('|')]
def can_house(url):      # a code such as FINA, then the name
    L = [m for m in (re.match(r'([A-Z]{4}) +([A-Z].{3,120})$', x) for x in text(url)) if m]
    return [(m[2] if 'ommittee' in m[2] else 'Standing Committee on ' + m[2], 'https://www.ourcommons.ca/Committees/en/' + m[1]) for m in L if 'Subcommittee' not in m[2]]
def dom_senate(url):     # the name, a line on what it does, then the members with their offices
    L = text(url); out = []
    for i, x in enumerate(L):
        if not re.match(r'La [Cc]omisión .{40,}', x) or i == 0 or len(L[i - 1]) > 120: continue
        ch = re.match(r'1\. *(.+?), *president[ea]', L[i + 1] if i + 1 < len(L) else '', re.I)
        out.append(('Comisión de ' + L[i - 1], url, ch[1].title() if ch else ''))
    return out
def bih(n, u):
    k = int(re.search(r'read/(\d+)', u)[1]); return 'House of Peoples' if k in (34, 25, 17) else '' if n.startswith('Joint') else 'House of Representatives'
def lka(url):       # the list goes back several parliaments: keep those under the same parliament as the first row
    out = {}; now = None
    for k in range(1, 8):
        L = text(url + '?page=%d' % k); n0 = len(out)
        for a, b in zip(L, L[1:]):
            m = re.match(r'(\w+) Parliament of the D\.S\.R', b)
            if m: now = now or m[1]
            if m and m[1] == now: out.setdefault(a.lower(), (a, url))
        if len(out) == n0: break
    return list(out.values())
ZA = {'Portfolio': 'National Assembly', 'Select': 'National Council of Provinces'}
WP = 'https://%s.wikipedia.org/wiki/%s'
def rus_duma(url):       # each committee is a heading, with a numbered table of its members and their posts
    x = wikitext(url); who = {}
    for t in WT.tables(x):
        k = t['sec'].split(' > ')[0]
        for r in t['body'] + ([] if not t['heads'] else [[{'t': h} for h in t['heads']]]):
            c = [v['t'] for v in r]
            if any(re.match(r'Председатель комитета', v) for v in c):
                n = next((v for v in c if re.fullmatch(r'[А-ЯЁ][а-яё-]+ [А-ЯЁ][а-яё]+(?: [А-ЯЁ][а-яё]+)?', v.strip())), '')
                if n: who.setdefault(k, n)
    return [(n, u, who.get(n, '')) for n, u in wheads(r'^Комитет Госуда')(url)]
PAGES = [
 ('ARG', 'Chamber of Deputies', 'https://www.hcdn.gob.ar/comisiones/permanentes/', links(r'/comisiones/permanentes/c\w+', skip=r'(?i)^(permanentes|especiales|buscador|agenda)'), 30),
 ('AZE', '', 'https://meclis.gov.az/cat-comit.php?cat=55&lang=az', links(r'news-comit\.php\?id=\d+', want='komitəsi'), 10),
 ('BLR', 'Council', 'https://www.sovrep.gov.by/ru/senators-ru/viewCommittee/', links(r'viewCommittee/pk-', want='^Постоянная комиссия', cut=r' Совета Республики Национального собрания Республики Беларусь'), 4),
 ('BOL', 'Chamber of Deputies', 'https://diputados.gob.bo/comisiones-y-comites/', links(r'diputados\.gob\.bo/', want=r'^Comisión (de|en) '), 9),
 ('CUB', '', 'https://www.parlamentocubano.gob.cu/en/commissions', links(r'/en/', want='Commission', skip='^Commissions$'), 7),
 ('CYP', '', 'https://www.parliament.cy/el/general-information/composition/parliamentary-committees-', links(r'parliamentary-committees-/', want='Επιτροπή', skip='Έγγραφα'), 12),
 ('EST', '', 'https://www.riigikogu.ee/riigikogu/komisjonid/', links(r'/komisjonid/[^/]+/?$', cut=r'^(.+?) \1.*$', sub=r'\1', want=r'^[A-ZÕÄÖÜ].*(komisjon|eritkomisjon)$'), 9),
 ('GHA', '', 'https://www.parliament.gh/committees', links(r'committees\?com=\d+', cut=r' \d+ Members.*$', skip='Committee of the Whole'), 25),
 ('GMB', '', 'https://assembly.gm/members/committees', links(r'/members/committees/', cut=r' (\d+ Members|To [a-z]|Is mandated|Mandated|Shall |With |The committee|A Standing).*$', skip=r'Parliament|ECOWAS|Union|Assembly \(|Delegation|^View|West African'), 12),
 ('GRC', '', 'https://www.hellenicparliament.gr/en/Koinovouleftikes-Epitropes/Katigories/', links(r'CommiteeDetailView\?CommitteeId='), 12),
 ('GUY', '', 'https://parliament.gov.gy/committee-business/committees', lines(r'^((Parliamentary|Public|Statutory|Assembly|Standing) .*Committee( |$)|Committee (on Appoint|of Sel|of Priv))', skip=r' (has|considers|is|shall|nominates|have) |^Parliamentary (Committees|Standing Committees)$'), 8),
 ('HRV', '', 'https://www.sabor.hr/hr/radna-tijela/odbori-i-povjerenstva', lines(r'^(Odbor |Mandatno|Povjerenstvo|Nacionalno|Istražno)'), 20),
 ('IRL', '', 'https://www.oireachtas.ie/en/committees/', links(r'/en/committees/34/[^/]+/?$', cut=r' \((Leas-)?Cha?thaoirleach.*$| \((Leas-)?Cathaoirleach.*$', want='Committee|Group'), 25),
 ('JPN', 'House of Representatives', 'http://www.shugiin.go.jp/internet/itdb_iinkai.nsf/html/iinkai/list.htm', links(r'html/iinkai/', want='(委員会|審査会|審議会)$'), 12),
 ('KEN', 'National Assembly', 'https://www.parliament.go.ke/index.php/the-national-assembly/committees/departmental-committees', links(r'(national-assembly/committees?/|/committees/tourism)', skip=r'(?i)^(skip to.*|public participation|order papers|hansard|committee|research|.*virtual tour|committees|departmental committees|other committees|select committees|house keeping.*|audit.*committees|report.*|.*members)$'), 15),
 ('LBN', '', 'https://www.lp.gov.lb/Committees', first(links(r'ViewContentRecords\.aspx\?id=', want='^(ال)?لجنة'), 16), 10),
 ('LBY', 'House of Representatives', 'https://parliament.ly/اللجان-الدائمة-بمجلس-النواب/', lines(r'^(لجنة|اللجنة) .{5,}', skip='اللجنة$'), 15),
 ('LUX', '', 'https://www.chd.lu/fr/commissions', links(r'/fr/commission/', skip='Toutes les|^Groupe'), 15),
 ('MAR', 'House of Councillors', 'https://www.chambredesconseillers.ma/ar/تركيبة-و-أشغال-اللجان', links(r'/ar/', want='^لجنة '), 5),
 ('MDG', 'National Assembly', 'https://www.assemblee-nationale.mg/commissions/', lines(r'^Commission (d|É|É|J)', skip=r'parlementaire|Agriculture et de l.Élevage$'), 25),
 ('MEX', 'Chamber of Deputies', 'http://sitl.diputados.gob.mx/LXVI_leg/listado_de_comisioneslxvi.php?tct=1', links(r'integrantes_de_comision'), 35),
 ('MUS', '', 'https://mauritiusassembly.govmu.org/mauritiusassembly/index.php/committees-2024/', lines(r'^(The .* Committee|The Committee of Selection|Select Committee .*)$', skip='^Select Committees|to consider|Composition'), 5),
 ('NLD', 'Senate', 'https://www.eerstekamer.nl/commissies', links(r'/commissies/\w', cut=r' \([A-Z&/\- ]+\)$', skip='Commissies|commissies'), 10),
 ('NRU', '', 'https://www.nauru.gov.nr/parliament-of-naoero/parliamentary-committees/standing-committees.aspx', lines(r'^[A-Z][A-Za-z ]+ Committee$'), 6),
 ('OMN', 'Shura', 'https://www.shura.om/committee', links(r'CommitteeDetails\?id=', cut=r' نوع اللجنة.*$'), 6),
 ('OMN', 'State', 'https://www.statecouncil.om/Committee', links(r'CommitteeDetails\?id=', cut=r' نوع اللجنة.*$', want='لجنة|اللجنة'), 4),
 ('PER', 'Chamber of Deputies', 'https://diputados.congreso.gob.pe/comisiones/', links(r'/comisiones/\d{4}', cut=r' \d+ integrantes.*$', skip='^Ver'), 12),
 ('PER', 'Senate', 'https://senado.congreso.gob.pe/comisiones/', links(r'/comisiones/\d{4}/[^/]+/?$', cut=r' \d+ integrantes.*$', skip='^Ver'), 7),
 ('PRY', 'Chamber of Deputies', 'https://diputados.gov.py/comisiones/comisiones-permanentes', links(r'silpy\.congreso\.gov\.py/', cut=r'^\d+\. *', want=r'^[A-ZÁÉÍÓÚ]', skip=r'^(Audiencias|Orden del|COMISION|Comisión Nacional|Comisión Bicameral - Inf)|PERMANENTE DEL CONGRESO'), 25),
 ('SOM', 'House of the People', 'https://parliament.gov.so/committees/', links(r'parliament\.gov\.so/', want=r'(?i)committee|commission|affairs|rights|sites|social', skip=r'^(Committees|Follow|Standing Committee of the House.*)$'), 10),
 ('SUR', '', 'https://www.dna.sr/politiek-college/commissies/', links(r'/vaste-commissies/'), 10),
 ('TTO', '', 'https://www.ttparliament.org/committees/find-committees/', pages(links(r'/committees/show/', cut=r'^\d+\. *| *(Sessional|Joint|Special|Other) Select Committee .*$'), 5, 'page/%d/'), 12),
 ('TZA', '', 'https://www.parliament.go.tz/committee-composition-list', links(r'bunge\.go\.tz/committees/', want='^Kamati'), 12),
 ('VUT', '', 'https://parliament.gov.vu/parliamentary-committees/public-accounts', links(r'/parliamentary-committees/[^/]+$', skip='^Committee'), 4),
 ('ZAF', ZA, 'https://www.parliament.gov.za/committee-chairpersons', links(r'/committee-details/'), 30),
 ('BIH', bih, 'https://www.parlament.ba/committee/read/34?lang=en', first(links(r'/committee/read/\d+', want='Commi(tt)?ee|Commission', skip='(?i)ad-?hoc|Delegation'), 17), 12),
 ('CAN', 'House of Commons', 'https://www.ourcommons.ca/Committees/en/List', can_house, 20),
 ('COL', 'Senate', 'https://www.senado.gov.co/index.php/comisiones', links(r'/comisiones/(constitucionales|comisiones-legales)/[^/]+$'), 10),
 ('COL', 'House of Representatives', 'https://www.camara.gov.co/', links(r'integrantes-comision'), 10),
 ('DOM', 'Senate', 'https://www.senadord.gob.do/comisiones/lista-de-comisiones/', dom_senate, 18),
 ('LKA', '', 'https://www.parliament.lk/en/business-of-parliament/committees-type/ministerial-consultative-committees', lka, 12),
 ('LKA', '#2', 'https://www.parliament.lk/en/business-of-parliament/committees-type/sectoral-oversight-committees', lka, 4),
 ('LKA', '#3', 'https://www.parliament.lk/en/business-of-parliament/committees-type/committees-for-special-purposes', lka, 5),
 ('BEL', 'House of Representatives', 'https://www.lachambre.be/kvvcr/showpage.cfm?section=/comm&language=fr&cfm=/site/wwwcfm/comm/LstCom.cfm', links(r'com\.cfm\?com=\d+', skip=r'(?i)assembl|délégation|union interparl|groupe'), 10),
 ('NGA', 'House of Representatives', 'https://nass.gov.ng/documents/download/11073', nga_house, 100),
 ('NGA', 'Senate', 'https://nass.gov.ng/documents/download/11082', nga_senate, 74),
 ('PAK', 'Senate', 'https://senate.gov.pk/en/all_committees.php?id=-1&catid=90&subcatid=85&cattitle=Committees', pak_senate, 25),
 ('RUS', 'Council of the Federation', 'http://council.gov.ru/structure/committees/', links(r'council\.gov\.ru', want='^Комитет Совета Федерации'), 7),
 ('SRB', '', 'https://www.parlament.gov.rs/narodna-skupstina-/sastav/radna-tela/odbori.895.html', links(r'/radna-tela/', want=r'^(Odbor|Одбор) '), 15),
 ('TUR', '', 'https://www.tbmm.gov.tr/ihtisas-komisyonlari/liste', links(r'komisyon', want='KOMİSYONU$'), 14),
 ('AUS', '', WP % ('en', 'Australian_House_of_Representatives_committees'), wtable('List of House', '^Committee', skip='Federation Chamber|Committees'), 15),
 ('AUS', 'Senate', WP % ('en', 'Australian_Senate_committees'), aus_senate, 6),
 ('BGR', '', WP % ('en', '52nd_National_Assembly_of_Bulgaria'), wtable('Permanent Committees', '^Committee', chair=True), 12),
 ('ESP', 'Congress of Deputies', WP % ('es', 'Comisiones_de_las_Cortes_Generales'), wtable('Congreso de los Diputados', '^Nombre', chair=True), 15),
 ('ESP', 'Senate', WP % ('es', 'Comisiones_de_las_Cortes_Generales'), wtable('> Senado', '^Comisión', skip='conjuntas', chair=True), 15),
 ('IND', '', WP % ('en', 'List_of_committees_of_the_Parliament_of_India'), wtable('standing committees', '^Committee'), 25),
 ('NZL', '', WP % ('en', 'New_Zealand_House_of_Representatives_committees'), wtable('54th Parliament', '^Committee'), 12),
 ('PHL', 'House of Representatives', WP % ('en', 'List_of_Philippine_House_of_Representatives_committees'), wtable('.', '^Committee', chair=True), 45),
 ('PHL', 'Senate', WP % ('en', 'List_of_Philippine_Senate_committees'), wtable('Standing', '^Committee', chair=True), 25),
 ('RUS', 'State Duma', WP % ('ru', 'Комитеты_Государственной_думы_IX_созыва'), rus_duma, 20),
 ('THA', 'House of Representatives', WP % ('en', 'Parliamentary_committees_of_Thailand'), wlist(r'== *House of Representatives *==', r'== *Senate'), 25),
 ('VEN', '', WP % ('es', 'Comisiones_de_la_Asamblea_Nacional_de_Venezuela'), wtable('2024-2025', '^Comisión'), 10),
]
HAS = re.compile(r"committee|commit|commission|comisi|comit|commissie|commission|werkgroep|комит|комисси|επιτροπ|لجنة|委員会|審査会|審議会|komit|komis|kamati|odbor|одбор|povjerenstvo|panel|group|jurado", re.I)
WORD = {**dict.fromkeys(('ARG', 'BOL', 'COL', 'DOM', 'ESP', 'MEX', 'PER', 'PRY', 'GTM', 'VEN'), 'comisión'), 'BEL': 'commission', 'NLD': 'commissie', 'SUR': 'commissie', 'LUX': 'commission', 'MDG': 'commission'}
# A list the parliament has not redone for years says so, with its own date in place of the day it was read.
DATED = {'https://nass.gov.ng/documents/download/11082': ("The Senate's own list, dated 7 August 2023", '2023-08-07'),
         'https://nass.gov.ng/documents/download/11073': ("The House's own undated list for 2023 to 2027", '')}
def reader(rows):
    def go():
        out = []
        for iso, house, url, fn, least in rows:
            got = fn(url)
            if len(got) < least: raise ValueError('%d committees at %s, expected %d or more' % (len(got), url[:70], least))
            wiki = 'wikipedia.org' in url
            for x in got:
                n, u = x[:2]; h = house(n, u) if callable(house) else next((v for k, v in house.items() if n.startswith(k)), '') if isinstance(house, dict) else '' if house.startswith('#') else house
                if n.isupper(): n = (n.replace('İ', 'i').replace('I', 'ı') if iso == 'TUR' else n).capitalize()
                n = ('İ' if iso == 'TUR' and n[0] == 'i' else n[0].upper()) + n[1:]
                if not HAS.search(n): n += ' (%s)' % WORD.get(iso, 'committee')      # a page of committees often gives the subject alone
                out.append({'iso': iso, 'house': h, 'n': n, 'chair': x[2] if len(x) > 2 else '', 'web': '' if wiki else u, 'src': 'Wikipedia, ' + up.unquote(url.split('/wiki/')[1]).replace('_', ' ') if wiki else DATED.get(url, ["The parliament's own website"])[0], 'srcu': url, **({'read': DATED[url][1]} if url in DATED else {})})
        return out
    return go
ADAPTERS = {'%s-%s' % (r[0], (r[1] if isinstance(r[1], str) else '') or 'pages'): reader([r]) for r in PAGES}
