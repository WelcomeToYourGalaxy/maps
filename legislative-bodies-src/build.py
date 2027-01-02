#!/usr/bin/env python3
"""Build ../legislative_bodies.html from app_template.html and data/world.json.
    python3 make_plate.py     (once, or when the Infiltration Map's plate changes)
    python3 -I assemble.py RAW_DIR OFFICIALS_DIR
    python3 build.py
The page shell's stylesheet is read from ../government-gangs-src/app_template.html and the basemaps from
../secret-society-src/basemaps.js, so there is one copy of each."""
import json, os, re, base64, collections, datetime
HERE = os.path.dirname(os.path.abspath(__file__))
W = json.load(open(os.path.join(HERE, 'data', 'world.json')))
_t = datetime.datetime.now(datetime.timezone.utc)
BUILT = '%d %s %d' % (_t.day, _t.strftime('%B'), _t.year)
num = lambda n: format(int(n), ',')

TIERS = [
 {'k': 'above', 'label': 'Above the country', 'd': 'Assemblies whose members come from many countries. A few can make binding law. Most can only advise.'},
 {'k': 'nat', 'label': 'The national legislature', 'd': 'The houses that pass a country\'s laws, the committees where bills are read closely, and the party groups that tell members how to vote.'},
 {'k': 'check', 'label': 'Who checks it', 'd': 'Bodies outside the chamber that audit the money, hear complaints, run the elections, rule on the laws and supply the research.'},
 {'k': 'below', 'label': 'Below the national level', 'd': 'The same design repeated for a state, a province, a city or a district.'},
]
# key, label, one-word-ish singular, tier, shape, colour slot, size, draw order, description, labels for 'part of' and 'head', on by default
KINDS = [
 ('intl', 'Assemblies above the country', 'Assembly above the country', 'above', 'ring', 5, 1.35, 1, 'A parliament or parliamentary assembly that sits above its member states, as Wikidata classes it. The European Parliament can amend and block law. Most of the others pass resolutions that bind no one.', '', 'Presides', 1),
 ('chamber', 'Houses of national legislatures', 'House of a national legislature', 'nat', 'dot', 1, 1.5, 0, 'One house of a national legislature, as listed by the Inter-Parliamentary Union. A country has one house or two.', 'Type', 'Presides', 1),
 ('natwd', 'Legislatures of territories and unlisted states', 'Legislature of a territory or unlisted state', 'nat', 'dot', 6, 1.2, 2, 'The legislature of a territory, a dependency or a state that the Inter-Parliamentary Union does not list, as recorded in Wikidata.', 'Kind', 'Presides', 1),
 ('committee', 'Committees', 'Committee', 'nat', 'dia', 0, 0.82, 5, 'A small group of members where a bill is read closely, changed, or left to die, or where ministers and officials are questioned.', 'Belongs to', 'Chair', 1),
 ('group', 'Party groups and caucuses', 'Party group or caucus', 'nat', 'sq', 2, 0.78, 6, 'Members of one party, or of several, who sit and vote as a bloc. Whips tell them how to vote and report who does not.', 'Belongs to', 'Leader', 1),
 ('service', 'Offices and services of the legislature', 'Office or service of a legislature', 'nat', 'sq', 4, 0.78, 6, 'A staff body that belongs to the legislature itself: the secretariat, the library, the research service, the bureau that sets the agenda, the broadcaster, the police.', 'Belongs to', 'Head', 1),
 ('audit', 'Audit offices', 'Audit office', 'check', 'tri', 4, 1.0, 3, 'Checks how public money was spent and reports to the legislature. Many countries call it a court of audit or an auditor general.', 'Serves', 'Head', 1),
 ('ombudsman', 'Ombudsmen and rights commissions', 'Ombudsman or rights commission', 'check', 'tri', 6, 1.0, 3, 'Takes complaints from the public about how officials treated them. Usually appointed by the legislature and reporting to it.', 'Serves', 'Head', 1),
 ('election', 'Election bodies', 'Election body', 'check', 'tri', 8, 1.0, 3, 'Runs the elections that fill the seats, or supervises those who do.', 'Serves', 'Head', 1),
 ('anticorruption', 'Anti-corruption agencies', 'Anti-corruption agency', 'check', 'tri', 0, 1.0, 3, 'Investigates bribery and abuse of office by officials, members of the legislature included where the law allows it.', 'Serves', 'Head', 1),
 ('court', 'Constitutional and supreme courts', 'Constitutional or supreme court', 'check', 'tri', 2, 1.0, 3, 'The court that can strike down a law, or the highest court of appeal.', 'Serves', 'Head', 1),
 ('research', 'Libraries, research and budget offices', 'Library, research or budget office', 'check', 'tri', 3, 0.95, 4, 'Staff bodies that give members their own facts and costings, so they do not depend on the government\'s.', 'Serves', 'Head', 1),
 ('ethics', 'Ethics and lobbying offices', 'Ethics or lobbying office', 'check', 'tri', 1, 0.95, 4, 'Offices and committees that police members\' conduct or register lobbyists. Few are on record.', 'Serves', 'Head', 1),
 ('state', 'State, provincial and regional legislatures', 'State, provincial or regional legislature', 'below', 'dot', 3, 1.0, 2, 'The legislature of a state, province, region or canton, built like the national one.', 'Serves', 'Presides', 1),
 ('council', 'Local councils', 'Local council', 'below', 'dot', 7, 0.5, 9, 'The elected bodies of cities, towns, districts and counties. In some countries every one is here; in others only a few are on record.', 'Serves', '', 1),
]
kinds = [{'k': k[0], 'label': k[1], 'one': k[2], 'tier': k[3], 'shape': k[4], 'ci': k[5], 'size': k[6], 'ord': k[7], 'd': k[8], 'subl': k[9], 'headl': k[10], 'on': k[11]} for k in KINDS]
KI = {k['k']: i for i, k in enumerate(kinds)}

