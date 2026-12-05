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
}
