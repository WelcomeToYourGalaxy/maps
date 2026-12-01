# -*- coding: utf-8 -*-
# Organisations directory for Signed Off. Each entry: key, name, type, country (engine name), city, ISO2 for the city lookup, url, description.
# Placed at the headquarters city by build.py unless coordinates are given. Descriptions are neutral and written from each body's stated role.
TYPES = [
 ["std", "International rule-writers", "United Nations offices and standards bodies that decide what counts as a registered death, a cause of death, a homicide or a valid test."],
 ["death", "Death certification & forensic medicine", "Offices and associations of the people who examine the dead and name the cause."],
 ["lab", "Forensic laboratories & police science", "The largest national forensic laboratories and institutes, and suppliers of the methods the others use."],
 ["accr", "Accreditors & professional bodies", "Bodies that inspect laboratories or set the standards of a forensic profession."],
 ["court", "Prosecutors, judges & justice ministries", "Associations and ministries behind the desks that charge and judge."],
 ["cert", "Regulators, inspectors & certifiers", "Bodies and firms that sign that a medicine, an aircraft, a building or a factory is safe."],
 ["num", "Auditors, raters, statisticians & publishers", "Firms and offices whose signature stands under accounts, credit grades, national figures and published science."],
 ["watch", "Researchers, reviewers & rights groups", "Bodies whose counts, audits and reviews this map's story rests on."],
]
O = []
def o(k, n, t, c, city, cc, url, d, sm=0, ll=None, cite="Organisation's own website"):
    O.append(dict(k=k, n=n, t=t, c=c, city=city, cc=cc, url=url, d=d, sm=sm, ll=ll, cite=cite))
US, UK, DE, CH, NL, FR, AU = "United States", "United Kingdom", "Germany", "Switzerland", "Netherlands", "France", "Australia"

# --- international rule-writers
o("who", "World Health Organization", "std", CH, "Geneva", "CH", "https://www.who.int/", "The United Nations health agency. It writes the International Classification of Diseases, the list of causes of death that every country's death certificates are coded to, and the standard form of the death certificate itself. It also estimates how many deaths go unregistered.")
o("unsd", "United Nations Statistics Division", "std", US, "New York", "US", "https://unstats.un.org/", "The United Nations office that sets the principles countries are asked to follow for registering births and deaths and for running a national statistics office.")
o("unodc", "United Nations Office on Drugs and Crime", "std", "Austria", "Vienna", "AT", "https://www.unodc.org/", "The United Nations office that collects every country's homicide figures, publishes the Global Study on Homicide and wrote the international classification of crime used to decide what is counted as a killing.")
o("ohchr", "Office of the UN High Commissioner for Human Rights", "std", CH, "Geneva", "CH", "https://www.ohchr.org/", "The United Nations human rights office. It publishes the Minnesota Protocol, the international standard for examining a death that may have been unlawful.")
o("interpol", "INTERPOL", "std", FR, "Lyon", "FR", "https://www.interpol.int/", "The international police organisation. It runs shared databases of fingerprints and DNA profiles and writes the guide police forces use to identify the dead after disasters.")
o("unicef", "UNICEF", "std", US, "New York", "US", "https://www.unicef.org/", "The United Nations children's agency. It compiles the world's figures on birth registration and supports countries' civil registration systems.")
o("iso", "International Organization for Standardization", "std", CH, "Geneva", "CH", "https://www.iso.org/", "The body that publishes ISO/IEC 17025 and 17020, the standards against which testing laboratories and inspection bodies, forensic ones included, are accredited around the world.")
o("ilac", "International Laboratory Accreditation Cooperation", "std", AU, "Sydney", "AU", "https://ilac.org/", "The international association of the national bodies that accredit laboratories. Its agreement is what lets one country's accredited test result be accepted in another.")
o("icrc", "International Committee of the Red Cross", "std", CH, "Geneva", "CH", "https://www.icrc.org/", "A humanitarian body with a forensic unit that advises governments on managing and identifying the dead in conflicts and disasters.", sm=1)
o("icmp", "International Commission on Missing Persons", "std", NL, "The Hague", "NL", "https://www.icmp.int/", "A treaty-based organisation that helps governments find and identify missing people, mainly by DNA.", sm=1)