E = []
for e in W['E']:
    ll = e.get('ll') or [None, None]
    E.append([KI[e['k']], e['n'], e['iso'], ll[0], ll[1], e.get('sub', ''), e.get('head', ''), e.get('seats') or '', e.get('web', ''), e.get('q', ''), e.get('pl', ''), e.get('local', ''), e.get('inc', ''), e.get('how', ''), e.get('themes') or 0, e.get('so', ''), e.get('su', ''), e.get('kw', ''), e.get('email', ''), e.get('hs', ''), e.get('hu', '')])
C = W['C']

# ---------- shading ----------
def lens_vals(fn):
    out = {}
    for iso, c in C.items():
        v = fn(c)
        if v is not None: out[iso] = v
    return out
def sitting(c):     # Parline keeps a dissolved house beside the one that replaced it: count the dissolved one only if nothing else sits
    return [ch for ch in c['ch'] if not ch.get('suspended')] or c['ch']
def seats(c): return sum((ch.get('seats') or 0) for ch in sitting(c)) or None
def houses(c):
    if not c['ch']: return None
    if (c.get('par') or {}).get('suspended') or all(ch.get('suspended') for ch in c['ch']): return 2
    return 0 if len(sitting(c)) == 1 else 1
def per_seat(c): s = seats(c); return round(c['pop'] / s) if s and c.get('pop') else None
def staff(c):
    s = seats(c); st = (c.get('par') or {}).get('staff') or sum((ch.get('staff') or 0) for ch in sitting(c))
    return round(st / s, 1) if s and st else None
def committees(c):
    v = [ch.get('committees') for ch in c['ch'] if ch.get('committees')]
    return v[0] if v else None
