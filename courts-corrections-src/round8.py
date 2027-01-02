# -*- coding: utf-8 -*-
"""Six worldwide subjects added in January 2027. Imported by build.py after round7.
killed, badlaw: V-Dem expert answers already in data/world.json. debt: constitutions, two regional treaties and country reports.
suicide, sexwork, marital: country lists typed from the source named beside each."""
import worldtext as WT
pick = WT.pick
S = lambda t: t.split()

# ---------------------------------------------------------------- killed without a trial (V-Dem v2clkill, 0 worst to 4 none)
def killed(i, W, X):
    k = W[i].get('vd', {}).get('clkill'); nm = X['pname'](i)
    if k is None: return None
    if k == 4: return ('ok', 'according to the specialists V-Dem asks, the state and the people who work for it do not kill political opponents')
    if k == 3: return ('ok?', '')
    a = {0: 'In %s the state and people who work for it kill political opponents as a matter of course. The leaders usually order it or approve of it.',
         1: 'In %s the state and people who work for it often kill political opponents, and the leaders do little to stop it.',
         2: 'In %s officials, or people who work for them, sometimes kill political opponents. The leaders do not usually approve it.'}[k] % nm
    a += ' That is what specialists told the V-Dem project about 2025.'
    b = pick(i, 'k8', 'No court has heard a charge, and nobody has had a chance to answer one. The report often says that the person was armed, tried to escape or died in a gunfight. Sometimes the killers wear no uniform, so that the government can say it does not know them.',
             'A killing like this skips every step that a court exists for: the charge, the evidence and the defence. The family may hear only that there was a shoot-out. The officers who were there are often the only witnesses, and their own colleagues write the report.')
    b += ' A family can ask for an examination by a doctor who does not work for the police, before the burial. Keep the clothes, take photographs, and write down the names of people who saw something. The United Nations has an expert on killings by the state who takes letters from families, and it costs nothing.'
    return ('bad', [a, b], [WT.VD])

# ---------------------------------------------------------------- laws nobody can rely on (V-Dem v2cltrnslw)
def badlaw(i, W, X):
    k = W[i].get('vd', {}).get('cltrnslw'); nm = X['pname'](i)
    if k is None: return None
    if k == 4: return ('ok', 'according to the specialists V-Dem asks, the laws are clear, public and steady, and officials apply them the same way each time')
    if k == 3: return ('ok?', '')
    a = {0: 'In %s the government makes laws and uses them as it pleases.', 1: 'In %s the government more often than not makes laws or uses them as it pleases.',
         2: 'In %s parliament mostly makes laws in the proper way. In at least some parts of the country officials use them as they please.'}[k] % nm
    a += ' That is what specialists told the V-Dem project about 2025.'
    b = pick(i, 'b8', 'You can only obey a law if you can find out what it says. When officials decide from case to case, the same market stall is fine on Monday and a crime on Friday. It gives every officer something to sell, because a person who cannot know the rule will pay to be left alone.',
             'A law is supposed to tell you beforehand what will get you into trouble. Where the rules move about, people stay out of anything that might annoy somebody: a union, a protest, a complaint about the police. The government does not even have to arrest anyone for that.')
    b += ' If an official says that you have broken a law, ask for its number and date, and write them down. Look it up in the official gazette, the paper in which a government publishes its laws. If it is not there, tell your lawyer first thing.'
    return ('bad', [a, b], [WT.VD])

