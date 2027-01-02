"""Who leads each court, audit office, election body, ombudsman and anti-corruption agency: reading rules.

Three records are read: the fact box of the office's own Wikipedia article, the fact box of the article on the post
("Chief Justice of Kenya"), and Wikidata's dated record of who holds the post. choose() settles between them."""
import sys, os, re, json, time, html, datetime, unicodedata, collections, urllib.parse as up
import house_boxes as H

def box(s):
    """Every field of the article's first fact box, and its kind."""
    s = H.clean(s); m = re.search(r'\{\{\s*(?:Infobox|Ficha de|Infocaja|Info/|Infobox[ _]+)[ _]*([^|\n}]*)', s, re.I)
    if not m: return '', {}
    d, i = 0, m.start()
    while i < len(s):
        if s[i:i + 2] == '{{': d += 1; i += 2; continue
        if s[i:i + 2] == '}}':
            d -= 1; i += 2
            if d == 0: break
            continue
        i += 1
    f = {}
    for p in H.depth_split(s[m.start():i][2:-2], '|')[1:]:
        if '=' in p:
            k, v = p.split('=', 1)
            if v.strip(): f[re.sub(r'[ _]+', '_', k.strip().lower())] = v.strip()
    return m[1].strip().lower(), f
# the one who leads; not a deputy, a minister, a registrar or whoever appoints them
TOP = re.compile(r"(?i)chief justice|\bpresident|presidente|président|\bchair|auditor[- ]?general|comptroller|contralor|controller|commissioner|ombud|defensor|defender|provedor|mediator|médiateur|protector|\bhead\b|director|prosecutor|inspector|chief (judge|magistrate|elect)|auditor|procurator|secretary[- ]general|first president|governor|state comptroller|leader|chief executive|general secretary|elections? (supervisor|officer)|supervisor|librarian|lord president")
NOTTOP = re.compile(r"(?i)deputy|vice|\bassistant|associate|registrar|minister|member|puisne|justices$|commissioners$|parent|spokes|acting (deputy|vice)|formerly|advocate|attorney|council of|responsible|secretary$|budget|senior judge|clerk|first lady|founder|king|emir|sultan|appoint")
NOTNAME = re.compile(r"(?i)vacan|\btbd\b|unknown|^none|^n/?a$|to be|incumbent|currently|list of|court|commission|office|republic|government|\bnot\b|ministry|article|\d{3}|president of|chief justice$|^(the )?(chair|president|auditor)|since|see |website|council|members|elected|appointed|assembly|university|royal highness|\bof the (netherlands|united)|majesty")
TITLES = r"(?i)^((the |his |her )?(rt\.?|right)? ?hon(ou?rable)?\.?( (mr|mrs|ms|lady|dr)\.?)?|(mr|mrs|ms) justice|lady justice|(chief |senior |acting |retired )?(justice|judge)|lord justice|dr\.?|prof(essor)?\.?|mr\.?|mrs\.?|ms\.?|h\.?e\.?|his excellency|her excellency|adv(ocate)?\.?|sheikh|eng\.?|lic\.?|gen(eral)?\.|maj(or)?\.? gen(eral)?\.?|lt\.? gen(eral)?\.?|col(onel)?\.?|brig(adier)?\.?|sir|dame|dato'? |datuk |tan sri|tun |chief justice|sh\.?|shri|smt\.?|ing\.|cpa|excmo\.?|don|acting|hc|judr\.?|ambassador|ma[iî]tre|mme\.?|m\.(?= )|pol\.? gen\.?|lt gen|police quaestor|u(?= hla)|mgr\.?|thẩm phán)\s+"
def name(v):
    v = re.sub(r'(?i)\{\{\s*(?:plainlist|ubl|unbulleted list|nowrap|small|nobold)\s*\|', '', v) if v.count('{{') > v.count('}}') else v
    out = []
    for x in re.split(r'\n|\s*;\s*', H.text(v)):
        acting = bool(re.search(r'(?i)\b(acting|interim|ad interim|a\.i\.)\b', x))
        x = H.plain(x, True) if '⟦' in x and '#' not in x else H.plain(x); x = re.sub(r'\s*[\(\[].*$', '', x); x = re.split(r'(?i), (?=(?:[A-Z]{2,}\b|since|from|former|chief|president|chair|acting|ph|esq|sc\b|j\b|cj\b|lord|baron))| since | – | — ', x)[0]
        for _ in range(4): x = re.sub(TITLES, '', x.strip(' ,.'))
        x = re.sub(r"(?i),? \b(SC|KC|QC|CJ|JSC|J|GBM|GBS|EGH|CBS|PhD|MBE|OBE|CBE|GCMG|KBE|AC|AO|AM|Esq|CPA|FCA|SAN|OFR|CFR|CON|FSS|QPM|LL\.?D|C\.?B\.?E\.?)\b\.?", '', x).strip(' ,.'); x = re.sub(r'(?i) (volunteer reserve decoration|chair\w*)$', '', x)
        x = re.sub(r'\b[A-Z]{4,}\b', lambda m: m[0].capitalize(), x)
        if 4 < len(x) < 55 and not NOTNAME.search(x) and re.search(r'\w\s+\w', x) and not re.search(r'[=|{}<>\[\]:/]', x): out.append((x, acting))
        if out: break
    return out[0] if out else ('', False)
