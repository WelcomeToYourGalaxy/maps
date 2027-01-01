# -*- coding: utf-8 -*-
"""Who Runs Space: the story. The infrastructure of the industry from the top down, in five levels: groups of countries, space agencies,
builders, the ground (training centres, transport, launch sites, control rooms, antennas, landing grounds) and the people beside the pads.
Each slide is one paragraph about a standing part: what it is, where it is, who owns it, what it connects to. No deals, budgets or plans.
The first chapter's introduction is the map owner's own text and is kept word for word.
The sixth argument of F is the chapter's own one-line recap; the page shows it at the top of the chapter that follows."""
from common import *

FLOWS = []

# =====================================================================================  CHAPTER 1: level 1
FLOWS.append(F("top", 0, "Groups of Countries",
 "The few bodies through which countries share space work.",
 """
The space industry is stacked in five levels. At the top are groups of countries that agree to go to the Moon together. Under them are the national space agencies, which hold the public money and decide what flies. Under the agencies are the companies and state corporations that build the rockets, capsules and landers. Under the builders is the ground: launch pads, control rooms, antennas and the centres where crews train. At the bottom are the towns and people living beside the pads. This story goes down one level at a time and names who sits on each.
""",
 "",
 "Countries share the work through two Moon groups, one European agency and a few coordinating bodies.",
 [
  S("The Two Moon Groups", """
Countries that want a part in going to the Moon have joined one of two groups. The United States leads Artemis, and 79 countries have signed up. NASA supplies the rocket and the crew capsule, and partners supply parts. The European Space Agency pays for the module that powers the capsule, which Airbus builds in Bremen. Japan is developing a Moon rover with Toyota. Canada's MDA Space builds robot arms. China and Russia lead the other group, the International Lunar Research Station, which has 13 countries. Kazakhstan, Serbia, Thailand and Senegal are in both.
""", y="2026", data="teams", cam=(40, 35), src=KAZ, pl=["nasa", "esa", "airbus", "jaxa", "toyota", "csa", "mda", "cnsa", "roscosmos"]),
  S("Europe's Shared Agency", """
Europe is the one place where countries run a single agency together. The European Space Agency has 23 member countries, which pay into it and decide on its programmes. Its head office is in Paris, its engineering centre in Noordwijk in the Netherlands, its control room in Darmstadt and its astronaut centre in Cologne, both in Germany. It has no rocket factories. It pays companies such as Airbus, Thales Alenia Space and ArianeGroup to build for it, and its rockets leave from Kourou in French Guiana.
""", y="Today", p="Europe", at=(7, 50), z=3.9, pins=[("Paris", "Head office, Paris"), ("Noordwijk", "Engineering centre, Noordwijk"), ("Darmstadt", "Control room, Darmstadt"), ("Cologne", "Astronaut centre, Cologne")], add=["France", "Germany", "Netherlands"], src=ESABUD,
    pl=["esa", "estec", "esoc", "eac", "airbus", "thales", "arianegroup"]),
  S("The Coordinating Bodies", """
Space agencies meet through a few standing bodies. In the International Space Exploration Coordination Group, 27 agencies show each other their plans. In the Consultative Committee for Space Data Systems, formed in 1982, 11 agencies agree on common formats for radio signals and data, so that one country's antennas can talk to another country's spacecraft. The International Astronautical Federation in Paris brings agencies, companies and universities together, and the United Nations Office for Outer Space Affairs in Vienna serves the committee where governments meet. None of them owns a rocket, a launch pad or an antenna.
""", w=1, cam=(10, 45), pins=[("Paris", "International Astronautical Federation, Paris"), ("Vienna", "United Nations space office, Vienna")], src=ISECG, pl=["iaf", "unoosa"]),
 ],
 src=[{"t": "NASA, International Space Exploration Coordination Group", "u": ISECG},
      {"t": "Consultative Committee for Space Data Systems, About", "u": CCSDS},
      {"t": "Wikipedia, Artemis Accords (list of signatories, read 30 December 2026)", "u": ARTWIKI},
      {"t": "Wikipedia, International Lunar Research Station (list of members, read 30 December 2026)", "u": ILRSWIKI},
      {"t": "Space.com, on the European Space Agency and its 23 member states (November 2025)", "u": ESABUD}]))

