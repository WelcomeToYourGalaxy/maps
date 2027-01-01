# -*- coding: utf-8 -*-
"""Round 7: minimum sentences, property taken without a conviction, psychiatric detention, evidence from laboratories,
paying for your own cell, and additions to the vote, fines, vagrancy, private prisons and detention after a sentence.
Every figure was read on the page named as its source. Generators return None (no data), ok or bad, like worldtext.py."""
import worldtext as WT
pick = WT.pick

# ---------------------------------------------------------------- minimum sentences
# State Department, Trafficking in Persons Report 2025 (copies kept by ecoi.net): iso: (document, least years, most years or 'life' or None, least years when the victim is a child, extra)
TIP = {
 'ALB': (2130500, 8, 15, 10), 'DZA': (2130512, 5, 15, 10), 'ARM': (2130515, 5, 8, 7), 'AZE': (2130518, 5, 10, 8), 'BGD': (2130521, 5, 'life', None),
 'BEN': (2130524, 10, 20, None), 'BOL': (2130526, 10, 15, 15), 'BWA': (2130528, 15, 30, None, ' There is a fine of 500,000 pula on top, and somebody who cannot pay it gets another three to five years.'),
 'BFA': (2130531, 5, 10, 11), 'MMR': (2130532, 5, 10, 10, ' If the victim is a woman the minimum is 10 years.'), 'BDI': (2130533, 5, 10, 10), 'KHM': (2130534, 7, 15, 15),
 'ZWE': (2130536, 10, 'life', None), 'CAF': (2130537, 5, 10, None), 'ZMB': (2130538, 20, 'life', 30), 'CHL': (2130540, 5, 20, 10), 'VNM': (2130542, 5, 10, 7),
 'COL': (2130545, 13, 23, None), 'CMR': (2130546, 10, 20, 15), 'CRI': (2130548, 6, 10, 8), 'CUB': (2130551, 7, 15, 10), 'CIV': (2130555, 5, 10, None),
 'COD': (2130557, 10, 20, None, ' With force or threats the minimum goes up to 15 years.'), 'ARE': (2130558, 5, 'life', None), 'DJI': (2130561, 5, 10, 10), 'DOM': (2130562, 15, 20, 20),
 'ECU': (2130566, 16, 19, None), 'TUN': (2130568, 10, 10, 15), 'SLV': (2130569, 10, 14, None, ' With force or lies it is 16 to 20 years.'), 'TTO': (2130570, 15, None, 20), 'GNQ': (2130571, 10, 15, 15),
 'TGO': (2130573, 10, 20, 20), 'TLS': (2130574, 8, 20, None), 'ETH': (2130578, 7, 15, 10), 'TZA': (2130579, 20, 30, 30), 'TJK': (2130580, 5, 8, None), 'SYR': (2130585, 7, None, None),
 'GMB': (2130591, 50, 'life', None), 'ESP': (2130593, 5, 8, None), 'GEO': (2130594, 7, 12, 8), 'GHA': (2130596, 5, 25, None), 'GRC': (2130598, 10, None, None), 'GTM': (2130600, 8, 18, None),
 'SOM': (2130602, 5, 20, None), 'GUY': (2130606, 5, 'life', None), 'HTI': (2130608, 7, 15, None), 'SLE': (2130610, 25, None, None), 'HND': (2130611, 10, 15, None),
 'SEN': (2130623, 5, 10, None), 'ITA': (2130626, 8, 20, None), 'RWA': (2130629, 5, 10, None, ' For sex trafficking it is 10 to 15 years.'), 'ROU': (2130631, 5, 12, 7), 'COG': (2130634, 5, 10, None),
 'PER': (2130639, 8, 15, 12, ' If the child is under 14 it is at least 25 years.'), 'XKX': (2130644, 5, 12, None), 'PAN': (2130645, 15, 20, 20), 'LAO': (2130650, 5, 15, None), 'LBN': (2130653, 5, 7, 10),
 'LBR': (2130655, 20, None, None), 'NER': (2130660, 5, 10, 10), 'NIC': (2130661, 10, 15, 19), 'NPL': (2130665, 5, 20, None), 'MOZ': (2130669, 16, 20, None), 'MAR': (2130671, 5, 10, 20),
 'MDA': (2130674, 6, 12, 10), 'MEX': (2130676, 5, 30, None), 'MRT': (2130680, 10, 20, None), 'MLI': (2130682, 5, 10, None)}
