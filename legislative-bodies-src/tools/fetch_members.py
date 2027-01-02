"""Read the sitting members of houses that OpenSanctions lacks, from Wikipedia's member lists and parliaments' own pages.

  python3 fetch_members.py [--local DIR] [--only ISO3,ISO3]      -> ../data/members_read.json

Each entry of SOURCES is one house: country, title of the post, the seats it has, where to read it and how. A list is
accepted only if it has between 60% and 112% of the seats; otherwise the last good copy stays, with the date it was read.
data/members_hand.json adds the lists that were found once and cannot be re-read; each has a month to look again.
refresh_members.py puts these lists into officials/. A new parliament after an election often gets a new Wikipedia page:
when a source stops passing the check, or the term in its title has ended, change its entry here.
--local reads saved wikitext files from DIR and is for testing without a network."""
import datetime, glob, html, json, os, re, sys, time, unicodedata, urllib.error, urllib.parse, urllib.request
HERE = os.path.dirname(os.path.abspath(__file__)); SRC = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(SRC, 'officials-tools'))
import wikitables as WT
UA = {'User-Agent': 'legislature-list-reader/1.0 (weekly public map build; one request at a time)'}
OUT = os.path.join(SRC, 'data', 'members_read.json')
HAND = os.path.join(SRC, 'data', 'members_hand.json')
LOCAL = sys.argv[sys.argv.index('--local') + 1] if '--local' in sys.argv else None
ONLY = sys.argv[sys.argv.index('--only') + 1].split(',') if '--only' in sys.argv else None
TODAY = datetime.date.today().isoformat()

def get(url, limit=8000000):
    if LOCAL: raise Exception('not read in a local test')
    err = None
    for t in range(4):
        try:
            time.sleep(1.2)
            return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=45).read(limit)
        except urllib.error.HTTPError as e:
            err = e
            if e.code != 429 and e.code < 500: break
            time.sleep(min(90, int(e.headers.get('Retry-After') or 0) or 15 * (t + 1)))
        except Exception as e: err = e; time.sleep(5 * (t + 1))
    raise err

def wikitext(lang, title):
    if LOCAL:
        for f in glob.glob(LOCAL + '/*_%s_*' % lang):
            if re.sub(r'\W+', '_', title)[:44] in f: return open(f, encoding='utf8').read()
        raise Exception('no local copy')
    u = 'https://%s.wikipedia.org/w/api.php?' % lang + urllib.parse.urlencode({'action': 'query', 'prop': 'revisions', 'rvprop': 'content', 'rvslots': 'main', 'titles': title, 'redirects': 1, 'format': 'json', 'formatversion': 2})
    return json.loads(get(u))['query']['pages'][0]['revisions'][0]['slots']['main']['content']

BADNAME = re.compile(r"^(vacant|vacancy|résultats|occupied|tbd|tba|n/?a|none|—|-|–|\?|total|shah?gher|شاغر)|\d{3}", re.I)
def name(s):
    s = re.sub(r'\([^)]*\)|\[[^\]]*\]|\b\d+px\b', ' ', unicodedata.normalize('NFKC', s)); s = [p for p in s.split(' / ') if p.strip(' /')]
    s = re.sub(r'\s+', ' ', s[0] if s else '').strip(' /*†‡#–—-.,:;'); s = re.sub(r'^(the )?(rt\.? )?(hon(ou?rable)?|sen(ator)?|dr|mr|mrs|ms|prof|eng|h\.e)\b\.?\s+', '', s, flags=re.I)
    m = re.match(r'^([^,]+), ([^,]+)$', s); s = m[2] + ' ' + m[1] if m else s
    return '' if BADNAME.search(s) or len(s) < 4 or ' ' not in s else s
