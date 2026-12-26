"""Round 3 data preparation: turns the downloaded sources into data/series_round3.json.
Sources: V-Dem v16 (vdemdata R package, extract of 2025 rows in data/vdem_2025.csv),
CIA World Factbook government types (factbook.json mirror, data/factbook_gov.json),
OECD Trust Survey 2023 country figures as tabulated by Ireland's Central Statistics Office,
Janda (2009) table 2, Smith (2018) chapter 1."""
import json, re, csv, math, os
H = os.path.dirname(os.path.abspath(__file__))
base = json.load(open(H + '/data/base_round2.json'))
CTY = base['cty']; ISO = {v['iso']: k for k, v in CTY.items()}
VSRC = 'https://www.v-dem.net/data/the-v-dem-dataset/'
rows = {r['country_text_id']: r for r in csv.DictReader(open(H + '/data/vdem_2025.csv'))}
for r in csv.DictReader(open(H + '/data/vdem_2025_round4.csv')): rows.setdefault(r['country_text_id'], {}).update(r)   # round 4 variables
def vdem(var, label, labs, invert, fmt=None, breaks=None, note=None):
    v = {}
    for iso, r in rows.items():
        if iso in ('PSG', 'SML', 'ZZB') or r[var] in ('', 'NA', 'nan'): continue
        x = float(r[var]); v[iso] = [int(round(x)) if labs else round(x, 2 if fmt == 'd2' else 1), 2025]
    s = {'label': label, 'unit': '', 'breaks': breaks or [0.5], 'src': VSRC,
         'srcname': 'V-Dem Institute, V-Dem Dataset version 16 (2026), ' + ('expert scores' if labs or fmt == 'd2' else 'figures') + ' for 2025: ' + var.replace('_ord', ''),
         'v': v, 'tip': {}, 'none': 'No score for 2025', 'invert': invert}
    if labs: s['labs'] = labs
    if fmt: s['fmt'] = fmt
    return s
S = {}
S['merit'] = vdem('v2stcritrecadm_ord', 'Are posts in the state administration filled on merit or on connections?',
    ['All on personal or political connections', 'Most on connections', 'About half on connections', 'Most on skills and merit', 'All on skills and merit'], True)
S['client'] = vdem('v2xnp_client', 'Clientelism index, from 0 (none) to 1 (pervasive)', None, False, 'd2', [0.25, 0.5, 0.75])
S['partic'] = vdem('v2dlencmps_ord', 'Does national spending go to particular groups and places or to public goods?',
    ['Almost all to particular groups, parties or constituencies', 'Mostly particular', 'Evenly divided', 'Mostly public goods', 'Almost all public goods'], True)
S['wealth'] = vdem('v2pepwrses_ord', 'How far is political power held by the wealthy?',
    ['The wealthy hold a virtual monopoly', 'The wealthy hold a dominant position', 'The wealthy hold a very strong position', 'The wealthy have somewhat more power', 'Power is about equal across income groups'], True)
