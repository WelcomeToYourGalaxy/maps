# Round 5 (28 December 2026). Run by build.py with exec(), after round4.py and before paragraphs are merged.
# What it does: puts the legislature before the executive; lays out the offices and the lawmaking process early;
# tells the reader on every chapter where they are in the whole; adds an everyday "so what" to every slide;
# adds world measures to slides that only showed examples; removes lines the text does not support;
# adds the passages Commander supplied (misconduct database, copied model bills, votes against the district,
# floor-debate claims), the poster items still missing, and a chapter on corruption that is simply illegal.
import csv
R5 = {r['country_text_id']: r for r in csv.DictReader(open(H + '/data/vdem_2025_round5.csv', encoding='utf8'))}
SKIP5 = ('PSG', 'SML', 'ZZB')
def v5(var, label, labs, invert, cols=None, fn=None, srcvar=None, none='No score for 2025', year=2025):
    v = {}
    for iso, r in R5.items():
        if iso in SKIP5 or r.get(var, '') in ('', 'NA', 'nan'): continue
        x = float(r[var]); x = fn(x, r) if fn else int(round(x))
        if x is None: continue
        v[iso] = [x, int(float(r['el_year'])) if year == 'el' and r.get('el_year') else 2025]
    s = {'label': label, 'unit': '', 'breaks': [0.5], 'src': VDEM, 'srcname': 'V-Dem Institute, V-Dem Dataset version 16 (2026), expert scores for 2025: ' + (srcvar or var.replace('_ord', '')),
         'v': v, 'tip': {}, 'none': none, 'invert': invert, 'labs': labs}
    if cols: s['cols'] = cols
    return s
S['hoshog'] = v5('v2exhoshog', 'Is the head of state also the head of government?', ['No: two different people', 'Yes: one person holds both'], False, cols=['#4f86b8', '#c2553d'])
S['intro'] = v5('v2lgintblo', 'By law, may the lower or only chamber introduce bills on every subject?', ['No: some subjects are closed to it', 'Yes'], True)
S['oppaut'] = v5('v2psoppaut_ord', 'Are opposition parties independent of the ruling regime?', ['Opposition parties are not allowed', 'None is independent: chosen or co-opted by the regime', 'At least some are independent', 'Most significant ones are independent', 'All are independent'], True)
S['domchm'] = v5('v2lgdomchm_ord', 'Where there are two chambers, which is the stronger?', ['The lower chamber clearly', 'The lower chamber somewhat', 'Roughly equal', 'The upper chamber somewhat', 'The upper chamber clearly'], False, none='One chamber, none, or no score')
S['payroll'] = v5('v2lgsrvlo', 'In practice, can a member of the lower or only chamber be a minister at the same time?', ['No', 'Yes'], False, fn=lambda x, r: 1 if x > 0 else 0, cols=['#4f86b8', '#c2553d'])
S['pubfin'] = v5('v2elpubfin_ord', 'Is there significant public money for election campaigns?', ['None: parties and candidates must raise it all', 'Little: a minor role', 'Some: its role is unclear', 'A significant role for many parties', 'Funds a large share for nearly all parties'], True)
def _prop(x, r):
    xs = [int(float(r[k])) for k in ('v2exdfpphs_ord', 'v2exdfpphg_ord') if r.get(k, '') not in ('', 'NA', 'nan')]
    return min(xs) if xs else None
S['propose'] = v5('v2exdfpphs_ord', 'Can the head of state or head of government propose laws, and are some subjects theirs alone?', ['Yes, and on some subjects only they may propose', 'Yes, a power shared with the chamber', 'No: neither can propose a law'], True, fn=_prop, srcvar='v2exdfpphs and v2exdfpphg')
for iso, r in R5.items():   # countries where only the head of government is scored
    if iso not in SKIP5 and iso not in S['propose']['v'] and r.get('v2exdfpphg_ord', '') not in ('', 'NA', 'nan'): S['propose']['v'][iso] = [int(float(r['v2exdfpphg_ord'])), 2025]
S['consult'] = v5('v2dlconslt_ord', 'When an important change is being considered, how widely do those in power consult?', ['No one: the leader or a small group decides', 'A narrow circle of loyalists', 'Loyalists and the ruling party\'s own branches', 'Also the leaders of other parties', 'Also selected business, labour and civic groups', 'All parts of politics and society'], True)
def _big(x, r):
    if r.get('v2lgbicam', '') in ('', 'NA', 'nan') or float(r['v2lgbicam']) < 0.5: return None
    return 0 if x >= 66.67 else 1 if x >= 50 else 2
S['bigparty'] = v5('v2ellostsl', 'Share of seats won by the largest party at the latest election to the lower or only chamber', ['Two-thirds or more', 'A majority, under two-thirds', 'Under half'], True, fn=_big, year='el', none='No chamber, or no election recorded since 2010')
S['bigparty']['srcname'] = 'V-Dem Institute, V-Dem Dataset version 16 (2026), latest recorded election from 2010 to 2025: v2ellostsl'
for iso, r in R5.items():
    if iso in S['bigparty']['v']: S['bigparty']['tip'][iso] = f"Largest party: {float(r['v2ellostsl']):.0f}% of seats at the {int(float(r['el_year']))} election"
S['admin'] = v5('v2clrspct_ord', 'Do public officials apply the law rigorously and impartially?', ['The law is not respected; arbitrary administration is rampant', 'Weakly respected; arbitrary administration widespread', 'Modestly respected', 'Mostly respected', 'Fully respected'], True)
S['divided'] = v5('v2psnatpar_ord', 'Who controls the government and the legislature?', ['One coalition of several parties controls both', 'Control is divided between parties', 'One party controls both'], False, cols=['#b79a3c', '#4f86b8', '#c2553d'])
S['bribe'] = v5('v2exbribe_ord', 'How routinely do the president, prime minister or ministers grant favours in return for bribes or kickbacks?', ['Routine and expected', 'More often than not', 'Happens, unpredictably', 'Occasionally, not expected', 'Never or hardly ever'], True)
S['links'] = v5('v2psprlnks_ord', 'How do the main parties tie voters to them?', ['By goods, cash and jobs for individuals', 'A mix of personal rewards and local projects', 'By local projects: wells, roads, markets', 'A mix of local projects and policies', 'By policies and programmes'], True)
S['reason'] = v5('v2dlreason_ord', 'Before a decision, do those in power give the public their reasons?', ['No: they only say what will be done', 'Reasons that are illogical or false', 'A single simple reason', 'Fuller reasoned explanations'], True)
S['theft'] = v5('v2exthftps_ord', 'How often do public employees take public funds or resources for personal or family use?', ['Constantly', 'Often', 'About half the time', 'Occasionally', 'Never or hardly ever'], True)
c5 = lambda k: collections.Counter(v[0] for v in S[k]['v'].values())
t5 = lambda k: len(S[k]['v'])
MV = lambda var: f"Source: V-Dem Institute, V-Dem Dataset version 16 (2026), expert scores for 2025: {var}."
C.update({'Phoenix': [-112.07, 33.45], 'Madison': [-89.38, 43.07], 'Topeka': [-95.68, 39.05], 'Jackson': [-90.18, 32.3], 'Springfield': [-89.65, 39.8], 'Chicago': [-87.63, 41.88], 'Juneau': [-134.42, 58.3], 'Annapolis': [-76.49, 38.98]})

# ---------- records for the supplied passages ----------
R5x = []
def rec5(id, n, c, ll, y, status, d, inside, cite, url, org='', who=''):
    R5x.append({'id': id, 'n': n, 'c': c, 'lat': ll[1], 'lng': ll[0], 'y': y, 'status': status, 'd': d, 'inside': inside, 'cite': cite, 'url': url, 'org': org, 'who': who})
rec5('us_misconduct', 'United States: 515 recorded instances of misconduct by 451 members of Congress since 1796', 'United States', [-77.0, 38.9], 2026, 'study',
    "GovTrack's Congressional Misconduct Database lists investigations, settlements, censures, expulsions, resignations and convictions involving members of Congress. Read on 28 December 2026 it held 515 instances involving 451 people, the earliest from 1796. It tags 116 as bribery and corruption, 127 as other crime, 92 as election and campaign matters, 217 as ethics violations and 37 as sexual harassment or abuse. It includes allegations that were investigated and not upheld.",
    'About one member in every 25 to 30 who ever served appears in the record of misconduct.', "GovTrack.us, Congressional Misconduct Database (open data)", 'https://www.govtrack.us/misconduct', 'uscongress', 'GovTrack.us')
