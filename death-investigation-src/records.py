# -*- coding: utf-8 -*-
# Documented records: the evidence the story rests on. One source each. Each is placed at the body that published it or the place it concerns.
from story import *
R = {}
def r(k, n, c, lat, lng, y, status, d, inside, cite, url, org=""):
    R[k] = dict(n=n, c=c, lat=lat, lng=lng, y=y, status=status, d=d, inside=inside, cite=cite, url=url, org=org, who="")

r("cod_gap", "Two thirds of deaths are never registered, by the WHO's estimate", "Switzerland", 46.2327, 6.1342, 2017, "official",
  "The World Health Organization's page on civil registration says it is estimated that two thirds of deaths are never registered. Its Global Health Observatory puts the completeness of cause-of-death data at 48 per cent for the world in 2017: 6 per cent in its African region, 10 in South-East Asia, 32 in the Eastern Mediterranean, 64 in the Western Pacific, 94 in the Americas and 97 in Europe. The World Bank publishes the same series by country, with a world figure of 67 per cent for 2015.",
  "The three published world figures do not agree, and the regions with the most deaths have the least data.",
  "World Health Organization, Civil registration and vital statistics", WHO_CRVS, "who")
r("birth_gap", "One child in three under five has no birth record", "United States", 33.7990, -84.3280, 2015, "study",
  "A Lancet series on civil registration reported that one in three children under five worldwide had never had their birth registered. The earlier series in the same journal called the failure to count births and deaths a scandal of invisibility.",
  "A person with no birth record can disappear without a death record.",
  "The Lancet, Civil registration and vital statistics: progress in the data revolution for counting and accountability (copy held by the US CDC)", LANCET_CRVS)
r("garbage", "Unusable entries on 7 to 66 per cent of death records in twenty countries", "Australia", -37.7983, 144.9610, 2020, "study",
  "A study of twenty national datasets from the WHO Mortality Database measured the share of deaths given an entry that is not a valid underlying cause of death or is too vague to use. It ranged from 7 per cent in Finland to 66 per cent, with Japan at 36 and France at 34.",
  "A rich country with complete registration can still record a third of its deaths with an entry that says nothing about why the person died.",
  "Mikkelsen and others, Are cause of death data fit for purpose? (PLOS ONE, 2020)", PLOS_GARB)
r("convict", "Four people convicted for every ten homicide victims", "Austria", 48.2360, 16.4180, 2023, "official",
  "Data from 82 countries for 2021 show four people convicted for every ten victims of intentional homicide. The figure was about eight in Europe, about six in Asia and fewer than two in the Americas. An earlier edition found convictions falling from 47 to 39 per 100 homicides between 2007 and 2016 in 43 countries.",
  "Most recorded killings do not end in a conviction, and the share is falling.",
  "UNODC, Global Study on Homicide 2023", GSH_FULL, "unodc")
r("pathcount", "108,000 pathologists in 162 countries, two thirds of them in ten", "United States", 41.8700, -87.6700, 2022, "study",
  "The first global count of the pathologist workforce found 12.5 pathologists per million people worldwide: 48.8 in North America, 26.1 in Europe, 17 in South America, 6.8 in Asia and under 4 in Africa. Ten countries held two thirds of the total. A separate survey of 40 sub-Saharan African countries found six with no pathologist at all.",
  "Most of the world has almost no doctors trained to examine the dead.",
  "Evaluation of the global supply of pathologists (2022)", PATH)
r("unsr", "UN report: death examination is often not independent of the police", "Switzerland", 46.2206, 6.1404, 2022, "official",
  "The Special Rapporteur on extrajudicial, summary or arbitrary executions reported to the Human Rights Council that death examination systems are often not independent, including where they are part of police or security forces; that police usually decide whether a death is suspicious; that doctors without forensic training may be appointed to forensic posts; and that certification and accreditation exist in only a few jurisdictions. It recorded one fully qualified forensic doctor in Zambia.",
  "The force most likely to be accused in a death in custody often controls whether the death is examined.",
  "Report of the Special Rapporteur on extrajudicial, summary or arbitrary executions, Human Rights Council, 50th session (2022)", UNSR, "ohchr")
r("usautopsy", "American autopsy rate fell from 19.1 to 7.4 per cent", "United States", 42.10, -87.78, 2020, "official",
  "Federal figures reported by the College of American Pathologists show an autopsy after 19.1 per cent of deaths in the United States in 1972 and 7.4 per cent in 2020.",
  "Fewer than one American death in thirteen is checked by opening the body.",
  "College of American Pathologists, CDC: autopsy rates reached new low in 2020", CAP, "cap")
r("fortun", "Death certificates gave natural causes for people who had been shot", "Philippines", 14.578, 120.985, 2022, "reported",
  "The forensic pathologist Raquel Fortun examined the exhumed remains of 46 people killed in the Philippine anti-drug campaign. At least 32 had died of gunshot wounds. Seven death certificates gave an illness such as pneumonia, sepsis or a heart attack as the cause of death. Reuters later reported at least 15 such certificates.",
  "The certificates were found to be false only because the bodies were dug up.",
  "Rappler, Doctors 'doctored' death certificates in drug war, says Fortun (12 April 2022)", RAPPLER, "upm")
