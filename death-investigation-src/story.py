# -*- coding: utf-8 -*-
# Natural Causes: parts, chapters and slides. Every figure is tied to the link in "src". %(...)s values are counted from the data by build.py.
WORLD = [15, 18]; USA = [-97, 39]; GENEVA = [6.14, 46.22]; VIENNA = [16.4163, 48.2349]; MANILA = [120.985, 14.578]; TOKYO = [139.752, 35.676]
BALTIMORE = [-76.629, 39.2866]; STOCKTON = [-121.271, 37.884]; BOSTON = [-71.103, 42.300]; HYDE = [-2.08, 53.45]; QUANTICO = [-77.318, 38.522]
BRISBANE = [153.045, -27.553]; MANCHESTER = [-2.24, 53.48]; TORONTO = [-79.387, 43.657]; PRETORIA = [28.2293, -25.7479]; LUSAKA = [28.2833, -15.4167]
MEXICO = [-99.14, 19.43]; MED = [14.5, 35.5]; NYC = [-74.0, 40.71]; WASH = [-77.0365, 38.8977]; AFRICA = [20, 2]

PARTS = [
 {"t": "The Dead Nobody Counted", "d": "How many births and deaths are written down, how many bodies are never named, and how few recorded killings end in a conviction."},
 {"t": "Nobody to Look", "d": "How few doctors examine the dead, how rarely a body is opened, and whom the examiner answers to."},
 {"t": "The Signature", "d": "Who rules on how a person died, and what else that person stands to gain."},
 {"t": "The Laboratory", "d": "Methods that were never tested, and analysts whose results convicted people by the thousand."},
 {"t": "The Whole Chain", "d": "Every link between a death and a conviction, in one view."},
]
FLOWS = []
def flow(**k): FLOWS.append(k)
def st(y, p, ll, z, cap, t, src, add=None, arcs=None, an=None, pins=None, pl=None, ex=None, reg=False, w=0, data=None, note=None, pts=0):
    return dict(pts=pts, y=y, p=p, ll=ll, z=z, cap=cap, t=t, src=src, add=add or {}, arcs=arcs or [], an=an or [], pins=pins or [], pl=pl or [], ex=ex or [], reg=reg, w=w, data=data, note=note)
D = lambda k: {"k": k, "only": None}