# ---------------------------------------------------------------- prison for debt
HRWJ = ['Human Rights Watch, "We Lost Everything": Debt Imprisonment in Jordan (March 2021)', 'https://www.hrw.org/report/2021/03/16/we-lost-everything/debt-imprisonment-jordan']
GCCQ = ['ChequeMaster, Bounced Cheque Law in the GCC (2026 comparison)', 'https://chequemaster.com/blog/bounced-cheque-law-gcc']
MUJ = ['Jamil Mujuzi, article on prison for debt and the United Nations treaty on civil rights, Italian Law Journal 10 (2024)', 'https://theitalianlawjournal.it/data/uploads/10-italj-1-2-2024/229-mujuzi.pdf']
DEBT = {
 'JOR': ('In Jordan you can go to prison for up to 90 days for each debt that you do not pay, and for up to a year over a cheque that the bank refuses. In 2019 about 2,630 people were in prison for unpaid loans and cheques. That was about one prisoner in six.', HRWJ),
 'TUN': ('In Tunisia a cheque for more than 5,000 dinars that the bank refuses can mean up to two years in prison. The limit was five years until parliament changed the law in 2024. In May 2024 the government counted 496 people in prison for this, and a business group put the number much higher.', [['Mo7ami, Bounced cheques in Tunisia: what the 2024 law changes', 'https://mo7ami.tn/guides/cheque-sans-provision-tunisie?lang=en'], ['Human Rights Watch, No Way Out: Debt Imprisonment in Tunisia (June 2024)', 'https://www.hrw.org/report/2024/06/10/no-way-out/debt-imprisonment-tunisia']]),
 'QAT': ('In Qatar a cheque that the bank refuses can mean three months to three years in prison.', GCCQ), 'SAU': ('In Saudi Arabia a cheque that the bank refuses can mean up to three years in prison, and up to five if it happens again within three years.', GCCQ),
 'OMN': ('In Oman a cheque that the bank refuses can mean up to two years in prison.', GCCQ), 'KWT': ('In Kuwait it is a crime to write a cheque that the bank then refuses, and it can mean prison.', GCCQ), 'BHR': ('In Bahrain it is a crime to write a cheque that the bank then refuses.', GCCQ),
 'BWA': ('In Botswana a court can send somebody to prison over a debt. A newspaper reported in December 2022 that this had happened to 2,384 people since April 2018. The law lets people off if they prove that they have nothing to pay with.', ['Botswana Guardian, 2384 Batswana imprisoned for failure to pay debts (9 December 2022)', 'https://www.pressreader.com/botswana/botswana-guardian/20221209/281608129468616']),
 'ZMB': ('In Zambia a court can send somebody to prison for up to six weeks over a debt, if it finds that the person had the money and did not pay.', ['Zambia, Debtors Act 1938', 'https://zambialii.org/akn/zm/act/1938/12/eng@1996-12-31']),
 'KEN': ('In Kenya a court can send somebody who owes money to "civil jail". The lender has to persuade the court that the person could pay, or is hiding property, and then has to pay for each day in the cell.', ['Nairobi Law Monthly, on civil jail', 'https://nairobilawmonthly.com/our-terms-of-civil-jail-defeat-the-whole-idea-of-justice/']),
 'PAK': ('In Pakistan a court can send somebody to a civil prison over a debt. In 2026 the Lahore High Court said that not having paid is not enough. The court must first find proof that the person could pay and will not, or is hiding property.', ['The Express Tribune, Debtors can\'t be jailed merely over unpaid decrees: LHC (2026)', 'https://tribune.com.pk/story/2616526/debtors-cant-be-jailed-merely-over-unpaid-decrees-lhc']),
 'COG': ('In the Republic of the Congo a court can jail somebody aged 18 to 60 over a debt of more than 20,000 francs, if it decides that they are acting in bad faith and nothing else has worked.', MUJ),
 'USA': ('The United States ended prison for debt in the federal courts in 1833. Some states still lock people up when they fall behind on child support, or on the fees that a criminal court has charged them.', ['Wikipedia, Debtors\' prison', 'https://en.wikipedia.org/wiki/Debtors%27_prison'])}