# --- death certification and forensic medicine
o("name", "National Association of Medical Examiners", "death", US, "Marceline", "US", "https://www.thename.org/", "The professional body of American medical examiners. It writes the autopsy standards and runs the inspection scheme under which death investigation offices in the United States are accredited.", ll=[39.7120, -92.9480])
o("iacme", "International Association of Coroners & Medical Examiners", "death", US, "Las Vegas", "US", "https://www.theiacme.com/", "An association of coroners and medical examiners that runs a second accreditation scheme for death investigation offices.")
o("chiefcoroner", "Chief Coroner of England and Wales", "death", UK, "London", "GB", "https://www.judiciary.uk/courts-and-tribunals/coroners-courts/", "The judge who heads the coroner system of England and Wales and issues guidance to its coroners.")
o("mdocme", "Maryland Office of the Chief Medical Examiner", "death", US, "Baltimore", "US", "https://health.maryland.gov/ocme/", "The state office that rules on suspicious deaths in Maryland. A 2025 audit reviewed its rulings on deaths in custody from 2003 to 2019.", sm=1)
o("inml", "Instituto Nacional de Medicina Legal y Ciencias Forenses", "death", "Colombia", "Bogotá", "CO", "https://www.medicinalegal.gov.co/", "Colombia's national institute of legal medicine, a single public body that examines violent deaths for the whole country.")
o("eaaf", "Equipo Argentino de Antropología Forense", "death", "Argentina", "Buenos Aires", "AR", "https://eaaf.org/", "The Argentine Forensic Anthropology Team, an independent group that exhumes and identifies victims of disappearance and state violence in many countries.", sm=1)

# --- forensic laboratories and police science
o("fbilab", "FBI Laboratory", "lab", US, "Quantico", "US", "https://www.fbi.gov/services/laboratory", "The laboratory of the United States Federal Bureau of Investigation. It runs the national DNA database and its examiners' methods have been taught to state and local laboratories.", ll=[38.5221, -77.3186])
o("nist", "National Institute of Standards and Technology", "lab", US, "Gaithersburg", "US", "https://www.nist.gov/forensic-science", "The United States measurement agency. It hosts the committees that write standards for forensic methods.")
o("bka", "Bundeskriminalamt", "lab", DE, "Wiesbaden", "DE", "https://www.bka.de/", "Germany's federal criminal police office, with the country's central forensic science institute.")
o("nfi", "Netherlands Forensic Institute", "lab", NL, "The Hague", "NL", "https://www.forensischinstituut.nl/", "The national forensic laboratory of the Netherlands, a government agency that does most forensic casework for Dutch police and prosecutors.")
o("mpsifs", "Institute of Forensic Science, Ministry of Public Security", "lab", "China", "Beijing", "CN", "https://www.mps.gov.cn/", "The central forensic institute of China's national police ministry.")
o("dfss", "Directorate of Forensic Science Services", "lab", "India", "New Delhi", "IN", "http://dfs.nic.in/", "The office of India's home ministry that runs the central forensic science laboratories.")
o("nrips", "National Research Institute of Police Science", "lab", "Japan", "Kashiwa", "JP", "https://www.npa.go.jp/nrips/en/", "The forensic research institute of Japan's National Police Agency.")
o("fgrmx", "Fiscalía General de la República", "lab", "Mexico", "Mexico City", "MX", "https://www.gob.mx/fgr", "Mexico's federal prosecution service, which also runs the federal forensic services and the national forensic data bank.")
o("sapsfsl", "South African Police Service Forensic Science Laboratory", "lab", "South Africa", "Pretoria", "ZA", "https://www.saps.gov.za/", "The forensic laboratory of South Africa's national police.")
o("pfbr", "Polícia Federal, Instituto Nacional de Criminalística", "lab", "Brazil", "Brasília", "BR", "https://www.gov.br/pf/", "The national forensic institute of Brazil's federal police.")
o("skrf", "Investigative Committee of Russia", "lab", "Russia", "Moscow", "RU", "https://sledcom.ru/", "Russia's federal body for investigating serious crime, with its own forensic centre.")
o("homeoffice", "Home Office and the Forensic Science Regulator", "lab", UK, "London", "GB", "https://www.gov.uk/government/organisations/forensic-science-regulator", "The British interior ministry and the regulator it sponsors, which sets quality standards for forensic science in England and Wales, where the work is done by police laboratories and private companies.")
o("enfsi", "European Network of Forensic Science Institutes", "lab", DE, "Wiesbaden", "DE", "https://enfsi.eu/", "The association of Europe's national forensic laboratories. It writes shared best-practice guides for forensic methods.")
o("thermofisher", "Thermo Fisher Scientific", "lab", US, "Waltham", "US", "https://www.thermofisher.com/", "A maker of laboratory equipment whose DNA testing kits and instruments are widely used by forensic laboratories.")
o("fssqld", "Forensic Science Queensland", "lab", AU, "Brisbane", "AU", "https://www.forensicscience.qld.gov.au/", "The state forensic laboratory of Queensland, set up after two public inquiries into DNA testing at its predecessor.", sm=1)
o("randox", "Randox Testing Services", "lab", UK, "Manchester", "GB", "https://www.randoxtestingservices.com/", "A private drug and alcohol testing laboratory. Police reviewed more than 10,000 cases after two of its staff were arrested in 2017.", sm=1)

