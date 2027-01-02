# -*- coding: utf-8 -*-
"""Third stage (January 2027): adds the organisations found by checking the map against independent lists (new5.json), the launch record
(launchers.json) and the extra addresses (pos5.json, old5.json). Reads data_stage2.json, writes src/data.json and cover5.json."""
import json, re, collections, math, sys
sys.path.insert(0, '.'); from res2 import ISO
C = collections.Counter
L = lambda f: json.load(open(f))
D = L('data_stage2.json'); R = D['R']; X = L('round5/new5.json'); POS = L('round5/pos5.json'); OLD = L('round5/old5.json')
n1 = len(R)
RO = {'p': 5, 'g': 6, 't': 7, 'r': 8, 'i': 9, 'v': 10, 'f': 11, 'l': 12, 'u': 13, 'o': 4, 'L': 14}; PRI = [9, 10, 14, 7, 6, 8, 11, 5, 12, 4, 13]
RS = {5: 11, 12: 11, 6: 12, 7: 13, 8: 14, 9: 15, 10: 16, 13: 17, 4: 10, 11: 9, 14: 18}
D['SECT'] = D['SECT'][:18] + ['Launching satellites']
I3 = {r['cn']: r['i3'] for r in R if r.get('i3') and r.get('cn')}
C2 = {}
for cn, i3 in I3.items():
    if ISO.get(cn): C2.setdefault(ISO[cn], (cn, i3))
I2 = {v: k for k, v in ISO.items() if len(v) == 2}
EXT = {'PF': ('French Polynesia', 'PYF'), 'NC': ('New Caledonia', 'NCL'), 'RE': ('Réunion', 'REU'), 'GP': ('Guadeloupe', 'GLP'), 'FK': ('Falkland Islands', 'FLK'), 'PR': ('Puerto Rico', 'PRI'), 'MV': ('Maldives', 'MDV'), 'TG': ('Togo', 'TGO'), 'BA': ('Bosnia and Herzegovina', 'BIH'), 'TZ': ('Tanzania', 'TZA'), 'NA': ('Namibia', 'NAM'), 'AL': ('Albania', 'ALB'), 'MT': ('Malta', 'MLT'), 'CY': ('Cyprus', 'CYP'), 'AD': ('Andorra', 'AND')}
I3R = {v: k for k, v in I3.items()}
for a, b, n in [l.split(':') for l in 'JO:JOR:Jordan LK:LKA:Sri_Lanka MN:MNG:Mongolia LA:LAO:Laos BD:BGD:Bangladesh MM:MMR:Myanmar NP:NPL:Nepal GH:GHA:Ghana RS:SRB:Serbia VE:VEN:Venezuela KW:KWT:Kuwait'.split()]: EXT[a] = (I3R.get(b, n.replace('_', ' ')), b)
ALP = {'USA': 'US', 'SGP': 'SG', 'KWT': 'KW', 'CAN': 'CA', 'PRI': 'PR'}
def country(c):
    c = ALP.get(c, c)
    if not c: return '', ''
    if c in C2: return C2[c]
    if c in EXT: return EXT[c]
    print('no country for', c); return I2.get(c, ''), ''
def band(v, cuts): return 1 + sum(v >= c for c in cuts)
WHAT = {'L': 'Launches satellites.', 'g': 'Runs or supplies ground stations.', 't': 'Makes dishes, terminals or receivers for satellite signals, or the electronics in them.', 'r': 'Sells satellite capacity, connections, television or images.', 'p': 'Makes parts, equipment or software for satellites.', 'i': 'Insures satellites or arranges the cover.', 'v': 'Invests in satellites or advises investors.', 'f': 'Plans a fleet that is not yet in orbit.', 'l': 'Books launches.', 'u': ''}
# two addresses that were only a registered agent's office: the head office instead, or the town
for r in R:
    if r['n'] == 'AWS Ground Station': r.update(x=-122.33707, y=47.6222, pc='s', ps='hand', pu='https://aws.amazon.com/', ad='410 Terry Ave N, Seattle, WA, 98109', a=['Amazon Web Services', 'AWS'])
    if r['n'] == 'Deep Checks': r['pc'] = 't'; r.pop('ad', None); r.pop('pu', None)
    if r['n'] == 'Cowboy Space Corp.': r['a'] = r.get('a', []) + ['Aetherflux']