rec5('us_modelbills', 'United States: 10,000 bills copied from model legislation, and 2,100 made law', 'United States', [-112.1, 33.45], 2019, 'reported',
    "A two-year investigation by USA Today, the Arizona Republic and the Center for Public Integrity compared nearly one million bills from all 50 states and Congress with model legislation written by interest groups. It found at least 10,000 bills almost entirely copied from model texts over eight years, of which more than 2,100 were signed into law. The Asbestos Transparency Act, which makes victims seek payment from trusts before suing, was introduced in at least 32 states and became law in 12. The method only caught near-identical wording.",
    'Thousands of bills were written by the groups they benefit and introduced by members as their own.', 'USA Today, the Arizona Republic and the Center for Public Integrity, Copy, Paste, Legislate (2019)',
    'https://publicintegrity.org/state-politics/copy-paste-legislate/you-elected-them-to-write-new-laws-theyre-letting-corporations-do-it-instead', '', 'Center for Public Integrity')
rec5('us_incongruent', "United States: House members vote against their district's majority on one high-profile vote in three", 'United States', [-77.01, 38.888], 2021, 'study',
    "Adam Cayton and Ryan Dawkins matched survey measures of opinion in each House district with roll-call votes from 2008 to 2014. On the high-profile votes where district opinion could be measured, members voted against the majority view in their district about one time in three. The rate was higher for Republicans, who were not punished for it at elections more than Democrats.",
    'On the votes people notice most, a member sides against the district about a third of the time.', 'Cayton and Dawkins, Incongruent Voting or Symbolic Representation?, Perspectives on Politics (2021)',
    'https://cces.gov.harvard.edu/publications/incongruent-voting-or-symbolic-representation-asymmetrical-representation-congress', 'uscongress', '')
rec5('us_debate', 'United States: claims in floor debate were largely substantiated in 11 of 43 debates', 'United States', [-77.008, 38.892], 2006, 'study',
    "Gary Mucciaroni and Paul Quirk examined the factual claims made in 43 House and Senate debates on three bills: welfare reform in 1995 and 1996, repeal of the estate tax in 1999 and 2000, and telecommunications deregulation in 1996. They judged the claims largely substantiated in 11 debates, unsubstantiated in 16, and a mixture of fact and fiction in 16. They concluded that legislators \"mostly rely on half-truths, misleading exaggerations or outright inaccuracies\".",
    'In three quarters of the debates examined, what members told the chamber did not hold up.', 'Mucciaroni and Quirk, Deliberative Choices: Debating Public Policy in Congress (2006), as reported by the Pew Research Center',
    'https://www.pewresearch.org/2006/09/05/how-often-do-members-of-congress-tell-the-truth/', 'uscongress', '')
_r0 = len(D['ex']); D['ex'] += R5x; RID.update({r['id']: _r0 + i for i, r in enumerate(R5x)})

# ---------- glossary: the terms a reader in another country may not know ----------
D['gloss'].update({
 'parliamentary system': 'A system in which the government is chosen by the parliament and must keep the support of a majority there to stay in office. Britain, India, Germany and Japan use it.',
 'presidential system': 'A system in which voters elect a president separately from the legislature, for a fixed term. The president runs the government and cannot be removed by an ordinary vote of the legislature. The United States, Brazil and Nigeria use it.',
 'semi-presidential system': 'A system with both an elected president and a prime minister who needs the support of parliament. France is the best-known example.',
 'representative': 'A person elected to a legislature to act for the voters of a district or a party. Also called a member, a deputy, a legislator, a member of parliament (MP), or in some countries a congressman or congresswoman.',
 'representatives': 'People elected to a legislature to act for the voters of a district or a party. Also called members, deputies, legislators or members of parliament (MPs).',
 'minister': 'A politician who runs one department of the government, such as health or finance. In a parliamentary system most ministers are also members of the parliament.',
 'ministers': 'The politicians who each run one department of the government, such as health or finance. Together they form the cabinet.',
 'cabinet': 'The group of senior ministers, led by the prime minister or president, that decides the government\'s policy.',
 'prime minister': 'The head of the government in a parliamentary system: usually the leader of the party or coalition with a majority in parliament.',
 'head of state': 'The person who formally represents the country: a president or a monarch. In some countries the post is ceremonial; in others the same person also runs the government.',
 'head of government': 'The person who actually runs the government day to day: a prime minister in a parliamentary system, the president in a presidential one.',
 'no-confidence motion': 'A vote in which a parliament declares that it no longer supports the government. If it passes, the government must resign or call an election. It exists in parliamentary systems.',
 'coalition': 'An agreement between two or more parties to govern together because none has a majority alone.',
 'majority': 'More than half of the members. The party or group of parties that holds it can pass laws and, in a parliamentary system, forms the government.',
 'veto': 'The refusal of a president or monarch to sign a bill the legislature has passed, which stops it becoming law unless the legislature can override the refusal, usually by a larger majority.',
 'dissolution': 'Ending a parliament before its term is over, so that a new election must be held.',
 'speaker': 'The member chosen to preside over a chamber: to call on members to speak, apply the rules and announce results.',
 'filibuster': 'Delaying or blocking a vote by keeping the debate going, most famously by speaking for hours.',
 'referendum': 'A vote in which the whole electorate accepts or rejects a law or a proposal directly.',
 'treaty': 'A binding written agreement between countries.',
 'ratify': 'To give a treaty its final formal approval, after which the country is bound by it.',
 'budget': 'The yearly law that sets what the government may raise in taxes and spend.',
 'quorum': 'The smallest number of members who must be present for a chamber to make a valid decision.',
 'roll call': 'A vote in which each member\'s choice is recorded by name.',
 'lobbyist': 'A person paid to persuade legislators or officials on behalf of a company, industry or cause.',
 'lobbyists': 'People paid to persuade legislators or officials on behalf of a company, industry or cause.',
 'constitution': 'The highest law of a country, which sets up its institutions and limits what they may do.',
 'second reading': 'In parliaments on the British pattern, the debate on the main idea of a bill, after which it goes to a committee for detailed examination.',
 'model legislation': 'A complete, ready-to-use bill written by an interest group and offered to legislators to introduce as their own.',
 'incumbent': 'The person who currently holds the seat or office.',
 'kickback': 'A share of a contract\'s value paid back in secret to the official or politician who arranged the contract.',
 'kickbacks': 'Shares of a contract\'s value paid back in secret to the officials or politicians who arranged the contract.',
 'embezzlement': 'Taking money one has been trusted to look after, here public money.',
 'extortion': 'Demanding money or a favour by threatening to use one\'s power against someone.',
 'floor debate': 'The debate held in the full chamber, as opposed to in a committee.',
})

# ---------- the order of the story: the legislature first, the executive after ----------
D['parts'] = [
 {'t': 'The Whole Route, Before We Walk It', 'd': 'The chain of authority from top to bottom, the people and offices involved, the kinds of system, and every stage a bill passes through.'},
 {'t': 'Above the Country', 'd': 'The obligations governments agree with one another, which the legislature inherits.'},
 {'t': 'The Legislature Itself', 'd': 'The branch that writes the law: who gets in, the second chamber, how party leaders keep members in line, and who controls the agenda, the committees and the timetable.'},
 {'t': 'The Executive Beside the Legislature', 'd': 'How the government supplies the chamber with its bills, its information and its majority; how it makes law by decree, forced vote and emergency; and the chambers that cannot refuse at all.'},
 {'t': 'The Member Inside the Machine', 'd': "What a member's support can be exchanged for: coalition deals, cash and a share of public spending."},
 {'t': 'The Institution That Polices Itself', 'd': 'Parliamentary immunity, who can investigate the majority, the worldwide record of convictions, and the courts, auditors, rules and press that watch from outside.'},
 {'t': 'The Public Chamber and What Lies Beside It', 'd': 'What the public record shows of a vote, what is said in debate, whose views the members share, how far the public trusts the result, votes held without the chamber, and the assemblies below the national level.'},
 {'t': 'Corruption, Inside the Rules and Outside Them', 'd': 'The legal and grey-zone practices, from jobs for the loyal to bills written by those they benefit, and then the practices that are crimes everywhere.'},
 {'t': 'The Whole in One View', 'd': 'Every level of the chain, from the agreements above the country to the public vote.'}]
FL = {f['id']: f for f in D['flows']}
for fid, p in {'begin': 0, 'above': 1, 'enter': 2, 'second': 2, 'whip': 2, 'agenda': 2, 'exec': 3, 'rubber': 3, 'market': 4, 'shield': 5, 'watch': 5, 'stage': 6, 'below': 6, 'loyal': 7, 'profit': 7, 'hijack': 7, 'voters': 7, 'whole': 8}.items(): FL[fid]['part'] = p
def S5(fid, i): return FL[fid]['steps'][i]
def world(s, key, m, p=None, keep_pins=True):
    s['data'] = {'k': key}; s['w'] = 0; s['m'] = m
    if p: s['p'] = p
    if 'vdem' not in s['pl']: s['pl'] = s['pl'] + ['vdem']

