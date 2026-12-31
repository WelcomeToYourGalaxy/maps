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
 "wpb":    ["World Prison Brief, Institute for Crime and Justice Policy Research, Birkbeck, University of London", "https://www.prisonstudies.org/"],
 "wjp":    ["World Justice Project, Rule of Law Index 2025 (via World Bank Data360)", "https://worldjusticeproject.org/rule-of-law-index/"],
 "sec_geo":["US Securities and Exchange Commission, EDGAR company record: GEO Group Inc", "https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=0000923796"],
 "sec_cxw":["US Securities and Exchange Commission, EDGAR company record: CoreCivic, Inc.", "https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=0001070985"],
}

# ------------------------------------------------------------------ families and mechanisms
FAMS = [
 ["sent", "What the law punishes, and for how long", "Statutes that fix the sentence before a judge has seen the case, that set no release date, or that end a life."],
 ["pre",  "Locked up before any verdict", "Rules that hold people who have not been convicted: prison before trial, release sold for cash, and detention with no charge at all."],
 ["conv", "How convictions are produced", "Procedures that deliver a guilty finding without a contested public trial, or with a trial whose result is known in advance."],
 ["bench","Who the judges answer to", "How judges get and keep their posts, who can reach them, and who checks them."],
 ["fees", "Charging the accused", "Fines, fees and bills that turn a conviction into a debt, and the jail that follows when it goes unpaid."],
 ["profit","Prisons as a business", "Contracts and labour arrangements under which a full prison earns money for someone."],
 ["cond", "Conditions inside", "What a sentence consists of in practice once the door closes."],
 ["who",  "Who is taken", "The groups a system holds far out of proportion to their share of the population, and the rights taken from them."],
]
GROUPS = [
 ["prop", "Law and procedure", ["sent", "pre", "conv"]],
 ["work", "Judges, and who is taken", ["bench", "who"]],
 ["fisc", "Money", ["fees", "profit"]],
 ["rule", "Inside the walls", ["cond"]],
]