def party(cells):
    for c in reversed(cells):
        t = re.sub(r'\((?:\d+|gain|hold)\)|,? No\. ?\d+', '', c['t']).strip(' /–—-')
        if not t:
            m = re.search(r'\{\{\s*(?:party[^|{}]*|[^|{}]*(?:meta/|party )[^|{}]*)\|\s*([^|{}=]+)', c['v'], re.I); t = m[1].strip() if m and '#' not in m[1] else ''
            m = None if t else re.search(r'\{\{\s*legend[^{}]*?\[\[(?:[^\[\]|]*\|)?([^\[\]]*)\]\]', c['v'], re.I); t = m[1].strip() if m else t
        if t and not re.fullmatch(r'[\W\d]*|\d+px', t): return t[:80]
    return ''
def tables(lang, title, specs):
    """specs: (section pattern, name heading, party heading or '', row test or None)"""
    out = []
    for t in WT.tables(re.sub(r'<span[^>]*display: *none[^>]*>[^<]*</span>', '', wikitext(lang, title))):
        for sec, hn, hp, test in specs:
            ni = [i for i, h in enumerate(t['heads']) if re.search(hn, h, re.I)]
            if not ni or not re.search(sec, t['sec'], re.I): continue
            pi = [i for i, h in enumerate(t['heads']) if hp and re.search(hp, h, re.I)]
            for r in t['body']:
                if len(r) <= ni[-1] or (test and not test(dict(zip(t['heads'], [c['t'] for c in r])))): continue
                n = next((x for x in (name(r[i]['t']) for i in reversed(ni)) if x), '')
                if n: out.append([n, party([r[i] for i in pi if i < len(r)])])
            break
    return out
def items(lang, title, start, stop):
    x = WT.strip(wikitext(lang, title)); x = x[re.search(start, x).start():]; e = re.search(stop, x[5:]); x = x[:e.start() + 5] if e else x
    return [[n, ''] for n in (name(WT.clean(re.sub(r'^[*#]+', '', l)).split(' (')[0].split(',')[0].split(' : ')[0]) for l in x.split('\n') if re.match(r'[*#]+ *\S', l)) if n]
def sections(lang, title, skip):       # bulleted names under a heading that gives the party
    x = WT.strip(wikitext(lang, title)); out = []; p = ''
    for l in x.split('\n'):
        h = re.match(r'==+ *(.*?) *==+ *$', l)
        if h: p = WT.clean(h[1]); continue
        n = name(WT.clean(re.sub(r'^[*#]+', '', l)).split(' (')[0]) if p and re.match(r'[*#]+ *\S', l) and not re.search(skip, p) else ''
        if n: out.append([n, '' if 'appointed' in p else p])
    return out
def winners(lang, title, sec, vote=r'Votes'):      # the candidate with most votes in each constituency of a results table
    best = {}
    for t in WT.tables(wikitext(lang, title)):
        H = t['heads']; ci = [i for i, h in enumerate(H) if re.search('Candidate', h)]; vi = [i for i, h in enumerate(H) if re.search(vote, h)]; pi = [i for i, h in enumerate(H) if re.search('Party|party', h)]
        if not re.search(sec, t['sec']) or not ci or not vi: continue
        for r in t['body']:
            if len(r) <= max(ci[-1], vi[0]): continue
            v = re.sub(r'\D', '', r[vi[0]]['t']); n = name(r[ci[-1]]['t'])
            if v and n and int(v) > best.get(r[0]['t'], [0])[0]: best[r[0]['t']] = [int(v), n, party([r[i] for i in pi])]
    return [b[1:] for b in best.values()]
def ticked(lang, title):    # Russian results lists mark the winner with {{ok}} '''[[Surname, Given Patronymic]]''' (party)
    P = {'б': 'беспартийный'}; out = []
    for m in re.finditer(r"\{\{ok\}\} *'''(.*?)''' *(?:\(([^)]*)\))?", wikitext(lang, title)):
        n = name(WT.clean(m[1]))
        if n: out.append([n, P.get(m[2], m[2] or '')])
    return out
def senators_by_county():
    out = []
    for t in WT.tables(wikitext('en', 'Senate of Liberia')):
        if t['sec'] != 'Current members': continue
        for r in t['body']:
            for i in (1, 4):
                if len(r) > i + 1 and name(r[i]['t']): out.append([name(r[i]['t']), party([r[i + 1]])])
    return out