# ---------------------------------------------------------------- sources
ARXIV = "https://arxiv.org/pdf/1411.3042"; CBS_ED = "https://cbsnews.com/news/excited-delirium-doctors-abandon-diagnosis-police-custody-deaths"; IDAHO = "https://www.newsbreak.com/propublica-513242/3698051838773-for-decades-calls-for-reform-to-idaho-s-troubled-coroner-system-have-gone-unanswered"
WHO_CRVS = "https://www.who.int/data/data-collection-tools/civil-registration-and-vital-statistics-(crvs)"
WB_COD = "https://data.worldbank.org/indicator/SP.REG.DTHS.ZS"; WB_BIRTH = "https://data.worldbank.org/indicator/SP.REG.BRTH.ZS"; WB_HOM = "https://data.worldbank.org/indicator/VC.IHR.PSRC.P5"
GHO_COD = "https://www.who.int/data/gho/data/indicators/indicator-details/GHO/completeness-of-cause-of-death-data-(-)"
GHO_ILL = "https://www.who.int/data/gho/data/indicators/indicator-details/GHO/ill-defined-causes-in-cause-of-death-registration-(-)"
UNSR = "https://www.aph.gov.au/DocumentStore.ashx?id=ab1a1eda-1613-48c7-8e88-0e0dc3ab4dd3&subId=728216"
LANCET_CRVS = "https://stacks.cdc.gov/view/cdc/99816/cdc_99816_DS1.pdf"
WHO_EXCESS = "https://www.who.int/news/item/05-05-2022-14.9-million-excess-deaths-were-associated-with-the-COVID-19-pandemic-in-2020-and-2021"
BMJ_EXCESS = "https://www.bmj.com/content/377/bmj.o1144"
PLOS_GARB = "https://journals.plos.org/plosone/article?id=10.1371%2Fjournal.pone.0237539"
R96 = "https://www.researchgate.net/publication/224921955_Counting_the_Dead_and_what_they_Died_from_an_Assessment_of_the_Global_Status_of_Cause_of_Death_Data"
GSH_SUM = "https://www.unodc.org/documents/data-and-analysis/gsh/2023/GSH23_ExSum.pdf"; GSH_CH6 = "https://www.unodc.org/documents/gsh/pdfs/Chapter_6.pdf"
GSH_FULL = "https://insightcrime.org/wp-content/uploads/2023/08/Global_study_on_homicide_2023_web.pdf"; GSH_CH5 = "https://www.unodc.org/documents/data-and-analysis/gsh/2023/GSH23_Chapter_5.pdf"
GSH_B1 = "https://www.unodc.org/documents/data-and-analysis/gsh/Booklet1.pdf"
COLD = "https://projectcoldcase.org/cold-case-homicide-stats/"; CBS_COIN = "https://www.cbsnews.com/news/unsolved-murders-crime-without-punishment/"
PATH = "https://www.researchgate.net/publication/364928340_Evaluation_of_the_global_supply_of_pathologists"; PATH_AF = "https://pmc.ncbi.nlm.nih.gov/articles/PMC9468261/"
SA_FP = "https://pdfs.semanticscholar.org/5433/afc5629edc706ca02ac92838911e5a1b2290.pdf"
RAPPLER = "https://www.rappler.com/nation/fortun-drug-war-probe-doctors-doctored-death-certificates"; GMA = "https://www.gmanetwork.com/news/topstories/nation/833758/a-pathologist-a-priest-and-a-hunt-for-justice-in-the-philippines/story/"
FRONTLINE = "https://www.pbs.org/wgbh/frontline/article/more-deaths-go-unchecked-as-autopsy-rate-falls-to-miserably-low-levels"
CAP = "https://www.cap.org/advocacy-update/cdc-autopsy-rates-reached-new-low-in-2020/"
JT = "https://www.japantimes.co.jp/opinion/2016/02/27/editorials/troubling-low-autopsy-rate"
LANCET_POL = "https://pmc.ncbi.nlm.nih.gov/articles/PMC8485022"; EJI_POL = "https://eji.org/?p=20735"
MD1 = "https://marylandmatters.org/2025/05/16/medical-examiner-audit-reclassifies-dozens-of-police-restraint-deaths-as-homicides/"
MD2 = "https://mocoshow.com/2025/05/15/audit-reveals-misclassified-deaths-in-montgomery-county-and-statewide-prompting-reforms-in-maryland-medical-examiners-office/"
MD3 = "https://www.ksat.com/news/2025/05/15/autopsies-misclassified-in-custody-deaths-that-were-actually-homicides-maryland-officials-say/"
KUNC = "https://www.kunc.org/news/2023-10-03/police-blame-some-deaths-on-excited-delirium-er-docs-consider-pulling-the-plug-on-the-term"
NPR_SC = "https://www.npr.org/2018/05/04/608511061/in-california-critics-say-sheriff-coroner-gig-is-a-conflict-of-interest"
MEDX = "https://medicalxpress.com/news/2022-12-suspicious-deaths-town-doctoror.html"; WLA = "https://witnessla.com/the-official-who-investigates-suspicious-deaths-in-your-town-may-be-a-doctor-or-not/"
IOM03 = "https://ncbi.nlm.nih.gov/books/NBK221926"; GOV = "https://www.governing.com/topics/health-human-services/gov-coroner-medical-examiner-drugs-opiods.html"
SCIAM = "https://www.scientificamerican.com/article/those-who-investigate-premature-deaths-should-have-medical-training/"
TP = "https://thinkprogress.org/election-coroners-db5d4c6e3281/"; MT_AG = "https://courts.mt.gov/external/ag-opinions/35/92.pdf"
BTS = "https://en.wikipedia.org/wiki/Biomedical_Tissue_Services"; NYC_DOI = "https://www.nyc.gov/assets/doi/downloads/pdf/pr_bonessuperseding_101806.pdf"
SHIP3 = "https://assets.publishing.service.gov.uk/government/uploads/system/uploads/attachment_data/file/273227/5854.pdf"
SHIP_NAV = "https://navigator.health.org.uk/theme/shipman-inquiry"; SHIP_BMJ = "https://pmc.ncbi.nlm.nih.gov/articles/PMC516688"
NAS_SUM = "https://web.williams.edu/Psychology/Faculty/Kassin/files/NAS%20(2009)%20-%20Executive%20Summary.pdf"; NAS_LM = "https://www.labmanager.com/perspective-on-a-forensic-crime-lab-19587"
PCAST = "https://obamawhitehouse.archives.gov/sites/default/files/microsites/ostp/PCAST/pcast_forensic_science_report_final.pdf"
FBI_HAIR = "https://www.fbi.gov/news/press-releases/fbi-testimony-on-microscopic-hair-analysis-contained-errors-in-at-least-90-percent-of-cases-in-ongoing-review"
WAPO_HAIR = "https://democrats-science.house.gov/news/press-releases/icymi-washington-post-fbi-admits-flaws-in-hair-analysis-over-decades"
NPR_NAS = "https://www.npr.org/2009/02/19/100831831/call-for-forensics-overhaul-linked-to-csi-effect"
CASE_W = "https://scholarlycommons.law.case.edu/cgi/viewcontent.cgi?article=1602&context=faculty_publications"
EJI_DOOK = "https://eji.org/news/20000-wrongful-drug-convictions-dismissed/"; ACLUM = "https://www.aclum.org/en/news/report-shows-more-24k-wrongful-convictions-dismissed-drug-lab-scandal"
ACLUM2 = "https://www.aclum.org/cases/committee-public-counsel-services-v-attorney-general/"
ABC_Q = "https://www.abc.net.au/news/2022-12-13/queensland-forensic-dna-lab-commission-of-inquiry-findings/101765084"
CW_RANDOX = "https://www.chemistryworld.com/news/misconduct-scandal-hits-uk-forensics-lab/3008372.article"
MOTHERISK = "https://files.ontario.ca/mag-motherisk-commission-report-en-2021-02-04.pdf"; VICE_M = "https://www.vice.com/en/article/this-canadian-lab-spent-20-years-ruining-lives/"
SA_PARL = "https://www.parliament.gov.za/press-releases/media-statement-dna-backlog-exceeding-140-000-cases-threatens-criminal-justice-and-requires-urgent-audit-auditor-general"
SA_AS = "https://actionsociety.co.za/justice-delayed-justice-denied-south-africas-dna-backlog/"
NRE_DNA = "https://exonerationregistry.org/sites/exonerationregistry.org/files/documents/The%20Contribution%20of%20Forensic%20and%20Expert%20Evidence%20to%20DNA%20Exoneration.pdf"
NRE_2025 = "https://exonerationregistry.org/sites/exonerationregistry.org/files/documents/2025Exonerations.pdf"; FOREJ = "https://forejustice.org/exoneration-statistics"
MMP = "https://missingmigrants.iom.int/downloads"; MMP10 = "https://missingmigrants.iom.int/sites/g/files/tmzbdl601/files/publication/file/A%20decade%20of%20documenting%20migrant%20deaths.pdf"
INFOM = "https://www.infomigrants.net/en/post/17595/families-of-missing-migrants-remain-in-limbo"
MX1 = "https://mexiconewsdaily.com/news/52000-unidentified-bodies-forensic-crisis/"; MX2 = "https://quintoelab.org/project/mexico-nation-overwhelmed-by-its-dead"
MX3 = "https://aljazeera.com/news/longform/2026/11/29/why-the-families-of-mexicos-disappeared-search-its-prisons-for-answers"
NAMUS = "https://namus.nij.ojp.gov/About"; NIJ07 = "https://nij.ojp.gov/topics/articles/missing-persons-and-unidentified-remains-nations-silent-mass-disaster"
ICRC = "https://www.icrc.org/en/news-release/missing-people-registered-increased-70-percent-five-years"
WGEID = "https://documents.un.org/doc/undoc/gen/g21/215/21/pdf/g2121521.pdf"; WGEID2 = "https://webarchive.archive.unhcr.org/20230523114940if_/https://www.refworld.org/pdfid/53eb32894.pdf"

NAV = "To move through the story, use the buttons at the bottom of the screen: the arrows go one slide forward or back, and Play runs the slides on their own. Each slide moves the map and puts its text in the panel on the right."