MECHS = [
 # id, family, name, definition, plain-language "what it means for a person"
 ["mand_min", "sent", "Sentences fixed in advance by the legislature",
  "A mandatory minimum is a floor written into the statute. Once a person is convicted of the offence, the judge must impose at least that term whatever the circumstances. Because the charge now decides the sentence, the power to set it moves from the judge, who sits in open court and gives reasons, to the prosecutor, who picks the charge in private.",
  "The judge is not allowed to decide that the usual sentence is too harsh for what you did. The prosecutor chooses which charge to file, and the charge arrives with the sentence attached. That gives the prosecutor something to bargain with: plead guilty to a lesser charge today, or go to trial and risk the fixed term."],
 ["life_nopar", "sent", "Sentences with no end date",
  "Life imprisonment, life without parole, and open-ended sentences where release depends on a board or minister deciding the person is no longer a danger. The person is sentenced without being given a date on which the sentence ends, and in the case of life without parole the law rules out release altogether.",
  "You are not told when you will get out, or you are told you never will. Good behaviour, age and illness change nothing in law. Prisons fill with old and sick people who are costly to hold and who studies show rarely reoffend."],
 ["death", "sent", "The death penalty",
  "A sentence of death passed by a court and carried out by the state. Amnesty International sorts countries into four groups: abolished for all crimes, abolished except for exceptional crimes such as those under military law, kept in law but with no execution in at least ten years, and retentionist.",
  "A court can order you killed. A wrongful conviction cannot be corrected afterwards, and in several countries the number of people executed is itself a state secret."],
 ["status_crimes", "sent", "Prison for what a person said",
  "Offences defined by speech rather than by harm to anyone: insulting a monarch or head of state, writing or repeating a banned fact, giving legal help to a banned organisation. Sentences are often stacked count by count, so several messages become several decades.",
  "You can go to prison for a sentence you typed. Because each post is charged separately, a handful of them can add up to more years than a killing carries."],
 ["pretrial", "pre", "Prison before trial",
  "Pre-trial detention, also called remand, is the holding of a person who has been accused but not convicted, or convicted but not yet sentenced. International standards treat it as a last resort. The World Prison Brief publishes, for each country, the share of all prisoners who are in this position.",
  "You are in a cell and no court has found you guilty of anything. You may lose your job and home while you wait. People held this way plead guilty more often, because a plea is frequently the fastest way out."],
 ["money_bail", "pre", "Freedom priced in cash",
  "Release before trial made to depend on paying a sum of money. Where a commercial bail industry exists, a private company posts the sum for a fee of around a tenth, which the accused never gets back even if the case is dropped.",
  "Two people face the same charge. The one with money goes home the same day. The one without stays in jail, or pays a company a fee that is never returned."],
 ["auto_remand", "pre", "Detention ordered by the charge, not by a judge",
  "Automatic or mandatory pre-trial detention: the law lists offences for which anyone accused must be jailed until trial. The judge is not permitted to ask whether this person is likely to flee or to harm anyone, which is the test human rights law requires.",
  "If the prosecutor writes one of the listed offences on the charge sheet, you are jailed until the trial ends, however long that takes. No judge is allowed to consider letting you wait at home."],
 ["admin_det", "pre", "Detention without charge or trial",
  "Administrative or preventive detention: a person is held on the order of a minister, a military commander or a security agency, not after a criminal conviction. The evidence is commonly withheld from the detainee, and the order can be renewed.",
  "Nobody accuses you of a specific crime, so there is nothing to defend yourself against. You are not shown the evidence. The order runs for months and can be renewed when it expires."],
 ["incommunicado", "pre", "Interrogation in custody without a lawyer",
  "Rules that let police hold and question a suspect for weeks before any charge, with no lawyer in the room, and that let the clock be restarted by arresting the same person again on a related allegation.",
  "You are questioned for hours a day, for weeks, with no lawyer beside you. Bail is refused while you stay silent or deny the allegation. The quickest way out is to confess."],
 ["plea", "conv", "Convictions by deal instead of trial",
  "Plea bargaining and other trial waiver systems: the accused gives up the right to a trial in return for a lower charge or a shorter sentence. The evidence is never tested in open court. The larger the gap between the offer and the sentence threatened after trial, the stronger the pressure to accept, whether or not the person did it.",
  "You are offered two years if you plead guilty today, and warned of ten if you insist on a trial and lose. Innocent people take that offer. No witness is questioned and no judge weighs the evidence."],
 ["conv_rate", "conv", "Courts that almost never acquit",
  "A conviction rate at or near 100 per cent of the cases that reach trial. It means the decision that matters is the prosecutor's decision to charge, and the trial confirms it.",
  "Once you are charged, the result is settled. Your trial is the step where the sentence is announced."],
 ["special_courts", "conv", "Mass trials and military courts for civilians",
  "Trials of dozens or hundreds of defendants at once, trials held in secret or inside prisons, and trials of civilians by military officers. In each the court cannot, or does not, examine the evidence against one person at a time.",
  "You stand trial with hundreds of strangers, or in front of soldiers, or behind closed doors. Your lawyer gets minutes. The court never looks at what you personally are supposed to have done."],
 ["wrongful", "conv", "Wrongful convictions",
  "People convicted of crimes they did not commit. The count can only be made where there are bodies that reopen cases and records that are public, so the known number is a floor.",
  "Courts convict innocent people, and the ones who are found out are the ones who had someone outside fighting for years to reopen the case."],
 ["jud_elect", "bench", "Judges who run for office",
  "Judges chosen or kept in office by popular vote. Candidates need campaign money, and the people and groups with most reason to give it are those who expect to appear in front of the winner.",
  "The judge hearing your case had to raise money to get the job, and will have to again. Some of it came from companies and interest groups that bring cases to that court."],
 ["jud_capture", "bench", "Judges under government pressure",
  "Dismissal, transfer, discipline or prosecution of judges by the government, and appointment systems the government controls. The World Justice Project asks experts and households in each country whether the criminal courts are free of improper government influence, and scores the answer from 0 to 1.",
  "A judge who rules against the government can be moved, sacked or charged. The others notice. If you are on the wrong side of the people in power, the court is not neutral."],
 ["jud_bribe", "bench", "Corruption in the criminal courts",
  "Bribes and improper payments to police, prosecutors and judges to change what happens to a case. The World Justice Project scores each country from 0 to 1 on whether its criminal justice system is free of corruption, from surveys of legal experts and households.",
  "What happens to your case can depend on who pays. A person with money can buy delay, bail or an acquittal, and a person without it cannot."],
 ["jud_immunity", "bench", "Judges who judge themselves",
  "Rules that shield judges from being sued for what they do on the bench and that leave complaints against them to be handled, usually in private, by other judges.",
  "If a judge treats you unlawfully you cannot sue. You can complain, and the complaint goes to the judge's colleagues, who usually decide it without telling the public."],
 ["fines_jail", "fees", "Jail for an unpaid fine",
  "Laws that convert an unpaid fine or court debt into days in prison. The person was not sentenced to custody; they are locked up for failing to pay.",
  "You were fined, which means the court decided you should not go to prison. You could not pay. Now you are in prison."],
 ["pay_stay", "fees", "Billing prisoners for their imprisonment",
  "Pay-to-stay: charging incarcerated people a daily rate for their cell, and suing them or their families for the total after release.",
  "You leave prison owing the state for every night you spent there. The state can sue you for it, and take wages, savings or an inheritance."],
 ["private_prisons", "profit", "Prisons run for profit",
  "Prisons built or operated by companies under contract to the government, paid per prisoner per day. Many contracts add an occupancy guarantee: the government promises to keep the prison, say, 90 per cent full, or to pay for the empty beds.",
  "A company is paid for every night you are held, and the contract can require the government to keep the cells filled. The firm's income falls if fewer people are locked up."],
 ["prison_labour", "profit", "Prison labour",
  "Work done by prisoners for the prison, the state or private firms, for wages far below the legal minimum or for nothing, often under threat of punishment for refusing.",
  "You work a full day for cents an hour, or for nothing. Refuse and you can be put in solitary or lose visits. Most of what you do earn can be taken back for fees."],
 ["overcrowd", "cond", "More prisoners than places",
  "Occupancy above 100 per cent means a prison system holds more people than the number its own government says it was built for. The World Prison Brief publishes the figure for each country.",
  "Cells built for one hold two or three. People sleep in shifts or on the floor. Disease spreads, food and water run short, and staff lose control of the wings."],
 ["solitary", "cond", "Solitary confinement",
  "Confinement alone in a cell for 22 hours a day or more. The UN's Nelson Mandela Rules prohibit more than 15 days of it in a row.",
  "You are alone in a small cell for 22 hours or more every day, for weeks, months or years."],
 ["deaths", "cond", "Deaths in custody",
  "People who die while held by the state, from violence, untreated illness, hunger or suicide. Most countries publish no reliable count, so the figures come from human rights monitors.",
  "People go into custody alive and come out dead, and nobody is held responsible."],
 ["sexual", "cond", "Sexual violence in custody",
  "Rape and sexual abuse of prisoners by staff or by other prisoners. Official figures count only what is reported and then upheld by the prison's own investigation.",
  "You can be raped in prison by staff or by other prisoners. If you report it, the prison investigates itself."],
 ["corporal", "cond", "Flogging and caning as a sentence",
  "Beating ordered by a court as a criminal punishment, usually in addition to a prison term.",
  "On top of the prison term, the court orders you beaten with a cane."],
 ["race", "who", "Who fills the cells",
  "Imprisonment of a racial, ethnic or Indigenous group at a rate several times its share of the population.",
  "Your chance of going to prison depends heavily on the group you were born into, for the same conduct."],
 ["children", "who", "Children in the adult system",
  "Low ages of criminal responsibility, adult sentences for children, and children held in adult prisons. The UN Committee on the Rights of the Child recommends a minimum age of criminal responsibility of at least 14.",
  "A ten-year-old can be arrested, tried and locked up. A teenager can be given an adult's sentence or put in an adult prison."],
 ["disenfranch", "who", "Losing the vote",
  "Laws that take away the right to vote because of a criminal conviction, in some places for life.",
  "After a conviction you cannot vote, in some places even after the sentence is finished. The people the system affects most have the least say over it."],
 ["migrants", "who", "Immigration detention without a time limit",
  "Detention of migrants, refugees and asylum seekers on administrative grounds, without a criminal charge, a judge's order or a fixed release date.",
  "You have not been accused of a crime. You are held because of your papers, with no court order and no release date."],
]

