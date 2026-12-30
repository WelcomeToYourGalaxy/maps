#!/usr/bin/env python3
"""Build government_gangs.html from the page shell and the data folder.

    python3 make_template.py    (only when ../secret-society-src/app_template.html changed)
    python3 build.py            -> writes ../government_gangs.html

Inputs (all in ./data):
    cases.json           one object per group nested inside a government
    patterns.json        the patterns; each selects its groups by tag
    bts.json             country accounts {"Italy": {"d": ...}}
    global_summary.json  the top-centre writeup; {braces} are filled in here
    hypotheses.json      the "Potential" list: forecasts, not records
    glossary.json        hover definitions
    vdem.json            V-Dem v16 scores for 2025, the country shading
    iso3.json            country name -> ISO3, shared with the Infiltration Map

The basemaps and the Atlas plate are read from ../secret-society-src so there is one copy.
"""
import json, collections, math, re, base64, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
SHARED = os.path.join(HERE, '..', 'secret-society-src')
D = lambda f: os.path.join(HERE, 'data', f)
OUT = os.path.join(HERE, '..', 'government_gangs.html')
sys.path.insert(0, HERE)

CASE_BUCKETS = [
  ['exec', 'Head of state & the palace', 'Presidents, monarchs, prime ministers and their own offices and households.'],
  ['cabinet', 'Ministries & civil service', 'Ministers, the departments under them and the permanent officials who staff them.'],
  ['legis', 'Parliaments & parties', 'Members of national legislatures and the parties that choose the candidates.'],
  ['local', 'Regional & city government', 'Governors, mayors, state and provincial governments and town halls.'],
  ['court', 'Judges & prosecutors', 'Courts, tribunals and the offices that decide who is charged.'],
  ['security', 'Military, police & intelligence', 'Armies, paramilitary forces, police and spy services.'],
  ['finance', 'Central banks, funds & tax', 'Central banks, state banks, sovereign wealth funds, finance ministries and tax offices.'],
  ['company', 'State companies & public contracts', 'State-owned companies, and the public contracts, licences and monopolies a government hands out.'],
  ['intl', 'International bodies', 'The European Union\'s institutions, UN agencies and other bodies that serve many countries.'],
]
INF = [
  {'k': 'family', 'label': 'Family', 'd': 'Nepotism and dynasty: a leader\'s spouse, children, siblings and in-laws given posts, or an office handed down from parent to child.'},
  {'k': 'crony', 'label': 'Friends & business partners', 'd': 'Cronyism: friends of the people in power who are handed state contracts, licences, monopolies or companies.'},
  {'k': 'party', 'label': 'Party machine', 'd': 'Patronage and clientelism: a party that fills the public payroll with its own members, or trades jobs, benefits and budget money for votes.'},
  {'k': 'clan', 'label': 'Clan, hometown or ethnic group', 'd': 'Posts filled from the leader\'s own village, province, clan or ethnic group.'},
  {'k': 'sect', 'label': 'Sect & power-sharing bloc', 'd': 'Offices divided by religion or community under a power-sharing deal, with each share handed out by that community\'s leaders.'},
  {'k': 'security', 'label': 'Officers', 'd': 'Serving and retired officers of the army or security services who hold companies, ministries and governorships as a body.'},
  {'k': 'circle', 'label': 'Classmates & inner circle', 'd': 'School friends, former colleagues, aides and fellow members of one professional elite who move into office together and look after one another.'},
]
REL = [['now', 'In place now', 'The group holds its posts today, or its members are on trial for what they did with them.'],
       ['legacy', 'Gone, but still felt', 'The group has lost office, but its fortunes, its appointees, its debts or its habits are still there.'],
       ['past', 'Historical', 'Over, with little direct effect today.']]
LIK = [['established', 'On the record', 'The posts are public record, or a court, an official inquiry, a sanctions authority or an admission has established what was done with them.'],
       ['probable', 'Probable', 'Charged, under official investigation, or documented by reporting with records behind it.'],
       ['possible', 'Suspected', 'Suspected by a credible named source, not yet shown.'],
       ['contested', 'Disputed', 'Acquitted, overturned, or seriously disputed.']]