def bundesrat():
    out = []
    for r in re.split(r'\n\|-', wikitext('de', 'Liste der Mitglieder des Bundesrates (Deutschland)')):
        m = re.search(r'\{\{PersonZelle\|([^|{}]+)\|([^|{}]+)', r); p = re.search(r'Parteinamefarbe\|(?:\[\[(?:[^|\]]*\|)?)?([^\]}|]+)', r)
        if m: out.append([m[1].strip() + ' ' + m[2].strip(), p[1].strip() if p else ''])
    return out
def yemen(url):
    out = []
    for k in range(1, 31):
        b = get(url + ('page/%d/' % k if k > 1 else '')).decode('utf8', 'replace')
        out += [[name(html.unescape(x)), ''] for x in re.findall(r'<h2 class="thumb-title"[^>]*> *<a[^>]*>([^<]+)</a>', b)]
    return out
def pdf(url):
    import io, pypdf
    t = '\n'.join(p.extract_text() for p in pypdf.PdfReader(io.BytesIO(get(url))).pages)
    return [[' '.join(w.capitalize() for w in re.sub(r'^Mme ', '', m[1].strip()).split()), ''] for m in re.finditer(r'(?m)^\d{1,3} +((?:Mme )?[^\W\d].+?) *$', t)]
def lines(url):
    b = get(url).decode('utf8', 'replace'); b = re.sub(r'<(script|style)[^>]*>.*?</\1>', '', b, flags=re.S | re.I)
    return [x for x in (re.sub(r'\s+', ' ', html.unescape(x)).strip() for x in re.sub(r'<[^>]+>', '\n', b).split('\n')) if x]
def before(url, mark):      # the line before each line that starts with mark
    L = lines(url); return [[n, ''] for n in (name(L[i - 1]) for i in range(1, len(L)) if re.match(mark, L[i])) if n]
def between(url, a, b, want=r'.', skip=r'$^'):
    L = lines(url); i = next(k for k, x in enumerate(L) if re.search(a, x)); L = L[i + 1:]; j = next((k for k, x in enumerate(L) if re.search(b, x)), len(L))
    return [[n, ''] for n in (name(x) for x in L[:j] if re.search(want, x) and not re.search(skip, x)) if n]
def surname_first(rows):    # "KABORE Emanoël" -> "Emanoël Kabore"
    out = []
    for n, p in rows:
        w = n.split(); up = [x for x in w if x.isupper() and len(x) > 1]; lo = [x for x in w if x not in up]
        out.append([' '.join(lo + ['-'.join(y.capitalize() for y in x.split('-')) for x in up]) if up and lo else n.title() if n.isupper() else n, p])
    return out

def comoros():      # one folded box per constituency; the last column of votes is the deciding round
    best = {}
    for b in re.split(r'\{\{Boîte déroulante/début\|titre=', wikitext('fr', 'Élections législatives comoriennes de 2025'))[1:]:
        place = b.split('}}')[0]; b = b.split('{{Boîte déroulante/fin')[0]; rows = []
        for r in re.split(r'\n\|-[^\n]*', b):
            m = re.match(r'\s*\| *bgcolor[^\n]*\n\|[^\n|]*\|([^\n]+)\n\|[^\n|]*\|([^\n]+)\n(.*)', r, re.S)
            v = re.findall(r'formatnum:(\d+)', m[3]) if m else []
            if v: rows.append([len(v), int(v[-1]), name(WT.clean(m[1])), WT.clean(m[2])])
        if rows: best[place] = max(rows)[2:]
    return list(best.values())
def brunei():      # the box at the foot of the article, which names each sitting member once
    x = wikitext('en', 'Template:Current members of the Legislative Council of Brunei'); x = x[x.index('group1'):x.index('| below')]
    return [[n, ''] for n in (name(WT.clean(m[1])) for m in re.finditer(r'(?m)^\* *(.+)$', x)) if n]
def palau():
    x = wikitext('en', '2024 Palauan general election'); x = x[x.index('=== Senate'):]; x = x[:x.index('=== House')]
    return [[name(WT.clean(m[1])), ''] for m in re.finditer(r'(?m)^\| *([^|\n]*(?:\[\[[^\]]*\]\])?[^|\n]*?) *\|\|[^\n]*\|\| *Elected', x)]