# ================================================================== PART 1 · THE DEAD NOBODY COUNTED
flow(id="unrecorded", part=0, scope="world",
 title="Most Deaths Leave No Record",
 kick="Before anyone can ask whether a death was a killing, the death has to be written down. For most of the world's dead, it is not.",
 sum="A killing becomes a homicide on paper through a short chain of people. Someone reports that a person has died. An official registers the death. A doctor or a coroner says what the cause of death was, and whether another person was responsible. A laboratory may test what was found on the body. Only then do police and courts have a case to work on.<br><br>This map follows that chain across the world, one link at a time. It is not about who commits murder. It is about the offices that decide whether a death counts as one. At each link, the decision is often never made, or is made by someone with no training, or is made by someone who gains from the quieter answer. When that happens, a killing can enter the record as an illness or an accident, or not enter it at all.",
 bridge="",
 out="Most of the world's deaths are never registered, many of the registered ones carry a cause of death that says nothing, and tens of thousands of bodies are never given a name. The next chapter looks at what happens to the killings that do reach the record.",
 rec="One child in three under five has no birth record, about half of the world's deaths are never recorded with a cause of death, and where one is written down it is often too vague to use.",
 roles=["Named in this slide"],
 src=[{"t": "World Health Organization, Civil registration and vital statistics", "u": WHO_CRVS},
      {"t": "World Bank, Completeness of death registration with cause-of-death information (SP.REG.DTHS.ZS)", "u": WB_COD},
      {"t": "World Health Organization, Global Health Observatory: Completeness of cause-of-death data", "u": GHO_COD},
      {"t": "World Health Organization, Global Health Observatory: Ill-defined causes in cause-of-death registration", "u": GHO_ILL},
      {"t": "World Bank, Completeness of birth registration (SP.REG.BRTH.ZS)", "u": WB_BIRTH},
      {"t": "McCormick and others, Probabilistic cause-of-death assignment using verbal autopsies", "u": ARXIV},
      {"t": "Mikkelsen and others, Are cause of death data fit for purpose? Evidence from 20 countries (PLOS ONE, 2020)", "u": PLOS_GARB},
      {"t": "UN Special Rapporteur on extrajudicial, summary or arbitrary executions, report on medico-legal death investigation (2022)", "u": UNSR},
      {"t": "International Organization for Migration, Missing Migrants Project data (downloaded 4 December 2026)", "u": MMP},
      {"t": "International Organization for Migration, A decade of documenting migrant deaths (2024)", "u": MMP10},
      {"t": "Quinto Elemento Lab, Mexico: a nation overwhelmed by its dead", "u": MX2},
      {"t": "Al Jazeera, Why the families of Mexico's disappeared search its prisons for answers (29 November 2026)", "u": MX3},
      {"t": "National Missing and Unidentified Persons System (NamUs), About", "u": NAMUS},
      {"t": "National Institute of Justice, Missing persons and unidentified remains: the nation's silent mass disaster (2007)", "u": NIJ07},
      {"t": "International Committee of the Red Cross, Missing people registered increased 70 per cent in five years", "u": ICRC},
      {"t": "UN Working Group on Enforced or Involuntary Disappearances, annual report (2021)", "u": WGEID}],
 steps=[
  st("Latest year", "The whole world", WORLD, 1.15, "Born Without a Record",
   "The paper record of a life starts at birth. Each shaded country here shows the share of children under five whose birth was registered. For the world the figure is 72 per cent. A Lancet review of the subject put it another way: one child in three under the age of five has never had a birth registered, so on paper those children do not exist. In %(birth_low)s countries on this map, fewer than half of young children are registered. In Ethiopia the figure is under 3 per cent, and in Somalia about 6 per cent.<br><br>A child with no birth certificate has no proven name, age or parents. If that child disappears, is sold or is killed, there is no document to show that anyone is missing. The same holds when that child grows up. The people most easily killed without a trace are the ones the state never wrote down in the first place.",
   WB_BIRTH, data=D("birth"), ex=["birth_gap"]),
  st("Latest year", "The whole world", WORLD, 1.15, "Half the World Dies Without a Recorded Cause of Death",
   "The record is thinner still at the end of life. Each shaded country shows the share of its deaths that are registered with a cause of death. The figures come from the World Health Organization and are published by the World Bank. For the world as a whole the share was 67 per cent in 2015. The WHO's own later estimate, for 2017, is lower: 48 per cent. On its page about death registration the WHO puts it more bluntly and says that two thirds of deaths are never registered at all. A fourth published estimate is that fewer than one death in three is given a cause of death. The figures do not agree, and that is part of the finding. Nobody knows the number.<br><br>Look at the countries with no shading. %(cod_none)s countries on this map have no figure, among them Nigeria, Pakistan, Indonesia, Bangladesh, Ethiopia and the Democratic Republic of the Congo. By the WHO's regional estimate, about 6 per cent of deaths in Africa and 10 per cent in South-East Asia are recorded with a cause of death. India's figure is 10 per cent.<br><br>What this means is simple. A death that is not registered is never examined by anyone. If a person there is poisoned, beaten or smothered, no office exists whose job is to notice.",
   WB_COD, data=D("cod"), ex=["cod_gap"], pl=["who"]),
  st("Latest year", "The whole world", WORLD, 1.15, "A Cause of Death on Paper That Says Nothing",
   "Registration is only the first step. What is written on the certificate also has to mean something. The WHO has a name for entries that do not: garbage codes. A garbage code is an entry that is not a valid underlying cause of death or is too vague to be one, such as heart failure, old age or simply unknown. It describes how the body stopped and says nothing about why. Each shaded country here shows the share of its registered deaths that the WHO classes as having an ill-defined cause of death. In %(ill_high)s countries it is one death in five or more.<br><br>A study of twenty national death datasets in 2020 used a wider definition and found garbage codes on 7 to 66 per cent of deaths. Wealth did not protect a country. Finland was at 7 per cent, France at 34 and Japan at 36. Among the five most common garbage codes in the world is R96, the code for a sudden death that nobody has explained.<br><br>A sudden death that nobody has explained is also a description of a killing that nobody examined. R96 is the code a homicide becomes when nobody looks.<br><br>Put the figures together. If fewer than one death in three is given a coded cause of death, and between 7 and 66 per cent of those codes are garbage, then somewhere between 69 and 89 per cent of the world's deaths have either no cause of death on record or one that cannot be used. About %(wdeaths)s million people die each year, so that is roughly %(wlow)s to %(whigh)s million deaths every year. These are not all unlawful deaths. They are deaths where nothing in the record could show it if they were.",
   PLOS_GARB, data=D("ill"), ex=["garbage"],
   note="Every country with a published figure is shaded, in four bands shown in the key, using the most recent year the source gives; countries left clear have no figure. The range of 69 to 89 per cent at the end of this slide is arithmetic from two published figures and is not a measurement: the 7 to 66 per cent comes from twenty countries and is applied here to the world. Source for the shading: World Health Organization, Global Health Observatory."),
  st("2014-2026", "The whole world", MED, 1.6, "Bodies Without Names, Names Without Bodies",
   "The records described so far start with a body and a name. Two groups of the dead have only one of the two. Some are bodies that nobody can identify, which sit in morgues or common graves. Others are people who disappeared, whose families have a name and no body. Neither group appears in homicide figures, and a United Nations report in 2022 noted that few countries keep a central and reliable count of their unidentified bodies.<br><br>Each dot on the map is one incident in which people died or went missing while migrating, as recorded by the Missing Migrants Project of the International Organization for Migration. It is the only worldwide list of its kind. There are %(mm_n)s incidents, and they add up to %(mm_tot)s people dead or missing since 2014. A larger dot is a larger number of people. The project's ten-year review found that more than two thirds of the people whose deaths it had documented were never identified. No government publishes its own count of migrant deaths, so the project builds its list from news reports, coastguards, charities and survivors, and says the true total is higher. More than half of the people on this map drowned. The project records %(mm_viol)s of them as killed by violence, and for %(mm_unk)s more it could not say how they died.<br><br>The same is found away from the migration routes. Mexico's forensic services held 178 unidentified bodies in 2006 and about 70,000 by late 2026. The United States finds about 4,400 unidentified bodies a year, and its justice department called the 40,000 sets of unidentified remains held by coroners and medical examiners the nation's silent mass disaster. The Red Cross register of missing people, most of them lost in wars, held about 284,400 names at the end of 2024. A United Nations group has sent governments more than 59,000 cases of people taken by agents of the state and never seen again.<br><br>A body with no name has no family to ask what happened, and a missing person is not counted as dead. A killing in either group never reaches the record.",
   MMP10, w=1, pts=1, pins=[[-99.14, 19.43, "Mexico: about 70,000 unidentified bodies"], [-97, 41, "United States: about 4,400 unidentified bodies a year"]], pl=["iom", "mmp", "cnb", "icrc", "ohchr"], ex=["mmp", "mexico", "namus", "icrc", "wgeid"],
   note="Each dot is one incident recorded by the IOM Missing Migrants Project from 2014 to the day the file was downloaded, placed at the coordinates the project gives. Nothing is left out except two records with no coordinates. Hover or click a dot for the date, place and number of people. The two labels give the figures for Mexico and the United States from the sources listed for this chapter. The ringed circles are the bodies named in this slide."),
 ])