_old_min = WT.GENS['mand_min']
def mand_min(i, W, X):
    r = _old_min(i, W, X)
    if r or i not in TIP: return r
    t = TIP[i]; d, lo, hi, ch = t[:4]; nm = X['pname'](i)
    rng = 'at least %d years' % lo if hi is None else '%d years' % lo if hi == lo else '%d years to life' % lo if hi == 'life' else '%d to %d years' % (lo, hi)
    a = 'According to a United States government report for 2025, the law in %s sets the sentence for trafficking an adult at %s in prison.' % (nm, rng)
    if ch: a += ' If the victim is a child, it starts at %d years.' % ch
    a += t[4] if len(t) > 4 else ''
    b = pick(i, 'mm', 'Trafficking is a terrible crime, and few people would argue for short sentences for those who run it. A fixed minimum also covers everybody below them. That can be a driver, a cousin who rented out a room, or somebody who was trafficked first and then made to recruit others. A judge who has heard all of it may still have to start from %d years. In some countries the law lets the judge go lower for special reasons, so a lawyer should ask about that first.' % lo,
        'A minimum like this moves power from the judge to the prosecutor. The prosecutor chooses the charge, and the charge decides the sentence before anyone has heard the evidence. It also puts pressure on people to plead guilty to something smaller, even when they have a good defence. Ask the lawyer two things. Does the charge fit what the person really did? Does the law allow less than %d years for somebody with a small part in it, or somebody who was forced?' % lo)
    return ('bad', [a, b], [['United States Department of State, Trafficking in Persons Report 2025: %s (copy kept by ecoi.net)' % nm, 'https://www.ecoi.net/en/document/%d.html' % d]])

# ---------------------------------------------------------------- property taken without a conviction
PCOC = ['Council of Europe, The use of non-conviction based seizure and confiscation (2020)', 'https://rm.coe.int/the-use-of-non-conviction-based-seizure-and-confiscation-2020/1680a0b9d3']
ASEA = ['UNODC, Implementation of non-conviction-based forfeiture in ASEAN', 'https://track.unodc.org/uploads/documents/AC-hubs-and-platforms/south-east-asia/Implementation_of_non-conviction-based_forfeiture_in_ASEAN.pdf']
BASL = ['Basel Institute on Governance, working paper 54, on forfeiture without a conviction in Latin America', 'https://eterna.unibas.ch/bigwp/article/download/1414/1671']
OSCE = ['OSCE, on confiscation without a conviction', 'https://cdn.osce.org/sites/default/files/f/documents/9/b/566329.pdf']
PC19 = ['Council of Europe, final report PC-OC (2019) 04, on confiscation without a conviction', 'https://rm.coe.int/pc-oc-2019-04-final-report/16809452c8']
BELZ = ['Belize, Civil Asset Recovery and Unexplained Wealth Act 2023', 'https://www.nationalassembly.gov.bz/wp-content/uploads/2023/07/Act-No-32-2023-Civil-Asset-Recovery-and-Unexplained-Wealth-Act-2023.pdf']
KENB = ['Basel Institute on Governance, Kenya', 'https://baselgovernance.org/countries/kenya']
BAL = ' The state only has to show that this is more likely than not.'
FORF = {
 'GBR': ('In the United Kingdom a 2002 law lets the High Court take property worth 10,000 pounds or more, and magistrates take cash or money in a bank account from 1,000 pounds. The state has to show that it is more likely than not to come from crime, and does not have to prove which crime.', PCOC),
 'AUS': ('In Australia a court can order somebody to explain their wealth if it is at least 100,000 dollars more than they can have earned lawfully. The person has to prove where the money came from.', PCOC),
 'BGR': ('In Bulgaria the state can take property in a civil case when there is no sign of a lawful income behind it. The owner may then have to prove that it is clean.', PCOC),
 'ITA': ('In Italy a law against the mafia lets a court take property from somebody it considers dangerous, because they live off crime or commit it as a habit. No conviction is needed.', PCOC),
 'NGA': ('In Nigeria the anti-corruption agencies can ask a court to take property in some cases where nobody has been convicted. In a corruption case they have 12 months after the seizure to ask.', PCOC),
 'PHL': ('In the Philippines a court can take property in a money laundering case without a charge or a conviction. Other people with a claim to it have 15 days to come forward.', ASEA),
 'IRL': ('In Ireland a 1996 law lets the state take property that it says comes from crime, in a civil court and without a conviction. The proof it needs is weaker than in a criminal trial.', PCOC),
 'USA': ('In the United States the government can sue the property itself, such as a car or a bundle of cash, and keep it without convicting the owner of anything.' + BAL, OSCE),
 'CAN': ('In Canada most provinces have a law that lets the government take property through a civil court, without a conviction. In British Columbia it has done so since 2005.' + BAL, OSCE),
 'GEO': ('In Georgia the law lets prosecutors ask for the property of an official or their family in a civil case, and the owner then has to prove that it is clean. The European Court of Human Rights accepted this in a case called Gogitidze.', PCOC),
 'BRN': ('In Brunei a prosecutor can ask the High Court to take property under a 2012 order, with no charge and no conviction.' + BAL, ASEA),
 'MYS': ('In Malaysia the anti-corruption agency can ask a court to keep property without prosecuting anyone, if it asks within 18 months of the seizure. Under the money laundering law the limit is 12 months.', ASEA),
 'MMR': ('In Myanmar a 2013 law let the anti-corruption commission take property from people it found had grown rich from bribes. The United Nations describes the law as it stood before the army took power in 2021.', ASEA),
 'THA': ('In Thailand a 1999 money laundering law lets the state take property linked to a crime through a civil court.', ASEA),
 'VNM': ('In Vietnam a 2022 law on inspections lets officials take property during an inspection, before it has reached any conclusion. In the criminal courts a conviction has to come first.', ASEA),
 'COL': ('In Colombia the state has taken property without a conviction since the 1990s, and a 2014 law sets out how.' + BAL + ' Most of Latin America copied the idea from there.', BASL),
 'PER': ('In Peru a separate set of courts can take property linked to crime without convicting the owner.' + BAL, BASL),
 'GTM': ('In Guatemala the law lets a court take property linked to crime without convicting the owner.', BASL),
 'SLV': ('In El Salvador special courts can take property linked to crime without convicting the owner.', BASL),
 'HND': ('In Honduras special courts can take property linked to crime without convicting the owner.', BASL),
 'BOL': ('In Bolivia the state can take property in drug cases without convicting the owner.', BASL),
 'VEN': ('In Venezuela a law passed in 2023 lets the state take property linked to crime without convicting the owner.', BASL),
 'PRY': ('In Paraguay the penal code allows a "special confiscation" without a conviction.' , BASL),
 'MEX': ('In Mexico the law lets a court take property linked to crime without convicting the owner. The supreme court cut back what it covers in 2021.', BASL),
 'KEN': ('In Kenya a court can take wealth that an official cannot explain, in a civil case under a 2003 law. One former county official in Nairobi had to hand over property worth about 3 million dollars.', KENB),
 'BLZ': ('In Belize a 2023 law lets the state take property in a civil case without a conviction.' + BAL + ' If a court asks you to explain your wealth, you are the one who has to prove that it is lawful.', BELZ)}