# ------------------------------------------------------------------ hand entries
# each: mechanism id, ISO3, text, sources (keys), checks [(source key, string that must be on the page)], via
E = []
def e(mid, iso, txt, src, chk, via="fetch", how=None):
    E.append(dict(m=mid, iso=iso, t=txt, src=src, chk=chk, via=via, how=how))

# ---- United States
e("mand_min", "USA",
  "In the federal courts, 24.3 per cent of all cases sentenced in fiscal year 2024 carried a mandatory minimum penalty, and 69.4 per cent of those were drug trafficking cases, on the US Sentencing Commission's count. The prosecutor decides whether to file the charge that triggers the fixed term, so the choice that sets the sentence is made before the case reaches a judge.",
  ["ussc"], [("ussc", "24.3%"), ("ussc", "69.4%")])
e("plea", "USA",
  "Of the 71,954 defendants in federal criminal cases in fiscal year 2022, 89.5 per cent pleaded guilty and another 8.2 per cent had their case dismissed. Only 290 people, about 0.4 per cent, went to trial and were acquitted. A federal trial is now the exception: nine in ten federal convictions are obtained without any evidence being tested in court.",
  ["pew23"], [("pew23", "71,954"), ("pew23", "89.5%"), ("pew23", "290")])
e("life_nopar", "USA",
  "One in seven people in US prisons is serving a life sentence: life without parole, life with parole, or a term of 50 years or more. That was 203,865 people at The Sentencing Project's 2020 census. The number serving life without parole, who can never be released, had risen 66 per cent since the group's first count in 2003.",
  ["splife"], [("splife", "203,865"), ("splife", "66% increase")])
e("wrongful", "USA",
  "Since 1973, at least 204 people who had been wrongly convicted and sentenced to death in the United States have been exonerated, on the Death Penalty Information Center's database. That is one person cleared for every eight executed. These are only the capital cases, which get far more legal attention than ordinary ones.",
  ["dpic"], [("dpic", "204"), ("dpic", "For every 8 people executed")])
e("jud_elect", "USA",
  "In the 2021 to 2022 cycle of US state supreme court elections, candidates, interest groups and political parties spent 100.8 million dollars, the Brennan Center found, nearly twice any earlier midterm cycle after inflation. Outside interest groups, which do not have to be the candidates' own campaigns, accounted for 45.7 million dollars of it, or 45.3 per cent.",
  ["brennan"], [("brennan", "$100.8 million"), ("brennan", "$45.7 million"), ("brennan", "45.3 percent")])