PAIRS = [('chiefjudgetitle%s', 'chiefjudgename%s'), ('leader_title%s', 'leader_name%s'), ('chief%s_position', 'chief%s_name'), ('leader_title_%s', 'leader_name_%s'), ('head%s_title', 'head%s'), ('leadertitle%s', 'leadername%s'), ('cargo%s', 'nombre%s')]
ALONE = ['chief_justice', 'chief_judge', 'president', 'chairman', 'chairperson', 'chair', 'chairwoman', 'head', 'director', 'commissioner', 'chief_commissioner', 'auditor_general', 'ombudsman', 'presidente', 'président', 'president_name', 'chief_electoral_commissioner', 'chief_election_commissioner', 'executive_director', 'director_general', 'first_president', 'leader', 'key_people', 'titular', 'contralor']
def from_office(s):
    """(post, name, acting) from the article on the office itself"""
    kind, f = box(s)
    if not f or f.get('abolished') or f.get('dissolved') or f.get('dissolution') or f.get('defunct'): return None
    for a, b in PAIRS:
        for i in ('', '1', '2', '3'):
            n = f.get(b % i); t = H.plain(H.text(f.get(a % i, '') or ('Chief Justice' if 'judge' in a and not i else '')))
            if n and t and TOP.search(t) and not NOTTOP.search(t):
                x, act = name(n)
                if x: return (t[:80], x, act or bool(re.search('(?i)acting|interim', t)))
    for k in ALONE:
        if k in f:
            v = f[k]; t = k.replace('_', ' ').replace(' name', '').capitalize()
            if k == 'key_people':
                v = next((l for l in re.split(r'\n|<br ?/?>|⟧, ', H.text(v)) if TOP.search(l) and not NOTTOP.search(l)), ''); m = re.search(r'\(([^()]+)\)|, ([^,]+)$', H.plain(v)); t = (m and (m[1] or m[2]) or '')[:60]
                if not v or not t: continue
            x, act = name(v)
            if x: return (t, x, act)
    return None
def from_post(s, title):
    """(post, name, acting, since) from the article on the post"""
    kind, f = box(s)
    if not f or f.get('abolished') or f.get('last') or not f.get('incumbent'): return None
    x, act = name(f['incumbent']); y = re.search(r'\b(19|20)\d\d\b', H.plain(H.text(f.get('incumbentsince', ''))))
    return (title, x, act or bool(re.match('(?i)y', f.get('acting', ''))), y[0] if y else '') if x else None
def key(n):
    n = unicodedata.normalize('NFKD', n).encode('ascii', 'ignore').decode().lower(); return [w for w in re.findall(r'[a-z]+', n) if len(w) > 1]
def same(a, b):
    a, b = key(a), key(b); return bool(a and b) and (len(set(a) & set(b)) >= 2 or a[-1] == b[-1] and a[0][0] == b[0][0])

