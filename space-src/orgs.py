# -*- coding: utf-8 -*-
"""First Come, First Served: the directory of bodies. Each sits in its head-office city."""

TYPES = [
 ["un", "World rule-keepers", "The United Nations bodies that hold the space treaties and the register of radio frequencies and orbital positions."],
 ["reg", "National licensing desks", "The national regulators that grant launch and radio licences, which is where the binding decisions are made."],
 ["agy", "Space agencies", "The civil agencies that spend public space budgets, and the smaller agencies the story names."],
 ["mil", "Military & intelligence", "The armed services and intelligence agencies that are the industry's largest single customer."],
 ["lau", "Launch companies", "The companies and state corporations that sell the ride to orbit."],
 ["sat", "Satellite operators", "The firms that own and fly fleets of satellites and sell their services."],
 ["con", "Contractors", "The older aerospace manufacturers that build rockets and satellites for governments."],
 ["moon", "Moon & memorial firms", "Companies selling landings, resources or memorial flights beyond Earth orbit."],
 ["watch", "Trackers, auditors, courts & communities", "The public auditors, researchers, courts and communities whose findings and cases the story rests on."],
]

CITY = {
 "Vienna": (16.4168, 48.2348), "Geneva": (6.1380, 46.2210), "Washington": (-77.0260, 38.8840), "Paris": (2.3030, 48.8480), "Beijing": (116.3300, 39.9200), "Moscow": (37.6320, 55.7820),
 "Bengaluru": (77.5660, 13.0350), "Tokyo": (139.5600, 35.6790), "Arlington": (-77.0560, 38.8710), "Chantilly": (-77.4330, 38.8830), "Starbase": (-97.1570, 25.9970),
 "Centennial": (-104.8520, 39.5950), "Kent": (-122.2360, 47.4120), "Long Beach": (-118.1560, 33.8180), "Evry": (2.4330, 48.6240), "Redmond": (-122.1210, 47.6740),
 "Betzdorf": (6.3300, 49.6940), "Xiong'an": (115.9300, 39.0500), "Shanghai": (121.4737, 31.2304), "San Francisco": (-122.3990, 37.7830), "McLean": (-77.1770, 38.9340),
 "Bethesda": (-77.1390, 39.0260), "Falls Church": (-77.1890, 38.8800), "Melbourne FL": (-80.6080, 28.0840), "Munich": (11.6520, 48.0540), "Cannes": (6.9580, 43.5390),
 "Seattle": (-122.3350, 47.6080), "Pittsburgh": (-80.0180, 40.4520), "Houston": (-95.3690, 29.7600), "Darmstadt": (8.6230, 49.8710), "Broomfield": (-105.0870, 39.9210),
 "Vancouver": (-123.2460, 49.2610), "San Jose CR": (-84.0500, 9.9280), "Alexandria": (-77.0470, 38.8050), "Colorado Springs": (-104.8590, 38.8950), "Boulder": (-105.2630, 39.9910),
 "Tucson": (-110.9480, 32.2330), "Kigali": (30.0940, -1.9540), "Luxembourg": (6.1296, 49.6117), "Abu Dhabi": (54.3770, 24.4540), "Brasilia": (-47.8830, -15.7940),
 "Nuku'alofa": (-175.2020, -21.1390), "Window Rock": (-109.0520, 35.6810), "Cambridge MA": (-71.1280, 42.3810), "Cologne": (7.0450, 50.8530), "Hawthorne": (-118.3280, 33.9210),
}

