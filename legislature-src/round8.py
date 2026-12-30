# Round 8 (30 December 2026), exec'd by build.py after round7.py. What was asked for:
# the first chapter covers the whole international machinery (bodies of governments, assemblies of legislators, treaties, the EU);
# a long list of wording changes; the worldwide convictions move to the crime chapter as one survey, with more cases, each at a
# place tied to the member; the district-lines slide joins Profit From the Seat and its chapter goes; the referendum slide joins the
# assemblies below the national level in one chapter on lawmaking outside the national chamber; better maps for three slides;
# the closing chart gets definitions, a ranking of countries and a per-country list. Slides or chapters marked keep=True keep their
# paragraph breaks as written.
FL = {f['id']: f for f in D['flows']}
def cut(s, a, key='t'): rep(s, a, '', key)
R8 = {r['country_text_id']: r for r in csv.DictReader(open(H + '/data/vdem_2025_round8.csv', encoding='utf8'))}
def v8(var, label, labs, invert):
    v = {iso: [int(round(float(r[var]))), 2025] for iso, r in R8.items() if iso not in SKIP5 and r.get(var, '') not in ('', 'NA', 'nan')}
    return {'label': label, 'unit': '', 'breaks': [0.5], 'src': VDEM, 'srcname': 'V-Dem Institute, V-Dem Dataset version 16 (2026), expert scores for 2025: ' + var.replace('_ord', ''),
            'v': v, 'tip': {}, 'none': 'No score for 2025', 'invert': invert, 'labs': labs}
C.update({'Midrand': [28.13, -25.99], 'Cairo': [31.24, 30.04], 'Bogotá': [-74.07, 4.71], 'Guatemala City': [-90.51, 14.63], 'Abuja': [7.49, 9.06], 'Saint Petersburg': [30.32, 59.94],
          'Copenhagen': [12.57, 55.68], 'Arusha': [36.68, -3.37], 'Manama': [50.58, 26.22], 'Amman': [35.93, 31.95], 'New York': [-74.0, 40.71], 'Vienna': [16.37, 48.21]})
for k_, v_ in {'Jakarta': [106.85, -6.21], 'Montevideo': [-56.16, -34.9], 'Strasbourg': [7.75, 48.58], 'Brussels': [4.35, 50.85], 'Geneva': [6.14, 46.2], 'London': [-0.13, 51.5], 'Paris': [2.35, 48.86],
               'Ottawa': [-75.7, 45.42], 'Bangkok': [100.5, 13.75], 'Washington': [-77.04, 38.9]}.items(): C.setdefault(k_, v_)

# =====================================================================================================================
# 1. Above the country: the whole international machinery
# =====================================================================================================================
ab = FL['above']
cut(ab, " Each layer narrows the choices available to the one below it, so the distinction to keep in view throughout is between <b>having a formal power and being in a position to exercise it.</b>", 'sum')
i_ = ab['sum'].index(" The map takes those layers one at a time, from the top down"); assert ab['sum'].endswith("negotiated in its name.")
ab['sum'] = ab['sum'][:i_]
treaty, eu, ipu = ab['steps']

# --- the bodies in which governments bind one another ---
_alias = eval(_re.search(r"ALIAS = (\{.*?\})\n", open(H + '/prep.py', encoding='utf8').read(), _re.S).group(1))
_io = json.load(open(H + '/data/factbook_intorg.json', encoding='utf8')); iov = {}
for path_, (nm_, n_, _ipu) in _io.items():
    nm_ = _alias.get(nm_, nm_)
    if nm_ in CTY and n_ >= 5 and S['system']['v'].get(CTY[nm_]['iso']) is not None: iov[CTY[nm_]['iso']] = [n_, 2025]
S['intorg'] = {'label': 'International organisations the government takes part in', 'unit': '', 'breaks': [40, 55, 70], 'src': 'https://github.com/factbook/factbook.json',
    'srcname': 'CIA World Factbook, "International organization participation" field (open-data mirror, read 30 December 2026)', 'v': iov, 'tip': {}, 'none': 'Not listed', 'invert': False}
