# -*- coding: utf-8 -*-
"""Hand-researched content for Built to Convict (courts_corrections.html).

Every hand entry names its sources and carries check strings. verify.py fetches each source and
confirms the check strings are on the page; build.py drops any entry whose checks fail, so nothing
reaches the map that was not found in its source. Entries marked via="search" were confirmed in a
web search during the build session because the source refuses automated fetching.
"""

# ------------------------------------------------------------------ sources
SRC = {
 "ussc":   ["US Sentencing Commission, Quick Facts: Mandatory Minimum Penalties, fiscal year 2024", "https://www.ussc.gov/sites/default/files/pdf/research-and-publications/quick-facts/Quick_Facts_Mand_Mins_FY24.pdf"],
 "pew23":  ["Pew Research Center, Fewer than 1% of defendants in federal criminal cases were acquitted in 2022 (14 June 2023)", "https://www.pewresearch.org/short-reads/2023/06/14/fewer-than-1-of-defendants-in-federal-criminal-cases-were-acquitted-in-2022/"],
 "splife": ["The Sentencing Project, No End in Sight: America's Enduring Reliance on Life Sentences (2021)", "https://www.sentencingproject.org/reports/no-end-in-sight-americas-enduring-reliance-on-life-sentences/"],
 "dpic":   ["Death Penalty Information Center, Innocence", "https://deathpenaltyinfo.org/policy-issues/innocence"],
 "brennan":["Brennan Center for Justice, The Politics of Judicial Elections, 2021-2022", "https://www.brennancenter.org/our-work/research-reports/politics-judicial-elections-2021-2022"],
 "sppriv": ["The Sentencing Project, Private Prisons in the United States (21 February 2024)", "https://www.sentencingproject.org/reports/private-prisons-in-the-united-states/"],
 "itpi":   ["In the Public Interest, Criminal: How Lockup Quotas and Low-Crime Taxes Guarantee Profits for Private Prison Corporations", "https://inthepublicinterest.org/criminal-how-lockup-quotas-and-low-crime-taxes-guarantee-profits-for-private-prison-corporations/"],
 "aclu":   ["ACLU and University of Chicago Global Human Rights Clinic, Captive Labor: Exploitation of Incarcerated Workers (2022)", "https://www.aclu.org/publications/captive-labor-exploitation-incarcerated-workers"],
 "wr":     ["Worth Rises, Understanding the Many Forms of Prison Labor", "https://worthrises.org/blogpost/understanding-the-many-forms-of-prison-labor"],
 "rutgers":["Rutgers University, States Unfairly Burdening Incarcerated People With Pay-to-Stay Fees (20 November 2020)", "https://www.rutgers.edu/news/states-unfairly-burdening-incarcerated-people-pay-stay-fees"],
 "solitary":["Solitary Watch and Unlock the Box, Calculating Torture (2023)", "https://solitarywatch.org/calculating-torture/"],
 "bjs":    ["US Bureau of Justice Statistics, Sexual Victimization Reported by Adult Correctional Authorities, 2019-2020", "https://bjs.ojp.gov/library/publications/sexual-victimization-reported-adult-correctional-authorities-2019-2020"],
 "pie":    ["Prison Policy Initiative, Mass Incarceration: The Whole Pie 2025", "https://www.prisonpolicy.org/reports/pie2025.html"],
 "money":  ["Prison Policy Initiative, Following the Money of Mass Incarceration", "https://www.prisonpolicy.org/reports/money.html"],
 "bailwiki":["Wikipedia, Bail bondsman (citing Devine, Commercial Bail Bonding: A Comparison of Common Law Alternatives)", "https://en.wikipedia.org/wiki/Bail_bondsman"],
 "color":  ["The Sentencing Project, The Color of Justice: Racial and Ethnic Disparity in State Prisons (2021)", "https://www.sentencingproject.org/reports/the-color-of-justice-racial-and-ethnic-disparity-in-state-prisons-the-sentencing-project/"],
 "jlwop":  ["The Sentencing Project, Juvenile Life Without Parole: An Overview", "https://www.sentencingproject.org/policy-brief/juvenile-life-without-parole-an-overview/"],
 "locked": ["The Sentencing Project, Locked Out 2024: Four Million Denied Voting Rights Due to a Felony Conviction", "https://www.sentencingproject.org/reports/locked-out-2024-four-million-denied-voting-rights-due-to-a-felony-conviction/"],
 "outstep":["Human Rights Watch, The Sentencing Project and ACLU, Out of Step: U.S. Policy on Voting Rights in Global Perspective (2024)", "https://www.sentencingproject.org/reports/out-of-step-u-s-policy-on-voting-rights-in-global-perspective/"],
 "hrwus":  ["Human Rights Watch, World Report 2026: United States", "https://www.hrw.org/world-report/2026/country-chapters/united-states"],
 "hrwsvmass":["Human Rights Watch, El Salvador: Mass Trials a Mockery of Justice (7 October 2026)", "https://www.hrw.org/news/2026/10/07/el-salvador-mass-trials-a-mockery-of-justice"],
 "hrwsv":  ["Human Rights Watch, World Report 2026: El Salvador", "https://www.hrw.org/world-report/2026/country-chapters/el-salvador"],
 "amnsv":  ["Amnesty International, El Salvador: The human cost of the state of exception could amount to crimes against humanity (16 July 2026)", "https://www.amnesty.org/en/latest/news/2026/07/el-salvador-el-costo-humano-del-regimen-de-excepcion-podria-constituir-crimenes-de-lesa-humanidad/"],
 "iachr":  ["Inter-American Court of Human Rights, Garcia Rodriguez y otro vs. Mexico, judgment of 25 January 2023, official summary", "https://www.corteidh.or.cr/docs/casos/articulos/resumen_482_esp.pdf"],
 "hrwmx":  ["Human Rights Watch, World Report 2026: Mexico", "https://www.hrw.org/world-report/2026/country-chapters/mexico"],
 "hrwjp23":["Human Rights Watch, Japan's \"Hostage Justice\" System (25 May 2023)", "https://www.hrw.org/report/2023/05/25/japans-hostage-justice-system/denial-bail-coerced-confessions-and-lack-access"],
 "hrwjp":  ["Human Rights Watch, World Report 2026: Japan", "https://www.hrw.org/world-report/2026/country-chapters/japan"],
 "convwiki":["Wikipedia, Conviction rate (citing Safeguard Defenders and Supreme People's Court work reports)", "https://en.wikipedia.org/wiki/Conviction_rate"],
 "amn":    ["Amnesty International, Death Sentences and Executions 2025 (ACT 50/0778/2026)", "https://www.amnesty.org/en/wp-content/uploads/2026/05/ACT5007782026ENGLISH.pdf"],
 "amnff":  ["Amnesty International, Death penalty in 2025: facts and figures (May 2026)", "https://www.amnesty.org/en/latest/news/2026/05/death-penalty-in-2025-facts-and-figures/"],
 "ft":     ["Fair Trials and Freshfields, The Disappearing Trial: Towards a rights-based approach to trial waiver systems (2017)", "https://www.fairtrials.org/publication/disappearing-trial-report"],
 "bt":     ["Deutscher Bundestag, Drucksache 21/7170: answer of the Federal Government on the reform of the Ersatzfreiheitsstrafe (figures: Statistisches Bundesamt)", "https://dserver.bundestag.de/btd/21/071/2107170.pdf"],
 "igt":    ["The Sentencing Project, International Growth Trends in Prison Privatization (2013)", "https://static.prisonpolicy.org/scans/sentencingproject/int_growth_trends.pdf"],
 "hrwau":  ["Human Rights Watch, World Report 2026: Australia", "https://www.hrw.org/world-report/2026/country-chapters/australia"],
 "mandwiki":["Wikipedia, Mandatory sentencing (Oceania section, with its cited sources)", "https://en.wikipedia.org/wiki/Mandatory_sentencing"],
 "btselem":["B'Tselem, Statistics on administrative detention", "https://www.btselem.org/administrative_detention/statistics"],
 "hamoked":["HaMoked, Prisoners held by Israel: monthly figures", "https://hamoked.org/prisoners-charts.php"],
 "hrwil":  ["Human Rights Watch, World Report 2026: Israel and Palestine", "https://www.hrw.org/world-report/2026/country-chapters/israel-and-palestine"],
 "trwiki": ["Wikipedia, 2016-present purges in Turkey (police and judiciary section, with its cited sources)", "https://en.wikipedia.org/wiki/2016%E2%80%93present_purges_in_Turkey"],
 "sgwiki": ["Wikipedia, Caning in Singapore (citing the Criminal Procedure Code and Singapore Prison Service)", "https://en.wikipedia.org/wiki/Caning_in_Singapore"],
 "thwiki": ["Wikipedia, Lese-majeste in Thailand (with its cited sources)", "https://en.wikipedia.org/wiki/L%C3%A8se-majest%C3%A9_in_Thailand"],
 "hrwir":  ["Human Rights Watch, World Report 2026: Iran", "https://www.hrw.org/world-report/2026/country-chapters/iran"],
 "hrwht":  ["Human Rights Watch, World Report 2026: Haiti", "https://www.hrw.org/world-report/2026/country-chapters/haiti"],
 "hrwbr":  ["Human Rights Watch, World Report 2026: Brazil", "https://www.hrw.org/world-report/2026/country-chapters/brazil"],
 "hrweg":  ["Human Rights Watch, World Report 2026: Egypt", "https://www.hrw.org/world-report/2026/country-chapters/egypt"],
 "hrwpk":  ["Human Rights Watch, World Report 2026: Pakistan", "https://www.hrw.org/world-report/2026/country-chapters/pakistan"],
 "hrwug":  ["Human Rights Watch, World Report 2026: Uganda", "https://www.hrw.org/world-report/2026/country-chapters/uganda"],
 "hrwtn":  ["Human Rights Watch, World Report 2026: Tunisia", "https://www.hrw.org/world-report/2026/country-chapters/tunisia"],
 "hrwmm":  ["Human Rights Watch, World Report 2026: Myanmar", "https://www.hrw.org/world-report/2026/country-chapters/myanmar"],
 "hrwmy":  ["Human Rights Watch, World Report 2026: Malaysia", "https://www.hrw.org/world-report/2026/country-chapters/malaysia"],
 "hrwca":  ["Human Rights Watch, World Report 2026: Canada", "https://www.hrw.org/world-report/2026/country-chapters/canada"],
 "hrwec":  ["Human Rights Watch, World Report 2026: Ecuador", "https://www.hrw.org/world-report/2026/country-chapters/ecuador"],
 "hrwbd":  ["Human Rights Watch, World Report 2026: Bangladesh", "https://www.hrw.org/world-report/2026/country-chapters/bangladesh"],
 "hrwru":  ["Human Rights Watch, World Report 2026: Russia", "https://www.hrw.org/world-report/2026/country-chapters/russia"],
 "hrwni":  ["Human Rights Watch, World Report 2026: Nicaragua", "https://www.hrw.org/world-report/2026/country-chapters/nicaragua"],
 "hrwgt":  ["Human Rights Watch, World Report 2026: Guatemala", "https://www.hrw.org/world-report/2026/country-chapters/guatemala"],
 "hrwtj":  ["Human Rights Watch, World Report 2026: Tajikistan", "https://www.hrw.org/world-report/2026/country-chapters/tajikistan"],
 "hrwin":  ["Human Rights Watch, World Report 2026: India", "https://www.hrw.org/world-report/2026/country-chapters/india"],
 "hri":    ["Harm Reduction International, The Death Penalty for Drug Offences: Global Overview 2024", "https://hri.global/flagship-research/death-penalty/the-death-penalty-for-drug-offences-global-overview-2024/"],
 "unodc":  ["UNODC, Global prison population and trends (data brief, 2024)", "https://www.unodc.org/documents/data-and-analysis/briefs/Prison_brief_2024.pdf"],
 "reuters":["Reuters, The Teflon Robe: Thousands of U.S. judges who broke laws or oaths remained on the bench (30 June 2020)", "https://www.reuters.com/investigates/special-report/usa-judges-misconduct/"],
 "cpr":    ["Center for Prison Reform, Minimum Sentencing in America (2015), section on foreign countries", "https://centerforprisonreform.org/wp-content/uploads/2015/09/Minimum-Sentencing-in-America-2015_06_09.pdf"],
 "hrwph":  ["Human Rights Watch, World Report 2026: Philippines", "https://www.hrw.org/world-report/2026/country-chapters/philippines"],
 "cpj":    ["Committee to Protect Journalists, CPJ condemns 'absurd' prison sentence of up to 18 years for Philippine journalist Frenchie Mae Cumpio (22 January 2026)", "https://cpj.org/2026/01/cpj-condemns-absurd-prison-sentence-of-up-to-18-years-for-philippine-journalist-frenchie-mae-cumpio/"],
 "manorama":["Onmanorama, SC denies bail to Umar Khalid, Sharjeel Imam in Delhi riots case; grants relief to 5 others (5 January 2026)", "https://www.onmanorama.com/news/india/2026/01/05/umar-khalid-bail-denied-delhi-riots-case.html"],
 "iccpr":  ["International Covenant on Civil and Political Rights, articles 9 and 14 (University of Minnesota Human Rights Library)", "http://hrlibrary.umn.edu/instree/b3ccpr.htm"],
 "mandela":["UNODC, The United Nations Standard Minimum Rules for the Treatment of Prisoners (the Nelson Mandela Rules)", "https://www.unodc.org/documents/justice-and-prison-reform/Nelson_Mandela_Rules-E-ebook.pdf"],
 "un1988": ["United Nations Convention against Illicit Traffic in Narcotic Drugs and Psychotropic Substances, 1988, article 3(2)", "https://www.unodc.org/pdf/convention_1988_en.pdf"],
 "hrwcecot":["Human Rights Watch and Cristosal, US/El Salvador: Torture of Venezuelan Deportees (12 November 2025)", "https://www.hrw.org/news/2025/11/12/us/el-salvador-torture-of-venezuelan-deportees"],
 "euobs":  ["EUobserver, Sweden begins shipping off prisoners to rented Estonian cells (2026)", "https://euobserver.com/237669/sweden-begins-shipping-off-prisoners-to-rented-estonian-cells/"],
 "tovima": ["To Vima, Europe Is Looking to Rent Out Prison Cells Abroad (2026)", "https://www.tovima.com/world/europe-is-looking-to-rent-out-prison-cells-abroad/"],
 "dardel": ["de Dardel and Soderstrom, The Rise and Fall of Supermax: How the US Prison Model Travelled to Colombia (University of Neuchatel, 2015)", "https://libra.unine.ch/bitstreams/cfe4de62-5d59-4704-8c5f-9e9d1402bef9/download"],
 "eji":    ["Equal Justice Initiative, America Is Exporting its Extreme Prison System Across the Globe (2 June 2017, reporting a BuzzFeed News investigation)", "https://eji.org/news/america-exporting-abusive-prison-system-across-globe/"],
 "disclose":["Disclose, Revelations on the misuse of Interpol by the world's most repressive regimes (January 2026)", "https://disclose.ngo/en/article/revelations-on-the-misuse-of-interpol-by-the-worlds-most-repressive-regimes"],
 "osji":   ["Open Society Justice Initiative, Globalizing Torture: CIA Secret Detention and Extraordinary Rendition (2013)", "https://www.justiceinitiative.org/publications/globalizing-torture-cia-secret-detention-and-extraordinary-rendition"],
 "wpb":    ["World Prison Brief, Institute for Crime and Justice Policy Research, Birkbeck, University of London", "https://www.prisonstudies.org/"],
 "wjp":    ["World Justice Project, Rule of Law Index 2025 (via World Bank Data360)", "https://worldjusticeproject.org/rule-of-law-index/"],
}