S['women'] = vdem('v2lgfemleg', "Women's share of seats in the lower or only chamber, per cent", None, True, None, [10, 20, 30, 40])
S['women']['unit'] = '%'
S['elsys'] = vdem('v2elparlel', 'How is the lower or only chamber elected?', ['Majoritarian: seats won district by district', 'Proportional', 'Mixed', 'Other'], False)
S['elsys']['v'] = {r['country_text_id']: [int(float(r['v2elparlel'])), int(float(r['year']))] for r in csv.DictReader(open(H + '/data/vdem_elsys_latest.csv')) if r['country_text_id'] not in ('PSG', 'SML', 'ZZB')}
S['elsys']['srcname'] = 'V-Dem Institute, V-Dem Dataset version 16 (2026), coding of the most recent election to the lower or only chamber: v2elparlel'
S['elsys']['none'] = 'No election coded since 2005'
S['elsys']['cols'] = ['#c2553d', '#4f86b8', '#b79a3c', '#8a8f98']
# systems of government: CIA World Factbook wording, grouped
ALIAS = {'Korea, South': 'Korea, Rep.', 'Korea, North': 'Korea, DPR', 'Turkey (Turkiye)': 'Turkiye', 'Turkey': 'Turkiye', 'Czechia': 'Czech Republic', 'Congo, Democratic Republic of the': 'Congo, Dem. Rep.',
 'Congo, Republic of the': 'Congo, Rep.', 'DRC': 'Congo, Dem. Rep.', 'Congo (Brazzaville)': 'Congo, Rep.', 'Republic of the Congo': 'Congo, Rep.', "Cote d'Ivoire": "Cote d'Ivoire", 'Burma': 'Myanmar', 'Bahamas, The': 'Bahamas', 'The Bahamas': 'Bahamas', 'Gambia, The': 'Gambia', 'The Gambia': 'Gambia',
 'Saint Kitts and Nevis': 'St. Kitts and Nevis', 'Saint Lucia': 'St. Lucia', 'Saint Vincent and the Grenadines': 'St. Vincent and the Grenadines', 'Micronesia, Federated States of': 'Micronesia',
 'Holy See (Vatican City)': 'Vatican City', 'Holy See': 'Vatican City', 'Macau': 'Macao', 'Curacao': 'Curaçao', 'Virgin Islands': 'US Virgin Islands', 'Eswatini': 'Eswatini', 'North Korea': 'Korea, DPR', 'South Korea': 'Korea, Rep.', 'Russia': 'Russia',
 'Syria': 'Syria', 'Laos': 'Laos', 'Brunei': 'Brunei', 'Cabo Verde': 'Cabo Verde', 'Timor-Leste': 'Timor-Leste', 'United States': 'United States', 'US': 'United States', 'UK': 'United Kingdom', 'UAE': 'United Arab Emirates', 'Sao Tome and Principe': 'Sao Tome and Principe', 'Vatican City': 'Vatican City', 'Turkey (Türkiye)': 'Turkiye', 'Türkiye': 'Turkiye'}
fb = json.load(open(H + '/data/factbook_gov.json'))
DEP = {'Cook Islands', 'Niue', 'Curaçao', 'Turks and Caicos Islands', 'Aruba', 'Anguilla', 'Bermuda', 'British Virgin Islands', 'Cayman Islands', 'Gibraltar', 'Guernsey', 'Jersey', 'Isle of Man', 'Montserrat', 'Hong Kong', 'Macao', 'Puerto Rico', 'Guam', 'American Samoa', 'US Virgin Islands'}
def cls(t):
    t = re.sub(r'<[^>]+>|&nbsp;', ' ', t).lower()
    if 'communist' in t: return 4
    if 'absolute monarchy' in t or 'theocratic;' in t or t.startswith('theocratic ') and 'republic' not in t or 'ecclesiastical' in t: return 5
    if 'military' in t or 'in transition' in t or 'transitional' in t or t.strip() == 'authoritarian' or 'dictatorship' in t and 'presidential' not in t: return 6
    if 'semi-presidential' in t or 'mixed presidential' in t: return 2
    if 'presidential' in t: return 3
    if 'parliamentary republic' in t: return 1
    if 'monarch' in t or 'emirate' in t or 'commonwealth realm' in t: return 0
    if 'parliamentary' in t: return 1
    if 'theocratic republic' in t: return 5
    if 'federal republic' in t or 'federation' in t: return 1 if 'confederation' in t else 3
    return None
LABS = ['Constitutional or parliamentary monarchy', 'Parliamentary republic', 'Semi-presidential republic', 'Presidential republic', 'Communist party-led state', 'Absolute monarchy or theocracy', 'Military or transitional rule']
v = {}; tip = {}; miss = []
for code, (name, gt) in fb.items():
    nm = ALIAS.get(name, name)
    if nm not in CTY: miss.append(name); continue
    if nm in DEP: continue   # dependent territories are left unclassified
    c = cls(gt)
    g = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>|&nbsp;', ' ', gt)).strip()
    if c is None: miss.append(name + ' [' + g[:50] + ']'); continue
    iso = CTY[nm]['iso']; v[iso] = [c, 2026]; tip[iso] = 'The Factbook\'s wording: ' + (g[:160] + ('…' if len(g) > 160 else ''))
