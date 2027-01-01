# -*- coding: utf-8 -*-
"""Who Runs Space: the story. The infrastructure of the industry from the top down, one level to a part: groups of countries,
space agencies, builders, factories and test stands, launch sites, control rooms and antennas, and the land beside the pads.
Each slide is one paragraph about a standing part: what it is, where it is, who owns it, what it connects to. No missions, deals,
budgets, launch counts or plans. The sixth argument of F is the chapter's own one-line recap; the page shows it at the top of the chapter that follows."""
from common import *

FLOWS = []

# =====================================================================================  LEVEL 1
FLOWS.append(F("top", 0, "Groups of Countries",
 "The few bodies through which countries share space work.",
 """
The space industry is stacked in seven levels: groups of countries, national space agencies, the builders, their factories and test stands, the launch sites, the control rooms and antennas, and the land beside the pads. This story goes down one level at a time. Nobody is in charge at the top. What sits there is a handful of bodies through which countries share the work.
""",
 "",
 "Countries share the work through coordinating bodies, two Moon groups and one European agency.",
 [
  S("The Coordinating Bodies", """
Space agencies meet through a few standing bodies. In the International Space Exploration Coordination Group, 27 agencies show each other their plans. In the Consultative Committee for Space Data Systems, formed in 1982, 11 agencies agree on common formats for radio signals and data, so that one country's antennas can talk to another country's spacecraft. The International Astronautical Federation in Paris brings agencies, companies and universities together, and the United Nations Office for Outer Space Affairs in Vienna serves the committee where governments meet. None of them owns a rocket, a launch pad or an antenna.
""", w=1, cam=(10, 45), pins=[("Paris", "International Astronautical Federation, Paris"), ("Vienna", "United Nations space office, Vienna")], src=ISECG, pl=["iaf", "unoosa"]),
  S("The Two Moon Groups", """
Countries that want a part in going to the Moon have joined one of two groups. The United States leads Artemis, and 79 countries have signed up. NASA supplies the rocket and the crew capsule, and partners supply parts. The European Space Agency pays for the module that powers the capsule, which Airbus builds in Bremen. Japan is developing a Moon rover with Toyota. Canada's MDA Space builds robot arms. China and Russia lead the other group, the International Lunar Research Station, which has 13 countries. Kazakhstan, Serbia, Thailand and Senegal are in both.
""", y="2026", data="teams", cam=(40, 35), src=KAZ, pl=["nasa", "esa", "airbus", "jaxa", "toyota", "csa", "mda", "cnsa", "roscosmos"]),
  S("Europe's Shared Agency", """
Europe is the one place where countries run a single agency together. The European Space Agency has 23 member countries, which pay into it and decide on its programmes. Its head office is in Paris, its engineering centre in Noordwijk in the Netherlands, its control room in Darmstadt and its astronaut centre in Cologne, both in Germany. It has no rocket factories. It pays companies such as Airbus, Thales Alenia Space and ArianeGroup to build for it, and its rockets leave from Kourou in French Guiana.
""", y="Today", p="Europe", at=(7, 50), z=3.9, pins=[("Paris", "Head office, Paris"), ("Noordwijk", "Engineering centre, Noordwijk"), ("Darmstadt", "Control room, Darmstadt"), ("Cologne", "Astronaut centre, Cologne")], add=["France", "Germany", "Netherlands"], src=ESABUD,
    pl=["esa", "estec", "esoc", "eac", "airbus", "thales", "arianegroup"]),
 ],
 src=[{"t": "NASA, International Space Exploration Coordination Group", "u": ISECG}, {"t": "Consultative Committee for Space Data Systems, About", "u": CCSDS},
      {"t": "Wikipedia, Artemis Accords (list of signatories, read 30 December 2026)", "u": ARTWIKI}, {"t": "Wikipedia, International Lunar Research Station (list of members, read 30 December 2026)", "u": ILRSWIKI},
      {"t": "Space.com, on the European Space Agency and its 23 member states (November 2025)", "u": ESABUD}]))