flow(id="count", part=0, scope="world",
 title="Most Recorded Killings End With No Conviction",
 kick="For the killings that do reach the record, the usual outcome is that nobody is convicted.",
 sum="The United Nations counts the world's homicides from two kinds of record: what police write down, and what death certificates say. The last chapter showed the state of the second. Its published figure is therefore a floor. It can include only the killings that someone recorded as killings.<br><br>This chapter asks what happens to those. In most of the world, the answer is that nobody is convicted.",
 bridge="",
 out="Most recorded killings lead to no conviction. The next part turns to the people who are supposed to examine the dead.",
 rec="Most recorded killings end with nobody convicted, and the share that do end in a conviction is falling.",
 roles=[],
 src=[{"t": "UN Office on Drugs and Crime, Global Study on Homicide 2023 (full report)", "u": GSH_FULL},
      {"t": "UN Office on Drugs and Crime, Global Study on Homicide 2023, Chapter 5", "u": GSH_CH5},
      {"t": "UN Office on Drugs and Crime, Global Study on Homicide 2019, Booklet 1", "u": GSH_B1}],
 steps=[
  st("2021", "The whole world", WORLD, 1.15, "Four Convictions for Every Ten Victims",
   "The United Nations Office on Drugs and Crime counts how many people are convicted of homicide and sets that beside the number of victims. Across 82 countries with data for 2021, there were four people convicted for every ten homicide victims. The labels on the map give the figure by region: about eight for every ten victims in Europe, about six in Asia, and fewer than two in the Americas.<br><br>The trend is downward. In 43 countries with long records, convictions fell from 47 for every 100 homicides in 2007 to 39 in 2016.<br><br>Put plainly, for every five people killed in the Americas, fewer than one person is convicted. And these are only the deaths that were recorded as homicides to begin with.",
   GSH_FULL, w=1, pins=[[14, 50, "Europe: about 8 convicted per 10 victims"], [95, 34, "Asia: about 6 per 10"], [-75, 5, "Americas: fewer than 2 per 10"]], pl=["unodc"], ex=["convict"],
   note="This slide shows the whole world and shades no country. The three labels give the regional figures from the Global Study on Homicide 2023; the study gives no comparable figure for Africa or Oceania."),
 ])

# ================================================================== PART 2 · NOBODY TO LOOK
flow(id="doctors", part=1, scope="world",
 title="Too Few Doctors for the Dead",
 kick="A killing that leaves no obvious wound is found only if a trained doctor opens the body. In most of the world there is nobody to do it.",
 sum="The doctor who examines the dead is called a pathologist. A forensic pathologist is one trained to work out how a person died when the death is sudden, violent or unexplained. The main tool is the autopsy, which means opening the body and examining the organs. Poisoning, smothering, internal bleeding from a beating and many drug deaths cannot be seen from outside. Without an autopsy they are written down as whatever the family or the police say happened.<br><br>The United Nations expert on unlawful killings gave three reasons why so many deaths go unexamined: a lack of money and institutional support, a lack of qualified people, and dependence on police, prosecutors or investigating judges. This chapter takes the second. The next chapter takes the third.",
 bridge="",
 out="Most of the world has almost no doctors trained to examine the dead, and the countries that have them are opening fewer bodies each year. The next chapter asks whom those doctors work for.",
 rec="Most of the world has almost no doctors trained to examine the dead, and where they exist, fewer bodies are opened each year.",
 roles=["Named in this slide"],
 src=[{"t": "Evaluation of the global supply of pathologists (2022)", "u": PATH},
      {"t": "Pathologists Overseas: survey of 40 sub-Saharan African countries", "u": PATH_AF},
      {"t": "UN Special Rapporteur on extrajudicial, summary or arbitrary executions, report on medico-legal death investigation (2022)", "u": UNSR},
      {"t": "Rappler, Doctors 'doctored' death certificates in drug war, says Fortun (12 April 2022)", "u": RAPPLER},
      {"t": "PBS Frontline, More deaths go unchecked as autopsy rate falls to 'miserably low' levels", "u": FRONTLINE},
      {"t": "College of American Pathologists, CDC: autopsy rates reached new low in 2020", "u": CAP}],
 steps=[
  st("2019-2022", "The whole world", WORLD, 1.15, "Twelve Pathologists for Every Million People",
   "The first worldwide count of pathologists covered 162 countries and found about 108,000 of them. The labels on the map give the number for every million people on each continent: about 49 in North America, 26 in Europe, 17 in South America, 7 in Asia and fewer than 4 in Africa. The world average is 12.5. Ten countries hold two thirds of all the pathologists in the world.<br><br>These are pathologists of every kind. Most of them work in hospitals, examining tissue from living patients to diagnose cancer and other diseases. Forensic pathologists, the ones who examine suspicious deaths, are a small part of the total, and no worldwide count of them exists.<br><br>So the true number of doctors available to examine a possible murder is far lower than the map shows, and nobody has counted it.",
   PATH, w=1, pins=[[-100, 45, "North America: 48.8 per million"], [14, 52, "Europe: 26.1"], [-60, -15, "South America: 17"], [90, 35, "Asia: 6.8"], [20, 2, "Africa: under 4"]], ex=["pathcount"],
   note="This slide shows the whole world and shades no country. The labels give pathologists per million people by continent, from the first global workforce count, collected 2019 to 2022."),
  st("2022", "Sub-Saharan Africa", AFRICA, 2.5, "Whole Countries With No One",
   "A survey of 40 countries in sub-Saharan Africa found that every one except South Africa had fewer than one pathologist for every million people. Six countries had none at all. The whole region had 18 active training programmes.<br><br>A United Nations report in 2022 described Zambia, a country of about 20 million people. It had one fully qualified forensic doctor, based in the capital, with three part-time doctors working under him. When a suspicious death happens far from the capital, the body is buried to preserve it, and dug up again when a doctor can travel there.<br><br>South Africa is the best supplied country in the region and has one of the highest murder rates in the world. A 2024 estimate put its forensic pathologists at 80 to 90, against a calculated need of 380.<br><br>In practice this means that in much of Africa a suspicious death is examined by nobody, or weeks later by a doctor working on a body that has already been in the ground.",
   PATH_AF, add={"Zambia": 0, "South Africa": 0}, pins=[[28.2833, -15.4167, "Zambia: one qualified forensic doctor"], [28.2293, -25.7479, "South Africa: 80 to 90, need 380"]], ex=["unsr"], pl=["ohchr", "zm_fp"]),
  st("1972-2022", "The whole world", WORLD, 1.15, "Where There Is No Trained Doctor, Someone Else Signs",
   "The post does not stay empty. The same United Nations report found that many countries appoint doctors with no forensic training to forensic jobs. It found that decisions such as whether an autopsy is needed are sometimes made by people with no medical training in the subject. Certification of the doctors and inspection of the laboratories exist, in its words, in only a few places.<br><br>The Philippines, a country of more than 110 million people, has two forensic pathologists. The United States has an estimated 500 working full time, which is about half the number that the profession says the country needs.<br><br>An examiner without training writes down what can be seen from outside and what the police or the family report. A killing made to look like a fall, an overdose or a heart attack passes through unchanged.<br><br>Even where the doctors exist, bodies are opened less and less. In the United States an autopsy was carried out after 19.1 per cent of deaths in 1972. By 2020 the share was 7.4 per cent.<br><br>An autopsy is the only check on what the certificate says. Each body that is buried or cremated without one takes the evidence with it. After that, whatever was written on the certificate can never be tested.",
   UNSR, add={"Philippines": 0, "United States": 0}, w=1, pl=["ohchr", "upm", "cap"], ex=["unsr", "usautopsy"],
   note="The Philippines and the United States are highlighted because the slide names them. The count of two forensic pathologists in the Philippines is from Rappler; the American estimate of forensic pathologists is from PBS Frontline; the autopsy rates are federal figures reported by the College of American Pathologists."),
 ])

