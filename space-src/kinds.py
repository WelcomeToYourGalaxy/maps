# -*- coding: utf-8 -*-
"""Who Runs Space: the kinds every organisation on the map is sorted into. One list for all of them, large dots and small.
FAM    the six families, each with one colour on each basemap (FAMCOL)
KINDS  key, name, what it means, family
PL     kinds for bodies in orgs.py that differ from the kind written there
SORT   kinds for the other bodies, by name; a name missing here keeps the default of its source in build.py"""
FAM = ["Public bodies", "Companies", "Science and ground control", "Money, law and influence", "Workers and critics", "People"]
FAMCOL = {"night": ["#8fb0e6", "#a6d2c2", "#e6eef4", "#bba4e0", "#d8929a", "#c4e0ee"], "outlines": ["#8fabd0", "#b3c9ae", "#eceff1", "#b6a5d2", "#d49292", "#d5dbe0"],
          "satellite": ["#a9c3ee", "#bfe0a8", "#f4f1e8", "#cfb0e8", "#e79c96", "#f6f3ea"], "atlas": ["#234a7c", "#2f6340", "#6e97a8", "#6b3f82", "#a24644", "#1f2a1c"], "hell": ["#b4c2e0", "#f4ded8", "#93bcbc", "#cda2d8", "#e2706c", "#fbeee9"]}