# =====================================================================================  LEVEL 2
FLOWS.append(F("agencies", 1, "The Space Agencies",
 "Six agencies pay for most of it. Each is a network of centres with its own jobs.",
 """
A space agency is the part of a government that is given the space budget. It chooses what gets built and who builds it, and it runs the public centres where spacecraft are designed, tested, launched and flown.
""",
 "",
 "Six agencies pay for most of the industry, and each runs its own set of centres.",
 [
  S("The Paymasters", """
The paymasters are the space agencies of the United States, China, Russia, Europe, India and Japan. NASA, in Washington, is the largest and is headed by Jared Isaacman. Shan Zhongde heads the China National Space Administration in Beijing, Dmitry Bakanov heads Roscosmos in Moscow, Josef Aschbacher heads the European Space Agency in Paris, V. Narayanan heads the Indian Space Research Organisation in Bengaluru, and Hiroshi Yamakawa heads the Japan Aerospace Exploration Agency in Tokyo. Almost every factory, launch site and antenna further down either belongs to one of the six or has one as its main customer.
""", y="December 2026", cam=(60, 40), pins=[("Washington", "NASA, Washington"), ("Beijing", "China National Space Administration, Beijing"), ("Moscow", "Roscosmos, Moscow"), ("Paris", "European Space Agency, Paris"), ("Bengaluru", "Indian Space Research Organisation, Bengaluru"), ("Tokyo", "Japan Aerospace Exploration Agency, Tokyo")],
    add=["United States", "China", "Russia", "India", "Japan"], src=ISAAC,
    pl=["nasa", "cnsa", "roscosmos", "esa", "isro", "jaxa", "p_isaacman", "p_shan", "p_bakanov", "p_aschbacher", "p_narayanan", "p_yamakawa"]),
  S("NASA's Ten Centres", """
NASA is a head office in Washington and ten field centres, each with its own job. Johnson, in Houston, is home to the astronauts and the crew control room. Kennedy, in Florida, launches. Marshall, in Huntsville, Alabama, manages the big rockets. Stennis, in Mississippi, tests engines. The Jet Propulsion Laboratory, in Pasadena, builds and flies robot craft, and the California Institute of Technology manages it for NASA. Goddard, in Maryland, builds science craft and telescopes. Glenn, in Ohio, works on engines and power, and Ames, Langley and Armstrong, in California and Virginia, do research, much of it on aircraft.
""", y="Today", p="United States", at=(-98, 37), z=2.9, pins=[("JSC", "Johnson"), ("KSC", "Kennedy"), ("Huntsville", "Marshall"), ("Stennis", "Stennis"), ("Pasadena", "Jet Propulsion Laboratory"), ("Greenbelt", "Goddard"), ("Cleveland", "Glenn"), ("Moffett Field", "Ames"), ("Hampton", "Langley"), ("Edwards", "Armstrong")],
    add=["United States"], src=NASAFAC, pl=["nasa", "jsc", "ksc", "msfc", "stennis", "jpl", "goddard", "glenn", "ames", "langley", "armstrong"]),
  S("How the Other Agencies Are Laid Out", """
China splits the work. The China National Space Administration speaks for the programme abroad, and the China Manned Space Agency runs the crewed side and, since 2026, the Moon programme. Russia has one body, Roscosmos, that is agency and manufacturer together. India's agency designs its rockets in Thiruvananthapuram, tests engines at Mahendragiri, builds spacecraft in Bengaluru and launches from Sriharikota. Japan's agency trains crews and runs its control rooms in Tsukuba, has its science institute in Sagamihara and launches from Tanegashima. France and Canada keep agencies of their own beside the shared European one: France's runs the launch site at Kourou, and Canada's is known for robot arms.
""", y="Today", cam=(95, 30), p="China, Russia, India and Japan", at=(95, 35), z=1.8, pins=[("Beijing", "Beijing"), ("Moscow", "Moscow"), ("Thiruvananthapuram", "Rocket design, Thiruvananthapuram"), ("Bengaluru", "Spacecraft, Bengaluru"), ("Sriharikota", "Launch site, Sriharikota"), ("Tsukuba", "Tsukuba"), ("Tanegashima", "Launch site, Tanegashima")],
    add=["China", "Russia", "India", "Japan", "France", "Canada"], src=ISROCEN, pl=["cnsa", "cmsa", "roscosmos", "isro", "vssc", "iprc", "ursc", "jaxa", "tsukuba", "isas", "cnes", "csa"]),
 ],
 src=[{"t": "Wikipedia, NASA facilities", "u": NASAFAC}, {"t": "National Remote Sensing Centre, list of Indian Space Research Organisation centres", "u": ISROCEN},
      {"t": "Pandaily, on the merger of China's crewed and robotic Moon programmes (August 2026)", "u": CNMERGE}, {"t": "CBS News, Jared Isaacman confirmed as NASA administrator", "u": ISAAC}]))

