# -*- coding: utf-8 -*-
# The directory of bodies named in the story. One neutral description each, from the source on the card.
from story import *
TYPES = [
 ["intl", "International bodies", "The United Nations agencies and humanitarian bodies that count deaths, set the standard for examining them, or keep registers of the missing."],
 ["svc", "Death examination and custody offices", "The police forces, detention agencies, coroners and medical examiners that hold people, decide whether a death is examined, or decide how it is classed."],
 ["lab", "Forensic laboratories", "The laboratories named in the story, where evidence from a death or a crime is tested."],
 ["prof", "Professional bodies", "The associations of pathologists, medical examiners and prosecutors."],
 ["watch", "Inquiries, courts and researchers", "The public inquiries, courts, auditors and research groups whose findings the story rests on."],
]
B = []
def b(k, n, t, c, city, lat, lng, url, sm, d, cite, src):
    B.append(dict(k=k, n=n, t=t, c=c, city=city, lat=lat, lng=lng, url=url, sm=sm, d=d, cite=cite, src=src))

b("who", "World Health Organization", "intl", "Switzerland", "Geneva", 46.2327, 6.1342, "https://www.who.int/", 0,
  "The United Nations health agency. It collects death registration figures from governments, sets the codes used on death certificates, and defines which recorded causes of death are too vague to use.",
  "World Health Organization, Civil registration and vital statistics", WHO_CRVS)
b("unodc", "UN Office on Drugs and Crime", "intl", "Austria", "Vienna", 48.2349, 16.4163, "https://www.unodc.org/", 0,
  "The United Nations office that publishes the Global Study on Homicide. Its 2023 edition found four convictions for every ten homicide victims in 82 countries.",
  "UNODC, Global Study on Homicide 2023", GSH_FULL)
b("ohchr", "UN Human Rights Office (Special Rapporteur and Working Group)", "intl", "Switzerland", "Geneva", 46.2206, 6.1404, "https://www.ohchr.org/", 0,
  "The office that supports the Special Rapporteur on extrajudicial, summary or arbitrary executions, whose 2022 report examined death examination systems worldwide, and the Working Group on Enforced or Involuntary Disappearances, which has sent more than 59,000 cases to governments since 1980.",
  "Report of the Special Rapporteur on extrajudicial, summary or arbitrary executions (2022)", UNSR)
b("icrc", "International Committee of the Red Cross", "intl", "Switzerland", "Geneva", 46.2274, 6.1373, "https://www.icrc.org/", 0,
  "The humanitarian body that keeps the Red Cross and Red Crescent register of missing people, about 284,400 names at the end of 2024. The UN report notes that it employs just over 100 forensic experts worldwide.",
  "ICRC, Missing people registered increased 70 per cent in five years", ICRC)
b("iom", "International Organization for Migration", "intl", "Switzerland", "Geneva", 46.2209, 6.1300, "https://www.iom.int/", 0,
  "The United Nations migration agency. Its Missing Migrants Project is the only worldwide record of deaths on migration routes.",
  "IOM, A decade of documenting migrant deaths (2024)", MMP10)
b("mmp", "Missing Migrants Project", "intl", "Germany", "Berlin", 52.5065, 13.3900, "https://missingmigrants.iom.int/", 1,
  "The IOM project that has recorded deaths and disappearances on migration routes since 2014, from news reports, coastguards, charities and survivors. Its incident list is the dot layer on this map.",
  "IOM Missing Migrants Project, data downloads", MMP)

b("pnp", "Philippine National Police", "svc", "Philippines", "Quezon City", 14.613, 121.053, "https://pnp.gov.ph/", 0,
  "The national police force of the Philippines, which carried out the anti-drug campaign that began in 2016.",
  "Rappler, Doctors 'doctored' death certificates in drug war, says Fortun", RAPPLER)
b("zm_fp", "Office of the State Forensic Pathologist, Zambia", "svc", "Zambia", "Lusaka", -15.4167, 28.2833, "", 1,
  "Zambia's forensic medical service. The UN report of 2022 recorded one fully qualified forensic doctor for the country, based in Lusaka, with three part-time doctors under supervision.",
  "Report of the Special Rapporteur on extrajudicial, summary or arbitrary executions (2022)", UNSR)
