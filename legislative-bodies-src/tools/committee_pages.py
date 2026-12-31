"""Committees read from the page on which a parliament lists them, or from Wikipedia's list where the parliament's site
refuses automated reading. fetch_official.py runs these beside its open-data adapters, with the same weekly routine.

PAGES has one row per house: country, words of the house's name ('' for joint or for a parliament with one house), the
address, how to read it, and the fewest committees that make a believable list. A page that gives fewer is not used and
the last good list stays. When a new term moves a page, change its address here."""
import html, os, re, sys, urllib.parse as up
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(os.path.dirname(HERE), 'officials-tools'))
import wikitables as WT
get = None      # fetch_official.py puts its own reader here

def page(url):
    b = get(up.quote(url, safe=":/?=&%#+,;@!$'()*~[]"), 'text/html,*/*'); m = re.search(rb'charset=["\']?([\w-]+)', b[:3000])
    try: s = b.decode(m[1].decode() if m else 'utf8', 'replace')
    except LookupError: s = b.decode('utf8', 'replace')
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
    return json.loads(get('https://%s/w/api.php?%s' % (p.netloc, up.urlencode(q))))['query']['pages'][0]['revisions'][0]['slots']['main']['content']
def wtable(sec, col, skip=r'$^', pre=''):
    def go(url):
        out = {}
        for t in WT.tables(wikitext(url)):
            i = [k for k, h in enumerate(t['heads']) if re.search(col, h, re.I)]
            if not i or not re.search(sec, t['sec'], re.I): continue
            for r in t['body']:
                n = re.sub(r'\([^)]*\)$|\[[^\]]*\]', '', r[i[0]]['t']).strip(' /') if len(r) > i[0] else ''
                if 3 < len(n) < 200 and not re.fullmatch(r'[\d\W]+', n) and not re.search(skip, n) and len({c['t'] for c in r}) > 1: out.setdefault(n.lower(), (pre + n, url))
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
ZA = {'Portfolio': 'National Assembly', 'Select': 'National Council of Provinces'}
WP = 'https://%s.wikipedia.org/wiki/%s'
PAGES = [
 ('ARG', 'Senate', 'https://www.senado.gob.ar/parlamentario/comisiones/?active=permanente', links(r'/comisiones/info/\d+', skip=r'^(Administradora|Comité Nacional|Consejo|Jurado)'), 25),
 ('ARG', 'Chamber of Deputies', 'https://www.hcdn.gob.ar/comisiones/permanentes/', links(r'/comisiones/permanentes/c\w+', skip=r'(?i)^(permanentes|especiales|buscador|agenda)'), 30),
 ('AZE', '', 'https://meclis.gov.az/cat-comit.php?cat=55&lang=az', links(r'news-comit\.php\?id=\d+', want='komitəsi'), 10),
 ('BLR', 'Council', 'https://www.sovrep.gov.by/ru/senators-ru/viewCommittee/', links(r'viewCommittee/pk-', cut=r'^Деятельность |Подробнее.*$', want='омисси'), 4),
 ('BOL', 'Chamber of Deputies', 'https://diputados.gob.bo/comisiones-y-comites/', links(r'diputados\.gob\.bo/', want=r'^Comisión (de|en) '), 9),
 ('CUB', '', 'https://www.parlamentocubano.gob.cu/en/commissions', links(r'/en/', want='Commission', skip='^Commissions$'), 7),
 ('CYP', '', 'https://www.parliament.cy/el/general-information/composition/parliamentary-committees-', links(r'parliamentary-committees-/', want='Επιτροπή', skip='Έγγραφα'), 12),
 ('EST', '', 'https://www.riigikogu.ee/riigikogu/komisjonid/', links(r'/komisjonid/[^/]+/?$', cut=r'^(.+?) \1.*$', sub=r'\1', want=r'^[A-ZÕÄÖÜ].*(komisjon|eritkomisjon)$'), 9),
 ('GHA', '', 'https://www.parliament.gh/committees', links(r'committees\?com=\d+', cut=r' \d+ Members.*$', skip='Committee of the Whole'), 25),
 ('GMB', '', 'https://assembly.gm/members/committees', links(r'/members/committees/', cut=r' (Standing|Select|Total|Sessional|Joint|Special|Ad ?hoc|Monitoring)? ?\d* ?(Total )?Members.*$', want='.', skip=r'Parliament|ECOWAS|Union|Assembly \(|Delegation|^View'), 12),
 ('GRC', '', 'https://www.hellenicparliament.gr/en/Koinovouleftikes-Epitropes/Katigories/', links(r'CommiteeDetailView\?CommitteeId='), 12),
 ('GTM', '', 'https://www.congreso.gob.gt/comisiones_ordinarias', links(r'gob\.gt/', cut=r'(?i)^ver más$', want=r'(?i)^(comisión )?(de|del|para) |^Comisión '), 20),
 ('GUY', '', 'https://parliament.gov.gy/committee-business/committees', lines(r'^((Parliamentary|Public|Statutory|Assembly|Standing) .*Committee( |$)|Committee (on Appoint|of Sel|of Priv))', skip=r' (has|considers|is|shall|nominates|have) |^Parliamentary (Committees|Standing Committees)$'), 8),
 ('HRV', '', 'https://www.sabor.hr/hr/radna-tijela/odbori-i-povjerenstva', links(r'/radna-tijela/', want=r'^(Odbor|Mandatno|Povjerenstvo|Nacionalno|Vijeće)', skip=r'^Odbori'), 20),
 ('IRL', '', 'https://www.oireachtas.ie/en/committees/', links(r'/en/committees/34/[^/]+/?$', cut=r' \(Cathaoirleach.*$', want='Committee|Group'), 25),
 ('JPN', 'House of Representatives', 'http://www.shugiin.go.jp/internet/itdb_iinkai.nsf/html/iinkai/list.htm', links(r'html/iinkai/', want='(委員会|審査会|審議会)$'), 12),
 ('KEN', 'National Assembly', 'https://www.parliament.go.ke/index.php/the-national-assembly/committees/departmental-committees', links(r'(national-assembly/committees?/|/committees/tourism)', skip=r'(?i)^(committees|departmental committees|other committees|select committees|house keeping.*|audit.*committees|report.*|.*members)$'), 15),
 ('LBN', '', 'https://www.lp.gov.lb/Committees', links(r'ViewContentRecords\.aspx\?id=', want='^(ال)?لجنة'), 10),
 ('LBY', 'House of Representatives', 'https://parliament.ly/اللجان-الدائمة-بمجلس-النواب/', lines(r'^(لجنة|اللجنة) .{5,}', skip='اللجنة$'), 15),
 ('LUX', '', 'https://www.chd.lu/fr/commissions', links(r'/fr/commission/', skip='Toutes les'), 15),
 ('MAR', 'House of Councillors', 'https://www.chambredesconseillers.ma/ar/تركيبة-و-أشغال-اللجان', links(r'/ar/', want='^لجنة '), 5),
 ('MDG', 'National Assembly', 'https://www.assemblee-nationale.mg/commissions/', lines(r'^Commission (d|É|É|J)', skip=r'parlementaire'), 25),
 ('MEX', 'Chamber of Deputies', 'http://sitl.diputados.gob.mx/LXVI_leg/listado_de_comisioneslxvi.php?tct=1', links(r'integrantes_de_comision'), 35),
 ('MUS', '', 'https://mauritiusassembly.govmu.org/mauritiusassembly/index.php/committees-2024/', lines(r'^(The .* Committee|The Committee of Selection|Select Committee .*)$', skip='^Select Committees|to consider|Composition'), 5),
 ('NLD', 'Senate', 'https://www.eerstekamer.nl/commissies', links(r'/commissies/\w', cut=r' \([A-Z&/\- ]+\)$', skip='Commissies|commissies'), 10),
 ('NRU', '', 'https://www.nauru.gov.nr/parliament-of-naoero/parliamentary-committees/standing-committees.aspx', lines(r'^[A-Z][A-Za-z ]+ Committee$'), 6),
 ('OMN', 'Shura', 'https://www.shura.om/committee', links(r'CommitteeDetails\?id=', cut=r' نوع اللجنة.*$'), 6),
 ('OMN', 'State', 'https://www.statecouncil.om/Committee', links(r'CommitteeDetails\?id=', cut=r' نوع اللجنة.*$', want='لجنة|اللجنة'), 4),
 ('PER', 'Chamber of Deputies', 'https://diputados.congreso.gob.pe/comisiones/', links(r'/comisiones/\d{4}', cut=r' \d+ integrantes.*$', skip='^Ver'), 12),
 ('PER', 'Senate', 'https://senado.congreso.gob.pe/comisiones/', links(r'/comisiones/\d{4}/[^/]+/?$', cut=r' \d+ integrantes.*$', skip='^Ver'), 7),
 ('PRY', 'Chamber of Deputies', 'https://diputados.gov.py/comisiones/comisiones-permanentes', links(r'silpy\.congreso\.gov\.py/', cut=r'^\d+\. *', want=r'^[A-ZÁÉÍÓÚ]'), 25),
 ('SOM', 'House of the People', 'https://parliament.gov.so/committees/', links(r'parliament\.gov\.so/', want=r'(?i)committee|commission|affairs|rights|sites|social', skip=r'^(Committees|Follow)$'), 10),
 ('SUR', '', 'https://www.dna.sr/politiek-college/commissies/', links(r'/vaste-commissies/'), 10),
 ('TTO', '', 'https://www.ttparliament.org/committees/find-committees/', links(r'/committees/show/', cut=r'^\d+\. *'), 8),
 ('TUN', 'Assembly', 'https://www.arp.tn/commissions/fixe', links(r'/commissions', want='^لجنة '), 9),
 ('TZA', '', 'https://www.parliament.go.tz/committee-composition-list', links(r'bunge\.go\.tz/committees/', want='^Kamati'), 12),
 ('VUT', '', 'https://parliament.gov.vu/parliamentary-committees/public-accounts', links(r'/parliamentary-committees/[^/]+$', skip='^Committee'), 4),
 ('ZAF', ZA, 'https://www.parliament.gov.za/committee-chairpersons', links(r'/committee-details/'), 30),
 ('AUS', '', WP % ('en', 'Australian_House_of_Representatives_committees'), wtable('List of House', '^Committee', skip='Federation Chamber|Committees'), 15),
 ('AUS', 'Senate', WP % ('en', 'Australian_Senate_committees'), aus_senate, 6),
 ('BGR', '', WP % ('en', '52nd_National_Assembly_of_Bulgaria'), wtable('Permanent Committees', '^Committee'), 12),
 ('ESP', 'Congress of Deputies', WP % ('es', 'Comisiones_de_las_Cortes_Generales'), wtable('Congreso de los Diputados', '^Nombre'), 15),
 ('ESP', 'Senate', WP % ('es', 'Comisiones_de_las_Cortes_Generales'), wtable('> Senado', '^Comisión', skip='conjuntas'), 15),
 ('IND', '', WP % ('en', 'List_of_committees_of_the_Parliament_of_India'), wtable('standing committees', '^Committee'), 25),
 ('NZL', '', WP % ('en', 'New_Zealand_House_of_Representatives_committees'), wtable('54th Parliament', '^Committee'), 12),
 ('PHL', 'House of Representatives', WP % ('en', 'List_of_Philippine_House_of_Representatives_committees'), wtable('.', '^Committee'), 45),
 ('PHL', 'Senate', WP % ('en', 'List_of_Philippine_Senate_committees'), wtable('Standing', '^Committee'), 25),
 ('RUS', 'State Duma', WP % ('ru', 'Комитеты_Государственной_думы_IX_созыва'), wheads(r'^Комитет Госуда'), 20),
 ('THA', 'House of Representatives', WP % ('en', 'Parliamentary_committees_of_Thailand'), wlist(r'== *House of Representatives *==', r'== *Senate'), 25),
 ('VEN', '', WP % ('es', 'Comisiones_de_la_Asamblea_Nacional_de_Venezuela'), wtable('2024-2025', '^Comisión'), 10),
]
def reader(rows):
    def go():
        out = []
        for iso, house, url, fn, least in rows:
            got = fn(url)
            if len(got) < least: raise ValueError('%d committees at %s, expected %d or more' % (len(got), url[:70], least))
            wiki = 'wikipedia.org' in url
            for n, u in got:
                h = next((v for k, v in house.items() if n.startswith(k)), '') if isinstance(house, dict) else house
                out.append({'iso': iso, 'house': h, 'n': n, 'web': '' if wiki else u, 'src': 'Wikipedia, ' + up.unquote(url.split('/wiki/')[1]).replace('_', ' ') if wiki else "The parliament's own website", 'srcu': url})
        return out
    return go
ADAPTERS = {'%s-%s' % (r[0], (r[1] if isinstance(r[1], str) else '') or 'pages'): reader([r]) for r in PAGES}
