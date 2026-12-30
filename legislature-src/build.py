"""Builds round 3 of legislature.html from data/base_round2.json (the story as it stood on 24 December 2026).
Run: python3 prep.py && python3 build.py        (writes ../legislature.html in place; safe to run again)
What it does: reorders the story as asked, merges paragraphs, adds the world maps and the new chapters,
adds the records, patches the engine for coloured classes and for slides that mark many records, and
letters the Atlas plate (make_plate.py does the lettering; this script embeds data/plate.webp)."""
import json, re, os, base64, copy, collections
from story3 import *
OUT = os.path.join(H, '..', 'legislature.html')
D = json.load(open(H + '/data/base_round2.json'))
CTY = D['cty']; ISO = {v['iso']: k for k, v in CTY.items()}; CEN = D['cen']
D['series'].update(SER)
BASE_N = len(D['ex'])
NEW, RID = records(BASE_N); D['ex'] += NEW
CASES, PER = cases(len(D['ex']), ISO); CASE0 = len(D['ex']); D['ex'] += CASES
CASE_IDX = list(range(CASE0, CASE0 + len(CASES)))
EXI = {e['id']: i for i, e in enumerate(D['ex'])}
F = {f['id']: f for f in D['flows']}
ORIG = copy.deepcopy(F)
def old(fid, i): return copy.deepcopy(ORIG[fid]['steps'][i])
def cen(name): return CEN[CTY[name]['iso']]
S = D['series']

# ---------- parts ----------
D['parts'] = D['parts'] + [
 {'t': 'Corruption Inside the Rules', 'd': 'The legal and grey-zone practices: jobs and favours for the loyal, profit from the seat, the ways a bill is hijacked, and district lines drawn by those who run in them.'},
 {'t': 'The Whole in One View', 'd': 'Every level of the chain, from the agreements above the country to the public vote.'}]
D['parts'][5] = {'t': 'The Public Chamber at the End of the Process', 'd': 'What the public record shows of a vote, whose views the members share, and how far the public trusts the result.'}

# ---------- chapter 1 ----------
f = F['begin']
s0 = old('begin', 0)
s0['arcs'] = [arc('Geneva', 'New Delhi'), arc('Geneva', 'Nairobi'), arc('Brussels', 'Paris'), arc('Brussels', 'Warsaw'), arc('Brussels', 'Rome'), arc('Washington', 'Buenos Aires'), arc('Washington', 'Mexico City'), arc('New York', 'Brasília'), arc('New York', 'Abuja'), arc('Geneva', 'Jakarta'), arc('Geneva', 'Tokyo'), arc('Geneva', 'Canberra')]
s0['pins'] = pin('Geneva', 'Brussels', 'Washington', 'New York'); s0['nosrc'] = True
s0['m'] = 'The lines run from four cities where governments negotiate with one another to a sample of national capitals. They show the direction of the first step in the chain, from the international level down, and are not a count of anything.'
sy = S['system']['v']; ns = lambda c: sum(1 for v in sy.values() if v[0] == c)
s1 = step('Who Governs, and Through Which Kind of Legislature',
    f"The chain of authority does not look the same everywhere, because countries join the government to the legislature in different ways. In a <b>parliamentary system</b> the government is chosen by the legislature and stays in office only while a majority there supports it, so the people who lead the government also lead the majority. In a <b>presidential system</b> the president is elected separately for a fixed term and does not need the legislature's confidence, so the two can be controlled by different parties. A <b>semi-presidential system</b> has both an elected president and a prime minister who answers to the legislature. The CIA World Factbook describes {ns(0) + ns(1)} countries as parliamentary ({ns(0)} constitutional monarchies and {ns(1)} republics), {ns(3)} as presidential republics and {ns(2)} as semi-presidential. It lists {ns(4)} as communist party-led states, {ns(5)} as absolute monarchies or theocracies and {ns(6)} as under military or transitional rule.<br><br>The label says where the pressure on a member comes from. In a parliamentary system a member of the majority who votes against the government risks bringing it down, so party discipline is tight. In a presidential system the member cannot remove the president by a vote, and the struggle moves to the agenda, the budget and the president's own powers of decree and veto. The label does not say how much the legislature decides in practice. Several countries shaded as republics here have chambers that never refuse the government, which is what the rest of the map examines.",
    y='2026', w=0, data='system', src='https://github.com/factbook/factbook.json', pl=[],
    m="Every independent country is shaded by the type the CIA World Factbook gives it, grouped into the seven classes in the key. The Factbook's own wording appears when you hover over a country. The Factbook describes the system on paper, so a country under one-man rule can still appear as a republic.")
f['steps'] = [s0, s1]
f['rec'] = 'A law passes through several layers of authority before the vote, and the way a country joins its government to its legislature decides where the pressure on a member comes from.'

# ---------- chapter 2 ----------
f = F['above']
a0 = old('above', 0)
a0['arcs'] = [arc('Washington', 'Mexico City'), arc('Washington', 'Ottawa'), arc('Brussels', 'Tokyo'), arc('Brussels', 'Ottawa'), arc('London', 'Canberra'), arc('New Delhi', 'Canberra'), arc('Brasília', 'Brussels'), arc('Buenos Aires', 'Brussels'), arc('Nairobi', 'Brussels'), arc('Jakarta', 'Tokyo'), arc('Seoul', 'Washington'), arc('Geneva', 'Cairo')]
a0['pins'] = pin('Washington', 'Brussels', 'Geneva', 'Tokyo', 'Canberra', 'Brasília')
a0['m'] = 'The lines join pairs of capitals whose governments negotiate agreements with one another. They show that the bargain is struck between governments, and are not a list of treaties.'
a1 = old('above', 1); a1['arcs'] = [arc('Brussels', 'Strasbourg'), arc('Brussels', 'Luxembourg'), arc('Strasbourg', 'Luxembourg')] + [arc(c, 'Brussels') for c in ('Paris', 'Berlin', 'Rome', 'Madrid', 'Warsaw', 'Dublin', 'Helsinki')]
a1['m'] = 'The 27 member states are shaded. The lines run from a sample of their capitals to Brussels, where the three institutions negotiate, and between the three cities the institutions sit in.'
a2 = old('above', 2)
a2['t'] = a2['t'].split("<br><br>The Union's own figures")[0]   # the age figures belong with the composition of the chamber and move to chapter 4
a2['arcs'] = [arc('Geneva', c) for c in ('Washington', 'Brasília', 'London', 'Cairo', 'Nairobi', 'Cape Town', 'New Delhi', 'Jakarta', 'Tokyo', 'Canberra', 'Ottawa', 'Ankara')]
a2['m'] = 'Switzerland is shaded and Geneva labelled, as the seat of the Union. The lines run to a sample of capitals whose parliaments belong to it; none of them carries an order.'
a2['ex'] = []; a2['src'] = 'https://www.ipu.org/'; a2['y'] = '1889 to today'
f['steps'] = [a0, a1, a2]
f['src'] = [x for x in f['src'] if 'trilogue' in x['t'].lower()]