for _i, _n in (('ATG', 'Antigua and Barbuda'), ('FJI', 'Fiji'), ('MUS', 'Mauritius'), ('NZL', 'New Zealand'), ('ZAF', 'South Africa')):
    FORF[_i] = ('In %s the law lets a court take property linked to crime without convicting the owner. %s' % (_n, {'NZL': 'The law dates from 2009.', 'ZAF': 'The law dates from 1998.'}.get(_i, 'The Council of Europe lists the country among those with a law like this.')), PC19)
# only when a trial is impossible, or not at all
FORF_LIM = dict([(i, OSCE) for i in 'AUT DEU MLT LIE CHE'.split()] + [('KHM', ASEA), ('SGP', ASEA)])
FORF_NO = {'IDN': ASEA, 'MNG': ASEA, 'LAO': ASEA, 'NIC': BASL, 'PAN': BASL, 'ECU': BASL}
def forfeit(i, W, X):
    if i in FORF_LIM: return ('ok', 'the state can take property without a conviction only in limited cases, for example when the suspect has died or run away')
    if i in FORF_NO: return ('ok', 'the constitutional court ruled in 2021 that the state needs a criminal judgment before it takes property for good' if i == 'ECU' else 'the state needs a criminal conviction before it takes property for good')
    if i not in FORF: return None
    a, s = FORF[i]
    b = pick(i, 'ff', 'Governments use this against crime bosses and corrupt ministers, and some of them would keep everything otherwise. The same law can reach an ordinary family. A son sells drugs from the house, and the state comes for the house. In a criminal trial you would get a lawyer and the state would have to prove its case. Here you may have to hire your own lawyer and go to court to get your property back. If officials take something from you, ask for a receipt and for the date by which you have to object. That date is often only a few weeks away.',
        'The case is about the thing and not about you, so the protections of a criminal trial do not apply. You may have no right to a free lawyer. Silence can count against you. Many people give up because the lawyer would cost more than the car. Ask who keeps the money. Where the police or the agency that takes the property can spend it, they have a reason to take more. Keep papers that show how you paid for anything valuable.')
    return ('bad', [a, b], [s])

# ---------------------------------------------------------------- psychiatric hospitals
MHEU = ['European Journal of Psychiatry, Mental health law in Europe (2025)', 'https://www.elsevier.es/en-revista-european-journal-psychiatry-431-articulo-mental-health-law-in-europe-S0213616325000370']
SHER = ['Sheridan Rains and others, Variations in patterns of involuntary hospitalisation and in legal frameworks, The Lancet Psychiatry (2019)', 'https://discovery.ucl.ac.uk/id/eprint/10072450/1/Sheridan_1-s2.0-S2215036619300902-main.pdf']
FRPS = ['Frontiers in Psychiatry, a comparison of laws on involuntary admission (2019)', 'https://www.frontiersin.org/articles/10.3389/fpsyt.2019.00271/full']
NZWK = ['Wikipedia, Involuntary commitment by country', 'https://en.wikipedia.org/wiki/Involuntary_commitment_by_country']
JPMH = ['Comparison of coercive practices in worldwide mental healthcare, Cambridge University Press', 'https://www.cambridge.org/core/product/79B38E26E80C6062543ED1C9B24CB3F8/core-reader']
# days before a legal decision, and who decides: C a court, M doctors, O somebody else
PSY = {'DNK': (7, 'M'), 'FIN': (4, 'M'), 'FRA': (12, 'M'), 'SWE': (1, 'M'), 'GBR': (28, 'M'), 'MLT': (5, 'O'), 'NOR': (10, 'O'), 'AUT': (18, 'C'), 'BEL': (40, 'C'), 'BGR': (22, 'C'),
       'HRV': (8, 'C'), 'GRC': (13, 'C'), 'IRL': (21, 'C'), 'MCO': (8, 'C'), 'POL': (14, 'C'), 'ROU': (15, 'C')}