# ------------------------------------------------------------------ the practices (id, heading)
MECHS = [
 ["arrest", "What can happen to you after an arrest"],
 ["torture", "Confessions beaten out of people"],
 ["deaths", "Dying in custody"],
 ["death", "Killing people as a punishment"],
 ["deathrow", "Years of waiting to be executed"],
 ["incommunicado", "Cut off from a lawyer and family after an arrest"],
 ["admin_det", "Locked up without a charge"],
 ["vanish", "People who vanish after they are taken"],
 ["killed", "Killed by the state without a trial"],
 ["hold", "No time limit for holding you"],
 ["pretrial", "Jailed before any verdict"],
 ["auto_remand", "No release before trial, whatever the evidence"],
 ["money_bail", "Freedom before trial, if you can pay for it"],
 ["lawyer", "No lawyer and no fair hearing"],
 ["plea", "Guilty by agreement, without a trial"],
 ["conv_rate", "Courts that almost never acquit"],
 ["absentia", "Tried without being there"],
 ["witnesses", "No promise that you can question your accusers"],
 ["forensic", "Evidence from laboratories that got it wrong"],
 ["investig", "Crimes that nobody solves"],
 ["marital", "Rape that the law does not recognise"],
 ["unequal", "Treated worse for who you are"],
 ["costs", "Court that costs too much to use"],
 ["jud_capture", "Courts that do what the government wants"],
 ["who_picks", "The government picks its own judges"],
 ["jud_elect", "Judges who have to win elections"],
 ["jud_bribe", "Justice for sale"],
 ["jud_immunity", "Judges who answer to nobody"],
 ["special_courts", "Soldiers as judges, and mass trials"],
 ["wrongful", "Innocent people sentenced to death"],
 ["promises", "Rights that are missing from the constitution"],
 ["badlaw", "Laws that nobody can rely on"],
 ["comp", "No promise of payment if they jail you by mistake"],
 ["mand_min", "Sentences the judge is not allowed to lower"],
 ["stacking", "Sentences added up for a single act"],
 ["oldlaw", "Old, harsher sentences that are never shortened"],
 ["life_nopar", "Prison with no release date"],
 ["aftersent", "Kept in after the sentence is over"],
 ["forfeit", "Property taken without a conviction"],
 ["psych", "Locked in a psychiatric hospital before a judge looks"],
 ["drugs", "Cells filled with drug cases"],
 ["status_crimes", "Prison for something you said"],
 ["protest", "Arrested or killed for protesting"],
 ["groups", "Jailed for running a campaign group"],
 ["union", "Punished for a strike or a union"],
 ["conscript", "Forced into the army"],
 ["vagrancy", "Jailed for being poor or homeless"],
 ["sexwork", "Arrested for selling sex"],
 ["suicide", "Treated as a criminal after a suicide attempt"],
 ["gay", "Prison for being gay"],
 ["trans", "Arrested for how you dress"],
 ["hiv", "Prosecuted for having HIV"],
 ["blasph", "Punished for insulting religion"],
 ["abort", "Prosecuted over a pregnancy"],
 ["migrants", "Locked up for having no papers"],
 ["extradition", "Handed to another country for trial"],
 ["children", "Children treated as criminals"],
 ["adult_court", "Children tried in adult courts"],
 ["women", "Women in prisons built for men"],
 ["race", "Some people are locked up far more than others"],
 ["corporal", "Beatings ordered by a court"],
 ["overcrowd", "More prisoners than places"],
 ["inspect", "Nobody independent checks the cells"],
 ["rehab", "Prisons that people keep coming back to"],
 ["health", "Going without a doctor, food or clean water"],
 ["needs", "Prison while disabled, old or transgender"],
 ["visits", "Families kept away"],
 ["solitary", "Alone in a cell for months"],
 ["sexual", "Sexual violence in custody"],
 ["strip_search", "Strip searches used to humiliate"],
 ["prison_labour", "Made to work in prison"],
 ["private_prisons", "Prisons run for profit"],
 ["pay_stay", "Billed for your own cell"],
 ["fines_jail", "Jailed for an unpaid fine"],
 ["debt", "Jailed for owing money"],
 ["disenfranch", "Losing the vote"],
]

# ------------------------------------------------------------------ hand entries
# practice, ISO3, [paragraphs], [source keys], [(source key, string that must be on the page)], via
E = []
def e(mid, iso, paras, src, chk, via="fetch"):
    E.append(dict(m=mid, iso=iso, t=paras, src=src, chk=chk, via=via))

# =========================================================== United States
e("mand_min", "USA", [
 "You would expect the judge to decide the sentence. For a long list of federal crimes the judge cannot. Congress wrote a minimum number of years into the law. Once a court convicts you on that charge, the judge has to give you at least that much. Some judges say out loud in court that it is too long, and still have to do it.",
 "So look at who does decide. The prosecutor picks the charge, and the charge carries the years. The prosecutor can write up the same bag of drugs under a section with a five-year minimum or under one with no minimum at all. That choice happens in an office, with no hearing and no written reasons. In fiscal year 2024, 24.3 per cent of everyone who got a federal sentence had committed an offence with a mandatory minimum, and 69.4 per cent of those cases were drug trafficking. People held to the minimum got an average of 157 months, which is thirteen years. People whose charge carried no minimum got an average of 31 months.",
 "There is a way under the floor, and much of it runs through the prosecutor too, for people who give evidence against somebody else. It is not spread evenly. Of those facing a minimum, 52.9 per cent of Hispanic defendants got relief from it and 23.4 per cent of Black defendants did. If you are ever in this position, the number to ask your lawyer about first is the minimum attached to the charge, because the prosecutor will compare every later offer with it."],
 ["ussc"], [("ussc", "24.3%"), ("ussc", "69.4%"), ("ussc", "157 months"), ("ussc", "31 months for individuals"), ("ussc", "52.9%"), ("ussc", "23.4%")])

e("plea", "USA", [
 "The trial you have seen in films, with a jury and witnesses, almost never happens. Of the 71,954 people who were defendants in federal criminal cases in fiscal year 2022, 89.5 per cent pleaded guilty. Another 8.2 per cent had the case dropped. Only 290 people in the entire country, four in every thousand, went to trial and won.",
 "Here is how it works from the inside. The prosecutor offers you a deal: admit to a lesser charge and take, for example, two years. If you refuse and lose at trial, the original charges stand, and they might carry ten. Your lawyer has dozens of other cases. If you could not pay bail you are hearing this offer in jail, and saying yes may be the quickest way home. An innocent person can look at those numbers and sensibly say yes, and some do.",
 "Nobody checks the case. In a trial somebody has to prove it. The defence can question the officer, ask the laboratory to explain its result and catch a witness in a lie. In a plea none of that takes place. The judge asks whether you are pleading of your own free will, you say you are, and it is over in minutes. You then have a criminal record for life that rests on your own signature. It is very hard to challenge later, even if the evidence turns out to be rotten."],
 ["pew23"], [("pew23", "71,954"), ("pew23", "89.5%"), ("pew23", "8.2%"), ("pew23", "290")])