# ---------- chapter 3 (the cohesion slide arrives here: it is about the national level) ----------
f = F['exec']
coh = old('begin', 1)
b2 = old('exec', 2); b2['data'] = {'k': 'bypass'}; b2['w'] = 0; b2['p'] = 'Buenos Aires and the world'
nb = collections.Counter(v[0] for v in S['bypass']['v'].values())
b2['t'] = b2['t'].replace('These powers vary considerably.', f"V-Dem's experts judged that in 2025 laws were routinely passed without the lower chamber's approval in {nb[0]} of the {sum(nb.values())} countries and territories with a chamber, and that the chamber was occasionally bypassed in another {nb[1]}. These powers vary considerably.")
b2['m'] = "Every country with a score is shaded by whether the lower chamber's approval is needed to pass a law in practice; darker means the chamber is bypassed more. Buenos Aires is labelled as the place of the slide's example. Source: V-Dem Institute, V-Dem Dataset version 16 (2026), expert scores for 2025: v2lglegplo."
b2['pl'] = ['arcongress', 'vdem']
b3 = old('exec', 3); b3['data'] = {'k': 'legcon'}; b3['arcs'] = [arc('Paris', 'Washington')]; b3['p'] = 'Paris, Washington and the world'
b3['m'] = "Every country with a score is shaded by V-Dem's index of how far the legislature can check the government in practice; darker means a weaker check. Paris and Washington are labelled as the places of the slide's two examples. Source: V-Dem Institute, V-Dem Dataset version 16 (2026), index for 2025: v2xlg_legcon."
b3['pl'] = ['an_fr', 'uscongress', 'vdem']
f['steps'] = [coh, old('exec', 0), old('exec', 1), b2, b3]
f['sum'] = f['sum'] + "<br><br>The first thing that majority does is vote together."
f['rec'] = 'Members vote with their party in most countries, and the government supplies the chamber with its bills, information and majority, and can make law by decree, forced vote or emergency.'

# ---------- chapter 4 ----------
f = F['enter']
e1 = old('enter', 1); e1['data'] = {'k': 'dynasty'}; e1['p'] = 'The Philippines and the world'; e1['y'] = '1995 to 2025'
e1['t'] = ("Access to the legislature is not distributed equally among people with political ambitions. Some candidates inherit a recognized surname, established local networks and family organizations that have already held office. Others must build those advantages from nothing. The political scientist Daniel M. Smith compared the democracies for which the count exists. In most of them, members who followed a relative into the legislature hold between 5% and 10% of the seats. In Greece, Belgium and India the share is between 10% and 15%. Japan, Ireland and Iceland stand well above that, as do Taiwan, the Philippines and Thailand, which he calls the most dynastic country measured. More than a quarter of Japan's lower chamber has come from such families since 1996, against under 2% of Germany's.<br><br>"
    "The Philippines shows how far it can go. After the 2025 election, the Philippine Center for Investigative Journalism found that members of political families held 212 of the 254 district seats in the House of Representatives, and half of the 64 party-list seats. The country's 1987 constitution prohibits political dynasties as defined by law. Congress was left to enact that definition, but had not done so. A political family can legitimately earn repeated public support. The institutional question is what happens when the legislature is responsible for restricting a system from which many of its own members benefit.")
e1['pins'] = pin('Quezon City', 'Tokyo', 'Dublin', 'Reykjavík', 'Taipei', 'Bangkok')
e1['ex'] = [19, RID['smith_dyn']]; e1['pl'] = ['phhouse', 'pcij']
e1['m'] = "The 15 countries for which Smith gives a share are shaded in the four bands of his text; darker means more members from political families. The count has not been made for most countries, so a country left clear is unmeasured, not free of political families. The labelled cities are the capitals of the six highest. Source: Daniel M. Smith, Dynasties and Democracy (2018), chapter 1; the Philippine figures are from the Philippine Center for Investigative Journalism."
wv = [v[0] for v in S['women']['v'].values()]; wv.sort()
e2 = old('enter', 2); e2['data'] = {'k': 'women'}; e2['p'] = 'India and the world'; e2['y'] = '2024 and 2025'
e2['t'] = (f"The same narrowness appears in who the members are. Women are half of every population, yet in 2025 they held under 20% of the seats in {sum(1 for x in wv if x < 20)} of the {len(wv)} lower or single chambers V-Dem records, and 40% or more in only {sum(1 for x in wv if x >= 40)}. The young are scarcer still: the Inter-Parliamentary Union found that only 2.8% of the world's parliamentarians in 2025 were aged 30 or younger, and that more than a third of chambers had no member of that age at all. Research on occupations has found that people who entered politics from working-class jobs rarely hold more than 5% of the seats in the democracies studied.<br><br>"
    "Wealth points the same way. In India, candidates must disclose their assets. Of the 543 members elected to the lower house in 2024, 504 declared assets exceeding 10 million rupees, and candidates above that threshold had a substantially greater chance of winning than candidates below it. A wealthy or professionally established representative can still defend the interests of people from different backgrounds. But when legislatures repeatedly draw their membership from a narrow section of society, they lose some of the everyday experience needed to understand how their decisions affect everyone else.")
e2['pins'] = pin('New Delhi', 'Geneva'); e2['ex'] = [22, 23, 1]; e2['pl'] = ['sansad', 'ipu', 'vdem']
e2['m'] = "Every country with a figure is shaded by women's share of seats in the lower or only chamber in 2025; darker means fewer women. New Delhi and Geneva are labelled as the places of the slide's other figures. Source: V-Dem Institute, V-Dem Dataset version 16 (2026), figures for 2025: v2lgfemleg."
f['steps'] = [old('enter', 0), e1, e2]
f['src'] = f['src'] + [{'t': 'Daniel M. Smith, Dynasties and Democracy (2018), chapter 1', 'u': 'https://www.sup.org/books/politics/dynasties-and-democracy/excerpt/chapter-1'}, {'t': 'Inter-Parliamentary Union, Youth participation in national parliaments: 2025', 'u': 'https://www.ipu.org/resources/publications/reports/2026-04/youth-participation-in-national-parliaments-2025'}]
f['rec'] = 'In most countries party leaders control who becomes a candidate, and the seats go disproportionately to political families, men and the wealthy.'

