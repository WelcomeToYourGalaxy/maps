# -*- coding: utf-8 -*-
"""January 2027, ninth round. Imported by build.py after round8.
Five worldwide subjects: strikes and unions (ITUC index 2026), campaign groups (V-Dem csreprss, already in data/world.json), military service, HIV, and laws on dress and gender.
Then unpaid fines in about 35 more countries, people held after their sentence in 5 and strip searches in 3, each with its own source."""
import worldtext as WT
pick = WT.pick
S = lambda t: t.split()

# ---------------------------------------------------------------- strikes and unions. Ratings typed from the ITUC Global Rights Index 2026. Botswana is left out: the report rates it in two places
ITUC = ['International Trade Union Confederation, Global Rights Index 2026', 'https://www.uniontounion.org/sites/default/files/2026-05/EN.%20ITUC%20Global%20Right%20Index%202026.pdf']
RAT = {6: S('AFG BDI CAF HTI LBY MMR PSE SOM SSD SDN SYR YEM'),
 5: S('DZA ARG BHR BGD BLR KHM CHN COL ECU EGY ERI SWZ GTM HND HKG IND IDN IRN IRQ JOR KAZ KOR KWT KGZ LAO MYS MRT NGA PAK PAN PHL QAT RUS SAU THA TUN TUR UKR ARE VEN ZWE'),
 4: S('ALB AGO BEN BRA BFA CMR TCD COD CRI DJI SLV ETH FJI GEO GRC GIN GNB HUN ISR KEN LBN LSO LBR MDG MLI NER MKD PER SEN SRB SLE LKA TZA TTO UGA USA VNM ZMB'),
 3: S('ARM BHS BEL BLZ BOL BIH BGR CAN CHL COG CIV FRA GAB JAM MUS MEX MNE MAR MOZ NAM NPL OMN PRY POL ROU RWA ZAF CHE TGO GBR'),
 2: S('AUS BRB HRV CZE DOM EST FIN GHA ITA JPN LVA LTU MWI MDA NLD NZL PRT SGP SVK ESP TWN'), 1: S('AUT DNK DEU ISL IRL NOR SWE URY')}
RATE = {i: r for r, l in RAT.items() for i in l}
UFACT = {
 'IDN': 'The police detained over 4,000 people during protests across the country, and prosecutors charged almost 1,000 of them.', 'COD': 'The police arrested a union leader, Armand Osase, because he asked for the back pay of transport staff.',
 'IRQ': 'The police arrested three people at a protest outside the Basra Oil Company. They wanted permanent jobs.', 'SAU': 'The state detained migrant building workers after they protested because nobody had paid their wages.',
 'DZA': 'A court sentenced the union leader Ali Mammeri to 15 years in prison, and a higher court made it 10.', 'HKG': 'The union leader Lee Cheuk-yan is in prison. Another, Christopher Mung, lives abroad because there is a warrant for his arrest.',
 'BLR': 'At least 20 union activists are in prison.', 'MLI': 'Men took away Cheick Oumar Diallo, who used to work for the water company. He is still held, and nobody may speak to him.', 'VEN': 'The police arrested the union leader José Elías Torres in November 2025 and held him until February 2026.',
 'ETH': 'A doctor, Daniel Fentaneh, went to prison after health workers protested over their conditions.', 'ECU': 'The police detained 206 people during a strike of 31 days over the price of fuel.', 'PAN': 'The police arrested members of the builders\' union, and prosecutors charged a union leader over a strike.',
 'USA': 'In June 2025 the police arrested the union leader David Huerta at a protest against immigration raids.', 'LBR': 'Over 60 workers lost their jobs after a strike, and the police detained several of them.', 'ZWE': 'The police arrested leaders of the teachers\' unions during strikes and protests.',
 'MDG': 'Two union representatives went to prison for collecting signatures at work.', 'MMR': 'The army arrested the union leader Myo Aye, and nine more members of that union are in detention.', 'ALB': 'The police detained miners who were on strike.', 'TUR': 'Prosecutors bring terrorism charges against union leaders.',
 'UKR': 'Courts put union leaders under house arrest.', 'AGO': 'The police arrested union members without a proper reason.', 'MOZ': 'The police beat and arrested people on strike.', 'MAR': 'A law from 2025 lets the state punish people who organise or join a strike.', 'GNB': 'The soldiers who run the country banned strikes and protests.',
 'NGA': 'The police arrested and held union members without a proper reason.', 'BEL': 'Courts have convicted people on lawful strikes of blocking a road.', 'FRA': 'Prosecutors charged Sophie Binet, the head of the CGT union, over something she said on the radio.'}