# --- accreditors and professional bodies
o("anab", "ANSI National Accreditation Board", "accr", US, "Milwaukee", "US", "https://anab.ansi.org/", "A national accreditation body that accredits forensic laboratories in the United States.")
o("ukas", "United Kingdom Accreditation Service", "accr", UK, "Staines-upon-Thames", "GB", "https://www.ukas.com/", "The United Kingdom's national accreditation body, which accredits its forensic science providers.", ll=[51.4340, -0.5110])
o("nata", "National Association of Testing Authorities", "accr", AU, "Sydney", "AU", "https://nata.com.au/", "Australia's national accreditation body for laboratories, forensic laboratories included.")
o("aafs", "American Academy of Forensic Sciences", "accr", US, "Colorado Springs", "US", "https://www.aafs.org/", "The largest professional society of forensic scientists. Its standards board publishes standards for forensic methods.")
o("iai", "International Association for Identification", "accr", US, "Hollywood", "US", "https://www.theiai.org/", "The professional body that certifies fingerprint, footwear and crime-scene examiners.", ll=[26.0112, -80.1495])

# --- prosecutors, judges and justice ministries
o("usdoj", "United States Department of Justice", "court", US, "Washington", "US", "https://www.justice.gov/", "The federal justice ministry of the United States. It employs the federal prosecutors, houses the FBI and funds much of the country's forensic work.")
o("iap", "International Association of Prosecutors", "court", NL, "The Hague", "NL", "https://www.iap-association.org/", "The worldwide association of prosecutors. It publishes professional standards for the conduct of prosecutors.")
o("ndaa", "National District Attorneys Association", "court", US, "Arlington", "US", "https://ndaa.org/", "The association of local prosecutors in the United States. It says it has over 5,500 members among the country's roughly 2,700 prosecutors' offices.", ll=[38.8816, -77.0910])
o("iaj", "International Association of Judges", "court", "Italy", "Rome", "IT", "https://www.iaj-uim.org/", "The worldwide association of national judges' associations.")
o("mdag", "Maryland Office of the Attorney General", "court", US, "Baltimore", "US", "https://oag.maryland.gov/", "The state law office that ran the 2025 audit of Maryland's medical examiner and is reviewing the deaths it identified.", sm=1)

# --- regulators, inspectors and certifiers
o("fda", "US Food and Drug Administration", "cert", US, "Silver Spring", "US", "https://www.fda.gov/", "The United States regulator that approves medicines and medical devices before they can be sold.")
o("ema", "European Medicines Agency", "cert", NL, "Amsterdam", "NL", "https://www.ema.europa.eu/", "The European Union agency that assesses medicines for approval across its member states.")
o("faa", "US Federal Aviation Administration", "cert", US, "Washington", "US", "https://www.faa.gov/", "The United States authority that certifies aircraft designs. It delegates part of that checking to manufacturers' own staff.")
o("easa", "European Union Aviation Safety Agency", "cert", DE, "Cologne", "DE", "https://www.easa.europa.eu/", "The European Union authority that certifies aircraft designs.")
o("tuvsud", "TÜV SÜD", "cert", DE, "Munich", "DE", "https://www.tuvsud.com/", "A German testing and inspection company that certifies industrial plants, vehicles and products worldwide. It was contracted to inspect the dam that failed at Brumadinho, Brazil, in 2019.")
o("bureauveritas", "Bureau Veritas", "cert", FR, "Paris", "FR", "https://group.bureauveritas.com/", "One of the world's largest testing, inspection and certification companies.")
o("sgs", "SGS", "cert", CH, "Geneva", "CH", "https://www.sgs.com/", "One of the world's largest testing, inspection and certification companies.")
o("boeing", "Boeing", "cert", US, "Arlington", "US", "https://www.boeing.com/", "The aircraft maker whose own engineers carried out much of the certification checking of the 737 MAX on the aviation authority's behalf.", sm=1, ll=[38.8580, -77.0510])
o("merck", "Merck & Co.", "cert", US, "Rahway", "US", "https://www.merck.com/", "The maker of the painkiller Vioxx, approved in 1999 and withdrawn in 2004.", sm=1)
o("fujitsu", "Fujitsu", "cert", "Japan", "Tokyo", "JP", "https://www.fujitsu.com/", "The company that built Horizon, the accounts system whose output was used to prosecute more than 900 British post office operators.", sm=1)