e("money_bail", "USA", [
 "After an arrest, a judge can let you go home until your trial. That is called bail. In much of the United States the price of going home is cash. The typical bail for a felony is 10,000 dollars, which is about eight months' income for the typical person who stays in jail because they cannot pay it. No court has found you guilty of anything at this stage.",
 "If you do not have 10,000 dollars, a bail bond company will put it up for you in return for a fee, generally a tenth. You do not get the fee back, even if the prosecutor drops the charges the next morning. Only one other country, the Philippines, has a commercial bail industry built this way. Four states, Illinois, Kentucky, Oregon and Wisconsin, have outlawed it, so it is a choice and it can be undone by an ordinary state law.",
 "People go to jail more than 7 million times a year in the United States. Some are out within hours because they could pay. The rest sit there, and a few days is enough to lose a job, miss the rent or have your children placed with somebody else. It also changes the case itself. Two people can face the same charge on the same evidence, and the one who is at home can find witnesses, keep working and turn down a bad offer. The prosecutor offers the one in the cell a deal: plead guilty and go home that day."],
 ["pie", "bailwiki"], [("pie", "more than 7 million times"), ("pie", "($10,000)"), ("pie", "8 months"), ("bailwiki", "Only the Philippines"), ("bailwiki", "generally charge a fee of 10%"), ("bailwiki", "Illinois , Kentucky , Oregon , and Wisconsin")])

e("life_nopar", "USA", [
 "One in seven people in American prisons is serving life. That is 203,865 people, counting those sentenced to life without parole, life with the possibility of parole, and terms of 50 years or more that come to the same thing. More than 55,000 of them are serving life without parole, which means that the law has already decided never to let them out, whatever they do in the next forty years. That group grew by 66 per cent between 2003 and 2020.",
 "Parole is a hearing at which a board looks at who you are now and decides whether you can finish your sentence outside. Life without parole removes the hearing. Nobody ever has to look at your case again. Three in ten people serving life are 55 or older, so a good deal of what these sentences pay for is wheelchairs, dialysis and dementia care behind razor wire.",
 "Race runs all the way through it. One in five Black men in prison is serving a life sentence, and two thirds of everyone serving life are people of colour. The thing to know if you want to change it is that these sentences come from state law in most cases. State legislatures wrote them, and a state legislature can write a parole hearing back in, including for people who are already inside."],
 ["splife"], [("splife", "203,865"), ("splife", "66% increase"), ("splife", "55,000 people"), ("splife", "30% of the life-sentenced population is 55 or older"), ("splife", "One in 5 Black men in prison"), ("splife", "two thirds of all people serving life are people of color")])

e("death", "USA", [
 "Whether the United States can execute you depends on which state the crime happens in and, in practice, on which prosecutor's office handles it. For 17 years running, the United States has been the only country in the Americas to execute anyone.",
 "One state, Florida, put to death close to half of the 47 people executed in 2025. That tells you something about how the punishment works: what gets a person executed is partly the crime and partly which governor signs the papers. Many years usually pass between the sentence and the execution, and lawyers use that gap to find mistakes. The section on innocent people sentenced to death, in this same panel, shows how often."],
 ["amn"], [("amn", "For the 17th consecutive year, the USA was the only country in the region to execute people"), ("amn", "close to half of all executions were carried out in Florida")])

e("wrongful", "USA", [
 "Since 1973 courts in the United States have cleared at least 204 people whom they had sentenced to death. They had been through a trial, a jury and at least one appeal. The system pays closer attention to these cases than to any other kind, and it still got them wrong. Set beside the number of people actually put to death, it works out at one person cleared for every eight executed.",
 "The usual causes are ordinary ones: a police officer or prosecutor kept back evidence, a witness made a mistake or got something in return, or an expert told the jury more than a laboratory test could show. What gets people out is somebody on the outside who will not stop. DNA helps only where there was something to test and somebody kept it.",
 "Now think about everyone else. A person wrongly convicted of burglary and given six years has no team of lawyers reopening the file and no group counting the case. Most of them pleaded guilty, so there was never a trial to re-examine. The 204 tell you the error rate where people look hardest. Nobody knows the rate in the places where nobody looks."],
 ["dpic"], [("dpic", "at least 204 people"), ("dpic", "For every 8 people executed")])

e("jud_elect", "USA", [
 "In 38 American states voters choose the judges on the highest court, or decide whether they stay. That sounds democratic until you follow the money. Somebody has to pay for the advertisements, and most voters have never heard of the candidates.",
 "Candidates and outside groups spent 100.8 million dollars on the 2021 and 2022 elections for state supreme courts. That is close to double any earlier midterm cycle after inflation. Interest groups with no formal tie to a candidate put in 45.7 million of that, 45.3 per cent of the total and the largest share on record. Two seats in Illinois cost about 14 million dollars each. Nobody can trace a good part of this money back to whoever gave it.",
 "These courts have the last word on state law: whether your employer pays when you get hurt at work, how the state draws electoral districts, whether an abortion is legal, whether a polluter has to clean up. The people who spend millions on the election are often people with cases coming. Judges facing another campaign also know how a single lenient sentence looks in an attack advertisement. Before you vote in one of these races, look up who paid for the advertising. The state's campaign finance website is the place to start, and the Brennan Center publishes the tally after each cycle."],
 ["brennan"], [("brennan", "$100.8 million"), ("brennan", "$45.7 million"), ("brennan", "45.3 percent"), ("brennan", "38 states that use elections"), ("brennan", "$14.7 million and $14 million")])

e("jud_immunity", "USA", [
 "If a judge treats you unlawfully you cannot sue the judge over it. American courts gave themselves that protection, and it covers decisions made in bad faith. You can file a complaint with a state commission. Then you run into the next problem, because the commission usually works behind closed doors.",
 "No government agency keeps a national count, so the news agency Reuters built one. Between 2008 and 2019 it found 1,509 cases in which state or local judges resigned, retired or were publicly disciplined after accusations of misconduct. It found another 3,613 cases, from 2008 to 2018, where the state did discipline the judge but kept the name and what the judge had done from the public. Nine out of ten judges who were punished went back to work in court.",
 "So you can stand in front of a judge who mistreated people in exactly your position and got a penalty for it. The court does not have to tell you. It is worth searching your state judicial conduct commission's website for the judge's name before a hearing. It is also worth filing the complaint even when you expect nothing, because a pattern of complaints is what reporters and appeal lawyers go looking for."],
 ["reuters"], [], via="search")

e("private_prisons", "USA", [
 "Twenty-seven states and the federal government pay companies to run prisons for them. In 2022 those prisons held 90,873 people, about 8 per cent of everyone in state and federal prison. The government pays the company a daily rate for each person, so an empty bed is lost income.",
 "The part to read is the contract. When the research group In the Public Interest got hold of private prison contracts and went through them, 65 per cent contained a promise by the government to keep the place between 80 and 100 per cent full, or pay for the empty beds anyway. Three in Arizona promised 100 per cent. In Colorado crime had fallen by a third over ten years, which should have saved money. Instead taxpayers paid an extra 2 million dollars, because the state still had to keep an occupancy promise for three private prisons.",
 "Think about what that does to a legislature considering shorter sentences. Every reform that keeps people out of prison now comes with a bill for the beds they are not sleeping in. These contracts are public documents. If your state uses private prisons you can request the contract from the department of corrections and look for the words occupancy guarantee or minimum payment. Who owns these companies, and what else they sell, is the subject of a separate map, The Captive Market."],
 ["sppriv", "itpi"], [("sppriv", "90,873"), ("itpi", "65 percent"), ("itpi", "between 80% and 100%"), ("itpi", "100% quota"), ("itpi", "additional $2 million"), ("itpi", "dropped by a third")])

e("prison_labour", "USA", [
 "The Thirteenth Amendment ended slavery in the United States with one exception, written into the sentence itself: punishment for a crime. Around 800,000 people in prison work, about two in every three. They cook, clean, do the laundry and repair the building, and the prison could not open in the morning without them. That work is worth more than 9 billion dollars a year to the prison system.",
 "Most states pay them between 15 and 52 cents an hour for it. In Alabama, Arkansas, Florida, Georgia, Mississippi, South Carolina and Texas, most prison jobs pay nothing at all. The prison can then take up to 80 per cent of the wage for court costs, taxes and room and board. The prison shop charges a few dollars for soap or a phone call home. So a person can work a full week and still not have enough to ring their children.",
 "It is not really a job you can turn down. Three in four of those surveyed said that refusing to work, or being unable to, gets you punished: solitary confinement, a longer time inside, or no family visits. The minimum wage, the right to form a union and most workplace safety law do not cover them, although the work is often dangerous and the training is thin. When a sentence ends, they leave with almost nothing saved. Worth Rises puts the wages kept from them and their families at up to 18 billion dollars a year."],
 ["aclu", "wr"], [("aclu", "800,000"), ("aclu", "between 15 and 52 cents"), ("aclu", "$9 billion"), ("aclu", "76 percent"), ("aclu", "unable to unionize"), ("wr", "$18 billion")])

e("pay_stay", "USA", [
 "Many American states charge prisoners rent. The name for it is pay-to-stay, and the rate runs from 20 to 80 dollars a day. Nobody in prison earns that, so it builds up as a debt, and after a few years it can pass 100,000 dollars.",
 "Then the state collects. It sues the person in civil court, where there is no right to a free lawyer, and takes what it can find: wages, a pension, a tax refund, benefits. The bill often lands just as somebody has got a job and a room and is trying to stand up straight. There are people who did their time decades ago and are still paying for the bed.",
 "It makes very little sense even as bookkeeping, since the state has already paid for the prison and most people can never pay these debts. What it does reliably is follow people out of the gate. If you or a relative is leaving prison in the United States, ask in writing whether a pay-to-stay bill exists and how much it is, because people regularly find out only when the lawsuit arrives."],
 ["rutgers"], [("rutgers", "sue incarcerated people in civil court"), ("rutgers", "$20 to $80 a day"), ("rutgers", "$100,000"), ("rutgers", "tax refunds")])

e("solitary", "USA", [
 "Solitary confinement means a cell about the size of a parking space, for 22 hours or more a day, with nobody to talk to. On any given day at least 122,840 people in American prisons and jails are living like that, roughly one in every sixteen prisoners. The people who did the counting say it is too low, because it leaves out lockdowns and the many units that do the same thing under another name.",
 "It does real injury. The evidence points to lasting psychological, neurological and physical harm and much higher rates of suicide, and it does not make prisons less violent. The United Nations standard for prisons sets a limit of 15 days in a row.",
 "You do not need to have attacked anybody to end up there. In most prisons staff order it after an internal hearing, with no judge and no lawyer, because you broke a prison rule. Sometimes they say that it is for your own protection. Most people in solitary will go home one day, some of them straight from that cell to the street."],
 ["solitary", "mandela"], [("solitary", "122,840"), ("solitary", "6.08 percent"), ("solitary", "increases suicide rates"), ("mandela", "15 consecutive days")])

e("sexual", "USA", [
 "In 2020 there were 36,264 reports of sexual abuse or harassment in American prisons and jails. Of those, 8,628 were reports of sexual misconduct by staff. Staff hold the keys and can write the disciplinary charge, so a prisoner cannot freely say yes to a guard. For that reason the law does not count it as consent.",
 "The prison investigates itself. Its own staff decide whether your report is upheld. Notice how the abuse comes to light. When one prisoner abuses another, the victim reports it in nearly 82 per cent of cases. When it is a member of staff, the victim reports it in only 38 per cent. People work out quickly what it costs to accuse the person who controls your food, your phone calls and your release date.",
 "So read the official number as the count of people who believed reporting was worth the risk. A federal law, the Prison Rape Elimination Act, requires facilities to publish audits, and they are usually on the prison system's website. Read them if somebody you love is going there."],
 ["bjs"], [("bjs", "36,264"), ("bjs", "8,628 of staff sexual misconduct"), ("bjs", "nearly 82%"), ("bjs", "38% of staff-on-inmate")])