# ---------- chapter 1: the whole route ----------
b = FL['begin']
b['title'] = 'The Whole Route, from the Top Down'
b['kick'] = 'A law passes through several layers of authority before it reaches a public vote. This map walks through all of them in order.'
b['sum'] = ("The familiar picture of a legislature begins inside the chamber. A representative introduces a bill, other members debate it, and the assembly decides whether it should become law. But this is often the last stage of a much larger process. Before a proposal reaches the chamber, other institutions may already have determined its direction. This map is the big picture of that process, not a collection of incidents. It starts at the top, with agreements made between governments, and works down one level at a time: the legislature, the government beside it, the party, the individual member, the public vote, and finally what the people inside can take for themselves. This first chapter gives the outline and the vocabulary: the chain, the people and offices, the kinds of system, and every stage a bill goes through. The diagram at the left, headed The whole picture, shows every level and marks the one you are reading.")
b['rec'] = 'The story runs top down through every level a law passes: above the country, the legislature, the government, the party, the member, the public vote. This chapter set out the people, the systems and the stages of a bill.'
s0 = b['steps'][0]
s0['t'] = ("A law can pass through several layers of political authority before it reaches a public vote. International agreements may establish obligations that governments are expected to implement. Ministers and government officials may then prepare the domestic legislation. Party leaders decide whether the governing party will support it. Committees and parliamentary officials determine how it will be examined. Individual representatives finally vote on the proposal. Each layer narrows the choices available to the one below it. A representative may technically have the right to vote against a bill while having little ability to change its contents. A parliament may technically have the power to reject an agreement while facing substantial political consequences if it does so. The distinction is between <b>having a formal power and being in a position to exercise it.</b> Those layers, taken together, are the whole of how a law is made, and the chapters that follow take them one at a time, in order, from the top down. "
    "<b>In everyday terms:</b> by the time you hear that your parliament is voting on something, most of what the law will say has usually been settled by people you did not elect to settle it.")
sy = S['system']['v']; ns5 = lambda c: sum(1 for v in sy.values() if v[0] == c)
hh = c5('hoshog')
who = step('The People and the Offices',
    f"The words differ from country to country, so here they are once. A <b>legislature</b> is the body that passes a country's laws; it is called a parliament, a congress, a national assembly or a diet. It meets in one or two <b>chambers</b>, or houses. Its <b>members</b> are also called representatives, deputies, legislators, members of parliament (MPs), senators or congressmen and congresswomen. Most are elected from a <b>district</b> or constituency, or from a list of names put forward by a party. A <b>party</b> is an organisation that puts up candidates under one name and programme. The party or parties with more than half the seats are the <b>majority</b>; the rest are the <b>opposition</b>. A <b>speaker</b> or president of the chamber chairs the sittings, <b>committees</b> of a few members examine bills in detail, and <b>whips</b> are party officers who make sure members vote as their leaders decided."
    f"<br><br>The <b>executive</b>, also called the government or the administration, carries the laws out. Its chief is the <b>head of government</b>: a prime minister or a president. The <b>ministers</b>, called secretaries in the United States, each run a department, and together they form the <b>cabinet</b>. The <b>head of state</b> represents the country and signs its laws; this may be a monarch or a president with few powers, or the same person who runs the government. V-Dem records that in 2025 one person held both posts in {hh[1]} of {t5('hoshog')} countries and territories, and two different people in {hh[0]}. The <b>courts</b> decide what the laws mean and, in most countries, whether a law breaks the constitution. <b>In everyday terms:</b> when the news says the government passed a law, it was the legislature that passed it and usually the executive that wrote it, and keeping those two apart is the first step to seeing who decided what.",
    y='2025', data='hoshog', pl=['vdem'], src=VDEM,
    m="Every country with a figure is shaded by whether one person is both head of state and head of government, or two people hold the posts. The colours mark kinds and are not a scale. Select any country to read how its own legislature is built and how it works. " + MV('v2exhoshog'))
s1 = b['steps'][1]
s1['t'] = (f"The chain of authority does not look the same everywhere, because countries join the government to the legislature in different ways. In a <b>parliamentary system</b> the government is chosen by the legislature and stays in office only while a majority there supports it, so the people who lead the government also lead the majority. The legislature can remove it by passing a <b>no-confidence motion</b>, a vote declaring that the government has lost its support. In a <b>presidential system</b> the president is elected separately for a fixed term and does not need the legislature's confidence, so the two can be controlled by different parties. A <b>semi-presidential system</b> has both an elected president and a prime minister who answers to the legislature. The CIA World Factbook describes {ns5(0) + ns5(1)} countries as parliamentary ({ns5(0)} constitutional monarchies and {ns5(1)} republics), {ns5(3)} as presidential republics and {ns5(2)} as semi-presidential. It lists {ns5(4)} as communist party-led states, {ns5(5)} as absolute monarchies or theocracies and {ns5(6)} as under military or transitional rule."
    "<br><br>The label says where the pressure on a member comes from. In a parliamentary system a member of the majority who votes against the government risks bringing it down, so party discipline is tight. In a presidential system the member cannot remove the president by a vote, and the struggle moves to the agenda, the budget and the president's own powers of decree and veto. The label does not say how much the legislature decides in practice: several countries shaded as republics here have chambers that never refuse the government. <b>Select any country on the map</b> to read how its own legislature is built, how its members are chosen and what it can and cannot do, with a list of the people who sit in it. <b>In everyday terms:</b> the kind of system tells you whom to blame. Where the government sits inside the parliament, a law you dislike belongs to the governing party as a whole; where president and congress are elected apart, each can point at the other.")
s1['m'] = "Every independent country is shaded by the type the CIA World Factbook gives it, grouped into the seven classes in the key. The Factbook's own wording appears when you hover over a country. Select a country to open a description of its legislature and a list of its members. The Factbook describes the system on paper, so a country under one-man rule can still appear as a republic."
ib = c5('intro')
proc = step('How a Bill Becomes a Law: Every Stage in Order',
    f"The details vary, but nearly every legislature sends a proposed law, called a <b>bill</b>, through the same stages. <b>1. Drafting.</b> Someone writes the text: usually a government department, sometimes a member, a committee or an outside group. <b>2. Introduction.</b> A minister or member formally presents the bill to the chamber, often called the first reading. <b>3. Scheduling.</b> The chamber's leaders decide whether and when it will be taken up. <b>4. Committee.</b> A small group of members examines it, hears witnesses and proposes changes, called <b>amendments</b>. <b>5. Debate.</b> In the full chamber, known as the floor, members take turns to make speeches for or against the bill and its amendments, under rules that fix who may speak and for how long. <b>6. The vote.</b> Members vote on each amendment and then on the whole bill, by voice, by show of hands, or by a recorded vote that lists each name."
    f"<br><br><b>7. The second chamber.</b> Where there are two houses the bill repeats the stages in the other one, and differences between the two versions must be settled. <b>8. Signature.</b> The head of state signs the bill into law or, in many countries, may refuse, which is a <b>veto</b>. <b>9. Rules.</b> Ministers and officials write the detailed regulations that put the law into practice. <b>10. Review.</b> Courts may later strike the law down, and auditors report on how the money was spent. Even the first stage is not open to all: V-Dem records that in 2025 there were subjects on which the lower chamber could not by law introduce a bill at all in {ib[0]} of {t5('intro')} countries and territories with a chamber. Each later chapter of this map takes one or more of these stages and shows who controls it. <b>In everyday terms:</b> the vote you see reported is stage six of ten. The other nine are where a bill is written, delayed, rewritten or quietly dropped, and they are far less visible.",
    y='2025', data='intro', pl=['vdem'], src=VDEM,
    m="Every country with a chamber is shaded by whether the law lets the lower or only chamber introduce bills on every subject; darker means some subjects are closed to it. " + MV('v2lgintblo'))
b['steps'] = [s0, who, s1, proc]

# ---------- above the country ----------
a = FL['above']
a['sum'] = "<b>Where we are: the top level, above any single country.</b> " + a['sum']
a['steps'][0]['t'] += " <b>In everyday terms:</b> a trade deal can change the price of your food or the rules your employer follows, and your representative may be allowed only a yes or a no on a text that can no longer be changed."
a['steps'][0]['t'] = a['steps'][0]['t'].replace('When governments negotiate an international agreement, they make commitments to one another.', 'When governments negotiate an international agreement, called a <b>treaty</b>, they make commitments to one another. The government signs it, and the country is bound once the treaty is <b>ratified</b>, that is, formally approved.')
a['steps'][1]['t'] += " <b>In everyday terms:</b> a rule that applies in 27 countries can be finished in a meeting room with no public record, and the vote you can watch happens after the deal is done."
a['steps'][2]['t'] += " <b>In everyday terms:</b> you can vote out your own parliament, but nobody votes for the bodies in which governments bind one another, and no parliament stands over them."