e("private_prisons", "USA",
  "Twenty-seven states and the federal government held 90,873 people in private prisons in 2022, 8 per cent of all state and federal prisoners. When In the Public Interest obtained and read private prison contracts, 65 per cent of them contained an occupancy guarantee: a promise by the government to keep the prison between 80 and 100 per cent full, most often 90 per cent, or to pay for the empty beds. Three Arizona contracts set the quota at 100 per cent.",
  ["sppriv", "itpi"], [("sppriv", "90,873"), ("itpi", "65 percent"), ("itpi", "between 80% and 100%"), ("itpi", "100% quota")])
e("prison_labour", "USA",
  "About 65 per cent of people in US prisons work, roughly 800,000 people. Seven states (Alabama, Arkansas, Florida, Georgia, Mississippi, South Carolina and Texas) pay nothing for most prison jobs, and other states pay on average between 15 and 52 cents an hour for non-industry work. Up to 80 per cent of a wage can be withheld for taxes, room and board, and court costs. Three in four workers surveyed said refusing work brings punishment such as solitary confinement or loss of family visits. Incarcerated workers produce at least 2 billion dollars in goods and 9 billion dollars in prison maintenance services a year. Worth Rises puts the wages withheld from them and their families at as much as 18 billion dollars a year.",
  ["aclu", "wr"], [("aclu", "800,000"), ("aclu", "between 15 and 52 cents"), ("aclu", "$9 billion"), ("aclu", "76 percent"), ("wr", "$18 billion")])
e("pay_stay", "USA",
  "US states bill incarcerated people for the cost of holding them, and a Rutgers University study documented how states then sue those people in civil court to recover the money after release.",
  ["rutgers"], [("rutgers", "sue incarcerated people in civil court")])
e("solitary", "USA",
  "At least 122,840 people are held in solitary confinement in US prisons and jails on a given day, locked in a cell for 22 hours or more. That is 6.08 per cent of everyone in prison or jail, and the authors of the count say it is an undercount.",
  ["solitary"], [("solitary", "122,840"), ("solitary", "6.08 percent")])
e("sexual", "USA",
  "Correctional administrators reported 36,264 allegations of sexual victimisation in adult prisons, jails and other facilities in 2020. The figure counts only what was reported to the authorities running the facility, who also decide whether each allegation is upheld.",
  ["bjs"], [("bjs", "36,264")])
e("money_bail", "USA",
  "People went to jail more than 7 million times in the United States in 2022. Some post bail within hours; many others stay in jail until their case ends because they cannot afford it. The United States is one of only two countries with a commercial bail industry, in which a private company posts the sum for a fee. The other is the Philippines.",
  ["pie", "hrwus", "bailwiki"], [("pie", "more than 7 million times"), ("pie", "too poor to make bail"), ("hrwus", "unable to afford bail"), ("bailwiki", "Only the Philippines")])
e("race", "USA",
  "Black Americans are held in state prisons at nearly five times the rate of white Americans. One in 81 Black adults in the country is serving time in a state prison.",
  ["color"], [("color", "nearly 5 times the rate"), ("color", "one in 81")])
e("children", "USA",
  "Until the Supreme Court's 2012 ruling in Miller v. Alabama, 28 states and the federal government had laws making life without parole mandatory for some crimes committed by children. The Court has since held that such a sentence may still be imposed on a child, and in 2021 that no finding of permanent incorrigibility is needed first.",
  ["jlwop"], [("jlwop", "28 states"), ("jlwop", "permanent incorrigibility")])
e("disenfranch", "USA",
  "Forty-eight US states ban people with felony convictions from voting. An estimated 4 million Americans, 1.7 per cent of the voting-age population, could not vote in the 2024 election for that reason. A joint study by Human Rights Watch, The Sentencing Project and the ACLU describes the country as an outlier among nations in stripping the vote on the basis of a conviction alone.",
  ["locked", "outstep"], [("locked", "4 million"), ("locked", "1.7%"), ("locked", "48 U.S. states"), ("outstep", "outlier nation")])

e("jud_immunity", "USA",
  "No government agency tracks misconduct by US judges nationally. Reuters assembled the record itself: 1,509 cases from 2008 through 2019 in which state or local judges resigned, retired or were publicly disciplined after accusations of misconduct, and a further 3,613 cases from 2008 through 2018 in which states disciplined judges but kept their names and the details of what they did from the public. Nine of every ten judges sanctioned were allowed to return to the bench.",
  ["reuters"], [], via="search")

