"""Party groups with their seats, and presiding officers, floor leaders and whips, of every legislature with an article on
the English Wikipedia: read from the article's fact box.

    python3 house_boxes.py RAW_DIR      -> RAW_DIR/house_boxes.json
    {title: {read, edited, groups: [[house, name, seats, side]], officers: [[post, name, party]]}}

data/house_titles.json says which article is which house: a Wikidata number, or "ISO|name of the house in Parline".
Articles that answer nothing keep their last reading. Party names and posts are what Wikipedia's editors wrote."""
import sys, os, json, re, datetime, time, collections, html, urllib.parse as up
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(os.path.dirname(HERE), 'officials-tools'))

def depth_split(s, sep):
    """s cut at sep wherever sep stands outside links and templates"""
    out, d, cur, i = [], 0, '', 0
    while i < len(s):
        two = s[i:i + 2]
        if two in ('[[', '{{'): d += 1; cur += two; i += 2; continue
        if two in (']]', '}}'): d -= 1; cur += two; i += 2; continue
        if d == 0 and s[i] == sep: out.append(cur); cur = ''; i += 1; continue
        cur += s[i]; i += 1
    return out + [cur]
def box(s):
    m = re.search(r'\{\{\s*Infobox[ _]+(legislature|legislative|parliament)', s, re.I)
    if not m: return {}
    d, i = 0, m.start()
    while i < len(s):
        if s[i:i + 2] == '{{': d += 1; i += 2; continue
        if s[i:i + 2] == '}}':
            d -= 1; i += 2
            if d == 0: break
            continue
        i += 1
    b = re.sub(r'(?s)<!--.*?-->', '', s[m.start():i]); b = re.sub(r'(?is)<ref[^>]*/>|<ref.*?</ref>', '', b)
    f = {}
    for p in depth_split(b[2:-2], '|')[1:]:
        if '=' in p: k, v = p.split('=', 1); f[k.strip().lower()] = v.strip()
    return f

KEEP = {'nowrap', 'small', 'center', 'nobr', 'ubl', 'plainlist', 'unbulleted list', 'plain list', 'flatlist', 'hlist', 'nobold', 'resize', 'collapsible list', 'tree list', 'bulleted list', 'ublist', 'big', 'larger', 'smaller', 'smalldiv', 'normal', 'noitalic', 'longitem', 'nonbold', 'midsize', 'abbr', 'tooltip', 'nobreak'}
LIST = {'ubl', 'unbulleted list', 'collapsible list', 'bulleted list', 'ublist'}
def tmpl(s):
    for _ in range(12):
        def f(m):
            ps = m.group(1).split('\x01') if '\x01' in m.group(1) else m.group(1).split('|'); n = ps[0].strip().lower().replace('_', ' ')
            a = [p for p in ps[1:] if not re.match(r'\s*[\w -]+\s*=', p)]
            if n in ('abbr', 'tooltip'): return a[0] if a else ''
            if n in ('party legend', 'legend party') and a: return ' %s%s ' % (a[0], ' (%s)' % a[1] if len(a) > 1 else '')
            if n in LIST: return ''.join('\n* ' + x for x in a)
            if n in KEEP: return ' '.join(a) or ' '.join(re.sub(r'^\s*\d\s*=', '', p) for p in ps[1:])
            if n in ('legend', 'legend2', 'legend0', 'legend inline', 'color box with text', 'colorbox') and len(a) > 1: return ' ' + a[1] + ' '
            if n in ('color', 'colour', 'font color', 'fontcolor', 'lang', 'transl', 'sort') and len(a) > 1: return a[1] if n in ('sort',) else a[-1]
            if n in ('party index link', 'party link', 'party name with color', 'party name with colour', 'partylink', 'polparty', 'party shortname', 'party name', 'party shortname link', 'party stripe link') or n.startswith(('party name', 'party index', 'party short', 'abbrev party')): return ' ' + (a[0] if a else '') + ' '
            if n in ('ill', 'interlanguage link') and a: return a[0]
            if n in ('flagicon', 'increase', 'decrease', 'steady', 'efn', 'refn', 'sfn', 'cite', 'cn', 'clear', 'color box', 'colour box', 'party color cell', 'party color', 'webarchive'): return ''
            if n == 'sortname' and len(a) > 1: return a[0] + ' ' + a[1]
            if n in ('marriage', 'awrap', 'nbsp', 'spaces', 'snd', 'spnd', 'endash', '·', 'dot', '!', 'br', 'indent', 'indented plainlist', 'end plainlist', 'endplainlist'): return ' ' if n != 'br' else '\n'
            return ''
        t = re.sub(r'\{\{([^{}]*)\}\}', f, s)
        if t == s: break
        s = t
    return s