flow(id="police", part=1, scope="world",
 title="The Examiner Answers to the Police",
 kick="The doctor who decides whether a death was a killing often works for the same force that may have done it.",
 sum="International law says that every death that may be unlawful must be examined by people who are independent of anyone who might be responsible. The standard is written down in a United Nations document called the Minnesota Protocol.<br><br>In practice the examiner is often part of the police, or is paid by them, or depends on them for every fact about the case. This matters most when the person died at the hands of the police or in a cell. Then the body is examined by a colleague of the people involved, and the certificate that results is the official account of what happened.<br><br>This chapter shows what those certificates say.",
 bridge="",
 out="Where the examiner depends on the police, deaths at the hands of police are recorded as illness, accident or nothing. The next part looks at who the examiner is.",
 rec="The examiner often depends on the police, and deaths at the hands of police are certified as illness or accident, or left off the record.",
 roles=["Named in this slide"],
 src=[{"t": "UN Special Rapporteur on extrajudicial, summary or arbitrary executions, report on medico-legal death investigation (2022)", "u": UNSR},
      {"t": "Rappler, Doctors 'doctored' death certificates in drug war, says Fortun (12 April 2022)", "u": RAPPLER},
      {"t": "Reuters special report, as carried by GMA News: A pathologist, a priest and a hunt for justice in the Philippines", "u": GMA},
      {"t": "GBD 2019 Police Violence US Subnational Collaborators, Fatal police violence by race and state in the USA, 1980-2019 (The Lancet, 2021)", "u": LANCET_POL},
      {"t": "Maryland Matters, Medical examiner audit reclassifies dozens of police restraint deaths as homicides", "u": MD1},
      {"t": "NPR, In California, critics say sheriff-coroner gig is a conflict of interest", "u": NPR_SC},
      {"t": "CBS News, on excited delirium and deaths in police custody", "u": CBS_ED}],
 steps=[
  st("2022", "Geneva", GENEVA, 2.2, "The Police Decide Whether Anyone Looks",
   "The United Nations expert on unlawful killings reported on the world's death examination systems in 2022. He found that in many countries they are not independent, including where they are part of the police or the security forces. The police are usually first at the scene, and they decide whether a death is suspicious at all, often without the knowledge to judge. The doctor may see only what the police choose to pass on. Reliance on police, prosecutors or investigating judges, the report said, directly interferes with the independence of forensic doctors.<br><br>The effect is that the body most likely to be accused in a death in custody is the same body that decides whether the death is examined.",
   UNSR, w=1, pl=["ohchr"], ex=["unsr"],
   note="This slide shows the whole world and shades no country. The ringed circle is the Office of the UN High Commissioner for Human Rights in Geneva, which supports the Special Rapporteur."),
  st("2016-2022", "Manila", MANILA, 4.2, "Regional Example: Shot in the Head, Certified as Pneumonia",
   "Regional Example: Thousands of people were killed in the Philippine government's campaign against drugs from 2016. Many were buried in rented graves. When the leases ran out, a priest and one of the country's two forensic pathologists, Raquel Fortun, asked the families for permission to examine the remains.<br><br>By April 2022 she had examined 46 bodies. At least 32 had died of gunshot wounds, and at least 24 had been shot in the head. Seven of the death certificates gave an illness as the cause of death: pneumonia, sepsis, high blood pressure or a heart attack. Reuters later found at least 15 certificates of the same kind. Asked whether the certificates were an attempt to cover up the killings, she answered that she would not say no.<br><br>These bodies were examined only because the graves were rented and one doctor volunteered. Every other certificate from the campaign stands as it was written.",
   RAPPLER, add={"Philippines": 0}, reg=True, pl=["upm", "pnp"], ex=["fortun"]),
  st("1980-2018", "United States", USA, 3.0, "Regional Example: More Than Half of Police Killings Are Missing From Death Certificates",
   "Regional Example: The United States collects every death certificate into one national system. Researchers writing in The Lancet in 2021 compared that system with three independent lists of people killed by police, compiled from news reports. For the years 1980 to 2018 they estimated 30,800 deaths from police violence. The death certificates recorded 13,700 of them. The other 17,100, or 55.5 per cent, were written down as something else.<br><br>The share that was missing differed by state. In Oklahoma it was about 84 per cent. For Black Americans it was close to 60 per cent across the country.<br><br>The authors gave a reason: the coroners and medical examiners who fill in the certificates often work with or inside police departments. The official American record of police killings is therefore less than half of the true number, and the people who wrote the record were close to the people it describes.",
   LANCET_POL, add={"United States": 0}, reg=True, pl=["ihme"], ex=["lancetpol"]),
  st("2003-2025", "Baltimore", BALTIMORE, 5.0, "Regional Example: One State Checked Its Own Rulings",
   "Regional Example: The chief medical examiner of the American state of Maryland for seventeen years, David Fowler, later gave evidence for the defence at the trial of the police officer who killed George Floyd. Hundreds of doctors signed a letter questioning his conclusion, and the state ordered a review of his office's past work.<br><br>The review looked at about 1,300 deaths in custody between 2003 and 2019 and examined closely the 87 that involved physical restraint. Three independent reviewers looked at each. The reviewers disagreed with the original ruling in 44 of the 87 cases. In 36 of them all three concluded that the death should have been ruled a homicide and was not. The review found the office was especially unlikely to call a death a homicide if the person was Black or had been restrained by police.<br><br>In about half of the restraint deaths the certificate had cited excited delirium, a condition that no test can confirm and that the national body of medical examiners rejected as a cause of death in 2023. It let a death under restraint be recorded as a medical event, and it let defence lawyers argue that a person had died of a medical condition and not of the restraint or of a shock from a stun gun. Of the deaths in police custody across the United States that were put down to excited delirium between 2010 and 2020, at least 56 per cent were of Black and Latino people.<br><br>Maryland is known only because it checked. No other state has run the same review.",
   MD1, add={"United States": 0}, reg=True, pl=["md_ocme", "md_ag", "name_"], ex=["maryland"]),
  st("2017", "California", STOCKTON, 4.6, "Regional Example: Where the Sheriff Is Also the Coroner",
   "Regional Example: California is one of three American states that let the elected sheriff also hold the office of coroner. In 48 of its 58 counties the two jobs are one. The sheriff-coroner is not a doctor. A forensic pathologist performs the autopsy and reports the medical findings, and the sheriff-coroner then decides the official manner of death: natural, accident, suicide or homicide. So even when the pathologist finds that a person was beaten to death, the sheriff-coroner can sign the death off as an accident.<br><br>In December 2017 the forensic pathologist Bennet Omalu and a colleague resigned from San Joaquin County. They said the sheriff-coroner had pressed them to change rulings from homicide to accident in cases where officers were involved.<br><br>Under this arrangement, when a person dies in the custody of a sheriff's deputies, the sheriff has the final word on how the death is classed.",
   NPR_SC, add={"United States": 0}, reg=True, pl=["sj_sheriff"], ex=["omalu"]),
 ])