PSYWHO = {'MLT': 'a commissioner appointed by the prime minister', 'NOR': 'a mental health expert'}
PSY_OK = {'ALB': 4, 'BIH': 3, 'EST': 2, 'HUN': 4, 'ISL': 3, 'ITA': 2, 'LVA': 4, 'LTU': 3, 'LUX': 1, 'MDA': 4, 'MKD': 2, 'RUS': 5, 'SMR': 5, 'SRB': 3, 'SVN': 3, 'BLR': 0, 'MNE': 0, 'PRT': 0, 'ESP': 0, 'UKR': 0}
# people taken to hospital against their will in a year, for every 100,000
PSYR = {'AUS': (227, 2016), 'AUT': (282, 2015), 'BEL': (64, 2015), 'DNK': (59, 2017), 'FIN': (151, 2016), 'DEU': (173, 2015), 'GRC': (79, 2017), 'NZL': (73, 2017), 'IRL': (55, 2016), 'NOR': (151, 2015), 'CHE': (131, 2014), 'GBR': (108, 2016)}
PSYX = {
 'NZL': ('In New Zealand doctors can hold somebody in a psychiatric hospital for up to 5 days, and then for another 14. A family court hearing comes after that.', NZWK),
 'CHE': ('In Switzerland a cantonal authority can send somebody to a psychiatric hospital, and the cantons can let doctors do it too. The check on whether it was right comes after six weeks.', FRPS),
 'JAM': ('In Jamaica the director of a psychiatric hospital can keep somebody there for 7 days on the word of a doctor or a relative, and renew it.', FRPS),
 'CAN': ('In Canada the rules differ by province. Doctors can usually hold somebody for 24 to 72 hours to assess them, and then for two weeks to a month.', FRPS),
 'USA': ('In the United States each state has its own rules. In California police or health workers can hold somebody for 72 hours. Doctors can add 14 days, and in some cases up to 90 more.', FRPS),
 'DEU': ('In Germany the rules differ between the 16 states. A first stay can last up to six weeks and a regular one up to a year, or two years in clear cases.', FRPS),
 'JPN': ('In Japan hospitals admitted 125,287 people against their will in 2017. On one day in June 2018, 12,364 patients were locked in alone and 11,362 were tied down or held by other means.', JPMH)}
def psych(i, W, X):
    nm = X['pname'](i)
    if i in PSY_OK:
        n = PSY_OK[i]
        return ('ok', 'according to a 2025 study of European laws, a court has to approve keeping somebody in a psychiatric hospital against their will' + (', and the decision comes within %s' % ('a day' if n == 1 else '%d days' % n) if n else ''))
    if i in PSY:
        n, k = PSY[i]
        t = 'a day' if n == 1 else '%d days' % n
        if k == 'C': a = 'According to a 2025 study of European laws, a court in %s has to approve keeping somebody in a psychiatric hospital against their will. The decision can take up to %s. Until then the person stays locked in on the word of a doctor or an official.' % (nm, t)
        else: a = 'According to a 2025 study of European laws, %s %s can decide to keep somebody in a psychiatric hospital against their will, and no judge has to agree first. That decision comes within %s.' % (PSYWHO.get(i, 'doctors'), 'in ' + nm, t)
        s = [MHEU]
    elif i in PSYX: a, s = PSYX[i][0], [PSYX[i][1]]
    else: return None
    if i in PSYR:
        r, y = PSYR[i]; a += ' In %d hospitals took in %d people this way for every 100,000 who live there.' % (y, r); s = s + [SHER]
    b = pick(i, 'ps', 'Some people are so ill that they are about to hurt themselves, and a few days in hospital can save them. They have also not committed any crime. Somebody in this position has lost as much freedom as a prisoner, often with less chance to argue. Ask for three things in writing: the law they used, the date when somebody independent will look at it, and how to get a lawyer. Ask for a second doctor as well.',
        'A prisoner knows the date when the sentence ends. Here the end depends on what a doctor thinks of you, and saying that you are not ill can count as a sign that you are. So the outside check matters more than usual, and it matters how soon it comes. A relative or a friend can help by writing down what happened before the police or the ambulance came. They can also ask for a hearing if the patient is too drowsy from the medicine to do it.')
    return ('bad', [a, b], s)

