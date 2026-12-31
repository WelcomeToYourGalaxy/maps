"""Who chairs each committee, read from the page the parliament keeps for it. fetch_official.py runs this after the lists.

RULES has one row per list of committees: the words that mark the chair on the page, and where the name stands: the number of
lines after (or before) those words, or 0 when the name is on the same line and the pattern's group holds it. SHARED is for
parliaments that put every committee on one page. A page that names nobody leaves the committee without a chair.
Pages a site's robots.txt closes to automated readers are not opened."""
import html, re, sys, time, threading, collections, urllib.parse as up, urllib.request as ur, urllib.robotparser as rp
UA = 'legislature-list-reader/1.0 (weekly public map build)'
RULES = {
 'AZE-pages': (r'^Sədr$', -1), 'BEL-House of Representatives': (r'^Président\(s\): ?(.+)$', 0), 'BLR-Council': (r'^председатель комиссии$', -1),
 'BOL-Chamber of Deputies': (r'^PRESIDENT[EA] DE COMISIÓN$', -1), 'COL-Senate': (r'^President[ea]:?$', 1), 'CYP-pages': (r'^(.+?), πρόεδρος$', 0),
 'EST-pages': (r'^Esimees$', -1), 'GHA-pages': (r'^Chairperson$', -2), 'GMB-pages': (r'^Chairperson$', 1), 'GRC-pages': (r'^Chairman$', 2),
 'KEN-National Assembly': (r'^Chairperson$', 1), 'LUX-pages': (r'^Présidente?$', 1), 'MAR-House of Councillors': (r'^رئيسة? اللجنة$', -1),
 'NLD-Senate': (r'^voorzitter$', -2), 'PER-Chamber of Deputies': (r'^(.+?) President[ea] de la comisión$', 0), 'SRB-pages': (r'^([^()]+?) \( ?predsedni(?:k|ca) ?\)', 0),
 'ZAF-pages': (r'^(.+?) \((?:Co-?)?Chairperson\)$', 0), 'JPN-House of Representatives': (r'^委員長$|^会長$', 1), 'RUS-Council of the Federation': (r'^Председатель$', 1),
 'MEX-Chamber of Deputies': (r'^PRESIDENCIA$', 1), 'SUR-pages': (r'^(?:(?:mr|drs|dr|ir|ing|prof|bc|msc)\. ?)*(\S+(?: \S+){1,3}?) Commissievoorzitter ', 0),
 'ARG-Chamber of Deputies': (r'^PRESIDENT[EA]$', 1), 'IRL-pages': (r'^Cathaoirleach$', 1), 'CAN-House of Commons': (r'^=(.+)$', 0),
 'SOM-House of the People': (r'(?i)\bguddoomiyaha guddiga', -1),
}
SHARED = {'GUY-pages': (r'^Chair(?:person)?: (.+)$', 0), 'MDG-National Assembly': (r'^Présidente? (Hon\..+)$', 0), 'MUS-pages': (r'^CHAIRPERSON ?:$', 1), 'LBY-House of Representatives': (r'^رئيس[اً]*ة? للجنة$', -1)}
SURNAME_FIRST = {'AZE-pages', 'SRB-pages'}
TITLES = re.compile(r"(?i)^(?:/+|(?:the|rt|right|hon|honou?rable|hono|mr|mrs|ms|miss|madam|(?:deputy )?speaker|dr|drs|ir|adv|prof|eng|ing|lic|brigadier|m\.s\.s|h\.?e|sen|senador[a]?|dip|diputad[oa]|major|gen|capt|rev|sheikh)(?=[ .,])\.?|(?:المستشارة?|السيدة?|النائب|سعادة|المكرمة?)(?=[ /]))[ .,]*")
VICE = re.compile(r'(?i)vice|deputy|adjoint|naibu')

def decode(b):
    m = re.search(rb'charset=["\']?([\w-]+)', b[:3000])
    for e in ([m[1].decode()] if m else []) + ['utf8', 'cp1252']:
        try: return b.decode(e)
        except (LookupError, UnicodeDecodeError): pass
    return b.decode('utf8', 'replace')
def lines(s):
    s = re.sub(r'(?is)<(script|style|svg|noscript|nav|header|footer)[^>]*>.*?</\1>', '', s)
    s = re.sub(r'(?i)<(?!/?(b|strong|em|i|span|br|font|a)\b)[^>]+>', '\n', re.sub(r'\s+', ' ', s)); s = html.unescape(re.sub(r'<[^>]+>', ' ', s))
    return [x for x in (re.sub(r'\s+', ' ', l).strip() for l in s.split('\n')) if x]
def low(w, iso):
    if iso in ('AZE', 'TUR'): w = w[0] + w[1:].replace('I', 'ı').replace('İ', 'i')
    return '-'.join(p[:1].upper() + p[1:].lower() for p in w.split('-')) if not re.match(r"^(Mc|O'|D')", w) else w.title()