# ================================================================== PART 3 · THE SIGNATURE
flow(id="signer", part=2, scope="world",
 title="The Person Who Decides How You Died",
 kick="One signature turns a death into natural causes. The person signing may have no medical training, or a business that depends on the answer.",
 sum="Every death certificate ends with a name. That person has decided two things: what killed you, and whether it was natural, an accident, suicide or homicide. Once the body is buried or cremated, the decision can almost never be checked.<br><br>Most people assume that the person signing is an independent doctor. In much of the United States it is an elected local official called a coroner, who needs no medical training. In England, for most of the last century, it was the dead person's own family doctor, working alone. In both systems the signer has at times had a direct interest in the answer.",
 bridge="",
 out="The person who certifies a death may be untrained, may be elected, and may earn money from the outcome. The next part moves from the body to the laboratory.",
 rec="The person who certifies a death may have no medical training, may hold the post by election, and may earn money from the answer.",
 roles=["Named in this slide"],
 src=[{"t": "Institute of Medicine, Medicolegal Death Investigation System: Workshop Summary (2003)", "u": IOM03},
      {"t": "Scientific American, Those who investigate premature deaths should have medical training", "u": SCIAM},
      {"t": "Governing, coroners and medical examiners", "u": GOV},
      {"t": "ThinkProgress, on elected coroners", "u": TP},
      {"t": "Attorney General of Montana, opinion, volume 35, number 92 (1974)", "u": MT_AG},
      {"t": "ProPublica, on Idaho's coroner system (as carried by NewsBreak)", "u": IDAHO},
      {"t": "The Shipman Inquiry, Third Report: Death Certification and the Investigation of Deaths by Coroners (2003)", "u": SHIP3},
      {"t": "New York City Department of Investigation, press release on the Biomedical Tissue Services indictment (2006)", "u": NYC_DOI}],
 steps=[
  st("Today", "United States", USA, 3.0, "Regional Example: A Coroner Needs No Medical Training",
   "Regional Example: The United States has about 2,000 separate death examination offices. No federal body oversees them. Some are run by a medical examiner, who is an appointed doctor. The rest are run by a coroner. A report for the national medical academy describes the coroner as an elected or appointed official who often is not required to be a doctor or to have any medical training. It found that about 36 per cent of Americans live in places where little or no special training is required of the person who examines deaths.<br><br>In some states the legal requirements to stand for coroner are to be 18 years old and to have no serious criminal conviction.<br><br>This is the official who decides whether a body gets an autopsy and who signs the ruling of homicide, accident or natural causes. Because the post is elected, the coroner also has to win votes in the same small community as the families, the hospital and the police whose cases cross the desk.",
   IOM03, add={"United States": 0}, reg=True, pl=["nas"], ex=["coroner36"]),
  st("Today", "United States", USA, 3.0, "Regional Example: The Coroner Who Owns the Funeral Home",
   "Regional Example: In many American counties the coroner is also the local funeral director. The coroner decides two things about each body: whether it gets an autopsy, and where it goes next. When the coroner owns the funeral home, the second decision can send paying business to the coroner's own firm. In Montana in 1974 the state attorney general was asked to rule on exactly this. The ruling was that a coroner who was a licensed funeral director could not send coroner cases to a mortuary he or she had an interest in, but that a coroner who was a licensed mortician could.<br><br>The first decision has a price as well, and this is where the election comes in. An autopsy costs the county money, holds the body for days and makes it harder to prepare for viewing. The coroner's budget is set by other county politicians. The coroner's own business depends on good relations with the local police, the hospitals and the families. An autopsy that finds a killing costs money the county would rather not spend, and it can point at the same people the coroner relies on for votes, funds and trade. One account of the system says that because the post is elected, coroners \"must be responsive to the public, and this may lead to difficulty in making unpopular determinations of the cause and manner of death\". Signing the death out as natural is quicker, cheaper and pays better. Many coroners order no autopsy for the great majority of deaths and go by the look of the body.<br><br>The funeral director is normally the last outside person to handle a body and notice that something is wrong. When the coroner and the funeral director are the same person, the body is embalmed or cremated by the person who ruled on it, and nobody else has seen it.",
   MT_AG, add={"United States": 0}, reg=True, ex=["mt_ag"]),
  st("1975-1998", "Hyde, England", HYDE, 5.2, "Regional Example: The Doctor Who Signed for His Own Victims",
   "Regional Example: Harold Shipman was a family doctor in Hyde, near Manchester. A public inquiry found that he killed about 250 of his patients over 23 years, most of them elderly women, by injecting them with a painkiller. He was caught in 1998 only because he forged one victim's will.<br><br>The inquiry's report on death certification explained why nobody noticed. In England the dead person's own doctor wrote the cause of death, and if the doctor wrote that the death was natural, nobody else examined the body. Shipman certified the deaths himself. For a cremation a second doctor had to sign a form confirming the cause of death. Doctors at a nearby practice signed 214 of those forms for his patients, and by the inquiry's findings 125 of those patients had been murdered. The second signature was treated as a formality.<br><br>The inquiry concluded that the system of death certification, cremation forms and coroners had failed to protect the public. It depended on the honesty of a single doctor, and it had no way to detect one who was not honest.",
   SHIP3, add={"United Kingdom": 0}, reg=True, pl=["shipman", "coroner_ew"], ex=["shipman"]),
  st("2005", "New York", NYC, 4.6, "Regional Example: A Body Has a Price",
   "Regional Example: A dead body is worth money in parts. Bone, skin, tendons and heart valves are used in operations, and companies pay for them. In 2005 the American regulator shut down a New Jersey firm called Biomedical Tissue Services. Its president and three employees were charged with taking bone, organs and tissue from bodies in funeral homes that were waiting to be cremated, forging the consent forms, and selling the parts to medical companies. Prosecutors in New York said that one body can bring in as much as 250,000 dollars on the open market.<br><br>The scheme worked through funeral directors, who were paid for access to the bodies. Death certificates were altered to change the cause of death and the age so that the tissue would be accepted.<br><br>The people who handle the dead are trusted because nobody else is in the room. This case shows what that trust is worth in cash, and it is the same position the coroner and funeral director hold in the slides before.",
   NYC_DOI, add={"United States": 0}, reg=True, ex=["bts"]),
 ])