# =====================================================================================  LEVEL 3
FLOWS.append(F("builders", 2, "The Builders",
 "The companies and state corporations that make the hardware, and who owns it once it is made.",
 """
Agencies build little of the hardware themselves. In the United States, Europe and Japan they pay companies. In China and Russia the builders belong to the state, and India's agency builds its own rockets.
""",
 "",
 "State corporations build for China and Russia, and companies build for everyone else. Two American companies own the Moon landers.",
 [
  S("The Rocket Builders", """
A handful of firms build the large rockets. In the United States, Boeing and Northrop Grumman are the main builders of NASA's Space Launch System, SpaceX builds the Falcon Heavy and Starship, Blue Origin builds the New Glenn, and United Launch Alliance, owned half each by Boeing and Lockheed Martin, builds the Vulcan. In China the China Aerospace Science and Technology Corporation builds the Long March rockets. In Europe ArianeGroup, owned by Airbus and Safran, builds the Ariane 6, and its subsidiary Arianespace sells the flights. In Japan Mitsubishi Heavy Industries builds the H3. In Russia the Progress centre in Samara builds the Soyuz. In India the space agency builds its own.
""", w=1, cam=(20, 45), src=ROSSTR, pl=["boeing", "northrop", "spacex", "blue", "ula", "lockheed", "casc", "arianegroup", "arianespace", "mhi", "progress", "isro"]),
  S("The Moon Rocket: One Owner, Four Contractors", """
NASA's Space Launch System, and the Orion capsule on top of it, belong to the government, and four American contractors build them. Boeing makes the rocket's core stage. Northrop Grumman makes its two boosters. Aerojet Rocketdyne, part of L3Harris, makes its engines. Lockheed Martin makes Orion, the capsule the crew rides in. Airbus makes the module that powers Orion, which the European Space Agency pays for. NASA's Marshall centre in Huntsville manages the rocket and its Johnson centre in Houston manages the capsule.
""", y="Today", p="United States", at=(-98, 36), z=2.9, pins=[("Michoud", "Boeing: core stage, New Orleans"), ("Promontory", "Northrop Grumman: boosters, Utah"), ("Canoga Park", "Aerojet Rocketdyne: engines, Los Angeles"), ("Huntsville", "NASA Marshall: manages the rocket"), ("JSC", "NASA Johnson: manages the capsule")],
    add=["United States"], src=ORIONFAC, pl=["nasa", "boeing", "northrop", "aerojet", "lockheed", "airbus", "msfc", "jsc"]),
  S("Landers That Belong to the Companies", """
The craft that will carry astronauts down to the Moon are not NASA's. SpaceX and Blue Origin each design, build and own one, and NASA buys the trip. SpaceX's lander is a version of its Starship rocket, built at Starbase in Texas. Blue Origin's is called Blue Moon and is built beside the company's rocket factory on Merritt Island in Florida. Elon Musk founded and controls SpaceX, which Gwynne Shotwell runs day to day. Jeff Bezos founded and owns Blue Origin, and Dave Limp runs it.
""", y="Today", p="United States", at=(-92, 30), z=3.3, pins=[("Starbase", "SpaceX: Starship lander, Starbase"), ("Rocket Park", "Blue Origin: Blue Moon lander, Merritt Island")], add=["United States"], src=BLUEFAC,
    pl=["nasa", "spacex", "blue", "bluepark", "p_musk", "p_shotwell", "p_bezos", "p_limp"]),
  S("The State Corporations", """
In China and Russia the builders are branches of the state. The China Aerospace Science and Technology Corporation is made up of large divisions called academies. The China Academy of Launch Vehicle Technology builds the big rockets, the Shanghai Academy of Spaceflight Technology builds rockets and spacecraft, the Academy of Aerospace Liquid Propulsion Technology builds engines, and the China Academy of Space Technology builds spacecraft, including the Chang'e Moon landers. Roscosmos controls its builders in the same way: Progress for the Soyuz rocket, Khrunichev for the Angara, Energomash for engines, Energia for the Soyuz crew ship, and Lavochkin for Moon and planetary probes.
""", y="Today", p="China and Russia", at=(85, 48), z=2.1, pins=[("Beijing", "Beijing: rockets and spacecraft"), ("Shanghai", "Shanghai: rockets and spacecraft"), ("Xi'an", "Xi'an: engines"), ("Moscow", "Moscow region: capsules, engines, probes"), ("Samara", "Samara: Soyuz rocket")], add=["China", "Russia"], src=CASCSTR,
    pl=["casc", "calt", "sast", "aalpt", "cast", "roscosmos", "progress", "khrunichev", "energomash", "energia", "lavochkin"]),
  S("The Spacecraft Builders", """
Another set of builders makes the craft that go to the planets. In the United States, NASA's Jet Propulsion Laboratory built the Mars rovers Curiosity and Perseverance, Lockheed Martin built the Mars Reconnaissance Orbiter and the Juno craft at Jupiter, and the Johns Hopkins Applied Physics Laboratory built New Horizons, which flew past Pluto. In Russia, the Lavochkin Association built the later Luna and Venera probes. In Japan, NEC built the asteroid craft Hayabusa2 for the Institute of Space and Astronautical Science. In China, the China Academy of Space Technology built the Chang'e Moon landers. In Europe, Airbus built Mars Express and the Juice craft for Jupiter, and Thales Alenia Space built the Trace Gas Orbiter at Mars.
""", w=1, cam=(20, 45), src=MAKERS, pl=["jpl", "lockheed", "apl", "lavochkin", "nec", "isas", "cast", "airbus", "thales"]),
  S("The Smaller Firms", """
Below the large builders is a layer of smaller firms, each supplying one piece. Three American companies build landers that carry cargo to the Moon: Astrobotic in Pittsburgh, Intuitive Machines in Houston and Firefly Aerospace near Austin. Axiom Space in Houston makes the Moon suits. Astrolab in Hawthorne, California, and Lunar Outpost in Golden, Colorado, build the cars astronauts will drive. As with the crew landers, NASA buys the service and the companies own the machines. Other firms sell to private customers: Interlune in Seattle plans to dig helium-3, a gas used in very cold refrigeration, and its buyer is the Finnish refrigerator maker Bluefors. Celestis in Houston sells space on landers for human ashes.
""", y="Today", p="United States", at=(-98, 38), z=2.9, pins=[("Pittsburgh", "Astrobotic: cargo lander"), ("JSC", "Intuitive Machines: cargo lander; Axiom Space: suits"), ("Cedar Park", "Firefly Aerospace: cargo lander"), ("Hawthorne", "Astrolab: Moon car"), ("Golden", "Lunar Outpost: Moon car"), ("Seattle", "Interlune: helium-3")], add=["United States"], src=LTVNASA,
    pl=["astrobotic", "intuitive", "firefly", "axiom", "astrolab", "lunaroutpost", "interlune", "celestis"]),
 ],
 src=[{"t": "NASA, Orion management roles and facilities", "u": ORIONFAC}, {"t": "Blue Origin, Florida investment matches ambitious growth plans", "u": BLUEFAC},
      {"t": "China's Belt and Road portal, China Aerospace Science and Technology Corporation", "u": CASCSTR}, {"t": "New Space Economy, Russia's space governance (December 2025)", "u": ROSSTR},
      {"t": "Airbus, Exploration", "u": MAKERS}, {"t": "Lockheed Martin, Mission Support Area", "u": MAKLM}, {"t": "NEC, Hayabusa2", "u": MAKNEC}, {"t": "China Academy of Space Technology, Lunar Exploration", "u": MAKCAST}, {"t": "Thales Alenia Space, Exploring the Solar System", "u": MAKTAS},
      {"t": "NASA, Moon Base rovers and landers (26 May 2026)", "u": LTVNASA}, {"t": "Scientific American, on the Axiom Space suits (June 2026)", "u": SUITS}, {"t": "Bluefors, on its agreement with Interlune", "u": HE3}]))