def text(s):
    s = re.sub(r'\[\[(?:File|Image):[^\]]*\]\]', '', s, flags=re.I)
    # a link's bar must not be read as a template's
    s = re.sub(r'\[\[([^\[\]|]*)\|([^\[\]]*)\]\]', lambda m: '⟦%s¦%s⟧' % (m[1].strip(), m[2].strip()), s); s = re.sub(r'\[\[([^\[\]|]*)\]\]', r'⟦\1¦\1⟧', s)
    s = tmpl(s); s = re.sub(r'<br\s*/?>|<hr\s*/?>|</?(div|li|p|ul)[^>]*>', '\n', s, flags=re.I); s = re.sub(r'<[^>]+>', '', s)
    return html.unescape(s).replace('\xa0', ' ')
def plain(s, full=False):
    s = re.sub(r'^\s*⟦[^¦⟧]*¦([^⟧]*)$', r'\1', s)
    s = re.sub(r'⟦([^¦⟧]*)¦([^⟧]*)⟧', lambda m: re.sub(r'\s*\([^)]*\)$', '', m[1].split('#')[0]) if full and m[1] else m[2], s)
    s = re.sub(r"'{2,}|\[https?:\S+ ?|\]|[⟦⟧]", '', s); s = re.sub(r'\[[a-z0-9]{1,3}$', '', s)
    return re.sub(r'\s+', ' ', s).strip(' *:;#·•–—-,/|')

SIDE = re.compile(r"(?i)\b(government|opposition|majority|minority|coalition|cross-?bench|confidence|support|ruling|cabinet|non-?attached|others?|neutral|executive|unaligned|independents and)\b")
NOTP = re.compile(r"(?i)^(vacant|vacancy|vacancies|total|seats?|members?|speaker|presiding|tbd|unknown|none|n/a|president|ceann|lord speaker|elected|appointed|ex[- ]officio|nominated|voting|non-voting|undeclared|to be)\b")
COUNT = re.compile(r"[\(\[:–—-]?\s*\(?\s*(\d{1,4})\s*(?:/\s*\d+)?\s*(?:seats?|members?|MPs?|deputies|senators|votes?)?\s*[\)\]]?\s*[\)\]]?\s*(?:\[[a-z]\])?\s*$", re.I)
PAIRS = re.compile(r'(?is)^\s*\{\{\s*(?:political|party) group(?:ing)?s\s*\|(.*)\}\}\s*$')
def groups(raw, house=''):
    out, side = [], ''
    m = PAIRS.match(raw)
    if m:       # name, seats and side as bare template arguments
        a = [x.strip() for x in depth_split(m[1], '|')]
        for i, x in enumerate(a[1:], 1):
            if x.isdigit() and re.search(r'[^\W\d]', a[i - 1]) and '=' not in a[i - 1] and not NOTP.search(a[i - 1].replace('Casual ', '')):
                out.append([house, re.sub(r'\s*\([^)]*\)$', '', plain(text(a[i - 1]))), int(x), a[i + 1].strip(': ').capitalize() if i + 1 < len(a) and a[i + 1].startswith(':') else ''])
        return out
    for ln in text(raw).split('\n'):
        bold = bool(re.match(r"\s*[:*#]*\s*('{3}|;)", ln)); bullet = bool(re.match(r'\s*[:*#]+(?!\s*\'{3})', ln)); link = re.search(r'⟦([^¦⟧]*)¦', ln)
        n = plain(ln)
        if not n: continue
        lead = re.match(r'^(\d{1,3}) ([^\W\d].*)$', n)
        if lead and bullet and not COUNT.search(n): n = '%s (%s)' % (lead[2], lead[1])
        m = COUNT.search(n); nm = n[:m.start()].strip(' (*:;–—-,') if m else n; k = int(m[1]) if m else None
        head = not nm or (bold and not bullet and (SIDE.search(nm) or k is None)) or (SIDE.search(nm) and not bullet and not re.search(r'(?i)party|movement|union|front|alliance', nm)) or (k is None and SIDE.search(nm))
        if head: side = nm if nm and len(nm) < 70 else side; continue
        if k is None or NOTP.search(nm) or not re.search(r'[^\W\d_]{1}', nm) or len(nm) > 110 or k > 3000: continue
        f = plain(ln, True); f = f[:COUNT.search(f).start()].strip(' (*:;–—-,') if COUNT.search(f) else nm
        if nm.isupper() and len(nm) < 9 and 3 < len(f) < 80: nm = f       # an abbreviation: the linked article's title says it in full
        if NOTP.search(nm): continue
        out.append([house, nm, k, side])
    return out