def shut(c): return bool(c['ch']) and ((c.get('par') or {}).get('suspended') or all(ch.get('suspended') for ch in c['ch']))
def named(c): s = None if shut(c) else seats(c); return min(100, round(100 * c['sum']['mem'] / s)) if s else None
LENSES = [
 {'k': 'houses', 'label': 'One house or two', 'short': 'Houses', 'cats': ['One house', 'Two houses', 'Suspended'], 'vals': lens_vals(houses),
  'desc': 'Whether the national legislature has one house or two, from IPU Parline. A second house is another place where a bill can be stopped. "Suspended" means Parline records the parliament as not sitting, usually after a coup.'},
 {'k': 'perseat', 'label': 'People for each seat', 'short': 'People per seat', 'breaks': [25000, 50000, 100000, 250000], 'labs': ['<25k', '25k', '50k', '100k', '250k+'], 'vals': lens_vals(per_seat),
  'desc': 'The country\'s population divided by the seats in its national legislature, both houses together. The higher the figure, the more people share one member. Seats from IPU Parline, population from Wikidata.'},
 {'k': 'seats', 'label': 'Seats in the national legislature', 'short': 'Seats', 'breaks': [100, 200, 400, 700], 'labs': ['<100', '100', '200', '400', '700+'], 'vals': lens_vals(seats),
  'desc': 'The number of seats the law provides for, both houses together, from IPU Parline.'},
 {'k': 'staff', 'label': 'Permanent staff for each seat', 'short': 'Staff per seat', 'breaks': [1, 2, 4, 8], 'labs': ['<1', '1', '2', '4', '8+'], 'vals': lens_vals(staff),
  'desc': 'The permanent staff of the parliament divided by its seats, from IPU Parline. Staff are what let members check a government\'s figures themselves. Unshaded countries gave Parline no staff number.'},
 {'k': 'committees', 'label': 'Standing committees in the main house', 'short': 'Standing committees', 'breaks': [8, 12, 18, 26], 'labs': ['<8', '8', '12', '18', '26+'], 'vals': lens_vals(committees),
  'desc': 'The number of permanent committees in the lower or only house, as the house reported it to IPU Parline. This is a count. The committees this map can name are far fewer.'},
 {'k': 'named', 'label': 'Share of seats with a named member here', 'short': 'Seats with a name, %', 'breaks': [25, 50, 75, 95], 'labs': ['<25%', '25%', '50%', '75%', '95%+'], 'vals': lens_vals(named),
  'desc': 'Sitting members named on this map as a share of the seats. It shows where the list of members is thin. It measures the sources, not the country.'},
]

# ---------- figures for the text ----------
_srcs = {}
for e in W['E']:
    if e.get('so') and e['k'] == 'committee':
        own = e['so'].startswith('The '); lab = C[e['iso']]['n'] + ': ' + e['so'][0].lower() + e['so'][1:] if own else e['so']
        _srcs.setdefault((lab, e['su'] if own else ''), [e['su'], e.get('read', ''), 0])[2] += 1
OFFLINKS = '; '.join('<a href="%s" target="_blank" rel="noopener">%s</a> (%s committees%s)' % (v[0], k[0], num(v[2]), ', ' + v[1] if v[1] else '') for k, v in sorted(_srcs.items()))
FIRST = W.get('first') or {}
FNOTE = '<li><b>State and provincial assemblies named from the law.</b> In %s countries the law gives every province, region or county its own assembly, but Wikidata has an item for few of them. There this map reads the list of provinces every week and shows one assembly for each: %s in all, %s of them known only this way. Those are drawn at the capital of the province, link to the law that creates them, and carry an English name that describes the body and may not be its official one. The law says the body should exist; it does not show that it is sitting today. Provincial councils that were dissolved and not elected again, as in Sri Lanka, are left out.</li>' % (num(len(FIRST)), num(sum(t.get('units', 0) for t in FIRST.values())), num(sum(t.get('added', 0) for t in FIRST.values()))) if FIRST else ''
OFFNAMES = ', '.join(sorted(C[i]['n'] for i in W['official'] if i in C))
kc = collections.Counter(e[0] for e in E)
n = lambda k: kc.get(KI[k], 0)
nch = n('chamber'); cwith = [c for c in C.values() if c['ch']]
uni = sum(1 for c in cwith if houses(c) == 0); bi = sum(1 for c in cwith if houses(c) == 1)
open_seats = sum(seats(c) or 0 for c in cwith if not shut(c)); named_seats = sum(min(c['sum']['mem'], seats(c) or 0) for c in cwith if not shut(c))
tot_seats = sum(seats(c) or 0 for c in cwith)
rep_comm = sum((ch.get('committees') or 0) for c in cwith for ch in c['ch'])
rep_staff = sum(((c.get('par') or {}).get('staff') or sum((ch.get('staff') or 0) for ch in sitting(c))) for c in cwith)
BXC = collections.Counter(W.get('boxes') or {}); chairs = sum(1 for e in W['E'] if e['k'] == 'committee' and e.get('head'))
officers = sum(c['sum']['off'] for c in C.values()) + BXC['officers_new'] + chairs
pgroups = BXC['groups_nat'] + BXC['groups_sub']
cur_countries = sum(1 for c in C.values() if c['sum']['mem'])
susp = sum(1 for c in cwith if houses(c) == 2)
local_top = list(W['local_by'].items())[:4]
lo = W['left_out']
watch_n = sum(n(k) for k in ('audit', 'ombudsman', 'election', 'anticorruption', 'court', 'research', 'ethics'))

