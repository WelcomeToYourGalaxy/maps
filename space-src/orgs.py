# -*- coding: utf-8 -*-
"""Free for All: the directory of bodies. Each sits in its head-office city."""

TYPES = [
 ["un", "World rule-keeper", "The United Nations office that holds the space treaties."],
 ["reg", "National licensing desks", "The national bodies that license launches, which is where the binding decisions are made."],
 ["agy", "Space agencies", "The civil agencies that spend public exploration budgets, and the smaller agencies the story names."],
 ["lab", "Mission laboratories", "The laboratories and design bureaus that build and fly the craft sent to the Moon and the planets."],
 ["mil", "Military", "The armed service that owns the main American launch bases."],
 ["lau", "Rocket companies", "The companies and state corporations that build the rockets and the crewed Moon landers."],
 ["con", "Contractors", "The older aerospace manufacturers that build the American Moon rocket and its crew capsule."],
 ["moon", "Moon, mining & memorial firms", "Companies selling landings, resources or memorial flights beyond Earth orbit."],
 ["watch", "Auditors, researchers, courts & communities", "The public auditors, researchers, courts and communities whose findings and cases the story rests on."],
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
 "Pasadena": (-118.1710, 34.2010), "Khimki": (37.4400, 55.9000), "Sagamihara": (139.3950, 35.5580), "Cedar Park": (-97.8200, 30.5200), "Huntington Beach": (-118.0000, 33.7000),
}