POST = re.compile(r"(?i)(speaker|president|chair|presid|whip|leader|clerk|secretary|marshal|deputy|quaestor|sergeant|convener|ceann|cathaoirleach|landsting|talman|marszałek|marshal|pro tem|father of the house|dean|provost|lord)")
NOTPOST = re.compile(r"(?i)(^(vice[- ]?|deputy )?(president|prime minister|premier|chief minister|governor|lieutenant governor|governor[- ]general|chancellor|king|queen|monarch|emperor|sultan|emir|amir)( of (?!the (senate|house|assembly|parliament|congress|council|chamber|national assembly|legislat))[^,]*)?$|prime minister|chief minister|\bminister\b|\bgovernor\b|\bmonarch\b|\bking\b|\bqueen\b|taoiseach|t[aá]naiste|chancellor|premier\b)")
PRESIDES = re.compile(r"(?i)^(vice[- ]?|deputy |first (vice[- ]|deputy )|second (vice[- ]|deputy )|third (vice[- ]|deputy ))?(vice[- ])?presidents?$")
NONAME = re.compile(r"(?i)^(vacant|vacancy|tbd|tba|none|n/?a|unknown|to be|office |suspended|dissolved|see |list|various|not |—|-)|\d")
def officers(f):
    out, post = [], ''; name = lambda s: plain(text(s))
    first = name(f.get('leader1_type', ''))
    for i in range(1, 25):
        t = name(f.get('leader%d_type' % i, '')); v = f.get('leader%d' % i, '')
        if t: post = t
        if not v or not post or len(post) > 110: continue
        # an unnamed "President" is the presiding officer when the box opens with it; further down it is mostly the head of state
        if (NOTPOST.search(post) and not re.search(r'(?i)whip|leader', post) and not (PRESIDES.match(post) and (i <= 2 or re.match(r'(?i)(vice|deputy|first|second|third)', post)))) or not POST.search(post): continue
        party = name(f.get('party%d' % i, ''))
        for x in re.split(r'\n|\s*;\s*|⟧\s*(?:,|and|&)\s*(?=⟦)', text(v)):
            x = plain(x); p = re.search(r'\s*[\(,]\s*([^()]{1,40})\)?$', x) if '(' in x else None
            if p: x, q = x[:x.index('(')].strip(' ,'), p[1]
            else: q = party
            x = re.sub(r',? (MP|MLA|MLC|MNA|TD|KC|QC|SC|AM|OAM|MHA|MSP|MS|PC|GBS|JP|MPP|OBE|CBE|MBE)\b\.?', '', x).strip(' ,')
            x = re.sub(r"(?i)^(the )?(rt\.? hon\.?|right hon(ou?rable)?|hon(ou?rable)?\.?|sen(ator)?\.|rep\.|dr\.?|h\.?e\.?)\s+", '', x)
            if 3 < len(x) < 60 and not NONAME.search(x) and re.search(r'\w\s+\w|\w{4}', x): out.append([post, x, q.strip(' ,') if len(q) < 60 else ''])
    return out