b("md_ocme", "Maryland Office of the Chief Medical Examiner", "svc", "United States", "Baltimore", 39.2866, -76.6290, "https://health.maryland.gov/ocme/", 1,
  "The state office that rules on cause and manner of death in Maryland. An audit published in 2025 found 36 deaths in custody from 2003 to 2019 that all three reviewers said should have been ruled homicides.",
  "Maryland Matters, Medical examiner audit reclassifies dozens of police restraint deaths as homicides", MD1)
b("sj_sheriff", "San Joaquin County Sheriff-Coroner", "svc", "United States", "French Camp, California", 37.884, -121.271, "https://www.sjsheriff.org/", 1,
  "A California county office in which the elected sheriff was also the coroner. Two forensic pathologists resigned from it in December 2017, saying they had been pressed to change rulings in cases involving officers.",
  "NPR, In California, critics say sheriff-coroner gig is a conflict of interest", NPR_SC)
b("coroner_ew", "Coroners of England and Wales", "svc", "United Kingdom", "London", 51.5136, -0.1130, "https://www.judiciary.uk/courts-and-tribunals/coroners-courts/", 0,
  "The local judicial officers who examine deaths reported to them in England and Wales. The Shipman Inquiry found that a death certified as natural by the patient's own doctor never reached them.",
  "The Shipman Inquiry, Third Report (2003)", SHIP3)
b("cnb", "National Search Commission (Comisión Nacional de Búsqueda)", "svc", "Mexico", "Mexico City", 19.4326, -99.1332, "https://comisionacionaldebusqueda.gob.mx/", 1,
  "The Mexican federal body that keeps the national register of disappeared people. Mexico's forensic services held about 52,000 unidentified bodies in 2021.",
  "Mexico News Daily, 52,000 unidentified bodies: forensic crisis", MX1)

b("fbi_lab", "FBI Laboratory", "lab", "United States", "Quantico, Virginia", 38.522, -77.318, "https://www.fbi.gov/services/laboratory", 0,
  "The laboratory of the United States federal police. A review published in 2015 found that its hair examiners had made erroneous statements in 257 of the first 268 trials examined.",
  "FBI press release, 20 April 2015", FBI_HAIR)
b("hinton", "Hinton State Laboratory Institute", "lab", "United States", "Boston", 42.300, -71.103, "", 1,
  "The Massachusetts state laboratory where the chemist Annie Dookhan worked from 2004 to 2012. The state's highest court dismissed 21,587 cases tied to her in 2017.",
  "Equal Justice Initiative, Over 20,000 drug cases dismissed due to lab chemist fraud", EJI_DOOK)
b("amherst", "Amherst drug laboratory", "lab", "United States", "Amherst, Massachusetts", 42.39, -72.53, "", 1,
  "The Massachusetts state drug laboratory where the chemist Sonja Farak worked until her arrest in 2013. More than 24,000 convictions tied to her were dismissed.",
  "ACLU of Massachusetts", ACLUM)
b("qld_fss", "Queensland Forensic and Scientific Services", "lab", "Australia", "Brisbane", -27.553, 153.045, "", 1,
  "The state forensic DNA laboratory of Queensland. A commission of inquiry in 2022 found it had failed to test samples properly for years.",
  "ABC News, Queensland's forensic DNA lab inquiry findings", ABC_Q)
b("randox", "Randox Testing Services", "lab", "United Kingdom", "Manchester", 53.48, -2.24, "https://www.randoxtestingservices.com/", 1,
  "A private forensic toxicology laboratory. Police began examining alleged manipulation of its test data in 2017, with more than 10,000 cases across 42 forces potentially affected.",
  "Chemistry World, Misconduct scandal hits UK forensics lab", CW_RANDOX)