KINDS = [
 ["intl", "Groups of countries", "Bodies that several governments run or sit in together.", 0],
 ["agy", "Space agencies", "The government agencies that hold the public money and decide what flies.", 0],
 ["cen", "Agency centres and offices", "The public centres the agencies run, where spacecraft and rockets are designed, managed and tested, and their offices abroad.", 0],
 ["go", "Ministries, regulators and auditors", "The offices that write the rules, give the licences, hold the money and check the accounts.", 0],
 ["mi", "Military", "Commands, launch bases, military laboratories and buying agencies.", 0],
 ["ra", "Launch site owners and test ranges", "The bodies that own or run launch and test sites.", 0],
 ["st", "Standards bodies", "The bodies that agree technical and safety standards.", 0],
 ["lau", "Rocket builders and launch sellers", "The companies and state corporations that build rockets and crewed Moon landers, or sell flights on them.", 1],
 ["lab", "Spacecraft and station builders", "The laboratories, design bureaus and companies that build capsules, space stations, tugs and the craft sent to the Moon and the planets.", 1],
 ["con", "Contractors and suppliers", "The firms that supply the parts, software and staff: engines, arms, suits, electronics and much else.", 1],
 ["moon", "Moon, mining and passenger firms", "Companies selling cargo landings, Moon cars, resources, passenger flights, weightless flights or memorial flights.", 1],
 ["fac", "Factories and test stands", "The plants where rockets and engines are made and the stands where they are fired on the ground.", 1],
 ["tr", "Transport", "Firms and bases that carry rockets and spacecraft by air and sea.", 1],
 ["ga", "Fuel and gas suppliers", "Makers of rocket propellant and industrial gases.", 1],
 ["cn", "Builders and architects", "Firms that design and build launch pads, factories and planned bases.", 1],
 ["gnd", "Control rooms, antennas, training and archives", "Where craft are steered, heard from and tracked, where crews train, and where samples and data are kept.", 2],
 ["re", "Laboratories and observatories", "Research institutes, test laboratories, telescopes, and the drug and materials firms that experiment in orbit.", 2],
 ["un", "Universities", "Universities known for teaching or research in spaceflight.", 2],
 ["fi", "Money, insurance and analysts", "Funds, insurers, research councils and consultants.", 3],
 ["la", "Law firms", "Firms with lawyers who work on space.", 3],
 ["il", "Space law schools and centres", "University centres and societies for the law of space.", 3],
 ["th", "Policy institutes", "Research bodies that advise governments and press for policies. Some are paid by the industry.", 3],
 ["as", "Associations and lobbies", "Trade groups, learned societies and public campaigns for spaceflight.", 3],
 ["sp", "Start-up programmes", "Programmes and business parks that prepare new firms, many with public money.", 3],
 ["fa", "Trade fairs and meetings", "Where deals are made.", 3],
 ["ne", "News and trade press", "Papers and sites that cover the industry.", 3],
 ["mu", "Museums", "Museums and visitor centres.", 3],
 ["tu", "Trade unions", "Unions of the people who build and run spacecraft.", 4],
 ["wa", "Critics and watchdogs", "Residents, campaigners and researchers who oppose or question parts of the industry.", 4],
 ["ppl", "People", "The heads of the agencies and companies, and the crews of Artemis II and Artemis III. Each is drawn as a ring beside the body they lead or work for.", 5],
]
KEY = {"mil": "mi", "watch": "go"}   # kinds of orgs.py that are part of a wider kind here
PL = {"Novaspace": "fi", "Vast": "lab", "Axiom Space": "lab", "Starlab Space": "lab"}
_S = {
 "lau": """HKK; Keka Aerospace; Microcosm; SR Space; Black Sky Aerospace; Destinus; European Launch Vehicle; Gilmour Space Technologies; Innospace; Perigee Aerospace; Zero 2 Infinity; Spaceflight, Inc.; Astra; Antrix Corporation;
 China Aerospace Science and Industry Corporation Limited; Convair; Eurockot Launch Services; Exolaunch; Generation Orbit Launch Services; IHI Aerospace; ISC Kosmotras; International Launch Services; LinkSpace; Northrop Grumman Space Systems;
 OHB COSMOS International Launch Services GmbH; OneSpace; Orbex; Phantom Space Corporation; S7 Space; SL Aerospace; Skyrora; Space One; SpinLaunch; Starsem; Vector Space Systems; Virgin Orbit; Vox Space; Armadillo Aerospace; Dawn Aerospace;
 McDonnell Douglas; Production Corporation Polyot; Radian Aerospace; Swiss Space Systems; Galaxy Express Corporation; ABL Space Systems; Alcântara Cyclone Space; CASIC Fourth Academy; China Great Wall Industry Corporation; Deep Blue Aerospace;
 E'Prime Aerospace; ExPace; HyImpulse; IAI MLM Division; Interstellar Technologies; Latitude; Launcher; MaiaSpace; Makeyev Rocket Design Bureau; Moscow Institute of Thermal Technology; NPO Mashinostroyeniya; Orbital Sciences Launch Systems Group;
 Orienspace; Rocketplane Kistler; Sea Launch; Space Transportation (Lingkong Tianxing); Space Vector Corporation; Yuzhmash; Yuzhnoye Design Bureau; KB Salyut""",
 "lab": """ClearSpace; Dhruva Space; D-Orbit; Exotrail; Hemeria; Lanteris Space Systems; Maxar Technologies; Carlo Gavazzi Space; Quantum Space; Space Forge; True Anomaly; Reflect Orbital; Starcloud; ALE; Alcatel Space; Blue Canyon Technologies;
 Defense Systems, Inc.; Hughes Aircraft Company; Lockheed Martin Space; McDonnell Aircraft Corporation; OHB SE; Satrec Initiative; Spectrum Astro; Varda Space Industries; Argotec; Gravitics; Inversion Space; Katalyst Space Technologies; SpaceLogistics;
 Voyager Technologies; Above: Space Development; Airbus Defence and Space, Friedrichshafen; Airbus Defence and Space, Stevenage; Airbus Defence and Space, Toulouse; Astroscale; Astroscale U.S.; Bigelow Aerospace; Impulse Space; Mitsubishi Electric;
 Molniya Research and Industrial Corporation; Momentus; Northrop Grumman Space Technology; Orbit Fab; Thales Alenia Space Italy; Tyvak International; Ball Aerospace; Boeing Defense, Space & Security; Boeing, Huntsville; Boeing Space and Security, Seal Beach;
 Lockheed Martin, Sunnyvale""",
 "moon": "Galactic Suite Design; Novespace; Space Adventures; Spacebit; The Spaceship Company; XCOR Aerospace; Planetary Resources; PTScientists; Scaled Composites; SpaceIL; Masten Space Systems",
 "fac": """Regulus; Orbital Propulsion Centre; Aerojet Redmond; Aerojet Sacramento; Snecma Evry-Corbeil; Snecma Gennevilliers; Snecma Le Creusot; Snecma Villaroche; Kawasaki Heavy Industries, Gifu Works; Kawasaki Heavy Industries, Nagoya Works; Avio, Turin;
 EADS Astrium Aquitaine; EADS Astrium Ottobrunn; EADS Astrium Trauen; Moog, Chatsworth; Krasnoyarsk Machine-Building Plant; Motorostroitel; NASA White Sands Test Facility""",
 "gnd": """Kongsberg Satellite Services; Leaf Space; Sfera Technologies; Telespazio; Telespazio Germany; Telespazio France; Space Norway; SpaceAble; LeoLabs; ExoAnalytic Solutions; NorthStar Earth and Space; Slingshot Aerospace; Japan Manned Space Systems (JAMSS);
 German Space Operations Center; ISRO Telemetry, Tracking and Command Network; JAXA Katsuura Tracking Station; JAXA Masuda Tracking Station; JAXA Okinawa Tracking Station""",
 "cen": "CNES Launch Vehicle Directorate; CNES Toulouse Space Centre; ESA ESRIN; European Space Security and Education Centre; JAXA Bangkok Office; JAXA Houston Office; JAXA Nagoya Office",
 "ra": "Maritime Launch Services; Southern Launch; Swedish Space Corporation; Space Florida", "re": "Aerospace Research Institute; Fluid Mechanics Institute - Institut de mécanique des fluides de Lille; Space Dynamics Laboratory; Joint Research Centre of the European Commission",
 "intl": "African Space Agency; European Union Agency for the Space Programme", "un": "Scientific Workgroup for Rocketry and Spaceflight", "as": "ASTech aerospace technologies cluster", "mi": "Army Ballistic Missile Agency", "ga": "SNPE", "cn": "Shimizu Corporation; Clemessy SA"}
SORT = {}
for _k, _v in _S.items():
    for _n in _v.replace("\n", " ").split(";"):
        _n = _n.strip(); assert _n and _n not in SORT, _n; SORT[_n] = _k