_ion = sorted(iov.items(), key=lambda kv: -kv[1][0]); _top = [ISO[k] + ' (' + str(v[0]) + ')' for k, v in _ion[:3]]
_med = sorted(v[0] for v in iov.values())[len(iov) // 2]
print('intorg', len(iov), 'top', _top, 'median', _med, 'bins', [sum(1 for v in iov.values() if v[0] >= b) for b in (40, 55, 70)])
ipu['cap'] = 'International Institutions Without a Parliament Above Them'
ipu['t'] = ("Rules that bind whole countries are written in bodies where governments sit and voters are not represented. The United Nations General Assembly gives each of its 193 member states one vote, cast by a diplomat who follows the instructions of the home government, and its resolutions are recommendations. "
    "The Security Council can issue binding decisions; it has 15 members, and each of the five permanent ones can veto. The 166 members of the World Trade Organization settle the rules of trade by consensus among government delegations. At the International Monetary Fund votes are weighted by what each country pays in, "
    "so that the United States, with 16.49% of the votes, can alone block the major decisions, which need 85%. None of these bodies has an elected chamber. Their delegates are appointed by the <b>executive</b> of each member state, meaning its president or prime minister and the ministers, and they answer to it."
    f"<br><br>A national legislature meets this machinery at two points only. It may be asked to approve a treaty once the text is finished, and it may question its own ministers about what they agreed. The CIA World Factbook lists the international organisations each government takes part in: the count is highest for {_top[0]}, {_top[1]} and {_top[2]}, "
    f"and half of all countries are in {_med} or more. Each is a place where commitments are made in a country's name by officials its voters did not choose for the purpose. "
    "<b>In everyday terms:</b> You can vote out your own parliament. Nobody votes for the bodies in which governments bind one another, and no parliament stands over them.")
ipu.update(y='2025', p='The whole world', ll=[15, 18], z=1.15, add={}, arcs=[], pins=pin('New York', 'Geneva', 'Washington'), pl=[], src='https://www.everycrsreport.com/reports/IF10676.html')
world(ipu, 'intorg', "Every country is shaded by the number of international organisations its government takes part in, as the CIA World Factbook lists them; here darker means more. New York is labelled as the seat of the United Nations, "
    "Geneva as the seat of the World Trade Organization and Washington as the seat of the International Monetary Fund. No lines are drawn. The source for the voting shares at the Fund is the Congressional Research Service.")
ipu['pl'] = [k for k in ipu['pl'] if k != 'vdem']

# --- the assemblies that bring legislatures together ---
EU27 = 'AUT BEL BGR HRV CYP CZE DNK EST FIN FRA DEU GRC HUN IRL ITA LVA LTU LUX MLT NLD POL PRT ROU SVK SVN ESP SWE'.split()
EAC = 'BDI KEN RWA SSD TZA UGA COD SOM'.split()
AU = 'DZA AGO BEN BWA BFA CPV CMR CAF TCD COM COG CIV DJI EGY GNQ ERI SWZ ETH GAB GMB GHA GIN GNB LSO LBR LBY MDG MWI MLI MRT MUS MAR MOZ NAM NER NGA STP SEN SYC SLE ZAF SDN TGO TUN ZMB ZWE'.split()
COE = 'ALB AND ARM AZE BIH GEO ISL LIE MDA MCO MNE MKD NOR SMR SRB CHE TUR UKR GBR'.split()
LATAM = 'ARG BRA PRY URY BOL COL ECU PER CHL GTM SLV HND NIC PAN DOM'.split()
ARAB = 'BHR IRQ JOR KWT LBN OMN PSE QAT SAU SYR ARE YEM'.split()
ASEAN = 'BRN KHM IDN LAO MYS MMR PHL SGP THA VNM TLS'.split()
CIS = 'RUS BLR KAZ KGZ TJK'.split()
rv = {}
for i_ in AU + COE + LATAM + ARAB + ASEAN + CIS: rv[i_] = [2, 2025]
for i_ in EAC: rv[i_] = [1, 2025]
for i_ in EU27: rv[i_] = [0, 2025]
rv = {k: v for k, v in rv.items() if k in ISO}
S['regasm'] = {'label': 'The strongest assembly above the country that the country takes part in', 'unit': '', 'breaks': [0.5], 'src': 'https://en.wikipedia.org/wiki/Inter-parliamentary_institution',
    'srcname': 'Compiled for this map from the membership of each organisation (European Union, East African Community, African Union, Council of Europe, Mercosur, Andean Community, Central American Parliament, Arab League, ASEAN, Commonwealth of Independent States), 2026',
    'v': rv, 'tip': {}, 'none': 'No assembly attached to a regional organisation of states', 'invert': False,
    'labs': ['A directly elected parliament whose vote is needed for most of the union\'s law', 'An assembly whose bills become community law once the heads of state assent', 'An assembly that debates and advises'],
    'cols': ['#c2553d', '#b79a3c', '#4f86b8']}
asm = step('The Assemblies That Bring Legislatures Together',
    "Legislators do meet across borders, in dozens of assemblies, but almost none of these can make a law. The oldest and widest is the Inter-Parliamentary Union, founded in 1889 and based in Geneva, to which 183 national parliaments belong. It gathers information about parliaments, sets standards and defends members under threat, and its resolutions bind nobody. "
    "Most regional organisations of states have added an assembly of their own, usually made up of members sent by the national parliaments: the Parliamentary Assembly of the Council of Europe in Strasbourg, the Pan-African Parliament in Midrand, the Arab Parliament in Cairo, the ASEAN Inter-Parliamentary Assembly in Jakarta, "
    "the Mercosur Parliament in Montevideo, the Andean Parliament in Bogotá, the Central American Parliament in Guatemala City, the Parliament of the West African community ECOWAS in Abuja, and the Interparliamentary Assembly of the Commonwealth of Independent States in Saint Petersburg. Alliances have them as well, among them the NATO Parliamentary Assembly in Brussels "
    "and the Parliamentary Assembly of the Organization for Security and Co-operation in Europe in Copenhagen. Others rest on a shared history or language, like the Commonwealth Parliamentary Association in London and the Assemblée parlementaire de la Francophonie in Paris. These bodies debate, adopt recommendations and observe elections."
    "<br><br>Two go further. The East African Legislative Assembly in Arusha passes bills that become law across the East African Community once every head of state has assented. The European Parliament, elected directly by the citizens of its member states since 1979 and now of 27 countries, is the only one whose vote is needed for most of the law of its union, "
    "and even there, as the last slide of this chapter shows, the text is usually agreed before the vote. Everywhere else governments decide together and the assemblies beside them advise. "
    "<b>In everyday terms:</b> There are many places where members of parliament from different countries meet and talk. There is one, in Europe, that voters elect to make law above the country, and one more, in East Africa, that can pass it.",
    y='1889 to 2026', p='The whole world', data='regasm', src='https://www.ipu.org/about-ipu/members',
    pins=pin('Geneva', 'Strasbourg', 'Brussels', 'London', 'Paris', 'Copenhagen', 'Saint Petersburg', 'Cairo', 'Abuja', 'Arusha', 'Midrand', 'Jakarta', 'Montevideo', 'Bogotá', 'Guatemala City'), pl=['ipu', 'ep'],
    m="Each country is shaded by the strongest assembly above the country that it takes part in through a regional organisation of states. The colours mark kinds and are not a scale. Membership of the parent organisation is used, so a suspended member is still shaded. "
      "The labelled cities are the seats of the assemblies the text names: Geneva (Inter-Parliamentary Union), Strasbourg (European Parliament and the Council of Europe's assembly), Brussels (European Parliament and NATO's assembly), London, Paris, Copenhagen, Saint Petersburg, Cairo, Abuja, Arusha, Midrand, Jakarta, Montevideo, Bogotá and Guatemala City. "
      "Assemblies that are not attached to a regional organisation, such as the Inter-Parliamentary Union and the Commonwealth and Francophone associations, are not shaded, because nearly every parliament belongs to one of them.")
asm['pl'] = [k for k in asm['pl'] if k in {p['k'] for p in D['players']}]

# --- treaties: how the machinery is built ---
rep(treaty, "When governments negotiate an international agreement, called a <b>treaty</b>, they make commitments to one another. The government signs it, and the country is bound once the treaty is <b>ratified</b>, that is, formally approved. Those commitments can concern",
    "All of this machinery is built from treaties. A <b>treaty</b> is a written agreement between states, and each of the bodies on the last two slides rests on one. The making of a treaty follows a fixed course. Diplomats and ministers negotiate the text, usually inside a standing organisation or at a conference called for the purpose, "
    "and they act on instructions from the executive. The government signs it. The country is bound once the treaty is <b>ratified</b>, that is, formally approved at home, and the approval is lodged with a keeper of the treaty, often the Secretary-General of the United Nations, who holds more than 560 such agreements. The commitments can concern")
ab['steps'] = [ipu, asm, treaty, eu]
ab['rec'] = 'Governments make commitments above the country in bodies no voter elects, the assemblies that join legislatures can mostly only advise, and in the European Union most laws are settled in closed trilogues before the public vote.'
ab['src'] = ab.get('src', []) + [{'t': 'Inter-Parliamentary Union, members', 'u': 'https://www.ipu.org/about-ipu/members'}, {'t': 'Congressional Research Service, The International Monetary Fund', 'u': 'https://www.everycrsreport.com/reports/IF10676.html'}]
D['parts'][0]['d'] = 'The bodies in which governments bind one another, the assemblies that bring legislatures together, the treaties a legislature inherits, and the private negotiation behind the law of the European Union.'

# =====================================================================================================================
# 2. The national level: wording
# =====================================================================================================================
na = FL['nation']
rep(na, "Beside the legislature stands the government, which carries the laws out. Two things come first at this level, because everything after them depends on both: the way a country joins its government to its legislature, and the stages a bill passes through on its way to becoming law.",
    "The laws it passes are carried out by the executive: the president or prime minister, the ministers and the departments they run. Many countries call the executive \"the government\". In others, the United States among them, that word means the whole state, the legislature and the courts included, so this map says \"the executive\" wherever the two could be confused.", 'sum')
rep(FL['enter'], "The legislature comes first among the national institutions, since it is the branch that writes the law. But before a representative can vote,", "Before a representative can vote,", 'sum')
cut(FL['enter']['steps'][2], "The same narrowness appears in who the members are. ")
offices = FL['exec']['steps'][0]
rep(offices, "The <b>executive</b>, also called the government or the administration, carries the laws out.",
    "The <b>executive</b> is the branch that carries the laws out. In a parliamentary system it is usually called the government, and in the United States the administration. American usage keeps \"the government\" for all three branches together, the legislature and the courts included.")
rep(offices, "it was the legislature that passed it and usually the executive that wrote it.", "it was the legislature that passed it, and usually the executive, the ministers and their departments, that wrote it.")
FL['exec']['title'] = 'The Executive Beside the Legislature'
FL['exec']['kick'] = 'The executive prepares most legislation, controls information and relies on a majority to pass it.'

# --- the second chamber: a broader slide ---
s1 = FL['second']['steps'][1]
du = collections.Counter(v[0] for v in S['domchm']['v'].values())
s1['t'] = ("A chamber that nobody elected can still decide what becomes law, and it does so in three ways. The first is the veto. V-Dem's experts judged for 2025 that the upper chamber is the stronger of the two in "
    f"{du[3] + du[4]} of the {sum(du.values())} countries and territories with two chambers, and roughly the equal of the lower in {du[2]}. In Bahrain and Jordan the king appoints every member of the upper chamber, and bills must go through it. "
    "The second is a hand in choosing the government. Under Thailand's constitution of 2017, written under military rule, the prime minister was chosen by the 500 elected members and 250 appointed senators sitting together. In May 2023 the party led by Pita Limjaroenrat won the most seats, and on 13 July he fell short in the joint vote: "
    "of the senators, 13 voted for him, 34 against, 159 abstained and 43 were absent. The appointed members did not need to vote against the election result, because staying silent was enough. That power of the senators expired in 2024. "
    "The third is delay and revision, the usual work of appointed chambers in older democracies. Canada's 105 senators are appointed on the prime minister's advice and may sit until the age of 75, and the law lets them reject any bill, though they seldom do."
    "<br><br>Britain shows how long such arrangements last. The House of Lords has about 800 members, none of them elected. Ninety-two seats reserved for hereditary peers, kept as a temporary compromise in 1999, were removed only by an Act that took effect on 29 April 2026. "
    "A chamber that owes its seats to appointment tends to be reformed slowly, because the people who would have to pass the reform include the people who make the appointments. "
    "<b>In everyday terms:</b> An election can be won at the ballot box and still lost in a room of people that, again, nobody voted for.")
s1['keep'] = True; s1['pins'] = pin('Bangkok', 'London', 'Ottawa', 'Manama', 'Amman'); s1['p'] = 'The whole world'
s1['m'] = ("Every country with two chambers is shaded by which chamber the experts judge the stronger; darker means the upper chamber. Countries with one chamber or none are left clear. Bangkok, London, Ottawa, Manama and Amman are labelled as the capitals of the slide's five examples, which are not connected to one another. "
    "Source: V-Dem Institute, V-Dem Dataset version 16 (2026), expert scores for 2025: v2lgdomchm.")

rep(FL['whip']['steps'][2], "opportunities for future advancement, and the party's leaders do the distributing. They influence", "opportunities for future advancement. The party's leaders do the distributing. They influence")
g0 = FL['agenda']['steps'][0]
cut(g0, "A recorded vote allows citizens to see where representatives stood. A proposal that never reaches the chamber produces no equivalent record. ")
rep(g0, "Controlling who may put a bill forward in the first place is another, and it works even earlier.", "Controlling who may put a bill forward in the first place is another.")

# =====================================================================================================================
# 3. What support can buy
# =====================================================================================================================
m0, m1, m2 = FL['market']['steps'][:3]
rep(m0, "It must secure the support of smaller parties,", "Such a government must secure the support of smaller parties,")
a_ = m0['t'].index("India has a name for what parties do about it:"); b_ = m0['t'].index("The practice does not prove that any legislator was bribed.")
m0['t'] = (m0['t'][:a_] + "For example, in India, when a state government faces a confidence vote it might lose, a party gathers its own legislators, moves them by bus or chartered flight to a hotel or resort, often in another state, and keeps them together under a trusted leader until the vote is held. "
    "This is called <b>resort politics</b>. The purpose is to stop the other side from reaching them and to stop them from slipping away. India is the example because its law makes the practice worth the cost. A legislator who changes sides alone loses the seat, but if two-thirds of a party's legislators move together the law treats it as a merger and they keep their seats, "
    "so each side tries to hold, or to carry off, a whole bloc at once. The Deccan Herald traces the practice to Haryana in 1982, when Devi Lal took 48 legislators to a hotel in New Delhi and one escaped down a water pipe. In July 2019 rebel legislators from Karnataka's governing coalition stayed in hotels in Mumbai until the government fell. "
    "In June 2022 Shiv Sena legislators loyal to Eknath Shinde flew from Surat to a hotel in Guwahati, on the far side of the country, and the state government fell within days. " + m0['t'][b_:])
assert len(m0['arcs']) == 6 and len(m0['pins']) == 9
m0['arcs'] = [m0['arcs'][i] for i in (0, 1, 4, 5)]; m0['pins'] = [p for p in m0['pins'] if p[2] not in ('Bhopal', 'Jaipur', 'Jaisalmer')]
rep(m0, "Haryana to New Delhi in 1982, Karnataka to Mumbai in 2019, Madhya Pradesh to Bengaluru in 2020, Jaipur to Jaisalmer in 2020, and Maharashtra to Surat and on to Guwahati in 2022.", "Haryana to New Delhi in 1982, Karnataka to Mumbai in 2019, and Maharashtra to Surat and on to Guwahati in 2022.", 'm')
npa = collections.Counter(v[0] for v in S['partic']['v'].values()); h3 = FL['hijack']['steps'][3]
_links = _re.search(r"V-Dem's experts judged that in 2025 the main parties tied voters to them mostly by handing out goods, cash, jobs or local projects, and not by their policies, in \d+ of \d+ countries and territories\.", m2['t']).group(0)
_partic = _re.search(r"V-Dem's experts judged for 2025 that national spending went mostly or almost entirely to particular groups, parties and constituencies, as opposed to public goods, in \d+ of \d+ countries and territories, and was evenly divided in another \d+\.", h3['t']).group(0)
rep(m2, "Political influence does not always require money to enter a representative's personal bank account. Control over public spending can itself become a valuable political resource.", "Control over public spending can itself be used to buy support.")
rep(m2, "Behind such cases lies a common way of doing politics. " + _links, _partic)
m2['data'] = {'k': 'partic'}
m2['m'] = "Every country with a score is shaded by whether national spending goes to particular groups and places or to public goods; darker means more to particular groups. Brasília, Kampala and Manila are labelled as the places of the slide's three examples, which are not connected to one another. Source: V-Dem Institute, V-Dem Dataset version 16 (2026), expert scores for 2025: v2dlencmps."
rep(h3, _partic, "Earmarks pay because local projects are how parties in much of the world hold their voters. " + _links)
h3['data'] = {'k': 'links'}
h3['m'] = "Every country with a score is shaded by how its main parties tie voters to them, from personal rewards through local projects to policies; darker means more by rewards. New Delhi, Accra and Nairobi are labelled as the capitals of the three funds the text names. They are not connected by any line. Source: V-Dem Institute, V-Dem Dataset version 16 (2026), expert scores for 2025: v2psprlnks."

# =====================================================================================================================
# 4. The chamber polices itself: plainer wording, and the convictions move to the crime chapter
# =====================================================================================================================
sh = FL['shield']; h0, h1, h2, conv = sh['steps']
rep(h0, "The safeguard is only as credible as the process used to distinguish those situations. Both dangers are on the record. The Inter-Parliamentary Union's",
    "Everything therefore depends on who decides, case by case, whether a charge is genuine or an attack on an opponent. Opponents are the usual targets. The Inter-Parliamentary Union's")
cut(h0, " The marked points show the other danger: legislators around the world whose public record lists a conviction for a corruption or financial offence.")
for s_ in (h0, h1):
    s_['ex'] = [i for i in s_['ex'] if i not in CASE_IDX]
    s_['m'] = _re.sub(r" The \d+ marked points are legislators whose Wikidata entry lists a conviction for a corruption or financial offence, drawn around the capital of their country\.", "", s_['m']); assert 'marked points' not in s_['m']
sh['steps'] = [h0, h1, h2]
sh['rec'] = 'Immunity, weak opposition powers and pending criminal cases leave the majority largely in charge of policing itself.'
sh['src'] = [x for x in sh.get('src', []) if 'wikidata' not in x['u']]
D['parts'][4]['d'] = 'Parliamentary immunity, who can investigate the majority, members who keep their seats under investigation, and the courts, auditors, rules and press that watch from outside.'

# =====================================================================================================================
# 5. The public chamber, and lawmaking outside the national chamber
# =====================================================================================================================
st = FL['stage']; direct = st['steps'][4]; assert direct['cap'].startswith('When Voters Legislate'); st['steps'] = st['steps'][:4]
be = FL['below']
be['title'] = 'Lawmaking Outside the National Chamber'
be['kick'] = 'In some countries voters can make law directly, and states, provinces and cities have assemblies of their own.'
be['sum'] = ("<b>Where we are: beside the national chamber, at the two other places where law is made.</b> The national legislature is not the only body that makes law inside a country. In some countries the voters can pass or cancel a law themselves, without the chamber. "
    "And beneath every national parliament sit the assemblies of states, provinces, regions and cities, which pass budgets, zone land, license businesses and run schools and police. Those assemblies are covered by fewer reporters, watched by fewer monitors and contested by fewer candidates, "
    "and everything described in this map happens there too, usually with less notice.")
be['rec'] = 'In a few countries voters can make or cancel a law directly; most countries have elected assemblies below the national level, where family control and uncontested seats are more common still.'
rep(be['steps'][0], "No worldwide count of this kind exists. The reason is itself part of the finding: the level of government that most people deal with is the level that is measured least.", "No worldwide count of this kind exists, because the level of government that most people deal with is the level that is measured least.")
be['steps'] = [direct] + be['steps']
D['parts'][5] = {'t': 'The Public Chamber and Lawmaking Outside It', 'd': 'What the public record shows of a vote, what is said in debate, whose views the members share, how far the public trusts the result, and the law made outside the national chamber, by voters directly and by the assemblies of states and cities.'}

# =====================================================================================================================
# 6. Corruption inside the rules
# =====================================================================================================================
lo = FL['loyal']
rep(lo, "Everything so far has concerned how a law is decided. The chapters that remain concern what the people inside the chain can take from it, and they begin with a distinction. Bribery, theft and fraud",
    "Everything so far has concerned how a law is decided. What remains is what legislators and their parties gain from holding that power. Bribery, theft and fraud", 'sum')
rep(lo['steps'][1], "The damage is to the idea of a law itself. A member who is re-elected for delivering favours has little reason to pass laws that would make the favours unnecessary.",
    "The harm falls on lawmaking, because a member who is re-elected for delivering favours has little reason to pass laws that would make the favours unnecessary.")
pr = FL['profit']; p0, p1, p2 = pr['steps']; assert p0['data']['k'] == 'corrupt'
pr['sum'] = ("<b>Where we are: the last level, still inside the law.</b> A legislator learns things before the public does, knows the people who award contracts and write rules, and will one day need another job. Each of these can be turned into money, and the law on each is written by legislators. "
    "The plainest form is <b>self-dealing</b>: taking part in a decision that benefits one's own holdings, or those of a relative or a future employer. Most parliaments answer it with a register of interests, a form the member fills in, and leave the member free to vote. "
    "The result is a set of practices that are disclosed rather than forbidden, or forbidden in terms narrow enough to step around. The office can also be used to keep the office: where seats are won district by district, sitting members often draw the districts they run in.")
a_, so_ = p1['t'].split(' <b>In everyday terms:</b> ') if ' <b>In everyday terms:</b> ' in p1['t'] else p1['t'].split('<br><br><b>In everyday terms:</b> ')
k_ = so_.index(" The same door opens for money without any call being made."); tail_ = so_[k_:]; so_ = so_[:k_]
p1['t'] = a_.replace('<br><br>', ' ') + tail_ + " <b>In everyday terms:</b> " + so_; p1['keep'] = True
assert p1['t'].count('<br><br>') == 0 and so_.endswith('that is lawful.'), so_
rep(p2, "belong to the same family: lawful where they are declared, and sometimes where they are not.", "are handled the same way: most parliaments allow them so long as they are declared.")
ger = FL['voters']['steps'][0]
a_ = ger['t'].index(" Sitting members also campaign at public expense"); b_ = ger['t'].index("That returns the member to the party leaders described in the chapters on the legislature.") + len("That returns the member to the party leaders described in the chapters on the legislature.")
ger['t'] = ger['t'][:a_] + ger['t'][b_:]; assert 'franking' not in ger['t'] and 'In everyday terms' in ger['t']
pr['steps'] = [p1, p2, ger]
pr['rec'] = 'Members can lawfully be paid for the contacts of the office, trade on what they learn, move on to work for those who lobbied them, and draw the districts they run in.'
pr['kick'] = 'A seat brings information, contacts and influence that can be turned into money, or into a safer seat, much of it lawfully.'
pr['src'] = pr.get('src', []) + FL['voters'].get('src', [])
D['flows'] = [f for f in D['flows'] if f['id'] != 'voters']; FL = {f['id']: f for f in D['flows']}

hj = FL['hijack']
cut(hj, "The earlier chapter on time and procedure showed who controls the agenda. This one shows what that control is used for at the level of a single provision. ", 'sum')
j1, j2 = hj['steps'][1], hj['steps'][2]
rep(j1, "joins many unrelated measures into one text, so that a member must accept", "joins many unrelated measures into one text so that a member must accept")
S['engage'] = v8('v2dlengage_ord', 'When an important change is being considered, how wide and how free is public debate of it?',
    ['Public debate is not allowed', 'Allowed, but the public is unaware or shut out', 'Not repressed, but rare and controlled by elites', 'Encouraged, but confined to a few specialised groups', 'Encouraged, with many groups taking part', 'Common and unconstrained among ordinary people'], True)
S['clearlaw'] = v8('v2cltrnslw_ord', 'Are the laws clear, well publicised, consistent with one another and stable from year to year?',
    ['Almost never: laws are made and enforced arbitrarily', 'Severely limited', 'Somewhat limited', 'Rather strong', 'Very strong'], True)
ne_ = collections.Counter(v[0] for v in S['engage']['v'].values()); nc_ = collections.Counter(v[0] for v in S['clearlaw']['v'].values())
j1['t'] = j1['t'].replace(" <b>In everyday terms:</b> ", f" No one counts omnibus bills across the world. What can be mapped is the thing bundling prevents, which is public argument over each change before it is made. V-Dem's experts judged that in 2025 public debate of important changes was forbidden, closed to all but a few, or rare and controlled in {ne_[0] + ne_[1] + ne_[2]} of {sum(ne_.values())} countries and territories. <b>In everyday terms:</b> ", 1)
assert 'No one counts omnibus bills' in j1['t']
world(j1, 'engage', "Every country with a score is shaded by how wide and how free public debate is when an important change is being considered; darker means less debate. This stands in for a count of omnibus bills, which no worldwide source provides. Jakarta, Ottawa and Washington are labelled as the capitals of the slide's three examples, which are not connected to one another. " + MV('v2dlengage'), p='Jakarta, Ottawa, Washington and the world')
j1['add'] = {}; j1['arcs'] = []
j2['t'] = j2['t'].replace(" <b>In everyday terms:</b> ", f" The result can be measured from the reader's side. V-Dem asks whether a country's laws are clear, well publicised, consistent with one another and stable from year to year. For 2025 its experts found those qualities almost absent, severely limited or somewhat limited in {nc_[0] + nc_[1] + nc_[2]} of {sum(nc_.values())} countries and territories. <b>In everyday terms:</b> ", 1)
assert "from the reader's side" in j2['t']
world(j2, 'clearlaw', "Every country with a score is shaded by whether its laws are clear, well publicised, consistent with one another and stable from year to year; darker means less so. Washington and New Delhi are labelled as the capitals of the slide's two examples, which are not connected to each other. " + MV('v2cltrnslw'), p='Washington, New Delhi and the world')
j2['add'] = {}; j2['arcs'] = []

# =====================================================================================================================
# 7. When it is simply a crime: one worldwide survey of the convictions on record
# =====================================================================================================================
cr = FL['crime']; c0, c1 = cr['steps']
rep(cr, "The practices in the last four chapters are legal or nearly so.", "The practices in the last three chapters are legal or nearly so.", 'sum')
_a, _so = c0['t'].split(' <b>In everyday terms:</b> ')
nco = collections.Counter(v[0] for v in S['corrupt']['v'].values())
c0['t'] = _a + (" <b>In everyday terms:</b> Selling a vote, taking a cut of a contract and pocketing public money are crimes in every country. "
    f"In {nco[0] + nco[1]} countries, the experts who study the parliament think that many or most of its members do such things anyway.")
assert str(nco[0] + nco[1]) + ' of' in _a, (nco, _a[-400:])
c0['ex'] = [i for i in c0['ex'] if i not in CASE_IDX] + [i for i in p0['ex'] if i not in c0['ex']]
c0['m'] = "Every country with a score is shaded by how often members of the legislature abuse their position for financial gain; darker means more often. " + MV('v2lgcrrpt')
_raw = json.load(open(H + '/data/convictions_r8.json', encoding='utf8')); _raw = [r for r in _raw if r['iso'] in ISO]
kd = collections.Counter(r['kind'] for r in _raw); n_wd = sum(1 for r in _raw if r['src'] == 'wd'); n_gt = len(_raw) - n_wd; assert len(_raw) == len(CASES)
_topc = sorted(PER.items(), key=lambda kv: -kv[1]); tn8 = lambda i: f"{'the United States' if ISO[_topc[i][0]] == 'United States' else ISO[_topc[i][0]]} ({_topc[i][1]})"
_i0 = c1['t'].index("GovTrack's Congressional Misconduct Database lists every investigation"); _i1 = c1['t'].index(" That is an extrapolation, not a count")
_us = c1['t'][_i0:_i1].replace("of a member of the United States Congress that its editors can document", "of a member of Congress that its editors can document").replace("If that were true of Congress, the one in 25", "If that were true of Congress, which nobody can check, the one in 25")
assert 'which nobody can check' in _us and 'front' not in _us
c1['cap'] = 'The Convictions on Record, Worldwide'
c1['t'] = (f"No count exists of how often legislators are convicted across the world. The nearest thing is the public record, gathered here in one place. Wikidata, the open database behind Wikipedia, lists {n_wd} people born since 1925 who held a seat in a legislature and were convicted of a corruption or financial offence: "
    f"bribery, fraud, embezzlement, money laundering, tax offences, abuse of office, influence peddling and the like. GovTrack's Congressional Misconduct Database adds {n_gt} members of the United States Congress who were convicted of such an offence, or pleaded guilty to one, since 1950 and are missing from Wikidata's list. "
    f"Together they are {len(_raw)} legislators from {len(PER)} countries, each marked on the map at a place tied to the member. The largest numbers are in {tn8(0)}, {tn8(1)}, {tn8(2)}, {tn8(3)} and {tn8(4)}. The pattern needs careful reading. A country appears often when its courts convict legislators and its press and Wikipedia's editors record it. "
    f"A country with few points may have less corruption, or prosecutors who do not charge members, or immunity that is never lifted, or simply fewer articles in English. India, where 251 sitting members declared a pending criminal case in 2024, has {PER.get('IND', 0)} entries."
    "<br><br>Only one legislature, the United States Congress, has an open and continuous record of its members' misconduct, which is why it alone can be counted in full. " + _us
    + " <b>In everyday terms:</b> Of every 25 or so people ever sent to the United States Congress, one is on record for misconduct, and that is only the ones who were caught. For most other parliaments nobody keeps such a list at all.")
c1['keep'] = True; c1['y'] = '1796 to 2026'; c1['p'] = 'The whole world'
c1['m'] = (f"Countries are shaded by the number of legislators listed; darker means more convictions on record, which is not the same as more corruption. Each of the {len(_raw)} points is one legislator. A point is drawn at the constituency named on the seat where the record gives one ({kd['seat']} of them), "
    f"otherwise in the state or region the seat belongs to ({kd['region']}), otherwise at the member's birthplace ({kd['birth']}), and at a capital only when the record gives nothing nearer ({kd['capital'] + kd['statecap']}). Select a point for the name, the offence listed and the link. "
    "The Wikidata entries were read on 30 December 2026 and do not record appeals. The figures for the United States Congress are from GovTrack's database and cover Congress only.")
c1['pins'] = []
S['convict']['srcname'] = 'Wikidata, property "convicted of", and GovTrack, Congressional Misconduct Database, both read 30 December 2026'
cr['rec'] = 'Legislators are convicted of bribery, fraud and worse in many countries; the one open national record, that of the United States Congress, lists about one member in every 25 to 30 who ever served.'
cr['src'] = cr.get('src', []) + [{'t': 'Wikidata, property "convicted of"', 'u': 'https://www.wikidata.org/wiki/Property:P1399'}]

# =====================================================================================================================
# 8. The closing chapter
# =====================================================================================================================
wh = FL['whole']
cut(wh, " That vote matters. Governments lose votes, representatives rebel, committees uncover wrongdoing and legislatures change laws. But the ability to exercise those powers depends on how the institution is organized and who controls the stages leading to the vote.", 'sum')
rep(wh, " To understand a law, it is not enough to ask who supported it.", "<br><br>To understand a law, it is not enough to ask who supported it.", 'sum')
_w1, _w2 = wh['sum'].split("<br><br>To understand a law"); wh['sum'] = one(_w1, 900) + "<br><br>To understand a law" + _w2.replace('<br><br>', ' '); wh['keep'] = True
assert wh['sum'].count('<br><br>') == 2, wh['sum'].count('<br><br>')
tally = wh['steps'][0]
rep(tally, "That is where the majority of the planet has been: the institution is present and its formal powers are mostly intact, while the conditions for using them are mostly missing.",
    "Most countries are therefore in the same position. The legislature exists and its formal powers are mostly intact, but the conditions for using those powers are mostly missing.")
_a, _so = tally['t'].split(' <b>In everyday terms:</b> '); tally['t'] = _a.rstrip(); tally['keep'] = True
rep(tally, "The chart below places", "The first chart below places")
rep(tally, "are on the weaker side of fewer than a quarter.", "are on the weaker side of fewer than a quarter. The second chart lists every country in that order, and selecting a country, in the list or on the map, opens all of its ratings together.")
DEF8 = {
 'cohes': 'Experts were asked whether it is normal for members to vote with their party on important bills. Counted here: nearly always, or mostly.',
 'reason': 'Whether those in power explain a decision to the public before taking it. Counted here: no reasons, false or illogical ones, or a single simple one.',
 'oppo': 'Whether opposition parties can oversee and investigate the governing party against its wishes. Counted here: never, or only occasionally.',
 'merit': 'How far jobs in the state administration are given for personal and political connections and not for skill. Counted here: about half of them or more.',
 'wealth': 'How far political power follows wealth. Counted here: the wealthy hold a very strong position, a dominant one, or nearly all of it.',
 'comm': 'Whether the lower chamber has permanent committees that shape policy. Counted here: no committees, or committees with little influence.',
 'women': "Women's share of the seats in the lower or only chamber. Counted here: under 30 per cent.",
 'consult': 'How widely those in power consult before an important change. Counted here: no one, a circle of loyalists, or only the ruling party.',
 'theft': 'How often public employees take public funds or resources for themselves or their families. Counted here: about half the time or more.',
 'select': "Who chooses a party's candidates for the legislature. Counted here: the national party leaders, alone or mainly.",
 'regional': 'Whether a regional level of government exists and is elected. Counted here: none, or one whose assembly and executive are not elected.',
 'pubfin': 'Whether public money is available for election campaigns. Counted here: none, or too little to matter, so that parties depend on private donors.',
 'divided': 'Who controls the executive and the legislature. Counted here: one party controls both.',
 'bigparty': 'The share of seats won by the largest party at the latest election. Counted here: half or more.',
 'links': 'How the main parties tie voters to them. Counted here: mainly by goods, cash and jobs for individuals, alone or mixed with local projects.',
 'invest': 'Whether the legislature would investigate the executive and report against it if wrongdoing were suspected. Counted here: unlikely or extremely unlikely.',
 'payroll': 'Whether a sitting member can be a minister at the same time, which gives leaders paid posts to hand to loyal members. Counted here: yes.',
 'propose': 'Whether the head of state or government can propose laws, and whether some subjects are theirs alone. Counted here: some subjects are reserved to them.',
 'partic': 'Whether national spending goes to public goods for everyone or to particular groups, parties and districts. Counted here: half or more to particular groups.',
 'bribe': 'How routinely the president, prime minister or ministers grant favours in return for bribes or kickbacks. Counted here: routinely, or more often than not.',
 'warlaw': "Whether the law requires the lower chamber's approval to declare war. Counted here: it does not.",
 'staff': 'Whether each member of the lower chamber has at least one staff member with policy expertise. Counted here: no.',
 'corrupt': 'How often members of the legislature abuse their position for financial gain. Counted here: most or many members probably do.',
 'court': "How often the highest court simply rules as the government wishes, whatever its own view of the law. Counted here: always or usually.",
 'dissolve': 'Whether the head of state could dissolve the legislature. Counted here: at will, with few restrictions or none.',
 'audit': 'Whether an auditor, prosecutor or ombudsman would investigate the executive and report against it. Counted here: unlikely or extremely unlikely.',
 'client': "V-Dem's index of clientelism, which combines vote buying, spending aimed at particular groups and parties that trade favours for votes. Counted here: 0.5 or more on a scale of 0 to 1.",
 'legcon': "V-Dem's index of how far the legislature and other agencies can question, investigate and check the executive. Counted here: under 0.5 on a scale of 0 to 1.",
 'donate': 'Whether donations to national election campaigns must be disclosed. Counted here: no rules, or rules that are mostly not enforced.',
 'admin': 'Whether public officials apply the law rigorously and impartially. Counted here: the law is weakly respected or not respected, with arbitrary administration widespread.',
 'intro': 'Whether the law lets the lower chamber introduce bills on every subject. Counted here: some subjects are closed to it.',
 'exist': 'Whether there is a legislature and whether its lower chamber is directly elected. Counted here: no chamber, none of it elected, or only part of it.',
 'media': 'How many major print and broadcast outlets routinely criticise the government. Counted here: none, or only marginal ones.',
 'oppaut': 'Whether opposition parties are independent of the ruling regime. Counted here: banned, none independent, or only some.',
 'treaty': "Whether the law requires the legislature's approval to ratify a treaty. Counted here: it does not.",
 'bypass': "Whether laws are in practice passed without the lower chamber's approval. Counted here: routinely or occasionally.",
}
assert set(DEF8) == {k for k, _, _ in TALLY}
_esc = lambda s: s.replace('&', '&amp;').replace('"', '&quot;').replace('<', '&lt;')
NM8 = dict(ISO); NM8.setdefault('PSE', 'Palestine (West Bank)')
LIST8 = sorted(((a, b, iso) for iso, (a, b) in per.items() if b >= 24), key=lambda x: (-x[0] / x[1], -x[0], NM8[x[2]]))
CHART = ('<div class="wc"><div class="wch">Share of countries on the weaker side of each measure</div>'
    + ''.join('<div class="wr%s" tabindex="0" data-tip="%s"><span class="wl">%s</span><span class="wb"><i style="width:%d%%"></i></span><span class="wn">%d of %d</span></div>' % (' maj' if r[0] > .5 else '', _esc(DEF8[r[4]]), r[3], round(100 * r[0]), r[1], r[2]) for r in ROWS)
    + '<div class="wcn">Each bar is one world map from the slides. Bright bars mark the measures on which more than half of the countries are on the weaker side. The line marks half. Hover over a measure, or tap it, for what it counts.</div></div>'
    + '<div class="wc"><div class="wch">Measures on which each country is on the weaker side, most first</div><div class="wcl">'
    + ''.join('<div class="wk"%s><span class="wkn">%d. %s</span><span class="wn">%d of %d</span></div>' % ((' data-cty="%s"' % _esc(ISO[iso])) if iso in ISO else '', i + 1, _esc(NM8[iso]), a, b) for i, (a, b, iso) in enumerate(LIST8))
    + '</div><div class="wcn">Every country and territory with at least 24 of the %d measures. A country is not scored on a measure its sources leave out, so the second number varies. Select a country for the full list of its ratings.</div></div>' % NM)
tally['chart'] = CHART
D['tally'] = [[k, lab, list(weak), DEF8[k]] for k, lab, weak in TALLY]
assert len(LIST8) == len(tv)

# =====================================================================================================================
# 9. Parts, the diagram, and checks
# =====================================================================================================================
for n in D['bev']['nodes']:
    n['f'] = ['profit' if x == 'voters' else x for x in n['f']]
    if n['id'] == 'a4': n['n'] = 'The executive'; n['s'] = 'The president or prime minister and the ministers. They run the state from day to day, write most of the bills, and hand out the posts members want.'
    if n['id'] == 'a15': n['f'] = ['stage']
    if n['n'] == 'Voters and their districts': n['f'] = ['below', 'profit']; n['s'] = 'The people who elect the members and, in some countries, vote on laws directly; and the district lines that decide how much each vote counts.'
D['bev']['tiers'] = [[t[0], 'Below and beside the national chamber' if t[1] == 'Below the national level' else t[1]] for t in D['bev']['tiers']]
D['bev']['titles'] = {f['id']: f['title'] for f in D['flows']}
assert all(x in FL for n in D['bev']['nodes'] for x in n['f'])
D['parts'][6]['d'] = 'The legal and grey-zone practices, from jobs for the loyal to bills written by those they benefit and districts drawn by those who run in them, and then the practices that are crimes everywhere, with the worldwide record of convictions.'
D['parts'][7]['d'] = 'Every level of the chain in one view, and one chart of where most countries stand.'
D['parts'][2]['d'] = D['parts'][2]['d'].replace('How the government supplies', 'How the executive supplies')
for f in D['flows']:
    for s in f['steps']:
        assert s['data'] is None or s['data']['k'] in S, s['cap']

# ---------- the Reference Library ----------
exec(open(H + '/essays8.py', encoding='utf8').read())
assert all(x in FL for e in D['essays'] for x in e['flows'])
KINDS8 = {'wd': n_wd, 'gt': n_gt, 'seat': kd['seat'], 'region': kd['region'], 'birth': kd['birth'], 'capital': kd['capital'] + kd['statecap']}

# ---------- long everyday sentences split in two; small wording repairs ----------
def find8(a):
    hits = [s for f in D['flows'] for s in f['steps'] if _re.search(_re.escape(a).replace('\\ ', '(?: |<br><br>)'), s['t'])]; assert len(hits) == 1, (len(hits), a[:50]); return hits[0]
for a_, b_ in [
 ("the rules your employer follows, and your representative may be allowed only a yes or a no", "the rules your employer follows. Your representative may be allowed only a yes or a no"),
 ("a few members running out the clock, and a law most people oppose can be passed", "a few members running out the clock. A law most people oppose can be passed"),
 ("every member knows that defying that person may cost them the seat and force them to fight a new election, so most of them think twice before doing it.", "every member knows that defying that person may cost them the seat and force them to fight a new election. Most of them think twice before doing it."),
 ("the day before voting to help it, and take a job with it after leaving, and in most parliaments both are allowed", "the day before voting to help it, and take a job with it after leaving. In most parliaments both are allowed"),
 ("may have been written by that company's trade association, and the member whose name is on it", "may have been written by that company's trade association. The member whose name is on it"),
 ("the count is highest for France (96), United States (90) and", "the count is highest for France (96), the United States (90) and"),
]:
    if a_.startswith('the count is highest') and a_ not in ipu['t']: continue
    rep(find8(a_), a_, b_)
rep(ipu, "as the CIA World Factbook lists them; here darker means more.", "as the CIA World Factbook lists them, observer and partner roles included; here darker means more.", 'm')