# Protocol 4 to the European Convention, article 1; American Convention, article 7(7)
P4 = WT.COE - set(S('GRC CHE TUR GBR')); P4.discard('RUS')
ACHR = set(S('ARG BRB BOL BRA CHL COL CRI DMA DOM ECU SLV GTM GRD HTI HND JAM MEX NIC PAN PRY PER SUR URY'))
def debt(i, W, X):
    if i in DEBT:
        a, s = DEBT[i]
        b = pick(i, 'd8', 'Somebody in a cell earns nothing. So the debt does not shrink, and the family often borrows more to get the person out. Most people in this position did not plan to cheat anybody. They lost a job, somebody fell ill, or a customer did not pay them.',
                 'The threat works mostly on the relatives. They sell a car or some land to get the person home, and the lender knows that. A prosecutor can charge somebody who really did hide money with fraud, so the courts do not need this law for them.')
        b += ' If a lender threatens you with prison, go to the court before the date on the paper and take proof of what you earn and what you owe. Courts can usually agree to small payments. Do not sign a cheque as a guarantee for a loan, because in many places the cheque is what puts people in prison.'
        return ('bad', [a, b], s if isinstance(s[0], list) else [s])
    if i in P4: return ('ok', 'a protocol to the European Convention on Human Rights forbids prison for somebody who cannot pay what they owe under a contract')
    if i in ACHR: return ('ok', 'the American Convention on Human Rights forbids prison for debt, except for unpaid support for a family')
    if (W[i].get('ccp') or {}).get('debtors') == 1 and i not in WT.NOCON: return ('ok', 'the constitution forbids prison for debt')
    return None

# ---------------------------------------------------------------- a suicide attempt as a crime
GMH = ['United for Global Mental Health, Decriminalising Suicide: Saving Lives, Reducing Stigma (2024 edition)', 'https://unitedgmh.org/app/uploads/2024/09/UNITEDGMH-Suicide-Report-2024-1.pdf']
IASP = ['International Association for Suicide Prevention, Policy Position on the Decriminalisation of Attempted Suicide (updated 2026)', 'https://www.iasp.info/wp-content/uploads/Policy-Position-on-the-Decriminalisation-of-Attempted-Suicide.pdf']
up = lambda n, t: 'In %s the penalty for a suicide attempt is ' + t
SUI = {
 'AFG': 'In %s a court can punish somebody for a suicide attempt under religious law. The penalty is not written down, and it is unclear how often courts do it.',
 'BHS': up(0, 'up to two years in prison.'), 'BGD': up(0, 'up to a year in prison, a fine or both.'), 'BRN': up(0, 'up to a year in prison, a fine or both.'), 'GMB': up(0, 'up to two years in prison, a fine or both.'),
 'GRD': up(0, 'up to two years in prison, a fine or both.'), 'JOR': 'In %s a suicide attempt in a public place can mean up to six months in prison and a fine. Parliament added this in 2022.',
 'KEN': 'In %s the penal code still sets up to two years in prison for a suicide attempt. In January 2025 the High Court ruled that this breaks the constitution, and parliament has not removed it yet.',
 'MWI': up(0, 'up to two years in prison, a fine or both.'), 'MDV': up(0, 'up to a year in prison and a fine.'), 'MMR': up(0, 'up to a year in prison and a fine.'),
 'NGA': 'In %s a suicide attempt can mean a year in prison. Parliament was working on a bill to end this in November 2026.', 'PNG': up(0, 'up to a year in prison, a fine or both.'),
 'QAT': up(0, 'up to six months in prison and a fine. The 2024 study found no prosecution in the five years before it.'), 'LCA': up(0, 'up to two years in prison or a fine.'),
 'SAU': 'In %s a court can order prison, a fine or lashes for a suicide attempt. The law does not say how much, and a 2024 study could not find out how often it happens.',
 'SLE': up(0, 'prison, a fine or both, and no law says how much.'), 'SOM': up(0, 'up to five years in prison or a fine.'), 'SSD': up(0, 'up to a year in prison, or a fine with no upper limit.'), 'SDN': up(0, 'up to a year in prison, or a fine with no upper limit.'),
 'TZA': up(0, 'up to two years in prison, a fine or both.'), 'TON': up(0, 'up to three years in prison.'), 'TTO': up(0, 'up to five years in prison or a fine.'),
 'ARE': up(0, 'up to six months in prison, a fine or both.'), 'UGA': up(0, 'up to two years in prison.'),
 'PAK': 'In %s a suicide attempt became a crime again in May 2026, when the Federal Shariat Court brought the penalty back. Parliament had ended it in 2022. An appeal is under way.'}