e("race", "USA", [
 "State prisons hold Black Americans at nearly five times the rate of white Americans. One in every 81 Black adults in the country is in a state prison tonight. In Wisconsin it is one in 36. In twelve states more than half the prison population is Black.",
 "It is easy to hear that as a statement about who commits crime, so it helps to walk through the stages. Police decide which streets to patrol. Prosecutors decide whether to charge the same conduct as a felony, which is the more serious kind of crime. A judge decides who waits in jail, and money decides who gets out. Legislatures decided that some drugs carry far longer terms than others. A small tilt at each stage multiplies through to the last one. Nobody along the way needs to think of themselves as prejudiced for it to come out like this.",
 "The gap is much wider in some states than in others. Seven, including California, Connecticut and New Jersey, hold Black residents at more than nine times the white rate. That variation tells you law and policy are doing a lot of the work. Nine states have also cut their prison population by 30 per cent or more in recent years, which shows the numbers move when somebody decides to move them."],
 ["color"], [("color", "nearly 5 times the rate"), ("color", "one in 81"), ("color", "one of every 36"), ("color", "larger than 9 to 1"), ("color", "In 12 states, more than half"), ("color", "by 30% or more")])

e("children", "USA", [
 "Courts in the United States can try a child as an adult, sentence them as an adult and, in some states, tell them that they will die in prison. Until 2012, 28 states and the federal government had laws under which that last sentence was automatic for certain crimes. The law did not let the judge take the child's age into account.",
 "The Supreme Court stopped the automatic version in a case called Miller v. Alabama, on the ground that children are different: more impulsive, easier to push into things, and more able to change. It did not ban the sentence. A judge may still choose it, and in 2021 the Court ruled that the judge does not first have to find that the child is beyond rehabilitation.",
 "The children who get these sentences were very often being hurt at home before they ever hurt anybody. If this matters to you, the decision sits with your state legislature. A state can abolish life without parole for children with a single ordinary statute, and many already have."],
 ["jlwop"], [("jlwop", "28 states"), ("jlwop", "permanent incorrigibility"), ("jlwop", "victims of abuse themselves")])

e("disenfranch", "USA", [
 "Forty-eight American states take away your vote after a felony conviction, for some period. In the 2024 election about 4 million people could not vote for that reason. Seven in ten of them were not in prison. They were living at home, working and paying tax.",
 "Florida is the place to study. In 2018 its voters approved a constitutional amendment giving the vote back to most people who had finished their sentences. The next year the legislature passed a law saying that you have not finished your sentence until you have paid every court fee and fine. More than 961,000 Floridians still cannot vote, and about 730,000 of them have completed their sentences. In Florida and Tennessee one adult in every 17 cannot vote.",
 "This is unusual. Human Rights Watch, The Sentencing Project and the ACLU compared the laws of 138 countries. In 73 of them a conviction never or rarely costs you your vote. The practical effect is that the people who know most about police, courts and prisons have no say in electing the sheriff, the prosecutor, the judge or the legislators who write the sentences. If you have a conviction, do not assume that you cannot vote. The rules differ in every state, and officials have wrongly told many people that they cannot vote."],
 ["locked", "outstep"], [("locked", "4 million"), ("locked", "48 U.S. states"), ("locked", "Seven out of 10"), ("locked", "730,000 Floridians"), ("locked", "over 961,000"), ("locked", "one of every 17 adults"), ("outstep", "73 of the 138")])

# =========================================================== El Salvador
e("admin_det", "SLV", [
 "In March 2022, after a weekend of gang killings, El Salvador's government declared a state of exception. It was meant to last thirty days. Congress has renewed it every month since. Under it the police can arrest you without a warrant, and the protections that normally start at the moment of arrest do not apply.",
 "Security forces have now detained more than 93,000 people, including more than 3,000 children. About 120,000 people are in prison, in a country of six million. Before the emergency the figure was about a third of that. Hundreds have died in custody; Amnesty International had counted at least 470 by July 2026.",
 "The murder rate has fallen a long way, and many Salvadorans who lived under the gangs support what the government did. Set that beside how little it takes for the police to arrest you. Police officers told Human Rights Watch that many of their reports rest on things like anonymous calls, and that they had arrest quotas to fill. Once the rules that make police explain an arrest are gone, they are gone for everybody, and the person who was never in a gang has no way to prove it."],
 ["hrwsvmass", "hrwsv", "amnsv"], [("hrwsvmass", "over 93,000 people"), ("hrwsvmass", "3,000 children"), ("hrwsvmass", "120,000 people"), ("hrwsvmass", "tripling the prison population"), ("hrwsvmass", "arrest quota"), ("hrwsvmass", "anonymous calls")], via="fetch+search")

e("special_courts", "SLV", [
 "Since early 2026 El Salvador has been trying the people it swept up, hundreds at a time. Human Rights Watch read four indictments that between them accused more than 600 people, and one ruling that sentenced more than 120 at once.",
 "A criminal trial exists to answer one question: did this person do this thing? You cannot answer that for 300 people in one sitting. Lawyers said that public defenders, the lawyers the state pays for, got a few minutes for dozens of clients. Prosecutors read from police reports that called people collaborators or lookouts and did not say what each of them had done. The court keeps the judges' names secret, even from the defence. One judge opened a mass hearing by announcing that they were there to convict all members of the gang.",
 "Suppose that you are on that screen, and that you were only selling fruit on the wrong corner on the wrong afternoon. Nobody asks you about it at any point in the day. The court convicts you as part of a list. It convicts the guilty the same way, so the families of the gangs' victims do not learn who killed their relatives either."],
 ["hrwsvmass"], [("hrwsvmass", "four indictments covering over 600 defendants"), ("hrwsvmass", "over 120 people"), ("hrwsvmass", "We are here to convict all MS-13 members"), ("hrwsvmass", "has not been disclosed")])

e("jud_capture", "SLV", [
 "To see how the mass trials became possible, go back to 2021. In May of that year a new pro-government majority in the legislature removed all five judges of the Constitutional Chamber, the court that can strike down a law, along with the attorney general, and put in replacements. In September it passed laws letting the Supreme Court and the attorney general dismiss any judge or prosecutor aged 60 or over and transfer others to new posts.",
 "On paper the country still has courts. What changed is what happens to a judge who says no. Since then the state has retired or moved independent judges, and those who remain have seen it. When the government declared the emergency the following year, it had already replaced the one court that could have asked whether it was lawful."],
 ["hrwsv"], [("hrwsv", "all five judges"), ("hrwsv", "aged 60 or older"), ("hrwsv", "dismiss or reassign independent judges")])

e("children", "SLV", [
 "In February 2025 El Salvador changed its juvenile law so that it can move children held for organised crime offences into adult prisons, in a separate wing. The police have detained more than 3,000 children under the state of emergency.",
 "International rules tell prisons to keep children apart from adults, and the reason is practical. A 15-year-old in an adult prison has no school and nobody trained to deal with children, and depends for safety on the gate between two wings staying shut. The adult prisons hold more than two people for every place."],
 ["hrwsv", "hrwsvmass"], [("hrwsv", "Juvenile Criminal Law"), ("hrwsv", "adult prisons"), ("hrwsvmass", "3,000 children"), ("hrwsv", "more than double the country")])

# =========================================================== Mexico
e("auto_remand", "MEX", [
 "Normally, before a judge can jail you to wait for a trial, the judge has to ask whether you are likely to run or to hurt somebody. Mexico's Constitution contains a list of crimes for which the judge may not ask. If the prosecutor accuses you of something on the list, you go to jail until the trial is over. The name for it is prision preventiva oficiosa, automatic pre-trial detention. The accusation itself puts you inside.",
 "Daniel Garcia Rodriguez and Reyes Alpizar Ortiz spent more than 17 years inside that way before a verdict. The Inter-American Court of Human Rights, whose rulings Mexico has agreed to obey, took their case and ruled in January 2023 that automatic detention breaks the American Convention on Human Rights. It has now told Mexico twice to get rid of it.",
 "Mexico's Congress has gone the other way. It has passed a series of laws that make the list longer, the latest in April 2025. In September 2025 it made it harder to ask a court to order somebody's release. About four in ten people in Mexican prisons are still waiting for a sentence. If you are poor and someone with influence accuses you of the right crime, the case against you never has to be good enough to win. The prosecutor only has to file it."],
 ["iachr", "hrwmx"], [("iachr", "más de 17 años"), ("hrwmx", "expand mandatory pretrial detention"), ("hrwmx", "twice ordered Mexico"), ("hrwmx", "harder for people to request injunctions"), ("hrwmx", "Around 40 percent")])

e("jud_elect", "MEX", [
 "Mexico is replacing every judge in the country by popular vote. A constitutional amendment passed in September 2024 ordered all of them, from local courts up to the Supreme Court, to step down and run for election or leave. The first round in June 2025 filled half the judiciary, 881 federal judgeships and the whole Supreme Court among them. The rest follow in 2027.",
 "People had real complaints about the old courts. Try, though, to picture the ballot. Voters had to choose from long lists of names that most had never heard of, for jobs that most could not describe. Turnout was low. A judge who needs votes also needs money and protection to campaign, and in a country with armed criminal groups there are people ready to offer both.",
 "The amendment also set up a new Judicial Disciplinary Tribunal with broad power to punish or remove judges. If your case is against the government, or against somebody the government likes, the person hearing it now has two things to worry about: the next election and that tribunal."],
 ["hrwmx"], [("hrwmx", "881 federal judges"), ("hrwmx", "Judicial Disciplinary Tribunal"), ("hrwmx", "low turnout"), ("hrwmx", "popular elections in 2025 and 2027")])

# =========================================================== Japan
e("incommunicado", "JPN", [
 "In Japan the police can hold and question you for up to 23 days before anybody has to charge you with a crime, and they do not let your lawyer into the room. When the 23 days are up they can arrest you again on a related accusation and start a fresh 23. They usually hold you at the police station itself, where the same officers question you.",
 "If you stay silent, or say that you did not do it, the court is likely to refuse you bail even after the charge. It treats denial as a sign that you might tamper with the evidence. Admit it, and bail becomes possible. Japanese lawyers call this hostage justice: you are the hostage, and the confession is what buys your release. Human Rights Watch recorded the case of a parent who spent about nine months in detention after a baby's death. Prosecutors said that they would charge the other parent too if there was no confession.",
 "Imagine losing your job in week two and your flat in month three, and seeing your family through glass or not at all. Every day somebody tells you that this stops when you sign. People sign. In March 2025 four people who had been through it took the government to court in Tokyo, the first case of its kind, arguing that the law allowing it breaks the Constitution."],
 ["hrwjp23", "hrwjp"], [("hrwjp23", "23 days"), ("hrwjp", "hostage justice"), ("hrwjp", "four former detainees"), ("hrwjp23", "approximately nine months")])

e("conv_rate", "JPN", [
 "If your case goes to trial in Japan, the chance of conviction is 99.8 per cent. Japanese prosecutors explain that they are careful and only charge cases they are sure of. There is some truth in that, because they drop a great many.",
 "Look at what follows from it. If the courts convict nearly everyone, the prosecutor makes the real decision alone, in an office. No defence lawyer is present and nobody publishes the reasons. The trial that comes afterwards confirms it. It also puts a judge in an odd position: acquitting somebody means telling the prosecution service it made the kind of mistake it says it does not make.",
 "Put the number next to the way the police gather evidence. Many of these cases rest on a confession obtained during weeks of questioning without a lawyer. A very high conviction rate can mean the police always find the right person. It can also mean the system has no working way of noticing when they have not."],
 ["hrwjp23"], [("hrwjp23", "99.8 percent conviction rate"), ("hrwjp23", "question them without a lawyer")])