def ethiopia(url): return [[name(x['candidate']), '' if x['party'] == 'Independent' else x['party']] for x in json.loads(get(url))]
def burundi(url):
    L = lines(url); i = next(k for k, x in enumerate(L) if re.search('LIST OF SENATORS', x)); out = []
    for k in range(i, min(i + 120, len(L) - 1)):
        if re.fullmatch(r'\d{1,2}', L[k]) and len(L[k + 1]) < 90 and (m := re.match(r'^(?:Très )?Hon.*?((?:[A-Z]{3,} ?)+ .*)$', L[k + 1].split('Sénat ')[-1] if 'Sénat ' in L[k + 1] else L[k + 1]) or re.match(r'^((?:[A-Z]{3,} )+.*)$', L[k + 1].split('Sénat ')[-1])): out.append([m[1].strip(), ''])
    return surname_first(out)
def lesotho(url):
    out = []
    for k in ('', '?paged521=2', '?paged521=3'): out += [[name(m[1]), ''] for m in (re.match(r'^(?:Hon\.?|Dr\.?) (.+?)(?: Principal Chief .*)?$', x) for x in lines(url + k)) if m]
    return out
def honourable(url): return [[name(m[1]), ''] for m in (re.match(r'^The Honou?rable (.+)$', x) for x in lines(url)) if m]