# =====================================================================================  CHAPTER 2: level 2
FLOWS.append(F("agencies", 1, "The Space Agencies",
 "Six agencies pay for most of it. Each is a network of centres with its own jobs.",
 """
A space agency is the part of a government that is given the space budget. It chooses what gets built and who builds it, and it runs the public centres where spacecraft are designed, tested, launched and controlled.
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
NASA is a head office in Washington and ten field centres, each with its own job. Johnson, in Houston, is home to the astronauts and the crew control room. Kennedy, in Florida, launches. Marshall, in Huntsville, Alabama, manages the big rockets. Stennis, in Mississippi, tests engines. The Jet Propulsion Laboratory, in Pasadena, California, builds robot craft and steers them by radio after they have been launched from Florida or from Vandenberg. Nothing is launched from the laboratory itself, which the California Institute of Technology manages for NASA. Goddard, in Maryland, builds science craft and telescopes. Glenn, in Ohio, works on engines and power, and Ames, Langley and Armstrong, in California and Virginia, do research, much of it on aircraft.
""", y="Today", p="United States", at=(-98, 37), z=2.9, pins=[("JSC", "Johnson"), ("KSC", "Kennedy"), ("Huntsville", "Marshall"), ("Stennis", "Stennis"), ("Pasadena", "Jet Propulsion Laboratory"), ("Greenbelt", "Goddard"), ("Cleveland", "Glenn"), ("Moffett Field", "Ames"), ("Hampton", "Langley"), ("Edwards", "Armstrong")],
    add=["United States"], src=NASAFAC, pl=["nasa", "jsc", "ksc", "msfc", "stennis", "jpl", "goddard", "glenn", "ames", "langley", "armstrong"]),
  S("How the Other Agencies Are Laid Out", """
China splits the work. The China National Space Administration speaks for the programme abroad, and the China Manned Space Agency runs the crewed side and, since 2026, the Moon programme. Russia has one body, Roscosmos, that is agency and manufacturer together. India's agency designs its rockets in Thiruvananthapuram, tests engines at Mahendragiri, builds spacecraft in Bengaluru and launches from Sriharikota. Japan's agency trains crews and runs its control rooms in Tsukuba, has its science institute in Sagamihara and launches from Tanegashima. France and Canada keep agencies of their own beside the shared European one: France's runs the launch site at Kourou, and Canada's is known for robot arms.
""", y="Today", cam=(95, 30), p="China, Russia, India and Japan", at=(95, 35), z=1.8, pins=[("Beijing", "Beijing"), ("Moscow", "Moscow"), ("Thiruvananthapuram", "Rocket design, Thiruvananthapuram"), ("Bengaluru", "Spacecraft, Bengaluru"), ("Sriharikota", "Launch site, Sriharikota"), ("Tsukuba", "Tsukuba"), ("Tanegashima", "Launch site, Tanegashima")],
    add=["China", "Russia", "India", "Japan", "France", "Canada"], src=ISROCEN, pl=["cnsa", "cmsa", "roscosmos", "isro", "vssc", "iprc", "ursc", "jaxa", "tsukuba", "isas", "cnes", "csa"]),
  S("The Smaller Agencies", """
Many more countries have a space agency, and most of them take part by supplying a piece of someone else's craft. Italy's agency, in Rome, and the German Aerospace Center, in Cologne, are two of the largest payers into the shared European one. The Mohammed Bin Rashid Space Centre in Dubai runs the Hope probe at Mars. South Korea opened an agency of its own in Sacheon in 2024 and has its own rocket. Three other countries outside the big six have put something into orbit from home on their own rockets: Israel, whose rocket is built by Israel Aerospace Industries, Iran, and North Korea. Brazil and Australia have an agency and launch sites each, and neither has yet reached orbit with a rocket of its own.
""", y="Today", w=1, cam=(60, 30), pins=[("Rome", "Italian Space Agency, Rome"), ("Cologne", "German Aerospace Center, Cologne"), ("Dubai", "Mohammed Bin Rashid Space Centre, Dubai"), ("Sacheon", "Korea AeroSpace Administration, Sacheon"), ("Lod", "Israel Aerospace Industries, Lod"), ("Tehran", "Iranian Space Agency, Tehran"), ("Brasilia", "Brazilian Space Agency, Brasília"), ("Adelaide", "Australian Space Agency, Adelaide")], src=AGLIST,
    pl=["asi", "dlr", "mbrsc", "kasa", "iai", "irsa", "aeb", "ausa", "uksa"]),
 ],
 src=[{"t": "Wikipedia, NASA facilities", "u": NASAFAC},
      {"t": "National Remote Sensing Centre, list of Indian Space Research Organisation centres", "u": ISROCEN},
      {"t": "Pandaily, on the merger of China's crewed and robotic Moon programmes (August 2026)", "u": CNMERGE},
      {"t": "CBS News, Jared Isaacman confirmed as NASA administrator", "u": ISAAC},
      {"t": "Wikipedia, List of government space agencies", "u": AGLIST}]))