e("death", "JPN", [
 "Nobody tells people on death row in Japan the date. They find out on the morning it happens, hours before. The families and lawyers hear about it afterwards. At the last count 105 people were living that way. The state executed one in 2025.",
 "In daily terms it means that for years, in some cases decades, every set of footsteps in the corridor in the morning might be for you. The government says advance notice would distress prisoners. The secrecy also means no lawyer can go to a court that morning to ask for a stay."],
 ["hrwjp"], [("hrwjp", "only on the day it takes place"), ("hrwjp", "105 people remained on death row")])

# =========================================================== China
e("conv_rate", "CHN", [
 "According to the group Safeguard Defenders, which worked from the courts' own annual reports, Chinese courts convicted 99.975 per cent of the people on trial in 2022. In other words, of every 4,000 people who stood trial, one walked free. In 2013 it was 825 acquittals out of 1.16 million defendants, and it has become rarer since.",
 "A Chinese criminal court does not work as a contest in which two sides argue and the judge decides. Police, prosecutors and courts answer to the same Communist Party committees, and by the time a case reaches a judge the important people have already agreed on it. An acquittal would mean that the police, the prosecutor and the officials above them had all been wrong.",
 "For the person in the dock, what there is to fight over is the length of the sentence. Lawyers know it, and often advise pleading guilty and showing remorse. Anyone who insists on innocence gets the same verdict and risks a longer term for a bad attitude."],
 ["convwiki"], [("convwiki", "99.975%"), ("convwiki", "825 people acquitted")])

e("death", "CHN", [
 "Amnesty International believes that China executes more people than any other country, and China will not say how many. The number is a state secret by law. Amnesty International stopped publishing an estimate years ago and says only that it believes the figure runs into the thousands each year. So whenever you read a world total for executions, including the one on this map, remember that the largest number in it is missing.",
 "The secrecy has a use. Without a count nobody can ask whether executions are going up or down, whether they fall mostly on the poor or on a particular province, or how many were mistakes."],
 ["amn"], [("amn", "classified as a state secret")])

# =========================================================== Russia, Georgia
e("plea", "RUS", [
 "In 2008, 37 per cent of Russian criminal cases ended with a guilty plea in exchange for a lighter sentence. Six years later it was 64 per cent. By then nearly two thirds of cases went through a procedure where the court does not examine the evidence.",
 "The offer is simple. Agree to what the investigator has written and the law caps your sentence at a fraction of the maximum. Refuse, and you face the full range in courts that almost never acquit. When losing is nearly certain, a discount is hard to turn down, whether or not you did it. And for the investigator the deal has an extra attraction: nobody will ever look closely at how the investigator built the case or got the confession."],
 ["ft"], [], via="search")
e("plea", "GEO", [
 "Georgia is the clearest example of how quickly a country can stop holding trials. In 2005 12.7 per cent of criminal cases ended that way. By 2012 it was 87.8 per cent.",
 "The government brought it in as a cure for corrupt and slow courts, and it did clear the backlog. It also changed what an arrest means. Once nearly nine cases in ten end in a deal, an arrest is close to a conviction. The only thing left to talk about is the price. If you want to know what happens when a government promises to speed up justice by letting people plead out, these seven years in Georgia are the place to look."],
 ["ft"], [], via="search")
e("status_crimes", "RUS", [
 "In May 2025 a Russian military court gave Sergei Veselov 13 years in prison. Veselov had written on the wall of a bus shelter roughly how many Russian soldiers had been killed in Ukraine. That is the whole offence: a number, on a wall, that the government did not want written down.",
 "Two kinds of law do most of this work. One makes it a crime to spread what the authorities call false information about the army. The other punishes any dealings with an organisation they have labelled extremist, and it reaches a long way. In April 2025 four journalists got five and a half years each for allegedly producing material for Alexei Navalny's anti-corruption foundation. In January a court jailed three of Navalny's lawyers for acting as his lawyers.",
 "You can see how it spreads. First the person who speaks goes to prison, then the reporter who covers it, then the lawyer who turns up in court. That leaves very few people willing to help the next person the police arrest."],
 ["hrwru"], [("hrwru", "13 years in prison"), ("hrwru", "three lawyers"), ("hrwru", "four journalists to five-and-a-half years")])

# =========================================================== Germany
e("fines_jail", "DEU", [
 "Get caught on a German tram without a ticket a few times and a court can fine you. If you cannot pay the fine, you go to prison. The law is section 43 of the Criminal Code and the German word is Ersatzfreiheitsstrafe, substitute imprisonment. So a court decides that what you did does not deserve prison, and you go to prison anyway because you have no money.",
 "At the end of 2022 there were 4,679 people in German prisons for that reason alone on a single day. Germany softened the law from February 2024. Two days' worth of fine now costs one day in prison, where it used to cost two. By the end of 2025 the number had dropped to 2,353. That shows how directly the figure follows the rule. Those are one-day snapshots, and because most of these stays are short, far more people pass through in a year. The government told parliament it cannot say how many.",
 "The people this catches are mostly those who do not open their post: people who are homeless, addicted, ill or drowning in other debts. Anyone in this position can usually ask to pay in instalments or work the fine off, and local advice centres will help with the letter. You have to ask before the police come."],
 ["bt"], [("bt", "4.679"), ("bt", "2.353"), ("bt", "1. Februar 2024")])

# =========================================================== Australia
e("children", "AUS", [
 "In most of Australia the police can arrest and charge a child of ten, and a court can lock that child up. That is year four or five of primary school. About 700 children aged 10 to 17 are behind bars, and more than six in ten of them are First Nations children, who make up a small share of Australia's children overall.",
 "Some states have been making it tougher. Queensland runs what it calls adult crime, adult time: children convicted of certain offences get adult penalties, up to life, and in May 2025 it added 20 more offences to the list. Tasmania has held children in police watch houses, where staff cannot keep them properly apart from adults. In Western Australia the authorities put children in a cellblock of an adult men's prison.",
 "The United Nations committee on children's rights tells countries not to treat anybody under 14 as a criminal. The reasons are practical. A ten-year-old does not weigh up consequences the way an adult does. A spell in a cell gives that child a record, a lost school year and a set of older friends."],
 ["hrwau"], [("hrwau", "About 700 children"), ("hrwau", "over 60 percent"), ("hrwau", "adult men"), ("hrwau", "subjecting them to harsher penalties including life sentences"), ("hrwau", "adding 20 new offenses"), ("hrwau", "at least 14"), ("hrwau", "cannot be adequately separated from adults")])
e("mand_min", "AUS", [
 "In 1996 Western Australia passed a law that a third burglary meant at least twelve months in prison, no matter what the person took. The Northern Territory followed in 1997 with fixed terms for property crime, rising each time. The court could not ask whether the thing was a car or a packet of biscuits.",
 "The rule said nothing about race. It fixed a penalty for the kinds of offence that police most often charged poor people in remote towns with. In the Northern Territory the imprisonment of Indigenous women rose by 223 per cent. That is how a law with no mention of a group in it can land almost entirely on that group. When a politician offers a fixed sentence for a named crime, ask who the police arrest for that crime now."],
 ["mandwiki"], [("mandwiki", "223%"), ("mandwiki", "Western Australia")])
e("private_prisons", "AUS", [
 "Australia keeps a bigger share of its prisoners in private hands than any other country. In 2011 it was 19 per cent, close to one in five, and that group had been growing almost twice as fast as the publicly run one. A contractor runs every one of its immigration detention centres.",
 "Governments like these contracts because the company pays to build the prison and the cost is spread over decades. The other side of it is that the staff work for the company and the company writes the incident reports. The government can also keep much of the contract secret, as a business matter. If something goes wrong inside, the department sends a family with questions to the contractor, and the contractor sends them back. The firms are on a separate map, The Captive Market."],
 ["igt"], [("igt", "19 percent"), ("igt", "wholly private"), ("igt", "95 percent increase")])

# =========================================================== United Kingdom
e("private_prisons", "GBR", [
 "By 2012 England and Wales had 14 private prisons holding roughly 14 per cent of all prisoners, up from 8 per cent in 2000. Scotland held 17 per cent privately. Immigration detention went further: a company held 73 per cent of the people detained over their papers.",
 "The argument was that business would do it cheaper and better. The research collected by The Sentencing Project finds no reliable saving and no better results, and the reason is not mysterious. Most of the cost of a prison is wages. A company that gets a fixed price per prisoner makes money by hiring fewer officers and paying them less. Those officers leave sooner. For the person in the cell that means more hours locked in, because there is nobody to unlock the door, and less chance that somebody notices when they are in trouble. A separate map, The Captive Market, shows which firms hold the contracts."],
 ["igt"], [("igt", "roughly 14 percent"), ("igt", "73 percent"), ("igt", "17 percent of Scotland"), ("igt", "perform no better")])

# =========================================================== Israel
e("admin_det", "ISR", [
 "Administrative detention means a military commander signs an order and you go to prison. There is no charge and no trial. The army tells you and your lawyer that it has secret evidence that you are a danger. It does not tell you what the evidence is. The order lasts up to six months. When it runs out the army can renew it, again and again.",
 "At the end of June 2026 Israel was holding 3,198 Palestinians this way. At the start of 2021 it was 486. The December 2026 count is 2,987, and Israel holds a further group from Gaza under a separate law for what it calls unlawful combatants. That law gives them even fewer protections. Add the people awaiting trial, and far more Palestinians are in Israeli prisons without a conviction than with one.",
 "Think through how you would defend yourself. You cannot offer an alibi, which is proof that you were somewhere else, because nobody has told you what you are supposed to have done or when. You cannot question the informer. Your family cannot count the days, because there is no date. The law of war does allow detention without trial in rare cases and for a short time. Here the army uses it on thousands of people as a matter of routine."],
 ["btselem", "hamoked", "hrwil"], [("btselem", "3,198"), ("btselem", "486 (485)"), ("hamoked", "2,987 administrative detainees"), ("hamoked", "1,549 sentenced prisoners"), ("hrwil", "secret evidence")])
e("special_courts", "ISR", [
 "The police can arrest two people on the same road in the West Bank for the same act and take them to two different legal systems. An Israeli settler goes before a civilian court in Israel, with the protections Israeli citizens have. A Palestinian goes before a military court, where the judge and the prosecutor are both army officers.",
 "It touches ordinary things: how long the authorities can hold you before you see a judge, when they may question a child and who may be present, and what counts as an offence. Joining a banned organisation or holding an unlicensed protest can be a crime under military orders that an Israeli neighbour is not subject to. Human Rights Watch describes the treatment of Palestinians as amounting to the crime of apartheid."],
 ["hrwil"], [("hrwil", "try them in military courts"), ("hrwil", "apartheid")])
e("deaths", "ISR", [
 "At least 75 Palestinians have died in Israeli custody since 7 October 2023, and in many cases the authorities have kept the body. Without a body there can be no independent examination, so the family has only the prison's word for what happened.",
 "Human Rights Watch reports torture and sexual violence. It also says that guards withhold food and medical care. On 1 October 2025 Israel held more than 11,000 Palestinians, most of them without a conviction. So a court had not found most of the people in these conditions guilty of anything."],
 ["hrwil"], [("hrwil", "At least 75 Palestinians have died in detention"), ("hrwil", "more than 11,000 Palestinians"), ("hrwil", "denied adequate food and medical care")])