r("lancetpol", "Death certificates missed 55.5 per cent of police killings", "United States", 47.6553, -122.3035, 2021, "study",
  "A study in The Lancet estimated 30,800 deaths from police violence in the United States from 1980 to 2018, which is 17,100 more than the national death certificate system recorded. The system did not report 55.5 per cent of them.",
  "The official record of police killings held fewer than half of them.",
  "GBD 2019 Police Violence US Subnational Collaborators, The Lancet (2021)", LANCET_POL, "ihme")
r("maryland", "Maryland audit: 36 deaths in custody should have been ruled homicides", "United States", 39.2866, -76.6290, 2025, "inquiry",
  "An audit ordered by the state reviewed about 1,300 deaths in custody from 2003 to 2019 and examined closely 87 involving restraint. The reviewers disagreed with the original ruling in 44 of them, and in 36 all three independent reviewers concluded the death should have been classed as a homicide. Excited delirium had been cited in about half of the restraint deaths.",
  "A state medical examiner's office recorded deaths under police restraint as accidents, natural deaths or undetermined.",
  "Maryland Matters, 16 May 2025", MD1, "md_ocme")
r("omalu", "Two pathologists resigned over pressure from a sheriff-coroner", "United States", 37.884, -121.271, 2017, "reported",
  "In December 2017 the forensic pathologist Bennet Omalu and a colleague resigned from San Joaquin County, California, saying the sheriff-coroner had pressed them to reclassify deaths involving officers. California lets the sheriff hold the office of coroner, and 48 of its 58 counties combine the two.",
  "The elected head of the police force had the final word on deaths in its custody.",
  "NPR, In California, critics say sheriff-coroner gig is a conflict of interest (2018)", NPR_SC, "sj_sheriff")
r("coroner36", "A third of Americans live where the death examiner needs little or no training", "United States", 38.893, -77.048, 2003, "official",
  "A workshop report for the Institute of Medicine described the coroner as an elected or appointed official who often is not required to be a physician or to have medical training, and cited a finding that about 36 per cent of the American population lives where minimal or no special training is required of those responsible for death investigations.",
  "The official who rules a death natural or a homicide often does not have to be a doctor.",
  "Institute of Medicine, Medicolegal Death Investigation System: Workshop Summary (2003)", IOM03, "nas")
r("mt_ag", "A state law officer had to rule on coroners who own mortuaries", "United States", 46.5891, -112.0391, 1974, "filing",
  "An opinion of the Attorney General of Montana dated 25 July 1974 held that a coroner who is a licensed funeral director may not assign coroner cases to a mortuary in which he has an interest, and may be liable for official misconduct if he knowingly does. It held that a coroner who is a licensed mortician is not barred from doing the same, because a mortician's services count as professional.",
  "The conflict between the two jobs is common enough to need a legal ruling.",
  "Attorney General of Montana, opinion, volume 35, number 92", MT_AG)
r("shipman", "A family doctor killed about 250 patients and certified the deaths himself", "United Kingdom", 53.45, -2.08, 2003, "inquiry",
  "The Shipman Inquiry found that Harold Shipman had killed at least 215 of his patients, and concluded in the end that the total was about 250. Its third report found that the arrangements for death registration, cremation certification and coroners' investigation in England and Wales had failed to protect the public.",
  "A system that relied on one doctor's word had no way to catch a doctor who lied.",
  "The Shipman Inquiry, Third Report: Death Certification and the Investigation of Deaths by Coroners (2003)", SHIP3, "shipman")
r("bts", "A tissue firm took parts from bodies awaiting cremation", "United States", 40.71, -74.0, 2006, "filing",
  "Prosecutors in New York charged the head of Biomedical Tissue Services and others with taking bone and tissue from bodies in funeral homes without consent, forging consent forms and selling the parts. Their statement said one body can yield as much as 250,000 dollars on the open market.",
  "The people trusted to handle the dead were paid for access to them.",
  "New York City Department of Investigation, press release, 18 October 2006", NYC_DOI)
r("nas2009", "No forensic method except DNA had been rigorously validated", "United States", 38.8935, -77.0475, 2009, "official",
  "The National Academy of Sciences concluded that, with the exception of nuclear DNA analysis, no forensic method had been rigorously shown to demonstrate a connection between evidence and a specific individual or source with a high degree of certainty. It recommended removing public forensic laboratories from the control of law enforcement.",
  "Methods used in court for decades had never been tested.",
  "National Academy of Sciences, Strengthening Forensic Science in the United States: A Path Forward (2009), executive summary", NAS_SUM, "nas")
r("pcast", "Bite-mark comparison does not meet scientific standards", "United States", 38.8977, -77.0365, 2016, "official",
  "The President's Council of Advisors on Science and Technology found that bite-mark analysis does not meet the scientific standards for foundational validity and is far from meeting them, and that firearms analysis fell short because only one appropriately designed study existed.",
  "Two methods long used in murder trials failed the first scientific test applied to them.",
  "PCAST, Forensic Science in Criminal Courts: Ensuring Scientific Validity of Feature-Comparison Methods (2016)", PCAST, "pcast")