# =====================================================================================  CHAPTER 3: level 3
FLOWS.append(F("builders", 2, "The Builders",
 "The companies and state corporations that make the hardware, where they make and test it, and who owns it afterwards.",
 """
Agencies build little of the hardware themselves. In the United States, Europe and Japan they pay companies. In China and Russia the main builders belong to the state, and India's agency builds its own rockets. This chapter goes through the builders by what they make, and ends in the factories and on the test stands.
""",
 "",
 "State corporations do most of the building in China and Russia, and companies do it nearly everywhere else. Two American companies own the crewed Moon landers.",
 [
  S("The Rocket Builders", """
A handful of firms build the large rockets. In the United States, Boeing and Northrop Grumman are the main builders of NASA's Space Launch System, SpaceX builds the Falcon Heavy and Starship, Blue Origin builds the New Glenn, and United Launch Alliance, owned half each by Boeing and Lockheed Martin, builds the Vulcan. In China the China Aerospace Science and Technology Corporation builds the Long March rockets. In Europe ArianeGroup, owned by Airbus and Safran, builds the Ariane 6, and its subsidiary Arianespace sells the flights. In Japan Mitsubishi Heavy Industries builds the H3. In Russia the Progress centre in Samara builds the Soyuz. In India the space agency builds its own.
""", w=1, cam=(20, 45), src=ROSSTR, pl=["boeing", "northrop", "spacex", "blue", "ula", "lockheed", "casc", "arianegroup", "arianespace", "mhi", "progress", "isro"]),
  S("The State Corporations", """
In China and Russia the builders are branches of the state. The China Aerospace Science and Technology Corporation is made up of large divisions called academies. The China Academy of Launch Vehicle Technology builds the big rockets, the Shanghai Academy of Spaceflight Technology builds rockets and spacecraft, the Academy of Aerospace Liquid Propulsion Technology builds engines, and the China Academy of Space Technology builds spacecraft, including the Chang'e Moon landers. Roscosmos controls its builders in the same way: Progress for the Soyuz rocket, Khrunichev for the Angara, Energomash for engines, Energia for the Soyuz crew ship, and Lavochkin for Moon and planetary probes.
""", y="Today", p="China and Russia", at=(85, 48), z=2.1, pins=[("Beijing", "Beijing: rockets and spacecraft"), ("Shanghai", "Shanghai: rockets and spacecraft"), ("Xi'an", "Xi'an: engines"), ("Moscow", "Moscow region: capsules, engines, probes"), ("Samara", "Samara: Soyuz rocket")], add=["China", "Russia"], src=CASCSTR,
    pl=["casc", "calt", "sast", "aalpt", "cast", "roscosmos", "progress", "khrunichev", "energomash", "energia", "lavochkin"]),
  S("The Newer Rocket Firms", """
Behind the large builders is a second rank of private rocket companies, most of them less than twenty years old. Rocket Lab, in Long Beach, California, is the most established, and launches its small Electron from New Zealand and Virginia. Firefly Aerospace, in Texas, flies the Alpha. Relativity Space, in Long Beach, and Stoke Space, near Seattle, are building larger rockets. Europe has Isar Aerospace near Munich, Rocket Factory Augsburg and PLD Space in Elche, Spain. India has Skyroot in Hyderabad and Agnikul in Chennai. China has the largest group outside the United States: LandSpace, Galactic Energy, Space Pioneer and iSpace in Beijing, and CAS Space in Guangzhou, which grew out of the Chinese Academy of Sciences.
""", w=1, cam=(60, 42), pins=[("Long Beach", "Rocket Lab and Relativity Space"), ("Cedar Park", "Firefly Aerospace"), ("Kent WA", "Stoke Space"), ("Ottobrunn", "Isar Aerospace"), ("Augsburg", "Rocket Factory Augsburg"), ("Elche", "PLD Space"), ("Hyderabad", "Skyroot"), ("Chennai", "Agnikul"), ("Beijing", "LandSpace, Galactic Energy, Space Pioneer, iSpace"), ("Guangzhou", "CAS Space")], src=NEWROCK,
    pl=["rocketlab", "firefly", "relativity", "stoke", "isar", "rfa", "pld", "skyroot", "agnikul", "landspace", "galactic", "spacepioneer", "ispacecn", "casspace"]),
  S("The Moon Rocket: One Owner, Four Contractors", """
NASA's Space Launch System, and the Orion capsule on top of it, belong to the government, and four American contractors build them. Boeing makes the rocket's core stage. Northrop Grumman makes its two boosters. Aerojet Rocketdyne, part of L3Harris, makes its engines. Lockheed Martin makes Orion, the capsule the crew rides in. Airbus makes the module that powers Orion, which the European Space Agency pays for. NASA's Marshall centre in Huntsville manages the rocket and its Johnson centre in Houston manages the capsule.
""", y="Today", p="United States", at=(-98, 36), z=2.9, pins=[("Michoud", "Boeing: core stage, New Orleans"), ("Promontory", "Northrop Grumman: boosters, Utah"), ("Canoga Park", "Aerojet Rocketdyne: engines, Los Angeles"), ("Huntsville", "NASA Marshall: manages the rocket"), ("JSC", "NASA Johnson: manages the capsule")],
    add=["United States"], src=ORIONFAC, pl=["nasa", "boeing", "northrop", "aerojet", "lockheed", "airbus", "msfc", "jsc"]),
  S("Landers That Belong to the Companies", """
The craft that will carry astronauts down to the Moon are not NASA's. SpaceX and Blue Origin each design, build and own one, and NASA buys the trip. SpaceX's lander is a version of its Starship rocket, built at Starbase in Texas. Blue Origin's is called Blue Moon and is built beside the company's rocket factory on Merritt Island in Florida. Elon Musk founded and controls SpaceX, which Gwynne Shotwell runs day to day. Jeff Bezos founded and owns Blue Origin, and Dave Limp runs it.
""", y="Today", p="United States", at=(-92, 30), z=3.3, pins=[("Starbase", "SpaceX: Starship lander, Starbase"), ("Rocket Park", "Blue Origin: Blue Moon lander, Merritt Island")], add=["United States"], src=BLUEFAC,
    pl=["nasa", "spacex", "blue", "bluepark", "p_musk", "p_shotwell", "p_bezos", "p_limp"]),
  S("Crew Capsules and Space Stations", """
A capsule is the part of a spacecraft that carries people up and brings them home. Three are in regular use: SpaceX's Dragon, built at Hawthorne in California, Russia's Soyuz, built by Energia at Korolyov outside Moscow, and China's Shenzhou, built by the China Academy of Space Technology in Beijing. Boeing has built a fourth, the Starliner. Two more are for the Moon: NASA's Orion and China's Mengzhou. The capsules in regular use fly to two space stations. The International Space Station belongs jointly to the agencies of the United States, Russia, Europe, Japan and Canada, and China owns Tiangong. American firms are building private stations to replace the international one: Vast in Long Beach, Axiom Space and Starlab in Houston, and Blue Origin with Sierra Space of Colorado.
""", w=1, cam=(-60, 45), pins=[("Hawthorne", "Dragon: Hawthorne"), ("Korolyov", "Soyuz: Korolyov"), ("Beijing", "Shenzhou and Mengzhou: Beijing"), ("Long Beach", "Vast: private station"), ("JSC", "Axiom Space and Starlab: private stations"), ("Louisville", "Sierra Space: private station")], src=STATIONS,
    pl=["spacex", "hawthorne", "energia", "cast", "boeing", "lockheed", "vast", "axiom", "starlab", "blue", "sierra"]),
  S("The Builders of Robot Craft", """
Capsules and crew landers carry people, and so far no further than the Moon. The craft sent to Mars, Jupiter and beyond carry nobody. They are robots, steered from the Earth by radio, and mostly come from different builders. In the United States, NASA's Jet Propulsion Laboratory built the Mars rovers Curiosity and Perseverance, Lockheed Martin built the Mars Reconnaissance Orbiter and the Juno craft at Jupiter, and the Johns Hopkins Applied Physics Laboratory built New Horizons, which flew past Pluto. In Russia, the Lavochkin Association built the later Luna and Venera probes. In Japan, NEC built the asteroid craft Hayabusa2 for the Institute of Space and Astronautical Science. In China, the China Academy of Space Technology built the Chang'e Moon landers. In Europe, Airbus built Mars Express and the Juice craft for Jupiter, and Thales Alenia Space built the Trace Gas Orbiter at Mars.
""", w=1, cam=(20, 45), src=MAKERS, pl=["jpl", "lockheed", "apl", "lavochkin", "nec", "isas", "cast", "airbus", "thales"]),
  S("The Smaller Moon Firms", """
A layer of smaller firms works on the Moon alone, each supplying one piece. Three American companies build landers that carry cargo to the Moon: Astrobotic in Pittsburgh, Intuitive Machines in Houston and Firefly Aerospace near Austin. Axiom Space in Houston makes the Moon suits. Astrolab in Hawthorne, California, and Lunar Outpost in Golden, Colorado, build the cars astronauts will drive. As with the crew landers, NASA buys the service and the companies own the machines. Other firms sell to private customers: Interlune in Seattle plans to dig helium-3, a gas used in very cold refrigeration, and its buyer is the Finnish refrigerator maker Bluefors. AstroForge, in southern California, hopes to mine asteroids for metal. Celestis in Houston buys room on other firms' landers and sells it for human ashes.
""", y="Today", p="United States", at=(-98, 38), z=2.9, pins=[("Pittsburgh", "Astrobotic: cargo lander"), ("JSC", "Intuitive Machines: cargo lander; Axiom Space: suits"), ("Cedar Park", "Firefly Aerospace: cargo lander"), ("Hawthorne", "Astrolab: Moon car"), ("Golden", "Lunar Outpost: Moon car"), ("Seattle", "Interlune: helium-3")], add=["United States"], src=LTVNASA,
    pl=["astrobotic", "intuitive", "firefly", "axiom", "astrolab", "lunaroutpost", "interlune", "astroforge", "celestis"]),
  S("The Passenger Firms", """
Three American companies sell seats. Axiom Space books stays on the International Space Station, and its customers ride up in SpaceX's Dragon. The other two go up for a few minutes and come straight down without circling the Earth. Blue Origin's New Shepard is a small rocket and capsule that leaves from the company's own ranch near Van Horn, Texas. Virgin Galactic's ship is a plane with a rocket engine, put together in Mesa, Arizona. A larger aircraft carries it up from Spaceport America, a launch site in the New Mexico desert that belongs to the state. In December 2026 both of these services were on pause, Blue Origin's while it works on its Moon lander and Virgin Galactic's while it finishes a new ship.
""", y="December 2026", p="United States", at=(-103, 32), z=3.6, pins=[("JSC", "Axiom Space, Houston"), ("Van Horn", "Blue Origin: New Shepard"), ("Upham", "Virgin Galactic: Spaceport America"), ("Mesa", "Virgin Galactic: assembly, Mesa")], add=["United States"], src=TOURISM, pl=["axiom", "spacex", "blue", "vanhorn", "virgin"]),
  S("What Goes Inside", """
The companies named so far buy many of their parts from other firms. Large engines come from a handful of makers: Aerojet Rocketdyne in Los Angeles, Blue Origin, ArianeGroup in France, Avio in Italy, Energomash near Moscow and the state engine academy in Xi'an. Computer chips made to survive radiation come from BAE Systems in Manassas, Virginia, whose processors drive the two working Mars rovers. Airborne Systems in Santa Ana, California, makes parachutes for capsules. Where sunlight is too weak for solar panels, American craft run on the heat of decaying plutonium, and only the government supplies that: Oak Ridge National Laboratory in Tennessee makes the fuel, Los Alamos in New Mexico shapes it, and Idaho National Laboratory fits it into the finished battery.
""", y="Today", w=1, cam=(-60, 42), pins=[("Canoga Park", "Aerojet Rocketdyne: engines"), ("Vernon", "ArianeGroup: engines"), ("Colleferro", "Avio: solid motors"), ("Khimki", "Energomash: engines"), ("Xi'an", "State engine academy"), ("Manassas", "BAE Systems: chips"), ("Santa Ana", "Airborne Systems: parachutes"), ("Oak Ridge", "Oak Ridge: plutonium fuel"), ("Los Alamos", "Los Alamos: fuel pellets"), ("Idaho Falls", "Idaho: nuclear batteries")], src=RTG,
    pl=["aerojet", "blueeng", "arianegroup", "vernon", "avio", "energomash", "aalpt", "bae", "airborne", "ornl", "lanl", "inl"]),
  S("The Rocket Factories", """
NASA's rocket factory is the Michoud Assembly Facility in New Orleans, which the government owns and Boeing and Lockheed Martin work in. SpaceX builds its Falcon rockets at Hawthorne, California, and Starship at Starbase, Texas. Blue Origin's factory is on Merritt Island, Florida, and United Launch Alliance's is at Decatur, Alabama. Europe's Ariane 6 comes from Les Mureaux, near Paris, for the lower stage, Bremen for the upper stage and Italy for the boosters. China builds the Long March 5 in Tianjin, Russia the Soyuz in Samara, Japan the H3 at Tobishima, near Nagoya, and India designs and builds in Thiruvananthapuram.
""", w=1, cam=(-20, 42), pins=[("Michoud", "Space Launch System: New Orleans"), ("Hawthorne", "Falcon: Hawthorne"), ("Starbase", "Starship: Starbase"), ("Rocket Park", "New Glenn: Merritt Island"), ("Decatur", "Vulcan: Decatur"), ("Les Mureaux", "Ariane 6 lower stage: Les Mureaux"), ("Bremen", "Ariane 6 upper stage: Bremen"), ("Colleferro", "Ariane 6 boosters: Colleferro"), ("Tianjin", "Long March 5: Tianjin"), ("Samara", "Soyuz: Samara"), ("Tobishima", "H3: Tobishima"), ("Thiruvananthapuram", "India: Thiruvananthapuram")], src=MICHOUD,
    pl=["michoud", "hawthorne", "spacex", "bluepark", "decatur", "mureaux", "bremen", "avio", "tianjin", "progress", "tobishima", "vssc"]),
  S("The Test Stands", """
Before an engine flies it is bolted to a concrete stand and fired on the ground. NASA's stands are at the Stennis Space Center in Mississippi, where the engines of its Moon rocket are tested. SpaceX tests at McGregor, Texas, and Blue Origin in the desert near Van Horn, Texas. Europe uses Vernon in Normandy, where ArianeGroup builds its engines, and Lampoldshausen in Germany, run by the German Aerospace Center. India tests at Mahendragiri, near its southern tip.
""", w=1, cam=(-30, 38), pins=[("Stennis", "NASA: Stennis"), ("McGregor", "SpaceX: McGregor"), ("Van Horn", "Blue Origin: Van Horn"), ("Vernon", "ArianeGroup: Vernon"), ("Lampoldshausen", "Germany: Lampoldshausen"), ("Mahendragiri", "India: Mahendragiri")], src=ARGSITES,
    pl=["stennis", "mcgregor", "vanhorn", "vernon", "lampoldshausen", "iprc"]),
 ],
 src=[{"t": "NASA, Orion management roles and facilities", "u": ORIONFAC},
      {"t": "Blue Origin, Florida investment matches ambitious growth plans", "u": BLUEFAC},
      {"t": "China's Belt and Road portal, China Aerospace Science and Technology Corporation", "u": CASCSTR},
      {"t": "New Space Economy, Russia's space governance (December 2025)", "u": ROSSTR},
      {"t": "Airbus, Exploration", "u": MAKERS},
      {"t": "Lockheed Martin, Mission Support Area", "u": MAKLM},
      {"t": "NEC, Hayabusa2", "u": MAKNEC},
      {"t": "China Academy of Space Technology, Lunar Exploration", "u": MAKCAST},
      {"t": "Thales Alenia Space, Exploring the Solar System", "u": MAKTAS},
      {"t": "NASA, Moon Base rovers and landers (26 May 2026)", "u": LTVNASA},
      {"t": "Scientific American, on the Axiom Space suits (June 2026)", "u": SUITS},
      {"t": "Bluefors, on its agreement with Interlune", "u": HE3},
      {"t": "NASA, Michoud Assembly Facility", "u": MICHOUD},
      {"t": "CoStar, the real estate behind SpaceX (2026)", "u": SPXFAC},
      {"t": "French space agency, the Ariane 6 factories", "u": A6PARTS},
      {"t": "ArianeGroup, its sites", "u": ARGSITES},
      {"t": "European Space Agency, Ariane 6 rocket ship docked (February 2024)", "u": A6SHIP}, {"t": "Spaceflight Now, on the Long March 5 factory and ships", "u": LM5SHIP}, {"t": "Mitsubishi Heavy Industries, launch services and plants", "u": H3PLANT},
      {"t": "NASA, Moon rocket core stage leaves the Stennis test stand", "u": STENNIS},
      {"t": "Who are the top rocket launch startups after Rocket Lab? (New Market Pitch, 2026)", "u": NEWROCK},
      {"t": "French Institute of International Relations, on China's launch companies (September 2026, in French)", "u": IFRI},
      {"t": "NASASpaceflight, on Vast, Axiom Space and the private stations (February 2026)", "u": STATIONS},
      {"t": "Space Daily, on the pause in passenger flights (2026)", "u": TOURISM},
      {"t": "Wikipedia, Multi-mission radioisotope thermoelectric generator", "u": RTG}]))

