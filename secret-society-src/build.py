#!/usr/bin/env python3
"""Build infiltration.html from the shared map shell and the data folder.

    python3 build.py            -> writes ../infiltration.html

Inputs (all in ./data):
    cases.json       documented records: one object per event where an organisation
                     reached inside a public institution, with the forum that found it
    orgs.json        {"orgs": [...], "channels": [...]} — the organisations, where they
                     have national presence, and the documented channels between places
    cnotes.json      optional country writeups {"Italy": {"d": ..., "cite": ...}}
    conditions.json  GI-TOC Organized Crime Index 2025 (state-embedded actors, resilience)
    capitals.json    capital coordinates used to place branch/chapter dots

The page is app_template.html: the MapLibre globe shell shared with the other Welcome to
Your Galaxy maps (the Culprits basemaps in basemaps.js, the same cards, key and sky), with
this map's data, plate and About page written in. about.py writes the About page.
"""
import json, collections
import math, re, base64, os, sys, hashlib

# build.py is sometimes run with -I, which drops its own directory from the import path.
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import source

if os.environ.get('PYTHONHASHSEED') != '0':
    # Somewhere in here a set is iterated into the page, so Python's per-process
    # string hash randomisation reordered the output: two runs of identical code
    # on identical data produced files of the same length with the rows in a
    # different order. Every commit then carried a diff that said nothing, and a
    # real change to the build could not be told from the noise. Re-exec once
    # with the seed pinned so a build is reproducible and a diff means something.
    os.execve(sys.executable, [sys.executable] + sys.argv, dict(os.environ, PYTHONHASHSEED='0'))

HERE = os.path.dirname(os.path.abspath(__file__))
D = lambda f: os.path.join(HERE, 'data', f)
OUT = os.path.join(HERE, '..', 'infiltration.html')

# ------------------------------------------------------------------ vocabulary
CASE_BUCKETS = [
  ['exec', 'Heads of state & government',
   'Presidents, prime ministers, monarchs and their offices and families. Every South African prime minister and president from 1948 to 1994 belonged to the Afrikaner Broederbond, a secret society.'],
  ['cabinet', 'Ministers & cabinet',
   'Ministers and officials of cabinet rank, who run ministries and sign off laws. In 2014, 15 of Japan\'s 19 cabinet ministers were members of Nippon Kaigi, a nationalist lobby.'],
  ['legis', 'Legislators, parties & local office',
   'Members of parliament, parties, governors, mayors and town councils. In 2022 Japan\'s ruling party found that 179 of its 379 members of parliament had dealings with the Unification Church.'],
  ['court', 'Judges & prosecutors',
   'The people who decide which cases are brought and how they end. Turkey has removed more than 4,000 judges and prosecutors it says belonged to the Gülen movement.'],
  ['security', 'Military, intelligence & police',
   'Armies, spy services, police forces and prisons. In 1981 the heads of all three Italian intelligence services were on the membership list of the P2 lodge.'],
  ['finance', 'Central banks, state banks & regulators',
   'Central banks, state-owned banks, finance ministries and the agencies that supervise banks. Banco Ambrosiano, whose chairman belonged to P2, collapsed in 1982 with about $1.3 billion unaccounted for.'],
  ['intl', 'International bodies',
   'UN agencies, Interpol, the World Bank, FIFA, the IOC and the European Parliament. Governments have used Interpol red notices, meant for fugitives, to pursue critics living abroad.'],
  ['company', 'Companies',
   'Banks, shipping lines, technology firms and other companies with an outside group\'s people on the staff. The CIA and West German intelligence secretly owned Crypto AG, a Swiss maker of encryption machines sold to about 120 governments.'],
]
BUCKET_COLOUR = ['#b05666', '#8e6aa6', '#6f8fb5', '#5f9b94', '#848a58', '#a67f74']

TYPES = [
  {'k': 'lodge',   'label': 'Lodges & secret fraternities', 'accent': '#a0606f',
   'd': 'Freemasonry and its offshoots, student secret societies and sworn brotherhoods. Members take oaths to each other and keep their membership lists private.'},
  {'k': 'order',   'label': 'Religious orders & movements', 'accent': '#7d6da6',
   'd': 'Churches, lay orders and religious movements that work to get members into public office, such as Opus Dei, the Unification Church and the Gülen movement.'},
  {'k': 'forum',   'label': 'Elite clubs & policy forums', 'accent': '#5d81a8',
   'd': 'Invitation-only meetings of ministers, bankers and executives, held in private: Bilderberg, the Trilateral Commission, the World Economic Forum.'},
  {'k': 'covert',  'label': 'Covert networks & secret banks', 'accent': '#4f8c85',
   'd': 'Secret networks run inside or alongside a state\'s security services, and the banks that moved their money: NATO\'s stay-behind networks, Operation Condor, BCCI.'},
  {'k': 'statenet','label': 'One state\'s networks inside another', 'accent': '#94505a',
   'd': 'Organisations a government uses to recruit or pressure officials of other countries: China\'s United Front Work Department, Russia\'s Africa Corps, Gulf funding programmes.'},
  {'k': 'lawnet',  'label': 'Law-writing & idea networks', 'accent': '#8a8070',
   'd': 'Think tanks and networks that draft laws or supply ministers: ALEC\'s model bills, Atlas Network partners, the Mont Pelerin Society.'},
  {'k': 'intl',    'label': 'International bodies', 'accent': '#9a7f6a',
   'd': 'Bodies that are supposed to serve all their member countries equally, such as Interpol, the WHO, FIFA and the IOC, where one government or industry has gained control of decisions.'},
  {'k': 'ngo',     'label': 'Foundations & front groups', 'accent': '#7f8f6e',
   'd': 'Foundations and student, labour and cultural groups, including some later shown to have been paid for by an intelligence service.'},
  {'k': 'biz',     'label': 'Firms & business networks', 'accent': '#7a7f95',
   'd': 'Consultancies, accountancies and companies that placed staff in ministries or paid officials: the Gupta family\'s firms in South Africa, McKinsey, PwC, Huawei.'},
]
TYPES += [
  {'k': 'crime', 'label': 'Organised crime groups', 'accent': '#8e4a52',
   'd': 'Mafias, cartels, gangs and clans that pay or place officials to protect their business: the \'Ndrangheta, the Sinaloa Cartel, Brazil\'s PCC, Japan\'s yakuza.'},
  {'k': 'bank', 'label': 'Banks & banking families', 'accent': '#5f7f86',
   'd': 'Banks, financial houses and banking families whose loans, former staff or private meetings affected government decisions: J.P. Morgan, the Rothschilds, Goldman Sachs.'},
]
TYPE_W = {'crime': 1.2, 'bank': 1.0, 'covert': 1.2, 'statenet': 1.2, 'lodge': 1.0, 'order': 1.0, 'forum': 0.8, 'lawnet': 0.8, 'intl': 0.6, 'ngo': 0.9, 'biz': 0.9}