r("hair", "FBI hair examiners erred in 257 of 268 trials reviewed", "United States", 38.522, -77.318, 2015, "official",
  "The FBI reported that in the 268 cases reviewed in which its examiners' hair comparison testimony was used against a defendant at trial, erroneous statements were made in 257, or 96 per cent. Twenty-six of 28 examiners had given such testimony or reports.",
  "Nearly every trial reviewed contained testimony that went beyond the science.",
  "FBI press release, 20 April 2015", FBI_HAIR, "fbi_lab")
r("dookhan", "21,587 cases dismissed in one court order", "United States", 42.300, -71.103, 2017, "filing",
  "The Massachusetts Supreme Judicial Court dismissed 21,587 drug cases on 19 April 2017 because of the chemist Annie Dookhan, who had reported results for samples she had not tested. She had claimed three times the output of her colleagues from her first year.",
  "One analyst's signature sat on more than twenty thousand convictions.",
  "Equal Justice Initiative, Over 20,000 drug cases dismissed due to lab chemist fraud", EJI_DOOK, "hinton")
r("farak", "More than 24,000 convictions dismissed over a second chemist", "United States", 42.39, -72.53, 2019, "filing",
  "A court-appointed special master reported in 2019 that more than 24,000 convictions in 16,449 cases tied to the chemist Sonja Farak had been dismissed. With the Dookhan cases, more than 61,000 drug charges were dismissed in Massachusetts.",
  "The second case in one state was as large as the first.",
  "ACLU of Massachusetts, Report shows more than 24,000 wrongful convictions dismissed in drug lab scandal", ACLUM, "amherst")
r("queensland", "Queensland DNA laboratory: cases affected cannot be quantified", "Australia", -27.553, 153.045, 2022, "inquiry",
  "A commission of inquiry found that the state forensic laboratory had failed to test DNA samples properly for years because of grave maladministration involving dishonesty, after a 2018 decision to report samples below a threshold as having insufficient DNA. It said the number of criminal cases affected cannot be quantified.",
  "Evidence that existed was recorded as not existing.",
  "ABC News, Queensland's forensic DNA lab inquiry findings (13 December 2022)", ABC_Q, "qld_fss")
r("randox", "More than 10,000 cases in doubt at one British laboratory", "United Kingdom", 53.48, -2.24, 2017, "reported",
  "After a data anomaly was reported in 2017, police examined alleged manipulation of toxicology results at Randox Testing Services in Manchester. More than 10,000 cases across 42 police forces were potentially affected.",
  "One private laboratory's results ran through cases in most of the police forces of England and Wales.",
  "Chemistry World, Misconduct scandal hits UK forensics lab", CW_RANDOX, "randox")
r("motherisk", "Unreliable hair tests used in up to 16,000 child protection cases", "Canada", 43.657, -79.387, 2015, "inquiry",
  "An independent review by Justice Susan Lang concluded that the Motherisk laboratory's hair tests for drugs and alcohol from 2005 to 2015 were inadequate and unreliable for use in child protection and criminal proceedings. The results had been used in as many as 16,000 child protection cases.",
  "A hospital laboratory's results were treated as forensic evidence without meeting forensic standards.",
  "Government of Ontario, Report of the Motherisk Commission", MOTHERISK, "motherisk")
r("sa_backlog", "South Africa's DNA backlog passed 140,000 cases again", "South Africa", -25.7479, 28.2293, 2025, "official",
  "The chair of Parliament's Portfolio Committee on Police reported in March 2025 that the police DNA backlog had again exceeded 140,000 cases. It had peaked above 300,000 in 2021.",
  "Evidence that is never tested produces no result that can later be shown to be wrong.",
  "Parliament of South Africa, media statement (2025)", SA_PARL, "saps_fsl")
r("exon", "False or misleading forensic evidence in half of DNA exonerations", "United States", 42.72, -84.47, 2025, "study",
  "Of 375 DNA exonerations in the United States, false or misleading forensic evidence contributed to about half. It was a factor in 29 per cent of all exonerations recorded for 2024 and 40 per cent for 2025.",
  "These are only the convictions that someone managed to reopen.",
  "National Registry of Exonerations, The contribution of forensic and expert evidence to DNA exoneration cases", NRE_DNA, "nre")
r("mmp", "Two thirds of the dead on migration routes were never identified", "Germany", 52.5065, 13.3900, 2024, "official",
  "The Missing Migrants Project's ten-year review found that more than two thirds of the people whose deaths it documented from 2014 to 2023 were unidentified. No government publishes its own figures on migrant deaths.",
  "A body with no name has no family to ask what happened.",
  "IOM, A decade of documenting migrant deaths (2024)", MMP10, "mmp")
r("mexico", "Mexico: from 178 unidentified bodies to about 70,000", "Mexico", 19.4326, -99.1332, 2026, "reported",
  "Mexico's forensic system held 178 unidentified bodies in 2006. By 2021 the figure was about 52,000 and the government acknowledged a forensic crisis. Reporting in November 2026 gave approximately 70,000.",
  "Each unidentified body is a death for which nobody has been asked to answer.",
  "Quinto Elemento Lab, Mexico: a nation overwhelmed by its dead", MX2, "cnb")