now = lambda *ks: (lambda r: not any(r.get(k, '').strip() for k in ks))
W = lambda lang, title, *specs: ('https://%s.wikipedia.org/wiki/%s' % (lang, urllib.parse.quote(title.replace(' ', '_'))), lambda: tables(lang, title, specs))
LI = lambda lang, title, a, b: ('https://%s.wikipedia.org/wiki/%s' % (lang, urllib.parse.quote(title.replace(' ', '_'))), lambda: items(lang, title, a, b))
WIKI = lambda lang, title: 'https://%s.wikipedia.org/wiki/%s' % (lang, urllib.parse.quote(title.replace(' ', '_')))
O = lambda url, fn: (url, lambda: fn(url))
# country, post, seats, (address, reader), what it replaces: '' = every list the country has, or a pattern for one post, or '$^' = only add
SOURCES = [
 ('SYR', "Member of the People's Assembly of Syria", 210, W('en', "List of members of the People's Assembly (Syria), 2026–present", ('Elected|Appointed', r'^Name', r'^Party', None)), ''),
 ('MRT', 'Member of the National Assembly of Mauritania', 176, W('ar', 'الجمعية الوطنية الموريتانية العاشرة', ('النواب', 'النائب', 'الانتماء', None)), ''),
 ('MLI', 'Member of the National Transitional Council of Mali', 147, LI('fr', 'Conseil national de transition (Mali)', r'== *Membres *==', r'\n== *[A-Z][^=]*==\n'), ''),
 ('IRN', 'Member of the Islamic Consultative Assembly', 290, W('en', "List of Iran's parliament representatives (12th term)", ('', r'^Name', r'faction', None)), ''),
 ('DOM', 'Member of the Chamber of Deputies of the Dominican Republic', 190, W('en', 'Chamber of Deputies of the Dominican Republic', (r'^Current', r'^Deputy', r'^Party', None)), 'Chamber'),
 ('DOM', 'Member of the Senate of the Dominican Republic', 32, W('en', 'Senate of the Dominican Republic', (r'^Current', r'^Senator', r'^Party', None)), 'Senate'),
 ('DNK', 'Member of the Folketing', 179, W('en', 'List of members of the Folketing, 2026–present', (r'members elected', r'^Name', r'^Party', None)), ''),
 ('ESP', 'Member of the Congress of Deputies', 350, W('en', 'List of members of the 15th Congress of Deputies', (r'List', r'^Name', r'^Party list', now('End'))), 'Congress'),
 ('GIN', 'Member of the Senate of Guinea', 81, W('fr', 'Liste des sénateurs guinéens de 2026 à 2032', ('', r'^Sénateur', r'^Parti', None)), 'Senate'),
 ('HRV', 'Member of the Croatian Parliament', 151, W('en', 'List of members of the Sabor, 2024–present', (r'MPs by party', r'^Name', r'^Party', None)), ''),
 ('PNG', 'Member of the National Parliament of Papua New Guinea', 118, W('en', 'Members of the National Parliament of Papua New Guinea, 2022–2027', ('Members', r'^Member$', r'^Party', lambda r: 'resent' in r.get('Term in office', ''))), ''),
 ('SRB', 'Member of the National Assembly of Serbia', 250, W('en', '15th National Assembly of Serbia', (r'^Members', r'^Name', r'^(Nominated|Party)', None)), ''),
 ('UKR', "People's Deputy of Ukraine", 450, W('en', 'List of members of the parliament of Ukraine, 2019–present', (r'Party list People', r'^Deputy', r'^Party list', None), (r'Single-mandate', r'^Deputy', r'^Party', None)), ''),
 ('WSM', 'Member of the Legislative Assembly of Samoa', 51, W('en', 'List of members of the Legislative Assembly of Samoa (2025–2030)', ('Members', r'^Name', r'^Party', None)), ''),
 ('ZMB', 'Member of the National Assembly of Zambia', 280, W('en', 'List of members of the National Assembly of Zambia (2026–2031)', (r'List of members of p', r'^(Members Name|Member$|Name)', r'Party', None)), ''),
 ('ZAF', 'Permanent delegate to the National Council of Provinces', 54, W('en', 'List of National Council of Provinces members of the 28th Parliament of South Africa', ('NCOP', r'^Member', r'^Party', None)), 'Council of Provinces'),
 ('ATG', 'Member of the Senate of Antigua and Barbuda', 17, W('en', 'List of members of the Senate (Antigua and Barbuda)', ('List of senators', r'^Senator', r'^Party', None)), 'Senate'),
 ('DMA', 'Member of the House of Assembly of Dominica', 32, W('en', 'House of Assembly of Dominica', (r'^Representatives', r'^Representative', r'^Party', None), (r'^Senators', r'^Senator', r'^Party', None)), ''),
 ('BEN', 'Member of the Senate of Benin', 25, LI('fr', 'Sénat (Bénin)', r'\n\*+ *\[\[Nicéphore Soglo', r'\n== *(Notes|Voir|Réf)'), 'Senate'),
 ('CUB', "Deputy to the National Assembly of People's Power", 470, O('https://www.parlamentocubano.gob.cu/diputados', lambda u: before(u, r'Cargo:')), ''),
 ('BFA', "Member of the People's Legislative Assembly of Burkina Faso", 71, O('https://www.assembleenationale.bf/depute/depute', lambda u: surname_first(between(u, r'^Liste des deput', r'Nous Contacter|^←', want=r'[A-Z]{2}', skip=r'^Pr[ée]sident|peuple'))), ''),
 ('COD', 'Member of the Senate of the Democratic Republic of the Congo', 109, O('https://www.senat.cd/vos-senateurs/les-109-senateurs/', lambda u: surname_first(before(u, r'Sénat(eur|rice)$'))), 'Senate'),
 ('DEU', 'Member of the Bundesrat', 69, (WIKI('de', 'Liste der Mitglieder des Bundesrates (Deutschland)'), bundesrat), 'Bundesrat'),
 ('LBR', 'Senator in the Legislature of Liberia', 30, (WIKI('en', 'Senate of Liberia'), senators_by_county), 'Senat'),
 ('NAM', 'Member of the National Assembly of Namibia', 104, (WIKI('en', 'List of members of the 8th National Assembly of Namibia'), lambda: sections('en', 'List of members of the 8th National Assembly of Namibia', 'References')), 'National Assembly'),
 ('BLR', 'Member of the House of Representatives of Belarus', 110, (WIKI('ru', 'Палата представителей Национального собрания Беларуси VIII созыва'), lambda: ticked('ru', 'Палата представителей Национального собрания Беларуси VIII созыва')), 'House'),
 ('JAM', 'Member of the House of Representatives of Jamaica (elected in 2025)', 63, (WIKI('en', '2025 Jamaican general election'), lambda: winners('en', '2025 Jamaican general election', 'By constituency')), 'House'),
 ('VCT', 'Elected member of the House of Assembly of Saint Vincent and the Grenadines', 15, (WIKI('en', '2025 Vincentian general election'), lambda: winners('en', '2025 Vincentian general election', 'By constituency')), '^Elected'),
 ('TCD', 'Member of the National Assembly of Chad', 188, O('https://data.ipu.org/app/uploads/Chad_List-of-Deputies-2025-2029.pdf', pdf), 'National Assembly'),
 ('YEM', 'Member of the House of Representatives of Yemen', 301, O('https://parliament-ye.com/index.php/category/members-of-parliament/', yemen), ''),
 ('ETH', "Member of the House of People's Representatives of Ethiopia", 547, O('https://raw.githubusercontent.com/frectonz/rep.et/main/election-7/representatives.json', ethiopia), ''),
 ('COM', 'Member of the Assembly of the Union of the Comoros', 33, (WIKI('fr', 'Élections législatives comoriennes de 2025'), comoros), ''),
 ('BRN', 'Member of the Legislative Council of Brunei', 45, (WIKI('en', 'Legislative Council of Brunei'), brunei), ''),
 ('PLW', 'Member of the Senate of Palau (elected in 2024)', 15, (WIKI('en', '2024 Palauan general election'), palau), 'Senat(e|or) '),
 ('BDI', 'Member of the Senate of Burundi', 13, O('https://senat.bi/en/', burundi), 'Senat'),
 ('LSO', 'Member of the Senate of Lesotho', 33, O('https://senate.parliament.ls/members/', lesotho), 'Senat'),
 ('VCT', 'Senator in the House of Assembly of Saint Vincent and the Grenadines', 6, O('https://assembly.gov.vc/assembly/index.php/senators', honourable), '^Senator'),
]
def key(s): return ' '.join(sorted(w for w in re.sub(r'[^\w ]', ' ', ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if not unicodedata.combining(c))).split() if len(w) > 1))
def main():
    old = {(x['iso'], x['l']): x for x in json.load(open(OUT, encoding='utf8'))} if os.path.exists(OUT) else {}
    res = []; bad = 0
    for iso, label, seats, (url, fn), repl in SOURCES:
        prev = old.get((iso, label))
        if ONLY and iso not in ONLY:
            if prev: res.append(prev)
            continue
        try:
            seen = {}
            for n, p in fn():
                if n and key(n) not in seen: seen[key(n)] = [n, p]
            m = sorted(seen.values(), key=lambda x: key(x[0]))
            if not 0.6 * seats <= len(m) <= 1.12 * seats: raise Exception('%d names for %d seats: %s' % (len(m), seats, m[:4]))
            res.append({'iso': iso, 'l': label, 'seats': seats, 'url': url, 'src': 'wl' if 'wikipedia.org' in url else 'od' if 'githubusercontent' in url else 'of', 'replaces': repl, 'read': TODAY, 'm': m})
            print('ok  ', iso, len(m), 'of', seats, label, '| with party', sum(1 for x in m if x[1]), '|', m[0], m[len(m) // 2], m[-1], flush=True)
        except Exception as e:
            bad += 1; print('KEPT' if prev else 'NONE', iso, label, type(e).__name__, str(e)[:300], flush=True)
            if prev: res.append(prev)
    # lists found once, in the press or a gazette, for houses with no page that can be re-read (data/members_hand.json)
    have = {(x['iso'], x['l']) for x in res}
    for x in json.load(open(HAND, encoding='utf8')):
        if (x['iso'], x['l']) not in have: res.append(x)
        if x['until'] <= TODAY[:7]: print('members to look up again:', x['iso'], x['l'], 'list of', x['read'])
    json.dump(res, open(OUT, 'w', encoding='utf8'), ensure_ascii=False, separators=(',', ':'))
    print(len(res), 'lists,', sum(len(x['m']) for x in res), 'names,', bad, 'not read')
if __name__ == '__main__': main()