# ---------- chapter 5 ----------
f = F['whip']
w0 = old('whip', 0); w0['data'] = {'k': 'defect'}; w0['p'] = 'India, Bangladesh, South Africa and the world'
w0['t'] = ("A representative may disagree with party leadership on a particular law. Whether that disagreement can be expressed through a vote depends on the rules governing party discipline. The political scientist Kenneth Janda counted 41 countries that had a law against members defecting from their party in 2007. Such laws were rare in the older democracies and common in newer ones, where they are defended as safeguards against unstable governments and members who sell their change of side. India's constitutional anti-defection provisions allow a member to lose their seat for voting or abstaining against a party direction unless the party excuses the action. Bangladesh's constitution similarly requires a member elected as a party candidate to give up the seat if they vote against the party. South Africa's party-list system creates a related form of dependence: a member loses their seat when they cease to belong to the party that nominated them. The seat is occupied by an individual. Under these arrangements, the ability to keep it depends on remaining in good standing with the party.")
w0['ex'] = [24, 25, 26, 27]; w0['pl'] = ['sansad', 'jatiya', 'zaparl']
w0['m'] = "The 40 countries Janda's table names as having a law against defection in 2007 are shaded in one colour. South Africa, whose rule dates from 2009, is added from its own constitution in a second colour. A country left clear had no such law in his count or was not surveyed, and laws passed since 2007 are not shown. New Delhi, Dhaka and Cape Town are labelled. Source: Kenneth Janda, Laws Against Party Switching, Defecting, or Floor-Crossing in National Parliaments (2009), table 2."
w0['src'] = 'https://www.partylaw.leidenuniv.nl/uploads/wp0209.pdf'
w1 = old('whip', 1)
w1['t'] = w1['t'].replace("<br><br>The consequences of disobedience are therefore", " In Australia in June 2024, Senator Fatima Payman voted against her party's position on recognising a Palestinian state. No law took her seat. The prime minister suspended her from the party's caucus, the caucus endorsed the suspension, and she left the party. In Britain, a former whip told the BBC in 1995 that members in trouble over debt or scandal came to the whips for help, and that helping them stored up obligations; later whips disputed that account.<br><br>The consequences of disobedience are therefore")
w1['add'] = {'Australia': 0, 'United Kingdom': 0}; w1['pins'] = pin('Canberra', 'London'); w1['arcs'] = [arc('London', 'Canberra')]; w1['w'] = 0
w1['p'] = 'Canberra and London'; w1['y'] = '1995 to 2024'; w1['ll'] = [75, 10]; w1['z'] = 1.4; w1['ex'] = [28, 29]; w1['pl'] = ['auparl', 'ukparl']; w1['nosrc'] = False
w1['src'] = 'https://www.sbs.com.au/news/article/why-fatima-payman-crossing-the-floor-caused-a-debate-in-the-labor-party/kqgc7xqxy'
w1['m'] = 'Australia and the United Kingdom are shaded as the two countries the slide names, with their parliaments labelled. The line joins two chambers that share the whip system.'
w2 = old('whip', 2); w2['arcs'] = []
f['steps'] = [w0, w1, w2]

# ---------- chapter 6 ----------
f = F['agenda']
f['sum'] = "A legislature cannot debate every proposal at once, so someone has to decide what it takes up, when, and under what rules. The people who make those choices hold a power that constitutions rarely describe. They may never need to cast a deciding vote, because they decide which questions everyone else gets to vote on."
g = [old('agenda', i) for i in range(4)]
g[2]['arcs'] = [arc('Washington', 'New Delhi')]
f['steps'] = g

# ---------- chapter 7 ----------
f = F['market']
m0 = old('market', 0)
m0['t'] = ("A government that lacks a majority cannot govern alone. It must secure the support of smaller parties, independent representatives or factions within its own party. The price may be a change in policy, a cabinet position or control of a ministry, and such arrangements can be entirely legitimate. But when a government's survival depends on a handful of votes, each of those votes becomes worth a great deal to both sides, and members may be offered money or office to change sides.<br><br>"
    "India has a name for what parties do about it: <b>resort politics</b>. When a state government faces a confidence vote it might lose, a party gathers its own legislators, moves them by bus or chartered flight to a hotel or resort, often in another state, and keeps them together under a trusted leader until the vote is held. The purpose is to stop the other side from reaching them and to stop them from slipping away. The Deccan Herald traces the practice to Haryana in 1982, when Devi Lal took 48 legislators to a hotel in New Delhi and one escaped down a water pipe. In July 2019 rebel legislators from Karnataka's governing coalition stayed in hotels in Mumbai until the government fell. In March 2020 Congress legislators from Madhya Pradesh were kept in a hotel in Bengaluru, and that government fell too. In July 2020 the chief minister of Rajasthan moved his supporters to a hotel in Jaipur and then to one in Jaisalmer, and won his vote. In June 2022 Shiv Sena legislators loyal to Eknath Shinde flew from Surat to a hotel in Guwahati, on the far side of the country. The practice does not prove that any legislator was bribed. It shows that the parties themselves treat a member's vote as something the other side can buy, and guard their members accordingly.")
m0['pins'] = pin('New Delhi', 'Mumbai', 'Bengaluru', 'Bhopal', 'Jaipur', 'Jaisalmer', 'Surat', 'Guwahati', 'Chandigarh')
m0['arcs'] = [arc('Chandigarh', 'New Delhi'), arc('Bengaluru', 'Mumbai'), arc('Bhopal', 'Bengaluru'), arc('Jaipur', 'Jaisalmer'), arc('Mumbai', 'Surat'), arc('Surat', 'Guwahati')]
m0['y'] = '1982 to 2022'; m0['ll'] = [80, 21]; m0['z'] = 3.2; m0['ex'] = [55, RID['in_resort_hist']]
m0['cap'] = 'The Coalition, the Price of Its Support, and Resort Politics'
m0['src'] = 'https://www.deccanherald.com/india/the-history-of-resort-politics-in-india-1120326.html'
m0['m'] = 'India is shaded. Each line is a journey the text names: from the state the legislators sit in to the city where their party kept them before the vote. Haryana to New Delhi in 1982, Karnataka to Mumbai in 2019, Madhya Pradesh to Bengaluru in 2020, Jaipur to Jaisalmer in 2020, and Maharashtra to Surat and on to Guwahati in 2022.'
m1 = old('market', 1); m1['arcs'] = [arc('Lima', 'Brasília')]
m2 = old('market', 2); m2['arcs'] = [arc('Brasília', 'Kampala'), arc('Kampala', 'Manila')]
f['steps'] = [m0, m1, m2]      # the slide on the opportunities of office moves to the chapter on profit from the seat
f['sum'] = f['sum'].replace('This is ordinary political bargaining until', 'This is ordinary political bargaining until')