# =====================================================================================  LEVEL 4
FLOWS.append(F("factories", 3, "Factories and Test Stands",
 "Where rockets are put together, where engines are fired before they fly, and how the pieces get to the pad.",
 """
Rockets are built in a small number of very large halls, often far from the launch site. Each engine is fired on a stand on the ground first, and the finished stages then travel by ship, train or road.
""",
 "",
 "Rockets come out of a small number of factories, and the largest pieces travel to the pad by sea.",
 [
  S("The Rocket Factories", """
NASA's rocket factory is the Michoud Assembly Facility in New Orleans, which the government owns and Boeing and Lockheed Martin work in. SpaceX builds its Falcon rockets at Hawthorne, California, and Starship at Starbase, Texas. Blue Origin's factory is on Merritt Island, Florida, and United Launch Alliance's is at Decatur, Alabama. Europe's Ariane 6 comes from Les Mureaux, near Paris, for the lower stage, Bremen for the upper stage and Italy for the boosters. China builds the Long March 5 in Tianjin, Russia the Soyuz in Samara, Japan the H3 at Tobishima, near Nagoya, and India designs and builds in Thiruvananthapuram.
""", w=1, cam=(-20, 42), pins=[("Michoud", "Space Launch System: New Orleans"), ("Hawthorne", "Falcon: Hawthorne"), ("Starbase", "Starship: Starbase"), ("Rocket Park", "New Glenn: Merritt Island"), ("Decatur", "Vulcan: Decatur"), ("Les Mureaux", "Ariane 6 lower stage: Les Mureaux"), ("Bremen", "Ariane 6 upper stage: Bremen"), ("Colleferro", "Ariane 6 boosters: Colleferro"), ("Tianjin", "Long March 5: Tianjin"), ("Samara", "Soyuz: Samara"), ("Tobishima", "H3: Tobishima"), ("Thiruvananthapuram", "India: Thiruvananthapuram")], src=MICHOUD,
    pl=["michoud", "hawthorne", "spacex", "bluepark", "decatur", "mureaux", "bremen", "avio", "tianjin", "progress", "tobishima", "vssc"]),
  S("The Test Stands", """
Before an engine flies it is bolted to a concrete stand and fired on the ground. NASA's stands are at the Stennis Space Center in Mississippi, where the engines of its Moon rocket are tested. SpaceX tests at McGregor, Texas, and Blue Origin in the desert near Van Horn, Texas. Europe uses Vernon in Normandy, where ArianeGroup builds its engines, and Lampoldshausen in Germany, run by the German Aerospace Center. India tests at Mahendragiri, near its southern tip.
""", w=1, cam=(-30, 38), pins=[("Stennis", "NASA: Stennis"), ("McGregor", "SpaceX: McGregor"), ("Van Horn", "Blue Origin: Van Horn"), ("Vernon", "ArianeGroup: Vernon"), ("Lampoldshausen", "Germany: Lampoldshausen"), ("Mahendragiri", "India: Mahendragiri")], src=ARGSITES,
    pl=["stennis", "mcgregor", "vanhorn", "vernon", "lampoldshausen", "iprc"]),
  S("Getting the Pieces to the Pad", """
The largest stages are too wide for trains, so they go by water. NASA's barge Pegasus carries the core of its Moon rocket from New Orleans to Florida, while the boosters come from Utah by rail. Europe's Ariane 6 crosses the Atlantic from Bremen and Le Havre to Kourou on the Canopée, a cargo ship with sails built for the job. China has two ships, Yuanwang 21 and 22, that take the Long March 5 from Tianjin to Hainan island. Japan ships the H3 from Tobishima to Tanegashima. Starship and the New Glenn skip most of this, because their factories stand next to or a few miles from their pads.
""", w=1, cam=(-45, 32), pins=[("Michoud", "New Orleans"), ("Promontory", "Utah"), ("KSC", "Kennedy Space Center"), ("Bremen", "Bremen"), ("Le Havre", "Le Havre"), ("Kourou", "Kourou"), ("Tianjin", "Tianjin"), ("Wenchang", "Wenchang, Hainan"), ("Tobishima", "Tobishima"), ("Tanegashima", "Tanegashima")],
    arcs=[("Michoud", "KSC"), ("Promontory", "KSC"), ("Bremen", "Kourou"), ("Le Havre", "Kourou"), ("Tianjin", "Wenchang"), ("Tobishima", "Tanegashima")], src=A6SHIP, pl=["michoud", "ksc", "mureaux", "bremen", "cnes", "tianjin", "tobishima"]),
 ],
 src=[{"t": "NASA, Michoud Assembly Facility", "u": MICHOUD}, {"t": "CoStar, the real estate behind SpaceX (2026)", "u": SPXFAC}, {"t": "French space agency, the Ariane 6 factories", "u": A6PARTS}, {"t": "ArianeGroup, its sites", "u": ARGSITES},
      {"t": "European Space Agency, Ariane 6 rocket ship docked (February 2024)", "u": A6SHIP}, {"t": "Spaceflight Now, on the Long March 5 factory and ships", "u": LM5SHIP}, {"t": "Mitsubishi Heavy Industries, launch services and plants", "u": H3PLANT},
      {"t": "NASA, Moon rocket core stage leaves the Stennis test stand", "u": STENNIS}, {"t": "NASA, booster segments arrive from Utah by train", "u": UTAHRAIL}, {"t": "Florida Today, on Blue Origin's Rocket Park", "u": BLUETRUCK}]))