def suicide(i, W, X):
    if i not in SUI: return ('ok', 'it is not among the 25 countries where a 2024 study found that a suicide attempt is a crime') if i in X['UN193'] else None
    b = pick(i, 's8', 'Somebody who has just lived through this needs a doctor and a person who will listen. A police officer at the hospital bed tells the whole family to keep quiet next time. So people hide what happened, and hospitals leave it out of the records.',
             'The threat of prison does not stop people, because nobody at that point is thinking about the penal code. It stops them from asking for help afterwards. Relatives may also have to pay the police to go away, in the same week that they nearly lost somebody.')
    b += ' If you are thinking about suicide yourself, you can talk to somebody today. Findahelpline.com lists free phone lines country by country. You do not have to give your name.'
    return ('bad', [SUI[i] % X['pname'](i), b], [IASP] + ([GMH] if i in ('KEN', 'JOR') else []) if i in ('PAK', 'KEN', 'JOR') else [GMH] + ([['allAfrica, Nigeria Moves to End Prison Sentences for Attempted Suicide (23 November 2026)', 'https://allafrica.com/stories/202611230026.html']] if i == 'NGA' else []))

# ---------------------------------------------------------------- selling sex. Lists typed from Wikipedia's four regional pages; where a page contradicts itself the country has no answer
PW = lambda r: ['Wikipedia, Prostitution in %s' % r, 'https://en.wikipedia.org/wiki/Prostitution_in_%s' % r.replace(' ', '_')]
SX = {'Africa': S('AGO BDI CMR TCD COM DJI EGY GNQ SWZ GAB GMB GHA GIN LBR LBY MRT MUS MAR NER COG RWA STP SYC SOM ZAF SDN TZA UGA'),
 'Asia': S('TKM UZB CHN MNG PRK KOR TWN AFG BTN MDV NPL PAK LKA BRN KHM LAO MMR PHL VNM ARM AZE BHR GEO IRN IRQ JOR KWT OMN PSE QAT SAU SYR ARE YEM'),
 'Europe': S('ALB BLR HRV XKX LIE LTU MDA MNE RUS SMR SRB UKR'), 'the Americas': S('GRD GUY HTI JAM SUR KNA VCT TTO VIR PRI USA'), 'Oceania': S('ASM GUM MHL NIU MNP PLW WSM VUT')}
SXOK = {'Africa': S('BEN CAF CIV COD ETH LSO MDG MWI MLI MOZ NAM SLE SSD TGO ZMB DZA SEN ERI CPV GNB BFA BWA'), 'Asia': S('KAZ KGZ TJK HKG MAC MYS SGP TLS ISR CYP BGD LBN TUR IND'),
 'Europe': S('FRA ISL IRL NOR SWE BEL BIH BGR CZE DNK EST FIN DEU GRC GGY IMN JEY GBR HUN ITA LVA LUX MCO NLD MKD POL PRT ROU SVN ESP CHE AUT'),
 'the Americas': S('AIA ATG BHS BRB BMU VGB CYM CUB DMA BRA CHL HND NIC PRY PAN PER URY VEN CRI DOM GTM SLV ECU BOL COL ABW CUW SXM CAN BLZ MEX ARG'),
 'Oceania': S('AUS COK FJI PYF KIR NRU NCL SLB TON TUV WLF NZL')}
SXT = {'ARM': ' The penalty is a fine.', 'AZE': ' The penalty is a fine.', 'RUS': ' The penalty is a small fine.', 'SRB': ' It can mean up to 30 days in prison.', 'XKX': ' It can mean up to 60 days in prison.',
 'LBY': ' Courts treat it as sex outside marriage, and the punishment can be 100 lashes.', 'HRV': ' The law punishes the person who sells and not the person who buys.', 'DJI': ' The police mostly leave people alone.', 'LIE': ' The police mostly leave people alone.', 'ARE': ' In practice the police often look away.',
 'ZAF': ' It is a crime to buy it too.', 'LTU': ' It is an offence to buy it too.', 'PRI': ' It is an offence to buy it too.'}
