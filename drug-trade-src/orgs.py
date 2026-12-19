# -*- coding: utf-8 -*-
"""The Banned Market: the directory of bodies. Each sits in its head-office city (crime groups at the place most associated with them)."""

TYPES = [
 ["std", "World rule-writers & monitors", "The United Nations bodies that run the drug treaties, and the international bodies for policing, customs and money laundering."],
 ["enf", "National enforcers", "The agencies and courts that enforce drug law across borders, most of them American."],
 ["bank", "Banks & money firms", "Banks that admitted or were found to have handled drug money."],
 ["firm", "Companies in the story", "Drug makers, distributors, consultants, shippers and other firms the story examines."],
 ["grp", "Trafficking organisations", "The largest criminal organisations the story names, each at the place most associated with it."],
 ["port", "Ports", "The seaports through which most of the trade passes."],
 ["watch", "Monitors, researchers & courts", "Research institutes, campaign groups, auditors and the international court whose findings the story rests on."],
]

CITY = {
 "Vienna": (16.4165, 48.2348), "Geneva": (6.1400, 46.2220), "Paris": (2.2700, 48.8620), "Lyon": (4.8490, 45.7830), "The Hague": (4.2730, 52.0930), "Brussels": (4.3830, 50.8460),
 "Washington": (-77.0370, 38.8950), "Arlington": (-77.0530, 38.8600), "Langley": (-77.1460, 38.9520), "New York": (-74.0030, 40.7130), "Brooklyn": (-73.9890, 40.6960), "Vienna VA": (-77.2300, 38.9320),
 "London": (-0.0190, 51.5050), "Beijing": (116.4070, 39.9040), "Mexico City": (-99.1330, 19.4330), "Charlotte": (-80.8430, 35.2270), "Cherry Hill": (-75.0310, 39.9340), "Zurich": (8.5390, 47.3700),
 "Stamford": (-73.5390, 41.0530), "Irving": (-96.9490, 32.8140), "Dublin OH": (-83.1140, 40.0990), "Conshohocken": (-75.3020, 40.0790), "New Brunswick": (-74.4440, 40.4970),
 "Leverkusen": (6.9840, 51.0320), "Etoy": (6.4180, 46.4850), "Richmond": (-77.4360, 37.5410), "Rochester NY": (-77.6100, 43.1570), "Culiacan": (-107.3940, 24.8090), "Guadalajara": (-103.3500, 20.6600),
 "Reggio Calabria": (15.6500, 38.1100), "Naples": (14.2680, 40.8520), "Sao Paulo": (-46.6330, -23.5500), "Monteria": (-75.8810, 8.7480), "Pangkham": (99.1830, 22.1670), "Kobe": (135.1950, 34.6900),
 "Antwerp": (4.4000, 51.2500), "Rotterdam": (4.1400, 51.9500), "Guayaquil": (-79.8900, -2.1900), "Lisbon": (-9.1390, 38.7070), "Bristol": (-2.5880, 51.4550),
 "Medellin": (-75.5700, 6.2500), "Toronto": (-79.3810, 43.6480), "Fort Lauderdale": (-80.1370, 26.1220), "Santos": (-46.3330, -23.9600),
}