def union(i, W, X):
    r = RATE.get(i); nm = X['pname'](i)
    if not r: return None
    if r == 1: return ('ok', 'the world federation of trade unions puts it in its best group for 2026, where workers only now and then lose their rights')
    if r == 2: return ('ok?', '')
    a = {6: 'In %s workers have no real rights, because the law itself has broken down.', 5: 'In %s the law may mention unions and strikes, and workers cannot use those rights in practice.',
         4: 'In %s the government and employers keep trying to silence workers and weaken their unions.', 3: 'In %s the government or employers regularly interfere with unions, or fail to protect the people in them.'}[r] % nm
    a += ' The world federation of trade unions gives it the %s of its six ratings for 2026.' % {6: 'worst', 5: 'second worst', 4: 'third worst', 3: 'fourth worst'}[r]
    if i in UFACT: a += ' ' + UFACT[i]
    b = pick(i, 'u9', 'A strike is the one thing that people with no money have to bargain with. Employers know it, and so do governments. The charge is rarely "striking". It is blocking a road, damaging property or disturbing the peace, and it usually lands on the two or three people who spoke up first.',
             'One arrest outside the gate can end a dispute that a year of talks could not. The others have rent to pay, and they can see what happened to the person at the front. Even if a court later drops the case, that person has lost the job.')
    b += ' Before you stop work, find out what notice the law asks for and give it in writing, because a missing letter is the usual excuse for calling a strike illegal. Agree beforehand who will phone the lawyer and who will look after the children of anyone the police take. Unions in other countries do write letters about cases like this, and it helps.'
    return ('bad', [a, b], [ITUC])

# ---------------------------------------------------------------- campaign groups and charities (V-Dem v2csreprss, 0 worst to 4 none)
def groups(i, W, X):
    k = W[i].get('vd', {}).get('csreprss'); nm = X['pname'](i)
    if k is None: return None
    if k == 4: return ('ok', 'according to the specialists V-Dem asks, people can set up groups, join them and criticise the government without trouble')
    if k == 3: return ('ok?', '')
    a = {0: 'In %s the government hunts down the members of independent groups, and even people it only imagines are members. It wants to get rid of these groups altogether.',
         1: 'In %s the government arrests and tries people from groups that oppose it, although they have done nothing unlawful. It also breaks up their meetings and raids their offices.',
         2: 'In %s the government makes groups that oppose it pay for it. It fines them, gets people sacked, or buries the group in paperwork until it gives up.'}[k] % nm
    a += ' That is what specialists told the V-Dem project about 2025.'
    b = pick(i, 'g9', 'These are ordinary groups: people who give out food, watch an election, or visit prisoners. They are often the only ones who write down what happens in a police station. Once they are gone, the abuse goes on and nobody outside hears about it.',
             'The case is seldom about what the group actually did. It is about a licence that ran out, money from abroad or a form that nobody filed. Small groups have no accountant and no lawyer, so nearly all of them have got something wrong somewhere.')
    b += ' If you run a group like this, keep your papers in order and a copy of them in another place. Do not keep a list of members on a phone or a computer that the police could take. Front Line Defenders, in Dublin, has an emergency phone line for people who are threatened over this kind of work.'
    return ('bad', [a, b], [WT.VD])

# ---------------------------------------------------------------- made to serve in the army
CONS = ['Wikipedia, Conscription, table by country', 'https://en.wikipedia.org/wiki/Conscription']
NOCONS = set(S('''AFG ALB AND ATG AUS BHS BHR BGD BRB BEL BTN BIH BWA BRN BGR BFA BDI CMR CAN CAF TCD COM COG CIV CZE COD DJI DMA DOM ECU SLV GNQ SWZ ETH FJI FRA GAB GMB GHA GRD GIN GUY HTI HND HUN ISL IND IDN IRQ
 IRL ITA JAM JPN KEN KIR XKX LBN LSO LBR LIE LUX MDG MWI MYS MDV MLT MRT MUS FSM MCO MNE NAM NRU NPL NLD NZL NIC NGA MKD OMN PAN PLW PAK PNG PER PHL POL PRT ROU RWA LCA KNA VCT WSM SMR STP SAU SYC SLE SVK SVN
 SLB SOM ZAF ESP LKA SUR SYR TGO TON TTO TUV UGA GBR USA URY VUT YEM ZMB ZWE ARG BLZ DEU'''))