# ---------- chapter 8: the worldwide record ----------
f = F['shield']
f['roles'] = ['Cases the Union called high-profile and still open in 2025', 'Cases the Union closed in 2025', 'Countries this slide names']
OPEN = ['Bangladesh', 'Eritrea', 'Eswatini', 'Myanmar', 'Nicaragua', 'Pakistan', 'Tunisia', 'Turkiye']; CLOSED = ['Colombia', "Cote d'Ivoire", 'Malaysia', 'Senegal', 'Thailand', 'Zimbabwe']
h0 = old('shield', 0)
h0['t'] = h0['t'] + "<br><br>Both dangers are on the record. The Inter-Parliamentary Union's human rights committee examined a record 1,027 cases of members of parliament in 58 countries in 2025, and 83% of them involved opposition members. Loss of the seat and punishment for what a member said were the most common risks. The marked points show the other danger: legislators around the world whose public record lists a conviction for a corruption or financial offence."
h0['add'] = {**{c: 0 for c in OPEN}, **{c: 1 for c in CLOSED}}
h0['arcs'] = [[C['Geneva'], cen(c)] for c in OPEN + CLOSED]; h0['pins'] = pin('Geneva')
h0['ex'] = [RID['ipu_chrp']] + CASE_IDX; h0['pl'] = ['ipu']; h0['nosrc'] = False; h0['y'] = '2025'
h0['src'] = 'https://www.ipu.org/news/press-releases/2025-12/over-1000-mps-suffered-human-rights-abuses-in-2025-according-ipu-figures'
h0['m'] = f"The shaded countries are the 14 the Inter-Parliamentary Union named in its 2025 statement: eight where it called cases high-profile and still open, and six where it closed cases that year. The Union does not publish its count for each of the 58 countries as text, so the others are not shaded. The lines run from Geneva, where the committee sits. The {len(CASES)} marked points are legislators whose Wikidata entry lists a conviction for a corruption or financial offence, drawn around the capital of their country."
h1 = old('shield', 1); h1['ex'] = [49] + CASE_IDX
h1['m'] = h1['m'] + f" The {len(CASES)} marked points are legislators whose Wikidata entry lists a conviction for a corruption or financial offence, drawn around the capital of their country."
IN_CASES = [i for i in CASE_IDX if D['ex'][i]['c'] == 'India']
h2 = old('shield', 2); h2['add'] = {'India': 2}; h2['ex'] = [47] + IN_CASES
top = sorted(PER.items(), key=lambda x: -x[1])
tn = lambda i: ISO[top[i][0]] + ' (' + str(top[i][1]) + ')'
S['convict'] = {'label': 'Legislators with a listed conviction for a corruption or financial offence', 'unit': '', 'breaks': [2, 5, 15], 'src': 'https://www.wikidata.org/wiki/Property:P1399',
  'srcname': 'Wikidata, property "convicted of", read 26 December 2026', 'v': {iso: [n, 2026] for iso, n in PER.items()}, 'tip': {}, 'none': 'None listed', 'invert': False}
h3 = step('The Convictions on Record, Worldwide',
    f"A count of how often legislators are actually convicted does not exist for the world as a whole. The nearest thing is the public record. Wikidata, the open database behind Wikipedia, lists {len(CASES)} people born since 1925 who held a seat in a legislature and were convicted of a corruption or financial offence: bribery, fraud, embezzlement, money laundering, tax offences, abuse of office, influence peddling and the like. They come from {len(PER)} countries, and each is marked on the map and linked to its article. The largest numbers are in {tn(0)}, {tn(1)}, {tn(2)}, {tn(3)} and {tn(4)}.<br><br>The pattern needs careful reading. A country appears often when its courts convict legislators and its press and Wikipedia editors record it. A country with few points may have less corruption, or prosecutors who do not charge members, or immunity that is never lifted, or simply fewer articles in English. India, where 251 sitting members declared a pending criminal case in 2024, has {PER.get('IND', 0)} entries. The record therefore shows two things at once: that conviction of a legislator is possible in many systems, and that where the majority controls immunity and investigation, the cases are missing from the record altogether.",
    y='To 26 December 2026', w=0, data='convict', ex=CASE_IDX, src='https://www.wikidata.org/wiki/Property:P1399', nosrc=False,
    m=f"Countries are shaded by the number of legislators listed, and here darker means more convictions on record, which is not the same as more corruption. Each of the {len(CASES)} points is one legislator whose Wikidata entry, read on 26 December 2026, lists a conviction for a corruption or financial offence. Points are drawn in a spiral around the capital of the person's country, not at a place connected to the case. Select a point for the name, the offence listed and the link. The list is as complete as Wikidata is: it leaves out cases with no English Wikipedia article, and it does not record appeals.")
f['steps'] = [h0, h1, h2, h3]
f['src'] = f.get('src', []) + [{'t': 'Inter-Parliamentary Union, Over 1,000 MPs suffered human rights abuses in 2025', 'u': h0['src']}, {'t': 'Wikidata, property "convicted of"', 'u': 'https://www.wikidata.org/wiki/Property:P1399'}]
f['rec'] = 'Immunity, weak opposition powers and pending criminal cases leave the majority largely in charge of policing itself, and the public record of convictions is thinnest where that control is tightest.'

# ---------- chapter 9 ----------
f = F['stage']
t1 = old('stage', 1); t1['data'] = {'k': 'wealth'}; t1['y'] = '2022 and 2025'
nw = collections.Counter(v[0] for v in S['wealth']['v'].values())
t1['t'] = (t1['t'].split('<br><br>The study does not establish')[0] + f" It shows that unequal representation can extend beyond who occupies parliamentary seats to whose policy preferences those seats most closely resemble. V-Dem's experts reach a similar judgement country by country. For 2025 they placed {nw[0] + nw[1]} of {sum(nw.values())} countries and territories in the two categories where the wealthy hold a dominant position or a virtual monopoly on political power, and {nw[2]} more where their hold is very strong.")
t1['ex'] = [51]; t1['pl'] = ['vdem']
t1['m'] = "Every country with a score is shaded by how far political power is held by the wealthy; darker means a stronger hold. Source: V-Dem Institute, V-Dem Dataset version 16 (2026), expert scores for 2025: v2pepwrses. The survey study the text describes covers 52 countries and is linked below."
t2 = step('Whether the Public Trusts the Result',
    "The people who live under the laws have been asked what they make of the institution that passes them. In the OECD's 2023 survey across 30 member countries, 37% expressed high or moderately high trust in their national parliament. Trust in political parties was lower. The country figures run from 19% in Chile, 20% in Czechia and 21% in South Korea to 57% in Luxembourg and 56% in Switzerland. Only four of the 30 countries, those two with Norway and Finland, had a majority that trusted their parliament. Distrust is not evidence of misconduct. But these are the wealthiest and longest-established democracies, and in most of them most citizens do not trust the chamber that speaks in their name. That is the public's own measure of the distance between formal representation and practical political influence.",
    y='2023', data='trust', pl=['oecd'], ex=[52, RID['oecd_trust_cty']], src='https://www.cso.ie/en/releasesandpublications/ep/p-trsic/trustsurveyinternationalcomparisons2023/results',
    m="The 30 countries in the OECD's 2023 Trust Survey are shaded by the share of people with high or moderately high trust in the national parliament; darker means less trust. Countries left clear were not surveyed. Source: OECD Trust Survey 2023, country figures as tabulated by Ireland's Central Statistics Office.")