# ---------- who gets in ----------
e = FL['enter']
e['sum'] = ("<b>Where we are: the second level, the national legislature itself, beginning at its door.</b> Having descended from international authority, we arrive at the national level, and first at the legislature, since it is the branch that writes the law. But before a representative can vote, sit on a committee or question a minister, that representative must first obtain a place in the institution. In much of the world, political parties control access to that place. The electoral ballot is therefore only the final stage of a selection process that begins elsewhere.")
e['steps'][0]['t'] += " <b>In everyday terms:</b> on election day you choose from a menu, and the menu was written by a few people at party headquarters whose names you will probably never know."
e['steps'][1]['t'] += " <b>In everyday terms:</b> in such places the surest way into parliament is to be born into it, and the family seat passes on much as a family business would."
e['steps'][2]['t'] += " <b>In everyday terms:</b> the people who set the rules on rent, wages and childcare are mostly people who do not struggle with rent, wages or childcare."

# ---------- the second chamber ----------
sc = FL['second']
sc['sum'] = "<b>Where we are: still inside the legislature, at its second house.</b> " + sc['sum'].replace('Almost everything said so far concerns', 'Most of what this map says about members concerns')
sc['steps'][0]['t'] += " <b>In everyday terms:</b> a law your elected house passed can be stopped or rewritten by a house you had no vote for."
dm = c5('domchm')
x = sc['steps'][1]; x['arcs'] = []
x['t'] = x['t'].replace("A chamber that owes its seats to appointment", f"V-Dem's experts judged for 2025 that the upper chamber is the stronger of the two in {dm[3] + dm[4]} of the {t5('domchm')} countries and territories with two chambers and roughly the equal of the lower in {dm[2]}. A chamber that owes its seats to appointment") + " <b>In everyday terms:</b> an election can be won at the ballot box and still lost in a room of people nobody voted for."
world(x, 'domchm', "Every country with two chambers is shaded by which chamber the experts judge the stronger; darker means the upper chamber. Countries with one chamber or none are left clear. Bangkok and London are labelled as the places of the slide's two examples, which are not connected to each other. " + MV('v2lgdomchm'), 'Bangkok, London and the world')

# ---------- the party above the member: the cohesion slide arrives here ----------
w = FL['whip']
coh = FL['exec']['steps'].pop(0)
coh['t'] += " <b>In everyday terms:</b> watching the debate tells you little about why your representative voted as they did. In most countries the answer is that the party had already decided."
w['sum'] = "<b>Where we are: inside the legislature, at the level of the party.</b> " + w['sum']
w0, w1, w2 = w['steps']
w0['t'] += " <b>In everyday terms:</b> where such a law applies, the person you elected can lose the seat for voting the way you asked instead of the way the party ordered."
pr = c5('payroll')
w1['arcs'] = []
w1['t'] = ("A constitution does not need to punish dissent for party leadership to possess substantial authority. The internal hierarchy of a legislature distributes more than titles. It distributes access to committees, authority over legislation, public visibility and opportunities for future advancement, and the party's leaders do the distributing. They influence committee assignments, spokesperson roles, promotions and future nominations. A representative who repeatedly opposes leadership may remain legally entitled to vote while losing opportunities to influence anything else. The largest prize is a post in the government itself. "
    f"V-Dem records that in 2025 a member of the lower chamber could in practice serve as a minister at the same time in {pr[1]} of {t5('payroll')} countries and territories with a chamber. In each of them the leader has dozens of paid government posts to give to members who stay loyal and to withhold from those who do not. "
    "Party whips coordinate votes and communicate the party's position. They can persuade, negotiate and apply pressure. Their effectiveness depends partly on the fact that political careers are built through relationships with colleagues and access to institutional responsibilities. In Australia in June 2024, Senator Fatima Payman voted against her party's position on recognising a Palestinian state. No law took her seat. The prime minister suspended her from the party's caucus, the caucus endorsed the suspension, and she left the party. In Britain, a former whip told the BBC in 1995 that members in trouble over debt or scandal came to the whips for help, and that helping them stored up obligations; later whips disputed that account. The consequences of disobedience are therefore not limited to a single vote. They can extend to the representative's future place in the political organization. A formal right to dissent is important. But it does not answer a separate question: what does the institution reward people for doing with that right? "
    "<b>In everyday terms:</b> it works like any workplace where the boss controls every promotion. Nobody has to be threatened. People who want a career learn what not to say.")
world(w1, 'payroll', "Every country with a chamber is shaded by whether its members can in practice be ministers at the same time, which is the largest reward a party leader can hand a loyal member. The colours mark the two answers and are not a scale. Canberra and London are labelled as the places of the slide's two examples, which are not connected to each other. No worldwide count exists of members who lost posts for dissent. " + MV('v2lgsrvlo'), 'Canberra, London and the world')
pf = c5('pubfin')
w2['t'] = ("Advancement inside the chamber can also have a price in money. In the United States House of Representatives, both major parties set fundraising expectations for members: sums each member is expected to raise for the party, known as dues. Those expectations can be particularly high for people holding influential positions. An internal Democratic Party document obtained by reporters in 2019 set a two-year fundraising target of $1.8 million for chairs of the most powerful committees. Research by Issue One has documented similar fundraising expectations across both major parties. This does not mean a member purchases a committee chair. Several factors influence assignments, including seniority, expertise and relationships. It does mean that fundraising ability can become one of the qualities a party values when deciding who receives legislative authority. "
    f"No one has counted which of the world's parties set such targets. What can be mapped is where the pressure to raise private money is greatest. V-Dem's experts found for 2025 that no public money was available for election campaigns in {pf[0]} of {t5('pubfin')} countries and territories, and that it played only a minor role in another {pf[1]}; in those places a party, and the members who want to rise in it, must find the money from private donors. The connection between campaign finance and parliamentary power is direct: raising money for the party can affect what a representative is able to do inside the institution after the election. "
    "<b>In everyday terms:</b> the member with the most say over a law may have earned that say by raising the most money, and the people who gave it will expect their calls returned.")
world(w2, 'pubfin', "Every country with a score is shaded by how much public money is available for election campaigns; darker means less, so that parties and members depend more on what they can raise. This stands in for fundraising targets, which have been documented only in the United States. Washington is labelled as the place of the slide's example. " + MV('v2elpubfin'), 'Washington and the world')
w['steps'] = [coh, w0, w1, w2]
w['rec'] = 'Members vote with their party in most countries; party rules, and in some countries the constitution, tie a member\'s seat and career to obeying the party.'

# ---------- agenda ----------
g = FL['agenda']
g['sum'] = "<b>Where we are: inside the legislature, at the level of procedure, stages three to five of a bill's life.</b> " + g['sum']
g0, g1, g2, g3, g4_ = g['steps']
pp = c5('propose')
g0['t'] = (g0['t'].replace("The authority to schedule legislation is called <b>agenda control</b>.", "Before a bill can be debated it must be put on the chamber's timetable, and in most legislatures that is decided by the speaker, the majority's leaders or the government, not by a vote of the members. The authority to schedule legislation is called <b>agenda control</b>.")
    .replace("The most effective way to defeat a proposal is sometimes not to argue against it, but to prevent the institution from deciding it at all.",
     f"The same power exists at the stage before scheduling, in who may put a bill forward at all. V-Dem's experts judged for 2025 that the head of state or government could propose laws on every subject and had some subjects reserved to them alone in {pp[0]} of {t5('propose')} countries and territories. The most effective way to defeat a proposal is sometimes not to argue against it, but to prevent the institution from deciding it at all. The consequences are easy to miss because they leave nothing behind. A measure that most members, and most voters, would support can fail without anyone having voted against it. No member has to explain a vote, no journalist has a result to report, and at the next election there is nothing on the record to hold against anyone.")
    + " <b>In everyday terms:</b> if a change you want never comes up for a vote, it was probably not forgotten. Someone with the power to schedule it chose not to, and that choice is one you cannot look up.")