def name(s, iso, key=''):
    s = re.sub(r'[\u200b-\u200f\u2060\ufeff\xad]', '', s); s = re.sub(r'\([^)]*\)|\[[^\]]*\]', ' ', s); s = re.sub(r'(?<=\S)君$', '', s.strip())
    s = re.sub(r'(?i),\s*(madam|mr\.?|deputy)? ?speaker$', '', s.strip())
    s = re.sub(r'(?:,? (?:MP|BA|BSc|MSc|RN|LLB|LLM|MDR|MBA|B\.?Sc\.?|MD|PhD))+$', '', s); was = None
    while was != s: was = s; s = TITLES.sub('', s.strip())
    s = re.sub(r',\s*(MP|EGH|CBS|EBS|MBS|OGW|HSC|SC|MGH|HON|JP|PhD|M\.?P\.?|[A-Z]{2,4})(?=,|$)', '', s).strip(' ,.;:-')
    m = re.match(r'^([^,]+), ([^,]+)$', s)
    if m: s = m[2] + ' ' + m[1]
    if key in SURNAME_FIRST:
        w = s.split(); n = next((i for i, x in enumerate(w) if not x.isupper() or len(x) < 2), None)
        s = ' '.join(w[n:] + w[:n]) if n else ' '.join(w[1:] + w[:1])
    s = ' '.join(low(w, iso) if len(w) > 2 and '.' not in w and sum(c.isupper() for c in w) > .7 * len(w) else w for w in s.split())
    good = re.search(r'[^\W\d_]{2}', s) and not re.search(r'\d|@|https?:|:', s) and len(s) < 70 and len(s.split()) <= 8 and not re.search(r'(?i)vacan|committee|comisi|commission|to be (elected|appointed)|n/a', s)
    return s if good and (len(s.split()) > 1 or iso == 'JPN') else ''
def pick(L, rx, off, iso, key):
    out = []
    for i, l in enumerate(L):
        m = re.search(rx, l)
        if not m: continue
        if off == 0:
            raw = m[1]
            if key.startswith('BEL'): raw = re.sub(r"(?:^| )[\wÀ-ÿ&@+'.’-]+(?: [A-ZÉ][\w-]+)?: ", ' ; ', ' ' + raw).strip(' ;')
            parts = re.split(r' [;,] ', raw)
        else:
            if not 0 <= i + off < len(L) or VICE.search(L[i + off]): continue
            parts = [L[i + off]]
        out += [n for n in (name(p, iso, key) for p in parts) if n]
        if out: break
    return '; '.join(dict.fromkeys(out[:2]))
norm = lambda s: ' '.join(re.findall(r'\w+', s.lower()))
def shared(L, rows, rx, off, key):
    N = {norm(r['n']): r for r in rows}; now = None; got = {}
    keys = sorted(N, key=len, reverse=True)
    for i, l in enumerate(L):
        x = norm(l); hit = N.get(x) and x or next((k for k in keys if len(k) > 12 and x.startswith(k) and len(x) < len(k) + 40), None)
        if hit: now = hit; continue
        m = now and now not in got and re.search(rx, l)
        if m:
            n = name(m[1] if off == 0 else L[i + off] if 0 <= i + off < len(L) else '', rows[0]['iso'], key)
            if n: got[now] = n
    return {N[k]['n']: v for k, v in got.items()}

# where the names stand when it is not the page the record links to
PAGE = {'ARG-Chamber of Deputies': lambda w: w.rstrip('/') + '/integrantes.html', 'IRL-pages': lambda w: w.rstrip('/') + '/membership/', 'CAN-House of Commons': lambda w: w.rstrip('/') + '/Members'}
# a page whose words run together: the chair is cut from the HTML itself
RAW = {'CAN-House of Commons': r'(?s)>\s*Chair\s*</h2>.{0,700}?title="Photo - ([^"]+)"'}
def at(key, r): return PAGE[key](r['web']) if key in PAGE and r.get('web') else r.get('web')

def fill(out, budget=900):
    """adds the chair to the records of out, as fetch_official.py holds them; one site is read by one reader, a page every 1.5 seconds"""
    t0 = time.time(); jobs = collections.defaultdict(list); page = {}
    for key, d in out.items():
        if key not in RULES and key not in SHARED: continue
        for r in d['rows']:
            if r.get('web') and not r.get('chair'): jobs[up.urlsplit(r['web']).netloc].append((key, at(key, r)))
    def raw(u): return decode(ur.urlopen(ur.Request(up.quote(u, safe=":/?=&%#+,;@!$'()*~[]"), headers={'User-Agent': UA, 'Accept': 'text/html,*/*'}), timeout=40).read(3000000))
    def work(host):
        R = rp.RobotFileParser(); bad = 0
        try: R.parse(raw('https://%s/robots.txt' % host).splitlines())
        except Exception: R = None
        for key, w in dict.fromkeys(jobs[host]):
            if time.time() - t0 > budget or bad > 3: return
            if R and not R.can_fetch(UA, w): continue
            try:
                h = raw(w); bad = 0; page[w] = ['=' + html.unescape(m) for m in re.findall(RAW[key], h)[:1]] if key in RAW else lines(h)
            except Exception: bad += 1
            time.sleep(1.5)
    T = [threading.Thread(target=work, args=(h,), daemon=True) for h in jobs]; [t.start() for t in T]; [t.join(max(1, budget + 60 - (time.time() - t0))) for t in T]
    apply(out, page)
def apply(out, page):
    for key, d in out.items():
        rows = [r for r in d['rows'] if not r.get('chair')]
        if key in RULES:
            for r in rows:
                if at(key, r) in page: r['chair'] = pick(page[at(key, r)], *RULES[key], r['iso'], key)
        elif key in SHARED and rows and rows[0].get('web') in page:
            g = shared(page[rows[0]['web']], rows, *SHARED[key], key)
            for r in rows: r['chair'] = g.get(r['n'], '')
        else: continue
        # one name against many committees is the page's own furniture, such as the speaker's portrait
        c = collections.Counter(r['chair'] for r in rows if r.get('chair'))
        for r in rows:
            if r.get('chair') and c[r['chair']] > max(4, .4 * len(rows)): r['chair'] = ''
        print('chairs', key, sum(bool(r.get('chair')) for r in rows), 'of', len(rows), flush=True)