f['steps'] = [old('stage', 0), t1, t2]
f['out'] = ''
f['rec'] = 'Most laws reach the public chamber already settled, often without a recorded vote; members\' views sit closer to those of affluent citizens, and in most surveyed countries most people do not trust their parliament.'
summary_text = old('stage', 2)['t']

# ---------- the new chapters: corruption inside the rules ----------
def flow(id, part, title, kick, summ, rec, steps, roles=None, src=None):
    return {'id': id, 'part': part, 'scope': 'world', 'title': title, 'kick': kick, 'sum': summ, 'out': '', 'roles': roles or ['Countries this slide names'], 'steps': steps,
            'players': [], 'src': src or [], 'rec': rec, 'bridge': '', 'dg': [], 'cty': {}, 'ex': [], 'regs': [], 'bb': [-150, -45, 160, 65]}
nm = collections.Counter(v[0] for v in S['merit']['v'].values()); ncl = [v[0] for v in S['client']['v'].values()]
loyal = flow('loyal', 6, 'Jobs and Favours for the Loyal', 'Posts, contracts and public services can be handed out as rewards without breaking a law.',
    "Everything so far has concerned how a law is decided. The remaining chapters concern what the people inside the chain can take from it, and they begin with a distinction. Bribery, theft and fraud are crimes almost everywhere. But much of what the public would call corruption is legal, or sits in a grey zone that the law does not clearly reach, because the rules on these matters are written by the people they are meant to restrain. The oldest form is the reward for loyalty: the job, the contract or the favour given to a supporter.",
    'Posts and public services are widely handed out for loyalty: appointments on connections, favours for votes, and relatives on the public payroll.',
    [step('Appointments as Reward: Patronage, Nepotism and Cronyism',
        f"Three words describe the same act with different beneficiaries. <b>Patronage</b> is giving public posts and contracts to supporters as a reward for loyalty. <b>Nepotism</b> is giving them to relatives. <b>Cronyism</b> is giving them to friends and associates whatever their qualifications. None requires a bribe, and in many systems none is illegal: a minister is usually entitled to choose, and a legislator is often entitled to recommend. V-Dem asks its experts how far appointments in the state administration rest on personal and political connections rather than skills and merit. For 2025 they answered that all or most appointments rest on connections in {nm[0] + nm[1]} of {sum(nm.values())} countries and territories, and about half in another {nm[2]}. The cost falls on everyone outside the circle. A post filled for loyalty is a post whose holder owes the job to a politician, and an official who owes the job to a politician is poorly placed to refuse that politician anything. A related device is the <b>sinecure</b>, a paid public post with little or no work attached, used to keep a loyal person on the payroll.",
        y='2025', data='merit', pl=['vdem'], src=VDEM,
        m="Every country with a score is shaded by how far posts in the state administration are filled on connections rather than merit; darker means more on connections. Source: V-Dem Institute, V-Dem Dataset version 16 (2026), expert scores for 2025: v2stcritrecadm."),
     step('Favours for Votes: Clientelism',
        f"<b>Clientelism</b> turns the relationship between a politician and a voter into a trade. The politician, called the patron, supplies something the voter needs: a job, a licence, a place in a queue, a bag of food, cash before an election. The voter, called the client, supplies a vote and is expected to keep supplying it. What is traded is often something the voter was entitled to anyway. The legislator's role is to stand between the citizen and the state and make sure the service is seen to come from the legislator. V-Dem combines its measures of vote buying, of spending aimed at particular groups and of parties that tie voters to them by favours into a single index from 0 to 1. For 2025 the index is at or above one half in {sum(1 for x in ncl if x >= 0.5)} of {len(ncl)} countries and territories, and below one quarter in {sum(1 for x in ncl if x < 0.25)}. The practice is legal in most of its forms, because helping a constituent is part of a member's job. The damage is to the idea of a law itself. A member who is re-elected for delivering favours has little reason to pass laws that would make the favours unnecessary.",
        y='2025', data='client', pl=['vdem'], src=VDEM,
        m="Every country with a score is shaded by V-Dem's clientelism index; darker means more clientelism. Source: V-Dem Institute, V-Dem Dataset version 16 (2026), index for 2025: v2xnp_client."),
     step('The Family on the Payroll',
        "Legislators are given public money to hire their own staff, and in many parliaments nothing stops them from hiring a spouse or a child. The line between a legal family job and a crime is whether any work was done. In France, François Fillon, a former prime minister and the leading candidate for president in early 2017, had paid his wife Penelope from parliamentary funds as his assistant. The courts found the job was fictitious. On 17 June 2025 the Paris court of appeal set his final sentence at four years in prison, suspended, with a fine of 375,000 euros and a five-year ban on standing for office. His wife received a two-year suspended sentence and the same fine. The case shows where the grey zone lies. Employing her was permitted and was common among his colleagues. The prosecution turned on proving that she had not worked, which took eight years and is rarely attempted. Where the rules allow the hiring, most cases of this kind never become cases at all.",
        y='2017 to 2025', p='Paris', ll=C['Paris'], z=3.0, add={'France': 0}, pins=pin('Paris'), pl=['an_fr'], ex=[RID['fr_fillon']],
        src='https://www.thelocal.fr/20250617/french-ex-pm-fillon-given-suspended-prison-sentence-over-wifes-fake-job')],
    src=[{'t': 'V-Dem Institute, the V-Dem Dataset', 'u': VDEM}])