r("namus", "United States: 4,400 unidentified bodies a year", "United States", 38.8951, -77.0220, 2007, "official",
  "The federal missing and unidentified persons system estimates that 4,400 unidentified bodies are recovered each year in the United States and about 1,000 remain unidentified after a year. In 2007 the National Institute of Justice described more than 40,000 sets of unidentified remains as the nation's silent mass disaster.",
  "Without a name there is no starting point for a murder case.",
  "National Missing and Unidentified Persons System (NamUs), About", NAMUS)
r("icrc", "284,400 people registered as missing", "Switzerland", 46.2274, 6.1373, 2025, "official",
  "The number of people registered as missing with the Red Cross and Red Crescent rose from about 169,500 in 2019 to about 284,400 at the end of 2024, with more than 56,000 added in 2024.",
  "The register grew by nearly 70 per cent in five years.",
  "ICRC, Missing people registered increased 70 per cent in five years", ICRC, "icrc")
r("wgeid", "59,000 enforced disappearances sent to governments since 1980", "Switzerland", 46.2215, 6.1420, 2021, "official",
  "The UN Working Group on Enforced or Involuntary Disappearances has transmitted more than 59,000 cases to governments since 1980. In one earlier five-year period it had 43,250 cases under consideration in 88 states and clarified 254.",
  "Governments cleared up fewer than one in a hundred of the cases put to them.",
  "UN Working Group on Enforced or Involuntary Disappearances, annual report (2021)", WGEID, "ohchr")

r("crem", "Japan cremates 99.97 per cent of its dead", "United Kingdom", 51.27, 0.52, 2022, "official",
  "The Cremation Society's international table for 2022 gives cremation as a share of deaths: 99.97 per cent in Japan, 90.48 in South Korea, 86.82 in Denmark, 86.29 in the Czech Republic, 82.88 in Sweden, 79.83 in the British Isles and 58.97 in the United States. American funeral directors project 63.4 per cent for 2025 and 82.3 per cent by 2045.",
  "After a cremation the body cannot be examined again.",
  "The Cremation Society, International Statistics 2022", CREM)
r("tokitaizan", "Police ruled heart failure; the autopsy found a beating", "Japan", 35.38, 136.94, 2007, "reported",
  "A 17-year-old sumo trainee, Takashi Saito, died after practice in June 2007. Police ruled the death heart failure without an autopsy. His parents saw the battered body and demanded one, and it showed he had been beaten to death. His stablemaster, who had pressed for a quick cremation, and three wrestlers were arrested.",
  "The killing was found only because the parents stopped the cremation.",
  "The Japan Times, Autopsy report: too few deaths examined (17 March 2010)", TOKI)
r("hathras", "A victim's body cremated by the authorities at night", "India", 27.60, 78.05, 2020, "filing",
  "After a 19-year-old woman died following a gang rape in Hathras, Uttar Pradesh, the authorities cremated her body in the early hours of 30 September 2020 without handing it to her family or obtaining their consent. The Allahabad High Court held that this was, on its face, an infringement of the human rights of the victim and her family.",
  "The body was destroyed by the authorities before the family could see it.",
  "Bar and Bench, report of the Allahabad High Court order (October 2020)", HATHRAS)
r("fe", "31,496 deaths in police encounters, 2000 to 2021", "United States", 39.53, -119.81, 2021, "study",
  "Fatal Encounters is a public database, built from news reports and public records, of people who died during encounters with police in the United States from 2000 to 2021. Of the records with coordinates, 22,238 give gunshot as the highest level of force and 6,623 a vehicle. It includes deaths in pursuits and suicides during standoffs.",
  "It is one of the independent lists against which official death certificates have been checked.",
  "Fatal Encounters", FE)
r("psi990", "At least 990 deaths in custody went uncounted in one year", "United States", 38.8925, -77.0045, 2022, "inquiry",
  "A bipartisan Senate investigation with the Government Accountability Office found that the Department of Justice failed to identify at least 990 deaths in prisons, jails and arrests in fiscal year 2021, although a federal law requires them to be reported.",
  "The national count of deaths in custody was short by nearly a thousand in a single year.",
  "US Senate Permanent Subcommittee on Investigations, Uncounted Deaths in America's Prisons and Jails (2022)", PSI_REP, "psi")
r("india_cust", "1,888 deaths in police custody, 26 police convicted", "India", 28.61, 77.21, 2021, "official",
  "India's National Crime Records Bureau recorded 1,888 deaths in police custody from 2001 to 2020. Cases were registered against police in 893, 358 personnel were charge-sheeted and 26 were convicted.",
  "Fewer than two convictions followed for every hundred deaths.",
  "Deccan Herald, 1,888 custodial deaths in 20 years; 26 cops convicted: NCRB data", NCRB)
r("aus_cust", "At least 630 Indigenous deaths in custody since the royal commission", "Australia", -35.28, 149.13, 2026, "reported",
  "The Royal Commission into Aboriginal Deaths in Custody investigated 99 deaths and reported in 1991. At least 630 Indigenous people have died in custody in Australia since then.",
  "The count has grown more than sixfold since the inquiry that was meant to stop it.",
  "National Indigenous Times (15 April 2026)", AUS)