b("motherisk", "Motherisk Drug Testing Laboratory", "lab", "Canada", "Toronto", 43.657, -79.387, "", 1,
  "A laboratory at the Hospital for Sick Children that tested hair for drugs and alcohol. An independent review in 2015 found its tests inadequate and unreliable for use in child protection and criminal proceedings.",
  "Report of the Motherisk Commission", MOTHERISK)
b("saps_fsl", "South African Police Service Forensic Science Laboratory", "lab", "South Africa", "Pretoria", -25.7479, 28.2293, "https://www.saps.gov.za/", 0,
  "The police laboratory that processes forensic evidence for South Africa. Parliament's police committee reported a DNA backlog above 140,000 cases in March 2025.",
  "Parliament of South Africa, media statement, 2025", SA_PARL)

b("name_", "National Association of Medical Examiners", "prof", "United States", "Walnut Shade, Missouri", 36.77, -93.21, "https://www.thename.org/", 1,
  "The American professional body of medical examiners and forensic pathologists. In 2023 it rejected excited delirium as a cause of death.",
  "KUNC, on excited delirium (2023)", KUNC)
b("cap", "College of American Pathologists", "prof", "United States", "Northfield, Illinois", 42.10, -87.78, "https://www.cap.org/", 1,
  "The American professional body of pathologists. It reported federal figures showing the autopsy rate fell from 19.1 per cent of deaths in 1972 to 7.4 per cent in 2020.",
  "College of American Pathologists, CDC: autopsy rates reached new low in 2020", CAP)
b("ndaa", "National District Attorneys Association", "prof", "United States", "Arlington, Virginia", 38.88, -77.10, "https://ndaa.org/", 1,
  "The American association of prosecutors. It opposed the 2009 recommendation that crime laboratories be made independent of police and prosecutors.",
  "Case Western Reserve University, The problem of motivational and cognitive bias", CASE_W)

b("nas", "National Academy of Sciences", "watch", "United States", "Washington", 38.893, -77.048, "https://www.nationalacademies.org/", 0,
  "The senior scientific body of the United States. Its 2009 report found that no forensic method except DNA analysis had been rigorously shown to link evidence to one source, and an earlier workshop report described the country's coroner system.",
  "National Academy of Sciences, Strengthening Forensic Science in the United States (2009), executive summary", NAS_SUM)
b("pcast", "President's Council of Advisors on Science and Technology", "watch", "United States", "Washington", 38.8977, -77.0365, "", 1,
  "A council of scientists advising the American president. Its 2016 report found that bite-mark comparison did not meet scientific standards and that firearms comparison fell short of them.",
  "PCAST, Forensic Science in Criminal Courts (2016)", PCAST)
b("nre", "National Registry of Exonerations", "watch", "United States", "East Lansing, Michigan", 42.72, -84.47, "https://exonerationregistry.org/", 1,
  "A university-run public register of people convicted in the United States and later cleared. It records false or misleading forensic evidence in about half of DNA exonerations.",
  "National Registry of Exonerations", NRE_DNA)
b("innocence", "Innocence Project", "watch", "United States", "New York", 40.708, -74.012, "https://innocenceproject.org/", 1,
  "A legal charity that uses DNA testing to reopen convictions. It worked with the FBI on the review of hair comparison testimony.",
  "FBI press release, 20 April 2015", FBI_HAIR)
b("ihme", "Institute for Health Metrics and Evaluation", "watch", "United States", "Seattle", 47.6553, -122.3035, "https://www.healthdata.org/", 1,
  "A research institute at the University of Washington. Its researchers led the 2021 Lancet study that found death certificates had left out 55.5 per cent of deaths from police violence between 1980 and 2018.",
  "The Lancet, Fatal police violence by race and state in the USA, 1980-2019", LANCET_POL)
b("md_ag", "Maryland Office of the Attorney General", "watch", "United States", "Baltimore", 39.289, -76.615, "https://www.marylandattorneygeneral.gov/", 1,
  "The state law office that ordered the audit of the medical examiner's rulings on deaths in custody.",
  "Maryland Matters", MD1)