for _i in S('GRD GUY HTI JAM SUR KNA VCT TTO VIR'): SXT[_i] = ' The law punishes the person who sells and not the person who buys.'
SXR = {i: r for r, l in SX.items() for i in l}; SXO = {i for l in SXOK.values() for i in l}
def sexwork(i, W, X):
    nm = X['pname'](i)
    if i in SXO: return ('ok', 'according to the country table on Wikipedia, selling sex is not an offence in itself, though the law may punish what goes with it, such as working together or standing in the street')
    if i not in SXR: return None
    a = {'USA': 'In the United States it is a crime to sell sex nearly everywhere. The exception is a small number of licensed brothels in Nevada.',
         'TWN': 'In Taiwan it is an offence to sell sex outside special zones, and in 2017 no town had opened one.'}.get(i) or 'In %s it is against the law to sell sex.%s' % (nm, SXT.get(i, ''))
    b = pick(i, 'x8', 'Most people who do this work do it for the rent or for their children. Somebody whom the police can arrest will not go to them after a robbery or a rape, and the men who attack them know it. A police officer can also ask for money, or for sex, and there is nobody to complain to.',
             'A record for this closes the door to almost every other job, so the law keeps people in the work that it is supposed to end. Officers in many countries take condoms as evidence, which makes people leave them at home. The fine has to come from somewhere too, and that usually means another night on the street.')
    b += ' If the police stop you, ask what the charge is, and do not sign a statement before you have talked to a lawyer. Groups run by sex workers exist in most big cities, and they often know one who will help for nothing.'
    return ('bad', [a, b], [PW(SXR[i])])

# ---------------------------------------------------------------- rape inside a marriage. Typed from the table on Wikipedia, country by country
MRW = ['Wikipedia, Marital rape laws by country', 'https://en.wikipedia.org/wiki/Marital_rape_laws_by_country']
MAROK = S('''ALB AND AGO ARG ARM AUS AUT AZE BRB BLR BEL BLZ BEN BTN BOL BIH BRA BGR BFA BDI KHM CAN CPV CHL COL COM CRI HRV CUB CYP CZE DNK DMA DOM TLS ECU SWZ EST FJI FIN FRA GAB GMB GEO DEU GHA GRC GRD GTM GNB GUY HND HKG
 HUN ISL IRL ISR ITA JPN KAZ KEN KIR XKX KGZ LAO LVA LSO LBR LIE LTU LUX MAC MKD MLT MHL MUS MEX MDA MCO MNG MNE MOZ NAM NRU NPL NLD NZL NIC NOR PLW PAN PNG PRY PER PHL POL PRT ROU RUS RWA KNA VCT WSM SMR STP SRB SYC SLE SGP SVK SVN SLB ZAF KOR ESP SUR SWE CHE
 TWN THA TGO TON TTO TUN TUR TKM UKR GBR USA URY UZB VUT VEN VNM ZMB ZWE''')
MARQ = S('CIV MLI MRT NER PAK QAT SEN SDN IDN')     # a wife can use the general law, or another one, and the page calls it unclear
MAR = {i: '' for i in S('AFG DZA BHR CHN DJI EGY GNQ GIN HTI IRN IRQ LBY JOR PRK OMN PSE SAU SSD SYR TJK TUV ARE YEM BWA CMR CAF TCD COD COG SOM')}
MAR.update({'ATG': 'A 1995 law describes rape as something done to "a female person who is not his wife".', 'BGD': 'The penal code makes an exception for a husband whose wife is 13 or older.', 'BRN': '', 'ETH': 'The criminal code limits rape to people who are not married to each other.',
 'MMR': 'The penal code makes an exception for husbands, unless the wife is under 13.', 'NGA': 'Both the penal code of the north and the criminal code of the south make an exception for husbands.', 'TZA': 'A 1998 law makes an exception for husbands.',
 'BHS': 'A husband can only be charged if the couple have separated, are divorcing, or a court has told him to stay away.', 'JAM': 'A husband can only be charged if the couple have separated, a court has told him to stay away, or he knows that he has a sexual disease.', 'ERI': 'The penal code makes an exception for husbands, unless the couple live apart.',
 'IND': 'The law makes an exception for a husband whose wife is 18 or older.', 'LBN': 'A 2014 law punishes a husband for threats or blows. It still speaks of a "marital right" to sex.', 'MDG': 'Parliament voted down a bill to change this in 2014.',
 'MWI': 'The courts take it that a wife has agreed, unless the two are legally separated.', 'MYS': 'A husband who hurts or frightens his wife to force her can get up to five years. For rape by anybody else the law allows far more.',
 'MDV': 'A 2014 law makes an exception for husbands, apart from a few cases such as a legal separation.', 'FSM': 'The state of Pohnpei makes an exception for husbands. The other three states do not.', 'MAR': 'The penal code says nothing about it. One court, in Tangier, still convicted a husband in 2020.',
 'LCA': 'The criminal code makes an exception for husbands, unless the couple have divorced or separated or a court has told him to stay away.', 'LKA': 'The penal code makes an exception for husbands, unless a judge has separated the couple.', 'UGA': 'The penal code does not make an exception for husbands, but custom takes it that a wife has agreed.',
 'KWT': 'A 2020 law on violence in the family covers sexual abuse and does not name this.'})