# =====================================================================================  LEVEL 5
FLOWS.append(F("sites", 4, "The Launch Sites",
 "What a launch site is made of, who owns the main ones, and every site in the world.",
 """
A launch site is where the pieces are joined and sent up. It is the part of the industry most often owned by a government, even when a private company does the launching.
""",
 "",
 "Most launch sites belong to governments or armed forces, and companies use many of them as tenants.",
 [
  S("Inside a Launch Site, and Who Owns It", """
A launch site has a hall where the rocket is assembled, a pad with a tower, tanks for the fuel, a control room, tracking antennas, and empty sea or land under the rocket's path. The rings mark the 38 sites that have put something into orbit. Kennedy Space Center in Florida is NASA's, and SpaceX rents one of its pads. Cape Canaveral next door and Vandenberg in California are bases of the United States Space Force, where companies are tenants. Starbase in Texas belongs to SpaceX, and Mahia in New Zealand to Rocket Lab. Russia owns Vostochny and Plesetsk and rents Baikonur from Kazakhstan. France's space agency runs Kourou. China's four main sites, Jiuquan, Xichang, Taiyuan and Wenchang, belong to the central government, as Sriharikota does in India and Tanegashima in Japan.
""", y="Today", rings=1, cam=(10, 50), pins=[("KSC", "Kennedy and Cape Canaveral"), ("Vandenberg", "Vandenberg"), ("Starbase", "Starbase"), ("Mahia", "Mahia"), ("Vostochny", "Vostochny"), ("Plesetsk", "Plesetsk"), ("Baikonur", "Baikonur"), ("Kourou", "Kourou"), ("Jiuquan", "Jiuquan"), ("Xichang", "Xichang"), ("Taiyuan", "Taiyuan"), ("Wenchang", "Wenchang"), ("Sriharikota", "Sriharikota"), ("Tanegashima", "Tanegashima")], src=SITESWP,
    pl=["ksc", "ussf", "spacex", "rocketlab", "roscosmos", "cnes", "casc", "isro", "jaxa"]),
  S("Every Spaceport in the World", """
The map now shows every launch site on the public record: 229 in 58 countries and territories. Of these, 31 are in use for reaching orbit. Another 45 are open and are used for other flights or are waiting for a customer, 23 are planned or unfinished, and 130 are closed or have nothing on record today. Hover over a marker for what the site is and who it belongs to, where a source says.
""", y="As listed in December 2026", ports=1, cam=(75, 32), src=SITESWP, pl=["ussf"]),
 ],
 src=[{"t": "Wikipedia, List of rocket launch sites", "u": SITESWP}, {"t": "CelesTrak, satellite catalogue (the 38 sites)", "u": CELES}, {"t": "China Daily, on the state and commercial launch sites at Wenchang", "u": HAINAN}, {"t": "Federal Aviation Administration, spaceports by state", "u": FAASPT}]))