# ---- El Salvador
e("special_courts", "SLV",
  "Since early 2026, Salvadoran courts have been convicting people detained under the state of emergency in mass trials of hundreds of defendants at a time. Human Rights Watch reviewed four indictments that together covered more than 600 defendants and one decision sentencing more than 120 people. Defence lawyers told it that public defenders were given a few minutes to represent dozens, sometimes hundreds, of people, and that prosecutors relied on police reports and classed defendants as gang 'collaborators' or 'lookouts' without saying what each had done.",
  ["hrwsvmass"], [("hrwsvmass", "four indictments covering over 600 defendants"), ("hrwsvmass", "over 120 people")])
e("admin_det", "SLV",
  "Under a state of exception declared in March 2022 and renewed ever since, police arrest people without a warrant. More than 90,000 people had been detained under it by July 2026 and at least 470 had died in state custody, Amnesty International reported. Human Rights Watch puts the prison population at an estimated 118,000, more than double the system's capacity, and 1.9 per cent of the country's entire population.",
  ["amnsv", "hrwsv"], [("hrwsv", "118,000"), ("hrwsv", "1.9 percent")], via="fetch+search")
e("children", "SLV",
  "In February 2025 lawmakers amended the Juvenile Criminal Law to allow children detained for 'organized crime offenses' to be moved to separate pavilions inside adult prisons.",
  ["hrwsv"], [("hrwsv", "Juvenile Criminal Law"), ("hrwsv", "adult prisons")])

# ---- Mexico
e("auto_remand", "MEX",
  "Mexico's Constitution lists offences for which anyone charged must be jailed until trial (prision preventiva oficiosa). In January 2023 the Inter-American Court of Human Rights ruled on the case of Daniel Garcia Rodriguez and Reyes Alpizar Ortiz, who were kept in pre-trial detention for more than 17 years, and found that automatic detention breaches the American Convention on Human Rights. Congress has since gone the other way: it has passed a series of laws, the most recent in April 2025, to expand mandatory pre-trial detention.",
  ["iachr", "hrwmx"], [("iachr", "más de 17 años"), ("hrwmx", "expand mandatory pretrial detention")])
e("jud_elect", "MEX",
  "A constitutional amendment passed in September 2024 requires every state and federal judge, including the justices of the Supreme Court and the Electoral Tribunal, to step down and be replaced by popular election in 2025 and 2027. The first vote, in June 2025, filled half the judiciary, including 881 federal judgeships and the Supreme Court, on a low turnout. The amendment also created a Judicial Disciplinary Tribunal with broad powers to sanction or remove judges.",
  ["hrwmx"], [("hrwmx", "881 federal judges"), ("hrwmx", "Judicial Disciplinary Tribunal")])

# ---- Japan
e("incommunicado", "JPN",
  "Japan's Code of Criminal Procedure lets a suspect be held for up to 23 days before indictment. Police and prosecutors extend that by arresting the same person again on a related allegation, which starts a new period. Suspects who stay silent or deny the allegation are refused bail, a practice known as 'hostage justice'. In March 2025 four former detainees filed the first lawsuit of its kind in the Tokyo District Court, arguing that the laws allowing it violate the Constitution.",
  ["hrwjp23", "hrwjp"], [("hrwjp23", "23 days"), ("hrwjp", "hostage justice"), ("hrwjp", "four former detainees")])
e("conv_rate", "JPN",
  "Japan convicts in 99.8 per cent of the cases that go to trial, according to 2021 Supreme Court statistics cited by Human Rights Watch. The prosecutor's decision to indict is in practice the verdict.",
  ["hrwjp23"], [("hrwjp23", "99.8 percent conviction rate")])
e("death", "JPN",
  "People on Japan's death row are told of their execution only on the day it takes place. One person was executed in 2025, and 105 remained on death row.",
  ["hrwjp"], [("hrwjp", "only on the day it takes place"), ("hrwjp", "105 people remained on death row")])

# ---- China
e("conv_rate", "CHN",
  "China's conviction rate reached 99.975 per cent in 2022, according to an analysis by the group Safeguard Defenders of reports from the Supreme People's Court and Supreme People's Procuratorate. In 2013, 825 people were acquitted out of 1.16 million put on trial.",
  ["convwiki"], [("convwiki", "99.975%"), ("convwiki", "825 people acquitted")])
e("death", "CHN",
  "Amnesty International believes China carries out thousands of executions a year, more than any other country. The number is classified as a state secret, so Amnesty publishes no figure for it.",
  ["amn"], [("amn", "classified as a state secret")])

# ---- Russia, Georgia
e("plea", "RUS",
  "The share of Russian criminal cases resolved through plea deals rose from 37 per cent in 2008 to 64 per cent in 2014, according to Fair Trials' study of trial waiver systems in 90 countries.",
  ["ft"], [], via="search")
e("plea", "GEO",
  "In Georgia 12.7 per cent of criminal cases were resolved through plea bargaining in 2005. By 2012 it was 87.8 per cent. Fair Trials uses the country to show how fast a trial waiver system takes over once it is introduced.",
  ["ft"], [], via="search")