# ---------------------------------------------------------------- evidence from laboratories
LAB = {
 'AUS': (['In the Australian state of Queensland the government laboratory stopped fully testing DNA samples below a certain size in 2018. It told the police that there was not enough DNA in them. In December 2022 an inquiry led by a former judge, Walter Sofronoff, found that the laboratory had failed to get evidence that was there. He said that nobody can count how many cases this affected, and he thought that it had probably let guilty people go more than it had convicted innocent ones.'],
         [['ABC News, Queensland forensic DNA lab inquiry findings (13 December 2022)', 'https://www.abc.net.au/news/2022-12-13/queensland-forensic-dna-lab-commission-of-inquiry-findings/101765084']]),
 'GBR': (['In the United Kingdom more than 10,000 cases across 42 police forces came into doubt in 2017. Staff at a private laboratory, Randox Testing Services, were suspected of changing the results of drug tests. The cases included people accused of driving on drugs.'],
         [['Chemistry World, Misconduct scandal hits UK forensics lab', 'https://www.chemistryworld.com/news/misconduct-scandal-hits-uk-forensics-lab/3008372.article']]),
 'CAN': (['In Canada a laboratory called Motherisk, at a children\'s hospital in Toronto, tested hair for drugs and alcohol for about 20 years. Courts used the results to take children from their parents. A review for the government of Ontario found the tests "inadequate and unreliable" for child protection and for criminal trials. A commission then looked at 1,271 families, and found that the tests had weighed heavily on the outcome for 56 of them.'],
         [['Ontario, Report of the Motherisk Commission', 'https://files.ontario.ca/mag-motherisk-commission-report-en-2021-02-04.pdf']]),
 'ZAF': (['In South Africa more than 140,000 DNA cases were waiting at the police laboratory in March 2025. The head of parliament\'s police committee warned that courts could strike cases off while they wait. So a victim may never get an answer, and somebody who is innocent may wait in jail for the test that would clear them.'],
         [['Parliament of South Africa, statement on the DNA backlog (11 March 2025)', 'https://www.parliament.gov.za/press-releases/media-statement-dna-backlog-exceeding-140-000-cases-threatens-criminal-justice-and-requires-urgent-audit-auditor-general']]),
 'USA': (['In the United States a researcher looked for the government at 732 cases in which courts had convicted innocent people. In 635 of them something was wrong with the forensic evidence. The quick drug tests that police officers use in the street did very badly. So did the matching of bite marks, where the expert had picked out the wrong person in most of the cases studied.'],
         [['National Institute of Justice, The impact of false or misleading forensic evidence on wrongful convictions', 'https://nij.ojp.gov/topics/articles/impact-false-or-misleading-forensic-evidence-wrongful-convictions']])}
def forensic(i, W, X):
    if i not in LAB: return None
    a, s = LAB[i]
    b = pick(i, 'lb', 'A jury or a judge cannot repeat a laboratory test. They believe the person in the white coat, and the defence often cannot afford an expert of its own. If a case rests on a test, the lawyer should ask for the whole file from the laboratory and not only the one-page result. That file shows how big the sample was, who tested it, whether a second person checked it, and whether any of it is left to test again.',
        'Most laboratories do careful work. When one does not, the mistake goes into hundreds of cases before anyone sees it, because nobody outside checks. Ask whether the laboratory belongs to the police, whether an independent body inspects it, and whether the defence can have the sample tested somewhere else. If you were convicted on a test from a laboratory that later came under investigation, ask for a review. Nobody may write to tell you.')
    return ('bad', a + [b], s)

# ---------------------------------------------------------------- paying for your own cell
DRAP = ['Drápal, thesis on the costs of imprisonment, Charles University, Prague (2014)', 'https://moodle.prf.cuni.cz/pluginfile.php/46963/mod_data/content/2638/Jakub%20Dr%C3%A1pal3.pdf']
PAY = {'CZE': 'In the Czech Republic prisoners who work lose up to 32 per cent of their pay to the cost of their own imprisonment, up to 1,500 crowns a month. People held before a trial owe 45 crowns a day.',
 'SVK': 'In Slovakia prisoners who work hand over 55 per cent of their pay up to the official minimum needed to live, and 20 per cent of anything above it. People who support a family give 10 points less.',
 'AUT': 'In Austria the prison keeps 75 per cent of what a prisoner earns from work, to cover the cost of holding them.',
 'FIN': 'In Finland prisoners who work pay taxes and part of the cost of their food and upkeep out of their wages.',
 'ITA': 'In Italy prisoners owe part of the cost of their food and equipment, and the prison takes it out of their wages. A court can let somebody off.'}
PAY_OK = 'FRA ESP POL DEU'.split()
def pay_stay(i, W, X):
    if i in PAY_OK: return ('ok', 'according to a 2014 study, prisoners generally do not pay for their own imprisonment')
    if i not in PAY: return None
    b = pick(i, 'py', 'Pay for prison work is low to begin with. After the deduction there may be little left to send home, to pay back a victim or to save for the first month outside. People who come out owing money have one more reason to take the wrong kind of job. Ask the prison for a written statement of what it has taken, and ask the court whether it can cancel the debt.',
        'The court has already handed down the punishment. This adds a bill that the judge did not mention. A family may end up paying it, and the debt can still be there years after the person is free. Before you sign anything about prison work, ask what the prison will deduct and whether you will owe the rest when you leave.')
    return ('bad', [PAY[i] + ' That was the law in 2014, and the amounts may have changed since.', b], [DRAP])