INTL = ['A single appointment or favour', 'One agency, city or state company', 'Several agencies, a region or a sector', 'A branch of government or the leader\'s office', 'The state itself']
WIDEL = ['One town or agency', 'One region or sector', 'The whole country', 'The country, plus wealth or posts abroad', 'Many countries']
BANDS = [['Severe', '#8c2f3e'], ['High', '#a15a66'], ['Moderate', '#7a6b92'], ['Low', '#5b7f8a'], ['Minimal', '#66786a']]
LENSES = [
  {'k': 'neo', 'label': 'Overall: rule through personal ties', 'accent': '#6b5a78',
   'desc': 'The shading. V-Dem\'s Neopatrimonial Rule Index for 2025, on a scale where 10 is the worst. It combines three things country experts are asked about: how far political support is bought with jobs and favours, how far power sits with one leader free of courts and parliament, and how far office is used for private gain.'},
  {'k': 'client', 'label': 'Favours traded for political support', 'accent': '#4f7d7a',
   'desc': 'The shading. V-Dem\'s Clientelism Index for 2025: how common it is to buy votes, to spend public money on narrow groups of supporters instead of on everyone, and for parties to hold their voters with jobs and gifts instead of policies.'},
  {'k': 'jobs', 'label': 'State jobs given by connection, not merit', 'accent': '#7a6b4a',
   'desc': 'The shading. V-Dem asks its experts whether appointments in the state administration are based on personal and political connections or on skills and merit. The answer for 2025 is turned round here so that 10 means all jobs go by connection.'},
  {'k': 'corr', 'label': 'Office used for private gain', 'accent': '#8e4a5b',
   'desc': 'The shading. V-Dem\'s Regime Corruption Index for 2025: how far politicians and officials use their posts for private or political gain, through bribes, theft and embezzlement, in the executive, the legislature and the courts.'},
]
STATUS_W = {'open': 0.8, 'investigation': 0.55, 'alleged': 0.3, 'convicted': 1.0, 'inquiry': 0.9, 'acknowledged': 0.9, 'designated': 0.8,
            'settled': 0.8, 'indicted': 0.7, 'reported': 0.5, 'annulled': 0.3, 'acquitted': 0.3}
ROLE = {'now': 'In place today', 'legacy': 'Gone, but still felt', 'past': 'Historical'}


def load(name, default=None):
    p = D(name)
    return json.load(open(p)) if os.path.exists(p) else default


def para(t):
    if not t:
        return t
    if '\n' in t:
        return '<br><br>'.join(x.strip() for x in re.split(r'\n\s*\n|\n', t) if x.strip())
    return t


def spread(items):
    """Several groups can share one capital. Each is nudged onto a small spiral round its own
    point, a few kilometres at most, so every marker can be clicked."""
    by = {}
    for x in items:
        by.setdefault((round(x['lat'], 2), round(x['lng'], 2)), []).append(x)
    for (lat, lng), xs in by.items():
        n = len(xs)
        if n < 2:
            continue
        rad = min(0.11, 0.03 + 0.012 * math.sqrt(n))
        coslat = max(0.25, math.cos(math.radians(lat)))
        for i, x in enumerate(sorted(xs, key=lambda z: z.get('n', ''))):
            a = i * 2.39996323
            d = rad * math.sqrt((i + 0.5) / n)
            x['lat'] = round(lat + d * math.sin(a), 5)
            x['lng'] = round(lng + d * math.cos(a) / coslat, 5)