ALTOK = S('AUT CHE DNK EST SWE HRV NOR BRA CHN SRB')   # a civilian choice, nobody forced in practice, or only a register
BOTH = set(S('BEN CUB ERI GNB MLI MAR MOZ MMR PRK SEN SDN VEN'))
MEN = S('DZA AGO ARM AZE BLR KHM CHL COL CYP EGY FIN GEO GRC GTM IRN ISR JOR KAZ KWT KGZ LAO LVA LBY LTU MDA MNG PRY QAT RUS SGP KOR SSD TWN TJK THA TUN TUR TKM UKR ARE UZB VNM')
FEW = {'BOL': 'In Bolivia the army can call people up in a year when too few volunteer.', 'CPV': 'In Cape Verde the state picks some young men and women for compulsory military service.', 'MEX': 'In Mexico a ballot decides which young men have to do military service.',
 'NER': 'In Niger the state can pick unmarried men and women for compulsory military service.', 'TZA': 'In Tanzania the state picks some young people for two years of public service.', 'TLS': 'In East Timor a law from 2020 allows compulsory military service for men and women.', 'LTU': 'In Lithuania the army has to find 3,000 to 4,000 conscripts a year. Most come forward themselves, and up to one in ten does not.'}
UN13 = ['Office of the United Nations High Commissioner for Human Rights, report on conscientious objection to military service, A/HRC/56/30 (2024)', 'https://digitallibrary.un.org/record/4047903/files/A_HRC_56_30-EN.pdf']
JW = ["Jehovah's Witnesses, members in prison around the world (December 2026)", 'https://www.jw.org/en/news/region/global/jehovahs-witnesses-in-prison/']
EBCO = ['European Bureau for Conscientious Objection, Annual Report 2025', 'https://neu.bv-opfer-ns-militaerjustiz.de/uploads/Dateien/PB2026/EBCO2026Annual_Report_2025.pdf']
EBC4 = ['European Bureau for Conscientious Objection, Annual Report 2024', 'https://mirfrance.org/MIR/wp-content/uploads/2025/06/2025-06-05-EBCO_Annual_Report_2024.pdf']
USC = ['United States Commission on International Religious Freedom, factsheet on conscientious objection (2020)', 'https://www.uscirf.gov/sites/default/files/2020%20Legislation%20Factsheet%20-%20Conscientious%20Objection%20v3_0.pdf']
CX = {
 'ERI': ("The law says 18 months, and in practice it often has no end. In December 2026 the Jehovah's Witnesses counted 64 of their members in prison, some of them for refusing the army. No court had charged or sentenced any of them.", [JW]),
 'SGP': ("In December 2026 the Jehovah's Witnesses counted 12 of their members in prison for refusing. Four of them were serving a second sentence for the same thing.", [JW]),
 'UKR': ("Courts have sent people to prison for refusing on grounds of faith, and the state says that the right to refuse does not hold during the war. In December 2026 the Jehovah's Witnesses counted 20 members in prison for it and 13 more waiting for a trial.", [JW, UN13]),
 'RUS': ('Somebody who objects can ask for civilian work instead. That does not seem to hold for people called up for the war, so they can face a criminal charge.', [UN13]),
 'ARM': ('Somebody who objects can do civilian work for 36 months, which is twice as long as the 18 months in the army. Refusing both means three to six years in prison.', [EBCO]),
 'AZE': ('The constitution lets people do something else instead, and no law says how. Refusing can mean two years in prison, and three to six years in a war.', [EBC4, USC]),
 'BLR': ('Somebody who objects can do civilian work, and it lasts 36 months instead of 18. Refusing that too can mean up to five years in prison.', [EBCO, EBC4]),
 'KOR': ('About 19,000 people went to prison for refusing between the 1950s and 2018, when the top court put a stop to it. People who object now work in a prison for 36 months. Experts from the United Nations called that a punishment.', [USC]),
 'TUR': ('There is no civilian choice. The state prosecutes people who refuse, and the defence ministry has written to their employers, which has cost some of them their jobs.', [USC]),
 'TKM': ('There is no civilian choice, and for years courts sent people who refused to prison as a matter of routine. The longest sentence on record in a 2020 report was four years.', [USC]),
 'TJK': ('A law mentions a civilian choice, and in 2020 there was still none in practice.', [USC]), 'CUB': ('In 2020 the law had no place for people who object.', [USC]),
 'KGZ': ('Only members of a registered religious group that forbids weapons can refuse.', [USC]), 'UZB': ('Only members of a registered religious group can refuse.', [UN13]),
 'FIN': ('Civilian service is open to everyone. Somebody who refuses that too still faces a prosecution.', [UN13]), 'COL': ('The constitutional court ruled in 2009 that people may refuse on grounds of conscience.', [UN13]),
 'EGY': ('Somebody who refuses may not get a passport.', [UN13]),
 'ISR': ('The duty falls on Jewish men and women and on Druze and Circassian men.', []), 'MMR': ('The army began to use the law in February 2024, in the middle of the war.', []), 'THA': ('Students can avoid it with three years of training as reservists.', []),
 'TWN': ('There is a civilian choice.', []), 'CYP': ('There is a civilian choice.', []), 'ARE': ('There is a civilian choice.', [])}