world(g0, 'propose', "Every country with a score is shaded by whether the head of state or head of government can propose laws, and whether some subjects are reserved to them alone; darker means more control by the executive over what is put forward. Washington is labelled as the place of the slide's example. No worldwide measure exists of who schedules votes inside each chamber. " + MV('v2exdfpphs and v2exdfpphg'), 'Washington and the world')
g1['t'] += " <b>In everyday terms:</b> the fate of a bill you care about may rest with one committee chair, a person most of the country did not vote for and could not name."
cn = c5('consult')
g2['arcs'] = []
g2['t'] = g2['t'].replace("A short debate does not establish", f"The habit is wider than two countries. V-Dem's experts judged that in 2025, when an important change was being considered, those in power consulted no one or only a narrow circle of loyalists in {cn[0] + cn[1]} of {t5('consult')} countries and territories. A short debate does not establish") + " <b>In everyday terms:</b> it is like being handed a contract hundreds of pages long and told to sign by tonight. You can sign or refuse, but you cannot find out what you are agreeing to."
world(g2, 'consult', "Every country with a score is shaded by how widely those in power consult before an important change; darker means a narrower circle. Washington and New Delhi are labelled as the places of the slide's two examples, which are not connected to each other. " + MV('v2dlconslt'), 'Washington, New Delhi and the world')
bp = c5('bigparty')
g3['arcs'] = []
g3['t'] = (g3['t'].replace("The best known is the <b>filibuster</b>: speaking for so long that the vote cannot be held.", "To see how, recall the debate stage. Before a vote, members are called on one after another to make speeches about the bill, and the vote cannot begin until the debate has been closed. In some chambers there is no limit on how long a member may speak or how many may do so. The best known form of obstruction, the <b>filibuster</b>, uses this: members keep the debate going, by speaking for hours or merely by refusing to let it be closed, so that the vote is never reached.")
    .replace("Obstruction is the minority's answer", f"Such weapons exist only where the majority is small enough to need the minority. At the most recent election V-Dem records, the largest party held two-thirds or more of the seats in {bp[0]} of {t5('bigparty')} countries and territories with a chamber, enough in most systems to change the rules at will. Obstruction is the minority's answer")
    + " <b>In everyday terms:</b> a law most people want can be stopped by a few members running out the clock, and a law most people oppose can be passed once the majority changes the rule that allowed the delay.")
world(g3, 'bigparty', "Every country with a chamber is shaded by the share of seats the largest party won at the most recent election V-Dem records between 2010 and 2025; darker means a larger share, and so a minority with fewer means of resisting. Hover over a country for the figure and the year. Washington, Seoul, Reykjavík and Paris are labelled as the places of the slide's examples, which are not connected to one another. " + MV('v2ellostsl').replace('expert scores for 2025', 'election figures'), 'Washington, Seoul, Reykjavík, Paris and the world')
ad = c5('admin')
g4_['t'] = g4_['t'].replace("This delegation is necessary", f"How faithfully such rules are then applied is a further question. V-Dem's experts judged that in 2025 the law was not respected or only weakly respected by public officials, with arbitrary or biased administration widespread, in {ad[0] + ad[1]} of {t5('admin')} countries and territories. This delegation is necessary") + " <b>In everyday terms:</b> whether you qualify for a benefit, a permit or a refund is often decided by a rule that no member of parliament ever voted on."
world(g4_, 'admin', "Every country with a score is shaded by how rigorously and impartially public officials apply the law; darker means less. This measures what happens to a law after it is passed, and stands in for a count of rules made by ministers, which no worldwide source provides. London is labelled as the place of the slide's example. " + MV('v2clrspct'), 'London and the world')

# ---------- the executive, now after the legislature ----------
x = FL['exec']
x['title'] = 'The Government Beside the Legislature'
x['sum'] = ("<b>Where we are: the third level, the executive, the branch that stands beside the legislature and leans on it.</b> The legislature writes the law, but it does not work alone. In many countries the executive, meaning the president or prime minister and the ministers, does not merely administer laws made by the legislature. It prepares most of the legislation, controls important information and relies on a parliamentary majority to secure approval. This creates an institutional relationship that is easily misunderstood. The legislature is supposed to supervise the government, but the government may also be the institution that supplies the legislature with its work, its information and its governing majority.")
x['kick'] = 'The government prepares most legislation, controls information and relies on a majority to pass it.'
x['rec'] = 'The government supplies the chamber with its bills, information and majority, can make law by decree, forced vote or emergency, and in many countries can dissolve the chamber or go to war without it.'
xs = x['steps']
SO = {
 'Who Supplies the Legislature with Its Decisions?': "it is like checking a builder's work using only the builder's own report. Members without staff of their own must take the government's word for what a bill does.",
 'The Majority That Supervises Its Own Government': "the people with the power to investigate a scandal are often the colleagues of the people who caused it, and their own jobs depend on the same government surviving.",
 'Making Law Without the Ordinary Process': "a rule can start applying to you on the day the president signs it, with no debate and no vote, and stay in force unless parliament manages to organise itself to cancel it.",
 'Making Resistance More Costly Than Approval': "a member who thinks a law is bad may still let it pass, because the only way to stop it is to bring down the whole government and face an election.",
 'The Power to Send the Chamber Home': "members who can be sent home to face the voters at any moment are slow to cross the person who can send them.",
 'War, Emergencies and Secrets': "the decisions that can cost the most lives and freedoms, going to war, declaring an emergency, deciding whom to watch, are the ones on which your representatives are told the least.",
}
for s in xs:
    if s['cap'] in SO: s['t'] += " <b>In everyday terms:</b> " + SO[s['cap']]
for s in xs:
    if s['cap'] == 'Making Law Without the Ordinary Process':
        s['t'] = s['t'].replace('Governments in many countries possess powers to issue decrees or orders', 'Governments in many countries possess powers to issue <b>decrees</b>: orders signed by the president or the cabinet')
    if s['cap'] == 'Making Resistance More Costly Than Approval':
        s['arcs'] = []; s['m'] = s['m'].replace("the places of the slide's two examples", "the places of the slide's two examples, which are not connected to each other")
        s['t'] = s['t'].replace('through a successful no-confidence motion', 'through a successful no-confidence motion, the vote by which a parliament withdraws its support and forces the government to resign')
    if s['cap'] == 'War, Emergencies and Secrets':
        s['arcs'] = []; s['m'] = s['m'].replace(' The line', ' (The line').split(' (The line')[0]
rb = FL['rubber']
rb['sum'] = "<b>Where we are: still at the level of the executive, at its extreme.</b> " + rb['sum'].replace('control of who enters, of what is voted on and of how members vote, carried to their end point', 'control of who enters, of what is voted on and of how members vote, carried to their end point')
r0, r1 = rb['steps']
r0['t'] = r0['t'].replace("Where the ruler appoints the members, the questions the rest of this map asks, who chose the candidate and whom the member obeys, have a single answer.", "Where the ruler appoints the members, the questions asked in the earlier chapters, who chose the candidate and whom the member obeys, have a single answer.") + " <b>In everyday terms:</b> hundreds of millions of people live under laws that no one they voted for ever had the chance to refuse."
oa = c5('oppaut')
r1['arcs'] = []
r1['t'] = r1['t'].replace("These chambers still do work.", f"The pattern reaches well beyond these two. V-Dem's experts judged that in 2025 opposition parties were banned in {oa[0]} of {t5('oppaut')} countries and territories and that none was independent of the regime in another {oa[1]}. These chambers still do work.") + " <b>In everyday terms:</b> a parliament that always says yes is a stage set. It is there so that decisions made elsewhere can be announced as the will of the people."
world(r1, 'oppaut', "Every country with a score is shaded by whether its opposition parties are independent of the ruling regime; darker means less independent, down to no opposition allowed. Beijing and Moscow are labelled as the places of the slide's two examples, which are not connected to each other. " + MV('v2psoppaut'), 'Beijing, Moscow and the world')

# ---------- what support can buy ----------
mk = FL['market']
mk['sum'] = "<b>Where we are: the fourth level, the individual member, and what that member's vote can be traded for.</b> " + mk['sum']
m0, m1, m2 = mk['steps']
dv = c5('divided')
m0['t'] = m0['t'].replace("A government that lacks a majority cannot govern alone.", f"A government that lacks a majority cannot govern alone, and many do lack one. V-Dem records that in 2025 a single party controlled both the government and the legislature in {dv[2]} of {t5('divided')} countries and territories, a coalition of several parties controlled both in {dv[0]}, and control was divided in {dv[1]}.") + " <b>In everyday terms:</b> when a government hangs on two or three votes, those members can name their price, and parties guard them like valuables because they are."
m0['m'] += " The world behind is shaded by who controls the government and the legislature: one party, a coalition, or divided between parties. " + MV('v2psnatpar')
m0['data'] = {'k': 'divided'}; m0['w'] = 0; m0['pl'] = m0['pl'] + ['vdem']; m0['p'] = 'India and the world'
br = c5('bribe')
m1['arcs'] = []
m1['t'] = m1['t'].replace("These cases expose the most direct form", f"V-Dem's experts judged that in 2025 it was routine, or happened more often than not, for presidents, prime ministers and ministers to grant favours in return for bribes or kickbacks in {br[0] + br[1]} of {t5('bribe')} countries and territories. These cases expose the most direct form") + " <b>In everyday terms:</b> a law can pass because someone was paid, and the people who voted for those members will never be told that the vote was bought."
world(m1, 'bribe', "Every country with a score is shaded by how routinely the head of state, head of government and ministers trade favours for bribes or kickbacks; darker means more routinely. Lima and Brasília are labelled as the places of the slide's two examples, which are not connected to each other. " + MV('v2exbribe'), 'Lima, Brasília and the world')
lk = c5('links')
m2['arcs'] = []
m2['t'] = m2['t'].replace("The examples require different conclusions.", f"Behind such cases lies a common way of doing politics. V-Dem's experts judged that in 2025 the main parties tied voters to them mostly by handing out goods, cash, jobs or local projects, and not by their policies, in {lk[0] + lk[1] + lk[2]} of {t5('links')} countries and territories. The examples require different conclusions.") + " <b>In everyday terms:</b> the new road or clinic in one district may be the price of that member's vote on something else entirely, paid with everyone's taxes."
world(m2, 'links', "Every country with a score is shaded by how its main parties tie voters to them, from personal rewards through local projects to policies; darker means more by rewards. Brasília, Kampala and Manila are labelled as the places of the slide's three examples, which are not connected to one another. " + MV('v2psprlnks'), 'Brasília, Kampala, Manila and the world')