S['system'] = {'label': 'System of government', 'unit': '', 'breaks': [0.5], 'src': 'https://github.com/factbook/factbook.json',
  'srcname': 'CIA World Factbook, "Government type" field (2026 edition, open-data mirror)', 'v': v, 'tip': tip, 'none': 'Not classified', 'invert': False, 'labs': LABS,
  'cols': ['#7fa8d9', '#4f86b8', '#8f7cc2', '#c2553d', '#8c2f39', '#b79a3c', '#6b6f76']}
for nm, c, g in [("Cote d'Ivoire", 3, 'presidential republic'), ('Central African Republic', 3, 'presidential republic'), ('Dominican Republic', 3, 'presidential republic'), ('United Arab Emirates', 5, 'federation of monarchies')]:
    v[CTY[nm]['iso']] = [c, 2026]; tip[CTY[nm]['iso']] = "The Factbook's wording: " + g
print('factbook unmatched:', sorted(miss))
by = {}
for iso, (c, y) in v.items(): by.setdefault(LABS[c], []).append(ISO[iso])
for k, l in by.items(): print(k, len(l), '|', ', '.join(sorted(l)))
# OECD trust in parliament 2023
OECD = {'CHL': 18.6, 'CZE': 19.7, 'KOR': 20.6, 'COL': 23, 'GBR': 24, 'LVA': 24.6, 'CRI': 25.7, 'SVN': 27.1, 'EST': 27.2, 'SVK': 30.4, 'ITA': 30.9, 'PRT': 30.9, 'GRC': 32.1, 'FRA': 33.4, 'ESP': 33.7, 'DEU': 35, 'ISL': 36, 'NZL': 41.5, 'BEL': 41.8, 'MEX': 42.8, 'AUS': 43.2, 'NLD': 43.2, 'SWE': 46.1, 'CAN': 46.9, 'DNK': 47.3, 'IRL': 49.1, 'FIN': 53.7, 'NOR': 53.7, 'CHE': 56.2, 'LUX': 57.2}
S['trust'] = {'label': 'Share with high or moderately high trust in the national parliament, per cent', 'unit': '%', 'breaks': [25, 35, 45], 'src': 'https://www.cso.ie/en/releasesandpublications/ep/p-trsic/trustsurveyinternationalcomparisons2023/results',
  'srcname': "OECD Trust Survey 2023, country figures as tabulated by Ireland's Central Statistics Office", 'v': {k: [x, 2023] for k, x in OECD.items()}, 'tip': {}, 'none': 'Not in the survey', 'invert': True}
# Janda (2009) table 2, laws against defection as of 2007; South Africa added from its own constitution (section 47)
JANDA = ['India', 'Israel', 'Portugal', 'Trinidad and Tobago', 'Belize', 'Bulgaria', 'Ghana', 'Guyana', 'Hungary', 'Lesotho', 'Mexico', 'Namibia', 'Romania', 'Samoa', 'Senegal', 'Suriname', 'Ukraine',
 'Armenia', 'Bangladesh', 'Fiji', 'Gabon', 'Kenya', 'North Macedonia', 'Malawi', 'Mozambique', 'Nepal', 'Niger', 'Nigeria', 'Papua New Guinea', 'Seychelles', 'Sierra Leone', 'Singapore', 'Sri Lanka', 'Tanzania', 'Uganda', 'Zambia',
 'Congo, Dem. Rep.', 'Pakistan', 'Thailand', 'Zimbabwe']