# =====================================================================================  LEVEL 6
FLOWS.append(F("ground", 5, "Control Rooms and Antennas",
 "The rooms spacecraft are flown from, the dishes that hear them, and the centres where crews train.",
 """
Once a craft has left the pad it depends on two things on the ground: a control room that flies it and antennas that carry its signal.
""",
 "",
 "A few control rooms and antenna sites fly and hear everything sent beyond Earth orbit.",
 [
  S("Control Rooms and Training Centres", """
NASA flies its crews from the Johnson Space Center in Houston, where its astronauts also train, and its robot craft from the Jet Propulsion Laboratory in Pasadena. The European Space Agency flies from Darmstadt and trains its astronauts in Cologne. Russia flies from Korolyov, outside Moscow, and trains at Star City nearby. China does both in Beijing. Japan does both in Tsukuba. India flies from Bengaluru.
""", w=1, cam=(20, 40), pins=[("JSC", "Houston: control and training"), ("Pasadena", "Pasadena: control"), ("Darmstadt", "Darmstadt: control"), ("Cologne", "Cologne: training"), ("Korolyov", "Korolyov: control"), ("Star City", "Star City: training"), ("Beijing", "Beijing: control and training"), ("Tsukuba", "Tsukuba: control and training"), ("Bengaluru", "Bengaluru: control")], src=CALTECH,
    pl=["jsc", "jpl", "esoc", "eac", "tsup", "starcity", "bacc", "tsukuba", "isro"]),
  S("The Antennas", """
It takes an antenna the size of a building to hear a faint signal from millions of kilometres away. NASA has three sites, at Goldstone in California, near Madrid in Spain and near Canberra in Australia, spaced around the world so that one always faces the craft as the Earth turns. The Jet Propulsion Laboratory runs them. Europe has three of its own, at New Norcia in Australia, Cebreros in Spain and Malargüe in Argentina. China listens from Jiamusi and Kashgar and from Neuquén in Argentina. Japan uses Usuda, in the mountains of Nagano, and India uses Byalalu, outside Bengaluru.
""", w=1, cam=(60, 10), pins=[("Goldstone", "NASA: Goldstone"), ("Madrid", "NASA: near Madrid"), ("Tidbinbilla", "NASA: near Canberra"), ("New Norcia", "Europe: New Norcia"), ("Cebreros", "Europe: Cebreros"), ("Malargue", "Europe: Malargüe"), ("Jiamusi", "China: Jiamusi"), ("Kashgar", "China: Kashgar"), ("Neuquen", "China: Neuquén"), ("Usuda", "Japan: Usuda"), ("Byalalu", "India: Byalalu")], src=DSNWP,
    pl=["jpl", "goldstone", "madrid", "canberra", "newnorcia", "cebreros", "malargue", "jiamusi", "kashgar", "neuquen", "usuda", "byalalu"]),
 ],
 src=[{"t": "Wikipedia, NASA Deep Space Network", "u": DSNWP}, {"t": "Wikipedia, ESTRACK", "u": ESTRACK}, {"t": "Wikipedia, Chinese Deep Space Network", "u": CDSN}, {"t": "Jet Propulsion Laboratory, on its management by the California Institute of Technology", "u": CALTECH}]))