# (key, name, type, country, city, url, description, most weight, smaller)
O = [
 # ---- world rule-writers and monitors
 ("cnd", "Commission on Narcotic Drugs", "std", "Austria", "Vienna", "https://www.unodc.org/unodc/en/commissions/CND/", "A meeting of 53 governments, elected by the United Nations, that votes on which drugs go into which treaty list and reviews world drug policy. It worked by consensus until 2020 and now decides by vote.", 1, 0),
 ("incb", "International Narcotics Control Board", "std", "Austria", "Vienna", "https://www.incb.org/", "A panel of 13 members that checks whether each country is obeying the three drug treaties and publishes a yearly report naming those it thinks are not. It cannot impose a penalty.", 1, 0),
 ("unodc", "United Nations Office on Drugs and Crime", "std", "Austria", "Vienna", "https://www.unodc.org/", "The United Nations staff body for drugs and crime. It publishes the yearly World Drug Report, trains police and customs officers and runs projects. About 95 per cent of its income is voluntary gifts, mostly tied to projects chosen by the donor.", 1, 0),
 ("who", "World Health Organization", "std", "Switzerland", "Geneva", "https://www.who.int/", "Its expert committee reviews the science on each drug and recommends where it should sit in the treaty lists. The Commission in Vienna then votes. It also publishes the death figures for alcohol, tobacco and drugs.", 1, 0),
 ("euda", "European Union Drugs Agency", "std", "Portugal", "Lisbon", "https://www.euda.europa.eu/", "The European Union's agency for drug information, which gathers data on drug use, markets and services across Europe. It was called the European Monitoring Centre for Drugs and Drug Addiction until 2024.", 0, 1),
 ("fatf", "Financial Action Task Force", "std", "France", "Paris", "https://www.fatf-gafi.org/", "Set up by the rich countries in 1989, at first to stop the laundering of drug money. It writes the rules that banks everywhere must follow to check their customers and grades each country on applying them.", 1, 0),
 ("interpol", "INTERPOL", "std", "France", "Lyon", "https://www.interpol.int/", "The organisation through which national police forces share wanted notices and information. It makes no arrests itself. It co-wrote the 2018 atlas of illicit flows cited in the story.", 0, 0),
 ("europol", "Europol", "std", "Netherlands", "The Hague", "https://www.europol.europa.eu/", "The European Union's police agency. It coordinates cases between member states and reported in 2023 on the corruption of workers in Europe's ports.", 0, 0),
 # ---- national enforcers
 ("inl", "US State Department, Bureau of International Narcotics and Law Enforcement Affairs", "enf", "United States", "Washington", "https://www.state.gov/bureaus-offices/under-secretary-for-civilian-security-democracy-and-human-rights/bureau-of-international-narcotics-and-law-enforcement-affairs/", "Prepares the President's yearly list of major drug producing and transit countries, marks those judged to have failed, and spends American anti-drug aid abroad.", 1, 0),
 ("dea", "Drug Enforcement Administration", "enf", "United States", "Arlington", "https://www.dea.gov/", "The American federal drug police, created in 1973. A 2023 review counted 93 offices in 69 countries, which makes it the only drug police force with a worldwide presence.", 1, 0),
 ("ofac", "US Treasury, Office of Foreign Assets Control", "enf", "United States", "Washington", "https://ofac.treasury.gov/", "Keeps the list of foreign persons named as drug kingpins under a 1999 law. Anyone on the list is cut off from every bank that deals in dollars, without a trial.", 1, 0),
 ("fincen", "US Treasury, Financial Crimes Enforcement Network", "enf", "United States", "Vienna VA", "https://www.fincen.gov/", "Collects the reports banks must file on suspicious transactions and fines banks that fail to file them. It reported in 2025 on Chinese money laundering networks.", 0, 0),
 ("sdny", "US Attorney, Southern District of New York", "enf", "United States", "New York", "https://www.justice.gov/usao-sdny", "The federal prosecutors' office in Manhattan. It tried the former President of Honduras and holds the case against the former President of Venezuela.", 1, 0),
 ("edny", "US Attorney, Eastern District of New York", "enf", "United States", "Brooklyn", "https://www.justice.gov/usao-edny", "The federal prosecutors' office in Brooklyn. It tried the Mexican trafficker known as El Chapo and Mexico's former Secretary of Public Security, and signed the 2012 agreement with HSBC.", 1, 0),
 ("nncc", "China National Narcotics Control Commission", "enf", "China", "Beijing", "http://www.nncc626.com/", "The Chinese government body for drug control, which decides which chemicals are restricted for export.", 0, 1),
 ("fgr", "Fiscalía General de la República", "enf", "Mexico", "Mexico City", "https://www.gob.mx/fgr", "Mexico's federal prosecution service. It cleared General Salvador Cienfuegos in January 2021, weeks after the United States returned him.", 0, 1),
 # ---- intelligence
 # ---- banks
 ("hsbc", "HSBC", "bank", "United Kingdom", "London", "https://www.hsbc.com/", "In 2012 it admitted letting at least 881 million dollars of cartel money through its American arm and paid 1.92 billion dollars. It was not prosecuted.", 1, 0),
 ("wachovia", "Wachovia (now part of Wells Fargo)", "bank", "United States", "Charlotte", "https://www.wellsfargo.com/", "Took in 378.4 billion dollars from Mexican exchange houses without proper checks between 2004 and 2007. It paid 160 million dollars in 2010 and the charge was dropped.", 0, 0),
 ("td", "TD Bank", "bank", "United States", "Cherry Hill", "https://www.td.com/", "In 2024 it became the first American bank to plead guilty to conspiring to launder money, and paid 3.09 billion dollars.", 1, 0),
 ("cs", "Credit Suisse (now part of UBS)", "bank", "Switzerland", "Zurich", "https://www.ubs.com/", "Convicted by a Swiss court in 2022 of failing to stop a Bulgarian cocaine ring laundering money through its accounts, the first criminal conviction of a major Swiss bank.", 0, 1),
 # ---- companies
 ("purdue", "Purdue Pharma", "firm", "United States", "Stamford", "https://www.purduepharma.com/", "Maker of the opioid painkiller OxyContin, owned by the Sackler family. It pleaded guilty to federal crimes in 2007 and 2020.", 1, 0),
 ("mck", "McKinsey & Company", "firm", "United States", "New York", "https://www.mckinsey.com/", "The consulting firm that advised Purdue for fifteen years on how to raise sales of OxyContin. It paid 650 million dollars in 2024.", 0, 0),
 ("mckesson", "McKesson", "firm", "United States", "Irving", "https://www.mckesson.com/", "The largest American drug distributor. With two rivals it agreed in 2022 to pay 21 billion dollars over opioid shipments.", 0, 1),
 ("cardinal", "Cardinal Health", "firm", "United States", "Dublin OH", "https://www.cardinalhealth.com/", "One of the three large American drug distributors in the 2022 opioid settlement.", 0, 1),
 ("cencora", "Cencora (formerly AmerisourceBergen)", "firm", "United States", "Conshohocken", "https://www.cencora.com/", "One of the three large American drug distributors in the 2022 opioid settlement.", 0, 1),
 ("jnj", "Johnson & Johnson", "firm", "United States", "New Brunswick", "https://www.jnj.com/", "Made opioid medicines and supplied the raw material for others. It agreed to pay 5 billion dollars in the 2022 settlement.", 0, 1),
 ("msc", "MSC Mediterranean Shipping Company", "firm", "Switzerland", "Geneva", "https://www.msc.com/", "The world's largest container shipping line. Its vessel MSC Gayane was found carrying almost 20 tons of cocaine in 2019. The company was not accused of knowing.", 0, 0),
 ("chiquita", "Chiquita Brands International", "firm", "Switzerland", "Etoy", "https://www.chiquita.com/", "The banana company that pleaded guilty in 2007 to paying 1.7 million dollars to a Colombian militia financed by cocaine. Its head office was then in Cincinnati.", 0, 0),
 ("altria", "Altria", "firm", "United States", "Richmond", "https://www.altria.com/", "The American tobacco company, maker of Marlboro, which paid 1.8 billion dollars for a large share of a Canadian cannabis grower in 2018.", 0, 1),
 ("constellation", "Constellation Brands", "firm", "United States", "Rochester NY", "https://www.cbrands.com/", "The American beer, wine and spirits company that put about 4 billion dollars into a Canadian cannabis grower in 2018.", 0, 1),
 # ---- trafficking organisations
 ("sinaloa", "Sinaloa Cartel", "grp", "Mexico", "Culiacan", "https://welcometoyourgalaxy.github.io/capture/", "One of the two largest Mexican trafficking organisations, named in American cases against banks and public officials. It split into warring halves in 2024.", 1, 0),
 ("cjng", "Jalisco New Generation Cartel", "grp", "Mexico", "Guadalajara", "https://welcometoyourgalaxy.github.io/capture/", "The other large Mexican organisation, and a main producer of fentanyl and methamphetamine.", 0, 0),
 ("ndrangheta", "'Ndrangheta", "grp", "Italy", "Reggio Calabria", "https://welcometoyourgalaxy.github.io/capture/", "The mafia of Calabria in southern Italy, which brokers a large share of the cocaine entering Europe.", 1, 0),
 ("camorra", "Camorra", "grp", "Italy", "Naples", "https://welcometoyourgalaxy.github.io/capture/", "The clans of Naples and its region, among the oldest criminal societies in Europe.", 0, 1),
 ("pcc", "First Capital Command (PCC)", "grp", "Brazil", "Sao Paulo", "https://welcometoyourgalaxy.github.io/capture/", "Formed by prisoners in the state of São Paulo in 1993. It now controls cocaine exports through Brazilian ports.", 1, 0),
 ("cdg", "Gulf Clan (Clan del Golfo)", "grp", "Colombia", "Monteria", "https://welcometoyourgalaxy.github.io/capture/", "Colombia's largest trafficking organisation, descended from the right-wing militias of the 1990s and 2000s.", 0, 0),
 ("wa", "United Wa State Army", "grp", "Myanmar", "Pangkham", "https://welcometoyourgalaxy.github.io/capture/", "The largest of the armed groups in Shan State, Myanmar, long named by the United States and the United Nations as a producer of methamphetamine and heroin.", 0, 0),
 ("yamaguchi", "Yamaguchi-gumi", "grp", "Japan", "Kobe", "https://welcometoyourgalaxy.github.io/capture/", "The largest of Japan's yakuza syndicates.", 0, 1),
 # ---- ports
 ("antwerp", "Port of Antwerp-Bruges", "port", "Belgium", "Antwerp", "https://www.portofantwerpbruges.com/", "Europe's second-largest port and its main entry point for cocaine. Belgian customs seized a record 116 tons there in 2023.", 0, 0),
 ("rotterdam", "Port of Rotterdam", "port", "Netherlands", "Rotterdam", "https://www.portofrotterdam.com/", "Europe's largest port, where young men paid to pull drugs from containers are arrested by the hundred each year.", 0, 0),
 ("guayaquil", "Port of Guayaquil", "port", "Ecuador", "Guayaquil", "https://welcometoyourgalaxy.github.io/capture/", "Ecuador's main port, from which cocaine leaves hidden in banana shipments.", 0, 1),
 ("santos", "Port of Santos", "port", "Brazil", "Santos", "https://welcometoyourgalaxy.github.io/capture/", "Latin America's largest port and the main exit for cocaine shipped from Brazil to Europe and Africa.", 0, 1),
 # ---- monitors
 ("gfi", "Global Financial Integrity", "watch", "United States", "Washington", "https://gfintegrity.org/", "A research group in Washington that studies illegal money flows. Its 2017 report put the world drug trade at 426 to 652 billion dollars a year.", 0, 1),
 ("gitoc", "Global Initiative Against Transnational Organized Crime", "watch", "Switzerland", "Geneva", "https://globalinitiative.net/", "The research institute that scores all 193 United Nations member states in the Global Organized Crime Index, the source of the country scores on this map.", 1, 0),
 ("hri", "Harm Reduction International", "watch", "United Kingdom", "London", "https://hri.global/", "Monitors harm reduction services in every country, the death penalty for drug offences and aid spent on drug control.", 0, 0),
 ("idpc", "International Drug Policy Consortium", "watch", "United Kingdom", "London", "https://idpc.net/", "A network of campaign groups that reports on each session of the Commission in Vienna.", 0, 1),
 ("gcdp", "Global Commission on Drug Policy", "watch", "Switzerland", "Geneva", "https://www.globalcommissionondrugs.org/", "A group of former presidents, ministers and officials that declared in 2011 that the global war on drugs had failed.", 0, 0),
 ("transform", "Transform Drug Policy Foundation", "watch", "United Kingdom", "Bristol", "https://transformdrugs.org/", "A British research and campaign group whose reviews of Portugal's policy and of the World Drug Report are cited in the story.", 0, 1),
 ("pri", "Penal Reform International", "watch", "United Kingdom", "London", "https://www.penalreform.org/", "Publishes the yearly Global Prison Trends report, the source of the figure of 2.2 million people held for drug offences.", 0, 1),
 ("aclu", "American Civil Liberties Union", "watch", "United States", "New York", "https://www.aclu.org/", "Analysed the marijuana arrest records of every American county and published the racial gap.", 0, 1),
 ("ij", "Institute for Justice", "watch", "United States", "Arlington", "https://ij.org/", "A public-interest law firm that totals what American police take through civil forfeiture.", 0, 1),
 ("sigar", "Special Inspector General for Afghanistan Reconstruction", "watch", "United States", "Arlington", "https://www.sigar.mil/", "The auditor appointed by the United States Congress to examine spending in Afghanistan. It found that 8.6 billion dollars spent against opium achieved nothing lasting.", 0, 0),
 ("icc", "International Criminal Court", "watch", "Netherlands", "The Hague", "https://www.icc-cpi.int/", "The court holding the former President of the Philippines, charged with crimes against humanity over drug-war killings.", 0, 0),
 ("insight", "InSight Crime", "watch", "Colombia", "Medellin", "https://insightcrime.org/", "A research and reporting group on organised crime in Latin America.", 0, 1),
]