# ================================================================== PART 4 · THE LABORATORY
flow(id="science", part=3, scope="world",
 title="Science That Was Never Tested",
 kick="Much of the evidence used to convict people of murder comes from methods that nobody had checked.",
 sum="When a death is treated as a killing, the case moves to a laboratory. Analysts compare hairs, bite marks, bullets and fingerprints, and test for drugs and DNA. Juries tend to treat the results as fact.<br><br>For most of these methods, nobody had ever measured how often the answer is wrong. When scientists finally did, they found that several methods had no scientific basis at all. This matters in two directions. A wrong match sends an innocent person to prison, and it also means the person who did the killing was never caught.",
 bridge="",
 out="Several forensic methods were used in court for decades before anyone tested them, and the laboratories that use them mostly report to the police. The next chapter shows what a single analyst can do.",
 rec="Forensic methods used in court for decades had never been tested, and the laboratories that use them mostly answer to the police.",
 roles=["Named in this slide"],
 src=[{"t": "National Academy of Sciences, Strengthening Forensic Science in the United States: A Path Forward, executive summary (2009)", "u": NAS_SUM},
      {"t": "President's Council of Advisors on Science and Technology, Forensic Science in Criminal Courts (2016)", "u": PCAST},
      {"t": "FBI, FBI testimony on microscopic hair analysis contained errors in at least 90 percent of cases in ongoing review (2015)", "u": FBI_HAIR},
      {"t": "The Washington Post, FBI admits flaws in hair analysis over decades (as reposted by the House Science Committee Democrats)", "u": WAPO_HAIR},
      {"t": "NPR, Call for forensics overhaul linked to 'CSI' effect (2009)", "u": NPR_NAS}],
 steps=[
  st("2009-2016", "Washington", WASH, 4.0, "Regional Example: Only DNA Passed the Test",
   "Regional Example: In 2009 the National Academy of Sciences, the senior scientific body in the United States, reviewed the forensic methods used in American courts. It concluded that, with the exception of DNA analysis, no forensic method had been rigorously shown to be able to link a piece of evidence to one particular person or source with a high degree of certainty. It also found that most places did not require forensic examiners to be certified.<br><br>In 2016 the president's council of science advisers tested several methods against set standards. It found that bite-mark comparison did not meet the standards and was far from meeting them. Firearms comparison, which links a bullet to a gun, fell short as well, because only one properly designed study of it existed.<br><br>These methods had been used in court for decades. They are used by courts in many countries, and the American reviews are simply the ones that were done.",
   NAS_SUM, add={"United States": 0}, reg=True, pl=["nas", "pcast"], ex=["nas2009", "pcast"]),
  st("2015", "Quantico, Virginia", QUANTICO, 4.6, "Regional Example: Wrong in 96 Per Cent of Trials",
   "Regional Example: For decades FBI examiners compared hairs under a microscope and told juries that a hair from a crime scene matched the defendant. In 2015 the FBI published a review of that testimony in cases from before 2000. In the first 268 trials reviewed where an examiner's evidence was used against the defendant, the examiner had made statements that went beyond what the science could support in 257. That is 96 per cent. Twenty-six of the 28 examiners in the unit had overstated their findings in ways that helped the prosecution.<br><br>Most of the defendants had been convicted in state courts, where examiners used the same method. And the FBI had had a warning: in 2002 its own DNA tests showed that its examiners had reported a false hair match more than 11 per cent of the time. The review came thirteen years later.<br><br>The method had no figures behind it. Nobody knew how often two different people have hairs that look alike, so no examiner could honestly say how much a match meant.",
   FBI_HAIR, add={"United States": 0}, reg=True, pl=["fbi_lab", "innocence"], ex=["hair"]),
  st("2009", "The whole world", WORLD, 1.15, "The Laboratory Works for the Police",
   "The 2009 American review traced these weaknesses in part to who runs the laboratories. Most crime laboratories are part of a police force or a prosecutor's office. An analyst there knows who the suspect is and what the detectives believe. The review said this produces bias that needs no dishonesty: an unclear result is read in the direction the case is already going. It recommended that laboratories be taken out of the control of police and prosecutors.<br><br>Police and prosecutors accepted most of the review. This was the recommendation they opposed, and the national association of prosecutors argued against it. Most American crime laboratories still report to law enforcement.<br><br>The United Nations report cited earlier found the same arrangement around the world. The office that wants a conviction is the office that employs the scientist.",
   NPR_NAS, add={"United States": 0}, w=1, pl=["nas", "ndaa", "ohchr"], ex=["nas2009"],
   note="The United States is highlighted because the review and the response to it were American. The ringed circles are the bodies named in this slide."),
 ])