# =====================================================================================  CHAPTER 4: level 4, before launch
FLOWS.append(F("road", 3, "Getting to the Launch Site",
 "Where crews train, and how the pieces of a rocket travel from the factory to the pad.",
 """
The fourth level is the ground. Before anything is launched, a crew has to be trained and the rocket has to be moved, often across a continent or an ocean, from the factories in the last chapter to the pad.
""",
 "",
 "Crews train at one main centre in each programme, and the largest rocket stages reach the pad by sea.",
 [
  S("Where the Crews Train", """
Crews train for years before they go near a rocket, and each of the large programmes has one main place for it. NASA's astronauts train at the Johnson Space Center in Houston, which has full-size models of the craft and, close by, a pool deep enough to hold parts of a space station, where they practise working in spacesuits. Russia's train at Star City outside Moscow, as do partners who fly on the Soyuz. European astronauts are based in Cologne, China's train in Beijing and Japan's in Tsukuba. The crew moves to the launch site only for the last days before the flight.
""", w=1, cam=(40, 48), pins=[("JSC", "NASA: Houston"), ("Star City", "Russia: Star City"), ("Cologne", "Europe: Cologne"), ("Beijing", "China: Beijing"), ("Tsukuba", "Japan: Tsukuba")], src=NBL, pl=["jsc", "starcity", "eac", "acc", "tsukuba"]),
  S("Getting the Pieces to the Pad", """
Rocket stages that are narrow enough go by land. Russia sends its rockets by rail, and SpaceX sends the Falcon from California by truck, through its Texas test site and on to the pad. The largest stages are too wide for either, so they go by water. NASA's barge Pegasus carries the core of its Moon rocket from New Orleans to Florida, while the boosters come from Utah by rail. Europe's Ariane 6 crosses the Atlantic from Bremen and Le Havre to Kourou on the Canopée, a cargo ship with sails built for the job. China has two ships, Yuanwang 21 and 22, that take the Long March 5 from Tianjin to Hainan island. Japan ships the H3 from Tobishima to Tanegashima. Starship and the New Glenn skip most of this, because their factories stand next to or a few miles from their pads.
""", w=1, cam=(-45, 32), pins=[("Michoud", "New Orleans"), ("Promontory", "Utah"), ("KSC", "Kennedy Space Center"), ("Bremen", "Bremen"), ("Le Havre", "Le Havre"), ("Kourou", "Kourou"), ("Tianjin", "Tianjin"), ("Wenchang", "Wenchang, Hainan"), ("Tobishima", "Tobishima"), ("Tanegashima", "Tanegashima")],
    arcs=[("Michoud", "KSC"), ("Promontory", "KSC"), ("Bremen", "Kourou"), ("Le Havre", "Kourou"), ("Tianjin", "Wenchang"), ("Tobishima", "Tanegashima")], src=A6SHIP, pl=["michoud", "ksc", "mureaux", "bremen", "cnes", "tianjin", "tobishima"]),
 ],
 src=[{"t": "European Space Agency, Ariane 6 rocket ship docked (February 2024)", "u": A6SHIP},
      {"t": "Spaceflight Now, on the Long March 5 factory and ships", "u": LM5SHIP},
      {"t": "NASA, booster segments arrive from Utah by train", "u": UTAHRAIL},
      {"t": "Florida Today, on Blue Origin's Rocket Park", "u": BLUETRUCK},
      {"t": "Wikipedia, Neutral Buoyancy Laboratory (the training pool in Houston)", "u": NBL}]))