SUMMARY = (
 '<div class="bts"><p>A legislature is more than the people who vote in it. Read from the top down, the same parts turn up almost everywhere, and this map draws each one that a public source names.</p>'
 '<p><b>The houses.</b> The Inter-Parliamentary Union lists %s houses in %s countries: %s countries have one house sitting and %s have two. The law provides %s seats between them. In %s more countries the parliament is recorded as suspended.</p>'
 '<p><b>The people who run a house.</b> Each house has a presiding officer, who decides who speaks and what is voted on, and a clerk or secretary general, who runs the staff. Under them come deputy speakers, floor leaders, whips and committee chairs. %s of these officers are named here. The houses report %s permanent staff between them.</p>'
 '<p><b>Committees and party groups.</b> The houses report %s standing committees. This map can name %s committees, and the card of each house lists its party groups with their seats: %s groups in %s legislatures. Another %s groups and caucuses have a record of their own and a point on the map.</p>'
 '<p><b>The members.</b> %s sitting members are named, in %s countries and territories. They are listed inside each country, not drawn as points, because no source gives a location for most of them.</p>'
 '<p><b>The bodies that check it.</b> %s audit offices, ombudsmen, rights commissions, election bodies, anti-corruption agencies, courts and research offices are on the map.</p>'
 '<p><b>Above and below.</b> %s assemblies sit above countries. Below the national level the map holds %s state, provincial and regional legislatures and %s local councils. The most are in %s (%s) and %s (%s). In %s countries they are drawn from the law and the full list of municipalities, districts or counties; elsewhere the map has only the councils Wikidata records.</p></div>'
) % (num(nch), num(len(cwith)), num(uni), num(bi), num(tot_seats), num(susp), num(officers), num(rep_staff), num(rep_comm), num(n('committee')), num(pgroups), num(BXC['with_groups']), num(n('group')), num(W['members']), num(cur_countries),
     num(watch_n), num(n('intl')), num(n('state')), num(W['local']), C[local_top[0][0]]['n'], num(local_top[0][1]), C[local_top[1][0]]['n'], num(local_top[1][1]), num(W.get('local_iso', 0)))

STORY = (
 '<h2>Every Seat, Every Office</h2>'
 '<p class="big">A map of who and what makes up the world\'s legislatures: the houses, the officers who run them, the committees, the party groups, the members, the bodies that check them, and the assemblies above and below the national level.</p>'
 '<p>The story map <a href="legislature.html">The Vote Comes Last</a> explains how these parts work on one another. This map is the directory that goes with it. It answers a plainer question: for a given country, which bodies exist, who sits in them, and who heads them.</p>'
 '<h3>How to read it</h3>'
 '<p>Each point is a body. A round point is a legislature, a diamond is a committee, a square is a party group, a triangle is a body that checks the legislature from outside, and a ring is an assembly that sits above countries. Bodies that share a building are fanned out round it. Zoom in on a capital to separate them.</p>'
 '<p>People are not drawn as points. Click a country and its card lists the head of state and government, each house with its presiding officer and clerk, the other officers, the committees and party groups, every sitting member with a party, the checking bodies, and the legislatures below the national level. The search box finds any body or person by name.</p>'
 '<p>There are %s local councils, drawn as the smallest points. Untick them in the key to see the other bodies more clearly.</p>'
 '<h3>What it holds</h3>'
 '<p>%s bodies and %s named people in %s countries and territories, read on %s. The World summary button at the top gives the count for each kind.</p>'
 '<h3>What it does not hold</h3>'
 '<p>The map shows what open sources record, and they record some countries far better than others. A country with few points has a thin record, not a small legislature. Method and sources says where each kind of record comes from and where it runs out. Donors, lobbyists and interest groups are outside the legislature and are not on this map.</p>'
) % (num(W['local']), num(len(E) + W['local']), num(W['people']), num(len(C)), BUILT)