e("status_crimes", "RUS",
  "In May 2025 a military court sentenced Sergei Veselov to 13 years in prison for writing, on the wall of a bus stop shelter, the approximate number of Russian soldiers killed in Ukraine. In January 2025 a court in Vladimir region sent three lawyers to prison for between three and a half and five and a half years for providing legal services to Alexei Navalny.",
  ["hrwru"], [("hrwru", "13 years in prison"), ("hrwru", "three lawyers")])

# ---- Germany
e("fines_jail", "DEU",
  "German law converts an unpaid fine into prison days (Ersatzfreiheitsstrafe, section 43 of the Criminal Code). On 31 December 2022, 4,679 people were in prison for that reason alone; 4,332 a year later; 2,969 at the end of 2024; and 2,353 at the end of 2025. These are one-day counts. The government says it cannot state how many people are sent to prison this way over a full year. Since 1 February 2024 two daily units of a fine convert into one day in prison, which halves the time served.",
  ["bt"], [("bt", "4.679"), ("bt", "2.353"), ("bt", "1. Februar 2024")])

# ---- Australia
e("private_prisons", "AUS",
  "Australia holds a larger share of its prisoners in private prisons than any other country: 19 per cent of 28,711 prisoners in 2011, on The Sentencing Project's comparison. The privately held population grew 95 per cent between 1998 and 2011, against 50 per cent for the publicly held. Its immigration detention system is run entirely by private contractors.",
  ["igt"], [("igt", "19 percent"), ("igt", "wholly private"), ("igt", "95 percent increase")])
e("children", "AUS",
  "The age of criminal responsibility in most Australian jurisdictions is 10. About 700 children aged 10 to 17 are locked up, and more than 60 per cent of them are First Nations children. In Western Australia the authorities have held children in a cellblock of an adult men's prison.",
  ["hrwau"], [("hrwau", "About 700 children"), ("hrwau", "over 60 percent"), ("hrwau", "adult men")])
e("mand_min", "AUS",
  "Western Australia introduced a mandatory 12-month sentence for a third burglary offence in 1996. The Northern Territory followed in 1997 with mandatory 'three strikes' terms for property offences, which raised the incarceration rate of Indigenous women by 223 per cent.",
  ["mandwiki"], [("mandwiki", "223%"), ("mandwiki", "Western Australia")])

# ---- United Kingdom
e("private_prisons", "GBR",
  "England and Wales had 14 private prisons by 2012: six run by G4S, five by Serco and four by Sodexo. Together they held roughly 14 per cent of the prison population, up from 8 per cent in 2000. In Scotland 17 per cent of prisoners were held privately in 2011, against 9 per cent in 2000. Across the United Kingdom, 73 per cent of immigration detainees were held by private companies.",
  ["igt"], [("igt", "roughly 14 percent"), ("igt", "73 percent"), ("igt", "17 percent of Scotland")])

# ---- Israel / occupied Palestinian territory
e("admin_det", "ISR",
  "At the end of June 2026 the Israel Prison Service was holding 3,198 Palestinians in administrative detention, with no charge and no trial, B'Tselem reports. HaMoked's December 2026 figures give 2,987 administrative detainees and a further 1,458 people held as 'unlawful combatants'. Human Rights Watch notes that the detention orders rest largely on secret evidence.",
  ["btselem", "hamoked", "hrwil"], [("btselem", "3,198"), ("hamoked", "2,987 administrative detainees"), ("hrwil", "secret evidence")])
e("special_courts", "ISR",
  "In the occupied West Bank, Israeli authorities apply Israeli civil law to settlers and military law to Palestinians, who are tried in military courts.",
  ["hrwil"], [("hrwil", "try them in military courts")])
e("deaths", "ISR",
  "At least 75 Palestinians have died in Israeli detention since 7 October 2023, Human Rights Watch reports, and the authorities have often withheld the bodies.",
  ["hrwil"], [("hrwil", "At least 75 Palestinians have died in detention")])

# ---- Turkey
e("jud_capture", "TUR",
  "On 16 July 2016, the day after a failed coup attempt, Turkey's Supreme Board of Judges and Prosecutors removed 2,745 judges from duty and ordered them detained.",
  ["trwiki"], [("trwiki", "2,745")])

# ---- Singapore, Thailand
e("corporal", "SGP",
  "Singapore's courts sentence men under 50 to caning for a wide range of offences, up to 24 strokes per trial, always on top of a prison term. Caning is mandatory for certain offences, including rape, drug trafficking, illegal moneylending, and for foreigners who overstay by more than 90 days.",
  ["sgwiki"], [("sgwiki", "24 strokes"), ("sgwiki", "overstay by more than 90 days")])
e("death", "SGP",
  "Fifteen of the 17 people Singapore executed in 2025 had been convicted of drug offences, on Amnesty International's count.",
  ["amnff", "amn"], [("amn", "Singapore 17")], via="fetch+search")
e("status_crimes", "THA",
  "Section 112 of Thailand's Criminal Code punishes insulting the monarchy with three to fifteen years in prison for each count. In January 2024 the Chiang Rai Provincial Court sentenced the activist Mongkhon Thirakot to 50 years for online posts, the longest sentence yet imposed under the law.",
  ["thwiki"], [("thwiki", "three to fifteen years"), ("thwiki", "50 years")])