# =====================================================================================  CHAPTER 5: levels 4 and 5
FLOWS.append(F("sites", 4, "The Launch Sites and the People Beside Them",
 "What a launch site is made of, who owns the main ones, every site in the world, and who was moved to make room.",
 """
A launch site is where the pieces are joined and sent up. It is the part of the industry most often owned by a government, even when a private company does the launching. The fifth level sits right beside it: the towns and people who live by the pads, or used to.
""",
 "",
 "Most launch sites belong to governments or armed forces, companies use many of them as tenants, and more than a third of the main ones stand on land that people were moved from.",
 [
  S("Inside a Launch Site, and Who Owns It", """
A launch site has a hall where the rocket is assembled, a pad with a tower, tanks for the fuel, a control room, tracking antennas, and empty sea or land under the rocket's path. The rings mark the 38 sites that have put something into orbit. Kennedy Space Center in Florida is NASA's, and SpaceX rents one of its pads. Cape Canaveral next door and Vandenberg in California are bases of the United States Space Force, where companies are tenants. Starbase in Texas belongs to SpaceX, and Mahia in New Zealand to Rocket Lab. Roscosmos runs Vostochny and rents Baikonur from Kazakhstan, and Plesetsk belongs to the Russian military. France's space agency runs Kourou. China's four main sites, Jiuquan, Xichang, Taiyuan and Wenchang, are run by its armed forces. Sriharikota belongs to India's space agency and Tanegashima to Japan's.
""", y="Today", rings=1, cam=(10, 50), pins=[("KSC", "Kennedy and Cape Canaveral"), ("Vandenberg", "Vandenberg"), ("Starbase", "Starbase"), ("Mahia", "Mahia"), ("Vostochny", "Vostochny"), ("Plesetsk", "Plesetsk"), ("Baikonur", "Baikonur"), ("Kourou", "Kourou"), ("Jiuquan", "Jiuquan"), ("Xichang", "Xichang"), ("Taiyuan", "Taiyuan"), ("Wenchang", "Wenchang"), ("Sriharikota", "Sriharikota"), ("Tanegashima", "Tanegashima")], src=SITESWP,
    pl=["ksc", "ussf", "spacex", "rocketlab", "roscosmos", "cnes", "casc", "isro", "jaxa"]),
  S("Every Spaceport in the World", """
The map now shows every launch site on the public record: 229 in 58 countries and territories. Of these, 31 are in use for reaching orbit. Another 45 are open and are used for other flights or are waiting for a customer, 23 are planned or unfinished, and 130 are closed or have nothing on record today. Hover over a marker for what the site is and who it belongs to, where a source says.
""", y="As listed in December 2026", ports=1, cam=(75, 32), src=SITESWP, pl=["ussf"]),
  S("Land Cleared for the Pads", """
A launch site needs a wide empty zone around it, because pieces of the rocket fall off on the way up. Often people lived there first. Of the 29 sites on land that have put something into orbit, at least 11, or <b>38 per cent</b>, are on record as having had people moved or bought out. Together those 11 have sent up more than half of all the launches that ever reached orbit. <b>Jiuquan, China</b>: about 1,400 Mongol herders, from 1958. <b>Plesetsk, Russia</b>: about 4,000 people, in 1958. <b>Cape Canaveral and Kennedy, Florida</b>: several small towns, in the 1950s and 1960s. <b>Kourou, French Guiana</b>: Creole and Indigenous farmers and the village of Malmanoury, from 1964. <b>Woomera, Australia</b>: Martu women and children taken from the desert under the rockets' path, in 1964. <b>Sriharikota, India</b>: the Yanadi people, around 1970. <b>Wenchang, China</b>: more than 3,000 farmers, from 2009. The other four are Kapustin Yar, Kwajalein, Sohae and Starbase. Counting all 229 sites ever built or planned, the figure is at least 21, or 9 per cent, and for most of the small ones no one seems to have written down who was there before.
""", y="1946 to today", w=1, cam=(60, 20), pins=[("Jiuquan", "Jiuquan, 1958"), ("Plesetsk", "Plesetsk, 1958"), ("KSC", "Cape Canaveral and Kennedy, 1950s and 1960s"), ("Kourou", "Kourou, 1964"), ("Woomera", "Woomera, 1964"), ("Sriharikota", "Sriharikota, about 1970"), ("Wenchang", "Wenchang, 2009"), ("Kapustin Yar", "Kapustin Yar, 1940s"), ("Kwajalein", "Kwajalein, 1960s"), ("Sohae", "Sohae, 2000s"), ("Starbase", "Starbase, from 2019")],
    src=CNESEXP, pl=["cnes", "isro", "spacex"], m="Each labelled point is one of the 11 sites. The list of all 21, with what happened and the source for each, is in the Method section. The true number is probably higher, because a site is counted only where a source says that people were moved or bought out. Sites at sea and launches from aircraft are left out of the 29."),
 ],
 src=[{"t": "Wikipedia, List of rocket launch sites", "u": SITESWP},
      {"t": "CelesTrak, satellite catalogue (the 38 sites)", "u": CELES},
      {"t": "China Daily, on the state and commercial launch sites at Wenchang", "u": HAINAN},
      {"t": "Federal Aviation Administration, spaceports by state", "u": FAASPT},
      {"t": "Exovera, on China's launch sites (August 2025)", "u": EXOV},
      {"t": "Inter-American Court of Human Rights, press release on the communities of Alcântara (13 March 2025)", "u": ALCANCT},
      {"t": "French space agency, on the land taken at Kourou", "u": CNESEXP},
      {"t": "Central News Agency, on the herders moved for Jiuquan (in Chinese)", "u": JIUQ}]))