# =====================================================================================  LEVEL 7
FLOWS.append(F("local", 6, "The Land Beside the Pads",
 "The ground the launch sites stand on, and the people who lived there.",
 """
A launch site needs a wide empty zone around it, because pieces of the rocket fall off on the way up. Several sites got that zone by moving people.
""",
 "",
 "Launch sites at Woomera, Kourou, Sriharikota and Alcântara stand on land people were moved from, and at Boca Chica the company runs the town.",
 [
  S("Land Cleared for the Pads", """
At <b>Woomera, Australia</b>, in 1947, Britain and Australia set up a rocket range across the desert lands of Aboriginal peoples. At <b>Kourou, French Guiana</b>, from 1964, France took about 700 square kilometres, and more than 600 people, Creole and Indigenous, lost their land. At <b>Sriharikota, India</b>, around 1970, the Yanadi people were moved off the island. At <b>Alcântara, Brazil</b>, in the 1980s, the air force moved 312 families from communities founded by people who had escaped slavery. Each government said the land was needed for a national project.
""", y="1947 to the 1980s", p="Australia, French Guiana, India and Brazil", at=(40, 0), z=1.3, cam=(20, -20), pins=[("Woomera", "Woomera, 1947"), ("Kourou", "Kourou, 1964: more than 600 people"), ("Sriharikota", "Sriharikota, about 1970"), ("Alcantara", "Alcântara, 1980s: 312 families")],
    add=["Australia", "France", "India", "Brazil"], src=DISPLACE, pl=["cnes", "isro", "aeb"]),
  S("Regional Example: A Company Town", """
Regional Example: the United States. SpaceX's Starbase stands at Boca Chica, beside a public beach and a wildlife refuge, in an area the Carrizo/Comecrudo people hold sacred. In May 2025 the people living around the site, most of them SpaceX employees, voted to make it a city, also called Starbase. The new city holds the power to close the beach and its road on weekdays, which used to belong to the elected county government. The factory, the launch pads, the company's head office, the housing and the town government now sit in one place.
""", y="2025", p="Boca Chica, Texas", at="Starbase", z=4.6, reg=True, pins=[("Starbase", "Starbase and Boca Chica Beach, Texas")], add=["United States"], src=STARBASE, pl=["spacex"]),
 ],
 src=[{"t": "Room: The Space Journal, Space architecture on Earth", "u": DISPLACE}, {"t": "Inter-American Court of Human Rights, press release on the communities of Alcântara (13 March 2025)", "u": ALCANCT},
      {"t": "Scientific American, Starbase", "u": STARBASE}, {"t": "Texas Tribune, Texas gives Starbase authority over beach closures (June 2025)", "u": STARBEACH}]))