# --- auditors, raters, statisticians and publishers
o("ey", "EY (Ernst & Young)", "num", UK, "London", "GB", "https://www.ey.com/", "One of the four audit networks that sign the accounts of most large companies. It audited Wirecard.")
o("deloitte", "Deloitte", "num", UK, "London", "GB", "https://www.deloitte.com/", "One of the four audit networks that sign the accounts of most large companies.")
o("pwc", "PwC", "num", UK, "London", "GB", "https://www.pwc.com/", "One of the four audit networks that sign the accounts of most large companies.")
o("kpmg", "KPMG", "num", NL, "Amstelveen", "NL", "https://kpmg.com/", "One of the four audit networks that sign the accounts of most large companies.")
o("iaasb", "International Auditing and Assurance Standards Board", "num", US, "New York", "US", "https://www.iaasb.org/", "The board that writes the auditing standards used in most countries.")
o("sp", "S&P Global Ratings", "num", US, "New York", "US", "https://www.spglobal.com/ratings/", "One of the three agencies that issue nearly all credit ratings. It is paid by the borrowers it grades.")
o("moodys", "Moody's", "num", US, "New York", "US", "https://www.moodys.com/", "One of the three agencies that issue nearly all credit ratings. It is paid by the borrowers it grades.")
o("fitch", "Fitch Ratings", "num", US, "New York", "US", "https://www.fitchratings.com/", "One of the three agencies that issue nearly all credit ratings. It is paid by the borrowers it grades.")
o("imfstat", "International Monetary Fund, Statistics Department", "num", US, "Washington", "US", "https://www.imf.org/en/Data", "The department that sets the standards countries follow when they publish economic and financial statistics.")
o("eurostat", "Eurostat", "num", "Luxembourg", "Luxembourg", "LU", "https://ec.europa.eu/eurostat", "The statistics office of the European Union, which checks the figures its member states report.")
o("cope", "Committee on Publication Ethics", "num", UK, "London", "GB", "https://publicationethics.org/", "The body whose guidance most scientific journals follow on when and how to withdraw a published study.")
o("icmje", "International Committee of Medical Journal Editors", "num", US, "Philadelphia", "US", "https://www.icmje.org/", "A group of editors of leading medical journals whose recommendations set the rules most medical journals apply to authors and reviewers.")
o("elsevier", "Elsevier", "num", NL, "Amsterdam", "NL", "https://www.elsevier.com/", "One of the largest publishers of scientific journals.")
o("springer", "Springer Nature", "num", DE, "Berlin", "DE", "https://www.springernature.com/", "One of the largest publishers of scientific journals.")

# --- researchers, reviewers and rights groups
o("bjs", "US Bureau of Justice Statistics", "watch", US, "Washington", "US", "https://bjs.ojp.gov/", "The United States government office that ran the 2018 census of medical examiner and coroner offices.", sm=1)
o("nas", "National Academy of Sciences", "watch", US, "Washington", "US", "https://www.nationalacademies.org/", "The United States academy whose 2009 report reviewed the scientific basis of forensic methods.", sm=1)
o("ihme", "Institute for Health Metrics and Evaluation", "watch", US, "Seattle", "US", "https://www.healthdata.org/", "The research institute that led the 2021 study comparing death certificates with independent counts of people killed by police.", sm=1)
o("hrw", "Human Rights Watch", "watch", US, "New York", "US", "https://www.hrw.org/", "A rights organisation whose estimates of police killings are quoted in the story.", sm=1)
o("nre", "National Registry of Exonerations", "watch", US, "Irvine", "US", "https://www.law.umich.edu/special/exoneration/", "A university project that records every known case since 1989 in which a convicted person in the United States was later cleared.", sm=1)
o("dpic", "Death Penalty Information Center", "watch", US, "Washington", "US", "https://deathpenaltyinfo.org/", "A research centre that keeps the list of people sentenced to death in the United States and later cleared.", sm=1)
o("innocence", "Innocence Project", "watch", US, "New York", "US", "https://innocenceproject.org/", "A legal organisation that works to clear wrongly convicted people, often by DNA testing of old evidence.", sm=1)
o("fairtrials", "Fair Trials", "watch", UK, "London", "GB", "https://www.fairtrials.org/", "A rights organisation whose study of 90 countries counted how many let an accused person give up the trial.", sm=1)
o("ti", "Transparency International", "watch", DE, "Berlin", "DE", "https://www.transparency.org/", "The organisation that runs the Global Corruption Barometer, a survey of how many people paid a bribe for a public service.", sm=1)
o("rss", "Royal Statistical Society", "watch", UK, "London", "GB", "https://rss.org.uk/", "The British statisticians' society, which said the figure given to the jury in the Sally Clark trial had no statistical basis.", sm=1)
o("quinto", "Quinto Elemento Lab", "watch", "Mexico", "Mexico City", "MX", "https://quintoelab.org/", "A Mexican reporting organisation that counted the unidentified bodies in the country's morgues from official records.", sm=1)