# =====================================================================================  CHAPTER 6: level 4, after launch
FLOWS.append(F("ground", 5, "Control Rooms, Antennas and Landing Grounds",
 "The rooms craft are controlled from, the dishes that hear them, and the places they come back to.",
 """
Once a craft has left the pad it still depends on the ground. A control room tells it what to do, antennas carry the messages, and whatever comes home needs a place to land.
""",
 "",
 "A few control rooms and antenna sites steer and hear everything sent beyond Earth orbit, and what comes back lands in a handful of deserts and seas.",
 [
  S("The Control Rooms", """
No rocket leaves from a control room. Once a craft has been launched, the people in the room follow it on screens and steer it by radio, sometimes for decades. NASA controls its crewed flights from the Johnson Space Center in Houston, and most of its planetary craft from the Jet Propulsion Laboratory in Pasadena, California. The Mars rovers, for example, were launched from Florida, and are told where to drive from Pasadena. The European Space Agency controls its craft from Darmstadt, in Germany, Russia from Korolyov, outside Moscow, China from Beijing, Japan from Tsukuba and Sagamihara, and India from Bengaluru.
""", w=1, cam=(20, 40), pins=[("JSC", "Houston: crewed flights"), ("Pasadena", "Pasadena: planetary craft"), ("Darmstadt", "Darmstadt"), ("Korolyov", "Korolyov"), ("Beijing", "Beijing"), ("Tsukuba", "Tsukuba"), ("Sagamihara", "Sagamihara"), ("Bengaluru", "Bengaluru")], src=CALTECH,
    pl=["jsc", "jpl", "esoc", "tsup", "bacc", "tsukuba", "isas", "isro"]),
  S("The Antennas", """
It takes an antenna the size of a building to hear a faint signal from millions of kilometres away. NASA has three sites, at Goldstone in California, near Madrid in Spain and near Canberra in Australia, spaced around the world so that one always faces the craft as the Earth turns. The Jet Propulsion Laboratory runs them. Europe has three of its own, at New Norcia in Australia, Cebreros in Spain and Malargüe in Argentina. China listens from Jiamusi and Kashgar and from Neuquén in Argentina. Japan uses Usuda, in the mountains of Nagano, and India uses Byalalu, outside Bengaluru.
""", w=1, cam=(60, 10), pins=[("Goldstone", "NASA: Goldstone"), ("Madrid", "NASA: near Madrid"), ("Tidbinbilla", "NASA: near Canberra"), ("New Norcia", "Europe: New Norcia"), ("Cebreros", "Europe: Cebreros"), ("Malargue", "Europe: Malargüe"), ("Jiamusi", "China: Jiamusi"), ("Kashgar", "China: Kashgar"), ("Neuquen", "China: Neuquén"), ("Usuda", "Japan: Usuda"), ("Byalalu", "India: Byalalu")], src=DSNWP,
    pl=["jpl", "goldstone", "madrid", "canberra", "newnorcia", "cebreros", "malargue", "jiamusi", "kashgar", "neuquen", "usuda", "byalalu"]),
  S("Where They Come Down", """
Whatever comes back needs somewhere to land. The lower stages of SpaceX's Falcon rockets come down on concrete pads near the launch site or on crewless ships at sea, and Blue Origin has a ship of its own. American capsules drop into the Pacific off California under parachutes and are lifted out by ship, and for Orion the ships belong to the Navy. Russia's Soyuz lands on the open steppe of Kazakhstan, and China's Shenzhou in the desert around Jiuquan. Small capsules carrying rock and dust from space have landed on a military range in Utah, at Woomera in Australia and on the grassland of Siziwang Banner in Inner Mongolia.
""", w=1, cam=(-170, 42), pins=[("KSC", "Falcon stages: Florida"), ("San Diego", "Dragon and Orion: off California"), ("Zhezkazgan", "Soyuz: Kazakh steppe"), ("Jiuquan", "Shenzhou: near Jiuquan"), ("Dugway", "Asteroid and comet samples: Utah"), ("Woomera", "Asteroid samples: Woomera"), ("Siziwang", "Moon samples: Siziwang Banner")], src=ART2, pl=["spacex", "blue", "roscosmos", "cmsa"]),
  S("Where the Rocks and the Data Go", """
The last stop is a laboratory or an archive. Most of the rock that the Apollo crews brought from the Moon is in a vault at the Johnson Space Center in Houston, which also holds NASA's asteroid samples and lends out grains to scientists around the world. China keeps its Moon samples at the National Astronomical Observatories in Beijing, and Japan its asteroid grains at Sagamihara. What telescopes and probes send back by radio is stored as data. The Space Telescope Science Institute in Baltimore runs the science of the Hubble and James Webb telescopes for NASA, and the European Space Agency keeps its archive outside Madrid. Most of it is open for anyone to download.
""", w=1, cam=(20, 42), pins=[("JSC", "Houston: Moon rock and asteroid samples"), ("Beijing", "Beijing: Moon samples"), ("Sagamihara", "Sagamihara: asteroid samples"), ("Baltimore", "Baltimore: space telescopes"), ("Villanueva", "Near Madrid: European archive")], src=LUNLAB, pl=["jsc", "naoc", "isas", "stsci", "esac"]),
 ],
 src=[{"t": "Wikipedia, NASA Deep Space Network", "u": DSNWP},
      {"t": "Wikipedia, ESTRACK", "u": ESTRACK},
      {"t": "Wikipedia, Chinese Deep Space Network", "u": CDSN},
      {"t": "Jet Propulsion Laboratory, on its management by the California Institute of Technology", "u": CALTECH},
      {"t": "Wikipedia, Lunar Sample Laboratory Facility", "u": LUNLAB},
      {"t": "Wikipedia, Siziwang Banner", "u": SIZI},
      {"t": "NASA, Artemis II crew returns to Earth", "u": ART2}]))