for k, u in X['upd'].items():
    r = R[int(k)]
    for c in u['roles']:
        x = RO[c]
        if x not in r['rl']: r['rl'].append(x)
        if x != 11 and RS[x] not in r['sec'] and (r['role'] not in (0, 1, 2) or x == 14): r['sec'] = (r['sec'] + [RS[x]])[:5]
    r['s'] += [s for s in u['s'] if s not in r['s']]
    if u.get('lv'):
        a = u['lv']; names = []
        for v in a: names += [x for x in v[4] if x not in names]
        r['lv'] = [sum(v[0] for v in a), sum(v[1] for v in a), min(v[2] for v in a), max(v[3] for v in a), names[:5]]
CLS = {'National Observatory of Athens': 3, 'NLR (Netherlands Aerospace Centre)': 3, 'CIMA Foundation': 3, 'VITO Remote Sensing': 3, 'RESTEC': 3, 'Local Authorities Satellite Communications Organization': 3, 'Institute for Information Industry': 3, 'DCTA (Department of Aerospace Science and Technology)': 2, 'Prasar Bharati (DD Free Dish)': 1}
ST = C()
for e in X['new']:
    e['s'] = 'U' if e['s'] == 'S' else e['s']
    rl = sorted({RO[c] for c in e['roles']}, key=PRI.index); role = rl[0]; cn, i3 = country(e['cc'])
    d = ('. '.join(x for x in [e['what'] and e['what'][0].upper() + e['what'][1:]] if x) + '.') if e['what'] else ''
    if not d: d = WHAT[next((c for c in e['roles'] if c != 'u'), 'u')]
    if e['s'] == 'G': d = 'A launch organisation in the satellite catalogue.'
    if e['s'] == 'C': d = 'Registered as a satellite telecommunications business. What it sells has not been checked.'
    if e['s'] == 'U': d = 'Paid by the U.S. government under the satellite telecommunications code. What it sold has not been checked.'
    rec = dict(n=e['n'], cn=cn, role=role, rl=rl, s=[e['s']], sec=list(dict.fromkeys(RS[x] for x in rl)), cl=CLS.get(e['n'], {'D': 2, 'C': 1}.get(e.get('cls'), 0)), t=0, k=len(R), i3=i3, d=d)
    if e['u']: rec['u'] = e['u'] if '//' in e['u'] else 'https://' + e['u']
    if e['al']: rec['a'] = e['al']
    if e['ev']: rec['ev'] = e['ev']; rec['en'] = e['evn']
    if e['ev'].startswith('https://www.wikidata.org/wiki/'): rec['q'] = e['ev'].split('/')[-1]
    if e.get('ct'): rec['ct'] = e['ct']
    if e.get('lv'): v = e['lv']; rec['lv'] = [v[0], v[1], v[2], v[3], v[4][:5]]
    p = POS.get(e['n'])
    if p:
        rec.update(x=p['x'], y=p['y'], pc=p['pc'], ps=p['ps'])
        if p['pu']: rec['pu'] = p['pu']
        if p['ad']: rec['ad'] = p['ad']
    ct = rec.get('ct') or 0; rec['i'] = [1 + 1 + band(ct, [1e-6, 10, 100, 1000]), 1, 1, band(ct, [1e-6, 10, 100, 1000]), 0, 0, ct, 0]
    R.append(rec); ST[e['s'], rec.get('pc', '-')] += 1
for k, v in OLD.items():
    r = R[int(k)]; assert r['n'] == v['n'], (k, r['n'], v['n'])
    r.update(x=v['x'], y=v['y'], pc=v['pc'], ps='ovm', ad=v['ad']); r.pop('pu', None)
    if v.get('pu'): r['pu'] = v['pu']
sp = collections.defaultdict(list)
for r in R:
    r.pop('sp', None)
    if r.get('x') is not None: sp[(round(r['x'], 3), round(r['y'], 3))].append(r)
for l in sp.values():
    l.sort(key=lambda r: -r['t'])
    for r in l: r['x'], r['y'] = l[0]['x'], l[0]['y']
    if len(l) > 1:
        for r in l: r['sp'] = l[0]['k']
for r in R:
    if r.get('i3') and r.get('cn'): D['I3'].setdefault(r['i3'], r['cn'])
D['LN'] = L('round5/launchtot.json')
D['COV'] = L('round5/cover5.json') if len(sys.argv) < 2 else {}
json.dump(D, open('../data.json', 'w'), ensure_ascii=False, separators=(',', ':'))
print('now', len(R), 'from', n1, '| placed', C(r.get('pc', '-') for r in R)); print('roles', C(x for r in R for x in r['rl'])); print('sources', C(s for r in R for s in r['s'])); print('countries', len({r['i3'] for r in R if r.get('i3')})); print(ST)