ABOUT = (
 '<h2>Method and sources</h2>'
 '<p>Every record on this map was taken from a public source by a script, and each one links back to the record it came from. Nothing was added to fill a gap. About 140 offices no list names, and @@HND@@ leaders whom no page we can re-read names correctly, were added by hand from a page or news report each card links to. The scripts are in the <code>legislative-bodies-src</code> folder of the repository.</p>'
 '<h3>Where each kind of record comes from</h3>'
 '<table class="cov"><tr><th>What</th><th>Source</th><th>On the map</th></tr>'
 '<tr><td>Houses of national legislatures, with seats, presiding officer, clerk or secretary general, staff, committee and party-group counts, website and address</td><td>IPU Parline</td><td>%s</td></tr>'
 '<tr><td>Committees and caucuses on human rights, gender equality, youth, defence, finance and foreign affairs, with chair</td><td>IPU Parline</td><td rowspan="4">%s</td></tr>'
 '<tr><td>Committees of %s</td><td>Each parliament\'s own open data or website, or its current list on Wikipedia, read again every week. It replaces Wikidata\'s list for the houses it covers</td></tr>'
 '<tr><td>Who chairs each of those committees</td><td>The committee\'s own page, the parliament\'s open data, or a Wikipedia table of the present term. @@CHN@@ committees have a chair named; for the rest the source names nobody</td></tr>'
 '<tr><td>Other committees</td><td>Wikidata, directly and through the government charts of How To Make A Law</td></tr>'
 '<tr><td>Party groups and caucuses with a point</td><td>Wikidata</td><td>%s</td></tr>'
 '<tr><td>Party groups with their seats, in the card of each house</td><td>The fact boxes of legislatures on the English Wikipedia, read every week</td><td>@@BXG@@</td></tr>'
 '<tr><td>Sitting members and their parties</td><td>OpenSanctions, Wikidata, Wikipedia member lists, parliaments\' own websites and, where no page can be read again, a list published once by the press, a gazette or an election commission, shown with its date (the files in legislative-bodies-src/officials)</td><td>%s</td></tr>'
 '<tr><td>Deputy speakers, floor leaders, whips, committee officers and clerks</td><td>OpenSanctions and the CIA list of chiefs of state, filtered by the title of the post; presiding officers and clerks from IPU Parline; speakers, floor leaders and whips of national, state and provincial houses from the fact boxes on Wikipedia, and for national houses from parliaments\' open data and web pages</td><td>%s</td></tr>'
 '<tr><td>Offices and services of a legislature (secretariats, libraries, bureaus)</td><td>Wikidata, through the government charts of How To Make A Law</td><td>%s</td></tr>'
 '<tr><td>Posts inside a legislature, with the holder where one is on record</td><td>Wikidata for the post, OpenSanctions for the holder</td><td>%s</td></tr>'
 '<tr><td>The council and head the law gives every local unit</td><td>Each country\'s constitution or local government act, as read for How To Make A Law</td><td>%s countries</td></tr>'
 '<tr><td>Heads of state and government</td><td>Wikidata, read again each time a country is opened</td><td></td></tr>'
 '<tr><td>Audit offices, ombudsmen, rights commissions, election bodies, anti-corruption agencies, courts, libraries, research, budget and ethics offices</td><td>Wikidata; the directory of the <a href="https://www.theioi.org/ioi-members" target="_blank" rel="noopener">International Ombudsman Institute</a>, with who holds each office; the members of the <a href="https://ganhri.org/membership/" target="_blank" rel="noopener">Global Alliance of National Human Rights Institutions</a>; the <a href="https://www.idea.int/data-tools/data/electoral-management-design" target="_blank" rel="noopener">Electoral Management Design Database</a> of International IDEA; Wikipedia\'s lists of supreme audit institutions, national supreme courts, constitutional courts and anti-corruption agencies; the front pages of the national parliaments, the <a href="https://www.bcn.cl/wdlrsp/home" target="_blank" rel="noopener">World Directory of Library and Research Services for Parliaments</a> and the <a href="https://euifis.eu/pages/members" target="_blank" rel="noopener">EU fiscal institutions\' network</a>, for libraries and budget offices; about 100 offices confirmed one by one, each with its source</td><td>%s</td></tr>'
 '<tr><td>Who leads the courts, audit offices, election bodies, ombudsmen and anti-corruption agencies</td><td>The International Ombudsman Institute; the member lists of the African and Caribbean associations of audit offices (<a href="https://afrosai-e.org.za/members/" target="_blank" rel="noopener">AFROSAI-E</a>, <a href="https://carosai.org/members" target="_blank" rel="noopener">CAROSAI</a>); the fact box of the article on the office or the post on Wikipedia, in eighteen languages, read every week; about a hundred official websites of the offices, where each name was first confirmed by hand and is looked for again each week; Wikidata, where it dates the post</td><td>@@LED@@ offices</td></tr>'
 '<tr><td>Assemblies above the country</td><td>Wikidata</td><td>%s</td></tr>'
 '<tr><td>Legislatures of territories and unlisted states; state, provincial and regional legislatures</td><td>Wikidata; the constitutions and local government laws of the countries concerned (Constitute Project, Wikipedia and the law links in How To Make A Law)</td><td>%s</td></tr>'
 '<tr><td>Local councils</td><td>Wikidata; the local government laws read for How To Make A Law, with every municipality, district and county Wikidata lists for those countries</td><td>%s</td></tr></table>'
 '<h3>How it stays current</h3>'
 '<p>The whole map is rebuilt every Monday by a script that runs on GitHub. It reads Parline, Wikidata and each parliament\'s open data again, so a new speaker, a renamed committee or a dissolved body reaches the map within a week of reaching its source. If a source cannot be read that day, the last good copy of that source is kept and the rest is still rebuilt. The officeholders are rebuilt weekly by their own script and picked up here. So are the member lists: %s of the %s members are on lists read again every week, from OpenSanctions, from Wikipedia\'s member lists or from a parliament\'s own site. A weekly list that comes back much too short, or cannot be read, is not used and the last good one stays. The other members are on lists read once, in December 2026, from Wikidata, Wikipedia or a parliament\'s own site. Some names are in the script of the source, such as Arabic or Cyrillic.</p>'
 '<p>Two things are read at the moment a card is opened, not weekly: the head of state and government of a country, and whether Wikidata now records a body as dissolved. Both come straight from Wikidata\'s query service.</p>'
 '<h3>Sources</h3><ul>'
 '<li><a href="https://data.ipu.org/" target="_blank" rel="noopener">IPU Parline</a>, Inter-Parliamentary Union, read through its public interface on ' + BUILT + '. Licence CC BY-NC-SA 4.0. Each parliament reports its own figures to the Union.</li>'
 '<li><a href="https://www.wikidata.org/" target="_blank" rel="noopener">Wikidata</a>, read through its query service on ' + BUILT + '. Public domain (CC0). Every body from Wikidata carries its item number, which opens the record.</li>'
 '<li><a href="https://www.opensanctions.org/datasets/peps/" target="_blank" rel="noopener">OpenSanctions</a>, politically exposed persons. Licence CC BY-NC 4.0.</li>'
 '<li>Parliaments\' own open data, read on the dates shown: %s.</li>'
 '<li><a href="how_to_reach_them.html">How To Make A Law</a>: its government charts (built from Wikidata by <code>tools/build_govtree.py</code>), its officeholders (OpenSanctions) and its table of what each country\'s law gives every local unit.</li>'
 '<li>Member files kept with this map (legislative-bodies-src/officials): sitting members and their parties, earlier members, candidates since 2015, party ratings from V-Party, and members scored on their own recorded votes in the chambers that publish them.</li></ul>'
 '<h3>How a body was sorted and placed</h3>'
 '<p>A Wikidata item was taken if it is an instance of the class for that kind of body, or of any class beneath it, and is not recorded as dissolved, abolished, replaced or ended. Legislative terms and sessions, elections and items classed as historical were removed. Audit, ombudsman, budget and ethics offices have no dependable class in Wikidata, so they were also searched for by name and kept only where the item is an organisation with a country and a matching name.</p>'
 '<p>A legislature counts as national if Wikidata names it as its country\'s legislative body, or as part of one, or gives a country or territory as its jurisdiction. It counts as state or provincial if its jurisdiction has a regional code, or its class or name says so. Otherwise, if it names a place it serves, it counts as local.</p>'
 '<p>A body is drawn at its own recorded location or its seat. Failing that it is drawn at the seat of the body it belongs to, then at the centre of the place it serves, then, for national bodies, at the capital. Its card says which. %s of the %s houses are drawn at a recorded parliament seat and %s at the capital. Bodies at the same point are moved onto a small spiral round it, a few hundred metres to a few kilometres, so that each can be clicked.</p>'
 '<h3>Limits</h3><ul>'
 '<li><b>Committees are read from a full list for %s parliaments and are a sample for the rest.</b> For those parliaments the list comes from the parliament itself, from Wikipedia or, where no page can be read again each week, from a list found once in the press or on a site and shown with its date; for some of them only one of the two houses has a list that could be read. Elsewhere the committees are whatever Wikidata holds, which can include one that was wound up and never given an end date. The houses themselves report %s standing committees to Parline; this map names %s committees in all, standing or not.</li>'
 '<li><b>A national audit office, ombudsman, election body, court or anti-corruption agency is drawn at the capital</b> unless its own location is recorded, and carries the name its list gives it, which may be a translation. Where no separate body runs the elections, the ministry that does is shown.</li>'
 '<li><b>Local councils come in two kinds.</b> Of the %s here, %s are shown because the law of their country gives every such place a council. Their cards name the law and the place; the point marks the place, and the seats, website and members of the council are not known here. The others have a Wikidata record of their own. Countries whose law has not been read yet have few or none. The <a href="how_to_reach_them.html">How To Make A Law</a> map has contact details for many of them.</li>'
 '@@FNOTE@@'
 '<li><b>Leaders read from Wikipedia can be out of date.</b> The card of a court, audit office or election body says where the name came from and when that page was last edited. Pages not edited for eighteen months are not used. A name taken from a news report stays until a page we re-read names somebody else, for two years at most; the card gives the date of the report. @@LDN@@ of @@LDA@@ national checking bodies have a leader named.</li>'
 '<li><b>Other heads are named only where Parline names them.</b> Presiding officers and clerks of national houses, and the chairs of the committees Parline tracks, come from the parliaments themselves. Wikidata also records who chairs many other bodies, but seldom records when that person left, so those names are not shown. Heads of state and government are from Wikidata.</li>'
 '<li><b>Officers below the presiding officer are uneven.</b> Wikipedia names speakers, deputies, floor leaders and whips for most houses, and Parline names the chairs of some committees. Beyond those, %s officers are named, and %s of them are in %s, the one parliament whose committee posts the source carries in full. Party groups and officers read from Wikipedia are as current as its editors keep them; each card gives the date of the last edit. Where the English article names no deputy speaker, the card uses the parliament itself, the same article in another language if it names the same speaker, or a name confirmed by hand with its date. A deputy speaker is named for @@DEPH@@ of the national houses and a group leader, floor leader or whip for @@LEADH@@.</li>'
 '<li><b>Names from Parline have lost their accents and capitals.</b> Parline publishes an officer\'s name only inside a web address, so "McDonald" arrives as "Mcdonald".</li>'
 '<li><b>Members are matched by spelling.</b> A sitting list exists for %s countries and territories. Lists can be out of date or incomplete. They name %s of the %s seats in the parliaments that are sitting. A house that Parline records as dissolved or replaced is not counted among the seats.</li>'
 '<li><b>The checking bodies were not read one by one.</b> They are what Wikidata classes or names as such. A few items may be regional offices or bodies with a narrower job than the heading suggests. The link on each card shows the record.</li>'
 '<li><b>Left out.</b> %s legislatures in Wikidata with nothing recording whether they are national, regional or local; %s committees and %s party groups with no country recorded; items with no name in English, French, Spanish, German, Portuguese, Russian, Arabic, Chinese or Japanese; and %s bodies with no location, which are listed in their country\'s card without a point.</li></ul>'
 '<p class="mute">Built %s.</p>'
) % (num(nch), num(n('committee')), OFFNAMES, num(n('group')), num(W['members']), num(officers), num(n('service')), num(W['posts']), num(W['locallaw']), num(watch_n), num(n('intl')), num(n('natwd') + n('state')), num(W['local']),
     num(W['weekly']), num(W['members']),
     num(sum(1 for e in W['E'] if e['k'] == 'chamber' and e['how'] != 'capital')), num(nch), num(sum(1 for e in W['E'] if e['k'] == 'chamber' and e['how'] == 'capital')),
     OFFLINKS, num(len(W['official'])), num(rep_comm), num(n('committee')),
     num(W['local']), num(W.get('local_law', 0)), num(W['off_holders']), num(W['off_top'][1]), C[W['off_top'][0]]['n'], num(cur_countries), num(named_seats), num(open_seats),
     num(lo['nolevel']), num(lo['nocountry'].get('committee', 0)), num(lo['nocountry'].get('group', 0)), num(W['unplaced']), BUILT)
