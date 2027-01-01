# -*- coding: utf-8 -*-
# Standard Procedure: shared helpers, places and source links. Every figure in the story is tied to the link in "src".
# %(...)s values are counted from the data by build.py.
WORLD = [15, 18]; USA = [-97, 39]; WASH = [-77.0365, 38.8977]; NYC = [-74.006, 40.7128]; CHICAGO = [-87.6298, 41.8781]; LA = [-118.2437, 34.0522]
BALTIMORE = [-76.6122, 39.2904]; HOUSTON = [-95.3698, 29.7604]; ATLANTA = [-84.388, 33.749]; LOUISVILLE = [-85.7585, 38.2527]; FERGUSON = [-90.3054, 38.7442]
BROOKSIDE = [-86.9167, 33.6382]; WALDO = [-82.1673, 29.7897]; TULIA = [-101.7585, 34.5359]; NCHARLESTON = [-79.9748, 32.8546]; OKC = [-97.5164, 35.4676]
BOSTON = [-71.0589, 42.3601]; SANJUAN = [-66.1057, 18.4655]; CAMDEN = [-75.1196, 39.9259]; MIAMI = [-80.1918, 25.7617]
LONDON = [-0.1276, 51.5072]; SHEFFIELD = [-1.4701, 53.3811]; BIRMINGHAM = [-1.8904, 52.4862]; MOSCOW = [37.6173, 55.7558]; LYON = [4.8357, 45.764]
MEXICO = [-99.1332, 19.4326]; IGUALA = [-99.5398, 18.3449]; RIO = [-43.1729, -22.9068]; TEGUCIGALPA = [-87.2068, 14.0723]
ABUJA = [7.4914, 9.0579]; LAGOS = [3.3792, 6.5244]; MARIKANA = [27.4795, -25.6996]; PRETORIA = [28.1881, -25.7461]; CAPETOWN = [18.4241, -33.9249]; ALGIERS = [3.0588, 36.7538]
DELHI = [77.209, 28.6139]; DHAKA = [90.4125, 23.8103]; KARACHI = [67.0011, 24.8607]; MANILA = [120.9842, 14.5995]; CALOOCAN = [120.9668, 14.6507]; JAKARTA = [106.8456, -6.2088]
BANGKOK = [100.5018, 13.7563]; NAKHON = [100.1372, 15.7047]; BEIJING = [116.4074, 39.9042]; MELBOURNE = [144.9631, -37.8136]; BRISBANE = [153.0251, -27.4698]; SYDNEY = [151.2093, -33.8688]
AFRICA = [18, 4]; EUROPE = [8, 50]; SASIA = [84, 22]; SEASIA = [112, 8]; LATAM = [-72, -8]

FLOWS = []
def flow(**k): FLOWS.append(k)
def st(y, p, ll, z, cap, t, src, add=None, arcs=None, an=None, pins=None, pl=None, ex=None, reg=False, w=0, data=None, note=None, pts=0, fn=None):
    return dict(fn=fn or [], pts=pts, y=y, p=p, ll=ll, z=z, cap=cap, t=t, src=src, add=add or {}, arcs=arcs or [], an=an or [], pins=pins or [], pl=pl or [], ex=ex or [], reg=reg, w=w, data=data, note=note)
D = lambda k: {"k": k, "only": None}
NAMED = ["Named in this slide"]