THIS = datetime.date.today().year
def left(s, who):
    """does the article's own list say this person's time is over? -> (over, the one it names as sitting now)"""
    b = re.sub(r'(?s)\[\[(?:[^\[\]|]*\|)?([^\[\]]*)\]\]', r'\1', re.sub(r"'{2,}|\{\{ill\|([^|}]*)[^}]*\}\}", lambda m: m[1] or '', H.clean(s))); k = re.escape(who.split()[-1]); over = now = False
    for m in re.finditer(r'(?<!\w)%s(?!\w)[^\n(]{0,12}\(([^()\n]{4,90})\)' % k, b):
        y = m[1]
        if re.search(r'(?i)present|incumbent|current|[–-]\s*$', y): now = True
        elif re.search(r'(19|20)\d\d\)?[^,;]*?(–|-|to|until)[^,;]*?(20[12]\d)\s*$', y) and THIS - 6 <= int(y.strip()[-4:]) <= THIS: over = True
    m = re.search(r"(?m)((?:19|20)\d\d)\s*[–-]\s*((?:20)[12]\d)\s*:\s*[^\n:]{0,20}%s(?!\w)" % k, b); over |= bool(m and int(m[2]) <= THIS)
    if now or not over: return False, ''
    N = {name(m[1])[0] for m in re.finditer(r"(?m)^[*#:\s]*(?:\d+\.\s*)?([^\n()|]{5,60}?)\s*\((?:[^()\n]*\s)?20\d\d\s*[–-]\s*(?:present|incumbent)", b)} | {name(m[1])[0] for m in re.finditer(r"(?mi)^[*#:\s]*since\s+(?:\w+\s+)?20\d\d\s*:\s*([^\n,(]{5,60})", b)}
    N.discard(''); return True, N.pop() if len(N) == 1 else ''

def old(d, days): return d < (datetime.date.today() - datetime.timedelta(days=days)).isoformat()
def choose(office, post, holders, text=False, gone=()):
    """office, post: (article title, text, day last changed) or None; holders: [(since, name)], newest first
    -> {n, t, acting, a (article or ''), d (day), since}"""
    got = []
    def from_box(s, t): r = from_office(s); return r and r + ('',)
    for src, rd in ((post, lambda s, t: from_post(s, t) or text and prose(s, t)), (office, lambda s, t: from_box(s, t) or text and prose(s, t))):
        if not src or old(src[2], 540): continue
        r = rd(src[1], re.sub(r'\s*\(.*', '', src[0]))
        if not r: continue
        over, nxt = left(src[1], r[1])
        if over and not nxt or any(key(nxt or r[1]) == key(g) for g in gone): continue
        got.append({'n': nxt or r[1], 't': r[0], 'acting': False if nxt else r[2], 'a': src[0], 'd': src[2], 'since': '' if nxt else r[3]})
    top = got[0] if got else None
    if len(got) > 1 and not same(got[0]['n'], got[1]['n']) and (got[1]['d'] > got[0]['d']) and old(got[0]['d'], 150): top = got[1]
    if top and post and not top['since'] and top['a'] != post[0]: top['t'] = re.sub(r'\s*\(.*', '', post[0])
    today = datetime.date.today().isoformat(); H_ = [h for h in holders if not any(key(h[1]) == key(g) for g in gone) and THIS - 6 <= int(h[0][:4] or 0) and h[0] <= today]
    if H_ and (not top or not same(top['n'], H_[0][1]) and not old(H_[0][0], 400) and H_[0][0] > (datetime.date.fromisoformat(top['d']) - datetime.timedelta(days=45)).isoformat()):
        top = {'n': H_[0][1], 't': (top or {}).get('t') or (re.sub(r'\s*\(.*', '', post[0]) if post else ''), 'acting': False, 'a': '', 'd': H_[0][0], 'since': H_[0][0][:4]}
    return top

# ---- the associations' own lists of who heads the audit office of each member country ----
POST = re.compile(r"(?i)^((acting |interim )?(auditor|director of audit|controller|comptroller|judge president|president|pr[ée]sident|chair|first president|contr)[^|]{0,70})$")
def association(h):
    """[(country, name, post)] from a page that writes country, person and post one under another"""
    L = [x.strip() for x in html.unescape(re.sub(r'<[^>]+>', '\n', re.sub(r'(?s)<(script|style).*?</\1>', '', h))).split('\n') if x.strip()]; out = []
    for i in range(2, len(L)):
        if POST.match(L[i]) and len(L[i - 2]) < 45 and not re.search(r'[@:\d]', L[i - 2] + L[i - 1]):
            x, act = name(re.sub(r'\s*\([^()]*\)\s*(?=\w)', ' ', L[i - 1]))
            if x and not re.search(r'(?i)nevis|visit|and the', L[i - 1]): out.append((L[i - 2], x, re.sub(r'\s*\((Actg?|Acting)\.?\)', '', L[i]), act or bool(re.search('(?i)act', L[i].split()[0] + ' '.join(re.findall(r'\(.*?\)', L[i]))))))
    return out