BANDS = [['Severe', '#8c2f3e'], ['High', '#a15a66'], ['Moderate', '#7a6b92'], ['Low', '#5b7f8a'], ['Minimal', '#66786a']]
LENSES = [
  {'k': 'meta',  'label': 'Overall: officials open to outside control', 'accent': '#6b5a78',
   'desc': 'The shading. The average of the two views below, both from the Global Organized Crime Index: how easily officials can be bent (insiders working for outside interests, plus weak courts, police and watchdogs) and how far officials work for criminal networks. Because insiders count in both, they carry three quarters of the weight and weak watchdogs one quarter. It is scored the same way for every country, so the colours can be compared.'},
  {'k': 'cond',  'label': 'How easily officials can be bent', 'accent': '#4f7d7a',
   'desc': 'The shading. From the Global Organized Crime Index: how often officials in a country use their posts for interests outside the state, and how weak the courts, police and watchdogs are that should stop them. It is scored the same way for every country, so the colours can be compared.'},
  {'k': 'sea',   'label': 'Officials working for criminal networks', 'accent': '#8e4a5b',
   'desc': 'The shading. The Global Organized Crime Index is an expert-led assessment of all 193 UN member states. One of its scores, "state-embedded actors", measures how far people inside the government, police, courts and army work with or for criminal groups, from 1 to 10. Because it covers every country with the same questions, it measures the whole field rather than the cases on this map. In its 2025 edition these insiders were the most widespread kind of criminal actor in the world, with severe influence (7.5 or more) in 80 countries.'},
]

SRC_LENSES = [
  {'k': 'srcout', 'label': 'Infiltration reaching out of this country', 'accent': '#7a5c4a',
   'desc': 'The shading. Built from this map\'s own records, not from an outside index: how many OTHER countries have a documented case in which an organisation based here got inside an institution. It answers "whose networks reach furthest", so a country scores on this only when its organisations operate abroad. Read it with its limits in view: it covers the %d records that name an organisation with a recorded home country, out of %d, and it measures what has been documented on this map rather than the whole world. Heavy domestic coverage shows up as a low score here - Italy has the most records of any country and reaches 8 others, while the United States has fewer records and reaches 51.'},
  {'k': 'srcrec', 'label': 'Infiltration originating in this country', 'accent': '#6a6b4a',
   'desc': 'The shading. Built from this map\'s own records: how many documented cases were carried out by an organisation based here, at home or abroad. Unlike the view above this counts a country\'s domestic cases too, so it is closer to "where documented infiltration is organised from". Same limits: it covers the %d records naming an organisation with a recorded home country, out of %d, and a high score can mean a country is heavily reported rather than heavily infiltrated.'},
]
STATUS_W = {'investigation': 0.55, 'alleged': 0.3, 'convicted': 1.0, 'inquiry': 0.9, 'acknowledged': 0.9, 'designated': 0.8, 'settled': 0.8,
            'indicted': 0.7, 'reported': 0.45, 'annulled': 0.3, 'acquitted': 0.2}
OFFICE_W = {'company': 0.5, 'intl': 0.0, 'exec': 1.0, 'cabinet': 0.85, 'security': 0.8, 'court': 0.8, 'finance': 0.75, 'legis': 0.65}


INF = [
  {'k': 'state', 'label': 'Governments & spy services', 'd': 'A government, its intelligence service or its ruling party placing or paying people inside another country\'s government, an international body or a company.'},
  {'k': 'crime', 'label': 'Organised crime', 'd': 'Cartels, mafias, gangs and clans that pay or place officials and company staff to protect their business.'},
  {'k': 'corp', 'label': 'Companies & industries', 'd': 'Companies and industries that pay, lobby or place staff in the agencies that regulate them, buy from them or tax them, including officials who move between the two.'},
  {'k': 'money', 'label': 'Banks & banking families', 'd': 'Banks, financial houses and banking families whose loans, former staff or private meetings affected government decisions.'},
  {'k': 'lodge', 'label': 'Secret societies & lodges', 'd': 'Freemasonry and its offshoots, sworn brotherhoods and student secret societies whose members hold office.'},
  {'k': 'faith', 'label': 'Religious movements', 'd': 'Churches, orders and religious movements that work to get members into public office or to win policies from those in it.'},
  {'k': 'elite', 'label': 'Elite clubs & policy networks', 'd': 'Invitation-only forums, think tanks, foundations and legal networks that supply ministers, draft laws or host private meetings of officials.'},
  {'k': 'movement', 'label': 'Political & armed movements', 'd': 'Political movements and armed groups with members in state posts: the Muslim Brotherhood, Hezbollah, the Grey Wolves, militias with seats in government.'},
  {'k': 'lender', 'label': 'Lenders & their conditions', 'd': 'The IMF, the World Bank and other lenders, when the conditions on their loans decide a country\'s laws and budgets.'},
]
TGT = [['gov', 'Governments', 'National and local governments: leaders, ministers, parliaments, courts, police, armies, spy services, central banks.'],
       ['intl', 'International bodies', 'UN agencies, Interpol, the World Bank, sports federations, the European Parliament.'],
       ['company', 'Companies', 'Banks and firms with someone else\'s people inside.']]
REL = [['now', 'Happening now', 'Still going on, still in force, still in court, or the people are still in office.'],
       ['legacy', 'Over, but still felt', 'Finished, but it left a law, an institution, a debt, an agency still run by the same people, or a crime nobody was punished for.'],
       ['past', 'Historical', 'Over, with little direct effect today.']]
LIK = [['established', 'Proven', 'A court verdict, an official inquiry, a government designation, a settlement or an admission.'],
       ['probable', 'Probable', 'Charged, under official investigation, or documented by reporting with documents behind it.'],
       ['possible', 'Suspected', 'Suspected by a credible named source, not yet shown.'],
       ['contested', 'Disputed', 'Acquitted, overturned, or claimed widely without the evidence to back it.']]
INTL = ['An attempt or a single contact', 'One official bought or placed', 'A network of officials or one agency', 'A ministry, a branch of government or a leader', 'Steers the state or the body']
WIDEL = ['One town or one firm', 'One country', 'Several countries or a region', 'A continent or a whole sector', 'Worldwide']
LIK_CAP = {'possible': 0.3, 'contested': 0.2}