o("eurofins", "Eurofins Scientific", "lab", "Luxembourg", "Luxembourg", "LU", "https://www.eurofins.com/", "A laboratory testing group. Its British forensic arm provides more than 80 per cent of the forensic work that police forces in England and Wales send to outside providers, a House of Lords committee reported in 2026.")
o("qiagen", "QIAGEN", "lab", DE, "Hilden", "DE", "https://www.qiagen.com/", "A maker of DNA testing kits and instruments, named by market studies as one of the three leading suppliers to forensic laboratories.")
o("promega", "Promega", "lab", US, "Madison", "US", "https://www.promega.com/", "A maker of DNA testing kits, named by market studies as one of the three leading suppliers to forensic laboratories.")
o("illumina", "Illumina", "lab", US, "San Diego", "US", "https://www.illumina.com/", "A maker of DNA sequencing instruments, named by a market study among the five leading suppliers of forensic DNA products.")
o("danaher", "Danaher", "lab", US, "Washington", "US", "https://www.danaher.com/", "A laboratory equipment group, named by a market study among the five leading suppliers of forensic DNA products.")
o("mojuk", "Ministry of Justice (United Kingdom)", "court", UK, "London", "GB", "https://www.gov.uk/government/organisations/ministry-of-justice", "The ministry that runs the courts of England and Wales and buys their interpreting under a single national contract.")
o("capita", "Capita", "court", UK, "London", "GB", "https://www.capita.com/", "The outsourcing company that held the court interpreting contract for England and Wales from 2012.", sm=1)
o("ncsc", "National Center for State Courts", "court", US, "Williamsburg", "US", "https://www.ncsc.org/", "A body that serves the state courts of the United States, which handle guardianship cases, and works on their data standards.", ll=[37.2707, -76.7075])
o("worldbank", "World Bank", "std", US, "Washington", "US", "https://www.worldbank.org/", "The development lender. It funds land registration and civil registration projects in many countries and publishes the scores used for national statistics offices.")
o("uinl", "International Union of Notaries", "cert", "Italy", "Rome", "IT", "https://www.uinl.org/", "The world association of notaries, the officials who certify property transfers and other documents in countries with civil-law systems.")
o("intertek", "Intertek", "cert", UK, "London", "GB", "https://www.intertek.com/", "One of the world's largest testing, inspection and certification companies.")
o("tuvrheinland", "TÜV Rheinland", "cert", DE, "Cologne", "DE", "https://www.tuv.com/", "One of the world's largest testing, inspection and certification companies.")
o("dekra", "DEKRA", "cert", DE, "Stuttgart", "DE", "https://www.dekra.com/", "One of the world's largest testing, inspection and certification companies.")
o("frc", "Financial Reporting Council", "num", UK, "London", "GB", "https://www.frc.org.uk/", "The United Kingdom's audit regulator, which publishes each year how the audits of large companies are shared between firms.", sm=1)
o("wiley", "Wiley", "num", US, "Hoboken", "US", "https://www.wiley.com/", "One of the five largest publishers of scientific journals.")
o("taylorfrancis", "Taylor & Francis", "num", UK, "Abingdon", "GB", "https://taylorandfrancis.com/", "One of the five largest publishers of scientific journals.", ll=[51.6708, -1.2880])
o("sage", "Sage Publications", "num", US, "Thousand Oaks", "US", "https://www.sagepub.com/", "One of the five largest publishers of scientific journals.")

LINKS = {
 "usdoj": [("fbilab", "houses"), ("bjs", "houses")],
 "homeoffice": [("chiefcoroner", "works alongside")],
 "ilac": [("anab", "has as a member"), ("ukas", "has as a member"), ("nata", "has as a member")],
 "iso": [("ilac", "writes the standards applied by members of")],
 "bka": [("enfsi", "is a member of")],
 "nfi": [("enfsi", "is a member of")],
 "mdag": [("mdocme", "audited")],
 "faa": [("boeing", "delegated checking to")],
 "fda": [("merck", "approved a medicine made by")],
}