# ---- Iran, Saudi Arabia
e("death", "IRN",
  "Iran carried out at least 2,159 executions in 2025, the most Amnesty International has recorded there since 1981 and about four in five of all executions it recorded worldwide. Amnesty counted 998 of them as being for drug offences. Scores of people remain on death row for crimes committed as children.",
  ["amnff", "amn", "hrwir"], [("amn", "Iran 2,159+"), ("hrwir", "crimes committed as children")], via="fetch+search")
e("death", "SAU",
  "Saudi Arabia carried out at least 356 executions in 2025. Amnesty International counted 240 of them, about two in three, as being for drug offences.",
  ["amnff", "amn"], [("amn", "Saudi Arabia 356+")], via="fetch+search")

# ---- Philippines
e("money_bail", "PHL",
  "The Philippines is the only country other than the United States with a commercial surety bail system, in which a private company posts bail for a fee.",
  ["bailwiki"], [("bailwiki", "Only the Philippines")])
e("pretrial", "PHL",
  "The community journalist Frenchie Mae Cumpio was still in pre-trial detention five years after her arrest on firearms and terrorism-financing charges.",
  ["hrwph"], [("hrwph", "five years after police arrested")])
SRC["hrwph"] = ["Human Rights Watch, World Report 2026: Philippines", "https://www.hrw.org/world-report/2026/country-chapters/philippines"]

# ---- Haiti, Brazil, Egypt, Bangladesh
e("pretrial", "HTI",
  "As of September 2025 Haiti's prisons held 7,274 people, 81 per cent of them awaiting trial. At least 139 died in detention during the year, most from diseases linked to malnutrition.",
  ["hrwht"], [("hrwht", "7,274"), ("hrwht", "At least 139 died")])
e("overcrowd", "BRA",
  "More than 674,500 people were incarcerated in Brazil as of December 2024, 35 per cent more than the facilities were built to hold.",
  ["hrwbr"], [("hrwbr", "674,500"), ("hrwbr", "35 percent")])
e("pretrial", "EGY",
  "Egyptian authorities renew pre-trial detention by video link, without bringing the detainee before a judge, and bring new charges identical to earlier ones in order to keep critics in detention.",
  ["hrweg"], [("hrweg", "video conference"), ("hrweg", "in order to keep critics in detention")])
e("deaths", "EGY",
  "As of September, 44 detainees had died in custody in Egypt in 2025, according to the Committee for Justice.",
  ["hrweg"], [("hrweg", "44 detainees had died in custody")])
e("pretrial", "BGD",
  "Hundreds of Awami League leaders, members and supporters are in custody as murder suspects, held without trial and routinely denied bail. The practice of adding hundreds of unnamed individuals as suspects to a single criminal complaint has continued under the interim government.",
  ["hrwbd"], [("hrwbd", "routinely denied bail"), ("hrwbd", "hundreds of unnamed individuals")])

# ---- military and mass trials
e("special_courts", "PAK",
  "In May 2025 Pakistan's Supreme Court ruled that military courts could try civilians over the protests of 9 May 2023. The hearings were held in secret, and the courts announced verdicts for 85 civilians already in custody.",
  ["hrwpk"], [("hrwpk", "military courts could try civilians"), ("hrwpk", "85 civilians")])
e("special_courts", "UGA",
  "On 31 January 2025 Uganda's Supreme Court ruled military trials of civilians unconstitutional and banned them. The government then reinstated them. Military courts have been used against President Museveni's political opponents, including the former presidential candidate Kizza Besigye, and one sentenced his lawyer, Eron Kiiza, to nine months for contempt.",
  ["hrwug"], [("hrwug", "the Supreme Court banned military trials of civilians"), ("hrwug", "reinstated the trial of civilians before military tribunals")])
e("special_courts", "TUN",
  "In the 'Conspiracy Case' a Tunisian court sentenced opponents of President Kais Saied on state security and terrorism charges in a mass trial that lasted three sessions, without giving the defendants an adequate chance to present a defence.",
  ["hrwtn"], [("hrwtn", "mass trial after just three sessions")])
e("special_courts", "MMR",
  "Myanmar's junta tries politically sensitive cases in special closed courts inside prisons, and uses closed military tribunals in townships under martial law.",
  ["hrwmm"], [("hrwmm", "special closed courts inside prisons")])

# ---- migrants
e("migrants", "MYS",
  "Malaysia was holding about 18,000 migrants, refugees and asylum seekers in immigration detention centres as of July 2025, without judicial oversight and with no limit on how long. The government has denied the UN refugee agency access to the centres since 2019.",
  ["hrwmy"], [("hrwmy", "18,000"), ("hrwmy", "indefinite detention")])