r("ice2025", "33 deaths in American immigration detention in 2025", "United States", 38.8840, -77.0170, 2026, "study",
  "Immigration and Customs Enforcement reported 33 deaths in its custody in 2025, up from 11 in 2024 and the most in over two decades.",
  "Deaths tripled in a year.",
  "KFF, Deaths and health care issues in ICE detention centers under the second Trump administration", KFF, "ice")
r("mdi", "Thirteen American states rely on county coroners", "United States", 33.7990, -84.3260, 2024, "official",
  "The Centers for Disease Control and Prevention lists the death investigation system of every state. Sixteen states and the District of Columbia have a centralized medical examiner, six have county or district medical examiners, thirteen have county coroners, and fifteen have a mixture.",
  "Who rules on a death depends on which state, and often which county, a person dies in.",
  "Centers for Disease Control and Prevention, State medical examiner and coroner organizations", COMEC, "cdc")
r("anab", "808 forensic accreditations, two of them in Africa", "United States", 43.0389, -87.9065, 2026, "official",
  "The public directory of the ANSI National Accreditation Board listed 808 active forensic accreditations on the build date: 655 in the United States, 97 in Mexico, 16 in Malaysia, 10 in Panama and 30 in the rest of the world, of which two are in Africa.",
  "Outside inspection of forensic laboratories is concentrated in a few countries.",
  "ANSI National Accreditation Board, Directory of accredited organizations", ANAB)
r("herzog", "A death under torture certified as suicide for 37 years", "Brazil", -23.55, -46.63, 2013, "filing",
  "Vladimir Herzog died in army custody in São Paulo on 25 October 1975. His death certificate gave hanging. The Inter-American Court's judgment records that the forensic doctor Harry Shibata testified he had signed the autopsy report without seeing the body, and that a federal judge found the report fabricated. The certificate was rectified in 2013.",
  "The forensic doctor signed for a body he had never seen.",
  "Inter-American Court of Human Rights, Herzog and others v. Brazil", HERZOG)
r("timol", "A 1972 suicide ruling replaced by a finding of murder in 2017", "South Africa", -26.20, 28.04, 2017, "filing",
  "Ahmed Timol died in police custody in Johannesburg in October 1971. A 1972 inquest ruled suicide. In October 2017 the Pretoria High Court found that he had been murdered by police and that the earlier finding was part of a cover-up. Seventy-two other political detainees died in custody between 1963 and 1990.",
  "The inquest system recorded a police killing as suicide.",
  "NPR, Four decades later, South African court rules that activist was murdered (2017)", TIMOL)
r("caesar", "Photographs of 6,786 people who died in Syrian government detention", "Syria", 33.51, 36.29, 2015, "study",
  "Human Rights Watch analysed 28,707 photographs smuggled out by a military defector and found they showed at least 6,786 people who died in detention or after transfer to a military hospital between May 2011 and August 2013. Of 19 victims it identified, families had received death certificates in two cases, both giving heart or respiratory failure.",
  "Deaths in detention were certified as heart or respiratory failure.",
  "Human Rights Watch, Syria: stories behind photos of killed detainees (2015)", CAESAR)
r("falsos", "6,402 civilians recorded as combat deaths", "Colombia", 4.65, -74.07, 2021, "inquiry",
  "Colombia's Special Jurisdiction for Peace found that at least 6,402 civilians were killed by the army between 2002 and 2008 and falsely presented as guerrillas killed in combat.",
  "Thousands of murders entered the record as lawful deaths in battle.",
  "NPR, Colombian war crimes tribunal exposes how troops kidnapped and killed civilians (2022)", FALSOS, "jep")
r("magnitsky", "A death in jail recorded as heart failure", "Russia", 55.75, 37.62, 2013, "inquiry",
  "Sergei Magnitsky died in pre-trial detention in Moscow in November 2009. A Council of Europe report records that he was beaten with rubber batons and died the same evening, and that the Russian president's human rights council had urged that those responsible be held to account. A preliminary death certificate referring to a head injury was later modified. No one was convicted.",
  "The officials he had accused held him, and their own institutions recorded his death.",
  "Council of Europe Parliamentary Assembly, Refusing impunity for the killers of Sergei Magnitsky (2013)", MAGN)
r("hillsborough", "Accidental death verdicts quashed after 164 police statements were found altered", "United Kingdom", 53.38, -1.47, 2016, "inquiry",
  "The original inquests into the 1989 Hillsborough disaster imposed a 3.15 pm cut-off and returned verdicts of accidental death. An independent panel found in 2012 that 164 police statements had been amended. The High Court quashed the verdicts, and in April 2016 a jury found that the 96 had been unlawfully killed.",
  "It took 27 years to replace the first verdict.",
  "UK Home Secretary, statement to Parliament on the Hillsborough inquests (2016)", HILLS, "coroner_ew")