LEAD = [e for e in W['E'] if e['k'] in ('court', 'audit', 'election', 'ombudsman', 'anticorruption') and e.get('lvl') == 'n']
ABOUT = ABOUT.replace('@@LED@@', num(sum(1 for e in LEAD if e.get('head')))).replace('@@LDN@@', num(sum(1 for e in LEAD if e.get('head')))).replace('@@LDA@@', num(len(LEAD))).replace('@@HND@@', num(sum(1 for e in LEAD if 'by hand' in e.get('hs', ''))))
ABOUT = ABOUT.replace('@@FNOTE@@', FNOTE).replace('@@CHN@@', num(chairs)).replace('@@BXG@@', '%s in %s legislatures' % (num(pgroups), num(BXC['with_groups']))).replace('@@DEPH@@', num(BXC['deputy_houses'])).replace('@@LEADH@@', num(BXC['leader_houses']))

DATA = {'kinds': kinds, 'tiers': TIERS, 'E': E, 'C': {iso: {'n': c['n'], 'q': c.get('q', ''), 'll': c['ll'], 'par': {'suspended': (c.get('par') or {}).get('suspended')} if c.get('par') else None, 'sum': c['sum'], 'ch': [{'n': ch['n'], 'seats': ch.get('seats')} for ch in sitting(c)]} for iso, c in C.items()},
        'lenses': LENSES, 'local': W['local'], 'members': W['members'], 'officers': officers, 'people': W['people'], 'built': BUILT, 'summary': SUMMARY}