# ---------------------------------------------------------------- sources
WP = "https://en.wikipedia.org/wiki/"
ROMMEL = "https://search.worldcat.org/search?q=bn%3A1559501014"
WP_WARREN = WP + "Warren_v._District_of_Columbia"; WP_CASTLE = WP + "Castle_Rock_v._Gonzales"
PEW = "https://www.pewresearch.org/short-reads/2020/11/20/facts-about-crime-in-the-u-s/"
TI13 = "https://www.transparency.org/en/press/bribe-paying-still-very-high-worldwide-but-people-ready-to-fight-back"
AB112 = "https://www.afrobarometer.org/wp-content/uploads/2026/12/PP112-PAP20-Corruption-and-its-implications-in-Africa-Afrobarometer-2dec26.pdf"
GCB_ASIA = "https://images.transparencycdn.org/images/GCB_Asia_2020_Report.pdf"
GCB_LAC = "https://images.transparencycdn.org/images/2019_GCB_LatinAmerica_Caribbean_Full_Report.pdf"
GCB_EU = "https://images.transparencycdn.org/images/TI_GCB_EU_2021_web_2021-06-14-151758.pdf"
GCB_MENA = "https://images.transparencycdn.org/images/2019_GCB_MENA_Report_EN.pdf"
GCB_ECA = "https://images.transparencycdn.org/images/2016_GCB_ECA_EN.pdf"
WJP = "https://worldjusticeproject.org/rule-of-law-index/"
IJ4 = "https://ij.org/press-release/civil-forfeiture-keeps-raking-in-billions-of-dollars-with-few-property-owners-getting-their-day-in-court/"
IJ3 = "https://ij.org/press-release/new-report-finds-civil-forfeiture-rakes-in-billions-each-year-does-not-fight-crime-2/"
WP_FORF = WP + "Civil_forfeiture_in_the_United_States"
FERG = "https://www.justice.gov/sites/default/files/opa/press-releases/attachments/2015/03/04/ferguson_police_department_report.pdf"
AL_BROOK = "https://www.al.com/news/2022/01/police-in-this-tiny-alabama-town-suck-drivers-into-legal-black-hole.html"; WP_BROOK = WP + "Brookside,_Alabama"
WP_WALDO = WP + "Waldo,_Florida"; WP_QUOTA = WP + "Ticket_quota"
STINSON = "https://www.bgsu.edu/health-and-human-services/programs/department-of-human-services/criminal-justice/police-integrity-lost.html"
STINSON7 = "https://www.bgsu.edu/health-and-human-services/programs/department-of-human-services/criminal-justice/police-integrity-lost/1-sheet-research-briefs/police-integrity-lost--introducing-a-study-of-law-enforcement-of.html"
STINSON9 = "https://www.bgsu.edu/health-and-human-services/programs/department-of-human-services/criminal-justice/police-integrity-lost/1-sheet-research-briefs/on-duty-shootings--police-officers-charged-with-murder-or-mansla.html"
POLCRIME = "https://policecrime.bgsu.edu/Home/Methods"
NRE = "https://www.law.umich.edu/special/exoneration/Documents/Government_Misconduct_and_Convicting_the_Innocent.pdf"
NYT_TEST = "https://www.nytimes.com/2018/03/18/nyregion/testilying-police-perjury-new-york.html"; WP_PERJ = WP + "Police_perjury"
MOLLEN = "https://web.archive.org/web/20110721230958/http://www.parc.info/client_files/Special%20Reports/4%20-%20Mollen%20Commission%20-%20NYPD.pdf"; WP_MOLLEN = WP + "Mollen_Commission"
WP_JOHNSTON = WP + "Killing_of_Kathryn_Johnston"; WP_TAYLOR = WP + "Killing_of_Breonna_Taylor"
NBC_GOINES = "https://www.nbcnews.com/news/us-news/former-houston-officer-found-guilty-murder-deaths-couple-drug-raid-rcna172748"
CBS_GOINES = "https://www.cbsnews.com/texas/news/69-people-may-have-been-convicted-on-false-evidence-ex-houston-officer-gerald-goines-prosecutors-say/"
PROPUB = "https://www.propublica.org/article/common-roadside-drug-test-routinely-produces-false-positives"
WP_PARALLEL = WP + "Parallel_construction"
PBS_RAMP = "https://www.pbs.org/wgbh/pages/frontline/shows/lapd/scandal/cron.html"; WP_RAMP = WP + "Rampart_scandal"
TSHA_TULIA = "https://www.tshaonline.org/handbook/entries/tulia-drug-bust-of-1999"; WP_TULIA = WP + "1999_Tulia_drug_arrests"
WP_SCOTT = WP + "Killing_of_Walter_Scott"; WP_MARIKANA = WP + "Marikana_massacre"; WP_KIAN = WP + "Death_of_Kian_delos_Santos"; WP_PDW = WP + "Philippine_drug_war"
NYT_SCAR = "https://www.nytimes.com/2023/11/20/nyregion/louis-scarcella-nypd-settlements.html"; WP_SCAR = WP + "Louis_N._Scarcella"
GUARD_BURGE = "https://www.theguardian.com/news/2019/mar/08/chicago-reparations-won-police-torture-school-curriculum"; WP_BURGE = WP + "Jon_Burge"
GUARD_HOMAN = "https://www.theguardian.com/us-news/2015/oct/19/homan-square-chicago-police-disappeared-thousands"
AMNESTY_SARS = "https://www.amnesty.org/en/latest/news/2020/06/nigeria-horrific-reign-of-impunity-by-sars-makes-mockery-of-anti-torture-law/"; WP_SARS = WP + "Special_Anti-Robbery_Squad"
WP_WMSCS = WP + "West_Midlands_Serious_Crime_Squad"; WP_THITISAN = WP + "Thitisan_Utthanaphon"
NCRB = "https://www.deccanherald.com/amp/story/india/1888-custodial-deaths-in-20-years-26-cops-convicted-ncrb-data-1051338.html"
BBC_HMIC = "https://www.bbc.com/news/uk-30081682"; LAT_LAPD = "https://www.latimes.com/local/la-me-crimestats-lapd-20140810-story.html"; WP_SCHOOL = WP + "Adrian_Schoolcraft"
WP_HILLS = WP + "Hillsborough_disaster"; LANCET_POL = "https://pmc.ncbi.nlm.nih.gov/articles/PMC8485022"; FE = "https://fatalencounters.org/"
WP_POL = WP + "List_of_countries_with_annual_rates_and_counts_for_killings_by_law_enforcement_officers"
WP_ENC = WP + "Encounter_killings_by_police"; WP_RAB = WP + "Rapid_Action_Battalion"
AP_SEX = "https://www.timesfreepress.com/news/2015/nov/01/ap-hundreds-officers-lose-licenses-over-sex-m/"
WP_HOLTZ = WP + "Daniel_Holtzclaw"; WP_COUZENS = WP + "Wayne_Couzens"; WP_CARRICK = WP + "David_Carrick_(police_officer)"
AP_DB = "https://www.cbsnews.com/baltimore/news/across-us-police-officers-abuse-confidential-databases"
EFF_DB = "https://www.eff.org/deeplinks/2016/09/police-around-country-regularly-abuse-law-enforcement-databases"
WP_UPI = WP + "Undercover_Policing_Inquiry"; WP_GOBBO = WP + "Nicola_Gobbo"; WP_CONNOLLY = WP + "John_Connolly_(FBI)"
HRW_STING = "https://www.hrw.org/report/2014/07/21/illusion-justice/human-rights-abuses-us-terrorism-prosecutions"
GITOC = "https://ocindex.net/"; WP_IGUALA = WP + "Iguala_mass_kidnapping"; RAND_LASD = "https://www.rand.org/pubs/research_reports/RRA616-1.html"
WP_MENG = WP + "Meng_Hongwei"; WP_SUN = WP + "Sun_Lijun"; WP_SELEBI = WP + "Jackie_Selebi"; WP_GARCIA = WP + "Genaro_Garc%C3%ADa_Luna"
WP_LEWIS = WP + "Terry_Lewis_(police_officer)"; WP_KERIK = WP + "Bernard_Kerik"; WP_BACA = WP + "Lee_Baca"; WP_FITZ = WP + "Fitzgerald_Inquiry"
WP_WOOD = WP + "Wood_Royal_Commission"; WP_TIBERIUS = WP + "Operation_Tiberius"; WP_MORGAN = WP + "Murder_of_Daniel_Morgan"; WP_SAMBO = WP + "Ferdy_Sambo"
NIJ_CODE = "https://www.ojp.gov/txtfiles1/nij/181312.txt"; BJS_FORCE = "https://bjs.ojp.gov/content/pub/pdf/ccpuf.pdf"
WAPO_FIRED = "https://www.adn.com/nation-world/2017/08/03/fired-and-rehired-hundreds-of-officers-fired-for-misconduct-returned-to-policing/"
YALE_WANDER = "https://www.yalelawjournal.org/article/the-wandering-officer"; SCHWARTZ = "https://escholarship.org/uc/item/8t1934f6"
WAPO_SETTLE = "https://awards.journalists.org/entries/police-misconduct/"; PS538 = "https://github.com/fivethirtyeight/police-settlements"