r("tomlinson", "A pathologist struck off after calling internal bleeding a heart attack", "United Kingdom", 51.51, -0.09, 2012, "filing",
  "Freddy Patel ruled that Ian Tomlinson, who died at the 2009 G20 protests in London after being struck and pushed by a police officer, had died of a heart attack. Two other pathologists found internal bleeding. A medical tribunal found Patel misleading and dishonest and struck him off in August 2012.",
  "The first finding stood until a bystander's video appeared.",
  "Channel 4 News, Tomlinson pathologist struck off after years of blunders (2012)", TOML)
r("khaled", "Two state autopsies said choking; an independent panel said the packet was forced in", "Egypt", 31.20, 29.92, 2011, "reported",
  "Khaled Said died in Alexandria on 6 June 2010. Witnesses said two policemen beat him to death. Two state forensic reports said he had choked on a packet of drugs. An independent forensic committee reported in 2011 that the packet had been forced into his mouth, and two policemen were convicted of manslaughter.",
  "The state's forensic service twice confirmed the police account.",
  "Al Jazeera, Egyptian policemen jailed over activist death (2011)", KSAID2)
r("cucchi", "Eight Carabinieri convicted of covering up a death in custody", "Italy", 41.90, 12.50, 2022, "filing",
  "Stefano Cucchi died in Rome in October 2009, a week after his arrest. Two Carabinieri are serving 12-year terms for the beating that led to his death. Eight others were convicted over the cover-up that concealed how he died.",
  "Senior officers altered the records of their own force.",
  "ANSA, Three Carabinieri indicted over Cucchi killing cover-up (2024)", CUCCHI)
r("ayotzinapa", "A former attorney general arrested over a false official account", "Mexico", 18.35, -99.54, 2022, "official",
  "In August 2022 a Mexican government truth commission called the 2014 disappearance of 43 students a crime of the state and found that senior authorities had fabricated the official account. The former attorney general, Jesús Murillo Karam, was arrested the next day and charged with enforced disappearance, torture and obstruction of justice.",
  "The country's chief prosecutor is charged with inventing the official version.",
  "Washington Office on Latin America, on the Ayotzinapa truth commission report (2022)", AYOT)
r("thompson", "Prosecutors hid a blood test for 14 years", "United States", 29.95, -90.07, 2011, "filing",
  "John Thompson spent 18 years in prison in Louisiana, 14 of them on death row, before a hidden crime laboratory report showed that the blood of the robber in a linked case was not his type. At least four prosecutors had known. A jury awarded him 14 million dollars, and the US Supreme Court overturned the award in 2011.",
  "Concealed evidence leaves no gap in the record to notice.",
  "NPR, Man wrongly convicted: are prosecutors liable? (2011)", THOMP)
r("redbull", "A forensic speed finding changed from 177 to 79 kilometres an hour", "Thailand", 13.75, 100.52, 2020, "inquiry",
  "A panel appointed by Thailand's prime minister found in 2020 that there had been a conspiracy to shield the Red Bull heir Vorayuth Yoovidhya from prosecution over the 2012 death of a police officer, and that a police forensic officer had been pressured to change his finding on the car's speed. The National Anti-Corruption Commission later found against 15 senior police officers and prosecutors.",
  "A forensic finding was rewritten to fit the outcome wanted.",
  "Bangkok Post, Graft-busters implicate 15 in 'Boss' hit-and-run case", REDB)
r("jalisco", "273 unidentified bodies in a lorry", "Mexico", 20.66, -103.35, 2018, "reported",
  "In September 2018 a refrigerated trailer holding 273 unidentified bodies was moved around the Guadalajara area because the morgue was full. The governor of Jalisco dismissed the director of the state forensic institute and the state prosecutor. The dismissed director said bodies had been loaded in a hurry before a visit by the National Human Rights Commission, to hide them.",
  "The bodies were moved to keep them from inspectors.",
  "Mexico News Daily, Two semi-trailers used to store bodies in Jalisco: fired forensics director", JAL2, "cnb")
r("hinds", "Identified, then buried under a number while his mother searched", "United States", 32.30, -90.18, 2023, "reported",
  "Dexter Wade was struck and killed by an off-duty Jackson police officer's vehicle in March 2023. The Hinds County coroner's office confirmed his identity within days, but his mother was not told for months, by which time he had been buried in the county pauper's field. Coroner's records list 215 burials there from 2016 to 2023. The coroner's office and the police each say the other was responsible for telling the family.",
  "A man killed by a police vehicle was buried without his family being told.",
  "NPR, 215 people have been buried behind a Mississippi jail since 2016, attorney says (2024)", HINDS)
r("zain", "A state police serologist falsified results in as many as 134 cases", "United States", 38.35, -81.63, 1993, "filing",
  "In November 1993 the Supreme Court of Appeals of West Virginia accepted a special judge's report, made after a five-month investigation, on the state police serologist Fred Zain. The report found that he had falsified laboratory results and misstated evidence. Later accounts put the number of cases affected at as many as 134.",
  "The state's chief serologist had been falsifying results for a decade.",
  "Supreme Court of Appeals of West Virginia, No. 21973 (1993)", ZAIN)