nc = collections.Counter(v[0] for v in S['corrupt']['v'].values())
p0 = old('market', 3)
p0['t'] = p0['t'].replace('A representative can influence contracts', 'The plainest form is <b>self-dealing</b>: taking part in a decision that benefits one\'s own holdings. A representative can influence contracts')
p0['cap'] = 'The Opportunities Created by Public Office'
profit = flow('profit', 6, 'Profit From the Seat', 'A seat brings information, contacts and influence that can be turned into money, much of it lawfully.',
    "Rewards for the loyal flow outward from the member to supporters. Profit from the seat flows the other way. A legislator learns things before the public does, knows the people who award contracts and write rules, and will one day need another job. Each of these can be turned into money, and the law on each is written by legislators. The result is a set of practices that are disclosed rather than forbidden, or forbidden in terms narrow enough to step around.",
    'Members can lawfully be paid for the contacts of the office, trade on what they learn, and move on to work for those who lobbied them.',
    [p0,
     step('Paid for the Contacts of the Office',
        "<b>Influence peddling</b> is using one's position or connections to sell access to the people who decide. Whether it is a crime depends on how the bribery law is drafted. In Germany in 2020, as public authorities rushed to buy masks, two politicians of the governing Christian Social Union arranged sales for a supplier. Investigators alleged that Georg Nüßlein, a member of the Bundestag, received about 660,000 euros and that Alfred Sauter, a member of the Bavarian state parliament, received about 1.2 million euros. On 5 July 2022 the Federal Court of Justice, the country's highest criminal court, ruled that this was not bribery of a member of parliament. The offence covered only what a member does in exercising the mandate: speaking and voting in the chamber, its committees and party groups. Telephoning a ministry on behalf of a paying company was outside it, even when the member's standing was what made the call worth paying for. The court said that changing this was a matter for the legislature, which is to say for the members themselves.",
        y='2020 to 2022', p='Berlin, Munich and Karlsruhe', ll=[11, 50.5], z=3.2, add={'Germany': 0}, pins=pin('Berlin', 'Munich', 'Karlsruhe'), arcs=[arc('Munich', 'Berlin'), arc('Berlin', 'Karlsruhe'), arc('Munich', 'Karlsruhe')], ex=[RID['de_masks']],
        src='https://www.lto.de/recht/nachrichten/n/bgh-stb7922-keine-strafbarkeit-bestechlichkeit-georg-nuesslein-alfred-sauter-maskenaffaere-corona-pandemie',
        m='Germany is shaded. The lines join the three cities of the case: Munich, where the investigation was run, Berlin, where the Bundestag sits, and Karlsruhe, where the Federal Court of Justice ruled.'),
     step('Trading on What the Office Knows, and the Door Back Out',
        "Members hear things before markets do: which contract will be awarded, which industry will be regulated, how bad a crisis is. Buying and selling shares on such knowledge is <b>insider trading</b>, and most legislatures deal with it by requiring disclosure, not by forbidding members to trade. In the United States, a 2012 law requires members of Congress to report share trades within 45 days. Business Insider counted 78 members of the Congress that sat from 2021 to 2023 who had broken even that requirement. The other route to profit is the job that follows the seat, known as the <b>revolving door</b>. A member who expects to work for an industry has a reason to treat it kindly while in office, and no payment needs to change hands at the time. Transparency International EU followed the 485 members of the European Parliament and 27 commissioners who left after one term. It reported in 2017 that more than half of the former commissioners, and about a third of the former members who had left politics, were working for organisations on the Union's lobby register. Gifts and paid travel from those with business before the member belong to the same family: lawful where they are declared, and sometimes where they are not.",
        y='2012 to 2023', p='Washington and Brussels', ll=[-36, 46], z=2.2, add={'United States': 0, 'Belgium': 0}, pins=pin('Washington', 'Brussels'), arcs=[arc('Washington', 'New York'), arc('Brussels', 'Strasbourg'), arc('Washington', 'Brussels')], pl=['uscongress', 'ep'], ex=[RID['us_stock'], RID['eu_door']],
        src='https://transparency.eu/access-all-areas/',
        m='The United States and Belgium are shaded, with Washington and Brussels labelled as the seats of the two legislatures the slide names. The lines to New York and Strasbourg stand for the markets and the second seat of the European Parliament.')],
    src=[{'t': 'Transparency International EU, Access All Areas (2017)', 'u': 'https://transparency.eu/access-all-areas/'}, {'t': 'V-Dem Institute, the V-Dem Dataset', 'u': VDEM}])