W = "https://en.wikipedia.org/wiki/"
# (key, name, type, country, city, url, description, most weight, smaller)
O = [
 # ---- world rule-keepers
 ("unoosa", "United Nations Office for Outer Space Affairs", "un", "Austria", "Vienna", "https://www.unoosa.org/", "The United Nations office that serves the Committee on the Peaceful Uses of Outer Space and keeps the register of launched objects. The committee decides by consensus among 110 member countries. Neither body can license, inspect or penalise.", 1, 0),
 ("itu", "International Telecommunication Union", "un", "Switzerland", "Geneva", "https://www.itu.int/", "The United Nations agency that records which country has filed for which radio frequencies and orbital positions. Priority goes to the earlier filing. It charges no rent for a position and applies no test of need.", 1, 0),
 # ---- national licensing desks
 ("fcc", "Federal Communications Commission", "reg", "United States", "Washington", "https://www.fcc.gov/space", "The American regulator of telephone, broadcasting and radio. It grants the radio licence every American satellite needs, which makes it the body that decides on most of the world's satellites. Since 1986 it has exempted its licensing from environmental review.", 1, 0),
 ("faa", "Federal Aviation Administration, Office of Commercial Space Transportation", "reg", "United States", "Washington", "https://www.faa.gov/space", "Licenses commercial launches and re-entries in the United States. The law gives it the duty both to regulate commercial spaceflight and to encourage it.", 1, 0),
 ("cnsa", "China National Space Administration", "reg", "China", "Beijing", "https://www.cnsa.gov.cn/english/", "The Chinese government body that represents the country's space programme abroad and licenses civil launches. It leads the International Lunar Research Station with Russia's agency.", 1, 0),
 # ---- space agencies
 ("nasa", "National Aeronautics and Space Administration", "agy", "United States", "Washington", "https://www.nasa.gov/", "The American civil space agency and the largest single buyer of civil space hardware in the world. It runs the Artemis programme and, with the State Department, the Artemis Accords.", 1, 0),
 ("roscosmos", "Roscosmos", "agy", "Russia", "Moscow", "https://www.roscosmos.ru/", "The Russian state space corporation, heir to the Soviet programme. It operates the launch sites at Plesetsk, Vostochny and, under lease from Kazakhstan, Baikonur.", 1, 0),
 ("esa", "European Space Agency", "agy", "France", "Paris", "https://www.esa.int/", "The space agency of 23 European countries. It funds Europe's rockets and the Galileo navigation satellites, and its debris office publishes the most used count of objects in orbit.", 1, 0),
 ("isro", "Indian Space Research Organisation", "agy", "India", "Bengaluru", "https://www.isro.gov.in/", "India's national space agency. It builds and launches its own rockets from Sriharikota.", 1, 0),
 ("jaxa", "Japan Aerospace Exploration Agency", "agy", "Japan", "Tokyo", "https://global.jaxa.jp/", "Japan's national space agency. Japan passed a law in 2021 letting its companies own resources they extract in space.", 1, 0),
 ("cnes", "Centre National d'Etudes Spatiales", "agy", "France", "Paris", "https://cnes.fr/en", "The French space agency. It founded and still runs the launch site at Kourou in French Guiana, which Europe's rockets use.", 0, 0),
 ("aeb", "Brazilian Space Agency", "agy", "Brazil", "Brasilia", "https://www.gov.br/aeb/", "Brazil's civil space agency. The launch centre at Alcântara is run by the air force.", 0, 1),
 ("lsa", "Luxembourg Space Agency", "agy", "Luxembourg", "Luxembourg", "https://space-agency.public.lu/", "Set up in 2018 after Luxembourg passed its law on owning space resources, to attract space companies to the country.", 0, 1),
 ("uaesa", "UAE Space Agency", "agy", "United Arab Emirates", "Abu Dhabi", "https://space.gov.ae/", "The space agency of the United Arab Emirates, which wrote ownership of space resources into its space law of 2019.", 0, 1),
 ("rwandasa", "Rwanda Space Agency", "agy", "Rwanda", "Kigali", "https://space.gov.rw/", "Rwanda's space agency. In 2021 it filed with the radio registry for two fleets totalling 327,320 satellites.", 0, 1),
 # ---- military and intelligence
 ("ussf", "United States Space Force", "mil", "United States", "Arlington", "https://www.spaceforce.mil/", "The American armed service for space, created in December 2019. It runs the main launch bases, the GPS navigation system and the tracking network that produces the public catalogue of objects in orbit.", 1, 0),
 ("nro", "National Reconnaissance Office", "mil", "United States", "Chantilly", "https://www.nro.gov/", "The American intelligence agency that builds and runs spy satellites. It is buying a network of hundreds of them from SpaceX.", 1, 0),
 ("plaasf", "People's Liberation Army Aerospace Force", "mil", "China", "Beijing", W + "People%27s_Liberation_Army_Aerospace_Force", "The branch of China's armed forces responsible for military satellites and launch sites, formed in 2024 from an earlier force.", 1, 0),
 ("vks", "Russian Aerospace Forces", "mil", "Russia", "Moscow", W + "Russian_Aerospace_Forces", "The branch of Russia's armed forces that includes its space troops and operates military satellites and the Plesetsk launch site.", 0, 0),
 # ---- launch companies
 ("spacex", "SpaceX (Space Exploration Technologies)", "lau", "United States", "Starbase", "https://www.spacex.com/", "The largest launch company and, through Starlink, the largest satellite operator. It launched 85 per cent of the satellites sent to orbit in 2025 and owns 63 per cent of those working. It has been listed on the Nasdaq exchange since June 2026, with about 82 per cent of the votes held by its founder.", 1, 0),
 ("ula", "United Launch Alliance", "lau", "United States", "Centennial", "https://www.ulalaunch.com/", "A launch company owned jointly by Boeing and Lockheed Martin. For years it was the only firm allowed to launch American military satellites.", 0, 0),
 ("blue", "Blue Origin", "lau", "United States", "Kent", "https://www.blueorigin.com/", "The rocket company owned by the founder of Amazon. It flies paying passengers to the edge of space and builds a Moon lander for NASA.", 0, 0),
 ("rocketlab", "Rocket Lab", "lau", "United States", "Long Beach", "https://www.rocketlabusa.com/", "An American-headquartered company founded in New Zealand. It launches small rockets from the Mahia Peninsula in New Zealand and from Virginia.", 0, 1),
 ("ariane", "Arianespace", "lau", "France", "Evry", "https://www.arianespace.com/", "Europe's launch company, which flies the Ariane and Vega rockets from Kourou. It made seven launches in 2025.", 0, 0),
 ("casc", "China Aerospace Science and Technology Corporation", "lau", "China", "Beijing", "https://english.spacechina.com/", "The Chinese state corporation that builds and launches the Long March rockets and most of China's satellites.", 1, 0),
 # ---- satellite operators
 ("amazon", "Amazon Leo (formerly Project Kuiper)", "sat", "United States", "Redmond", "https://www.aboutamazon.com/what-we-do/devices-services/project-kuiper", "Amazon's satellite internet network, licensed for 3,236 satellites with more approved. It has bought launches from several companies, SpaceX among them.", 1, 0),
 ("eutelsat", "Eutelsat OneWeb", "sat", "France", "Paris", "https://www.eutelsat.com/", "A French-based operator of television satellites that merged in 2023 with the British-based OneWeb, whose low-orbit network has 683 working satellites.", 0, 0),
 ("ses", "SES", "sat", "Luxembourg", "Betzdorf", "https://www.ses.com/", "A Luxembourg operator of television and data satellites in higher orbits, among the largest of the older satellite companies.", 0, 1),
 ("satnet", "China Satellite Network Group (Guowang)", "sat", "China", "Xiong'an", W + "Guowang", "The Chinese state company building the Guowang network, filed for 12,992 satellites.", 1, 0),
 ("spacesail", "Shanghai Spacecom Satellite Technology (Qianfan)", "sat", "China", "Shanghai", W + "Qianfan", "The Shanghai-backed company building the Qianfan network, also called Thousand Sails, planned for more than 15,000 satellites.", 0, 0),
 ("planet", "Planet Labs", "sat", "United States", "San Francisco", "https://www.planet.com/", "Operates the largest fleet of Earth-imaging satellites and sells daily pictures of the whole planet to companies and governments.", 0, 1),
 ("iridium", "Iridium Communications", "sat", "United States", "McLean", "https://www.iridium.com/", "Operator of a satellite telephone network. One of its satellites was destroyed in 2009 in the first accidental collision between two satellites.", 0, 1),
 # ---- contractors
 ("boeing", "Boeing", "con", "United States", "Arlington", "https://www.boeing.com/space", "Builds the core stage of NASA's Moon rocket under cost-plus contracts, and military and communications satellites.", 0, 0),
 ("lockheed", "Lockheed Martin", "con", "United States", "Bethesda", "https://www.lockheedmartin.com/en-us/capabilities/space.html", "The largest American arms maker. It builds NASA's Orion crew capsule, GPS satellites and missile-warning satellites.", 1, 0),
 ("northrop", "Northrop Grumman", "con", "United States", "Falls Church", "https://www.northropgrumman.com/space", "Builds the solid boosters of NASA's Moon rocket and a large share of American military satellites.", 0, 0),
 ("l3h", "L3Harris Technologies", "con", "United States", "Melbourne FL", "https://www.l3harris.com/", "A maker of military satellite sensors and, since buying Aerojet Rocketdyne in 2023, of the engines for NASA's Moon rocket.", 0, 1),
 ("airbus", "Airbus Defence and Space", "con", "Germany", "Munich", "https://www.airbus.com/en/space", "The space arm of Europe's largest aerospace company. It builds satellites for governments and operators and half-owns the maker of the Ariane rockets.", 0, 0),
 ("thales", "Thales Alenia Space", "con", "France", "Cannes", "https://www.thalesaleniaspace.com/", "A French and Italian satellite maker, a main supplier to European governments.", 0, 1),
 # ---- Moon and memorial firms
 ("interlune", "Interlune", "moon", "United States", "Seattle", "https://www.interlune.space/", "A company founded to extract helium-3 from the Moon. In 2025 it agreed the first commercial sale of a resource from beyond the Earth.", 0, 0),
 ("astrobotic", "Astrobotic Technology", "moon", "United States", "Pittsburgh", "https://www.astrobotic.com/", "A builder of Moon landers paid by NASA to deliver cargo. Its first lander, in January 2024, carried memorial capsules and failed on the way.", 0, 1),
 ("celestis", "Celestis", "moon", "United States", "Houston", "https://www.celestis.com/", "A company that sells memorial spaceflights carrying human ashes and DNA to orbit, the Moon and beyond.", 0, 1),
 # ---- trackers, auditors, courts, communities
 ("esasdo", "European Space Agency, Space Debris Office", "watch", "Germany", "Darmstadt", "https://www.esa.int/Space_Safety/Space_Debris", "Publishes the yearly Space Environment Report and the standing estimates of how much debris is in orbit.", 0, 0),
 ("cfa", "Center for Astrophysics | Harvard & Smithsonian", "watch", "United States", "Cambridge MA", "https://planet4589.org/", "Home institution of the astronomer Jonathan McDowell, whose public catalogue and reading of the radio registry are widely used to count satellites and filings.", 0, 1),
 ("swf", "Secure World Foundation", "watch", "United States", "Broomfield", "https://www.swfound.org/", "A research foundation on the safe use of space. It follows the United Nations committee and keeps a public record of anti-satellite weapons tests.", 0, 0),
 ("gao", "Government Accountability Office", "watch", "United States", "Washington", "https://www.gao.gov/", "The auditors of the United States Congress. In 2022 they found the telephone regulator had recorded no reason for exempting satellite fleets from environmental review.", 0, 0),
 ("nasaoig", "NASA Office of Inspector General", "watch", "United States", "Washington", "https://oig.nasa.gov/", "The independent auditor inside NASA. It put the cost of the Artemis programme at 93 billion dollars and of each Moon rocket launch at 4.1 billion.", 0, 0),
 ("osi", "Outer Space Institute", "watch", "Canada", "Vancouver", "https://outerspaceinstitute.ca/", "A network of researchers based at the University of British Columbia. It publishes the measure of how many days would pass before a collision if satellites stopped steering.", 0, 1),
 ("iacourt", "Inter-American Court of Human Rights", "watch", "Costa Rica", "San Jose CR", "https://www.corteidh.or.cr/", "The human rights court of the Americas. In 2025 it ruled for the communities displaced by Brazil's launch centre at Alcântara.", 0, 0),
 ("bryce", "BryceTech", "watch", "United States", "Alexandria", "https://brycetech.com/", "An American research firm that counts every orbital launch and the mass each provider lifts.", 0, 1),
 ("novaspace", "Novaspace", "watch", "France", "Paris", "https://nova.space/", "A consulting firm, formerly Euroconsult, that adds up the space budgets of governments each year.", 0, 1),
 ("sfound", "Space Foundation", "watch", "United States", "Colorado Springs", "https://www.spacefoundation.org/", "An American industry body that publishes the yearly figure for the size of the world's space economy.", 0, 1),
 ("noaacsl", "NOAA Chemical Sciences Laboratory", "watch", "United States", "Boulder", "https://csl.noaa.gov/", "The American government laboratory whose aircraft sampling found metals from burned-up spacecraft in the stratosphere.", 0, 0),
 ("iaucps", "IAU Centre for the Protection of the Dark and Quiet Sky", "watch", "United States", "Tucson", "https://cps.iau.org/", "An office set up by the world's astronomers in 2022 to measure the effect of satellite fleets on astronomy and ask operators to reduce it.", 0, 1),
 ("tongasat", "Tongasat", "watch", "Tonga", "Nuku'alofa", W + "Tongasat", "The company that filed for geostationary positions on behalf of Tonga from 1988 and rented them to foreign operators.", 0, 1),
 ("navajo", "Navajo Nation", "watch", "United States", "Window Rock", "https://www.navajo-nsn.gov/", "The largest Indigenous nation in the United States. Its president objected in 1998 and again in 2024 to human remains being sent to the Moon.", 0, 1),
]