# ---------- protection and accountability; the watchers ----------
sh = FL['shield']
sh['sum'] = "<b>Where we are: the fifth level, the checks on the member, beginning with the ones the chamber runs itself.</b> " + sh['sum']
SO2 = {
 'The Purpose of Parliamentary Immunity': "the same rule that stops a government jailing its critics can stop a prosecutor reaching a member who took a bribe, and the member's own colleagues decide which case is which.",
 'Who Can Investigate Against the Majority?': "if only the winning side can order an inquiry, the inquiries that matter most, into the winning side, tend not to happen.",
 'The Representative Who Can Survive an Investigation': "a criminal charge that would cost most people their job does not cost a politician the seat, and the trial can outlast several elections.",
 'The Convictions on Record, Worldwide': "a clean record can mean an honest parliament. It can also mean a country where nobody is able to charge a member.",
 'The Court That Can Strike Down a Law': "a court can protect you from an unjust law only if the judges are free to rule against the people who appointed them.",
 'Auditors, Ombudsmen and the Power of the Purse': "your taxes are spent under a budget most members never had time to read, and checked afterwards by an office whose own funding the government helps to set.",
 'The Rules Members Write for Themselves': "the people who decide whether a member may take a gift or hide a source of income are the members.",
 'The Press Gallery': "most of what you know about your parliament you know because a reporter was free to find it out. Where reporters are not free, you know what the government chooses to tell you.",
 'The Vote Without a Voting Record': "you cannot hold a representative to account for a vote that was never written down.",
 'Whether the Public Trusts the Result': "in most rich democracies, most people do not believe the institution that makes their laws is working for them.",
 'When Voters Legislate Without the Chamber': "in a few countries, citizens who gather enough signatures can make or cancel a law themselves. In most, the only tool is the next election.",
 'The Assemblies Closest to Home': "the council that decides your rent rules, your bus routes and your local police is watched by almost no one, and its seats are often won without a contest.",
 'Appointments as Reward: Patronage, Nepotism and Cronyism': "the official handling your case may hold the job because of whom they know, and will answer to that person before answering to you.",
 'Favours for Votes: Clientelism': "help that should be yours by right arrives as a personal favour from a politician, to be repaid at the ballot box.",
 'The Family on the Payroll': "public money meant to pay for a member's office staff can become a second household income, lawfully, so long as some work can be shown.",
 'The Opportunities Created by Public Office': "a member can vote on a matter that makes the member richer, and often the only safeguard is a form listing the member's interests that few people read.",
 'Paid for the Contacts of the Office': "a company can pay a politician to make a telephone call you could never get answered, and in many countries that is lawful.",
 'The Vehicle: Omnibus Bills, Riders and Shell Bills': "a rule that affects your job or your water can become law as a single paragraph inside a thousand-page bill about something else.",
 "The Trade: Logrolling, Earmarks and Members' Own Funds": "two measures that most members would reject on their own both pass because their backers swapped votes, and you pay for both.",
 'The Lines Drawn by Those Who Run in Them': "in a district drawn to be safe, the election is decided before you vote, and the only contest that counts is inside the party.",
}
for fid in ('shield', 'watch', 'stage', 'below', 'loyal', 'profit', 'hijack', 'voters'):
    for s in FL[fid]['steps']:
        if s['cap'] in SO2: s['t'] += " <b>In everyday terms:</b> " + SO2[s['cap']]
FL['watch']['sum'] = "<b>Where we are: still at the fifth level, the checks that sit outside the chamber, stage ten of a bill's life.</b> " + FL['watch']['sum']

# ---------- the public chamber ----------
st = FL['stage']
st['sum'] = ("<b>Where we are: the sixth level, the public chamber, stages five and six of a bill's life.</b> We have now descended through the institutions that shape a law: international obligations, the legislature's own hierarchy and procedure, the government beside it, and the incentives surrounding individual representatives. Only now do we reach the part most citizens recognize: the debate and the vote. This is where decisions become official. It is also where the public record begins. But a public record can reveal only the actions that are actually recorded.")
t0 = st['steps'][0]
rs = c5('reason')
t0['t'] = t0['t'].replace("A legislature can conduct its business publicly", f"Nor is the missing record made up for by explanation. V-Dem's experts judged that in 2025, before a decision was taken, those in power gave the public no reasons at all, or reasons that were illogical or false, in {rs[0] + rs[1]} of {t5('reason')} countries and territories. A legislature can conduct its business publicly")
world(t0, 'reason', "Every country with a score is shaded by whether those in power give the public reasons before a decision; darker means fewer or worse reasons. This stands in for a count of unrecorded votes, which no worldwide source provides. New Delhi is labelled as the place of the slide's example. " + MV('v2dlreason'), 'New Delhi and the world')
t1 = st['steps'][1]
t1['t'] = (t1['t'].replace("V-Dem's experts reach a similar judgement country by country.", "The gap shows in votes as well as in views. In the United States, the political scientists Adam Cayton and Ryan Dawkins found that on high-profile roll calls where district opinion can be measured, House members vote against their district's majority about one time in three. V-Dem's experts reach a similar judgement about power country by country.")
    + " <b>In everyday terms:</b> on the votes people notice most, your representative sides against most of the people in your district about a third of the time, and tends to think more like the well-off than like you.")
t1['ex'] = t1['ex'] + [RID['us_incongruent']]
said = step('What Is Said in the Chamber',
    "The debate is the part of lawmaking the public is invited to watch, and it is supposed to be where arguments are tested. Two political scientists, Gary Mucciaroni and Paul Quirk, checked. They took the claims of fact made in 43 debates in the United States House and Senate on three major bills, on welfare, the estate tax and telecommunications, and compared them with the evidence available at the time. The claims were largely substantiated in only 11 of the 43 debates. In 16 they were unsubstantiated, and in 16 they mixed fact with fiction. The authors concluded that \"legislators mostly rely on half-truths, misleading exaggerations or outright inaccuracies\". The debate comes after the party has taken its position and the leaders have counted the votes, so a speech rarely needs to persuade anyone in the room; it is addressed to supporters and cameras outside it. "
    f"V-Dem's experts judged for 2025 that those in power gave only a single simple reason for their decisions, or worse, in {rs[0] + rs[1] + rs[2]} of {t5('reason')} countries and territories. <b>In everyday terms:</b> the speeches you see on the news are mostly advertising for a decision already made, and in the one legislature where someone checked, three debates in four did not get their facts straight.",
    y='1995 to 2025', p='Washington and the world', data='reason', pins=pin('Washington'), pl=['uscongress', 'vdem'], ex=[RID['us_debate']],
    src='https://www.pewresearch.org/2006/09/05/how-often-do-members-of-congress-tell-the-truth/',
    m="Every country with a score is shaded by whether those in power give the public reasons before a decision; darker means fewer or worse reasons. Washington is labelled as the place of the study the text describes, which covered the United States Congress only. " + MV('v2dlreason'))
st['steps'] = [st['steps'][0], said, st['steps'][1], st['steps'][2], st['steps'][3]]
st['rec'] = "Most laws reach the public chamber already settled, often without a recorded vote; what is said in debate often does not hold up; members' views sit closer to those of affluent citizens; and in most surveyed countries most people do not trust their parliament."
FL['below']['sum'] = "<b>Where we are: beside the national chamber, at the assemblies beneath it.</b> " + FL['below']['sum']
FL['below']['steps'][0]['arcs'] = []
FL['below']['steps'][0]['m'] = FL['below']['steps'][0]['m'].replace("the capitals of the slide's two examples", "the capitals of the slide's two examples, which are not connected to each other")