def build_patterns(pats, cases):
    out = []
    for p in pats:
        pc = [c for c in cases if set(p['tags']) & set(c.get('tags', []))]
        roles, cmap, cn = [], {}, {}
        byc = {}
        for c in pc:
            byc.setdefault(c['c'], []).append(c)
        order = ['now', 'legacy', 'past']
        for k, cs in byc.items():
            best = sorted(cs, key=lambda z: order.index(z['rel']))[0]
            r = ROLE[best['rel']]
            if r not in roles:
                roles.append(r)
            cmap[k] = roles.index(r)
            cn[k] = ''
        tl = sorted(({'year': c['y'], 'event': c['n'] + ' \u2014 ' + c['c'], 'url': c.get('url', '')} for c in pc), key=lambda t: (t['year'], t['event']))
        years = [t['year'] for t in tl]
        dec = collections.Counter(c['y'] // 10 * 10 for c in pc)
        series = [[d, dec.get(d, 0)] for d in range(min(dec), max(dec) + 10, 10)] if dec else []
        out.append({'id': p['id'], 'title': p['title'], 'kind': p.get('kind', ''), 'summary': para(p['summary']),
                    'orgs': [], 'roles': roles, 'cmap': cmap, 'cnotes': cn, 'links': [], 'timeline': tl, 'series': series,
                    'span': [min(years), max(years)] if years else ['', ''], 'ncases': len(pc),
                    'confirmed_by': p.get('confirmed_by', []), 'uncertain': p.get('uncertain', ''),
                    'implications': '', 'view': None, 'cids': [c['i'] for c in pc], 'root': bool(p.get('root'))})
    return out


def global_summary(cases, rows, pats):
    g = load('global_summary.json', {})
    if not g.get('sections'):
        return {}
    n = len(cases) or 1
    pc = lambda k: int(round(100.0 * k / n))
    sc = [r for r in rows.values() if not r.get('ns')]
    inf = collections.Counter(c['inf'] for c in cases)
    v = {'groups': len(cases), 'countries': len({c['c'] for c in cases}),
         'now': sum(1 for c in cases if c['rel'] == 'now'), 'legacy': sum(1 for c in cases if c['rel'] == 'legacy'),
         'family': inf['family'], 'party': inf['party'], 'crony': inf['crony'], 'security': inf['security'],
         'open_pc': pc(sum(1 for c in cases if c['status'] == 'open')),
         'court_pc': pc(sum(1 for c in cases if c['status'] in ('convicted', 'inquiry', 'indicted', 'designated'))),
         'scored': len(sc), 'severe': sum(1 for r in sc if r['neo'] >= 7.5), 'high': sum(1 for r in sc if r['neo'] >= 6),
         'jobs_bad': sum(1 for r in sc if r['jobs'] >= 5),
         'dyn': sum(1 for c in cases if 'dynasty' in c.get('tags', []))}
    fill = lambda t: re.sub(r'\{(\w+)\}', lambda m: str(v[m.group(1)]), t)
    titles = {p['id']: p['title'] for p in pats}
    return {'title': g['title'], 'sub': fill(g.get('sub', '')), 'foot': fill(g.get('foot', '')),
            'sections': [{'h': s.get('h', ''), 'p': [fill(x) for x in s.get('p', [])],
                          'pats': [[k, titles[k]] for k in s.get('pats', []) if k in titles]} for s in g['sections']]}


def main():
    iso = load('iso3.json')
    vd = load('vdem.json')['rows']
    cases = load('cases.json', [])
    bad = [c for c in cases if c['c'] not in iso]
    if bad:
        for b in bad:
            print('  unknown country:', b['c'], '|', b['n'], file=sys.stderr)
        sys.exit('fix country names above')
    infk, bkk = {x['k'] for x in INF}, {b[0] for b in CASE_BUCKETS}
    for c in cases:
        assert c['inf'] in infk and c['bk'] in bkk and c['rel'] in ROLE and c['status'] in STATUS_W, c['n']
    rows = {}
    for k in iso:
        r = vd.get(k)
        rows[k] = dict(r, pres=[], est=True) if r else {'neo': 0, 'client': 0, 'jobs': 0, 'corr': 0, 'ns': True, 'pres': [], 'est': True}
    case_out = []
    for c in sorted(cases, key=lambda z: (z['c'], z['y'], z['n'])):
        x = {k: c[k] for k in ('n', 'c', 'lat', 'lng', 'y', 'bk', 'status', 'rank', 'd', 'cite', 'inf', 'who', 'rel', 'lik', 'inside', 'tags') if k in c}
        for k in ('url', 'undone', 'city'):
            if c.get(k):
                x[k] = c[k]
        x['org'] = ''; x['on'] = ''; x['i'] = len(case_out)
        x['int'] = int(c.get('int') or 3); x['wide'] = int(c.get('wide') or 3)
        x['w'] = round(STATUS_W[c['status']] * (0.6 + 0.1 * x['int']), 3)
        case_out.append(x)
    spread(case_out)
    pats = build_patterns(load('patterns.json', []), case_out)
    seen = {i for p in pats for i in p['cids']}
    orph = [c['n'] for c in case_out if c['i'] not in seen]
    if orph:
        print('patterns: %d group(s) sit in no pattern:' % len(orph)); [print('   ', n) for n in orph]
    bts = {k: dict(v, d=para(v['d'])) for k, v in load('bts.json', {}).items()}
    for k in bts:
        assert k in iso, 'bts: unknown country ' + k
    hyp = load('hypotheses.json', {})
    per = collections.Counter(c['c'] for c in case_out)
    hyp_out = {'what': '', 'asof': hyp.get('_asof', ''), 'ways': hyp.get('_ways', {}),
               'items': [{'id': it['id'], 'kind': 'forecast', 'title': it['title'], 'claim': '', 'rule': '', 'conditions': '', 'documented': '',
                          'would_show': '', 'would_refute': '', 'pattern': None, 'story': it['story'], 'way': it.get('way', ''),
                          'countries': it.get('countries', []), 'held': sum(per.get(x, 0) for x in it.get('countries', []))} for it in hyp.get('items', [])]}
    for it in hyp_out['items']:
        for x in it['countries']:
            assert x in iso, 'hypotheses: unknown country ' + x
    data = {'rows': rows, 'alias': {}, 'cases': case_out, 'lenses': LENSES, 'bands': BANDS, 'sectors': [], 'entities': [],
            'casebuckets': CASE_BUCKETS, 'groups': [], 'routes': [], 'patterns': pats, 'bts': bts, 'orgnames': {}, 'orgtypes': {},
            'field': {}, 'coverage': {}, 'inf': INF, 'tgt': [], 'rel': REL, 'lik': LIK, 'intl': INTL, 'widel': WIDEL,
            'meta': {'dcap': 6.0, 'n_cases': len(case_out)}, 'backers': [], 'hyp': hyp_out, 'iso': iso, 'lists': [],
            'gsum': global_summary(case_out, rows, pats), 'gloss': load('glossary.json', {})}
    import about, story
    html = open(os.path.join(HERE, 'app_template.html')).read()
    plate = base64.b64encode(open(os.path.join(SHARED, 'plate.webp'), 'rb').read()).decode()
    html = html.replace('"__PLATE__"', '"data:image/webp;base64,' + plate + '"')
    html = html.replace('__BASEMAPS__', open(os.path.join(SHARED, 'basemaps.js')).read())
    html = html.replace('__STORY__', json.dumps(story.story(data), ensure_ascii=False))
    html = html.replace('__ABOUT__', json.dumps(about.about(data), ensure_ascii=False))
    html = html.replace('var DATA = __DATA__;', 'var DATA = ' + json.dumps(data, ensure_ascii=False, separators=(',', ':'), sort_keys=True) + ';')
    open(OUT, 'w').write(html)
    print('wrote', os.path.relpath(OUT), round(os.path.getsize(OUT) / 1e6, 2), 'MB;', len(case_out), 'groups in',
          len({c['c'] for c in case_out}), 'countries,', len(pats), 'patterns,', len(bts), 'country accounts')


if __name__ == '__main__':
    main()
