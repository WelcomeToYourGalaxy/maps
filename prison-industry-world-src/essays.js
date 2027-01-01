/* Reference library: each essay takes one charge made against the companies on this map and gathers the case in one place.
   {n:key} is replaced at render time with a live count from the map. */
var ESSAYS = [
{ id: "calls", title: "Paying to Say Goodnight", f: "calls",
  kick: "The charge that families are billed for keeping in touch, and that the prisons take a cut.",
  html: "<p>Most people in prison or jail cannot use an ordinary phone. Each prison or jail signs one company to run every call, video visit and message, so a family that wants to talk has to use that company at that company's price.</p>" +
  "<p><b>What it cost.</b> Securus was criticised for charging as much as 25 dollars for a 15-minute call from a local jail. When the Federal Communications Commission set new limits in July 2024, it said a 15-minute call from a large jail would fall from as much as 11.35 dollars to 90 cents. The 2024 rules also stopped phone companies paying commissions to the jails and prisons that hand them the contract, and stopped companies building the cost of the jail's call monitoring into the price families pay.</p>" +
  "<p><b>What happened next.</b> At the end of June 2025 the Commission put the rules on hold until 2027, after phone companies and sheriffs said small jails had become unprofitable to serve. In October 2025 it voted 2 to 1 for new limits up to 83 per cent higher than the 2024 ones: 11 cents a minute from a prison instead of 6. Petitions against those limits are before the federal appeals court in Boston. In October 2026 the same court upheld most of the 2024 rules.</p>" +
  "<p><b>The twist.</b> Securus's owner, Aventiv, which also owns the money-transfer firm JPay, defaulted on its debts in April 2024. Its private-equity owner, Platinum Equity, handed the company to its lenders in 2025.</p>" +
  "<p><b>On this map.</b> {n:f} companies sell phone, video, tablet or messaging services to prisons, jails or detention.</p>",
  names: [/^Securus Technologies$/, /^ViaPath/, /^Aventiv/, /^JPay$/, /^Platinum Equity$/],
  src: [{ t: "In re MCP 191, U.S. Court of Appeals for the First Circuit (6 October 2026)", u: "https://www.leagle.com/decision/infco20261006081" },
    { t: "FCC, Report and Order FCC 25-75 (Federal Register, 5 December 2025)", u: "https://www.govinfo.gov/content/pkg/FR-2025-12-05/html/2025-22125.htm" },
    { t: "Prison Policy Initiative, Bowing to pressure from jails and companies, FCC raises phone rate caps (30 October 2025)", u: "https://www.prisonpolicy.org/blog/2025/10/30/fcc-new-caps/" },
    { t: "Prison Policy Initiative, FCC postpones its 2024 rules (2 July 2025)", u: "https://static.prisonpolicy.org/blog/2025/07/02/fcc-reversal/" },
    { t: "Equal Justice Initiative, FCC raises phone rate caps (31 October 2025)", u: "https://eji.org/?p=31144" },
    { t: "Private Equity Stakeholder Project, Aventiv distressed debt exchange (11 June 2025)", u: "https://pestakeholder.org/news/platinum-equitys-aventiv-announces-distressed-debt-exchange-months-after-fcc-regulations-take-effect/" },
    { t: "The Middle Market, Platinum-backed prison phone company debt deal", u: "https://www.themiddlemarket.com/news-analysis/platinum-backed-prison-phone-company-reportedly-sweetens-debt-deal-for-refinancing" },
    { t: "Bloomberg Law, Platinum-backed Aventiv agrees to hand control to creditors (15 April 2025)", u: "https://news.bloomberglaw.com/bankruptcy-law/platinum-backed-aventiv-agrees-to-hand-control-to-creditors" },
    { t: "FCC, Notice of multicircuit petitions for review", u: "https://docs.fcc.gov/public/attachments/DOC-416912A1.pdf" }] },

{ id: "quotas", title: "Beds That Must Be Filled", f: "ops",
  kick: "The charge that private prison contracts make governments pay for empty cells, so fewer prisoners costs the public money.",
  html: "<p>A company that builds or runs a prison is paid per person held. If the number held falls, so does the income. Some companies solved this in the contract.</p>" +
  "<p><b>What the contracts say.</b> In 2013 the research group In the Public Interest obtained private prison contracts from state and local governments through open-records requests. 65 per cent of them guaranteed the company a minimum occupancy or required payment for empty beds. The guarantees ran from 80 to 100 per cent, and 90 per cent was the most common. Contracts in Arizona, Louisiana, Oklahoma and Virginia required 95 to 100 per cent, and three Arizona prisons were guaranteed full: if the state sent fewer people, it paid for the empty beds.</p>" +
  "<p><b>Why it matters.</b> A state that cuts crime or shortens sentences under such a contract either keeps sending people to the private prison or pays for beds nobody sleeps in. The report called the second case a low-crime tax.</p>" +
  "<p><b>The reply.</b> The companies say a guarantee is the price of building a prison quickly with private money, the same as any long lease. Governments can refuse it, and the same report found that 35 per cent of the contracts had no such clause.</p>" +
  "<p><b>On this map.</b> {n:f} companies run, build or finance prisons or immigration detention, in the United States and elsewhere.</p>",
  names: [/^CoreCivic/, /^GEO Group, The/, /^MANAGEMENT & TRAINING CORPORATION$/],
  src: [{ t: "In the Public Interest, Criminal: How Lockup Quotas and \u201cLow-Crime Taxes\u201d Guarantee Profits for Private Prison Corporations (September 2013)", u: "https://static.prisonpolicy.org/scans/in_the_public_interest/Criminal-Lockup-Quota-Report-1.pdf" },
    { t: "NCJRS abstract of the report", u: "https://ojp.gov/ncjrs/virtual-library/abstracts/criminal-how-lockup-quotas-and-low-crime-taxes-guarantee-profits" }] },

{ id: "ice", title: "Record Quarters, Record Deaths", f: "det",
  kick: "The charge that the companies holding immigrants are having their best years while people die in their care.",
  html: "<p>Immigration detention is not punishment for a crime. People are held while the government decides whether to deport them, and most of the places that hold them are run by companies.</p>" +
  "<p><b>The money.</b> In July 2025 Congress gave Immigration and Customs Enforcement (ICE) 45 billion dollars for detention. By August 2026 the agency was holding almost 66,000 people, close to its all-time high. GEO Group and CoreCivic, the two largest operators, reported 1.4 billion dollars of revenue between them for April to June 2026. CoreCivic also took 1.6 billion dollars from selling four of its centres to the Department of Homeland Security. In the autumn GEO's chief executive told investors he expected the last quarter of 2026 to set another record.</p>" +
  "<p><b>The deaths.</b> 37 people died in ICE custody in the year to September 2026, the most since the agency began in 2003. By April, two centres had reported three deaths each, more than any other: Adelanto in California, which GEO runs and which ICE agreed to buy from it for close to a billion dollars, and Camp East Montana in Texas. In 2025 the government cut the Department of Homeland Security's civil rights office and closed its detention ombudsman, leaving the Inspector General as the one outside office checking conditions.</p>" +
  "<p><b>The reply.</b> The department says the death rate is low given the number held, and the companies say they do not decide who is detained or for how long.</p>" +
  "<p><b>On this map.</b> {n:f} companies run detention centres or are flagged by Worth Rises for U.S. immigration-detention business.</p>",
  names: [/^GEO Group, The/, /^CoreCivic/],
  src: [{ t: "NPR, Private prisons announce $1.4 billion in revenue as immigration detentions climb (8 August 2026)", u: "https://www.npr.org/2026/08/08/nx-s1-5923881/geo-group-corecivic-immigration-detention" },
    { t: "Scripps News, ICE contractors see green even as blue wave hits Washington", u: "https://www.scrippsnews.com/investigations/ice-inc/ice-contractors-see-green-even-as-blue-wave-hits-washington" },
    { t: "Bloomberg Government, Immigrant deaths in ICE custody nearly double as oversight wanes (30 September 2026)", u: "https://news.bgov.com/daily-labor-report/immigrant-deaths-in-ice-custody-nearly-double-as-oversight-wanes" },
    { t: "NPR, Deaths of migrants in ICE custody hit record high (17 April 2026)", u: "https://www.npr.org/2026/04/17/nx-s1-5789092/deaths-of-migrants-in-ice-custody-hit-record-high-under-trump" },
    { t: "CREW, Trump's budget bill benefits private immigration detention companies", u: "https://www.citizensforethics.org/reports-investigations/crew-investigations/trumps-budget-bill-benefits-private-immigration-detention-companies-that-donated-to-trump/" }] },

{ id: "labour", title: "Thirteen Cents an Hour", f: "lb",
  kick: "The charge that prisons run on forced, nearly unpaid work, and that companies sell what it makes.",
  html: "<p>The Thirteenth Amendment to the U.S. Constitution ended slavery and involuntary servitude \u201cexcept as a punishment for crime.\u201d People in prison can therefore be required to work, and minimum-wage and overtime laws do not cover them.</p>" +
  "<p><b>The figures.</b> A 2022 study by the American Civil Liberties Union and the University of Chicago found that most prison jobs pay on average between 13 and 52 cents an hour. Incarcerated workers produce more than 2 billion dollars of goods a year and more than 9 billion dollars of services keeping the prisons themselves running: cooking, cleaning, laundry, repairs. Fewer than 1 per cent work for private companies, which pay more, though deductions for taxes, court costs and fees can leave workers with less than half.</p>" +
  "<p><b>Where the companies come in.</b> Most of the money is saved by the prisons, not earned by business. Companies profit at the edges: buying goods made in prison or the work itself, and selling the food, soap and phone calls that workers pay for out of those wages.</p>" +
  "<p><b>The reply.</b> Supporters say prison work gives structure and skills and keeps prisons cheaper for the public. The study found most jobs are maintenance work that teaches little that leads to a job after release.</p>" +
  "<p><b>On this map.</b> Worth Rises flags {n:f} companies as using or selling prison labour.</p>",
  names: [],
  src: [{ t: "ACLU and University of Chicago Global Human Rights Clinic, Captive Labor: Exploitation of Incarcerated Workers (June 2022)", u: "https://www.aclu.org/report/captive-labor-exploitation-incarcerated-workers" },
    { t: "ACLU, Captive Labor: Stories of Involuntary Servitude", u: "https://www.aclu.org/news/prisoners-rights/captive-labor-stories-of-involuntary-servitude" },
    { t: "Testimony of Jennifer Turner to the U.S. Senate Judiciary Committee (21 May 2024)", u: "https://www.judiciary.senate.gov/download/2024-05-21-pm-testimony-turner?download=1" }] },

{ id: "twostep", title: "The Texas Two-Step", f: "health",
  kick: "The charge that prison health companies escape the people they harmed by splitting themselves in two.",
  html: "<p>Many prisons and jails hire a company to provide all medical care for a fixed price. The company keeps what it does not spend. When care fails, the people who suffer sue the company.</p>" +
  "<p><b>The manoeuvre.</b> Corizon Health, one of the largest prison medical companies, faced hundreds of malpractice and wrongful-death claims. In 2022 it moved its incorporation from Delaware to Texas, where the law allows a company to divide itself. The contracts and the income went to a new company, YesCare. The lawsuits went to another, Tehum Care Services, which filed for bankruptcy in March 2023. Every lawsuit against it was frozen.</p>" +
  "<p><b>What the claimants got.</b> In April 2024 the judge rejected a 54 million dollar settlement, saying the lawyers could not tell him whether the people affected even knew about it. A 75 million dollar deal was approved in March 2025, with an option to keep suing YesCare instead. Most of the claimants were in prison during the case.</p>" +
  "<p><b>The next one.</b> In November 2024 Wellpath, owned by the private-equity firm H.I.G. Capital and earning more than 2 billion dollars a year from jail and prison contracts, filed for bankruptcy in the same Texas court. More than 1,500 lawsuits were paused, among them wrongful-death claims by families of people who died in custody.</p>" +
  "<p><b>On this map.</b> {n:f} companies sell medical care, medicines or medical equipment to prisons, jails or detention.</p>",
  names: [/^YesCare/, /^Wellpath/, /^HIG Capital$/],
  src: [{ t: "Senators Durbin, Warren and others, letter on Corizon's Texas Two-Step (25 October 2023)", u: "https://www.durbin.senate.gov/newsroom/press-releases/durbin-warren-lawmakeers-call-on-corizon-health-inc-to-answer-for-use-of-texas-two-step-evasion-of-liability-by-abusing-bankruptcy-system" },
    { t: "Prison Legal News, Texas bankruptcy court rejects proposed settlement (1 June 2024)", u: "https://prisonlegalnews.org/news/2024/jun/1/texas-bankruptcy-court-rejects-proposed-settlement-prisoner-claims-against-corizon-health" },
    { t: "Bloomberg Law, Corizon unit's bankruptcy alters a key element of Texas Two-Step (7 March 2025)", u: "https://news.bloomberglaw.com/bankruptcy-law/corizon-units-bankruptcy-alters-a-key-element-of-texas-two-step" },
    { t: "Senator Warren, letter to Wellpath and H.I.G. Capital (19 December 2024)", u: "https://www.warren.senate.gov/imo/media/doc/wellpath_bankruptcy_letter.pdf" },
    { t: "Bloomberg Law, Warren urges fair Wellpath bankruptcy (via warren.senate.gov)", u: "https://www.warren.senate.gov/newsroom/news-coverage/bloomberg-law-warren-urges-fair-wellpath-bankruptcy-for-harmed-inmates" }] },

{ id: "cards", title: "Your Own Money, Minus Fees", f: "money",
  kick: "The charge that people leaving prison are charged to touch their own cash.",
  html: "<p>When people leave prison they are owed the money in their prison account: wages, gifts from family, sometimes the small sum states give for the first days outside. Many prisons pay it out on a prepaid card from a company that holds the contract.</p>" +
  "<p><b>What the regulator found.</b> In October 2021 the U.S. Consumer Financial Protection Bureau found that JPay had issued about 1.2 million of these cards since 2011 and that more than 500,000 people had paid fees to reach their own money: for checking a balance, for using a cash machine, for having the account at all. People could not choose another card or easily cash it out. JPay paid 4 million dollars to those charged and a 2 million dollar penalty, and was barred from charging any fee except one after 90 days without use.</p>" +
  "<p><b>The twist.</b> The order was written to last five years, which ran out in October 2026. JPay belongs to Aventiv, the owner of the phone company Securus, so the same group can charge a family for the call, for the money sent in, and for the money taken out.</p>" +
  "<p><b>On this map.</b> {n:f} companies handle money transfers, release cards, commissary accounts or payment processing for prisons and jails.</p>",
  names: [/^JPay$/, /^Aventiv/, /^Numi Financial$/, /^Access Corrections$/, /^Keefe Group$/],
  src: [{ t: "Consumer Financial Protection Bureau, CFPB penalizes JPay (19 October 2021)", u: "https://consumerfinance.gov/about-us/newsroom/cfpb-penalizes-jpay-for-siphoning-taxpayer-funded-benefits-intended-to-help-people-re-enter-society-after-incarceration" },
    { t: "CFPB, JPay LLC enforcement action", u: "https://consumerfinance.gov/enforcement/actions/jpay-llc" },
    { t: "Prison Policy Initiative, The CFPB's enforcement order against JPay, explained (28 October 2021)", u: "https://www.prisonpolicy.org/blog/2021/10/28/cfpb-jpay/" },
    { t: "Federal Defenders, JPay to pay $6 million", u: "https://fd.org/node/4441" }] },

{ id: "ankle", title: "Every Ankle Pays Rent", f: "em",
  kick: "The charge that the alternative to jail is a daily bill, and missing it can lead back to jail.",
  html: "<p>An electronic monitor on the ankle is offered as the humane alternative to a cell. Before the pandemic about 125,000 people in the U.S. criminal system wore one on any given day, plus more than 38,000 fitted by ICE.</p>" +
  "<p><b>Who pays.</b> In most places it is the person wearing it. The Electronic Frontier Foundation found user fees of 3 to 35 dollars a day plus 100 to 200 dollars to fit the device. Reporters found that cities often pay contractors 2 to 3 dollars a day for monitoring, while a St. Louis-area company, Eastern Missouri Alternative Sentencing Services, charged defendants up to 10 dollars a day and 300 dollars up front. When the defendant pays, it costs the city nothing. Many of those people had not been convicted of anything. A person on a monitor can owe more than 3,000 dollars a year.</p>" +
  "<p><b>The twist.</b> Falling behind can count as breaking the conditions of release. One man told reporters the fee came before his rent, because if he did not pay he would go to jail.</p>" +
  "<p><b>The reply.</b> A monitor costs far less than a jail cell, and some courts waive fees for those who cannot pay. Critics answer that the saving goes to the government while the bill goes to the person.</p>" +
  "<p><b>On this map.</b> {n:f} companies sell electronic monitoring, probation or other supervision outside prison walls.</p>",
  names: [/^Eastern Missouri Alternative/, /^EMASS$/, /^Securus Monitoring/, /^Attenti \(formerly/, /^SuperCom$/],
  src: [{ t: "Brennan Center, How electronic monitoring incentivizes prolonged punishment", u: "https://www.brennancenter.org/our-work/analysis-opinion/how-electronic-monitoring-incentivizes-prolonged-punishment" },
    { t: "Electronic Frontier Foundation, Electronic monitoring", u: "https://www.eff.org/pt-br/pages/electronic-monitoring" },
    { t: "Equal Justice Initiative, Defendants driven into debt by fees for ankle monitors (23 July 2019)", u: "https://eji.org/news/defendants-driven-into-debt-by-fees-for-ankle-monitors/" },
    { t: "ProPublica, Digital jail: how electronic monitoring drives defendants into debt", u: "https://www.propublica.org/article/digital-jail-how-electronic-monitoring-drives-defendants-into-debt" },
    { t: "Senators Warren and C\u00e1rdenas, letter to Securus on electronic monitoring (26 July 2024)", u: "https://warren.senate.gov/imo/media/doc/warren_cardenas_letter_to_securus_072624.pdf" },
    { t: "Law360, Ankle monitors are replacing cash bail, but at a cost", u: "https://www.law360.com/access-to-justice/articles/1271391/ankle-monitors-are-replacing-cash-bail-but-at-a-cost" }] },

{ id: "tagging", title: "Billing for the Dead", f: "tag",
  kick: "The charge that Britain's tagging contractors charged the government to watch people who were already dead.",
  html: "<p>In England and Wales, G4S and Serco held the government contracts to fit and monitor electronic tags on offenders.</p>" +
  "<p><b>What the audit found.</b> In 2013 a review by the Ministry of Justice found both companies had charged for monitoring people who had moved abroad, gone back to prison, had their tags removed, never been tagged at all, or died.</p>" +
  "<p><b>What they paid.</b> Serco repaid 68.5 million pounds in 2013 and lost the work. In 2019 its subsidiary admitted three offences of fraud and two of false accounting for hiding how much profit the contract made, and paid 22.9 million pounds under an agreement that avoided prosecution. G4S repaid 108.9 million pounds plus tax in 2014 and in 2020 paid 44.4 million pounds under a similar agreement with the Serious Fraud Office, after a judge described the fraud as a serious abuse of trust by a contractor paid with public money.</p>" +
  "<p><b>The twist.</b> No one was convicted, and both companies went on to run British prisons and immigration removal centres, which appear on this map as facilities.</p>" +
  "<p><b>On this map.</b> {n:f} G4S and Serco companies, in every country where the records name them.</p>",
  names: [/^G4S Monitoring/, /^G4S Care and Justice/, /^Serco Group$/, /^Serco Limited$/],
  src: [{ t: "ITV News, Serco to repay \u00a368.5m for tagging contracts overcharging (19 December 2013)", u: "https://itv.com/news/story/2013-12-19/serco-repayment-for-overcharging-criminal-tagging-contracts" },
    { t: "Channel 4 News, G4S to pay back \u00a3108.9m (12 March 2014)", u: "https://channel4.com/news/g4s-to-pay-back-108-9m-for-overcharging-on-tagging-contract" },
    { t: "Civil Service World, Serco to pay \u00a323m after Serious Fraud Office probe (5 July 2019)", u: "https://www.civilserviceworld.com/articles/news/serco-pay-\u00a323m-after-serious-fraud-office-probe-moj-electronic-tagging-scandal" },
    { t: "CMS, The SFO secures approval of its eighth DPA with G4S (July 2020)", u: "https://cms.law/en/gbr/legal-updates/the-sfo-secures-approval-of-its-eighth-dpa-with-g4s-care-and-justice-services-uk-ltd" },
    { t: "Reuters via Yahoo, G4S ends tagging inquiry with $56 million UK fraud office deal", u: "https://de.finance.yahoo.com/news/g4s-ends-tagging-inquiry-56-050108323.html" }] },

{ id: "nauru", title: "Millions a Head on Nauru", f: "nauru",
  kick: "The charge that Australia pays a U.S. prison company more per person on a Pacific island than almost any prison on earth costs.",
  html: "<p>Since 2012 Australia has sent people who arrive by boat seeking asylum to be held on Nauru, a Pacific island nation, instead of on Australian soil. Companies run the centre for the government.</p>" +
  "<p><b>The contract.</b> The current operator is Management and Training Corporation (MTC), a U.S. prison company, through its Australian arm. Its contract was signed in 2022 at 47 million Australian dollars. By October 2025 it had been raised to about 790 million, for about 105 people held, according to the Asylum Seeker Resource Centre.</p>" +
  "<p><b>Per person.</b> Human Rights Watch put the 2024\u201325 cost at about 5.6 million Australian dollars for each person on Nauru. Letting someone live in the Australian community while their claim is decided costs about 3,962 dollars a year. The government's offshore budget for 2025\u201326 was 971.6 million dollars, and the total since 2012 more than 14 billion.</p>" +
  "<p><b>The twist.</b> At an earlier Senate hearing, officials projected that the centre would cost at least 350 million dollars a year to keep ready even once no one was held there.</p>" +
  "<p><b>On this map.</b> {n:f} companies based in Australia or Nauru that sell to immigration detention or prisons there.</p>",
  names: [/^MTC Australia$/, /^MANAGEMENT & TRAINING CORPORATION$/, /^CANSTRUCT INTERNATIONAL/, /^Serco Australia/],
  src: [{ t: "Human Rights Watch, Australia: offshore detention cruel, costly (2 March 2026)", u: "https://www.hrw.org/news/2026/03/02/australia-offshore-detention-cruel-costly" },
    { t: "Asylum Seeker Resource Centre, Hundreds of millions of taxpayer dollars wasted (1 October 2025)", u: "https://asrc.org.au/2025/10/01/hundreds-of-millions-of-taxpayer-dollars-wasted/" },
    { t: "Canberra Times, Offshore immigration detention costs continue to climb", u: "https://www.canberratimes.com.au/story/9246113/offshore-immigration-detention-costs-continue-to-climb/" },
    { t: "Islands Business, Nauru offshore processing to cost Australian taxpayers $485m", u: "https://islandsbusiness.com/?p=26098" }] },

{ id: "worse", title: "Worse Than the State?", f: "ops",
  kick: "The charge that privately run prisons are more violent and less safe, and that governments end up taking them back.",
  html: "<p>The promise of a private prison is that a company will run it as well as the government, for less. Two official reviews tested that.</p>" +
  "<p><b>United States.</b> In 2016 the Justice Department's Inspector General compared the 14 private prisons holding about 22,000 federal prisoners with similar government ones. The private prisons had more assaults, uses of force, lockdowns and contraband per prisoner, and found eight times as many smuggled phones a year. They had fewer positive drug tests and fewer reports of sexual misconduct. They cost a little less: 22,159 dollars per prisoner in 2014 against 25,251. After several reversals, the federal prison system stopped using private prisons in November 2022. On his first day back in office in January 2025, the President revoked the order that had ended the Justice Department's private prison contracts.</p>" +
  "<p><b>England.</b> In August 2018 the government took HMP Birmingham back from G4S after the chief inspector of prisons reported staff locking themselves in offices and prisoners openly using drugs. It had recorded 1,434 assaults in a year, more than any other prison. The inspector also blamed the Ministry of Justice for an abject failure to manage the contract, and the prison's troubles were older than its privatisation. The contract was ended in 2019.</p>" +
  "<p><b>On this map.</b> {n:f} companies run, build or finance prisons or detention.</p>",
  names: [/^G4S Care and Justice/, /^CoreCivic/, /^GEO Group, The/],
  src: [{ t: "U.S. Department of Justice, Office of the Inspector General, Review of the BOP's Monitoring of Contract Prisons (August 2016)", u: "https://www.oversight.gov/sites/default/files/oig-reports/e1606.pdf" },
    { t: "HuffPost, report on the 2016 Inspector General findings and costs", u: "https://www.huffpost.com/entry/for-profit-prisons_n_11461178" },
    { t: "USAFacts, How many states use private prisons?", u: "https://usafacts.org/articles/how-many-states-use-private-prisons/" },
    { t: "ABC News via Yahoo, CoreCivic gave $500K to Trump's inauguration", u: "https://www.yahoo.com/news/private-prison-firm-corecivic-gave-154327689.html" },
    { t: "UK Ministry of Justice, Ministry of Justice takes over running of HMP Birmingham (20 August 2018)", u: "https://www.gov.uk/government/news/ministry-of-justice-takes-over-running-of-hmp-birmingham" },
    { t: "UK Ministry of Justice, Birmingham prison contract ended", u: "https://www.gov.uk/government/news/birmingham-prison-contract-ended" },
    { t: "Reuters via Yahoo, UK government takes control of crisis-hit prison run by G4S", u: "https://sg.news.yahoo.com/uk-government-takes-control-crisis-hit-prison-run-104136333--sector.html" },
    { t: "Guardian via Yahoo, Government admits role in Birmingham prison failure", u: "https://uk.news.yahoo.com/government-admits-role-birmingham-prison-090754040.html" }] },

{ id: "money", title: "Donations In, Contracts Out", f: "ps",
  kick: "The charge that the companies pay the politicians who decide how many people are locked up.",
  html: "<p>The size of the prison and detention business is set by laws and policies: who is arrested, who is detained, for how long. The companies that profit give money to the people who make them.</p>" +
  "<p><b>The latest round.</b> GEO Group and CoreCivic each gave 500,000 dollars to the 2025 presidential inauguration. GEO's political committee was the first company committee to give the maximum to the 2024 Trump campaign, and a GEO subsidiary had given 5.4 million dollars to the super PAC MAGA Inc. by October 2026. In May 2026 a former GEO executive was named acting head of ICE, the agency that is GEO's largest customer. The President's brokers made 29 trades in the two companies' shares after he returned to office, according to the ethics group CREW.</p>" +
  "<p><b>Over the years.</b> Worth Rises records political spending since 2010 for {n:f} companies on this map, {n:psum} in all.</p>" +
  "<p><b>The other side of the ledger.</b> In 2019, after protests, six banks that together provided 1.93 billion dollars, or 72 per cent, of the two companies' available credit said they would stop lending to the industry. Behind many smaller suppliers stand private-equity owners such as Platinum Equity and H.I.G. Capital.</p>" +
  "<p><b>The reply.</b> CoreCivic says it has a long-standing policy not to lobby for or against laws that decide who is locked up or for how long.</p>",
  names: [/^GEO Group, The/, /^CoreCivic/, /^Platinum Equity$/, /^HIG Capital$/],
  src: [{ t: "ABC News via Yahoo, CoreCivic gave $500K to Trump's inauguration", u: "https://www.yahoo.com/news/private-prison-firm-corecivic-gave-154327689.html" },
    { t: "The Intercept, CoreCivic and the Big Beautiful Bill (10 July 2025)", u: "https://theintercept.com/2025/07/10/corecivic-trump-big-beautiful-bill/" },
    { t: "Scripps News, ICE detention center owner gives another $1 million to MAGA Inc.", u: "https://www.scrippsnews.com/investigations/ice-inc/ice-detention-center-owner-gives-another-1-million-to-pro-trump-maga-inc" },
    { t: "CREW, Trump has made 29 private prison stock trades since taking office", u: "https://www.citizensforethics.org/reports-investigations/crew-investigations/trump-has-made-29-private-prison-stock-trades-since-taking-office/" },
    { t: "CBS News, Private prison companies under fire as banks withdraw (2019)", u: "https://www.cbsnews.com/news/private-prison-companies-were-supposed-to-thrive-under-trump-instead-theyre-under-fire/" },
    { t: "CoreCivic, 2024 Political Activity and Lobbying Report", u: "https://corecivic.gcs-web.com/static-files/4197dcf7-2854-49f9-a5ca-686a74af656d" }] },

{ id: "defence", title: "The Case for the Contractors", f: "",
  kick: "The defence: the companies say they serve decisions made by governments, at a small share of the system, and often more cheaply.",
  html: "<p>The companies and their supporters make four main arguments.</p>" +
  "<p><b>They are a small part.</b> Privately run prisons held 90,873 people in 2022, 8 per cent of the U.S. state and federal prison population, the same share as in 2000. Governments, not companies, decide who goes to prison and for how long, and CoreCivic says it does not lobby on those questions.</p>" +
  "<p><b>They can be cheaper and faster.</b> In 2014 the federal prison system paid 22,159 dollars a year per prisoner in private prisons against 25,251 in its own. A company can open beds in months when a government would need years.</p>" +
  "<p><b>Most of them sell ordinary things.</b> On this map {n:ordinary} companies sell food, equipment, supplies, buildings and repairs, the same goods any hospital or school buys.</p>" +
  "<p><b>A paid service beats none.</b> Phone and video companies say the rates pay for security monitoring that prisons require, and that capping them too low would end service at small jails. Only five U.S. states had made prison calls free when Filter magazine counted.</p>" +
  "<p><b>The reply.</b> The 8 per cent figure leaves out immigration detention, where private companies held more than 70 per cent of the 53,000 people in ICE custody in 2019. Occupancy guarantees put the companies' interest in full prisons into the contracts. And the Inspector General found the federal savings came with more violence. Ordinary sales do not explain why a family pays more for a phone call from a cell than from anywhere else.</p>",
  names: [/^CoreCivic/, /^GEO Group, The/],
  src: [{ t: "The Sentencing Project, Private Prisons in the United States", u: "https://www.sentencingproject.org/publications/private-prisons-united-states/" },
    { t: "CoreCivic, What we do", u: "https://www.corecivic.com/hubfs/_files/What%20We%20Do%20Card.pdf" },
    { t: "HuffPost, report on the 2016 Inspector General findings and costs", u: "https://www.huffpost.com/entry/for-profit-prisons_n_11461178" },
    { t: "Filter, FCC begins quietly backing off from phone call price caps", u: "https://filtermag.org/fcc-price-caps-incarcerated-peoples-communication-services/" },
    { t: "Brennan Center, Resistance to the private prison industry mounts (2019)", u: "https://www.brennancenter.org/our-work/analysis-opinion/resistance-private-prison-industry-mounts-amid-debate-over-trumps" }] },
];