def conscript(i, W, X):
    nm = X['pname'](i)
    if i in NOCONS: return ('ok', 'according to the country table on Wikipedia, the army does not force anybody to join at the moment')
    if i in ALTOK: return ('ok?', '')
    if i not in MEN and i not in BOTH and i not in FEW: return None
    a = FEW.get(i) or ('In Israel young people have to serve in the army.' if i == 'ISR' else 'In %s young %s have to serve in the armed forces.' % (nm, 'men and women' if i in BOTH else 'men'))
    x, s = CX.get(i, ('', []))
    if x: a += ' ' + x
    b = pick(i, 'c9', 'Some people will not carry a gun because of their religion. Others simply do not want to shoot anybody, or do not believe in this army or this war. Where there is no other way to serve, they have to hide, leave the country or go to prison. It falls hardest on families who cannot pay a doctor for a certificate.',
             'Nobody has been robbed or hurt when a person says no to the army. Still, many countries try them as criminals, often in front of soldiers. In some places the army calls the same person up again after the sentence, and they go back to prison for the same answer.')
    b += ' If you mean to refuse, say so in writing before you put on a uniform, and give your reasons in your own words. It is much harder once the army counts you as a soldier. War Resisters\' International, in London, has helped people with this since 1921 and knows lawyers in many countries.'
    return ('bad', [a, b], [CONS] + s)

# ---------------------------------------------------------------- HIV. Countries with at least one case on record up to the end of 2021. The report does not name every country with such a law, so the others have no answer
AHJ = ['HIV Justice Network, Advancing HIV Justice 4 (July 2022)', 'https://www.hivjustice.net/wp-content/uploads/2022/07/AHJ4_EN.pdf']
HSP = S('BMU PRY AGO COG COD GHA KEN LSO NER NGA UGA KHM CHN PNG SGP KOR TWN QAT ARM AZE BLR KAZ KGZ MDA POL ROU RUS TJK UKR UZB USA')
HGE = S('CAN ARG BRA MEX PER TTO AUT BEL CYP CZE FIN FRA DEU GBR GRC HUN ISL IRL ITA MLT NLD NOR PRT SVN ESP SWE CHE BWA CMR ETH GAB GMB MWI MUS SOM ZAF ZMB AUS BTN IND MDV NZL ISR MAR ARE EST TUR')
HN = {'UZB': 231, 'RUS': 157, 'BLR': 106, 'USA': 77, 'FRA': 11, 'IND': 11, 'GBR': 10, 'AUS': 7, 'CAN': 7, 'SGP': 6}
def hiv(i, W, X):
    nm = X['pname'](i)
    if i == 'ZWE': return ('ok', 'parliament ended the special crime of passing on HIV in 2022')
    if i == 'DNK': return ('ok', 'the government suspended the law on passing on HIV in 2011')
    if i in HSP: a = 'In %s a law written only about HIV makes it a crime to put somebody at risk of it, or to pass it on. Courts have used it.' % nm if i != 'USA' else 'In the United States many states have a law written only about HIV, and courts in 21 of them had used one by the end of 2021.'
    elif i in HGE: a = 'In %s no special law is needed. Prosecutors have charged people with HIV under ordinary laws, such as the one on assault.' % nm
    else: return None
    if i in HN: a += ' The HIV Justice Network found at least %d cases between 2019 and 2021.' % HN[i]
    b = pick(i, 'h9', 'In many of these cases nobody caught anything. The crime is not having said it, or only having taken a risk. Somebody on treatment that works cannot pass HIV on through sex at all, and many of these laws are older than that treatment.',
             'You can only break most of these laws if you know that you have HIV. So the law tells people that it is safer not to take a test, and that is how the virus gets around. It also gives an angry former partner something to take to the police.')
    b += ' If you have HIV, keep your test results and your prescriptions, because a low count in the blood is the best evidence that you have. Do not explain anything to the police before you have talked to a lawyer. Local HIV groups often know one, and some will also help you to tell a partner in a way that you can prove later.'
    return ('bad', [a, b], [AHJ])