# =========================================================== Turkey
e("jud_capture", "TUR", [
 "On 15 July 2016 part of the Turkish army tried to overthrow the government and failed. By the next day the board that appoints judges had suspended 2,745 of them and ordered their arrest. A list that long takes longer than a night to draw up.",
 "Losing that many judges in a day does more than empty courtrooms. Every judge left behind, and every new one hired in a hurry, learned what happens to a judge who is thought to be on the wrong side. The accusation was a supposed link to the movement the government blamed for the coup. Afterwards it was these same courts that tried the journalists, teachers and opposition politicians arrested in the same wave."],
 ["trwiki"], [("trwiki", "2,745")])

# =========================================================== Singapore, Thailand
e("corporal", "SGP", [
 "Courts in Singapore can have a man under 50 beaten with a rattan cane, up to 24 strokes in one trial, always on top of a prison term. Trained officers do it inside the prison, out of public view. A doctor stands by to certify that the prisoner can take it. The cane is long and thick, and the officer strikes the bare buttocks.",
 "For some offences the judge has no choice. The list includes rape and drug trafficking, but also unlicensed moneylending and, for foreigners, staying in the country more than 90 days past the end of a visa. So a court can have a migrant worker caned because a permit ran out. Women are exempt, and so are men over 50, which tells you the law itself recognises how severe it is. Nobody tells the prisoner the date in advance. Singapore inherited the punishment from British colonial rule and has widened it since."],
 ["sgwiki"], [("sgwiki", "24 strokes"), ("sgwiki", "overstay by more than 90 days"), ("sgwiki", "Always ordered in addition to a prison sentence")])
e("death", "SGP", [
 "Singapore hanged 17 people in 2025, 15 of them over drugs. The law sets a weight. If the police catch you with more than that, the court assumes that you were selling it. It is then up to you to prove otherwise, which turns the usual rule upside down.",
 "The people caught with the bag are often couriers, whom somebody paid to carry it. Those who organise the trade do not carry bags. In at least three of the 2025 cases the judge found that the person was only a courier, and the state hanged them anyway. To escape the rope, the law says, a courier needs a certificate from the prosecutor saying that they gave useful help. A courier who knows very little about the organisers has nothing useful to offer, and so cannot get one."],
 ["amnff", "amn"], [("amn", "Singapore 17"), ("amn", "At least three men had been found by the judge to have been")], via="fetch+search")
e("status_crimes", "THA", [
 "Section 112 of Thailand's Criminal Code makes it a crime to insult the king, the queen or the heir. Each insult carries three to fifteen years, and each post counts separately. That is how Mongkhon Thirakot, an activist who shared messages on Facebook, got 50 years in January 2024.",
 "Anybody can file the complaint. It does not have to come from the palace, so the law works as a weapon between neighbours, colleagues and political rivals. After the charge, judges usually refuse bail, which would let you wait at home. So you wait in jail for months. You cannot easily defend yourself by arguing that what you wrote was true, or even repeat it in open court, since repeating it may be another offence. Most people plead guilty because it halves the sentence. Everybody else learns what not to type."],
 ["thwiki"], [("thwiki", "three to fifteen years"), ("thwiki", "50 years"), ("thwiki", "routinely deny bail")])

# =========================================================== Iran, Saudi Arabia
e("death", "IRN", [
 "Iran executed at least 2,159 people in 2025, an average of about six a day. It is the highest number Amnesty International has recorded there since 1981, and it accounts for roughly four in every five executions recorded anywhere that year. At least 998 were for drug offences.",
 "The trials can be extraordinarily short. Zahra Shahbaz Tabari, sentenced to death in October 2025 for belonging to a banned opposition group, wrote from prison that the trial took ten minutes. Armed rebellion and enmity against God, two charges used against political opponents, are so loosely worded that they can cover almost any contact with the wrong people. Scores of people are on death row for things they did as children.",
 "So the number tells you about more than crime. A court can hang somebody after ten minutes, on a charge that it can stretch to fit. That frightens everyone else. The count is this high partly because nobody in the process can slow it down."],
 ["amnff", "amn", "hrwir"], [("amn", "Iran 2,159+"), ("hrwir", "crimes committed as children"), ("hrwir", "no more than ten minutes")], via="fetch+search")
e("death", "SAU", [
 "Saudi Arabia executed at least 356 people in 2025, and two in every three of them, 240 people, for drug offences. Of those 240 people, 188 were foreign nationals, which is 78 per cent. International law keeps the death penalty, where it exists at all, for intentional killing, and carrying drugs is not that.",
 "Essam Ahmed was an Egyptian fisherman, arrested on his boat in 2021 and executed in December 2025. He said that a man with a gun had forced him to carry the drugs, and that officers tortured him after his arrest. Think about what being a foreigner means at each step of a case like that. The questioning and the trial are in a language you may not read. Your family is in another country and may not know about the arrest. In 2023 there were only two executions for drugs in Saudi Arabia. By 2025 there were 240. That rise came from a decision about how to use the law, and the government can reverse a decision like that."],
 ["amnff", "amn"], [("amn", "Saudi Arabia 356+"), ("amn", "foreign nationals (188, or 78%"), ("amn", "only two in 2023"), ("amn", "Egyptian fisherman Essam Ahmed")], via="fetch+search")
e("special_courts", "IRN", [
 "Iran has a separate set of courts, the Revolutionary Courts, for anything the state considers a threat to its security, which in practice includes protest, journalism and belonging to the wrong religion. They work apart from the ordinary courts, and the charges they try are the vaguest in the law.",
 "In October 2025 one of these courts sentenced Zahra Shahbaz Tabari to death on a charge of armed rebellion. Tabari's letter from prison says the hearing lasted no more than ten minutes."],
 ["hrwir"], [("hrwir", "Revolutionary Court sentenced Zahra Shahbaz Tabari"), ("hrwir", "no more than ten minutes")])

# =========================================================== Philippines
e("money_bail", "PHL", [
 "The Philippines took its bail system from the United States during American rule. Only in these two countries will a private company put up your bail for a fee. The Constitution promises that bail will not be excessive. In practice a sum that is small change to one person is several months' wages to another. The one who cannot pay goes into some of the most crowded jails in the world, to wait for a court that may be years behind.",
 "This is a large part of why so many people in Philippine jails are still waiting for a trial. The court offered to release them, at a price they did not have."],
 ["bailwiki"], [("bailwiki", "Only the Philippines")])
e("pretrial", "PHL", [
 "One case shows how long it can last, and how it can end. Police arrested Frenchie Mae Cumpio, a young community journalist, in February 2020 and charged her with having illegal guns and explosives. Prosecutors added a charge of financing terrorism the following year. Possession of firearms is not bailable, so she waited in jail for nearly six years.",
 "In January 2026 the court finally ruled. It acquitted her of the weapons charge, the one that had kept her inside, and convicted her of financing terrorism, with a sentence of 12 to 18 years. So the state held her for six years on an accusation that did not stand up. Nobody gives those years back or even says sorry for them. Press freedom groups have condemned the conviction, and her lawyers said they would appeal."],
 ["hrwph", "cpj"], [("hrwph", "five years after police arrested"), ("cpj", "12 years and five months"), ("cpj", "acquitted Cumpio on a separate charge")])

# =========================================================== Haiti, Brazil, Egypt, Bangladesh, India
e("pretrial", "HTI", [
 "In September 2025 Haiti's prisons held 7,274 people, and 81 per cent of them were still waiting for a trial. Gangs control most of the capital, and much of the justice system there cannot work. The cases stop, and the people attached to them stay where they are.",
 "At least 139 of them died during the year, most from illnesses that come from not having enough to eat. Someone arrested over a stolen phone can die of hunger before a court has opened the file."],
 ["hrwht"], [("hrwht", "7,274"), ("hrwht", "At least 139 died")])
e("overcrowd", "BRA", [
 "Brazil has one of the largest prison populations in the world. Human Rights Watch counted more than 674,500 people in its cells in December 2024, 35 per cent more than the buildings have room for. The World Prison Brief's larger total for the country includes people serving sentences at home.",
 "Overcrowding here has a particular consequence. When there are too few guards to run a wing, somebody else runs it. Brazil's biggest criminal organisations began inside its prisons, and they still recruit there. A new prisoner needs a bed, food and protection on the first night, and the gang can provide them. In return it expects loyalty after release. So each additional person sent to an overfull prison for a small drug offence is, in practice, handed to an organisation that is glad to have them."],
 ["hrwbr"], [("hrwbr", "674,500"), ("hrwbr", "35 percent")])
e("pretrial", "EGY", [
 "Egypt's law sets a limit on how long the state can hold you before trial. The authorities have found a way round it, which Egyptian lawyers call rotation. As the limit approaches, prosecutors open a new case against you with the same accusations, and the clock goes back to zero. Often they say that you did it while you were already in prison.",
 "Judges renew your detention in hearings by video. You sit in a prison room looking at a screen, often with a guard beside you. It is hard to tell the judge then that guards have beaten you. Houda Abdel Moneim, a lawyer who once sat on the country's own human rights council, finished a five-year sentence in October 2023 and was still in custody two years later. With that available, the state has no need to prove anything. It only has to keep opening files."],
 ["hrweg"], [("hrweg", "video conference"), ("hrweg", "in order to keep critics in detention"), ("hrweg", "having completed an unjust five-year sentence in October 2023")])
e("deaths", "EGY", [
 "By September, 44 people had died in Egyptian custody in 2025, on the count of the Committee for Justice. One recurring cause is that prisons refuse medical care. Nobody has to order a death for it to happen. It is enough to leave a sick person without treatment.",
 "In one prison, Badr 3, several political prisoners reportedly tried to kill themselves over the conditions. What decides whether a sick prisoner lives is often whether the officer on duty lets the doctor in."],
 ["hrweg"], [("hrweg", "44 detainees had died in custody"), ("hrweg", "attempted suicide in Badr 3")])
e("pretrial", "BGD", [
 "In Bangladesh a criminal complaint can name ten people and add three hundred unknown others. Those unnamed places stay open. The police can later decide that you were one of the three hundred, arrest you and refuse to let you go. It gives an officer something to threaten you with, and something to sell.",
 "The party that ran the country until 2024 used this against its opponents. Since it fell, the police have used the same device on its own members. They hold hundreds of Awami League supporters as murder suspects, without trial and routinely without bail. Changing who is in power changed who is in the cells. Nobody has changed the rule that lets it happen."],
 ["hrwbd"], [("hrwbd", "routinely denied bail"), ("hrwbd", "hundreds of unnamed individuals")])
e("pretrial", "IND", [
 "For some people the wait is deliberate. India's main anti-terrorism law, the Unlawful Activities (Prevention) Act, tells judges to refuse bail if the police version looks true on its face, and the police write that version. Umar Khalid, a former student arrested in September 2020 after protests against a citizenship law, had been in prison for more than five years without a trial when the Supreme Court decided his case and six others in January 2026. It released five of them on strict conditions. It kept Khalid and another activist, Sharjeel Imam, inside.",
 "The five who were released had also lost more than five years, and there had still been no trial to say whether any of them had done anything. Every other student at a meeting learns from that what it can cost to speak."],
 ["hrwin", "manorama"], [("hrwin", "over five years in prison without trial"), ("manorama", "denied bail to activists Umar Khalid and Sharjeel Imam")])