npa = collections.Counter(v[0] for v in S['partic']['v'].values())
hijack = flow('hijack', 6, 'How a Bill Is Hijacked', 'A provision that could not pass alone can be carried through inside something that must pass.',
    "The earlier chapter on time and procedure showed who controls the agenda. This one shows what that control is used for at the level of a single provision. A measure that would fail in an open vote, such as a favour to one company, a rule that weakens an inspection or a payment to one district, does not have to win that vote. It needs a vehicle to travel in, a moment when nobody can stop it and wording that nobody notices. Each of the methods is permitted by the rules of the chamber that uses it, and they are usually combined.",
    'Unpopular provisions pass inside huge or unrelated bills, at the last moment, in obscure wording, or in exchange for spending in members\' districts.',
    [step('The Vehicle: Omnibus Bills, Riders and Shell Bills',
        "An <b>omnibus bill</b> joins many unrelated measures into one text, so that a member must accept all of them or reject all of them. A <b>rider</b> is an unrelated provision attached to a bill that is certain to pass, usually a budget. A <b>shell bill</b> is introduced almost empty and filled with its real content late, after the stage at which committees examine it; in the version called gut-and-amend, a bill that has already cleared most stages has its text removed and replaced. In Indonesia, the Job Creation Law of October 2020 amended 79 existing acts, from labour to environmental law, in a single text of about a thousand pages. In November 2021 the Constitutional Court found the way it had been made unconstitutional and gave the government two years to repair it. The president re-issued it by emergency regulation at the end of 2022. In Canada, the 2012 budget bill known as C-38 amended or repealed roughly 70 acts, among them the rules on environmental assessment, a wage law and the retirement age. Some constitutions limit a bill to a single subject for this reason. The United States Congress has none.",
        y='2012 to 2023', p='Jakarta, Ottawa and Washington', ll=[20, 20], z=1.3, add={'Indonesia': 0, 'Canada': 0, 'United States': 0}, pins=pin('Jakarta', 'Ottawa', 'Washington'), arcs=[arc('Ottawa', 'Washington'), arc('Washington', 'Jakarta')], ex=[RID['id_omnibus'], RID['ca_c38']], pl=['uscongress'],
        src='https://en.wikipedia.org/wiki/2020_Omnibus_Law_on_Job_Creation'),
     step('The Clock and the Fine Print',
        "Timing does the work that argument cannot. A provision inserted hours before the vote cannot be read by the members voting on it. One added in the closed meeting where two chambers reconcile their versions of a bill was never voted on by either. One attached to a bill that must pass before a deadline, such as the day the government runs out of money, forces opponents to choose between swallowing it and being blamed for the shutdown. On 21 December 2020, leaders of the United States Congress released a 5,593-page bill joining pandemic relief to the year's spending and many unrelated measures, and both chambers passed it that night. In India, more than a third of the bills passed by the lower house from 2019 to 2024 had under an hour of discussion. Concealment needs no secrecy when the text is long enough. A provision can be given a title that suggests the opposite of its effect, written as an amendment to a section of another law that the reader would have to look up, or phrased as a limit on spending when its purpose is to stop an agency from enforcing a rule. Everything is published. Very little of it can be found in the time allowed.",
        y='2019 to 2024', p='Washington and New Delhi', ll=[0, 34], z=1.5, add={'United States': 0, 'India': 0}, pins=pin('Washington', 'New Delhi'), arcs=[arc('Washington', 'New Delhi')], pl=['uscongress', 'sansad', 'prs'], ex=[34, 35],
        src='https://www.ksat.com/news/politics/2020/12/22/too-big-to-read-giant-bill-a-leap-of-faith-for-congress/'),
     step('The Trade: Logrolling, Earmarks and Members\' Own Funds',
        f"Support for a provision can also be bought with other provisions. <b>Logrolling</b> is the exchange of votes: one member supports another's measure in return for support for their own, so that two measures pass which a majority wanted neither of. An <b>earmark</b> directs public money to a named project in one member's district, and leaders use earmarks to collect the votes a bill is short of. The wider habit of spending on one's own area at the expense of the whole is called <b>parochialism</b>, or pork. V-Dem's experts judged for 2025 that national spending went mostly or almost entirely to particular groups, parties and constituencies, as opposed to public goods, in {npa[0] + npa[1]} of {sum(npa.values())} countries and territories, and was evenly divided in another {npa[2]}. Some parliaments have made the arrangement permanent by giving every member a fund to spend in the constituency. India created one in 1993, Ghana in 1996 and Kenya in 2003, from where such funds spread across Africa and beyond. Kenya's courts have twice ruled its fund unconstitutional, because it has legislators carrying out spending that they are supposed to oversee. In July 2025 the National Assembly voted to amend the constitution to keep it.",
        y='1993 to 2025', p='New Delhi, Accra, Nairobi and the world', data='partic', pins=pin('New Delhi', 'Accra', 'Nairobi'), arcs=[arc('New Delhi', 'Accra'), arc('Accra', 'Nairobi')], pl=['vdem', 'kena', 'sansad'], ex=[45, RID['cdf_spread']], src=VDEM,
        m="Every country with a score is shaded by whether national spending goes to particular groups and places or to public goods; darker means more particular. New Delhi, Accra and Nairobi are labelled as the capitals of the three funds the text names, in the order they were created. Source: V-Dem Institute, V-Dem Dataset version 16 (2026), expert scores for 2025: v2dlencmps.")],
    src=[{'t': 'Centre for Constitutional Studies, The Omnibus Budget Implementation Bill (2012)', 'u': 'https://www.constitutionalstudies.ca/2012/08/the-omnibus-budget-implementation-bill-balancing-democratic-accountability-with-legislative-efficiency/'}, {'t': 'V-Dem Institute, the V-Dem Dataset', 'u': VDEM}])
ne = collections.Counter(v[0] for v in S['elsys']['v'].values())
voters = flow('voters', 6, 'Choosing the Voters', 'Where seats are won district by district, those who draw the districts can settle the result in advance.',
    "The last of the legal methods reaches back to the start of the chain. An election is supposed to be the point at which voters choose their representatives. But where seats are won one district at a time, the boundaries of the districts decide which votes count toward which seat, and in many systems the boundaries are drawn by the legislators who will run in them. Sitting members also campaign with the resources of the office: staff, mailings and official events paid for by the public, which a challenger does not have.",
    'Where members draw their own districts, the lines can decide the result before the vote, and the office itself is a campaign resource.',
    [step('The Lines Drawn by Those Who Run in Them',
        f"<b>Gerrymandering</b> is drawing district boundaries to produce a result. The party in control packs its opponents' voters into a few districts, which they win by wasteful margins, and spreads the rest thinly across many districts, which they narrowly lose. It matters only where seats are won district by district. In V-Dem's coding of the most recent election in each country, {ne[0]} of {sum(ne.values())} countries and territories elect their lower chamber that way, {ne[2]} use a mixed system and {ne[1]} use proportional representation, where a party's seats follow its share of the vote and the lines matter far less. In the United States the practice is lawful under federal law, since the Supreme Court ruled in 2019 that federal courts could not hear complaints of partisan gerrymandering. The Brennan Center for Justice estimated that the maps used in 2024 gave Republicans about 16 more seats in the House of Representatives than fair maps would have. Republican legislators had drawn 191 of the 435 districts and Democratic legislators 75; both parties did it where they could. The remainder were drawn by commissions, courts or divided governments. A member whose district is safe has one election to fear, which is the party's own selection. That returns the member to the party leaders described earlier in this map.",
        y='2019 to 2024', p='Washington and the world', data='elsys', pins=pin('Washington'), pl=['brennan', 'uscongress', 'vdem'], ex=[RID['us_gerry'], 53], src='https://www.brennancenter.org/our-work/research-reports/how-gerrymandering-tilts-2024-race-house',
        m="Every country with a coded election since 2005 is shaded by how its lower or only chamber is elected. The colours mark kinds of system and are not a scale. District lines matter most in the majoritarian systems. Washington is labelled as the place of the slide's example. Source: V-Dem Institute, V-Dem Dataset version 16 (2026): v2elparlel; the United States figures are from the Brennan Center for Justice.")],
    src=[{'t': 'Brennan Center for Justice, How Gerrymandering Tilts the 2024 Race for the House', 'u': 'https://www.brennancenter.org/our-work/research-reports/how-gerrymandering-tilts-2024-race-house'}])
whole = flow('whole', 7, 'The Complete Machinery', 'The whole chain in one view, from the agreements above the country to the public vote.',
    summary_text.replace("Where these incentives are improperly connected to private benefits, public authority can become a source of personal or political advantage.", "Where these incentives are connected to private benefits, public authority becomes a source of personal or political advantage, much of it within the law: posts for the loyal, payment for the contacts of the office, provisions carried inside bills nobody could read, and districts drawn by those who run in them."),
    'The vote comes last, and the institution that produces it begins much higher up.', [])
whole['out'] = 'The story ends here. The map can be explored freely from here: every organisation, country and documented record can be opened, and the Reference Library gathers the main arguments about these practices.'

D['flows'] = [F[k] for k in ('begin', 'above', 'exec', 'enter', 'whip', 'agenda', 'market', 'shield', 'stage')] + [loyal, profit, hijack, voters, whole]