def case_w(c):
    """How much one case adds to its country's documented record."""
    w = STATUS_W.get(c['status'], 0.4) * OFFICE_W.get(c['bk'], 0.6) * recency(c.get('y'))
    if c.get('lik') in LIK_CAP: w = min(w, LIK_CAP[c['lik']] * OFFICE_W.get(c['bk'], 0.6) * recency(c.get('y')))
    return w * (0.6 + 0.1 * int(c.get('int') or 3))


def load(name, default=None):
    p = D(name)
    if not os.path.exists(p):
        return default
    return json.load(open(p))


def count_filter(f, cases):
    """How many cases fall inside a register's scope, as its filter defines it."""
    n = 0
    for c in cases:
        if f.get('c') and c.get('c') not in f['c']:
            continue
        if any(f.get(k) and c.get(k) not in f[k] for k in ('inf', 'bk', 'tgt', 'lik', 'status')):
            continue
        y = c.get('y') or 0
        if f.get('y0') and y < f['y0']:
            continue
        if f.get('y1') and y > f['y1']:
            continue
        if f.get('kw'):
            hay = ' '.join(str(c.get(x) or '') for x in ('n', 'd', 'rank', 'who', 'org', 'city')).lower()
            if not any(w.lower() in hay for w in f['kw']):
                continue
        n += 1
    return n