e("deaths", "IND", [
 "In the first eight months of 2025 India's own National Human Rights Commission registered 1,535 deaths in prisons and 113 in police custody. That is about six prison deaths a day.",
 "Separate the two figures, because they mean different things. Most deaths in prison come from illness, in crowded buildings where most people are still waiting for a trial. Deaths in police custody happen in the first hours or days, while officers question the suspect. The law requires an inquiry by a magistrate each time, but prosecutors rarely charge the officers, since that normally needs the government's permission."],
 ["hrwin"], [("hrwin", "113 deaths in police custody"), ("hrwin", "1,535 deaths in judicial custody")])

# =========================================================== military and mass trials
e("special_courts", "PAK", [
 "After supporters of the former prime minister Imran Khan attacked army buildings on 9 May 2023, Pakistan let the army put civilians on trial. In May 2025 the Supreme Court ruled that this was lawful. The hearings were secret, and the verdicts covered 85 civilians.",
 "Look at who is who in that courtroom. The army is also the victim in these cases. The prosecutor is an officer, the judges are officers, and their promotions depend on other officers. Your family cannot come in and the press cannot report it, and the court does not publish the reasons for the verdict. So the people deciding whether you attacked the army work for the army."],
 ["hrwpk"], [("hrwpk", "military courts could try civilians"), ("hrwpk", "85 civilians"), ("hrwpk", "held in secret")])
e("special_courts", "UGA", [
 "On 31 January 2025 Uganda's Supreme Court said that soldiers may not try civilians, and that it breaks the Constitution. The government's answer was to pass a new law allowing it again.",
 "The use of these courts is not hard to follow. Kizza Besigye, a former presidential candidate and opponent of President Yoweri Museveni, had to appear before one on weapons charges in November 2024. When Besigye's lawyer Eron Kiiza came to the court to represent him, the same court jailed the lawyer for nine months for contempt. Military judges have imprisoned at least 44 other civilians, mostly opposition supporters from around the 2021 election. Anyone thinking of standing for office, or of defending somebody who did, has reason to expect the same."],
 ["hrwug"], [("hrwug", "the Supreme Court banned military trials of civilians"), ("hrwug", "reinstated the trial of civilians before military tribunals"), ("hrwug", "At least 44 other civilians"), ("hrwug", "nine months imprisonment")])
e("status_crimes", "UGA", [
 "In August 2025 a court gave a Ugandan student, Elson Tumwine, two months in prison over a TikTok video criticising President Museveni and the speaker of parliament. Later the same month Juma Musuuza got twelve months for what the court called hate speech and malicious information about the president and his son.",
 "The law used is the Computer Misuse Act, which reads as though it were about hacking. Many countries have passed laws with that label on the front. Look for the clause on insulting or malicious messages. That is the one the police use on people with a phone and an opinion."],
 ["hrwug"], [("hrwug", "Elson Tumwine"), ("hrwug", "12 months imprisonment"), ("hrwug", "Computer Misuse Act")])
e("special_courts", "TUN", [
 "On 19 April 2025 a court in Tunis sentenced 37 people to between 4 and 66 years in prison. They were opposition politicians, lawyers, activists, researchers and business people, tried together for conspiracy against the state. The whole trial took three sessions, and the defendants never got a proper chance to answer the case against them. On appeal in November, 34 of the sentences were upheld at between 5 and 45 years.",
 "Two days after the verdict, police arrested one of the defence lawyers, Ahmed Souab, for remarks questioning whether the judges were independent. The court gave him five years. Tunisia had been the one country to come out of the 2011 uprisings with working elections and a court system people were starting to trust. It took a few years to take that apart, and the government did it largely through the courts."],
 ["hrwtn"], [("hrwtn", "mass trial after just three sessions"), ("hrwtn", "between 4 and 66 years"), ("hrwtn", "34 of the 37"), ("hrwtn", "sentenced him to five years in prison")])
e("special_courts", "MMR", [
 "Since the army seized power in Myanmar in 2021 it has arrested more than 30,000 people, among them 625 children. Special courts inside the prisons hear political cases, and the public cannot attend. In townships under martial law, military courts do it.",
 "Being tried inside the prison means you never leave the custody of the people who arrested you, and there is nobody in the room who does not work for them. Interrogators beat Than Htike Myint, a journalist. A court then gave him five years on terrorism charges, because his phone had the wrong contacts in it. The army also arrests parents, partners and children to make a wanted person give themselves up."],
 ["hrwmm"], [("hrwmm", "special closed courts inside prisons"), ("hrwmm", "more than 30,000 people"), ("hrwmm", "625 children"), ("hrwmm", "Than Htike Myint")])

# =========================================================== migrants
e("migrants", "MYS", [
 "Malaysia was holding about 18,000 migrants, refugees and asylum seekers in July 2025, and one in ten was a child. No judge had looked at whether they should be there, and there is no limit on how long it can go on.",
 "Malaysian law does not recognise refugees at all. Somebody who escaped a massacre in Myanmar is, on paper, the same as somebody who overstayed a holiday. Normally the United Nations refugee agency would go in, find the people who would be in danger at home and get them out. Malaysia has not let it into the centres since 2019. So a person whom no country will take can stay in detention for years, for an offence that amounts to having the wrong papers."],
 ["hrwmy"], [("hrwmy", "18,000"), ("hrwmy", "indefinite detention"), ("hrwmy", "10 percent of detainees were children"), ("hrwmy", "Since 2019")])
e("migrants", "CAN", [
 "Canada has no time limit on immigration detention. Officials can hold a person for months or years without accusing them of any crime, while they try to confirm who the person is or arrange a flight. Some people have spent part of that time in solitary confinement. Many other countries set a limit in law.",
 "For years the border agency also rented space in provincial jails, so it locked up people over paperwork beside people awaiting trial for violence. Campaigners took this on one province at a time, and by September 2025 every province had pulled out. In July, though, the agency had opened its own unit inside a federal prison at Sainte-Anne-des-Plaines, Quebec. The campaign is a good example of what works, and the new unit shows why campaigners have to keep watching after they win."],
 ["hrwca"], [("hrwca", "no time limits on immigration detention"), ("hrwca", "Sainte-Anne-des-Plaines"), ("hrwca", "solitary confinement")])

# =========================================================== other countries
e("children", "ECU", [
 "Ecuador has declared itself to be in an internal armed conflict with its drug gangs, and in 2025 it changed its law on children to match. The longest sentence for a child convicted of a crime linked to that conflict went from 8 years to 15. For a sentence of five years or more, the court now has to send the child to a locked institution.",
 "The gangs recruit children on purpose, by threat and with money, since a child is cheap and replaceable. Fifteen years handed to a 14-year-old takes them to 29, in a prison system where the same gangs recruit."],
 ["hrwec"], [("hrwec", "from 8 to 15 years")])
e("deaths", "ECU", [
 "Since January 2024 the army has been in charge of several of Ecuador's prisons. The government sent it in after years of massacres between rival gangs. Killings inside have taken more than 500 prisoners' lives since 2021. In 2025 two massacres, in Machala and Esmeraldas, left around 60 dead. Independent monitors now report beatings, prisoners cut off from contact with anyone, and soldiers getting in the way of medical care.",
 "Meanwhile tuberculosis killed dozens of prisoners in 2025, with an outbreak in Guayaquil. Tuberculosis is curable with ordinary antibiotics. It spreads where many people share a cell without fresh air, and it kills people who do not get the pills."],
 ["hrwec"], [("hrwec", "tuberculosis killed dozens of detainees"), ("hrwec", "obstruction of medical care"), ("hrwec", "the military has overseen several prisons"), ("hrwec", "More than 500 detainees have been killed")])
e("deaths", "NIC", [
 "At least six political prisoners have died in custody in Nicaragua since 2019. In August 2025 it happened twice in one month. Carlos Cardenas, a lawyer, and Mauricio Alonso, an opposition figure, are two of them. Officers took them away, and for weeks the authorities would not say where they were. Then it emerged that they were dead.",
 "This is why the law in most countries makes the police record an arrest and tell the family at once. When nobody will admit to holding you, nobody is responsible for keeping you alive."],
 ["hrwni"], [("hrwni", "At least six political prisoners have died in custody since 2019"), ("hrwni", "following weeks of enforced disappearance")])
e("deaths", "TJK", [
 "Five activists from the Pamiri minority died in prison in Tajikistan in the first half of 2025. The Pamiris live in the mountains of the east, speak their own languages and follow a different branch of Islam, and the government crushed their protests in 2021 and 2022 and then jailed the people it saw as leaders.",
 "Five deaths in six months is a great many for a group that small. At least six more Pamiri activists are still inside, serving up to 21 years. In March 2025 the president freed 897 prisoners in an amnesty. None of the journalists, activists or opposition politicians was on the list."],
 ["hrwtj"], [("hrwtj", "five ethnic Pamiri activists died"), ("hrwtj", "897 prisoners"), ("hrwtj", "sentenced to 21 years")])
e("jud_capture", "GTM", [
 "In Guatemala the courts have turned on the people who tried to clean them up. Ten years ago its prosecutors, working with a United Nations commission, brought down a president and vice president who went to jail for corruption. Since then more than 50 judges, prosecutors and other justice officials have had to flee the country, many facing charges brought by the office they used to work for.",
 "The lever is the appointment process. Committees pick the senior judges and the attorney general. The United Nations expert on judges says that corrupt people can interfere with those committees. Whoever shapes the committee shapes whom prosecutors go after for the next several years. Jose Ruben Zamora, a newspaper founder whose paper exposed corruption, went back to prison in March 2025. A United Nations panel says that his detention is arbitrary, which means that it has no proper legal basis."],
 ["hrwgt"], [("hrwgt", "Opaque selection processes for justice officials"), ("hrwgt", "over 50 justice system officials remain in exile"), ("hrwgt", "vulnerable to interference by corrupt actors"), ("hrwgt", "Zamora has been arbitrarily detained")])

# ------------------------------------------------------------------ opening paragraph added for some countries
OVER = {
 "USA": dict(t="Nearly 2 million people are locked up in the United States tonight, spread over thousands of separate federal, state, county and tribal systems that each have their own rules. It costs governments and families at least 182 billion dollars a year. You can read most of what follows as one person's path through it. It starts with what the law has already decided, and with what it costs to go home after the arrest. Then it asks why almost nobody has a trial and whom the judge owes. It ends with your wages, your vote and your debts.",
            src=["money", "pie"], chk=[("money", "$182 billion"), ("pie", "nearly 2 million people")]),
}

# practices that belong on this map and are not covered yet (listed in "how complete")
GAPS = ["parole and probation being revoked", "what phone calls and food cost in prison", "punishment boards inside prisons"]