# ---------------------------------------------------------------- the vote
HRWV = ['Human Rights Watch, The Sentencing Project and the ACLU, Out of Step: US Policy on Voting Rights in Global Perspective (June 2024)', 'https://www.hrw.org/report/2024/06/27/out-step/us-policy-voting-rights-global-perspective']
ACLU = [HRWV[0], 'https://assets.aclu.org/live/uploads/2024/06/Out-of-Step-U.S.-Policy-on-Voting-Rights-in-Global-Perspective.pdf']
V_IN = 'DZA AGO ARG BHR BLR BWA BRA BGR KHM COL CUB DOM ECU GNQ GMB GTM GNB HTI HUN IND JAM JPN KAZ KGZ MLI MRT MEX MNG NIC NER PNG PRY PER RUS SLE SGP KOR TJK THA TUR TKM GBR URY VEN VNM ZWE'.split()
V_AFTER = 'CMR SLV GIN ITA KWT LBN OMN PHL QAT RWA SEN LKA SYR'.split()
V_PERM = 'COG CIV MDG MAR TGO'.split()
V_OK = 'AZE BGD CAN HRV CZE DNK FIN GHA ISL IRN IRL ISR JOR LVA LTU MNE MOZ NAM NPL NGA MKD PAK SRB SVN SVK ZAF ESP SDN SWE CHE TWN TZA UGA UKR ZMB'.split()
_old_vote = WT.GENS['disenfranch']
def disenfranch(i, W, X):
    r = _old_vote(i, W, X); nm = X['pname'](i)
    if r: return r
    if i in V_OK: return ('ok', 'according to a 2024 study by Human Rights Watch and two other groups, people with a conviction hardly ever lose the vote')
    how = 'takes the vote away from people while they are in prison' if i in V_IN else 'takes the vote away from people in prison, and for a time after they come out' if i in V_AFTER else 'can take the vote away for good from people with a conviction' if i in V_PERM else None
    if not how: return None
    a = 'According to a 2024 study by Human Rights Watch and two other groups, %s %s.' % (nm, how)
    b = 'So people who know the police, the courts and the prisons at first hand cannot vote on how they are run. Check three things in the electoral law. Which crimes does it cover? Does it last only as long as the sentence? Does the vote come back by itself, or do you have to apply for it? Many people can vote again and do not know it, because nobody tells them.'
    return ('bad', [a, b], [ACLU])

# ---------------------------------------------------------------- small additions to subjects already on the map
WT.FINES.update({
 'AUS': 'In Australia people go to prison when they do not pay a fine, and Aboriginal and Torres Strait Islander people are among them more often than others.',
 'SVN': 'In Slovenia a court can turn an unpaid fine into days in prison, and there is no community service to do instead.'})
BEG = ['Wikipedia, Begging', 'https://en.wikipedia.org/wiki/Begging']; VAGW = ['Wikipedia, Vagrancy', 'https://en.wikipedia.org/wiki/Vagrancy']
VAG = {'QAT': 'In Qatar begging can mean up to a year in prison. The limit was three months until 2006. The state also keeps the money that the person collected.',
 'DNK': 'In Denmark somebody who goes on begging after a warning from the police can get up to six months in prison. Since 2017 a court can give 14 days for begging that makes other people feel unsafe.',
 'IND': 'In India the city of Mumbai uses a law from 1959 that sends people who beg to a closed "beggar home" for one to ten years. A court struck down most of the same law in Delhi in 2018.',
 'HUN': 'Hungary bans begging everywhere in the country.',
 'BGR': 'In Bulgaria the penal code makes it a crime to beg as a way of life.',
 'ROU': 'In Romania a 1991 law forbids people who are able to work from begging again and again.',
 'POL': 'In Poland somebody who begs can get a fine, and somebody who sends a child to beg can be locked up.',
 'GBR': 'In England and Wales a law from 1824 still makes it an offence to beg. The punishment is a fine.'}
VAGOK = {'GRC': 'parliament repealed the crime of begging in 2018', 'BEL': 'parliament repealed the crime of having no home in 1993', 'RUS': 'having no home has not been a crime since 1991', 'FIN': 'parliament repealed the laws against having no home in 1987'}
_old_vag = WT.GENS['vagrancy']
def vagrancy(i, W, X):
    if i in VAGOK: return ('ok', VAGOK[i])
    if i not in VAG: return _old_vag(i, W, X)
    b = pick(i, 'vb', 'People beg because they need to eat that day. A fine they cannot pay or a night in a cell leaves them poorer, and the next day they are back. The money that the state spends on the arrest, the cell and the hearing would pay for a good many meals.',
        'A law like this takes poverty off the street without doing anything about it. People move to places where nobody sees them, which are more dangerous, and further from a clinic or a shelter. A record can then keep them out of a job or a flat. If the police move you on, ask which law they are using. Local groups for homeless people often know a lawyer who will take the case for nothing.')
    return ('bad', [VAG[i], b], [BEG])
WT.IN.PRIVATE['KOR'] = ('In South Korea a private foundation runs one prison for adults, Somang in Yeoju. It opened in December 2010 and holds up to 400 people.', ['Wikipedia, Private prison', 'https://en.wikipedia.org/wiki/Private_prison'])
_old_priv = WT.GENS['private_prisons']
def private(i, W, X):
    if i == 'ISR': return ('ok', 'the supreme court ruled in 2009 that private prisons are against the law')
    if i == 'CAN': return ('ok', 'the three private places of detention that the country tried have closed or gone back to the state')
    return _old_priv(i, W, X)