OPEN = re.compile(r"(?i)((?:19|20)\d\d)[^|\n]{0,30}?[–—-]\s*(?:present|incumbent|current|date|to date|now)?\s*\)?\s*$|\b(?:present|incumbent)\b")
def from_list(s, title):
    """(post, name, acting, since) from an article that lists everyone who held the post: the last entry with no end"""
    b = re.sub(r"'{2,}", '', H.clean(s)); rows = []
    b = re.sub(r'(?is)\{\{\s*(?:dts|start date|date)\s*\|(?:format=\w+\|)?([^{}]*)\}\}', lambda m: m[1].replace('|', '-'), b)
    for t in re.findall(r'(?s)\{\|.*?\n\|\}', b):
        for r in re.split(r'\n\|-[^\n]*', t): rows.append([H.text(re.sub(r'^\s*(?:(?:style|align|scope|rowspan|colspan|class|data-\S+|width|bgcolor)\s*=[^|]*\|)+', '', c, flags=re.I)) for c in re.split(r'\n[|!]|\|\||!!', r) if c.strip()])
    for l in re.findall(r'(?m)^[*#]+\s*(.+)$', re.sub(r'(?s)\{\|.*?\n\|\}', '', b)): rows.append([H.text(x) for x in re.split(r'(?=\()(?![^⟦\[]*\]\])|,(?=\s*(?:19|20)\d\d)|:\s', l)])
    hit = None
    for r in rows:
        o = next((c for c in r if OPEN.search(H.plain(c)) and len(H.plain(c)) < 60), None)
        if o is None: continue
        y = [int(x) for c in r if len(c) < 60 for x in re.findall(r'\b(?:19|20)\d\d\b', H.plain(c))]; y = [x for x in y if x <= THIS]
        for c in r:
            if re.search(r'\d{3}', H.plain(c)): continue
            x, act = name(c)
            if x and y and (hit is None or max(y) >= int(hit[3])): hit = (re.sub(r'(?i)^lists? of (chief justice|president)s', lambda m: m[1].capitalize(), title), x, act or bool(re.search(r'(?i)\bacting\b', ' '.join(r))), str(max(y))); break
            if x: break
    return hit if hit and THIS - int(hit[3]) < 16 else None

def prose(s, title):
    """(post, name, acting, since) from a sentence such as "The current president of the court is ..." """
    b = H.plain(re.sub(r'\n+', ' ¶ ', H.text(re.sub(r"'{2,}", '', H.clean(s)))))
    m = re.search(r"(?i:current|present|incumbent)[^.¶]{0,60}?(?i:(chief justice|president|chair\w*|head|director[- ]?general|director|auditor[- ]general))[^.¶]{0,60}?\bis\b ((?:(?:[A-Z][\w'’-]+|[A-Z]\.) ?){2,6})", b)
    if not m: return from_list(s, title)
    x, act = name(m[2]); return (m[1][0].upper() + m[1][1:], x, act, '') if x else None

def post_title(t, kind=''):
    t = re.sub(r'^Supreme Court Justice, |, R\.L\.$| of the (SAS|GECM)$| of CBA$', '', t or ''); t = 'President' if re.match(r'(?i)(constitutional|supreme) court|court of', t) else t
    t = re.sub(r'\s*\([^()]*\)|\s*\(.*$', '', t or ''); t = re.sub(r'(?i)^list of (chief justice|president|chair\w*?)s ', lambda m: m[1].capitalize() + ' ', t).strip(' ,;:')
    t = re.sub(r'(?i)^(the|office director of|acting|interim)\s+', '', t); t = re.sub(r';.*', '', t)
    if kind == 'court' and re.match(r'(?i)(director|leader|head|titular)$', t): t = 'President'
    return t[:1].upper() + t[1:]