# =====================================================================================  ALL FIVE
FLOWS.append(F("whole", 6, "The Whole Chain",
 "All five levels together, and the bodies that carry the most weight.",
 """
The five levels fit together like this. <b>1. Groups of countries</b> share the work: two Moon groups, the European Space Agency and a few coordinating bodies. <b>2. Agencies</b> hold the money: NASA, China's, Russia's, Europe's, India's and Japan's. <b>3. Builders</b> make the hardware: Boeing, Northrop Grumman, Lockheed Martin and Aerojet Rocketdyne for NASA's rocket and capsule, SpaceX and Blue Origin for the landers they own, state corporations for China and Russia. Their factories are in places such as New Orleans, Starbase, Les Mureaux, Tianjin and Samara. <b>4. The ground</b> does the rest: crews train in Houston, Star City and Beijing, launch sites send them up, most from government or military land, and control rooms and antennas steer and hear them, from Houston, Pasadena, Darmstadt, Korolyov and Beijing. <b>5. The people beside the pads</b> live with all of it, and in several places they were moved to make room.
""",
 "",
 "Five levels: groups of countries, agencies, builders, the ground, and the people beside the pads.",
 [
  S("The Bodies With the Most Weight", """
The map now shows only the bodies and people that carry the most weight. <b>The paymasters</b> are the space agencies of the United States, China, Russia, Europe, India and Japan. <b>The builders and owners</b> are SpaceX and Blue Origin, China's state rocket corporation, and Boeing, Lockheed Martin and Northrop Grumman, the contractors behind the American Moon rocket.
""", top=1, w=0, cam=(10, 55), m="The map shows the bodies and people in the directory marked as carrying the most weight. No country is shaded. The same selection can be switched on at any time with 'Show only the bodies with the most weight' in the key."),
 ],
 src=[]))