PREV = ['Wikipedia, Preventive detention', 'https://en.wikipedia.org/wiki/Preventive_detention']
AFT = {'SGP': 'In Singapore a law passed in 2024 lets the state keep somebody it considers dangerous in prison after the sentence is over. There is no end date, and a review takes place once a year.',
 'NZL': 'In New Zealand a judge can give somebody over 18 a sentence with no end date for a serious violent or sexual crime. The first chance of parole comes after at least five years. For people who have finished an ordinary sentence, a court can also order that the state go on holding them.'}
_old_aft = WT.GENS['aftersent']
def aftersent(i, W, X):
    r = _old_aft(i, W, X)
    if r or i not in AFT: return r
    return ('bad', [AFT[i], 'Some of these people have done terrible things and might do them again. Nobody can measure that exactly. If an official lets somebody out and it goes wrong, people will blame that official, so it is easier to say no. Since there is no end date, everything depends on the reviews. Ask how often the review takes place, whether the person gets a lawyer and an independent doctor for it, and how many people went home last year.'], [PREV])

# ---------------------------------------------------------------- Prison Insider country profiles, the page on security, order and discipline
PIN = {'DEU': ('Germany', 'allemagne-2024'), 'NLD': ('the Netherlands', 'pays-bas-2024'), 'NOR': ('Norway', 'norvege-2025'), 'ITA': ('Italy', 'italie-2025'), 'ESP': ('Spain', 'espagne-2025'), 'LBN': ('Lebanon', 'liban-2022'),
 'MAR': ('Morocco and Western Sahara', 'maroc-et-sahara-occidental-2025'), 'ROU': ('Romania', 'roumanie-2022'), 'BEL': ('Belgium', 'belgique-2025'), 'COG': ('Republic of the Congo', 'republique-du-congo-2025'), 'CIV': ("Cote d'Ivoire", 'cote-d-ivoire-2025'),
 'GBR': ('England and Wales', 'royaume-uni-2025'), 'POL': ('Poland', 'pologne-2025'), 'PRT': ('Portugal', 'portugal-2025'), 'TUR': ('Turkiye', 'turkiye-2025'), 'TUN': ('Tunisia', 'tunisie-2025'), 'ZAF': ('South Africa', 'afrique-du-sud-2025')}
def PINS(i): return ['Prison Insider, %s: security, order and discipline (%s)' % (PIN[i][0], PIN[i][1][-4:]), 'https://www.prison-insider.com/en/countryprofile/%s?s=securite-ordre-et-discipline' % PIN[i][1]]
SOL7 = {
 'DEU': 'In Germany a prison can shut somebody in a cell alone for up to four weeks as a punishment. Isolation for security can go on much longer. In August 2022 the justice minister of Lower Saxony said that five people there had been alone for over a year.',
 'NOR': 'In Norway isolation as a punishment ends after 24 hours. The long stays have other names. A prison can keep somebody apart as a precaution for up to a year, and a special high-security regime can last for several years. In 2025 the Council of Europe committee that inspects prisons said that the people held this way still had too little real contact with others.',
 'LBN': 'In Lebanon a prison can keep somebody in solitary confinement for 4 to 30 days as a punishment.',
 'MAR': 'In Morocco the governor of a prison can put somebody in solitary confinement for up to 45 days. Nobody there may have a visit.',
 'COG': 'In the Republic of the Congo solitary confinement as a punishment can last up to 30 days.',
 'CIV': "In Cote d'Ivoire the limit for a punishment is 15 days. A judge can also send somebody into solitary for a month, and can renew it, if the prison says that the person cannot live with others. Many people stay longer than the law allows.",
 'GBR': 'In England and Wales the governor of a prison can lock somebody up alone for up to 21 days as a punishment. Isolation for other reasons has no fixed end. One man had spent over 1,300 days in a row alone by January 2025, for more than 22 hours a day.',
 'PRT': 'In Portugal a prison can punish somebody with up to 30 days alone in their own cell, or up to 21 days in a punishment cell.',
 'TUN': 'In Tunisia each stay in a punishment cell can last ten days at most. The law puts no limit on how many stays a person can get.'}
VIS7 = {
 'NLD': 'In the Netherlands a prison can stop visits for up to four weeks as a punishment, if what happened had to do with the visitor.',
 'ESP': 'In Spain a prison can cut down calls and visits for up to a month as a punishment. People who are in a punishment cell have no visits from their family.',
 'LBN': 'In Lebanon a prison can stop visits as a punishment.',
 'MAR': 'In Morocco somebody in solitary confinement cannot have visits, and that can last up to 45 days. As a punishment the prison can also put a partition between a prisoner and the family for up to three months.',
 'BEL': 'In Belgium a prison can limit or stop contact with visitors for up to 30 days as a punishment. Sometimes that means seeing your children through a sheet of glass.',
 'COG': 'In the Republic of the Congo a prison can limit access to the visiting room for up to a month as a punishment.',
 'CIV': "In Cote d'Ivoire a prison can ban everybody but the lawyer from visiting for up to a month. Somebody in solitary confinement gets no visits, letters, parcels or calls.",
 'GBR': 'In England and Wales a prison can cut down visits when it moves somebody to a lower grade for bad behaviour.',
 'POL': 'In Poland somebody in a punishment cell can have no visits and no phone calls. That can last up to 28 days.',
 'PRT': 'In Portugal somebody in a punishment cell has no visits unless the warden makes an exception. That can last up to 21 days.',
 'TUR': 'In Turkey a prison can restrict contact with the outside for up to three months as a punishment. Children can lose open visits, where nothing separates them from the family, for up to 60 days.',
 'TUN': 'In Tunisia a prison can stop visits for up to 15 days as a punishment.'}