# ---------------------------------------------------------------- laws on dress and gender. 14 countries on the Human Dignity Trust's map, and Tonga from Human Rights Watch
HDT = ['Human Dignity Trust, Map of Countries that Criminalise LGBT People, filter for gender expression', 'https://www.humandignitytrust.org/lgbt-the-law/map-of-criminalisation/?type_filter=crim_gender_exp']
HRG = ['Human Rights Watch, #OUTLAWED: The Love That Dare Not Speak Its Name', 'https://features.hrw.org/features/features/lgbt_laws']
TRN = {'BRN': 'In Brunei it is a crime to "pose as" somebody of another sex.', 'OMN': 'In Oman it is a crime to "imitate" somebody of another sex.', 'MYS': 'In Malaysia every state has a religious law against "posing as" somebody of another sex.',
 'SAU': 'Saudi Arabia has no written law about this, and the police still arrest people for the way they dress.', 'SSD': 'In South Sudan a man who dresses as a woman commits a crime.', 'MWI': 'In Malawi a man can commit an offence by wearing his hair long.',
 'TON': 'In Tonga it is a crime for a man to present himself as a woman while asking for sex in public.', 'ARE': 'In the United Arab Emirates it is a crime for a man to enter a place for women dressed as one. Courts have used that law against transgender people.',
 'NGA': 'In the north of Nigeria, religious law punishes men who dress as women.'}
for _i in S('IDN LBN MMR QAT LKA GMB'): TRN[_i] = None
def trans(i, W, X):
    if i not in TRN:
        if i in ('JOR', 'KWT', 'IRN'): return None       # sources differ
        return ('ok', 'two lists of countries that punish people for how they dress or live as a man or a woman do not include it, though the police may use other laws') if i in X['UN193'] else None
    a = TRN[i] or 'In %s the police can use the law against somebody who dresses or lives as a man or a woman and was not registered as one at birth. It is one of 14 countries on the list that a group of lawyers, the Human Dignity Trust, keeps.' % X['pname'](i)
    b = pick(i, 't9', 'For a transgender person, who lives as a different sex from the one on the birth certificate, this means that getting dressed in the morning is already the offence. Nobody has to complain. An officer only has to look at somebody at a checkpoint, and then the clothes are the evidence.',
             'A law like this has no victim. What it does have is a person whom any officer can stop, search and ask for money. After the arrest it gets worse, because the police often put a transgender woman in a cell full of men.')
    b += ' If the police take you, ask for the exact law, say nothing about your private life, and ask for a cell on your own. Keep the number of a lawyer you trust in your head, because an officer may read your phone. Local groups often know which lawyers will take such a case, and they do not advertise it.'
    return ('bad', [a, b], ([HRG] if i == 'TON' else [HDT, HRG] if TRN[i] else [HDT]))