# =====================================================================================  ALL SEVEN
FLOWS.append(F("whole", 7, "The Whole Chain",
 "All seven levels on one slide, and the bodies that carry the most weight.",
 """
The last two slides put the seven levels back together.
""",
 "",
 "Seven levels: groups of countries, agencies, builders, factories, launch sites, control rooms and antennas, and the land beside the pads.",
 [
  S("From the Top to the Ground", """
<b>1. Groups of countries</b> share the work: two Moon groups, the European Space Agency and a few coordinating bodies. <b>2. Agencies</b> hold the money: NASA, China's, Russia's, Europe's, India's and Japan's. <b>3. Builders</b> make the hardware: Boeing, Northrop Grumman, Lockheed Martin and Aerojet Rocketdyne for NASA's rocket and capsule, SpaceX and Blue Origin for the landers they own, state corporations for China and Russia. <b>4. Factories and test stands</b> turn out the rockets, in places such as New Orleans, Starbase, Les Mureaux, Tianjin and Samara. <b>5. Launch sites</b> send them up, most on government or military land. <b>6. Control rooms and antennas</b> fly and hear them, from Houston, Pasadena, Darmstadt, Korolyov and Beijing. <b>7. The land beside the pads</b> carries all of it, and in several places people were moved to make room.
""", w=1),
  S("The Bodies With the Most Weight", """
The map now shows only the bodies and people that carry the most weight. <b>The paymasters</b> are the space agencies of the United States, China, Russia, Europe, India and Japan. <b>The builders and owners</b> are SpaceX and Blue Origin, China's state rocket corporation, and Boeing, Lockheed Martin and Northrop Grumman, the contractors behind the American Moon rocket.
""", top=1, w=0, cam=(10, 55), m="The map shows the bodies and people in the directory marked as carrying the most weight. No country is shaded. The same selection can be switched on at any time with 'Show only the bodies with the most weight' in the key."),
 ]))