STRIP7 = {
 'DEU': 'In Germany staff can make people undress for a search as a routine, without suspecting that particular person. They have to do it in two stages, so that nobody is completely naked.',
 'NLD': 'In the Netherlands prisoners had to take everything off at once and squat. The Council of Europe committee that inspects prisons found that in 2022, although it had already told the country to change this.',
 'ITA': 'In Italy the prison rules allow staff to search people naked and to search inside the body. Prison guards do that second kind of search themselves, and not a doctor.',
 'ESP': 'In Spain prisons regularly strip-search people whom they suspect of using or selling drugs. In 2022 the national inspectors found that the staff did not always use a private room.',
 'MAR': 'In Morocco the law lets a prison search people as often as the warden thinks is necessary.',
 'BEL': 'Belgium\'s constitutional court banned routine strip searches in 2014, and prisons still do them. In March 2023 a court in Brussels ruled that making everybody squat during a search is against the law.',
 'ROU': 'In Romania staff search everybody naked before they enter prison.',
 'CIV': "In Cote d'Ivoire local groups report that other prisoners search the people who have just arrived, also inside the body, while a guard looks on.",
 'GBR': 'In England and Wales officers may not search inside the body, but the ban does not always hold.',
 'POL': 'In Poland some prisoners have to undress and squat. The national inspectors reported it in 2022, and said a year earlier that prisoners had no real way to challenge a search.',
 'PRT': 'In Portugal women in two prisons, Santa Cruz do Bispo and Tires, told inspectors from the Council of Europe in 2022 about frequent strip searches. Staff nearly always made them squat, sometimes several times.',
 'ZAF': 'In South Africa the national human rights commission says that some prisons give people too little privacy during a search. There are also many reports of sexual abuse during searches.'}
def _pin(i, t): return 'According to the prison charity Prison Insider, ' + (t[0].lower() + t[1:] if t.startswith('In ') else t)
_old_sol = WT.GENS['solitary']; _old_vis = WT.GENS['visits']; _old_strip = WT.GENS['strip_search']
def solitary(i, W, X):
    r = _old_sol(i, W, X)
    if r or i not in SOL7: return r
    b = pick(i, 's7', 'The United Nations rules for prisons say that nobody should be kept alone like this for more than 15 days in a row. After about that long, 22 hours a day with no one to talk to begins to do lasting harm to the mind. Stays one after the other do the same harm as one long stay. Ask the prison for its register of isolation, and add the days up.',
        'People who have been alone for weeks talk to themselves, cannot sleep, and hurt themselves. That is why the United Nations rules for prisons stop at 15 days in a row. The name that the prison gives it makes no difference to the person inside. Ask who ordered it, when it ends and who can overrule the decision, and get the answers in writing.')
    return ('bad', [_pin(i, SOL7[i]), b], [PINS(i), X['MANDELA']])
def visits(i, W, X):
    r = _old_vis(i, W, X)
    if r or i not in VIS7: return r
    b = pick(i, 'v7', 'The United Nations rules for prisons say that a prison must not take away contact with the family as a punishment. It may only limit contact for a short time, and only when it has to for safety. A child who cannot see a parent for a month has done nothing wrong, and gets the punishment too. If a prison turns you away at the gate, ask for the decision in writing, with the date it ends.',
        'This punishes the people at home as well. They may have paid for a bus across the country before anybody told them. The United Nations rules for prisons do not allow a ban on family contact as a punishment, and people who keep in touch with their family are less likely to go back to prison. Ask for the decision in writing. A lawyer can usually still get in, and can carry news both ways.')
    return ('bad', [_pin(i, VIS7[i]), b], [PINS(i), X['MANDELA']])
def strip(i, W, X):
    r = _old_strip(i, W, X)
    if r or i not in STRIP7: return r
    b = pick(i, 'st', 'Prisons do have to stop knives and drugs from coming in. There are ways to do that without making people undress, such as a scanner. Somebody who has been through a rape can live through it again each time. If it happens to you, write down the date, who was in the room and the reason they gave.',
        'A search like this should be rare. The United Nations rules say that staff should do it only when they really have to, in private, and that the person who does it should be the same sex as you. You can ask for the written record of the search. The rules say that the prison has to keep one.')
    return ('bad', [_pin(i, STRIP7[i]), b], [PINS(i), X['MANDELA']])
WT.GENS.update(solitary=solitary, visits=visits, strip_search=strip)

WT.GENS.update(mand_min=mand_min, forfeit=forfeit, psych=psych, forensic=forensic, pay_stay=pay_stay, disenfranch=disenfranch, vagrancy=vagrancy, private_prisons=private, aftersent=aftersent)