def fields(s):
    """the fact box of an article in any language: {field: wikitext}"""
    _, f = box(s); m = re.search(r'\{\{[^{}|]{3,60}\n?\s*\|', s[:3000]); g = {}
    if m: g = {re.sub(r'\s+', '_', a.strip().lower()): b.strip() for a, b in re.findall(r'(?m)^\s*\|\s*([^=|\n]{2,40}?)\s*=\s*([^\n]{3,200})$', s[m.start():m.start() + 6000])}
    return {**g, **f}
def from_field(src, field, names):
    """the sitting leader in one named field of an article in another language; names: {spelling there: Latin spelling}"""
    if not src or old(src[2], 540): return None
    v = H.clean(fields(src[1]).get(field, '')); n = next((b for a, b in (names or {}).items() if a in v), '')
    if not n and not names:
        n = name(v)[0]
        if re.search(r'[^\x00-\u024f\u1e00-\u1eff’ʻ]', n): n = ''      # a name in another script is shown only once somebody has spelled it
    return n
def on_site(u, who):
    """is this person still on the page of the office's own website that names its leader, and not as a former one?"""
    import office_lists as O
    if not O.allowed(u): return None
    t = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', re.sub(r'(?is)<(script|style).*?</\1>', '', O.raw(u).decode('utf8', 'replace')))))
    w = r'\W+(?:[\w.]+\W+){0,2}?'.join(re.escape(x) for x in who.split()); back = re.escape(who.split()[-1]) + r'\W+' + re.escape(' '.join(who.split()[:-1]))
    return any(not re.search(r'(?i)\b(former|late|ancien\w*|ex|past)\b[^.]{0,40}$', t[max(0, m.start() - 60):m.start()]) for m in re.finditer('(?i)' + w + ('|' + back if ' ' in who else ''), t))

PAGES = {'https://afrosai-e.org.za/members/': 'AFROSAI-E, African audit offices', 'https://carosai.org/members': 'CAROSAI, Caribbean audit offices'}
SPARQL = '''PREFIX wd: <http://www.wikidata.org/entity/> PREFIX p: <http://www.wikidata.org/prop/> PREFIX ps: <http://www.wikidata.org/prop/statement/> PREFIX pq: <http://www.wikidata.org/prop/qualifier/> PREFIX wdt: <http://www.wikidata.org/prop/direct/> PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
SELECT ?x ?h ?l ?a ?b ?d WHERE { VALUES ?x { %s } %s OPTIONAL { ?s pq:P580 ?a } OPTIONAL { ?s pq:P582 ?b } OPTIONAL { ?h wdt:P570 ?d } OPTIONAL { ?h rdfs:label ?l . FILTER(LANG(?l) IN ("en", "mul")) } }'''
def sitting(ids, shape):
    """{item: [(since, name)]} newest first: dated, not ended, alive"""
    import office_lists as O
    b = []
    for i in range(0, len(ids), 150):
        b += json.loads(O.raw('https://qlever.dev/api/wikidata?' + up.urlencode({'query': SPARQL % (' '.join('wd:' + x for x in ids[i:i + 150]), shape)})))['results']['bindings']; time.sleep(11)
    out = collections.defaultdict(dict); today = datetime.date.today().isoformat()
    for r in b:
        g = lambda k: r.get(k, {}).get('value', '')
        if g('l') and g('a')[:4].isdigit() and not g('d') and (not g('b') or g('b')[:10] > today): out[g('x').split('/')[-1]][g('h')] = (g('a')[:10], g('l'))
    return {k: sorted(v.values(), reverse=True) for k, v in out.items()}