r("gilchrist", "A police chemist's evidence in 23 death sentences", "United States", 35.47, -97.52, 2001, "reported",
  "Joyce Gilchrist of the Oklahoma City police laboratory was involved in roughly 3,000 cases. An FBI review in 2001 found errors in at least five of eight cases examined. Her evidence had featured in 23 death sentences, and 11 of those prisoners had been executed. She was dismissed in September 2001.",
  "Eleven people were executed before her work was reviewed.",
  "CBS News, Under the microscope (2001)", GILCH)
r("hayne", "One doctor did four in five of a state's criminal autopsies", "United States", 32.9, -89.6, 2008, "reported",
  "Steven Hayne performed about 80 per cent of criminal autopsies in Mississippi and said he did 1,200 to 1,800 a year, earning more than a million dollars a year. Kennedy Brewer and Levon Brooks, convicted on his findings and on Michael West's bite-mark evidence, were exonerated by DNA in 2008.",
  "Volume and income depended on the prosecutors who sent him cases.",
  "Innocence Project, Levon Brooks exonerated in Mississippi (2008)", HAYNE, "innocence")
r("csmith", "Twenty child death findings by one pathologist disputed", "Canada", 43.6575, -79.3880, 2008, "inquiry",
  "A review of 45 child autopsies in which the Toronto pathologist Charles Smith had found homicide or suspicious death questioned his conclusions in 20. Thirteen of those had led to criminal convictions by one count and 12 by another. A public inquiry reported in 2008.",
  "Parents were convicted of killing their children on his word.",
  "CBC News, 20 child autopsies by pathologist questionable: review (2007)", CSMITH)
r("hess", "A funeral home owner cut up 560 bodies and sold the parts", "United States", 38.48, -107.88, 2023, "filing",
  "Megan Hess, who ran the Sunset Mesa Funeral Home in Montrose, Colorado, was sentenced to 20 years in federal prison in January 2023 for defrauding relatives of the dead by dissecting 560 corpses and selling body parts without permission. Families were charged for cremations that did not take place.",
  "Families paid for a cremation and received someone else's ashes.",
  "Reuters, as carried by KSL (3 January 2023)", HESS)
r("lodge", "A medical school morgue manager sold parts of donated bodies", "United States", 42.34, -71.10, 2025, "filing",
  "Cedric Lodge, former manager of the Harvard Medical School morgue, was sentenced to eight years in December 2025 for stealing and selling organs, brains, skin, hands, faces and dissected heads from donated bodies between 2018 and 2020.",
  "The theft happened just before cremation, which removed the evidence.",
  "CBS News, Former Harvard morgue manager sentenced for selling body parts (2025)", LODGE)
r("rtn", "189 bodies left to decay while families were given fake ashes", "United States", 38.43, -105.02, 2026, "filing",
  "The owner of the Return to Nature Funeral Home in Penrose, Colorado was sentenced to 40 years in state prison in February 2026 for leaving nearly 200 bodies to decay in a building between 2019 and 2023 and giving families fake ashes.",
  "Nobody outside the business checked what happened to a body after it was collected.",
  "The Colorado Sun (6 February 2026)", RTN)

r("pkill", "5,286 people killed by security forces in Venezuela in one year", "Venezuela", 10.49, -66.88, 2019, "study",
  "A list kept by Wikipedia editors from government reports, national monitors and press counts gives killings by law enforcement officers for 65 countries and territories. The highest counts are Brazil with 6,602 in 2025, the Philippines with at least 6,069 from 2016 to 2021, and Venezuela with 5,286 in 2019. The United States has 1,096 for 2022.",
  "No international body keeps this count.",
  "Wikipedia, List of countries with annual rates and counts for killings by law enforcement officers (read 5 December 2026)", WP_POL)
r("kits", "More than 71,200 untested rape kits in 42 American states", "United States", 40.75, -73.99, 2026, "study",
  "End the Backlog, a programme of the Joyful Heart Foundation, reports more than 71,200 untested rape kits remaining in 42 states, from figures reported by states and the press. It cites a study estimating 300,000 to 400,000 unsubmitted kits nationwide between 2014 and 2018. Its California page lists 13,929 untested kits.",
  "Evidence was taken from victims' bodies and never examined.",
  "End the Backlog, The Problem", ETB)
r("kp83", "83,000 forensic samples waiting in one Pakistani province", "Pakistan", 34.01, 71.52, 2025, "filing",
  "The government of Khyber Pakhtunkhwa submitted a report to the Peshawar High Court stating that the provincial Forensic Science Laboratory had 83,000 samples awaiting testing, with 44 personnel available out of the 85 required.",
  "A laboratory with half its staff cannot keep up with the cases sent to it.",
  "The Express Tribune (2 December 2025)", KP83)
r("delhi_fsl", "27,585 cases waiting at Delhi's forensic laboratory", "India", 28.72, 77.11, 2026, "official",
  "Delhi's home minister said the Forensic Science Laboratory's pending cases fell from 27,585 in June 2025 to 7,178 on 31 July 2026. In December 2024 the national government told the Rajya Sabha that data on pending forensic cases is not maintained centrally.",
  "Nobody counts the backlog for the country as a whole.",
  "The Pioneer, Delhi FSL cuts case pendency by 72 per cent", DELHI)