def coverage(cases):
    """How much of the subject this map shows.

    The whole field cannot be counted — that is the point of the About page. But parts of
    it have been counted by someone else: a ministry that publishes how many councils it
    dissolved, a prosecutor who states how many officials were charged, an inquiry that
    names everyone it found. Each of those is a register in data/coverage.json, with the
    total its publisher states and a filter saying which of our cases fall inside its
    scope. The filter is applied here, so the figures follow the case file as it grows.
    """
    cov = load('coverage.json', {})
    if not cov:
        return {}
    regs = []
    for r in cov.get('registers', []):
        out = {k: v for k, v in r.items() if k != 'filter'}
        f = r.get('filter')
        if not f:
            out['on_map'] = None
            regs.append(out)
            continue
        n = count_filter(f, cases)
        out['on_map'] = n
        if r.get('total'):
            out['share'] = round(100.0 * n / r['total'], 1)
        regs.append(out)
    regs.sort(key=lambda r: -(r.get('total') or 0))
    out = {'overall': cov.get('overall', {}), 'registers': regs, 'n': len(regs)}
    bm = benchmarks(cov, cases)
    if bm:
        bench_rollcall(bm)
        out['benchmarks'] = bm
        head = next((b for b in bm if b.get('headline')), None)
        if head:
            out['head'] = {'on_map': head['on_map'], 'total': head['tested'], 'name': head['name']}
        # Major cases. Each list names its cases one by one, and every item was looked
        # for. Two shares come out of that. `now` is what the map holds of those lists
        # today, which research aimed at their gaps has pushed up; it describes those
        # lists and nothing else. `blind` is what the map already held when each list
        # was first checked, before any of that research, which makes it a fair sample
        # of major cases on lists nobody has checked, and is the figure shown. Items the
        # publisher never named, and items researched and found to fail the test, are
        # not cases this map could hold, so neither share counts them.
        case_bm = [r for r in bm if (r.get('kind') or 'case') == 'case']
        q = sum(r.get('qualifying') or 0 for r in case_bm)
        on = sum(r.get('on_map') or 0 for r in case_bm)
        fl = sum((r.get('first') or {}).get('on') or 0 for r in case_bm if r.get('first'))
        qf = sum(r.get('qualifying') or 0 for r in case_bm if r.get('first'))
        if q and qf:
            split = {}
            for k in ('anglo', 'other'):
                sel = [r for r in case_bm if r.get('rooted') == k and r.get('first')]
                a, b = sum(r['first']['on'] for r in sel), sum(r['qualifying'] for r in sel)
                if b:
                    split[k] = {'on': a, 'of': b, 'pct': int(round(100.0 * a / b))}
            out['major'] = {'on': on, 'tested': q, 'pct_now': int(round(100.0 * on / q)),
                            'blind_on': fl, 'blind_of': qf,
                            'pct': int(round(100.0 * fl / qf)),
                            'about': int(5 * round(20.0 * fl / qf)),
                            'lists': len(case_bm), 'split': split,
                            'unnamed': sum(r.get('unnamed') or 0 for r in case_bm),
                            'fails': sum(r.get('fails') or 0 for r in case_bm)}
    # The rest of the published record: national counts of one kind of case each.
    nat = cov.get('national') or {}
    rows = []
    for smp in nat.get('samples', []):
        r = {k: v for k, v in smp.items() if k != 'filter'}
        r['on'] = count_filter(smp['filter'], cases) if smp.get('filter') else smp.get('on', 0)
        r['pct'] = round(100.0 * r['on'] / smp['total'], 1) if smp.get('total') else None
        rows.append(r)
    if rows:
        ps = sorted(r['pct'] for r in rows if r['pct'] is not None)
        m = len(ps)
        med = ps[m // 2] if m % 2 else (ps[m // 2 - 1] + ps[m // 2]) / 2.0
        out['national'] = {'what': nat.get('what', ''), 'left_out': nat.get('left_out', ''),
                           'samples': rows, 'median': med, 'lo': ps[0], 'hi': ps[-1],
                           'about': max(5, int(5 * round(med / 5.0)))}
    return out




def global_summary(cases, field, cov, pats):
    """The top-centre summary box: one writeup of the whole map.

    The prose lives in data/global_summary.json. The figures in braces are
    filled in here, so they follow the case file and the coverage checks as
    the map grows. Shares of the world come from the field estimate, never
    from the map's own counts, which describe only what has surfaced.
    """
    g = load('global_summary.json', {})
    if not g.get('sections'):
        return {}
    n = len(cases) or 1
    pc = lambda k: int(round(100.0 * k / n))
    yrs = [c.get('y') or 0 for c in cases]
    st = collections.Counter(c.get('status') for c in cases)
    conds = load('conditions.json', {})
    rows, alias = conds.get('rows', {}), conds.get('alias', {})
    key = lambda c: alias.get(c, c)
    severe = {k for k, v in rows.items() if v.get('sea', 0) >= 7.5}
    weak = {k for k, v in rows.items() if v.get('sea', 0) >= 8 and v.get('res', 10) < 4}
    by_c = collections.Counter(c['c'] for c in cases)
    fi, fb = field.get('inf', {}), field.get('bk', {})
    mid = lambda d, k: (d.get(k) or {}).get('mid', 0)
    r5 = lambda v: int(5 * round(v / 5.0)) if v >= 5 else int(round(v))
    mj, nt = cov.get('major') or {}, cov.get('national') or {}
    v = {
        'cases': format(len(cases), ','), 'countries': len(by_c),
        'since2000': pc(sum(1 for y in yrs if y >= 2000)), 'since2015': pc(sum(1 for y in yrs if y >= 2015)),
        'est': pc(sum(1 for c in cases if c.get('lik') == 'established')),
        'conv': pc(st['convicted']), 'charged': pc(st['indicted']), 'inv': pc(st['investigation']),
        'undone': pc(st['acquitted'] + st['annulled']),
        'now': format(sum(1 for c in cases if c.get('rel') == 'now'), ','),
        'f_corp': r5(mid(fi, 'corp')), 'f_crime': r5(mid(fi, 'crime')), 'f_state': r5(mid(fi, 'state')),
        'f_small': r5(sum(mid(fi, k) for k in ('faith', 'money', 'lodge', 'elite', 'lender'))),
        'f_company': r5(mid(fb, 'company')), 'f_security': r5(mid(fb, 'security')),
        'f_two': r5(mid(fb, 'company') + mid(fb, 'security')),
        'f_cabinet': r5(mid(fb, 'cabinet')), 'f_legis': r5(mid(fb, 'legis')), 'f_court': r5(mid(fb, 'court')),
        'f_finance': r5(mid(fb, 'finance')), 'f_exec': r5(mid(fb, 'exec')),
        'severe_n': len(severe), 'severe_weak': len(weak),
        'severe_share': pc(sum(1 for c in cases if key(c['c']) in severe)),
        'us': by_c.get('United States', 0), 'it': by_c.get('Italy', 0), 'ro': by_c.get('Romania', 0),
        'major_about': mj.get('about', '?'), 'major_now': mj.get('pct_now', '?'), 'nat_about': nt.get('about', '?'),
    }
    fill = lambda t: re.sub(r'\{(\w+)\}', lambda m: str(v[m.group(1)]), t)
    titles = {p['id']: p['title'] for p in pats}
    out = {'title': g['title'], 'sub': fill(g.get('sub', '')), 'foot': fill(g.get('foot', '')), 'sections': []}
    for sec in g['sections']:
        out['sections'].append({'h': sec.get('h', ''), 'p': [fill(x) for x in sec.get('p', [])],
                                'pats': [[k, titles[k]] for k in sec.get('pats', []) if k in titles]})
    return out


def hypotheses(h, cases):
    """Pass the hypotheses through, with a live count of what the map holds in each one's countries.

    A hypothesis is this map's own reasoning, not a case, so nothing here
    touches the case file or the shading. The only thing computed is how many
    cases the map actually holds in the countries a hypothesis names, which is
    the figure that makes a thin record visible rather than asserted.
    """
    items = (h or {}).get('items') or []
    if not items:
        return {}
    import collections as _c
    per = _c.Counter(c['c'] for c in cases)
    out = []
    for it in items:
        cs = it.get('countries') or []
        out.append({'id': it['id'], 'kind': it.get('kind', 'gap'), 'title': it['title'],
                    'claim': it['claim'], 'rule': it['rule'], 'conditions': it.get('conditions', ''),
                    'documented': it.get('documented', ''), 'would_show': it.get('would_show', ''),
                    'would_refute': it.get('would_refute', ''), 'pattern': it.get('pattern'),
                    'story': it.get('story') or [],
                    'way': it.get('way', ''),
                    'countries': cs, 'held': sum(per.get(x, 0) for x in cs)})
    return {'what': h.get('_what', ''), 'asof': h.get('_asof', ''), 'ways': h.get('_ways', {}), 'items': out}


# Boilerplate that carries no information about which case an item names.
_UNUSED_NOISE = set("""united states of america v vs matter the a an and in re inc ltd llc plc
limited corporation corp company companies group holdings formerly known fka f/k/a
deferred prosecution agreement with sfo doj sec enforcement action actions related
involvement multiple countries between senator president et al case no court
report parts volumes subject""".split())


def bench_rollcall(rows):
    """Print every unmatched benchmark item at build time.

    benchmarks() catches the forward failure — an item pointing at a case that
    has been dropped. The reverse failure has no such guard: an item left at
    null after a case covering it was added goes on reporting a gap forever,
    and two rounds did exactly that, so the published share understated the map
    for weeks. Fuzzy-matching labels to titles was tried and is not good enough
    to rely on: at a threshold where its suggestions are worth reading it finds
    almost nothing, and at useful recall it is wrong about half the time. So
    this does not guess. It prints the list, every build, where whoever ran the
    build will see it, because the failure was that nobody read it.
    """
    gaps = [(r.get('name') or '', m.get('label', ''))
            for r in rows if r.get('kind') == 'case'
            for m in r.get('miss', []) if not m.get('oos') and not m.get('out')]
    if not gaps:
        print('benchmarks: every item inside the test is matched to a case')
        return
    print('\nbenchmarks: %d item(s) count as not shown. Check each against the '
          'case file before treating it as a research gap:' % len(gaps))
    for name, label in gaps:
        print('  [%s] %s' % (name[:34], label[:74]))
    print()


def benchmarks(cov, cases):
    """Check the map against lists other people published.

    A register says how many things its publisher counted. A benchmark goes further: it
    names them one by one, so each item can be looked for on the map. Every item carries
    either the title of the case that covers it or nothing, and the title is checked
    against the live case file here. If a case is later dropped, its benchmark item falls
    back to missing and the title is reported as stale, so the figure cannot drift away
    from the data behind it.
    """
    live = {c['n'] for c in cases if c.get('n')}
    out = []
    for b in cov.get('benchmarks', []):
        items = b.get('items', [])
        if not items:
            continue
        on, oos, miss, stale = 0, 0, [], []
        unnamed = fails = 0
        for it in items:
            if it.get('oos'):
                oos += 1
                miss.append({'label': it.get('label', ''), 'note': it.get('note', ''), 'oos': True})
                continue
            if it.get('out') and not (it.get('case') and it['case'] in live):
                if it['out'] == 'unnamed':
                    unnamed += 1
                else:
                    fails += 1
                miss.append({'label': it.get('label', ''), 'note': it.get('note', ''), 'out': it['out']})
                continue
            ttl = it.get('case')
            if ttl and ttl in live:
                on += 1
                continue
            if ttl:
                stale.append(ttl)
            miss.append({'label': it.get('label', ''), 'note': it.get('note', '')})
        r = {k: v for k, v in b.items() if k != 'items'}
        r['total'] = len(items)
        r['oos'] = oos
        r['tested'] = len(items) - oos
        r['qualifying'] = r['tested'] - unnamed - fails
        r['unnamed'], r['fails'] = unnamed, fails
        r['on_map'] = on
        r['share'] = round(100.0 * on / r['qualifying'], 1) if r['qualifying'] else None
        r['miss'] = miss
        if stale:
            r['stale'] = stale
        out.append(r)
    out.sort(key=lambda r: (r.get('kind') or '', -(r.get('tested') or 0), -(r.get('share') or 0)))
    return out


def recency(y):
    """A present-tense map: what is happening now counts most."""
    y = y or 0
    return 1.0 if y >= 2010 else 0.75 if y >= 1990 else 0.5 if y >= 1945 else 0.3


def band_of(v):
    return 0 if v >= 7.5 else 1 if v >= 6 else 2 if v >= 4.5 else 3 if v >= 3 else 4


def pctl(vals, q):
    vals = sorted(vals)
    if not vals:
        return 1
    i = min(len(vals) - 1, max(0, int(round(q * (len(vals) - 1)))))
    return vals[i]


def main():
    cond = load('conditions.json')
    caps = load('capitals.json')  # noqa: F841 - kept for the branch/chapter dots, not drawn today.
    # Three of its coordinates named one place and gave another's: St. George's sat in
    # Lorraine, Brasília at Brazil's geographic centre, Tunis in the central desert.
    # Corrected 12 November 2026 from where this map's own sourced cases put those cities.
    cases = load('cases.json', [])
    od = load('orgs.json', {'orgs': [], 'channels': []})
    orgs, channels = od['orgs'], od['channels']
    cnotes = load('cnotes.json', {})
    rows_c = dict(cond['rows'])
    alias = dict(cond['alias'])
    # Taiwan and the Holy See are outside the GI-TOC score set. They are scored here with
    # conditions borrowed from the nearest comparable jurisdiction, and the popup says so.
    PROXY = {'Taiwan': ('Korea, Rep.', 'The Global Organized Crime Index does not score Taiwan. Its conditions figures are South Korea\'s, used as the closest comparable democracy in the region.'),
             'Kosovo': ('North Macedonia', 'The Global Organized Crime Index does not score Kosovo. Its conditions figures are North Macedonia\'s, a neighbouring state of similar size and history, used as a stand-in.'),
             'Vatican City': ('Italy', 'The Global Organized Crime Index does not score the Holy See. Its conditions figures are Italy\'s, the state that surrounds it and whose banks and courts handled the IOR cases.')}
    for k, (src, note) in PROXY.items():
        rows_c[k] = dict(rows_c[src]); rows_c[k]['proxy'] = note
    alias['Taiwan'] = 'Taiwan'; alias['Vatican'] = 'Vatican City'
    names = set(rows_c)

    # ---------------------------------------------------------------- checks
    OFFSETS = set()
    bad = [c for c in cases if c['c'] not in names and c['c'] not in OFFSETS]
    if bad:
        for b in bad:
            print('  unknown country in case:', b['c'], '|', b['n'], file=sys.stderr)
        sys.exit('fix country names above')
    okeys = {o['k'] for o in orgs}
    oname = {o['k']: o['n'] for o in orgs}
    otype = {o['k']: o['ty'] for o in orgs}

    # ---------------------------------------------------------------- documented record
    doc_raw = {k: 0.0 for k in names}
    for c in cases:
        if c['c'] in doc_raw:
            doc_raw[c['c']] += case_w(c)
    nz = [v for v in doc_raw.values() if v > 0]
    DCAP = max(1.0, pctl(nz, 0.95))
    doc = {k: (0 if v <= 0 else min(10, 10 * math.log1p(v) / math.log1p(DCAP))) for k, v in doc_raw.items()}

    # ---------------------------------------------------------------- reach
    reach_raw = {k: 0.0 for k in names}
    present = {k: [] for k in names | OFFSETS}          # (org key, est?, weight)
    for o in orgs:
        w = TYPE_W.get(o['ty'], 1.0)
        for cn in o.get('reach', []):
            if cn in present and not any(p[0] == o['k'] and not p[1] for p in present[cn]):
                reach_raw[cn] = reach_raw.get(cn, 0) + w; present[cn].append((o['k'], False, w))
        for cn in o.get('reach_est', []):
            if cn in present and not any(p[0] == o['k'] for p in present[cn]):
                reach_raw[cn] = reach_raw.get(cn, 0) + 0.5 * w; present[cn].append((o['k'], True, 0.5 * w))
    # an organisation's documented case in a country is proof of presence there too
    for c in cases:
        k = c.get('org')
        if k in okeys and c['c'] in present and not any(p[0] == k and not p[1] for p in present[c['c']]):
            old = sum(p[2] for p in present[c['c']] if p[0] == k)
            neww = old + TYPE_W.get(otype[k], 1.0) * 0.5
            present[c['c']] = [p for p in present[c['c']] if p[0] != k] + [(k, False, neww)]
            reach_raw[c['c']] = reach_raw.get(c['c'], 0) + TYPE_W.get(otype[k], 1.0) * 0.5
    RCAP = max(1.0, pctl([v for kk, v in reach_raw.items() if v > 0 and kk in names], 0.92))
    reach = {k: min(10, 10 * v / RCAP) for k, v in reach_raw.items()}

    # ------------------------------------------------- where infiltration comes from
    # Derived from this map's own records, unlike the three GI-TOC lenses. See source.py
    # for what it can and cannot say, and for the five aggregator dots it corrects.
    SRC = source.countries(cases, orgs, names)
    src_out_raw = {k: len(SRC['abroad'][k]) for k in names}
    src_rec_raw = {k: SRC['rec'][k] for k in names}
    SOCAP = max(1.0, pctl([v for v in src_out_raw.values() if v > 0], 0.92))
    SRCAP = max(1.0, pctl([v for v in src_rec_raw.values() if v > 0], 0.95))
    src_out = {k: (0 if v <= 0 else min(10, 10 * v / SOCAP)) for k, v in src_out_raw.items()}
    src_rec = {k: (0 if v <= 0 else min(10, 10 * math.log1p(v) / math.log1p(SRCAP))) for k, v in src_rec_raw.items()}

    rows = {}
    for k in names:
        r = rows_c[k]
        cnd = (r['sea'] + (10 - r['res'])) / 2
        rows[k] = {'doc': round(doc[k], 2), 'reach': round(reach[k], 2),
                   'srcout': round(src_out[k], 2), 'srcrec': round(src_rec[k], 2),
                   'srcn': src_rec_raw[k], 'srcab': SRC['abroad'][k],
                   'srchome': SRC['at_home'][k], 'srcorgs': SRC['orgs'][k],
                   'meta': round((cnd + r['sea']) / 2, 2), 'cond': round(cnd, 2), 'sea': r['sea'], 'res': r['res'],
                   'band': band_of(cnd), 'est': doc[k] == 0, 'raw': round(doc_raw[k], 2),
                   'pres': [[p[0], 1 if p[1] else 0, round(p[2], 3)] for p in present[k]]}
        if r.get('proxy'): rows[k]['cproxy'] = r['proxy']

    # ---------------------------------------------------------------- points
    case_out = []
    for c in cases:
        x = {kk: c[kk] for kk in ('n', 'c', 'lat', 'lng', 'y', 'bk', 'status', 'rank', 'd', 'cite') if kk in c}
        if c.get('url'): x['url'] = c['url']
        if c.get('undone'): x['undone'] = c['undone']
        x['org'] = c.get('org', '')
        x['i'] = len(case_out)
        x['on'] = oname.get(c.get('org'), c.get('org_label', c.get('org', '')))
        if c.get('arch'): x['arch'] = c['arch']
        for f in ('inf', 'who', 'tgt', 'rel', 'lik', 'why', 'src', 'inside'):
            if c.get(f): x[f] = c[f]
        x['int'] = int(c.get('int') or 3); x['wide'] = int(c.get('wide') or 2)
        x['w'] = round(case_w(c), 4)
        case_out.append(x)

    ent = []
    for o in orgs:
        ent.append({'s': o['ty'], 'k': o['k'], 'n': o['n'], 'c': o['c'], 'lat': o['lat'], 'lng': o['lng'],
                    'y': o.get('founded', ''), 'ended': o.get('ended'), 'status': o.get('status', 'active'),
                    'role': o.get('hq', ''), 'd': o['d'], 'cite': o.get('cite', ''), 'url': o.get('url', ''),
                    'nr': len(o.get('reach', [])), 'ne': len(o.get('reach_est', [])),
                    'rsrc': o.get('reach_src', ''), 'reach_list': o.get('reach', []),
                    'inf': o.get('inf', 'elite'), 'active': bool(o.get('active', True)), 'wide': int(o.get('wide') or 2)})
    for e in ent:
        cs = [c for c in case_out if c['org'] == e['k']]
        e['int'] = max([c['int'] for c in cs] or [1])
        e['rel'] = 'now' if e['active'] else ('legacy' if any(c.get('rel') in ('now', 'legacy') for c in cs) else 'past')

    groups = []

    routes = []
    for ch in channels:
        routes.append({'n': ch['n'], 'p': ch['p'], 'e': ch.get('edges'), 'inf': ch.get('inf', ''), 'org': ch.get('org', ''),
                       'note': {'d': ch['d'], 'cite': ch.get('cite', '') + (
                           (' — <a href="' + ch['url'] + '" target="_blank" rel="noopener" style="color:var(--accent-hi);">source</a>') if ch.get('url') else '')}})

    spread(case_out); spread(ent)

    _pats = load('patterns.json', [])
    stale_titles(_pats, case_out)
    pattern_rollcall(_pats, case_out)
    reach_drift(orgs, cases)

    import collections as _co
    _cityc = _co.Counter(c['city'] for c in cases if c.get('city'))
    _topcity, _topcity_n = _cityc.most_common(1)[0] if _cityc else ('Washington', 0)
    data = {'rows': rows, 'alias': alias, 'cases': case_out, 'lenses': LENSES + [dict(l, desc=l['desc'] % (SRC['attributed'], len(cases))) for l in SRC_LENSES], 'bands': BANDS,
            'sectors': TYPES, 'entities': ent, 'casebuckets': CASE_BUCKETS, 'groups': groups,
            'routes': routes, 'quarantine': [], 'dupes': [], 'qdup': [], 'notes': [], 'noted': 0,
            'patterns': build_patterns(_pats, case_out, ent, channels),
            'bts': paragraphs(load('bts.json', {})),
            'reloc': [], 'cnotes': cnotes, 'gtypes': TYPES, 'recovered': [],
            'orgnames': oname, 'orgtypes': otype,
            'field': load('field_estimate.json', {}),
            'entrank': source.entities(cases, orgs),
            'srcmeta': {'attributed': SRC['attributed'], 'unattributed': SRC['unattributed'],
                        'total': len(cases), 'fixed': source.ORIGIN_FIX,
                        'noorigin': sorted(source.NO_ORIGIN)},
            'coverage': coverage(case_out),
            'inf': INF, 'tgt': TGT, 'rel': REL, 'lik': LIK, 'intl': INTL, 'widel': WIDEL, 'typew': TYPE_W,
            'offpres': {k: [[p[0], 1 if p[1] else 0] for p in present[k]] for k in OFFSETS if present.get(k)},
            'meta': {'dcap': round(DCAP, 2), 'rcap': round(RCAP, 2), 'n_orgs': len(orgs),
                     'n_cases': len(case_out), 'n_branches': len(groups), 'n_routes': len(routes),
                     'n_est_branches': sum(g['est'] for g in groups),
                     'topcity': _topcity, 'topcity_n': _topcity_n}}

    bks = load('backers.json', [])
    known = {o['k'] for o in orgs} | {x['k'] for x in bks}
    for x in bks:
        x['backs'] = [k for k in x.get('backs', []) if k in known]
    data['backers'] = [x for x in bks if x['backs']]
    _hyp = load('hypotheses.json', {})
    data['hyp'] = hypotheses(_hyp, case_out)
    data['iso'] = load('iso3.json', {})
    data['lists'] = load('lists.json', {}).get('lists', [])
    data['gsum'] = global_summary(case_out, data['field'], data['coverage'], data['patterns'])
    data['gloss'] = load('glossary.json', {})
    import about
    html = open(os.path.join(HERE, 'app_template.html')).read()
    plate = base64.b64encode(open(os.path.join(HERE, 'plate.webp'), 'rb').read()).decode()
    html = html.replace('"__PLATE__"', '"data:image/webp;base64,' + plate + '"')
    html = html.replace('__BASEMAPS__', open(os.path.join(HERE, 'basemaps.js')).read())
    import story
    html = html.replace('__STORY__', json.dumps(story.story(data), ensure_ascii=False))
    html = html.replace('__ABOUT__', json.dumps(about.about(data), ensure_ascii=False))
    html = html.replace('var DATA = __DATA__;', 'var DATA = ' + json.dumps(data, ensure_ascii=False, separators=(',', ':')) + ';')
    open(OUT, 'w').write(html)
    print('wrote', os.path.relpath(OUT), round(os.path.getsize(OUT) / 1e6, 2), 'MB;',
          len(case_out), 'cases,', len(ent), 'orgs,', len(groups), 'branches,', len(routes), 'channels')


def para(t):
    """Break a long write-up into paragraphs of about three sentences so it does not read as
    one wall of text. Paragraph breaks the writer gave are kept. A sentence ends at a full stop
    after a lower-case letter, digit or closing bracket/quote, followed by a capital."""
    if not t:
        return t
    if '\n' in t:
        return '<br><br>'.join(x.strip() for x in re.split(r'\n\s*\n|\n', t) if x.strip())
    s = re.split(r'(?<=[a-z0-9\)\]\u2019\'"])\. (?=[A-Z\u00c0-\u00de])', t)
    if len(t) > 650 and len(s) > 3:
        s = [x if x.endswith('.') else x + '.' for x in s]
        return '<br><br>'.join(' '.join(s[i:i + 3]) for i in range(0, len(s), 3))
    return t


def paragraphs(bts):
    out = {}
    for k, v in bts.items():
        v = dict(v)
        v['d'] = para(v['d'])
        out[k] = v
    return out


def spread(items):
    """Many records share one coordinate — 73 of them sit on Washington's. Stacked, only the
    top one can be clicked. Each is nudged onto a sunflower spiral around its own point, a few
    kilometres at most, so the cluster still reads as that city and every marker is reachable."""
    by = {}
    for x in items:
        by.setdefault((round(x['lat'], 3), round(x['lng'], 3)), []).append(x)
    for (lat, lng), xs in by.items():
        n = len(xs)
        if n < 2:
            continue
        rad = min(0.11, 0.02 + 0.012 * math.sqrt(n))
        coslat = max(0.25, math.cos(math.radians(lat)))
        for i, x in enumerate(sorted(xs, key=lambda z: z.get('n', ''))):
            a = i * 2.39996323
            d = rad * math.sqrt((i + 0.5) / n)
            x['lat'] = round(lat + d * math.sin(a), 5)
            x['lng'] = round(lng + d * math.cos(a) / coslat, 5)


def pattern_cases(p, cases):
    """Pick the cases one pattern covers. The single place that decides it."""
    orgs = p.get('orgs', [])
    anyorg = p.get('all_orgs') or ((p.get('case_inf') or p.get('case_tgt')) and not orgs)
    pc = [c for c in cases if (c.get('org') in orgs or anyorg)]
    if p.get('case_inf'): pc = [c for c in pc if c.get('inf') in p['case_inf']]
    if p.get('case_tgt'): pc = [c for c in pc if c.get('tgt') in p['case_tgt']]
    if p.get('case_rel'): pc = [c for c in pc if c.get('rel') in p['case_rel']]
    if p.get('case_bk'): pc = [c for c in pc if c['bk'] in p['case_bk']]
    if p.get('case_countries'): pc = [c for c in pc if c['c'] in p['case_countries']]
    if p.get('case_status'): pc = [c for c in pc if c['status'] in p['case_status']]
    if p.get('case_match'): pc = [c for c in pc if re.search(p['case_match'], c['n'] + ' ' + c['d'], re.I)]
    if p.get('extra_cases'):
        ids = {id(c) for c in pc}
        pc += [c for c in cases if id(c) not in ids and re.search(p['extra_cases'], c['n'] + ' ' + c['d'])]
    for ef in p.get('extra_from', []):
        ids = {id(c) for c in pc}
        pc += [c for c in cases if id(c) not in ids and c.get('org') == ef['org'] and re.search(ef['re'], c['n'] + ' ' + c['d'] + ' ' + c.get('cite', ''))]
    if p.get('case_titles'):
        ids = {id(c) for c in pc}; want = set(p['case_titles'])
        pc += [c for c in cases if id(c) not in ids and c['n'] in want]
    if p.get('case_exclude'): pc = [c for c in pc if not re.search(p['case_exclude'], c['n'] + ' ' + c['d'], re.I)]
    return pc


def reach_drift(orgs, cases):
    """Print organisations holding a case in a country their `reach` does not list.

    The effect is narrower than it looks, and worth stating so nobody "fixes" it
    the wrong way. `reach` is the asserted-reach list and counts at an
    organisation's full type weight; the loop in main() marked "a documented case
    in a country is proof of presence there too" already adds any case country
    that `reach` missed, at half that weight. So a missing entry never loses the
    country from the reach score or from the country's `pres` list -- it only
    lands there at half weight.

    What is actually inconsistent is which case countries are listed. Rolls-Royce
    lists Brazil, Indonesia, Kazakhstan and Thailand, all of which have cases, and
    omits India, which also has one, so two cases of the same kind are weighted
    differently. Making it consistent means choosing a direction: list every case
    country in `reach` (full weight, matches most entries today) or strip them all
    out and let the half-weight rule carry them. That changes country shading, so
    it is the owner's call and this only reports.
    """
    byorg = {}
    for c in cases:
        if c.get('org'):
            byorg.setdefault(c['org'], set()).add(c['c'])
    known = {o['k']: o for o in orgs}
    drift = []
    for k, cs in byorg.items():
        o = known.get(k)
        if not o:
            drift.append((k, sorted(cs), True)); continue
        gap = sorted(cs - set(o.get('reach', [])) - set(o.get('reach_est', [])))
        if gap:
            drift.append((k, gap, False))
    if not drift:
        return
    drift.sort(key=lambda d: -len(d[1]))
    print('reach: %d of %d organisations with cases hold one in a country their reach '
          'does not list (half weight instead of full; see reach_drift docstring):'
          % (len(drift), len(byorg)))
    for k, gap, unknown in drift[:8]:
        print('    %s%s: %s' % (k, ' (NO SUCH ORG KEY)' if unknown else '', ', '.join(gap)))
    if len(drift) > 8:
        print('    ... and %d more' % (len(drift) - 8))


def stale_titles(pats, cases):
    """Warn when a curated case_titles list points at a case no longer on the map.

    A curated title is a string, so removing a case leaves the pattern holding a
    name that matches nothing, silently. It happened on 15 November 2026: two
    records of the same $2m paid for Rio's 2016 host-city votes were merged, and
    the one that went had been curated into bought_inside_intl_bodies, so that
    pattern quietly lost a case it still should have had. Cheap to check, and the
    fix is to point the list at the surviving record.
    """
    live = {c['n'] for c in cases}
    bad = [(p.get('id'), t) for p in pats for t in (p.get('case_titles') or []) if t not in live]
    if not bad:
        return
    print('patterns: %d curated title(s) point at a case that is no longer on the map:' % len(bad))
    for pid, t in bad:
        print('    %s: %s' % (pid, t))


def pattern_rollcall(pats, cases):
    """Print how many cases sit in no pattern at all, at build time.

    Eight patterns select their cases from a hand-written list of titles, so
    every case added after a list was written is orphaned by construction, and
    nothing said so. Widening those patterns with a field selector was proposed
    and measured instead of adopted. Giving the kickbacks pattern inf corp/money
    and tgt gov/intl selects 464 cases but sweeps in work that is not kickbacks
    at all -- consultancies seconded to write tax law, a financier given a desk
    in Downing Street, lobbying of MEPs -- while still missing 10 of its own
    curated titles. Adding a bribery-word regex to that selector cuts the sweep
    but then misses 32 of the 97, among them Al-Yamamah, Lockheed/Tanaka, Elf
    Aquitaine, Angolagate, Fishrot and Flick, because their records say money
    reached someone rather than that anyone was bribed. What the lists encode is
    a judgement about what a payment bought, and no field combination or word
    stands in for it.

    So this does not widen anything either. It counts the orphans and prints
    them grouped, so that extending a curated list stays a decision someone
    makes case by case, with the size of the backlog in front of them.

    On 12 November 2026 that backlog was worked: 387 of 405 orphans were
    assigned to a curated list by hand, and the 18 that were left are in
    data/pattern_orphans.json with the reason for each. So an orphan that is
    not in that file is new work, and this prints the two separately.
    """
    seen = set()
    for p in pats:
        for c in pattern_cases(p, cases):
            seen.add(id(c))
    orph = [c for c in cases if id(c) not in seen]
    if not orph:
        return
    by = {}
    for c in orph:
        by.setdefault((c.get('inf'), c.get('tgt')), 0)
        by[(c.get('inf'), c.get('tgt'))] += 1
    top = sorted(by.items(), key=lambda kv: -kv[1])[:8]
    settled = load('pattern_orphans.json', {}).get('left', {})
    fresh = [c for c in orph if c['n'] not in settled]
    print('patterns: %d of %d cases sit in no pattern -- %d reviewed and left there '
          'on purpose (data/pattern_orphans.json), %d awaiting a hand decision:'
          % (len(orph), len(cases), len(orph) - len(fresh), len(fresh)))
    print('  ' + ';  '.join('%s into %s: %d' % (i or '?', t or '?', n) for (i, t), n in top))
    for c in fresh[:12]:
        print('    new orphan: %s (%s into %s)' % (c['n'], c.get('inf'), c.get('tgt')))


def build_patterns(pats, cases, ent, channels):
    """Turn hand-written pattern records into what the page draws.

    Hand fields: id, title, kind, summary, orgs, roles, countries [{c, role, note}],
    links [{from,to,label,years,a,b}], timeline [{year,event,url}], confirmed_by,
    uncertain, implications, presence (bool), view [[s,w],[n,e]].
    Derived: every country holding a case of one of the pattern's organisations, every
    headquarters, presence countries when asked, the cases as timeline entries, cases per
    decade, and the organisations' channels as links.
    """
    E = {e['k']: e for e in ent}
    out = []
    for p in pats:
        orgs = p.get('orgs', [])
        pc = pattern_cases(p, cases)
        roles = list(p.get('roles', []))
        cmap, cn = {}, {}
        def role(name):
            if name not in roles: roles.append(name)
            return roles.index(name)
        for x in p.get('countries', []):
            cmap[x['c']] = role(x['role']); cn[x['c']] = x.get('note', '')
        byc = {}
        for c in pc: byc.setdefault(c['c'], []).append(c)
        for k, cs in byc.items():
            if k not in cmap:
                rbs = p.get('role_by_status')
                rbf = p.get('role_by')
                if rbf:
                    order_ = list(rbf['map'])
                    best = sorted(cs, key=lambda z: order_.index(z.get(rbf['field'])) if z.get(rbf['field']) in order_ else 99)[0]
                    cmap[k] = role(rbf['map'].get(best.get(rbf['field']), p.get('case_role', 'Documented case')))
                elif rbs:
                    best = sorted(cs, key=lambda z: list(rbs).index(z['status']) if z['status'] in rbs else 99)[0]
                    cmap[k] = role(rbs.get(best['status'], p.get('case_role', 'Documented case')))
                else:
                    cmap[k] = role(p.get('case_role', 'Documented case'))
            if not cn.get(k):
                cs = sorted(cs, key=lambda z: z.get('y') or 0)
                cn[k] = '; '.join('%s (%s, %s)' % (z['n'], z.get('y', ''), z['status']) for z in cs[:6]) + \
                        ('; and %d more' % (len(cs) - 6) if len(cs) > 6 else '') + '.'
        for k in ([] if p.get('no_hq') else orgs):
            e = E.get(k)
            if e and e['c'] not in cmap:
                cmap[e['c']] = role('Headquarters'); cn[e['c']] = 'Headquarters of ' + e['n'] + '.'
        if p.get('presence'):
            for k in orgs:
                for c in (E.get(k, {}).get('reach_list') or []):
                    if c not in cmap:
                        cmap[c] = role('Presence, no case'); cn[c] = ''
        tl = [dict(t) for t in p.get('timeline', [])]
        big = len(pc) > 60
        for c in pc:
            if c.get('y') and (not big or (c.get('int') or 3) >= 4):
                tl.append({'year': c['y'], 'event': c['n'] + ' \u2014 ' + c['c'] + ' (' + c['status'] + ')', 'url': c.get('url', '')})
        tl.sort(key=lambda t: (t['year'], t['event']))
        years = [t['year'] for t in tl if t.get('year')]
        span = [min(years), max(years)] if years else ['', '']
        dec = {}
        for c in pc:
            if c.get('y'): dec[c['y'] // 10 * 10] = dec.get(c['y'] // 10 * 10, 0) + 1
        series = []
        if dec:
            for d in range(min(dec), max(dec) + 10, 10): series.append([d, dec.get(d, 0)])
        links = [dict(l) for l in p.get('links', [])]
        for ch in channels:
            if ch.get('org') in orgs and len(ch.get('p', [])) >= 2:
                pl = ch.get('places') or []
                links.append({'from': pl[0] if pl else '', 'to': pl[-1] if pl else '', 'label': ch['n'], 'years': ch.get('years', ''), 'p': ch['p'], 'e': ch.get('edges')})
        out.append({'id': p['id'], 'title': p['title'], 'kind': p.get('kind', ''), 'summary': para(p['summary']),
                    'orgs': orgs, 'roles': roles, 'cmap': cmap, 'cnotes': cn, 'links': links,
                    'timeline': tl, 'series': series, 'span': span, 'ncases': len(pc),
                    'confirmed_by': p.get('confirmed_by', []), 'uncertain': p.get('uncertain', ''),
                    'implications': p.get('implications', ''), 'view': p.get('view'),
                    'cids': [c['i'] for c in pc], 'root': bool(p.get('root'))})
    return out


if __name__ == '__main__':
    sys.path.insert(0, HERE)
    main()