b("sjc", "Massachusetts Supreme Judicial Court", "watch", "United States", "Boston", 42.358, -71.061, "https://www.mass.gov/orgs/massachusetts-supreme-judicial-court", 1,
  "The highest court of Massachusetts, which dismissed 21,587 cases in a single order in April 2017.",
  "Equal Justice Initiative", EJI_DOOK)
b("shipman", "The Shipman Inquiry", "watch", "United Kingdom", "Manchester", 53.479, -2.245, "", 1,
  "The public inquiry, chaired by Dame Janet Smith, into the killings by the family doctor Harold Shipman. It concluded that he had killed about 250 patients and that death certification and the coroner system had failed.",
  "The Shipman Inquiry, Third Report (2003)", SHIP3)
b("sofronoff", "Commission of Inquiry into Forensic DNA Testing in Queensland", "watch", "Australia", "Brisbane", -27.4698, 153.0251, "", 1,
  "The 2022 public inquiry, led by the former judge Walter Sofronoff, into the state's DNA laboratory.",
  "ABC News", ABC_Q)
b("upm", "University of the Philippines Manila", "watch", "Philippines", "Manila", 14.578, 120.985, "https://www.upm.edu.ph/", 1,
  "The university where the forensic pathologist Raquel Fortun examined the exhumed remains of 46 people killed in the anti-drug campaign.",
  "Rappler", RAPPLER)

b("cdc", "Centers for Disease Control and Prevention", "watch", "United States", "Atlanta", 33.7990, -84.3280, "https://www.cdc.gov/", 0,
  "The federal health agency of the United States. It collects the country's death certificates and publishes which death investigation system each state and county uses.",
  "CDC, State medical examiner and coroner organizations", COMEC)
b("nfda", "National Funeral Directors Association", "prof", "United States", "Brookfield, Wisconsin", 43.06, -88.11, "https://nfda.org/", 1,
  "The American trade body of funeral directors. It projects that cremation will follow 63.4 per cent of American deaths in 2025 and 82.3 per cent by 2045.",
  "NFDA, Statistics", NFDA)
b("psi", "US Senate Permanent Subcommittee on Investigations", "watch", "United States", "Washington", 38.8925, -77.0045, "https://www.hsgac.senate.gov/subcommittees/investigations/", 1,
  "A Senate investigating body. Its 2022 report found that the Department of Justice had failed to count at least 990 deaths in custody in one year.",
  "Uncounted Deaths in America's Prisons and Jails (2022)", PSI_REP)
b("ice", "US Immigration and Customs Enforcement", "svc", "United States", "Washington", 38.8840, -77.0170, "https://www.ice.gov/", 0,
  "The federal agency that holds people in immigration detention and reports the deaths that occur there. It reported 33 deaths in its custody in 2025.",
  "KFF, Deaths and health care issues in ICE detention centers", KFF)
b("jep", "Special Jurisdiction for Peace (Jurisdicción Especial para la Paz)", "watch", "Colombia", "Bogotá", 4.65, -74.07, "https://www.jep.gov.co/", 1,
  "The court set up under Colombia's 2016 peace agreement. It found that the army had killed at least 6,402 civilians between 2002 and 2008 and reported them as combat deaths.",
  "NPR, Colombian war crimes tribunal exposes how troops kidnapped and killed civilians (2022)", FALSOS)

TOP = ["who", "unodc", "ohchr", "icrc", "iom", "pnp", "cdc", "ice", "coroner_ew", "fbi_lab", "saps_fsl", "nas"]
LINKS = {
 "md_ag": [["md_ocme", "audited"]], "sofronoff": [["qld_fss", "inquired into"]], "sjc": [["hinton", "dismissed cases from"], ["amherst", "dismissed cases from"]],
 "shipman": [["coroner_ew", "reported on"]], "nas": [["fbi_lab", "reviewed the methods of"]], "pcast": [["fbi_lab", "reviewed the methods of"]],
 "innocence": [["fbi_lab", "reviewed testimony with"]], "iom": [["mmp", "runs"]], "ihme": [["md_ocme", "studied certificates of the kind signed by"]],
}