W = "https://en.wikipedia.org/wiki/"
# (key, name, type, country, city, url, description, most weight, smaller)
O = [
 ('unoosa', 'United Nations Office for Outer Space Affairs', 'un', 'Austria', 'Vienna', 'https://www.unoosa.org/', 'The United Nations office that serves the Committee on the Peaceful Uses of Outer Space and keeps the register of launched objects. The committee decides by consensus among 110 member countries. Neither body can license, inspect or penalise.', 1, 0),
 ('faa', 'Federal Aviation Administration, Office of Commercial Space Transportation', 'reg', 'United States', 'Washington', 'https://www.faa.gov/space', 'Licenses commercial launches in the United States. The law gives it the duty both to regulate commercial spaceflight and to encourage it.', 1, 0),
 ('cnsa', 'China National Space Administration', 'reg', 'China', 'Beijing', 'https://www.cnsa.gov.cn/english/', "The Chinese government body that represents the country's space programme abroad and licenses civil launches. It leads the International Lunar Research Station with Russia's agency.", 1, 0),
 ('nasa', 'National Aeronautics and Space Administration', 'agy', 'United States', 'Washington', 'https://www.nasa.gov/', 'The American civil space agency and the largest single buyer of civil space hardware in the world. It runs the Artemis programme and, with the State Department, the Artemis Accords.', 1, 0),
 ('roscosmos', 'Roscosmos', 'agy', 'Russia', 'Moscow', 'https://www.roscosmos.ru/', 'The Russian state space corporation, heir to the Soviet programme. It operates the launch sites at Plesetsk, Vostochny and, under lease from Kazakhstan, Baikonur.', 1, 0),
 ('esa', 'European Space Agency', 'agy', 'France', 'Paris', 'https://www.esa.int/', "The space agency of 23 European countries. It supplies the service module of NASA's Orion crew capsule and flies its own missions to Mars, Jupiter and comets.", 1, 0),
 ('isro', 'Indian Space Research Organisation', 'agy', 'India', 'Bengaluru', 'https://www.isro.gov.in/', "India's national space agency. It builds and launches its own rockets from Sriharikota, and its Chandrayaan-3 lander reached the Moon in August 2023.", 1, 0),
 ('jaxa', 'Japan Aerospace Exploration Agency', 'agy', 'Japan', 'Tokyo', 'https://global.jaxa.jp/', "Japan's national space agency. Japan passed a law in 2021 letting its companies own resources they extract in space.", 1, 0),
 ('cnes', "Centre National d'Etudes Spatiales", 'agy', 'France', 'Paris', 'https://cnes.fr/en', "The French space agency. It founded and still runs the launch site at Kourou in French Guiana, which Europe's rockets use.", 0, 0),
 ('aeb', 'Brazilian Space Agency', 'agy', 'Brazil', 'Brasilia', 'https://www.gov.br/aeb/', "Brazil's civil space agency. The launch centre at Alcântara is run by the air force.", 0, 1),
 ('lsa', 'Luxembourg Space Agency', 'agy', 'Luxembourg', 'Luxembourg', 'https://space-agency.public.lu/', 'Set up in 2018 after Luxembourg passed its law on owning space resources, to attract space companies to the country.', 0, 1),
 ('uaesa', 'UAE Space Agency', 'agy', 'United Arab Emirates', 'Abu Dhabi', 'https://space.gov.ae/', 'The space agency of the United Arab Emirates, which wrote ownership of space resources into its space law of 2019.', 0, 1),
 ('jpl', 'Jet Propulsion Laboratory', 'lab', 'United States', 'Pasadena', 'https://www.jpl.nasa.gov/', 'A NASA laboratory run by the California Institute of Technology. It built and flies most American craft sent to the planets, among them the rover collecting rock on Mars, and it runs the three antenna sites that talk to them.', 0, 0),
 ('lavochkin', 'Lavochkin Association', 'lab', 'Russia', 'Khimki', 'https://www.laspace.ru/', "The Russian design bureau for Moon and planetary craft since 1965. It built the Soviet Luna and Venera probes and builds Russia's Luna landers.", 0, 0),
 ('isas', 'Institute of Space and Astronautical Science', 'lab', 'Japan', 'Sagamihara', 'https://www.isas.jaxa.jp/en/', "The science arm of Japan's space agency. It flew the Hayabusa craft that brought asteroid samples to Earth and the lander that reached the Moon in January 2024.", 0, 1),
 ('ussf', 'United States Space Force', 'mil', 'United States', 'Arlington', 'https://www.spaceforce.mil/', "The American armed service for space, created in December 2019. It owns the launch bases at Cape Canaveral and Vandenberg, which companies use as tenants, and keeps the public catalogue this map's launch counts come from.", 0, 0),
 ('spacex', 'SpaceX (Space Exploration Technologies)', 'lau', 'United States', 'Starbase', 'https://www.spacex.com/', 'The largest launch company. NASA chose its Starship as the first lander of the Artemis Moon programme, at 2.89 billion dollars, and it builds and tests the rocket at Starbase in Texas. It has been listed on the Nasdaq exchange since June 2026, with about 82 per cent of the votes held by its founder.', 1, 0),
 ('blue', 'Blue Origin', 'lau', 'United States', 'Kent', 'https://www.blueorigin.com/', 'The rocket company owned by the founder of Amazon. NASA chose it in May 2023 to build a second Moon lander, at 3.4 billion dollars.', 1, 0),
 ('casc', 'China Aerospace Science and Technology Corporation', 'lau', 'China', 'Beijing', 'https://english.spacechina.com/', "The Chinese state corporation that builds and launches the Long March rockets and China's Moon and Mars craft.", 1, 0),
 ('boeing', 'Boeing', 'con', 'United States', 'Arlington', 'https://www.boeing.com/space', "Builds the core stage of NASA's Moon rocket under cost-plus contracts.", 1, 0),
 ('lockheed', 'Lockheed Martin', 'con', 'United States', 'Bethesda', 'https://www.lockheedmartin.com/en-us/capabilities/space.html', "The largest American arms maker. It builds NASA's Orion crew capsule.", 1, 0),
 ('northrop', 'Northrop Grumman', 'con', 'United States', 'Falls Church', 'https://www.northropgrumman.com/space', "Builds the solid boosters of NASA's Moon rocket.", 1, 0),
 ('airbus', 'Airbus Defence and Space', 'con', 'Germany', 'Munich', 'https://www.airbus.com/en/space', "The space arm of Europe's largest aerospace company. It builds the service module that powers NASA's Orion crew capsule.", 0, 0),
 ('interlune', 'Interlune', 'moon', 'United States', 'Seattle', 'https://www.interlune.space/', 'A company founded to extract helium-3 from the Moon. In 2025 it agreed the first commercial sale of a resource from beyond the Earth.', 0, 0),
 ('astrobotic', 'Astrobotic Technology', 'moon', 'United States', 'Pittsburgh', 'https://www.astrobotic.com/', 'A builder of Moon landers paid by NASA to deliver cargo. Its first lander, in January 2024, carried memorial capsules and failed on the way.', 0, 1),
 ('intuitive', 'Intuitive Machines', 'moon', 'United States', 'Houston', 'https://www.intuitivemachines.com/', "Built the first company lander to reach the Moon's surface, in February 2024, under a NASA delivery contract. Its first two landers ended on their sides.", 0, 0),
 ('firefly', 'Firefly Aerospace', 'moon', 'United States', 'Cedar Park', 'https://fireflyspace.com/', 'Its Blue Ghost lander set down upright on the Moon in March 2025 under a NASA delivery contract.', 0, 1),
 ('ispace', 'ispace', 'moon', 'Japan', 'Tokyo', 'https://ispace-inc.com/', 'A Japanese company that has tried twice to land on the Moon. Both landers crashed, in April 2023 and June 2025.', 0, 1),
 ('celestis', 'Celestis', 'moon', 'United States', 'Houston', 'https://www.celestis.com/', 'A company that sells memorial spaceflights carrying human ashes and DNA to orbit, the Moon and beyond.', 0, 1),
 ('swf', 'Secure World Foundation', 'watch', 'United States', 'Broomfield', 'https://www.swfound.org/', 'A research foundation on the safe use of space. It follows the work of the United Nations space committee.', 0, 0),
 ('nasaoig', 'NASA Office of Inspector General', 'watch', 'United States', 'Washington', 'https://oig.nasa.gov/', 'The independent auditor inside NASA. It put the cost of the Artemis programme at 93 billion dollars and of each Moon rocket launch at 4.1 billion, and in 2026 put the Moon landers at more than 18 billion.', 0, 0),
 ('iacourt', 'Inter-American Court of Human Rights', 'watch', 'Costa Rica', 'San Jose CR', 'https://www.corteidh.or.cr/', "The human rights court of the Americas. In 2025 it ruled for the communities displaced by Brazil's launch centre at Alcântara.", 0, 0),
 ('novaspace', 'Novaspace', 'watch', 'France', 'Paris', 'https://nova.space/', 'A consulting firm, formerly Euroconsult, that adds up the space budgets of governments each year.', 0, 1),
 ('navajo', 'Navajo Nation', 'watch', 'United States', 'Window Rock', 'https://www.navajo-nsn.gov/', 'The largest Indigenous nation in the United States. Its president objected in 1998 and again in 2024 to human remains being sent to the Moon.', 0, 1),
]