EXP = 'The penal code makes an exception for husbands.'
MAR.update({i: EXP for i in S('BHR GNQ JOR OMN PSE SSD SYR')})
MAR.update({'IRN': 'The penal code treats sex within a marriage as something both have agreed to.', 'EGY': 'The top court ruled in 1928 that a wife may not refuse without a religious reason.', 'YEM': 'The law says that a wife may not refuse her husband.', 'BRN': 'The penal code makes an exception for a husband whose wife is 13 or older.',
 'IRQ': 'The law also lets a court drop a rape case if the man marries the woman.', 'DZA': 'The family code tells wives to obey their husbands.', 'AFG': 'A family law for Shia Muslims tells wives to give way to their husbands.'})
SILENT = S('DZA DJI GIN HTI IRQ LBY SAU TUV ARE AFG BWA CMR CAF TCD COD COG SOM CHN PRK TJK MDG')
def marital(i, W, X):
    if i in MARQ: return ('ok?', '')
    if i in MAROK: return ('ok', 'according to the country table on Wikipedia, rape by a husband is a crime')
    if i not in MAR: return None
    nm = X['pname'](i)
    a = ('In %s the law does not say that a husband who forces his wife to have sex commits rape, so the police may send her home. ' if i in SILENT else 'In %s the law has a gap for rape by a husband. ' if i in ('MYS', 'UGA', 'MAR', 'KWT', 'FSM', 'LBN') else 'In %s the law does not count it as rape when a husband forces his wife to have sex. ') % nm + MAR[i]
    b = pick(i, 'm8', 'So a woman can go to the police with bruises and a name, and the officer can tell her that nothing happened. The idea behind it is that she agreed once, at the wedding, and for good. A court that thinks so will not think much of her word on other things either, such as who hit whom.',
             'The same act by a stranger can mean many years in prison. At home it is not even a case, so nobody counts it. Women who fight back and hurt their husband do end up in court, and there the judge may not let them say why they did it.')
    b += ' Other laws may still help: most countries punish assault, and many let a court order a violent husband to leave the home. See a doctor soon, ask for a written report and keep a copy somewhere that is not at home. A women\'s shelter will usually know which police station takes this seriously.'
    return ('bad', [a.strip(), b], [MRW])

# ---------------------------------------------------------------- two more countries on unpaid fines
DP = ["Wikipedia, Debtors' prison", 'https://en.wikipedia.org/wiki/Debtors%27_prison']
FN = {'CAN': 'In Canada a court can jail somebody who does not pay a criminal fine. The size of the fine decides how long.', 'NLD': 'In the Netherlands a court can lock up somebody who refuses to pay a fine. Afterwards they still owe the money.'}
_old_fines = WT.GENS['fines_jail']
def fines(i, W, X):
    r = _old_fines(i, W, X)
    if r or i not in FN: return r
    WT.FINES[i] = FN[i]; r = _old_fines(i, W, X)
    return (r[0], r[1], [DP])
WT.GENS.update(fines_jail=fines, killed=killed, badlaw=badlaw, debt=debt, suicide=suicide, sexwork=sexwork, marital=marital)