e("migrants", "CAN",
  "Canada sets no time limit on immigration detention; people can be held for months or years, including in solitary confinement. In September 2025 Ontario became the last province to stop the border agency from holding migrants in provincial jails. In July the agency began holding them at a federal prison in Sainte-Anne-des-Plaines, Quebec.",
  ["hrwca"], [("hrwca", "no time limits on immigration detention"), ("hrwca", "Sainte-Anne-des-Plaines")])

# ---- other
e("children", "ECU",
  "In 2025 Ecuador's National Assembly amended the Child and Adolescent Code to raise the maximum sentence for children convicted of crimes tied to the declared 'internal armed conflict' from 8 to 15 years, and to bar any measure other than incarceration for children sentenced to five years or more.",
  ["hrwec"], [("hrwec", "from 8 to 15 years")])
e("deaths", "NIC",
  "At least six political prisoners have died in custody in Nicaragua since 2019. In August 2025 the lawyer Carlos Cardenas and the opposition figure Mauricio Alonso died in custody after weeks in which the authorities would not say where they were.",
  ["hrwni"], [("hrwni", "At least six political prisoners have died in custody since 2019")])
e("deaths", "TJK",
  "Five ethnic Pamiri activists died in custody in Tajikistan in the first half of 2025.",
  ["hrwtj"], [("hrwtj", "five ethnic Pamiri activists died")])
e("jud_capture", "GTM",
  "Human Rights Watch reports that opaque selection of justice officials, political pressure and corruption continue to undermine the independence of Guatemala's judges.",
  ["hrwgt"], [("hrwgt", "Opaque selection processes for justice officials")])
e("admin_det", "IND",
  "Activists, students among them, are held in Indian jails without charge under the country's counterterrorism law.",
  ["hrwin"], [("hrwin", "without charge under India")])

# hand overview paragraphs (shown after the data paragraph)
OVER = {
 "USA": dict(t="Mass incarceration in the United States costs governments and the families of the people caught up in it at least 182 billion dollars a year, the Prison Policy Initiative calculates. The country has thousands of separate federal, state, local and tribal systems, which together hold nearly 2 million people. The entries below follow a case in order: what the statute fixes in advance, how release before trial is priced, how nine in ten convictions are obtained without a trial, how judges are chosen, and who earns money once the cell door closes.",
            src=["money", "pie"], chk=[("money", "$182 billion"), ("pie", "nearly 2 million people")]),
}

# ------------------------------------------------------------------ culprits researched by hand
# prison administrations for every country come from the World Prison Brief in build.py
CULP_HAND = [
 dict(id="us_geo", n="The GEO Group", k="corp", iso="USA", ad="4955 Technology Way, Boca Raton, FL 33431", pl="Boca Raton, Florida, United States",
      q="4955 Technology Way, Boca Raton, FL", role="benefits", up=["Private prisons", "Private immigration detention"], m=["GEO Group"],
      txt="One of the companies that 27 US states and the federal government pay to run prisons. Outside the United States the private prison market is dominated by GEO and two British firms, G4S and Serco; 14 per cent of GEO's revenue came from international services in fiscal year 2012.",
      src=["sppriv", "igt", "sec_geo"], chk=[("sppriv", "GEO Group"), ("igt", "14 percent of the revenue")]),
 dict(id="us_cxw", n="CoreCivic", k="corp", iso="USA", ad="5501 Virginia Way, Brentwood, TN 37027", pl="Brentwood, Tennessee, United States",
      q="5501 Virginia Way, Brentwood, TN", role="benefits", up=["Private prisons", "Occupancy guarantees"], m=["CoreCivic", "Core Civic"],
      txt="Formerly Corrections Corporation of America. One of the companies that 27 US states and the federal government pay to run prisons.",
      src=["sppriv", "sec_cxw"], chk=[("sppriv", "Core Civic")]),
 dict(id="gb_serco", n="Serco", k="corp", iso="GBR", ad="city-level: head office in Hook, Hampshire", pl="Hook, Hampshire, United Kingdom",
      q="Hook, Hampshire, United Kingdom", role="benefits", up=["Private prisons", "Private immigration detention"], m=["Serco"],
      txt="Managed five of the 14 private prisons in England and Wales by 2012 and operates HMP Kilmarnock in Scotland. With G4S and The GEO Group it dominates the private prison market outside the United States.",
      src=["igt"], chk=[("igt", "Serco manages five"), ("igt", "operated by Serco")]),
 dict(id="fr_sodexo", n="Sodexo", k="corp", iso="FRA", ad="city-level: head office in Issy-les-Moulineaux", pl="Issy-les-Moulineaux, France",
      q="Issy-les-Moulineaux, France", role="benefits", up=["Private prisons"], m=["Sodexo"],
      txt="Operated four of the 14 private prisons in England and Wales by 2012, and Addiewell Prison in Scotland.",
      src=["igt"], chk=[("igt", "Sodexo operates four"), ("igt", "Addiewell")]),
]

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
 "bail": "Release from jail while you wait for trial, often on condition of handing over money that is returned only if you come back to court.",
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