r("hmic25", "More than 25,000 seized devices waiting to be examined", "United Kingdom", 52.48, -1.90, 2022, "inquiry",
  "The police inspectorate for England and Wales found a national backlog of over 25,000 digital devices waiting to be examined, and said this did not include all the devices likely to be in the system. It described delays in some areas so serious that victims were being failed.",
  "The inspectorate said the true backlog was larger than it could count.",
  "HMICFRS, An inspection into how well the police and other agencies use digital forensics in their investigations (2022)", HMIC)
r("osmfun", "The only worldwide list of funeral businesses is drawn by volunteers", "Netherlands", 52.37, 4.90, 2026, "study",
  "On 5 December 2026 OpenStreetMap held 35,318 places tagged as funeral directors, 5,525 funeral halls, 3,601 crematoria and 2,576 mortuaries with a location. A search of Wikidata for coroners, medical examiners, forensic medicine institutes and morgues with coordinates returned 158 entries.",
  "No public worldwide list of the offices that handle the dead exists.",
  "OpenStreetMap contributors, read through the QLever planet service", OSM)
r("wjp23", "52 countries score below half marks on police corruption", "United States", 38.9010, -77.0260, 2025, "study",
  "The World Justice Project Rule of Law Index 2025 scores 143 countries on whether police and military officials use public office for private gain (sub-factor 2.3). Of the 142 drawn on this map, 52 score below 0.50. The Democratic Republic of the Congo scores 0.20, Cambodia 0.21 and Mexico 0.31.",
  "In more than a third of the countries measured, people and experts rate the police as more corrupt than not.",
  "World Justice Project, Rule of Law Index 2025, historical data file", WJP)
r("wjp85", "67 countries score below half marks on a corruption-free criminal system", "United States", 38.9025, -77.0290, 2025, "study",
  "The World Justice Project Rule of Law Index 2025 scores 143 countries on whether the criminal system is free of corruption (sub-factor 8.5). Of the 142 drawn on this map, 67 score below 0.50. Cambodia scores 0.16, Bolivia 0.18 and Mexico 0.28. The index has no measure for coroners, medical examiners or forensic laboratories.",
  "The offices that certify deaths are not measured by any corruption index.",
  "World Justice Project, Rule of Law Index 2025, historical data file", WJP)

r("mec68k", "The median American death examination office runs on 68,000 dollars a year", "United States", 35.90, -78.87, 2018, "official",
  "The Bureau of Justice Statistics census of medical examiner and coroner offices, a survey carried out by RTI International, found that the median annual budget of an office was 68,000 dollars in 2018. An earlier Institute of Medicine workshop reported county systems funded at 0.62 to 5.54 dollars per resident a year and statewide systems at a mean of 1.41 dollars.",
  "Half of the offices that rule on deaths have less than this to spend in a year.",
  "RTI International, on the 2018 Census of Medical Examiner and Coroner Offices", RTI_MEC)
r("idaho_cor", "A coroner's budget smaller than the one for grooming snowmobile trails", "United States", 43.83, -111.79, 2024, "reported",
  "ProPublica reported that Idaho counties budget for their coroner on an estimate of the autopsies the year will need, that an autopsy in most of the state costs at least 2,300 dollars, and that coroners must choose between forgoing autopsies and exceeding the budget. The Madison County coroner said that in 2019 the county's budget for grooming snowmobile trails was larger than the coroner's, which county budget records confirmed.",
  "Whether a death is examined depends on what is left in a county budget.",
  "ProPublica, on Idaho's coroner system", PP_IDAHO)

GLOSS = {
 "autopsy": "An examination of a dead body by a doctor, who opens it and inspects the organs to find the cause of death.",
 "autopsies": "Examinations of dead bodies by a doctor, who opens them and inspects the organs to find the cause of death.",
 "coroner": "An official who examines deaths that are sudden, violent or unexplained. In the United States a coroner is usually elected and often need not be a doctor.",
 "medical examiner": "A doctor appointed to examine deaths that are sudden, violent or unexplained.",
 "forensic pathologist": "A doctor trained to work out how a person died when the death is sudden, violent or unexplained.",
 "pathologist": "A doctor who examines body tissue, in the living to diagnose disease and in the dead to find the cause of death.",
 "manner of death": "The official class a death is put in: natural, accident, suicide, homicide or undetermined.",
 "garbage codes": "The World Health Organization's term for entries on death certificates that are too vague to count as a cause of death, such as heart failure or unknown.",
  "excited delirium": "A term used to explain deaths in police custody as a medical condition. No test can confirm it, and American medical examiners rejected it as a cause of death in 2023.",
 "exoneration": "The formal clearing of a person who was convicted of a crime.",
 "cremation": "The burning of a dead body, after which it can no longer be examined.",
 "accreditation": "A certificate from an outside body that has inspected a laboratory and found that it meets a set standard.",
 "rape kit": "The box of swabs and samples taken from a person's body after a sexual assault, to be tested for the attacker's DNA.",
 "backlog": "Work that has piled up waiting to be done.",
 "inquest": "A court hearing, held by a coroner or a judge, to decide who a dead person was and how the person died.",
 "exhumed": "Dug up from a grave so that the body can be examined.",
}