DYNAMIC = re.compile(r'(?i)\{\{\s*(political party data|#|section transclude|excerpt|\w*composition|parliament of|uk parliament|mexdep|template:|[^{}|]*(political groups|composition|seats)[^{}|]*\b|sum\b)')
def read(s, expand=None):
    """expand(text) has Wikipedia work out templates that fetch their figures from elsewhere"""
    f = box(s); g = []
    if not f: return None
    for k in [k for k in f if re.match(r'political_groups\d*$', k)]:
        if expand and f[k] and (DYNAMIC.search(f[k]) or not groups(f[k])):
            try: f[k] = re.sub(r'(?s)<!--.*?-->|<style.*?</style>', '', expand(f[k]))
            except Exception as e: print('not worked out:', k, str(e)[:100], flush=True)
    names = {i: plain(text(f.get('house%d' % i, ''))) for i in range(1, 6)}
    if not names[1] and f.get('houses'):       # one article for two houses lists them in "houses" in the order of the group lists
        hs = [plain(x) for x in text(f['houses']).split('\n') if plain(x)]
        if len(hs) > 1: names.update({i + 1: h for i, h in enumerate(hs[:5])})
    for k in sorted(k for k in f if re.match(r'political_groups\d*$', k)):
        n = int(k[16:] or 1); g += groups(f[k], names.get(n, '') if 'political_groups2' in f and f['political_groups2'] else '')
    # a coalition's total and its parties can both be listed; exact repeats go
    seen, u = set(), []
    for r in g:
        if (r[0], r[1]) not in seen: seen.add((r[0], r[1])); u.append(r)
    return {'groups': u, 'officers': officers(f)}

def worked(F, title, w):
    return json.loads(F.get('https://en.wikipedia.org/w/api.php?' + up.urlencode({'action': 'expandtemplates', 'prop': 'wikitext', 'title': title, 'text': w, 'format': 'json', 'formatversion': 2})))['expandtemplates']['wikitext']
def main(raw):
    import fetch_members as F
    p = raw + '/house_boxes.json'; D = json.load(open(p)) if os.path.exists(p) else {}
    want = sorted({t for ts in json.load(open(os.path.join(os.path.dirname(HERE), 'data', 'house_titles.json'))).values() for t in ts}); ok = 0
    for i in range(0, len(want), 25):
        try: d = json.loads(F.get('https://en.wikipedia.org/w/api.php?' + up.urlencode({'action': 'query', 'prop': 'revisions', 'rvprop': 'content|timestamp', 'rvslots': 'main', 'titles': '|'.join(want[i:i + 25]), 'redirects': 1, 'format': 'json', 'formatversion': 2})))['query']
        except Exception as e: print('not read:', want[i], '...', str(e)[:120], flush=True); continue
        back = collections.defaultdict(list)
        for r in d.get('redirects', []) + d.get('normalized', []): back[r['to']].append(r['from'])
        for pg in d.get('pages', []):
            r = (pg.get('revisions') or [{}])[0]; t = ((r.get('slots') or {}).get('main') or {}).get('content') or ''
            x = read(t, lambda w, ti=pg['title']: worked(F, ti, w)) if t else None
            if not x or not (x['groups'] or x['officers']): continue
            ok += 1
            for t in {pg['title'], *back[pg['title']]} & set(want): D[t] = {'read': datetime.date.today().isoformat(), 'edited': r.get('timestamp', '')[:10], 'a': pg['title'], **x}
    json.dump(D, open(p, 'w'), ensure_ascii=False, separators=(',', ':'))
    print('fact boxes read', ok, 'of', len(want), 'held', len(D), 'groups', sum(len(x['groups']) for x in D.values()), 'officers', sum(len(x['officers']) for x in D.values()))
if __name__ == '__main__': main(sys.argv[1])