v = {CTY[n]['iso']: [0, 2007] for n in JANDA}; v['ZAF'] = [1, 2009]
S['defect'] = {'label': 'Is there a law that takes the seat of a member who leaves or defies the party?', 'unit': '', 'breaks': [0.5], 'src': 'https://www.partylaw.leidenuniv.nl/uploads/wp0209.pdf',
  'srcname': 'Kenneth Janda, Laws Against Party Switching, Defecting, or Floor-Crossing in National Parliaments (2009), table 2', 'v': v, 'tip': {'ZAF': 'Added from the constitution of South Africa, section 47: a member who leaves the nominating party loses the seat'},
  'none': 'No such law found in 2007, or not surveyed', 'invert': False, 'labs': ['A law against defection, as counted by Janda for 2007', 'Seat lost on leaving the party (South Africa, from its constitution)'], 'cols': ['#c2553d', '#b79a3c']}
# Smith (2018), chapter 1: share of members from political families, in the bands the text gives
DYN = {'THA': 3, 'PHL': 3, 'JPN': 3, 'IRL': 3, 'ISL': 3, 'TWN': 3, 'GRC': 2, 'BEL': 2, 'IND': 2, 'USA': 1, 'GBR': 1, 'CHE': 1, 'ITA': 0, 'CAN': 0, 'DEU': 0}
S['dynasty'] = {'label': 'Share of members of the legislature who followed a relative into office', 'unit': '', 'breaks': [0.5], 'src': 'https://www.sup.org/books/politics/dynasties-and-democracy/excerpt/chapter-1',
  'srcname': 'Daniel M. Smith, Dynasties and Democracy (Stanford University Press, 2018), chapter 1', 'v': {k: [x, 2016] for k, x in DYN.items()},
  'tip': {'PHL': 'A 2025 count by the Philippine Center for Investigative Journalism found 212 of 254 district seats held by political families', 'JPN': '26 per cent of the House of Representatives in 2014', 'ISL': '22 per cent of members elected in 2013', 'DEU': 'Under 2 per cent of the Bundestag', 'USA': '6 to 8 per cent of the House of Representatives'},
  'none': 'Not measured in this source', 'invert': False, 'labs': ['Under 5 per cent', '5 to 10 per cent', '10 to 15 per cent', 'The highest measured: about a fifth or more']}
# ---------- round 4 ----------
YN = ['No', 'Yes']
S['treaty'] = vdem('v2lgtreaty', "By law, must the legislature approve a treaty before it is ratified?", YN, True)
S['warlaw'] = vdem('v2lgwarlaw', "By law, must the lower or only chamber approve a declaration of war?", YN, True)
S['dissolve'] = vdem('v2exdfdshs_ord', 'Could the head of state dissolve the legislature?', ['No', 'Only after set events, such as failed votes', 'At will, with restrictions', 'At will, without restrictions'], False)
S['comm'] = vdem('v2lgcomslo_ord', 'Does the lower or only chamber have working committees?', ['No committees', 'Special committees only', 'Permanent committees with little influence on policy', 'Permanent committees with strong influence on policy'], True)
S['court'] = vdem('v2juhcind_ord', 'How often does the highest court simply rule as the government wishes in cases that matter to it?', ['Always', 'Usually', 'About half the time', 'Seldom', 'Never'], True)
S['audit'] = vdem('v2lgotovst_ord', 'How likely is an auditor, prosecutor or ombudsman to investigate wrongdoing by the executive and report against it?', ['Extremely unlikely', 'Unlikely', 'Very uncertain', 'Likely', 'Certain or nearly certain'], True)
S['donate'] = vdem('v2eldonate_ord', 'Must donations to national election campaigns be disclosed, and is the rule enforced?', ['No disclosure rules', 'Rules exist but are mostly not enforced', 'Rules exist; enforcement unclear', 'Mostly observed and enforced', 'Comprehensive and enforced'], True)
S['media'] = vdem('v2mecrit_ord', 'How many major print and broadcast outlets routinely criticise the government?', ['None', 'Only a few marginal outlets', 'Some major outlets, while others never do', 'All major outlets, at least occasionally'], True)
S['direct'] = vdem('v2xdd_dd', 'Direct popular vote index, from 0 (never used) to 1', None, False, 'd2', [0.05, 0.15, 0.3])
v = {}
for iso, r in rows.items():
    if iso in ('PSG', 'SML', 'ZZB') or r.get('v2lgbicam', '') in ('', 'NA', 'nan'): continue
    b = int(float(r['v2lgbicam']))
    if b < 2: v[iso] = [b, 2025]; continue
    de, ie = float(r['v2lgelecup'] or 0), float(r['v2lginelup'] or 0)
    v[iso] = [2 if de >= 50 else 3 if ie >= 50 else 4, 2025]