tpl = open(os.path.join(HERE, 'app_template.html')).read()
shell = open(os.path.join(HERE, '..', 'government-gangs-src', 'app_template.html')).read()
css = shell[shell.index('<style>') + 7:shell.index('</style>')]
plate = base64.b64encode(open(os.path.join(HERE, 'plate.webp'), 'rb').read()).decode()
bm = open(os.path.join(HERE, '..', 'secret-society-src', 'basemaps.js')).read()
out = tpl.replace('__SHELL_CSS__', css).replace('"__PLATE__"', '"data:image/webp;base64,' + plate + '"').replace('__DATA__', json.dumps(DATA, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/'))
out = out.replace('__BASEMAPS__', bm).replace('__ABOUT__', json.dumps(ABOUT).replace('</', '<\\/')).replace('__STORY__', json.dumps(STORY).replace('</', '<\\/'))
assert '__' not in re.sub(r'__proto__|__esModule', '', out[:out.index('<script src=')]), 'placeholder left in the head'
open(os.path.join(HERE, '..', 'legislative_bodies.html'), 'w').write(out)
print('named', named_seats, 'of', open_seats, 'seats in sitting parliaments')
print('legislative_bodies.html', round(len(out.encode()) / 1e6, 2), 'MB;', len(E), 'bodies drawn or listed;', officers, 'officers;', W['members'], 'members')