# ---------- corruption inside the rules ----------
ly = FL['loyal']
ly['sum'] = "<b>Where we are: the last level, what the people inside the chain can take from it, starting with what is legal.</b> " + ly['sum'].replace('The remaining chapters concern', 'The chapters that remain concern')
th = c5('theft')
l2 = ly['steps'][2]
l2['t'] = l2['t'].replace("The case shows where the grey zone lies.", f"At its furthest the device becomes the <b>ghost payroll</b>: a salary drawn for a job nobody does. V-Dem's experts judged that in 2025 public employees constantly or often took public funds or resources for personal or family use in {th[0] + th[1]} of {t5('theft')} countries and territories. The case shows where the grey zone lies.")
world(l2, 'theft', "Every country with a score is shaded by how often public employees take public funds or resources for personal or family use; darker means more often. This is the nearest worldwide measure; none counts relatives on members' payrolls. Paris is labelled as the place of the slide's example. " + MV('v2exthftps'), 'Paris and the world')
pfc = FL['profit']
pfc['sum'] = "<b>Where we are: the last level, still inside the law.</b> " + pfc['sum']
p1, p2 = pfc['steps'][1], pfc['steps'][2]
p1['t'] += " The same door opens for money without any call being made. A <b>sweetheart deal</b> is a public contract awarded to a favoured firm without real competition, and <b>astroturfing</b> is the manufacture of what looks like a groundswell of public support, with letters, groups and campaigns paid for by the interest that benefits. In 1993 the tobacco company Philip Morris and a public relations firm created the National Smokers Alliance, which presented itself as a movement of ordinary smokers."
p2['arcs'] = [arc('Brussels', 'Strasbourg')]
p2['t'] = p2['t'].replace("Gifts and paid travel from those with business before the member belong to the same family: lawful where they are declared, and sometimes where they are not.", "Gifts and <b>junkets</b>, meaning travel and hospitality paid for by those with business before the member, belong to the same family: lawful where they are declared, and sometimes where they are not.") + " <b>In everyday terms:</b> a member can buy shares in a company the day before voting to help it, and take a job with it after leaving, and in most parliaments both are allowed so long as a form is filled in."
p2['m'] = 'The United States and Belgium are shaded, with Washington and Brussels labelled as the seats of the two legislatures the slide names. The two are separate examples and no line joins them. The one line joins Brussels to Strasbourg, the two seats of the European Parliament.'
hj = FL['hijack']
hj['sum'] = "<b>Where we are: the last level, still inside the law, back at stages one to seven of a bill's life.</b> " + hj['sum']
h0, h1, h2 = hj['steps']
h0['arcs'] = []; h0['m'] = "Indonesia, Canada and the United States are shaded as the countries the slide names, with their capitals labelled. They are separate examples and no line joins them. No worldwide count of omnibus bills exists."
h0['t'] = h0['t'].replace("Some constitutions limit a bill to a single subject for this reason. The United States Congress has none.", "Some constitutions limit a bill to a single subject for this reason. The United States Congress has no such rule: the Senate has no general requirement that an amendment be relevant to the bill, and both chambers can vote to waive their own rules against riders. Spending bills also enjoy a <b>privileged status</b> that takes them to the floor ahead of other business, which is why they are the favoured vehicle.")
h1['arcs'] = []; h1['m'] = "The United States and India are shaded as the countries the slide names, with their capitals labelled. They are separate examples and no line joins them."
h1['t'] = (h1['t'].replace("One added in the closed meeting where two chambers reconcile their versions of a bill was never voted on by either.", "One added in the <b>conference committee</b>, the closed meeting where two chambers reconcile their versions of a bill, was never voted on by either.")
    .replace("forces opponents to choose between swallowing it and being blamed for the shutdown.", "forces opponents to choose between swallowing it and being blamed for the shutdown; this is called taking a <b>must-pass</b> bill hostage, and the last days of a session, when dozens of bills are rushed through together, are the favourite moment.")
    .replace("Everything is published.", "The language itself can be made impenetrable, with cross-references such as \"notwithstanding section 402(b)\" that mean nothing without the other law open beside it. Everything is published.")
    + " <b>In everyday terms:</b> the members voting have not read the bill, and could not have. Whoever wrote the last-minute paragraph is the only person who knows what it does.")
h2['arcs'] = []; h2['m'] = h2['m'].replace(', in the order they were created', '. They are not connected by any line')
model = step('The Bill Written Somewhere Else',
    "The first stage of a bill's life, the drafting, can be handed to the people the bill will benefit. A two-year investigation by USA Today, the Arizona Republic and the Center for Public Integrity examined nearly one million bills across all 50 states of the United States and Congress, and found at least 10,000 bills almost entirely copied from <b>model legislation</b> over eight years. More than 2,100 of them became law. What that means is that a corporation, industry group or think tank wrote a complete, ready-to-use bill and handed it to lawmakers, who filled in their state's name and introduced it as their own. The same text appears in state after state, while the public usually never learns who actually wrote it. The copied laws made it harder for injured consumers to sue corporations, restricted protesters' rights, and barred cities from setting their own minimum wage. One, which requires victims of asbestos to seek payment elsewhere before suing a company, was introduced in at least 32 states and became law in 12. The figure of 10,000 counted only near-exact copies. The real number is far larger, since bills that borrowed an idea without the same wording were not detected. "
    f"A copied law in Wisconsin limited what residents of nursing homes could be paid for pain and suffering, one in Kansas stopped towns from requiring calorie labels, and Arizona was among the states that passed the most. The practice is lawful, and the conditions for it are not confined to one country: wherever members lack staff of their own, someone else does the writing, and V-Dem records that in 2025 members of the lower chamber had no policy adviser of their own in {c5('staff')[0]} of {t5('staff')} countries and territories with a chamber. <b>In everyday terms:</b> the law that limits your right to sue a company may have been written by that company's trade association, and the member whose name is on it may have changed nothing but the name of the state.",
    y='2010 to 2019', p='The United States and the world', data='staff', pins=pin('Washington', 'Phoenix', 'Madison', 'Topeka'), pl=['vdem'], ex=[RID['us_modelbills']],
    src='https://publicintegrity.org/state-politics/copy-paste-legislate/you-elected-them-to-write-new-laws-theyre-letting-corporations-do-it-instead',
    m="Every country with a chamber is shaded by whether each member of the lower chamber has at least one policy adviser, since members without staff depend on outsiders to draft. Washington is labelled with three state capitals the investigation discusses: Phoenix (Arizona), Madison (Wisconsin) and Topeka (Kansas). The investigation covered the United States only. " + MV('v2lgstafflo'))
hj['steps'] = [model, h0, h1, h2]
hj['rec'] = 'Bills are written by those they benefit; unpopular provisions pass inside huge or unrelated bills, at the last moment, in obscure wording, or in exchange for spending in members\' districts.'
hj['src'] = hj.get('src', []) + [{'t': 'USA Today, the Arizona Republic and the Center for Public Integrity, Copy, Paste, Legislate (2019)', 'u': model['src']}]
vt = FL['voters']
vt['sum'] = "<b>Where we are: the last of the legal methods, which reaches back to the door of the legislature.</b> " + vt['sum'].replace('The last of the legal methods reaches back to the start of the chain.', '').strip()
vt['steps'][0]['t'] = vt['steps'][0]['t'].replace("A member whose district is safe", "Sitting members also campaign at public expense, a practice known as <b>resource abuse</b>: in the United States the <b>franking</b> privilege pays for members' mass mailings to voters, and the volume rises in election years. A member whose district is safe").replace('That returns the member to the party leaders described earlier in this map.', 'That returns the member to the party leaders described in the chapters on the legislature.')