# ---------------------------------------------------------------- added 26 December 2026
MICHAEL = WP + "Michael_v_Chief_Constable_of_South_Wales_Police"; OSMAN = WP + "Osman_v_United_Kingdom"
JANEDOE = "https://www.leaf.ca/case_summary/jane-doe-v-metropolitan-toronto-commissioners-of-police-1998/"
CARMICHELE = WP + "Carmichele_v_Minister_of_Safety_and_Security"
COTTON = "https://www.corteidh.or.cr/docs/casos/articulos/seriec_205_ing.pdf"; WP_IACHR = WP + "Inter-American_Court_of_Human_Rights"
GSH = "https://www.unodc.org/unodc/en/data-and-analysis/global-study-on-homicide.html"
EW_OUT = "https://www.gov.uk/government/statistics/crime-outcomes-in-england-and-wales-2022-to-2023/crime-outcomes-in-england-and-wales-2022-to-2023"
ENVIPE = "https://www.inegi.org.mx/contenidos/programas/envipe/2025/doc/envipe2025_presentacion_nacional.pdf"
JP_WP = "https://hakusyo1.moj.go.jp/en/60/nfm/n_60_2_1_4_2_0.html"
GOVERNING = "https://www.governing.com/topics/finance/gov-addicted-to-fines.html"
NRE_GROUP = "https://www.law.umich.edu/special/exoneration/Documents/Group_Exonerations_and_Race.pdf"
NRE_RACE22 = "https://michigan.law.umich.edu/news/national-registry-exonerations-report-highlights-racial-disparity-wrongful-convictions"
HRW_LICENSE = "https://www.hrw.org/report/2017/03/02/license-kill/philippine-police-killings-dutertes-war-drugs"
WP_DANZIGER = WP + "Danziger_Bridge_shootings"