# ---------------------------------------------------------------- unpaid fines: each country from its own law, mostly as quoted in the University of Nottingham's database
def CJ(n, k, nm): return ['University of Nottingham, Cooperation and Judicial Assistance Database, national law of %s' % nm, 'https://cjad.nottingham.ac.uk/en/state/%d/keyword/%d/' % (n, k)]
FIAC = ['FIACAT, report on petty offences in five African countries (in French)', 'https://fiacat.org/attachments/article/3300/Rapport%20d%C3%A9lits%20mineurs%20FR.pdf']
af = 'In %s people who cannot pay a fine end up in detention as a matter of course. That is what a study of petty offences in five African countries found.'
FN9 = {
 'TZA': ('In Tanzania prison for an unpaid fine runs from 14 days, for up to 5,000 shillings, to two years for more than 500,000. It ends as soon as somebody pays.', CJ(132, 213, 'Tanzania')),
 'AZE': ('In Azerbaijan a court can turn a fine into community work or prison if it decides that somebody is dodging it on purpose.', CJ(155, 213, 'Azerbaijan')),
 'GEO': ('In Georgia a court can turn an unpaid fine into community work, house arrest or prison. Every 50 lari counts as one day of house arrest or four hours of work.', CJ(55, 213, 'Georgia')),
 'GRD': ('In Grenada a court can send somebody to prison for not paying a fine. Paying a part of it makes the time shorter.', CJ(168, 551, 'Grenada')),
 'EST': ('In Estonia a bailiff tries to collect an unpaid fine first. If that fails, a court can replace it with prison.', CJ(49, 551, 'Estonia')),
 'KIR': ('In Kiribati the prison term for an unpaid fine depends on the amount. It can be up to seven days for two dollars or less, and up to a year for larger sums.', CJ(174, 551, 'Kiribati')),
 'KGZ': ('In Kyrgyzstan a court replaces a fine with prison if nobody has paid it after three months.', CJ(74, 551, 'Kyrgyzstan')),
 'LTU': ('In Lithuania somebody with no money can work the fine off. A court can lock up somebody who avoids paying.', CJ(79, 551, 'Lithuania')),
 'MLT': ('In Malta one day in prison stands for 35 euros of an unpaid fine. The longest term is between six months and two years, depending on the size of the fine.', CJ(85, 551, 'Malta')),
 'MDA': ('In Moldova a court can turn a fine into prison if somebody refuses to pay it. Somebody who cannot pay can do community work instead.', CJ(89, 551, 'Moldova')),
 'MNE': ('In Montenegro one day in prison stands for 25 euros of an unpaid fine, up to six months, or a year for the largest fines. For a smaller fine a court can order community work instead.', CJ(92, 551, 'Montenegro')),
 'NAM': ('In Namibia a court can take the property of somebody who has not paid a fine. If that is not enough, it can send them to prison.', CJ(95, 551, 'Namibia')),
 'RUS': ('In Russia a court can replace a fine with a harsher punishment, prison included, if it decides that somebody is dodging it on purpose.', CJ(110, 551, 'Russia')),
 'LCA': ('In Saint Lucia an unpaid fine can mean up to six months in prison in a lower court, and up to a year after a serious case.', CJ(112, 551, 'Saint Lucia')),
 'SYC': ('In Seychelles a court that orders a fine can also say how long the person goes to prison if they do not pay. It ends as soon as somebody pays.', CJ(119, 551, 'Seychelles')),
 'SLE': ('In Sierra Leone the court sends officers to take the goods of somebody who has not paid a fine. It can keep the person in a cell while they look.', CJ(120, 551, 'Sierra Leone')),
 'SVK': ('In Slovakia the judge can set a prison term of up to five years next to a fine. The person serves it if they get in the way of the payment on purpose.', CJ(121, 551, 'Slovakia')),
 'TJK': ('In Tajikistan a court can turn a fine into compulsory work or confinement. That goes for people who avoid paying and for people who cannot pay.', CJ(131, 551, 'Tajikistan')),
 'MKD': ('In North Macedonia a fine counts in days of income. One unpaid day means one day in prison, up to six months.', CJ(158, 551, 'North Macedonia')),
 'TLS': ('In East Timor officers take the property of somebody who has not paid a fine. If that does not cover it, prison follows, for up to 240 days.', CJ(135, 551, 'Timor-Leste')),
 'XKX': ('In Kosovo one day in prison stands for 20 euros of an unpaid fine, and it can go on for up to three years. Community work is possible if the person agrees.', CJ(202, 551, 'Kosovo')),
 'LAO': ('In Laos somebody who cannot pay a fine has to do public work. For some economic crimes it is prison instead, one day for each day of the minimum wage.', CJ(182, 551, 'Laos')),
 'PRT': ('In Portugal a court can turn an unpaid fine into prison. Somebody who proves that they cannot pay can have it suspended, pay in parts or do community work.', ['Fair Trials, Day fines systems: lessons from global practice (2021)', 'https://www.fairtrials.org/app/uploads/2021/11/day-fines.pdf']),
 'MMR': ('In Myanmar a judge can add two to six months in prison in case somebody does not pay a fine, even where the crime itself carries no prison. For other crimes it can be more.', ['Myanmar, Penal Code, sections 64 to 67', 'https://www.icj.org/wp-content/uploads/2013/07/Myanmar-Penal-Code-1861-eng.pdf']),
 'PAK': ('In Pakistan an unpaid fine can mean up to six months in prison, even where the crime itself carries no prison at all.', ['Pakistan Penal Code, section 67', 'https://ljcp.gov.pk/SiteImage/Publication/65.pdf']),
 'PHL': ('In the Philippines somebody who has no property to pay a fine with serves a day in prison for each day of the highest minimum wage. Where the crime itself carries only a fine, the limit is six months.', ['Philippines, Republic Act 10159', 'https://ldr.senate.gov.ph/legislative-issuance/republic-act-no-10159']),
 'THA': ('In Thailand one day in detention stands for 500 baht of an unpaid fine. Somebody can ask to do community work, and since 2022 courts have agreed to about eight requests in ten.', ['Thairath English, on unpaid fines and community service', 'https://en.thairath.co.th/news/local/2949005']),
 'PER': ('In Peru somebody who has money and does not pay a fine serves a day in prison for each day of the fine. Somebody with no money does community work.', ['Peru, Penal Code, article 56, on LP Derecho (in Spanish)', 'https://lpderecho.pe/articulo-56-codigo-penal-conversion-pena-multa/']),
 'CHL': ('In Chile an unpaid fine can mean up to six months in prison. In 2010 more than four in ten of the people who entered prison were there over a fine from a small local court. Parliament was then adding community work as another way to pay.', ['Chile, public defender\'s library, paper on prison for unpaid fines (2011, in Spanish)', 'https://biblio.dpp.cl/datafiles/8193.pdf']),
 'CIV': ("In Cote d'Ivoire the time in prison for an unpaid fine runs from a few days, for up to 5,000 francs, to between one and two years for more than 800,000. A study of five African countries found that people who cannot pay end up in detention as a matter of course.", ["Cote d'Ivoire, Code of Criminal Procedure of 2018, on prison for unpaid fines (in French)", 'https://loidici.biz/2023/04/23/03-comment-est-reglee-la-duree-dune-contrainte-par-corps/application-loidici/domaine-penal/code-de-procedure-penale/'], FIAC),
 'CMR': (af % 'Cameroon', FIAC), 'MDG': (af % 'Madagascar', FIAC), 'COG': (af % 'the Republic of the Congo', FIAC), 'BEN': (af % 'Benin', FIAC),
 'GBR': ('In Scotland the time in prison for an unpaid fine depends on the amount. It is up to seven days for 200 pounds or less and up to 45 days for 2,500 pounds. For more than a million pounds it is ten years.', ['Criminal Procedure (Scotland) Act 1995, section 219', 'https://www.legislation.gov.uk/ukpga/1995/46/section/219'])}