def main(path):
    """path: leaders.json. leader_pages.json says which articles and Wikidata items answer for which office.
    "not" there names people known to have left whom a page still shows; "hand" is who followed, with the report that says so,
    used until the page names somebody else, and for two years at most. "loc" and "field" are an article in another language and the field of its box that
    names the leader ("as": how the name is spelled there and in Latin letters); "site" is a page of the office's own website and the
    name confirmed there, which is dropped once the page no longer shows it. "list" is a minister who runs the elections: the country's
    file in holders/ and how the post is called there, used when it names one person other than the one "hand" confirmed."""
    import office_lists as O, fetch_members as F
    here = os.path.dirname(os.path.abspath(__file__)); rows = json.load(open(here + '/leader_pages.json')); today = datetime.date.today().isoformat()
    was = {(r['k'], r['iso'], r.get('q') or r['n']): r for r in (json.load(open(path))['rows'] if os.path.exists(path) else [])}
    text, bad = {}, set(); want = collections.defaultdict(set)
    for r in rows:
        for t in (r.get('off'), r.get('post') and 'en|' + r['post'], r.get('loc')):
            if t: want[t.split('|')[0]].add(t.split('|', 1)[1])
    for lang, T in want.items():
        T = sorted(T)
        for i in range(0, len(T), 25):
            try: d = json.loads(F.get('https://%s.wikipedia.org/w/api.php?' % lang + up.urlencode(dict(action='query', prop='revisions', rvprop='content|timestamp', rvslots='main', titles='|'.join(T[i:i + 25]), redirects=1, format='json', formatversion=2))))['query']
            except Exception as e: print('not read:', lang, T[i], '...', str(e)[:100], flush=True); bad |= {lang + '|' + t for t in T[i:i + 25]}; continue
            to = {x['from']: x['to'] for x in d.get('normalized', []) + d.get('redirects', [])}; P = {p['title']: p['revisions'][0] for p in d.get('pages', []) if p.get('revisions')}
            for t in T[i:i + 25]:
                u = to.get(t, t); u = to.get(u, u)
                if u in P: text[lang + '|' + t] = (u, P[u]['slots']['main']['content'], P[u]['timestamp'][:10])
    posts, own = {}, {}; wd_ok = True
    for turn in range(3):      # the query service asks for a pause after the local councils have been read
        try:
            posts = posts or sitting(sorted({r['wd'] for r in rows if r.get('wd')}), '?h p:P39 ?s . ?s ps:P39 ?x .')
            own = sitting(sorted({r['own'] for r in rows if r.get('own')}), '{ ?x p:P488 ?s . ?s ps:P488 ?h } UNION { ?x p:P1037 ?s . ?s ps:P1037 ?h }'); wd_ok = True; break
        except Exception as e:
            print('Wikidata not read:', str(e)[:100], flush=True); wd_ok = False; w = (getattr(e, 'headers', None) or {}).get('Retry-After') or ''
            if turn < 2: time.sleep(min(900, int(w) + 10 if w.isdigit() else 300))
    out = {}
    for r in rows:
        k = (r['k'], r['iso'], r.get('q') or r['n']); off, post = r.get('off'), r.get('post') and 'en|' + r['post']
        x = choose(text.get(off), text.get(post), posts.get(r.get('wd'), []) + own.get(r.get('own'), []), r.get('text'), r.get('not', ()))
        if r.get('loc') and not x:
            n = from_field(text.get(r['loc']), r['field'], r.get('as'))
            if n and not any(key(n) == key(g) for g in r.get('not', ())):
                a = text[r['loc']]; lang = r['loc'].split('|')[0]
                out[k] = {'k': r['k'], 'iso': r['iso'], 'n': r['n'], 'q': r.get('q', ''), 'head': n, 't': r.get('t', ''), 'acting': bool(r.get('acting')), 'src': 'Wikipedia (%s), page last edited %s' % (lang, a[2]), 'srcu': 'https://%s.wikipedia.org/wiki/%s' % (lang, up.quote(a[0].replace(' ', '_'))), 'read': today}; continue
            if r['loc'] in bad and k in was: out[k] = was[k]; continue
        m = r.get('site')
        if m and not x:      # a name confirmed by a person, looked for again each week on the office's own page
            try: there = on_site(m['u'], m.get('see') or m['n'])
            except Exception as e: print('not read:', m['u'], str(e)[:80], flush=True); there = None
            if there: out[k] = {'k': r['k'], 'iso': r['iso'], 'n': r['n'], 'q': r.get('q', ''), 'head': m['n'], 't': m.get('t', ''), 'acting': bool(m.get('acting')), 'src': 'the office\'s own website, read ' + today, 'srcu': m['u'], 'read': today}; continue
            if there is None and k in was: out[k] = was[k]; continue
            if there is False and k in was and was[k]['srcu'] == m['u'] and (datetime.date.today() - datetime.date.fromisoformat(was[k]['read'])).days <= 90: out[k] = was[k]; continue      # a news item scrolls off a front page; the card keeps the day it was last seen
            if there is False: print('no longer on its page:', r['iso'], m['n'], m['u'], flush=True)
        m, l = r.get('hand'), r.get('list')
        if l and not x:      # the weekly list of ministers: the same person keeps the spelling confirmed by hand, a new one takes the office
            try: now = sorted({h[0] for p in json.load(open(os.path.join(os.path.dirname(here), '..', 'holders', l['c'] + '.json')))['p'] if re.match(l['l'], p['l']) for h in p.get('h', [])})
            except Exception as e: print('not read: holders', l['c'], str(e)[:80], flush=True); now = []
            if len({' '.join(key(n)) for n in now}) == 1 and key(now[0]) != key(l['as']):
                out[k] = {'k': r['k'], 'iso': r['iso'], 'n': r['n'], 'q': r.get('q', ''), 'head': now[0], 't': m['t'], 'acting': False, 'src': 'the weekly list of ministers (OpenSanctions), read ' + today, 'srcu': 'https://www.opensanctions.org/datasets/peps/', 'read': today}; continue
        if m and m.get('end', '9') < today: print('term over, look again:', r['iso'], m['n'], m['end'], flush=True); m = None
        if m and not x and (datetime.date.today() - datetime.date.fromisoformat((m['d'] + '-01-01')[:10] if len(m['d']) == 4 else (m['d'] + '-01')[:10])).days > 730: print('report too old, look again:', r['iso'], m['n'], m['d'], flush=True); m = None
        if m and not x: out[k] = {'k': r['k'], 'iso': r['iso'], 'n': r['n'], 'q': r.get('q', ''), 'head': m['n'], 't': m.get('t', ''), 'acting': bool(m.get('acting')), 'src': 'a report of %s, checked by hand' % m['d'], 'srcu': m['u'], 'read': m['d']}; continue
        if not x and ({off, post} & bad or not wd_ok and (r.get('wd') or r.get('own'))):
            if k in was: out[k] = was[k]
            continue
        if not x: continue
        L_ = (off if off and x['a'] == text.get(off, ('',))[0] else post or '')[:2] or 'en'; q = r.get('wd') or r.get('own')
        out[k] = {'k': r['k'], 'iso': r['iso'], 'n': r['n'], 'q': r.get('q', ''), 'head': x['n'], 't': post_title(x['t'], r['k']), 'acting': x['acting'], 'src': 'Wikipedia, page last edited ' + x['d'] if x['a'] else 'Wikidata, in the post since ' + x['d'],
                  'srcu': 'https://%s.wikipedia.org/wiki/%s' % (L_, up.quote(x['a'].replace(' ', '_'))) if x['a'] else 'https://www.wikidata.org/wiki/' + q, 'read': today}
    O.ISO.update({c['n']: i for i, c in json.load(open(os.path.dirname(here) + '/data/world.json'))['C'].items()})
    for u, label in PAGES.items():
        try: got = [(O.country({'United Republic of Tanzania': 'Tanzania', 'St. Vincent and The Grenadines': 'Saint Vincent and the Grenadines', 'St. Kitts and Nevis': 'Saint Kitts and Nevis'}.get(c, c)), n, t, a) for c, n, t, a in association(O.raw(u).decode('utf8', 'replace'))] if O.allowed(u) else []
        except Exception as e: print('not read:', u, str(e)[:100], flush=True); got = []
        old_ = {k: r for k, r in was.items() if r['srcu'] == u}; print(label, len(got), flush=True)
        if len(got) < .7 * len(old_): out.update(old_); continue
        for iso, n, t, a in got:
            if not iso: continue
            for k in [k for k in out if k[0] == 'audit' and k[1] == iso]: del out[k]      # the association of audit offices before Wikipedia
            out['audit', iso, ''] = {'k': 'audit', 'iso': iso, 'n': '', 'q': '', 'head': n, 't': post_title(t, 'audit'), 'acting': a, 'src': label, 'srcu': u, 'read': today}
    if len(out) < .7 * len(was): sys.exit('leaders fell from %d to %d; keeping the last reading' % (len(was), len(out)))
    json.dump({'rows': sorted(out.values(), key=lambda r: (r['k'], r['iso'], r['n']))}, open(path, 'w'), ensure_ascii=False, separators=(',', ':')); print('leaders', collections.Counter(r['k'] for r in out.values()))
if __name__ == '__main__': main(sys.argv[1])