exec(open(H + '/round4.py', encoding='utf8').read())
exec(open(H + '/round5.py', encoding='utf8').read())
exec(open(H + '/round7.py', encoding='utf8').read())
exec(open(H + '/round8.py', encoding='utf8').read())

# ---------- merge paragraphs; derive each chapter's countries, organisations, records and frame ----------
PK = {p['k']: p for p in D['players']}
REG = {r['k'] for r in D['regions']}
for f in D['flows']:
    if not f.get('keep'): f['sum'] = one(f['sum'], 99999) if f['id'] != 'whole' else one(f['sum'], 900)
    cty, exs, pls, xs, ys = {}, [], [], [], []
    for s in f['steps']:
        if not s.get('keep'): s['t'] = one(s['t'])
        if ' <b>In everyday terms:</b> ' in s['t']:        # round 7: the everyday summary is its own closing paragraph and starts with a capital
            a_, b_ = s['t'].split(' <b>In everyday terms:</b> '); assert '<b>In everyday terms:</b>' not in a_ + b_, s['cap']
            s['t'] = a_ + '<br><br><b>In everyday terms:</b> ' + b_[0].upper() + b_[1:]
        for c, r in s['add'].items(): assert c in CTY, c; cty[c] = r
        for i in s['ex']:
            if i not in exs and D['ex'][i]['status'] != 'listed': exs.append(i)
        for k in s['pl']: assert k in PK, k; pls.append(k) if k not in pls else None
        if not s['w'] and not s['data']: xs += [s['ll'][0]] + [p[0] for p in s['pins']]; ys += [s['ll'][1]] + [p[1] for p in s['pins']]
        if s['data'] and s['m'].startswith('Every country and territory with a score is shaded') and (s['pins'] or s['arcs']) and 'labelled' not in s['m']: s['m'] += ' The labelled points are places the text names.'
    f['cty'] = cty; f['ex'] = exs; f['players'] = pls
    f['regs'] = sorted({CTY[c]['r'] for c in cty if CTY[c]['r'] in REG})
    f['bb'] = [min(xs), min(ys), max(xs), max(ys)] if xs else [-150, -45, 160, 65]
for n, c in CTY.items():
    c['flows'] = [f['id'] for f in D['flows'] if n in f['cty']]
    c['ex'] = [i for i, e in enumerate(D['ex']) if e['c'] == n]
for p in D['players']:
    p['flows'] = [f['id'] for f in D['flows'] if p['k'] in f['players']]
D['storyser'] = sorted({s['data']['k'] for f in D['flows'] for s in f['steps'] if s['data']})
for e in D['essays']:
    e['flows'] = [x for x in e['flows'] if any(f['id'] == x for f in D['flows'])]
    if e['id'] == 'pork': e['flows'] = ['market', 'hijack', 'loyal']
D['meta']['built'] = '2026-12-30'

# ---------- write into the page ----------
html = open(H + '/data/template_round2.html', encoding='utf8').read()
lines = html.split('\n')
di = next(i for i, l in enumerate(lines) if l.startswith('window.LEG_DATA = '))
lines[di] = 'window.LEG_DATA = ' + json.dumps(D, ensure_ascii=False, separators=(',', ':')) + ';'
pi = next(i for i, l in enumerate(lines) if l.startswith('<script>window.PLATE_IMG = "data:image/webp;base64,'))
if os.path.exists(H + '/data/plate.webp'):
    lines[pi] = '<script>window.PLATE_IMG = "data:image/webp;base64,' + base64.b64encode(open(H + '/data/plate.webp', 'rb').read()).decode() + '";</script>'
html = '\n'.join(lines)
def sub(a, b, n=1):
    global html
    assert html.count(a) >= 1, 'not found: ' + a[:80]
    html = html.replace(a, b) if n == 0 else html.replace(a, b, n)
# engine: classes with their own colours; empty class labels are skipped in the key
sub('function binCol(i, ser) { const r = P.seq; if (ser.labs) {', 'function binCol(i, ser) { const r = P.seq; if (ser.cols) return ser.cols[i] || "rgba(0,0,0,0)"; if (ser.labs) {')
# engine: a slide that marks many records shows a count instead of a list, and brings the points in as the slide plays
sub("""const exs = s.ex.map((i) => '<a href="#" data-ex="' + i + '">' + esc(EX[i].n) + '</a>').join(" · ");""",
    """const exShort = s.ex.length > 8 ? s.ex.filter((i) => EX[i].status !== "listed") : s.ex, exMany = s.ex.length - exShort.length;
  const exs = exShort.map((i) => '<a href="#" data-ex="' + i + '">' + esc(EX[i].n) + '</a>').join(" · ") + (exMany ? (exShort.length ? " · " : "") + exMany.toLocaleString("en") + " convictions marked on the map; select a point to read it" : "");""")
sub("""  map.getSource("arcsPast").setData(FC(past)); map.getSource("arcsNow").setData(FC(now)); map.getSource("heads").setData(FC(heads));""",
    """  map.getSource("arcsPast").setData(FC(past)); map.getSource("arcsNow").setData(FC(now)); map.getSource("heads").setData(FC(heads));
  const sx = STORY.steps[k].ex; if (sx.length > 8 && map.getLayer("ex-story")) map.setFilter("ex-story", ["in", ["get", "i"], ["literal", sx.slice(0, Math.max(1, Math.ceil(sx.length * Math.min(1, f))))]]);""")
sub('const STATUS = { ', 'const STATUS = { listed: "Listed in Wikidata", ')
import engine5; html = engine5.apply(html)
html = engine7(html)
import engine8; html = engine8.apply(html)
open(OUT + '.tmp', 'w', encoding='utf8').write(html)
import static3, static5; static3.apply(OUT + '.tmp', D, len(CASES), len(PER)); static5.apply(OUT + '.tmp', D, H); static7(OUT + '.tmp'); engine8.static(OUT + '.tmp', D, len(CASES), len(PER), KINDS8); os.replace(OUT + '.tmp', OUT)
ns_ = sum(len(f['steps']) for f in D['flows'])
print(len(D['parts']), 'parts', len(D['flows']), 'chapters', ns_, 'slides', len(D['players']), 'organisations', len(D['ex']), 'records', len(CASES), 'cases in', len(PER), 'countries')
print('data slides', sum(1 for f in D['flows'] for s in f['steps'] if s['data']), 'static slides (nothing drawn):', [s['cap'] for f in D['flows'] for s in f['steps'] if not (s['data'] or s['add'] or s['arcs'] or s['pins'])])
print('longest slide', max((len(s['t']), s['cap']) for f in D['flows'] for s in f['steps']))