# footnotes: n(1) is the marker in the text, notes(...) the lines at the foot of the slide
HB = "Bart Rommel, Dirty Tricks Cops Use (And Why They Use Them), Loompanics Unlimited, 1993, a handbook written for police officers"
def n(i): return "[" + str(i) + "]"
HBSRC = {"t": "Bart Rommel, Dirty Tricks Cops Use (And Why They Use Them), Loompanics Unlimited, 1993", "u": ROMMEL}

# round 4: books supplied by the author of the map, and the forfeiture case
IJ_TAKEN = "https://ij.org/?p=37396"; US124 = "https://caselaw.findlaw.com/us-8th-circuit/1026030.html"; NPR_124 = "https://www.npr.org/2006/08/22/5691887/uncle-sam-keeps-grip-on-mans-seized-124k"
NPR_ENTREKIN = "https://www.kpbs.org/news/2018/03/14/alabama-sheriff-legally-took-750000-meant-to-feed"; EJI_SHERIFF = "https://eji.org/news/outgoing-alabama-sheriffs-wasted-money-and-destroyed-public-property-to-hamper-successors/"
BK_FRIEDMAN = "https://search.worldcat.org/search?q=ti%3AUnwarranted+au%3AFriedman"; BK_LIPPERT = "https://search.worldcat.org/search?q=ti%3APolice+Funding+Dark+Money+and+the+Greedy+Institution"
BK_ECOCIDE = "https://search.worldcat.org/search?q=ti%3AEnforcing+Ecocide"; BK_ASWELL = "https://search.worldcat.org/search?q=ti%3AAmerica%27s+Rogue+Sheriffs"
BK_KAPPELER = "https://search.worldcat.org/search?q=ti%3AForces+of+Deviance+au%3AKappeler"; BK_DENMOU = "https://search.worldcat.org/search?q=ti%3APolice+entre+Discipline+et+Dictature"
BK_MCKETTA = "https://archive.org/details/policepoliticsco0000mcke"; BK_NEWTON = "https://search.worldcat.org/search?q=ti%3AKiller+Cops+au%3ANewton"
FN_FRIEDMAN = "Barry Friedman, Unwarranted: Policing Without Permission, Farrar, Straus and Giroux, 2017"
FN_LIPPERT = "Randy K. Lippert and Kevin Walby, Police Funding, Dark Money, and the Greedy Institution, Routledge, 2022"
FN_ECOCIDE = "Alexander Dunlap and Andrea Brock (editors), Enforcing Ecocide: Power, Policing and Planetary Militarization, Palgrave Macmillan, 2022"
FN_ASWELL = "Tom Aswell, America's Rogue Sheriffs: A Culture of Corruption, 2023"
FN_KAPPELER = "Victor E. Kappeler, Richard D. Sluder and Geoffrey P. Alpert, Forces of Deviance: Understanding the Dark Side of Policing, 2nd edition, Waveland Press, 1998, pages 163 to 164"
FN_DENMOU = "D\u00e9-n'mou, Police: entre Discipline et Dictature, published by the author in C\u00f4te d'Ivoire, 2021"
FBI_GUERRA = "https://www.fbi.gov/sanantonio/press-releases/2009/sa082709.htm/"; FOX_STARR = "https://www.foxnews.com/story/texas-sheriff-indicted-in-large-scale-cocaine-marijuana-operation"; TAMU_PARKER = "https://newspaper.library.tamu.edu/lccn/sn86088544/1983-04-11/ed-1/seq-6"
EJI_BARTLETT = "https://eji.org/news/morgan-county-alabama-sheriff-jailed-for-starving-prisoners/"; DOJ_GREEN = "https://www.justice.gov/archives/opa/pr/former-sheriff-philadelphia-sentenced-prison"
# round 5: structure part, custody fees, arrest-rate comparison
INTERPOL_WHAT = "https://www.interpol.int/en/Who-we-are/What-is-INTERPOL"; INTERPOL_OVER = "https://www.interpol.int/About-INTERPOL/Overview"; FT_INTERPOL = "https://www.fairtrials.org/articles/information-and-toolkits/faqs-about-interpol/"
WP_POLNUM = WP + "List_of_countries_and_dependencies_by_number_of_police_officers"; WP_RIC = WP + "Royal_Irish_Constabulary"; HI_RIC = "https://www.historyireland.com/?p=30059"
IHS_RIC = "https://www.cambridge.org/core/journals/irish-historical-studies/article/irish-policeman-and-the-empire-influencing-the-policing-of-the-british-empirecommonwealth/1F8170224AAF21B3286FEF3684F4B46A"
WP_PA1861 = WP + "Police_Act,_1861"; CHRI_1861 = "https://www.humanrightsinitiative.org/programs/aj/police/papers/advocacy_paper_police_act_1861.pdf"; WP_SLAVEPATROL = WP + "Slave_patrol"
BJS_CSLLEA = "https://bjs.ojp.gov/library/publications/census-state-and-local-law-enforcement-agencies-2018-statistical-tables"
PULITZER_SEC = "https://pulitzercenter.org/stories/industry-inequality-why-world-obsessed-private-security"; SECTODAY = "https://securitytoday.com/Articles/2017/09/07/Private-Security.aspx"
BRENNAN_PTS = "https://www.brennancenter.org/our-work/analysis-opinion/americas-dystopian-incarceration-system-pay-stay-behind-bars"; AXIOS_PTS = "https://www.axios.com/2025/07/12/exclusive-states-inmates-pay-own-incarceration"; NPR_PTS = "https://www.npr.org/transcripts/1084452251"
PLN_STINSON = "https://prisonlegalnews.org/news/publications/police-integrity-lost-study-law-enforcement-officers-arrested-stinson-et-al-2016"; FBI_ARR18 = "https://ucr.fbi.gov/crime-in-the-u.s/2018/crime-in-the-u.s.-2018/topic-pages/persons-arrested.pdf/at_download/file"

# 1 January 2027
GOV_STATES = "https://governing.com/gov-data/other/local-governments-high-fine-revenues-by-state.html"
FLOYD_OP = "https://law.justia.com/cases/federal/district-courts/new-york/nysdce/1:2008cv01034/320470/373"
ABA_STOP = "https://abajournal.com/magazine/article/has_stop_and_frisk_been_stopped"
VDEM_DS = "https://www.v-dem.net/data/the-v-dem-dataset/"
FNLINK = [("Dirty Tricks Cops Use", [ROMMEL, "Library record"]), ("Unwarranted", [BK_FRIEDMAN, "Library record"]), ("Dark Money", [BK_LIPPERT, "Library record"]), ("Rogue Sheriffs", [BK_ASWELL, "Library record"]),
          ("Forces of Deviance", [BK_KAPPELER, "Library record"]), ("Discipline et Dictature", [BK_DENMOU, "Library record"]), ("Floyd v. City", [FLOYD_OP, "Opinion"]), ("ABA Journal", [ABA_STOP, "Article"])]