DODGE = {'AZE', 'RUS', 'SVK', 'PER', 'LTU', 'MDA'}
_of = WT.GENS['fines_jail']
def fines(i, W, X):
    if i == 'SWE': return ('ok', 'courts almost never turn an unpaid fine into prison (13 cases in 2019), and only for somebody who could pay and will not')
    r = _of(i, W, X)
    if r or i not in FN9: return r
    WT.FINES[i] = FN9[i][0]; r = _of(i, W, X)
    if i in DODGE: r[1][1] = pick(i, 'f9', 'The law means this for people who have the money and will not pay. So everything depends on who decides which of the two you are. If you say nothing, a court can easily take silence for a refusal.',
        'On paper this leaves poor people alone. In practice you have to show that you are poor, with forms and payslips, and people who are paid in cash have none.') + ' If you cannot pay, write to the court before the date on the letter. Say what you earn and what you owe, add any paper that shows it, and ask to pay in parts or to do community work. Keep a copy with the date on it.'
    return (r[0], r[1], list(FN9[i][1:]))

# ---------------------------------------------------------------- held after the sentence
AF9 = {
 'NOR': ('In Norway a court can give somebody it considers dangerous a sentence that it can go on extending, by up to five years at a time. There is no upper limit. About 152 people were serving one at the start of 2022, twice as many as ten years before.', ["Cambridge University Press, The Evolution and Implementation of Norway's Ultimate Penalty (2025)", 'https://www.cambridge.org/core/product/C04B8B20ED264A48B3AD1EDC203E0BAE/core-reader']),
 'SWE': ('In Sweden a new punishment without an end date came into force on 15 April 2026. It starts with a fixed time in prison. Four to six more years follow, and a court can extend those by up to three years at a time.', ['Swedish parliament, Secure detention to be introduced as new sanction for serious offences (18 March 2026)', 'https://www.riksdagen.se/en/news/articles/2026/mar/18/secure-detention-to-be-introduced-as-new-sanction_cms3412a860-e6c6-40b5-af13-d756f562f88fen/']),
 'GBR': ('In England and Wales parliament ended the indefinite sentence for public protection in 2012, and did not free the people who already had one. In June 2026 there were still 856 of them in prison. All but five had passed the minimum time that the judge had set.', ['Nation.Cymru, More than 800 prisoners still serving indefinite IPP sentences (2026)', 'https://nation.cymru/news/more-than-800-prisoners-still-serving-indefinite-ipp-sentences/']),
 'NLD': ('In the Netherlands a court can order treatment in a locked clinic on top of a prison sentence. It lasts about ten years on average. There are too few places, so 261 people were waiting for one in June 2026.', ['NL Times, Court-ordered psychiatric care for criminals under strain as waitlist rises to 261 (1 June 2026)', 'https://nltimes.nl/2026/06/01/court-ordered-psychiatric-care-criminals-strain-waitlist-rises-261']),
 'FRA': ('In France a court can keep somebody locked up after a sentence of 15 years or more, if it decides that they are still very dangerous. The order lasts a year, and the court can renew it as often as it likes.', ['French ministry of justice, Rétention de sûreté d\'un criminel (in French)', 'https://www.justice.fr/fiche/retention-surete-criminel'])}