S['upper'] = {'label': 'How many chambers, and how the second is filled', 'unit': '', 'breaks': [0.5], 'src': VSRC, 'srcname': 'V-Dem Institute, V-Dem Dataset version 16 (2026), figures for 2025: v2lgbicam, v2lgelecup and v2lginelup',
  'v': v, 'tip': {}, 'none': 'No figure for 2025', 'invert': False, 'labs': ['No legislature', 'One chamber', 'Two chambers: the second mostly directly elected', 'Two chambers: the second mostly chosen by other bodies', 'Two chambers: the second mostly appointed, hereditary or mixed'],
  'cols': ['#6b6f76', '#7fa8d9', '#4f86b8', '#b79a3c', '#c2553d']}
v = {}
for iso, r in rows.items():
    if iso in ('PSG', 'SML', 'ZZB') or r.get('v2elreggov', '') in ('', 'NA', 'nan'): continue
    if float(r['v2elreggov']) < 0.5: v[iso] = [0, 2025]; continue
    e = r.get('v2elsrgel', '')
    if e in ('', 'NA', 'nan'): continue
    v[iso] = [{0: 1, 2: 2, 5: 3}.get(int(float(e)), 2), 2025]
S['regional'] = {'label': 'Is there a regional level of government, and is it elected?', 'unit': '', 'breaks': [0.5], 'src': VSRC, 'srcname': 'V-Dem Institute, V-Dem Dataset version 16 (2026), figures for 2025: v2elreggov and v2elsrgel',
  'v': v, 'tip': {}, 'none': 'No figure for 2025', 'invert': False, 'labs': ['No regional government', 'Regional offices not elected', 'Regional assembly elected, executive not', 'Regional assembly and executive both elected'],
  'cols': ['#6b6f76', '#c2553d', '#b79a3c', '#4f86b8']}
C4 = {}   # counts used in the round 4 text
for var in ('v2exdfvths_ord', 'v2lgdomchm_ord', 'v2lglegpup_ord', 'v2jureview_ord', 'v2juhccomp_ord', 'v2jupoatck_ord', 'v2jupack_ord', 'v2lgfunds_ord', 'v2lgqstexp_ord', 'v2ellocelc', 'v2elpubfin_ord'):
    c = {}
    for iso, r in rows.items():
        if iso in ('PSG', 'SML', 'ZZB') or r.get(var, '') in ('', 'NA', 'nan'): continue
        k = str(int(float(r[var]))); c[k] = c.get(k, 0) + 1
    C4[var] = c
top = sorted(((float(r['v2xdd_dd']), r['country_name']) for iso, r in rows.items() if r.get('v2xdd_dd') not in ('', 'NA', 'nan', None) and iso not in ('PSG', 'SML', 'ZZB')), reverse=True)
C4['direct_top'] = [n for x, n in top[:6]]; C4['direct_zero'] = sum(1 for x, n in top if x < 0.005); C4['direct_n'] = len(top)
json.dump(C4, open(H + '/data/counts_round4.json', 'w'), indent=0)
print(C4['direct_top'], C4['direct_zero'])
json.dump(S, open(H + '/data/series_round3.json', 'w'), ensure_ascii=False, indent=0)
for k, s in S.items(): print(k, len(s['v']))