# ------------------------------------------------------------------ the two essays. {..} values are filled by build.py
WORLD = dict(title="Courts and prisons, worldwide", p=[
 "About 11.5 million people are in prison somewhere in the world. For around 3.5 million of them, close to one in three, no court has decided yet whether they did it. The police arrested them, somebody opened a file, and they are waiting for a trial. That share has barely moved in ten years. In {npre50} of the {npre} prison systems that publish the figure, people still waiting are at least half of everyone inside, and among systems holding at least 1,000 people the worst are {toppre}. If you walked into a prison in one of those {npre50} countries and spoke to the first person you met, the chances are that no court has found them guilty.",
 "Waiting would matter less if a trial came at the end of it, and more and more often it does not. Fair Trials and a London law firm looked at 90 countries and found that 66 now have some formal way of getting people to admit guilt and give up their trial in return for a lighter sentence. In 1990 it was 19. This is called a plea deal. Some countries go a very long way with it. In Georgia the share of cases ending in a deal went from 12.7 per cent to 87.8 per cent in seven years. In the United States federal courts, only four defendants in a thousand go to trial and hear the words not guilty. Look at the two facts together. First the court jails you without a verdict. Then the prosecutor offers to let you out if you say that you are guilty. A person who did nothing wrong has every reason to accept.",
 "The same thing has happened to sentences. A review in 2015 counted 137 countries, about four in five, with at least some crimes where the law fixes a minimum and the judge may not go below it. Supporters say it stops judges from being soft. In practice it moves the decision to the prosecutor, because the charge settles the number of years. It also hands the prosecutor a long sentence to threaten you with while you think about the offer.",
 "So the cells fill. {nover} of the {nocc} prison systems with a published figure hold more people than they have room for, led by {topocc}. Governments define capacity themselves, so the real position is often worse. For the person inside, it means taking turns to lie down, a queue for one toilet, and tuberculosis, a lung disease that spreads in crowded rooms. Many of these people are still waiting for a trial. If courts let out the ones who are neither dangerous nor likely to run, a good deal of the overcrowding would go. So the place to start is usually the law on who has to wait in jail. It gets far less attention than the building of new prisons.",
 "All of this assumes an honest judge. The World Justice Project asks ordinary households and lawyers in {nwjp} countries how their criminal courts actually behave, including whether you can buy a result and whether the government can order one. The lowest scores go to {lowwj}. Where the score is low, people are telling the surveyors that the written law does not decide a case. What decides it is who you know, what you can pay and whether anybody powerful is interested in you.",
 "At the far end is the death penalty, and here the direction is mostly good. By the end of 2025, 113 countries had abolished it completely and 145 no longer used it. A few countries carry out nearly all of the rest. Amnesty International recorded at least {extot} executions in 2025, the most since 1981, in 17 countries. One country, Iran, carried out four out of every five. That figure leaves out China, which keeps its number secret. Amnesty believes that it is in the thousands. A death sentence is a judge's order and an execution is the act. Decades can pass between them, so this map counts the two separately.",
 "Very little of this is inevitable. Japan has {jprate} people in prison for every 100,000 who live there. The highest figure among the {nrate} systems is {toprate}. Some of that gap comes from differences in crime. A good part of it is law: who has to wait in jail before a trial, for how long, what the shortest sentence is, and whether you go to prison over a fine that you cannot pay. Somebody passed each of those laws, on a date. You can look each one up, and a parliament can change it."],
 src=["unodc", "wpb", "ft", "pew23", "cpr", "wjp", "amn", "amnff"],
 chk=[("unodc", "11.5 million"), ("unodc", "pre-trial detention")])

INTL = dict(title="What happens between countries", p=[
 "Criminal law stops at the border. No world body can arrest you for shoplifting or send you to a prison of its own. So it is easy to think of this subject as two hundred separate national ones. There is a layer above them, though, and it does four things. It sets rules that nobody enforces. It makes some conduct a crime almost everywhere. It moves prisoners from one country to another for money. And it carries one country's way of running prisons to others.",
 "Start with the rules, because your own government has probably signed them. The International Covenant on Civil and Political Rights, the main treaty on this, says that countries must not jail people before a trial as a general rule. They have to hold the trial within a reasonable time or let you go. It says that a court has to treat you as innocent until somebody proves otherwise, and that nobody can make you testify against yourself. The Nelson Mandela Rules, which the United Nations adopted in 2015, say that no prison may keep anyone alone in a cell for more than 15 days in a row. Hold those sentences up against the country panels on this map and you will see how often countries break them. The Covenant has a committee that reads reports and writes recommendations. The Mandela Rules are not a treaty at all. If a government ignores either of them, nobody can force it to change.",
 "Regional courts come closest to real power, and Mexico shows how far that goes. The Inter-American Court of Human Rights can hear a case from one prisoner and order a state to change its law. Two people had spent more than 17 years in a Mexican jail before a verdict. In 2023 the court ruled in their case that Mexico must abolish automatic pre-trial detention, which jails people before a trial without asking whether they are dangerous. Mexico's Congress answered by adding more crimes to the list. The ruling is still useful. A lawyer in any Mexican courtroom can now quote it to a judge and ask for a client to go home until the trial. It changes nothing until lawyers and judges inside the country do that.",
 "On drugs it runs the other way, and the treaty tells states what they must punish. The United Nations drug convention of 1988 asks every country that joins to make it a crime to possess, buy or grow drugs for your own use, as far as its constitution allows. Nearly every country has joined. That one article is a large part of the reason why a small amount of something in your pocket can land you in a police station almost anywhere. It also means that a government that wants to stop jailing users has to explain itself abroad as well as at home.",
 "Then there is the traffic in prisoners. Sweden has doubled its prison population in ten years and has run out of cells, so it is renting them in Estonia: up to 600 places in the city of Tartu, at 30.6 million euros a year for the first 300 and 8,500 euros a month for each person after that. A place at home would cost up to 11,500. Denmark has agreed to pay Kosovo about 21 million euros a year for 300 places. Belgium and Norway both did the same with the Netherlands. The prisoner serves a Swedish sentence in an Estonian building, a sea away from any visitor. If something goes wrong, each government can say that it was the other's job.",
 "The United States has gone a step further and sent people who were not serving any sentence. In March and April 2025 it flew 252 Venezuelans to El Salvador and had them locked in CECOT, that country's largest prison, and reportedly paid at least 4.7 million dollars. About half had no criminal history. No judge in either country had sentenced them to it. Human Rights Watch and the Salvadoran group Cristosal found that guards tortured them, and that it was systematic. After four months an exchange of prisoners got them out. The United States has since sent people to several other countries that they had no connection with, among them Eswatini, Rwanda and South Sudan. Other governments can learn from this that a plane is enough to put a person beyond the reach of a court. It has happened before. After 2001 the CIA held or moved at least 136 people in secret, and 54 governments helped.",
 "A message can also get you jailed abroad. Interpol is a noticeboard that links the police of its member countries. A red notice asks all of them to find you and hold you. About 86,000 are in circulation, and fewer than one in ten are public. Most people learn that they are on the list when a border officer stops them. Governments use it to reach critics who got away. When Interpol's own review body went through 194 files connected to Russia in 2024, close to half failed to meet its rules. If you have criticised your government and it has an old case against you, ask that body whether there is a notice. It is called the Commission for the Control of Interpol's Files, and it costs nothing to ask. Do it before you travel.",
 "Last, models travel. Starting in 2000, American officials went into Colombia's prison service and rebuilt it on the lines of the United States system. Sixteen new prisons went up, raising capacity by almost 70 per cent, with at least a thousand punishment cells for holding people in isolation. Overcrowding went up afterwards, and people have accused some of the officers the Americans trained of abuses. The same State Department office has trained around 50,000 prison officers from five continents, and by 2017 was working in the prisons of 38 countries. Some of that training is sensible. But a country that takes American blueprints and American manuals also takes the American idea that the answer to a full prison is another one. When a government near you announces a modern new prison, ask who designed it and who is paying, because the answer is often in another country.",
 "The private companies that run prisons in several countries at once belong in this story too. They have a map of their own, The Captive Market, so they are left out here."],
 src=["iccpr", "mandela", "iachr", "hrwmx", "un1988", "euobs", "tovima", "hrwcecot", "hrwus", "osji", "disclose", "dardel", "eji"],
 chk=[("iccpr", "It shall not be the general rule that persons awaiting trial shall be detained in custody"), ("iccpr", "presumed innocent"), ("mandela", "15 consecutive days"),
      ("iachr", "más de 17 años"), ("hrwmx", "expand mandatory pretrial detention"), ("un1988", "for personal consumption"),
      ("euobs", "30.6m annually"), ("euobs", "8,500"), ("euobs", "doubled between 2015-25"), ("tovima", "21 million a year"), ("tovima", "Belgium became the first EU country"), ("tovima", "Norway also transferred 650 prisoners"),
      ("hrwcecot", "252 Venezuelans"), ("hrwcecot", "4.7 million"), ("hrwcecot", "no criminal history"), ("hrwcecot", "systematic violations"), ("hrwus", "South Sudan, Eswatini, and Rwanda"),
      ("osji", "136 known victims"), ("osji", "54 foreign governments"), ("disclose", "86,000 red notices"), ("disclose", "194 files"), ("disclose", "close to 50% failed"),
      ("dardel", "16 new prisons"), ("dardel", "almost 70%"), ("dardel", "1,000 to 1,500"), ("eji", "50,000"), ("eji", "38 countries"), ("eji", "overcrowding has increased")])

# ------------------------------------------------------------------ glossary (plain language)
GLOSS = {
 "pre-trial detention": "Being kept in jail after arrest and before the court has decided whether you are guilty. Also called remand.",
 "remand": "Being kept in jail while waiting for trial or sentence. The same thing as pre-trial detention.",
 "prison population rate": "How many people are in prison for every 100,000 people living in the country. It lets you compare a small country with a large one.",
 "occupancy level": "How full the prisons are compared with the number of people they were built for. 100% is exactly full. 150% means three people for every two places.",
 "official capacity": "The number of prisoners a country's own government says its prisons are designed to hold.",
 "mandatory minimum": "A sentence length written into the law that the judge must give, even if the judge thinks it is too harsh for this case.",
 "plea bargain": "A deal: you plead guilty and give up your trial, and in return the prosecutor drops some charges or asks for a shorter sentence.",
 "trial waiver": "Any system where the accused gives up the right to a full trial, usually in return for a lighter sentence. Plea bargaining is the best known kind.",
 "acquitted": "Found not guilty by the court.",
 "indictment": "The formal document that charges a person with a crime and sends the case to trial.",
 "bail": "Going home while you wait for your trial, instead of sitting in jail. You usually hand over money or make a promise, and you lose the money if you do not come back to court.",
 "parole": "Early release from prison under supervision. Break the conditions and you go back.",
 "life without parole": "A sentence to stay in prison until you die, with no possibility of release.",
 "administrative detention": "Being locked up on the order of an official or the military, without being charged with a crime or given a trial.",
 "solitary confinement": "Being kept alone in a cell for 22 hours a day or more.",
 "retentionist": "A country that still uses the death penalty for ordinary crimes such as murder.",
 "abolitionist in practice": "A country that keeps the death penalty in its law but has not executed anyone for at least ten years.",
 "occupancy guarantee": "A promise in a private prison contract that the government will keep the prison nearly full, or pay for the empty beds.",
 "exonerated": "Officially cleared after a conviction, because the person was shown not to have committed the crime.",
 "state of exception": "An emergency declared by the government that suspends ordinary legal rights, such as the right to see a lawyer after arrest.",
 "military court": "A court run by the armed forces, with officers as judges. It is meant for soldiers.",
 "surety": "A person or company that promises to pay the court if the accused does not turn up.",
 "disenfranchisement": "Taking away a person's right to vote.",
 "daily unit": "In a day-fine system a fine is set as a number of days multiplied by a daily amount based on your income.",
 "age of criminal responsibility": "The youngest age at which a child can be arrested, charged and punished for a crime.",
}
GLAUTO = ["pre-trial detention", "remand", "occupancy level", "official capacity", "mandatory minimum", "plea bargaining", "plea deals", "trial waiver",
          "acquitted", "indictment", "bail", "parole", "life without parole", "administrative detention", "solitary confinement", "retentionist",
          "occupancy guarantee", "exonerated", "state of exception", "military courts", "military court", "surety", "age of criminal responsibility"]
GLALIAS = {"plea bargaining": "plea bargain", "plea deals": "plea bargain", "military courts": "military court"}