_oa = WT.GENS['aftersent']
def aftersent(i, W, X):
    r = _oa(i, W, X)
    if r or i not in AF9: return r
    b = pick(i, 'a9', 'Some of these people have done terrible things. Nobody can measure what they will do next, though, and an official who says "let them go" takes the blame if it goes wrong. So the safe answer is always no, and somebody can sit there for years over a guess.',
             'A date gives people something to hold on to. Without one, some of them give up, and then the prison writes down that they are not making progress. So the same papers that should get them out keep them in.')
    b += ' Ask when the next review is and what the last report said, in writing. Ask for a doctor who does not work for the prison. Courses are often a condition for release, so put in for them early and keep proof if the prison has no place for you.'
    return ('bad', [AF9[i][0], b], [AF9[i][1]])

# ---------------------------------------------------------------- strip searches: judgments in the European Court's own guide on prisoners' rights
ECG = ["European Court of Human Rights, Guide on the case-law: Prisoners' rights", 'https://ks.echr.coe.int/documents/d/echr-ks/guide_prisoners_rights_eng']
ST9 = {'SVK': 'In 2024 the European Court of Human Rights ruled against Slovakia. A prison there had strip-searched the same man again and again over a long time, without a good reason, and the court called it degrading.',
 'LTU': 'In 2001 the European Court of Human Rights ruled against Lithuania. Guards had made a prisoner undress in front of a woman. They touched him, and then his food, with their bare hands. The case is old, and it is still one of the rulings that other courts cite.',
 'GRC': 'A prison in Greece punished a man who refused strip searches that included a look inside his body. The European Court of Human Rights said that a punishment like that, for refusing a search nobody needed, can break the right to a private life.'}
_os = WT.GENS['strip_search']
def strip(i, W, X):
    r = _os(i, W, X)
    if r or i not in ST9: return r
    b = pick(i, 's9', 'The court accepts that a prison sometimes has to search people. It asks for a reason each time, a private room, and staff of the same sex. A search that happens every week whatever you did is hard to defend.',
             'Undressing in front of guards is a small thing on paper. For somebody who has been through a rape it is not small, and it is easy to use as a punishment without calling it one. That is why the court wants a reason for each search.')
    b += ' If it happens to you, write down the date, who was there and the reason they gave. Complain inside the prison first, because the European court will only look at a case after the courts at home have.'
    return ('bad', [ST9[i], b], [ECG, X['MANDELA']])

WT.GENS.update(union=union, groups=groups, conscript=conscript, hiv=hiv, trans=trans, fines_jail=fines, aftersent=aftersent, strip_search=strip)