# ---------- corruption outside the rules ----------
cv = S['convict']['v']
crime = flow('crime', 7, 'When It Is Simply a Crime', 'Bribery, kickbacks, extortion, embezzlement and fraud are crimes everywhere, and legislators commit them.',
    "<b>Where we are: the last level, outside the law.</b> The practices in the last four chapters are legal or nearly so. The ones in this chapter are not. Every country's criminal law forbids a legislator to sell a vote, to take a share of a contract, to steal public money or to rig an election. They are treated last because they are the least distinctive part of the picture: a bribe is a bribe in any institution. What is distinctive about a legislature is that its members write the definitions of these crimes, decide who may investigate them, and can vote on whether one of their own may be prosecuted.",
    'Legislators are convicted of bribery, fraud and worse in many countries; the best-kept national record, in the United States, lists about one member in every 25 to 30 who ever served.',
    [step('The Crimes, and Where They Are Routine',
        f"The main offences are few and old. <b>Bribery</b> is taking money or a favour in return for an official act: a vote, an amendment, a word to a minister. A <b>kickback</b> is a share of a public contract paid back in secret to the politician who steered it. <b>Extortion</b> is demanding payment by threatening to use the office against someone. <b>Embezzlement</b> is taking public money one has been trusted to manage, including salaries for staff who do not exist. <b>Electoral fraud</b> and <b>vote buying</b> corrupt the election that fills the seat. <b>Money laundering</b> hides the proceeds. Earlier chapters gave cases of several: the recorded payment to a congressman in Peru, the monthly payments to deputies in Brazil, the fictitious job in France. V-Dem asks its experts how often members of the legislature abuse their position for financial gain, by bribery, by steering contracts, by trading favours for later employment or by taking public money. For 2025 they answered that most or many legislators probably do so in {c5('corrupt')[0] + c5('corrupt')[1]} of {t5('corrupt')} countries and territories with a chamber. These are judgements about conduct that is hidden by design, not counts of convictions. <b>In everyday terms:</b> in about a third of the world's parliaments, people who study them assume that a member taking money on the side is normal.",
        y='2025', data='corrupt', pl=['vdem'], ex=CASE_IDX, src=VDEM,
        m=f"Every country with a score is shaded by how often members of the legislature abuse their position for financial gain; darker means more often. The {len(CASES)} marked points are legislators whose Wikidata entry lists a conviction for a corruption or financial offence, drawn around the capital of their country. " + MV('v2lgcrrpt')),
     step('The Record of One Legislature: About One Member in Twenty-Five',
        "One legislature has an open, continuous record of its members' misconduct, which is why it can be counted. GovTrack's Congressional Misconduct Database lists every investigation, censure, expulsion, settlement, resignation under a cloud and conviction of a member of the United States Congress that its editors can document. Read in December 2026 it held 515 instances involving 451 members, the earliest from 1796. About 12,500 people have ever served in Congress, so roughly one member in every 25 to 30 has been caught up in recorded misconduct. The entries include bribery and other corruption (116), other crimes (127), election and campaign offences (92) and sexual harassment or abuse (37), and they run to prostitution, drugs, rape, assault and killing. Not every entry ended in a finding of guilt, and the list includes accusations that were investigated and dropped. "
        "It also includes only what came to light. Corruption is designed not to be seen, and it is widely held that most of it is never reported; figures as high as 90% are quoted for the hidden share. If that were true of Congress, the one in 25 on the record would stand for something nearer ten in 25, which is about 40% of the 535 members sitting at any one time. That is an extrapolation, not a count, and it cannot be checked. But even the recorded rate is the rate of an institution whose members are screened by elections and watched by the press. If the people chosen to represent the public break its rules more often than the public does, it is fair to ask what the representation amounts to, and whether it is in part a front. <b>In everyday terms:</b> of every 25 or so people ever sent to Congress, one is on record for misconduct, and that is only the ones who were caught.",
        y='1796 to 2026', p='Washington and the world', data='convict', pins=pin('Washington'), pl=['uscongress'], ex=[RID['us_misconduct']] + CASE_IDX,
        src='https://www.govtrack.us/misconduct',
        m=f"Countries are shaded by the number of legislators whose Wikidata entry lists a conviction for a corruption or financial offence, and the {len(CASES)} points are those legislators, drawn around the capital of their country. Darker means more convictions on record, which is not the same as more corruption. Washington is labelled as the seat of the legislature the text counts. The United States figures are from GovTrack's database and cover Congress only; no other legislature keeps a comparable open record.")],
    roles=['Countries this slide names'], src=[{'t': "GovTrack.us, Congressional Misconduct Database", 'u': 'https://www.govtrack.us/misconduct'}, {'t': 'V-Dem Institute, the V-Dem Dataset', 'u': VDEM}])

# ---------- the end summary and the order ----------
wh = FL['whole']
wh['sum'] = (wh['sum'].replace('Above it, governments negotiate international commitments. Over it, executives prepare legislation and exercise powers that can limit the ordinary parliamentary process. At its top, party leaders influence who enters the institution and what positions they receive. A second chamber, often unelected, may hold a veto. Inside it, procedural authority determines what can be discussed, amended and voted on.',
    'Above it, governments negotiate international commitments. At its door, party leaders influence who enters the institution and what positions they receive. A second chamber, often unelected, may hold a veto. Inside it, procedural authority determines what can be discussed, amended and voted on. Beside it, executives prepare the legislation and exercise powers that can limit the ordinary parliamentary process.')
    .replace('and districts drawn by those who run in them.', 'and districts drawn by those who run in them. Some of it is plainly criminal, and the one legislature with an open record shows about one member in every 25 to 30 caught up in misconduct.'))
wh['sum'] = "<b>Where we are: the end. This is every level again, in one view.</b> " + wh['sum']
D['flows'] = [FL['begin'], FL['above'], FL['enter'], FL['second'], FL['whip'], FL['agenda'], FL['exec'], FL['rubber'], FL['market'], FL['shield'], FL['watch'], FL['stage'], FL['below'], FL['loyal'], FL['profit'], FL['hijack'], FL['voters'], crime, wh]

# every slide ends with an everyday so-what; check, and strip the phrase Commander asked to remove
for f in D['flows']:
    for s in f['steps']:
        assert 'which is what the rest of the map examines' not in s['t']
        if 'In everyday terms:' not in s['t']: print('NO SO-WHAT:', f['id'], s['cap'])
# the bird's-eye diagram: the architecture of legislative power across the world, from the top down (not the chapter list).
# Each box names one part of that architecture and the chapter(s) that cover it; the page lights the boxes of the chapter being read.
TIER = [('t1', 'Above the country'), ('t2', 'The top of the state'), ('t3', 'The national legislature'), ('t4', 'Who checks it'), ('t5', 'Below the national level'), ('t6', 'The public')]
EDGE = ['bind the state from outside', 'sets up the legislature and leans on it', 'is watched and judged by', 'the same design repeats lower down', 'all of it answers, in the end, to']
ARCH = [
 ('t1', 'Treaties and world bodies', 'Governments write rules together at the United Nations, in trade bodies and in treaties. Legislatures are asked to approve the result, seldom to write it.', ['above']),
 ('t1', 'Parliaments above the country', 'Some regions have an assembly that sits above their member states. A few can make binding law. Most can only advise.', ['above']),
 ('t2', 'The constitution', 'Says what kind of legislature a country has, what it may decide, and who can overrule it.', ['begin']),
 ('t2', 'The head of state', 'A president or monarch signs bills into law, and in many countries can refuse them or dissolve the chamber.', ['exec']),
 ('t2', 'The government and its ministers', 'Runs the state from day to day, writes most of the bills, and hands out the posts members want.', ['exec', 'loyal']),
 ('t3', 'The lower or only house', 'The chamber the public elects. In most countries it is the stronger house, and in many it is the only one.', ['enter']),
 ('t3', 'The upper house', 'A second chamber where one exists. Many of its members are appointed or chosen by other bodies, not by voters.', ['second']),
 ('t3', 'The speaker and the timetable', 'A presiding officer and the house leaders decide what is debated, when, and for how long.', ['agenda']),
 ('t3', 'Committees', 'Small groups of members where a bill is read closely, changed, or left to die.', ['agenda']),
 ('t3', 'Party groups and whips', 'Parties gather members into blocs. Whips tell them how to vote and report who does not.', ['whip']),
 ('t3', 'The individual member', 'One seat and one vote, answering upward to party leaders and downward to voters.', ['market', 'profit', 'crime']),
 ('t3', 'Chambers that cannot refuse', 'In some states the legislature has all of these parts and still cannot say no.', ['rubber']),
 ('t4', 'Courts', 'Can strike down a law, and try a member accused of a crime where immunity allows it.', ['shield']),
 ('t4', 'Ethics rules and immunity', 'The chamber\'s own rules on conduct, and the protection members have from arrest and trial.', ['shield']),
 ('t4', 'Auditors and watchdogs', 'Audit offices, ombudsmen and anti-corruption bodies that report on how power and money were used.', ['watch']),
 ('t4', 'The public record and the press', 'Broadcast sittings, published votes and reporters: what people outside are able to see.', ['stage']),
 ('t5', 'State and provincial legislatures', 'In federal and regional systems, a legislature for each state or province, built like the national one.', ['below']),
 ('t5', 'Local councils', 'The elected bodies of cities, counties and districts, where most elected officials in the world sit.', ['below']),
 ('t6', 'Parties as gatekeepers', 'Before anyone votes, parties choose who may stand under their name.', ['enter']),
 ('t6', 'Voters and their districts', 'The people who elect the members, and the district lines that decide how much each vote counts.', ['voters']),
 ('t6', 'Donors, lobbyists and interest groups', 'People outside the chamber who pay for campaigns and press for wording in bills.', ['hijack']),
]
_fl = {f['id'] for f in D['flows']}
for a in ARCH: assert all(x in _fl for x in a[3]), a
D['bev'] = {'tiers': TIER, 'nodes': [{'id': 'a%d' % i, 't': a[0], 'n': a[1], 's': a[2], 'f': a[3]} for i, a in enumerate(ARCH)], 'edges': [['t%d' % (i + 1), 't%d' % (i + 2), EDGE[i]] for i in range(5)],
            'titles': {f['id']: f['title'] for f in D['flows']}}