flow(id="analyst", part=3, scope="world",
 title="One Analyst, Tens of Thousands of Cases",
 kick="A single laboratory worker signs more cases in a career than a judge hears, and the sample is usually used up in the test.",
 sum="A forensic analyst handles more cases than anyone else in the justice system. One drug chemist can sign tens of thousands of results in a few years. The sample is often used up or thrown away, so the test cannot be repeated. The same is true further along the chain: a body is cremated within days, and a ruling on it can never be checked.<br><br>This is why failure in a laboratory is different in scale from failure by a detective or a lawyer. When one analyst is found to have been inventing results, every case that person touched is in doubt at once. This chapter shows what was found when four governments looked.",
 bridge="",
 out="Laboratory failures reach tens of thousands of cases at a time and are found only when someone goes back to check. The last chapter puts the whole chain in one view.",
 rec="A single analyst's false results can run through tens of thousands of cases, and they come to light only when someone goes back to check.",
 roles=["Named in this slide"],
 src=[{"t": "Equal Justice Initiative, Over 20,000 drug cases dismissed due to lab chemist fraud", "u": EJI_DOOK},
      {"t": "ACLU of Massachusetts, Report shows more than 24,000 wrongful convictions dismissed in drug lab scandal", "u": ACLUM},
      {"t": "ABC News (Australia), Queensland's forensic DNA lab inquiry findings", "u": ABC_Q},
      {"t": "Chemistry World, Misconduct scandal hits UK forensics lab", "u": CW_RANDOX},
      {"t": "Government of Ontario, Report of the Motherisk Commission", "u": MOTHERISK},
      {"t": "Parliament of South Africa, DNA backlog exceeding 140,000 cases (2025)", "u": SA_PARL},
      {"t": "National Registry of Exonerations, The contribution of forensic and expert evidence to DNA exoneration cases", "u": NRE_DNA}],
 steps=[
  st("2003-2019", "Massachusetts", BOSTON, 5.0, "Regional Example: Two Chemists, 61,000 Charges",
   "Regional Example: Annie Dookhan tested drugs for the state of Massachusetts from 2004. From her first year she reported finishing three times as many samples as any colleague. For about nine years she reported results for samples she had never tested. She was arrested in 2012 and pleaded guilty. In April 2017 the state's highest court dismissed 21,587 cases in one order, the largest single dismissal of convictions in American history.<br><br>A second chemist, Sonja Farak, worked at another state laboratory. For eight years she took drugs from the evidence she was supposed to test and worked while under their influence. More than 24,000 convictions tied to her were dismissed.<br><br>Together the two cases ended more than 61,000 drug charges. Dookhan's output was three times that of everyone around her for nine years, and her supervisors could see it. The laboratory treated it as good work.",
   ACLUM, add={"United States": 0}, reg=True, pl=["hinton", "amherst", "sjc"], ex=["dookhan", "farak"]),
  st("2005-2022", "The whole world", WORLD, 1.15, "The Same Thing in Three More Countries",
   "<b>Queensland, Australia.</b> In 2018 the state laboratory raised the amount of DNA a sample had to contain before it would be tested fully. Samples below the line were reported as having insufficient DNA. A public inquiry in 2022 found that the laboratory had failed to test samples properly for years, through what it called grave maladministration involving dishonesty. It said the number of criminal cases affected cannot be quantified, and it called for thousands of cases to be reviewed, including murders and rapes.<br><br><b>England and Wales.</b> In 2017 police began examining alleged manipulation of drug test results at a private laboratory in Manchester, Randox Testing Services. More than 10,000 cases across 42 police forces were potentially affected.<br><br><b>Ontario, Canada.</b> The Motherisk laboratory at a Toronto children's hospital tested hair for drugs and alcohol. A judge's review found the tests inadequate and unreliable for use in court. They had been used in as many as 16,000 child protection cases, and children were taken from their parents on the results.<br><br>In each country the failure ran for years and was found by accident or by a single complaint.",
   ABC_Q, add={"Australia": 0, "United Kingdom": 0, "Canada": 0}, w=1, pins=[[153.045, -27.553, "Queensland: cases affected cannot be quantified"], [-2.24, 53.48, "Manchester: more than 10,000 cases"], [-79.387, 43.657, "Toronto: up to 16,000 child protection cases"]], pl=["qld_fss", "sofronoff", "randox", "motherisk"], ex=["queensland", "randox", "motherisk"],
   note="Australia, the United Kingdom and Canada are highlighted because the slide names a laboratory in each. The ringed circles are those laboratories and the Queensland inquiry."),
  st("2021-2025", "Pretoria", PRETORIA, 4.0, "Regional Example: The Evidence That Is Never Tested",
   "Regional Example: A false result leaves a document that can later be shown to be wrong. An untested sample leaves nothing. South Africa has one of the highest murder rates in the world, more than 45 killings for every 100,000 people each year. Its police forensic laboratory had more than 300,000 cases waiting in 2021. In March 2025 the committee of parliament that oversees the police reported that the DNA backlog was above 140,000 cases again, after being told it would be cleared.<br><br>The laboratory can process about 2,000 cases a month, and at least that many new ones arrive. The result reported to parliament was criminal cases being withdrawn from court because the evidence had not come back.<br><br>A murder or rape case that is withdrawn for lack of a laboratory report ends the same way as one that was never opened.",
   SA_PARL, add={"South Africa": 0}, reg=True, pl=["saps_fsl"], ex=["sa_backlog"]),
  st("1989-2025", "United States", USA, 3.0, "Regional Example: How Often It Shows Up in Wrongful Convictions",
   "Regional Example: The United States keeps a public register of people who were convicted and later cleared. It lists more than 3,800 of them since 1989, who together spent more than 36,000 years in prison. Among the 375 people cleared by DNA testing, false or misleading forensic evidence had helped to convict about half. In murder cases that were overturned, it appeared in about one in four.<br><br>The share is rising. False or misleading forensic evidence was a factor in 29 per cent of the cases overturned in 2024 and 40 per cent in 2025.<br><br>These numbers count only the convictions that someone managed to reopen. They are the cases where a sample survived, a lawyer took the case and a court agreed to look. And for each innocent person convicted of a killing, the person who did it was not.",
   NRE_DNA, add={"United States": 0}, reg=True, pl=["nre", "innocence"], ex=["exon"]),
 ])

# ================================================================== PART 5 · THE WHOLE CHAIN
flow(id="chain", part=4, scope="world",
 title="The Whole Chain",
 kick="Every link between a death and a conviction, in one view.",
 sum="Put the links back together. One child in three under five has no birth record, and about half of the world's deaths are never registered with a cause of death. Where one is written down it is often too vague to use, so that by the arithmetic on this map between 69 and 89 per cent of all deaths, roughly %(wlow)s to %(whigh)s million people a year, leave no usable record of why they died. Tens of thousands of bodies are never identified, and hundreds of thousands of missing people are never counted as dead. For the killings that do reach the record, there are four convictions for every ten victims. Most of the world has almost no doctors trained to examine the dead, and where such doctors exist, fewer bodies are opened each year. The examiner often works for or with the police, and deaths at the hands of police are certified as illness or accident. The person who signs the certificate may be an elected official with no medical training, or one who earns money from the answer. The laboratories mostly answer to police and prosecutors, relied for decades on methods that had never been tested, and have let single analysts falsify results in tens of thousands of cases. At every one of these points, the people who decide how a death is recorded are close to the people who gain when it is recorded as natural causes.",
 bridge="",
 out="",
 rec="",
 roles=[],
 src=[{"t": "Sources for each figure are given on the slide where it first appears.", "u": WHO_CRVS}],
 steps=[])
