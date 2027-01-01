# -*- coding: utf-8 -*-
"""Who Runs Space: the story. The industry from the top down, in four levels: international bodies, space agencies, builders and the ground
(training, transport, launch sites, control rooms, antennas, landing grounds). Three chapters then follow what runs through every level:
the money, the contracts and the law. Satellites are the one subject left out. Each slide is one paragraph written for a reader new to it.
The sixth argument of F is the chapter's own one-line recap; the page shows it at the top of the chapter that follows."""
from common import *

FLOWS = []

# =====================================================================================  CHAPTER 1: level 1
FLOWS.append(F("top", 0, "The International Bodies",
 "The few bodies through which countries share space work.",
 """
The space industry is stacked in four levels. At the top are the international bodies: the groups where space agencies and governments coordinate, the one space agency that Europe shares, and the two groups of countries that plan to go to the Moon together. Under them are the national space agencies, which hold the public money and decide what flies. Under the agencies are the companies and state corporations that build the rockets, capsules and landers. Under the builders is the ground: launch pads, control rooms, antennas and the centres where crews train. This story goes down one level at a time and names who sits on each. It then follows three things that run through all four levels: the money, the contracts and the law.
""",
 "",
 "Countries share the work through a few coordinating bodies, one European agency and two Moon groups.",
 [
  S("The Coordinating Bodies", """
Space agencies meet through a few standing bodies. In the International Space Exploration Coordination Group, 27 agencies show each other their plans. In the Consultative Committee for Space Data Systems, formed in 1982, 11 agencies agree on common formats for radio signals and data, so that one country's antennas can talk to another country's spacecraft. The International Astronautical Federation in Paris brings agencies, companies and universities together, and the United Nations Office for Outer Space Affairs in Vienna serves the committee where governments meet. None of them owns a rocket, a launch pad or an antenna.
""", w=1, cam=(10, 45), pins=[("Paris", "International Astronautical Federation, Paris"), ("Vienna", "United Nations space office, Vienna")], src=ISECG, pl=["iaf", "unoosa"]),
  S("Europe's Shared Agency", """
Europe is the one place where countries run a single agency together. The European Space Agency has 23 member countries, which pay into it and decide on its programmes. Its head office is in Paris, its engineering centre in Noordwijk in the Netherlands, its control room in Darmstadt and its astronaut centre in Cologne, both in Germany. It has no rocket factories. It pays companies such as Airbus, Thales Alenia Space and ArianeGroup to build for it, and its rockets leave from Kourou in French Guiana.
""", y="Today", p="Europe", at=(7, 50), z=3.9, pins=[("Paris", "Head office, Paris"), ("Noordwijk", "Engineering centre, Noordwijk"), ("Darmstadt", "Control room, Darmstadt"), ("Cologne", "Astronaut centre, Cologne")], add=["France", "Germany", "Netherlands"], src=ESABUD,
    pl=["esa", "estec", "esoc", "eac", "airbus", "thales", "arianegroup"]),
  S("The Two Moon Groups", """
Countries that want a part in going to the Moon have joined one of two groups. The United States leads Artemis, and 79 countries have signed up. NASA supplies the rocket and the crew capsule, and partners supply parts. The European Space Agency pays for the module that powers the capsule, which Airbus builds in Bremen. Japan is developing a Moon rover with Toyota. Canada's MDA Space builds robot arms. China and Russia lead the other group, the International Lunar Research Station, which has 13 countries. Kazakhstan, Serbia, Thailand and Senegal are in both.
""", y="2026", data="teams", cam=(40, 35), src=KAZ, pl=["nasa", "esa", "airbus", "jaxa", "toyota", "csa", "mda", "cnsa", "roscosmos"]),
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
This is the national level. A space agency is the part of a government that is given the space budget. It chooses what gets built and who builds it, and it runs the public centres where spacecraft are designed, tested, launched and controlled.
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
NASA is a head office in Washington and ten field centres, each with its own job. Johnson, in Houston, is home to the astronauts and the crew control room. Kennedy, in Florida, launches. Marshall, in Huntsville, Alabama, manages the big rockets. Stennis, in Mississippi, tests engines. The Jet Propulsion Laboratory, in Pasadena, California, builds robot craft and steers them by radio after they have been launched from Florida or from Vandenberg. The California Institute of Technology manages the laboratory for NASA. Goddard, in Maryland, builds science craft and telescopes. Glenn, in Ohio, works on engines and power, and Ames, Langley and Armstrong, in California and Virginia, do research, much of it on aircraft.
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
 "The companies and state corporations that make the hardware, where they make it, and who owns it afterwards.",
 """
Agencies build little of the hardware themselves. In the United States, Europe and Japan they pay companies. In China and Russia the main builders belong to the state, and India's agency builds its own rockets. This chapter goes through the builders by what they make, from large rockets to the companies that hope to mine asteroids, and ends in the factories.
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
A layer of smaller firms works mainly on the Moon, each supplying one piece. Three American companies build landers that carry cargo to the Moon: Astrobotic in Pittsburgh, Intuitive Machines in Houston and Firefly Aerospace near Austin. Axiom Space in Houston makes the Moon suits. Astrolab in Hawthorne, California, and Lunar Outpost in Golden, Colorado, build the cars astronauts will drive. As with the crew landers, NASA buys the service and the companies own the machines. In Tokyo, ispace builds cargo landers too. Both of the landers it has sent, in 2023 and 2025, crashed.
""", y="Today", p="United States", at=(-98, 38), z=2.9, pins=[("Pittsburgh", "Astrobotic: cargo lander"), ("JSC", "Intuitive Machines: cargo lander; Axiom Space: suits"), ("Cedar Park", "Firefly Aerospace: cargo lander"), ("Hawthorne", "Astrolab: Moon car"), ("Golden", "Lunar Outpost: Moon car")], add=["United States"], src=LTVNASA,
    pl=["astrobotic", "intuitive", "firefly", "axiom", "astrolab", "lunaroutpost", "ispace"]),
  S("The Space Mining Companies", """
A small group of companies hopes to dig up material in space and sell it. So far none has brought back anything to sell. Interlune, in Seattle, plans to collect helium-3 from the Moon, a gas used in very cold refrigeration, and its customers include the Finnish refrigerator maker Bluefors. The others are aiming at asteroids. AstroForge, near Los Angeles, is after platinum and similar metals. It lost contact with its first asteroid probe in 2025 and has built a second. TransAstra, also in Los Angeles, tests large bags made to close around a small asteroid. Karman+, in Denver, wants to collect water and split it into rocket fuel. The Asteroid Mining Corporation, in London, is building a six-legged robot that can climb on rock, and Origin Space, in Shenzhen, put a small test craft in orbit in 2021. Two earlier companies, Planetary Resources and Deep Space Industries, were sold by 2019 without having mined anything.
""", y="2026", w=1, cam=(-70, 42), pins=[("Seattle", "Interlune: helium-3 from the Moon"), ("Seal Beach", "AstroForge: metal from asteroids"), ("Los Angeles", "TransAstra: asteroid capture"), ("Denver", "Karman+: water from asteroids"), ("London", "Asteroid Mining Corporation: climbing robots"), ("Shenzhen", "Origin Space: test craft")], src=MINING,
    pl=["interlune", "astroforge", "transastra", "karman", "amc", "originspace"]),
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
      {"t": "European Space Agency, Ariane 6 rocket ship docked (February 2024)", "u": A6SHIP}, {"t": "Spaceflight Now, on the Long March 5 factory and ships", "u": LM5SHIP}, {"t": "Mitsubishi Heavy Industries, launch services and plants", "u": H3PLANT},
      {"t": "Orbital Intelligence, asteroid mining companies (September 2026)", "u": MINING},
      {"t": "Shanghai Daily, on Origin Space (April 2021)", "u": ORIGIN},
      {"t": "Who are the top rocket launch startups after Rocket Lab? (New Market Pitch, 2026)", "u": NEWROCK},
      {"t": "French Institute of International Relations, on China's launch companies (September 2026, in French)", "u": IFRI},
      {"t": "NASASpaceflight, on Vast, Axiom Space and the private stations (February 2026)", "u": STATIONS},
      {"t": "Space Daily, on the pause in passenger flights (2026)", "u": TOURISM},
      {"t": "Wikipedia, Multi-mission radioisotope thermoelectric generator", "u": RTG}]))

# =====================================================================================  CHAPTER 4: level 4, the crews
FLOWS.append(F("training", 3, "Crew Training",
 "The centres where astronauts spend the years before a flight.",
 """
The fourth level is the ground: everything on Earth that a flight depends on. It starts with the people who will fly. Each large programme has its own centre where crews learn to live and work in the craft.
""",
 "",
 "Each large programme trains its crews at one main centre: Houston, Star City, Cologne, Beijing or Tsukuba.",
 [
  S("Where the Crews Train", """
Crews train for years before they go near a rocket, and each of the large programmes has one main place for it. NASA's astronauts train at the Johnson Space Center in Houston, which has full-size models of the craft and, close by, a pool deep enough to hold parts of a space station, where they practise working in spacesuits. Russia's train at Star City outside Moscow, as do partners who fly on the Soyuz. European astronauts are based in Cologne, China's train in Beijing and Japan's in Tsukuba. The crew moves to the launch site only for the last days before the flight.
""", w=1, cam=(40, 48), pins=[("JSC", "NASA: Houston"), ("Star City", "Russia: Star City"), ("Cologne", "Europe: Cologne"), ("Beijing", "China: Beijing"), ("Tsukuba", "Japan: Tsukuba")], src=NBL, pl=["jsc", "starcity", "eac", "acc", "tsukuba"]),
 ],
 src=[{"t": "Wikipedia, Neutral Buoyancy Laboratory (the training pool in Houston)", "u": NBL}]))

# =====================================================================================  CHAPTER 5: level 4, the rocket's journey
FLOWS.append(F("road", 3, "Getting the Rocket to the Pad",
 "How the pieces of a rocket travel from the factory to the launch site.",
 """
Most rockets are built in pieces, a long way from where they are launched. The stages have to be moved across a continent or an ocean before they can be joined together and sent up.
""",
 "",
 "Narrow rocket stages go by rail or truck, and the widest ones reach the pad by sea.",
 [
  S("Getting the Pieces to the Pad", """
Rocket stages narrow enough to fit on a railway wagon or a truck are sent by land. Russia sends its rockets by rail, and SpaceX sends the Falcon from California by truck, through its Texas test site and on to the pad. The largest stages are too wide for either, so they go by water. NASA's barge Pegasus carries the core of its Moon rocket from New Orleans to Florida, while the boosters come from Utah by rail. Europe's Ariane 6 crosses the Atlantic from Bremen and Le Havre to Kourou on the Canopée, a cargo ship with sails built for the job. China has two ships, Yuanwang 21 and 22, that take the Long March 5 from Tianjin to Hainan island. Japan ships the H3 from Tobishima to Tanegashima. Starship and the New Glenn skip most of this, because their factories stand next to or a few miles from their pads.
""", w=1, cam=(-45, 32), pins=[("Michoud", "New Orleans"), ("Promontory", "Utah"), ("KSC", "Kennedy Space Center"), ("Bremen", "Bremen"), ("Le Havre", "Le Havre"), ("Kourou", "Kourou"), ("Tianjin", "Tianjin"), ("Wenchang", "Wenchang, Hainan"), ("Tobishima", "Tobishima"), ("Tanegashima", "Tanegashima")],
    arcs=[("Michoud", "KSC"), ("Promontory", "KSC"), ("Bremen", "Kourou"), ("Le Havre", "Kourou"), ("Tianjin", "Wenchang"), ("Tobishima", "Tanegashima")], src=A6SHIP, pl=["michoud", "ksc", "mureaux", "bremen", "cnes", "tianjin", "tobishima"]),
 ],
 src=[{"t": "European Space Agency, Ariane 6 rocket ship docked (February 2024)", "u": A6SHIP},
      {"t": "Spaceflight Now, on the Long March 5 factory and ships", "u": LM5SHIP},
      {"t": "NASA, booster segments arrive from Utah by train", "u": UTAHRAIL},
      {"t": "Florida Today, on Blue Origin's Rocket Park", "u": BLUETRUCK},
      ]))

# =====================================================================================  CHAPTER 6: level 4, the launch sites
FLOWS.append(F("sites", 4, "The Launch Sites",
 "What a launch site is made of, who owns the main ones, and every site in the world.",
 """
A launch site is where the pieces are joined and sent up. It is the part of the industry most often owned by a government, even when a private company does the launching.
""",
 "",
 "Most launch sites belong to governments or armed forces, and companies use many of them as tenants.",
 [
  S("Inside a Launch Site, and Who Owns It", """
A launch site has a hall where the rocket is assembled, a pad with a tower, tanks for the fuel, a control room, tracking antennas, and empty sea or land under the rocket's path. The rings mark the 38 sites that have put something into orbit. Kennedy Space Center in Florida is NASA's, and SpaceX rents one of its pads. Cape Canaveral next door and Vandenberg in California are bases of the United States Space Force, where companies are tenants. Starbase in Texas belongs to SpaceX, and Mahia in New Zealand to Rocket Lab. Roscosmos runs Vostochny and rents Baikonur from Kazakhstan, and Plesetsk belongs to the Russian military. France's space agency runs Kourou. China's four main sites, Jiuquan, Xichang, Taiyuan and Wenchang, are run by its armed forces. Sriharikota belongs to India's space agency and Tanegashima to Japan's.
""", y="Today", rings=1, cam=(10, 50), pins=[("KSC", "Kennedy and Cape Canaveral"), ("Vandenberg", "Vandenberg"), ("Starbase", "Starbase"), ("Mahia", "Mahia"), ("Vostochny", "Vostochny"), ("Plesetsk", "Plesetsk"), ("Baikonur", "Baikonur"), ("Kourou", "Kourou"), ("Jiuquan", "Jiuquan"), ("Xichang", "Xichang"), ("Taiyuan", "Taiyuan"), ("Wenchang", "Wenchang"), ("Sriharikota", "Sriharikota"), ("Tanegashima", "Tanegashima")], src=SITESWP,
    pl=["ksc", "ussf", "spacex", "rocketlab", "roscosmos", "cnes", "casc", "isro", "jaxa"]),
  S("Every Spaceport in the World", """
The map now shows every launch site on the public record: 229 in 58 countries and territories. Of these, 31 are in use for reaching orbit. Another 45 are open and are used for other flights or are waiting for a customer, 23 are planned or unfinished, and 130 are closed or have nothing on record today. Hover over a marker for what the site is and who it belongs to, where a source says.
""", y="As listed in December 2026", ports=1, cam=(75, 32), src=SITESWP, pl=["ussf"]),
 ],
 src=[{"t": "Wikipedia, List of rocket launch sites", "u": SITESWP},
      {"t": "CelesTrak, satellite catalogue (the 38 sites)", "u": CELES},
      {"t": "China Daily, on the state and commercial launch sites at Wenchang", "u": HAINAN},
      {"t": "Federal Aviation Administration, spaceports by state", "u": FAASPT},
      {"t": "Exovera, on China's launch sites (August 2025)", "u": EXOV}]))

# =====================================================================================  CHAPTER 7: level 4, after launch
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

# =====================================================================================  CHAPTER 8: across every level, the money
FLOWS.append(F("money", 6, "The Money",
 "Who pays for the industry, what the companies earn, and who owns them.",
 """
The four levels are held together by three things. The first is money. Leaving satellites aside, most of it starts as taxes, goes to an agency or an armed force, and is passed on to the companies that build and launch.
""",
 "",
 "Governments spent 137 billion dollars on space in 2025, more than half of it American and more than half of it for defence, while most of the newer companies still lose money.",
 [
  S("What Governments Spend", """
Governments spent about 137 billion dollars on space in 2025. A little over half, 54 per cent, was for defence. The United States spent 77 billion, more than all other governments together. China came next with an estimated 20 billion, then Japan with 6.8 billion, Russia with 6.3 billion and France with 3.6 billion. European countries also spend together: the European Space Agency and two smaller shared bodies had 6.8 billion, and the European Union had 3.3 billion. The map shades every country in the source. The figures cover everything a government does in space, including its satellites, because the source does not split them out.
""", y="2025", data="budget", src=NOVACTY, pl=["nasa", "cnsa", "jaxa", "roscosmos", "cnes", "esa", "ussf"]),
  S("What the Big Budgets Buy", """
NASA has 24.4 billion dollars for 2026. Its two largest shares are 7.8 billion for sending people to the Moon and 7.3 billion for science, followed by 4.2 billion for the space station and other work in orbit. The White House has asked for 18.8 billion for 2027, which would cut science by 46 per cent and raise spending on the Moon programme. Congress turned down a cut of about the same size for 2026. The United States Space Force has more than NASA: 31.6 billion for 2026, and a request for 71.1 billion for 2027. The European Space Agency's members agreed in November 2025 to pay in 22.1 billion euros over three years, the most it has ever had.
""", y="2026", w=1, cam=(-40, 42), pins=[("Washington", "NASA: 24.4 billion dollars in 2026"), ("Arlington", "Space Force: 31.6 billion dollars in 2026"), ("Paris", "European Space Agency: 22.1 billion euros over three years")], src=NASABUD, pl=["nasa", "ussf", "esa"]),
  S("What the Companies Earn", """
SpaceX is by far the largest of the space companies. It took in 18.7 billion dollars in 2025. Its rockets and crew flights brought in about 4 billion of that, and most of the rest came from its satellite internet service. Overall it lost 4.9 billion, mainly because of what it spends on its artificial intelligence business. The newer firms are small beside it, and they lose money too. In 2025 Rocket Lab took in 602 million dollars and lost 198 million, Firefly Aerospace took in 160 million and lost 298 million, and Intuitive Machines took in 210 million and lost 83 million. Blue Origin does not publish accounts. It was reported to have taken in about 800 million. These firms cover the gap with money from investors, who expect sales to grow.
""", y="2025", p="United States", at=(-98, 33), z=2.9, pins=[("Starbase", "SpaceX: 18.7 billion dollars"), ("Long Beach", "Rocket Lab: 602 million"), ("Cedar Park", "Firefly Aerospace: 160 million"), ("JSC", "Intuitive Machines: 210 million"), ("Kent WA", "Blue Origin: about 800 million")], add=["United States"], src=SPXFIN, pl=["spacex", "rocketlab", "firefly", "intuitive", "blue"]),
  S("Who Owns the Companies", """
Anyone can buy shares in Boeing, Lockheed Martin, Northrop Grumman and Airbus, and no single person controls them. SpaceX joined the stock market on 12 June 2026 and raised 75 billion dollars, the most of any company on its first day. Elon Musk owns about 42 per cent of it. His shares carry extra votes, so he holds more than 80 per cent of the votes, and the other owners cannot overrule him. Blue Origin belongs to Jeff Bezos, who took money from outside investors for the first time in 2026. Two of the main rocket makers are shared: Boeing and Lockheed Martin own half each of United Launch Alliance, and Airbus and Safran own half each of ArianeGroup. In China and Russia the main builders belong to the state.
""", y="2026", w=1, cam=(0, 45), pins=[("Starbase", "SpaceX: Elon Musk holds most votes"), ("Kent WA", "Blue Origin: Jeff Bezos"), ("Decatur", "United Launch Alliance: Boeing and Lockheed Martin"), ("Les Mureaux", "ArianeGroup: Airbus and Safran"), ("Beijing", "China's builders: the state"), ("Moscow", "Russia's builders: the state")], src=IPONPR,
    pl=["spacex", "p_musk", "blue", "p_bezos", "ula", "boeing", "lockheed", "northrop", "airbus", "arianegroup", "casc", "roscosmos"]),
 ],
 src=[{"t": "Novaspace, government space spending in 2025", "u": NOVA25},
      {"t": "New Space Economy, the same figures by country (January 2026)", "u": NOVACTY},
      {"t": "Planetary Society, NASA's 2027 budget", "u": NASABUD},
      {"t": "Government Executive, on the Space Force budget (April 2026)", "u": SFBUD},
      {"t": "Space.com, on the European Space Agency's budget (November 2025)", "u": ESABUD},
      {"t": "Via Satellite, on SpaceX's finances (May 2026)", "u": SPXFIN},
      {"t": "CBS News, on the SpaceX share sale (June 2026)", "u": IPOCBS},
      {"t": "Rocket Lab, results for 2025", "u": RKLB25},
      {"t": "Firefly Aerospace, results for 2025", "u": FLY25},
      {"t": "The Motley Fool, on Intuitive Machines and Rocket Lab (October 2026)", "u": LUNR25},
      {"t": "Yahoo Finance, on Blue Origin's first outside investment (2026)", "u": BLUE10}]))

# =====================================================================================  CHAPTER 9: the contracts
FLOWS.append(F("contracts", 6, "The Contracts",
 "How an agency buys a rocket, which contracts are the largest, and how other countries do it.",
 """
A contract is how public money turns into a rocket. It says what will be built, what will be paid, and who bears the cost if the work goes wrong. The <i>Money and contracts</i> button at the top of the map lists the largest ones, each with a link to its record.
""",
 "",
 "Older contracts repay a company whatever the work costs, newer ones fix the price, and a dozen firms hold most of the large ones.",
 [
  S("Two Ways to Buy a Spacecraft", """
NASA buys in two main ways. Under a cost-plus contract it repays the company for what the work costs and adds a fee. If the work runs late or over budget, NASA pays the difference. The Space Launch System, its Moon rocket, was built this way, and by 2023 auditors found it 6 billion dollars over budget and six years late. Under a fixed-price contract the two sides agree the price first, and the company bears any extra cost. Boeing took on its Starliner crew capsule at a fixed price and has lost more than 2 billion dollars on it. The cargo and crew trips to the space station and the new Moon landers are fixed-price too. The company usually keeps the machine and may sell its use to others.
""", y="Today", p="United States", at=(-92, 33), z=3.1, pins=[("Michoud", "Moon rocket: cost-plus"), ("KSC", "Starliner capsule: fixed price"), ("Starbase", "SpaceX Moon lander: fixed price"), ("Rocket Park", "Blue Origin Moon lander: fixed price")], add=["United States"], src=OIGSLS, pl=["nasa", "boeing", "spacex", "blue"]),
  S("NASA's Largest Contracts", """
NASA spent about 16 billion dollars through contracts in the year to September 2026. These are its largest running contracts, by the amount committed since each one began. Boeing has had 22.7 billion to build and look after the American part of the space station, since 1993. Lockheed Martin has had 15.6 billion for the Orion capsule, and Boeing 10.5 billion for the main stage of the Moon rocket. Russia's agency has had 4.7 billion for joint flights and seats to the station. Northrop Grumman has had 4.4 billion for boosters, SpaceX 3.8 billion for carrying crews and Aerojet Rocketdyne 3.5 billion for engines. The two lander contracts stand at 3.2 billion for SpaceX and 2.6 billion for Blue Origin.
""", y="December 2026", w=1, cam=(-85, 40), pins=[("JSC", "Boeing: space station, 22.7 billion"), ("Denver", "Lockheed Martin: Orion, 15.6 billion"), ("Michoud", "Boeing: Moon rocket, 10.5 billion"), ("Moscow", "Russia: joint flights, 4.7 billion"), ("Promontory", "Northrop Grumman: boosters, 4.4 billion"), ("Hawthorne", "SpaceX: crew flights, 3.8 billion"), ("Canoga Park", "Aerojet Rocketdyne: engines, 3.5 billion"), ("Starbase", "SpaceX: Moon lander, 3.2 billion"), ("Rocket Park", "Blue Origin: Moon lander, 2.6 billion")], src=USAS,
    pl=["nasa", "boeing", "lockheed", "roscosmos", "northrop", "spacex", "aerojet", "blue"]),
  S("Who Launches for the American Military", """
The United States Space Force buys launches in large blocks, because its heaviest and most secret cargo has to be sure of a rocket. In April 2025 it shared out 54 launches, to be ordered by 2029, among three companies. SpaceX got 28 of them for 5.9 billion dollars, United Launch Alliance 19 for 5.4 billion, and Blue Origin 7 for 2.4 billion. The Space Force uses more than one company on purpose, so that a failure by one does not leave it without a rocket. Blue Origin and United Launch Alliance both depend on engines that Blue Origin makes.
""", y="April 2025", p="United States", at=(-98, 32), z=2.9, pins=[("Starbase", "SpaceX: 28 launches"), ("Decatur", "United Launch Alliance: 19 launches"), ("Rocket Park", "Blue Origin: 7 launches"), ("Arlington", "United States Space Force: the buyer")], add=["United States"], src=NSSL3, pl=["ussf", "spacex", "ula", "blue"]),
  S("How Other Countries Buy", """
Europe pays to keep a rocket of its own. In 2023 France, Germany and Italy agreed to support the companies that build them, with up to 340 million euros a year for the Ariane 6 and 21 million for the smaller Vega C. Without the support each flight would cost more than customers will pay. The European Space Agency also promises each member country that its firms will get work in proportion to what the country pays in, so contracts are spread across Europe. In China and Russia the state gives the work to its own corporations and publishes little about the price. India's agency builds its rockets itself and buys parts from Indian firms. Japan's agency designed the H3 together with Mitsubishi Heavy Industries, which builds and sells it.
""", y="Today", w=1, cam=(60, 40), pins=[("Les Mureaux", "ArianeGroup: up to 340 million euros a year"), ("Colleferro", "Avio: Vega C, 21 million euros a year"), ("Beijing", "China: state corporations"), ("Moscow", "Russia: Roscosmos"), ("Thiruvananthapuram", "India: built by the agency"), ("Tobishima", "Japan: Mitsubishi Heavy Industries")], src=ESF340, pl=["esa", "arianegroup", "avio", "casc", "roscosmos", "isro", "jaxa", "mhi"]),
 ],
 src=[{"t": "USAspending.gov, the public record of American federal contracts", "u": USAS},
      {"t": "NASA Office of Inspector General, IG-23-015, on the Space Launch System", "u": OIGSLS},
      {"t": "NBC News, on Boeing's losses on the Starliner (February 2025)", "u": STARLINER},
      {"t": "United States Space Force, launch contracts of April 2025", "u": NSSL3},
      {"t": "European Spaceflight, on the support for Ariane 6 and Vega C", "u": ESF340},
      {"t": "NASA Office of Inspector General, commercial lander services (May 2026)", "u": CLPSOIG}]))

# =====================================================================================  CHAPTER 10: the law
FLOWS.append(F("law", 6, "The Law",
 "The treaties countries have signed, who gives permission to launch, who pays for damage, and who may own what is found.",
 """
The law of space is a few short treaties between countries, and a much larger number of national laws that carry them out. The <i>Space law</i> button at the top of the map lists them all, with a page on each.
""",
 "",
 "One treaty of 1967 makes each country answer for its own companies, and national laws decide who may launch, who pays for harm and who may keep what they mine.",
 [
  S("The Treaty Everything Rests On", """
The Outer Space Treaty of 1967 is the base of all space law. It says that space is free for every country to explore, that no country may claim the Moon or a planet, and that nobody may put nuclear weapons in orbit. It also says that a country must answer for what its own companies do in space, which is why companies need a licence. The map shades the 118 countries that are bound by it, and another 20 that have signed and not finished joining. Three more treaties fill in the detail: one on rescuing astronauts, one on paying for damage, and one on registering what is launched. A fifth, on the Moon, has only 17 members, and none of them launches its own crews.
""", y="1967 to today", data="ost", src=UNSTATUS, pl=["unoosa"]),
  S("Who Gives Permission to Launch", """
A company needs a licence from its own government before it can launch. In the United States the Federal Aviation Administration gives it, after checking the risk to the public, the insurance and the effect on the environment. France's space agency does the safety checks for launches from Kourou. Britain's Civil Aviation Authority licenses launches from the new sites in Scotland. In India a body called IN-SPACe has approved private launches since 2020. Japan's Cabinet Office, China's defence industry administration and New Zealand's space agency do the same job in their countries. New Zealand also has an agreement with the United States that controls who may see American rocket parts there.
""", y="Today", w=1, cam=(40, 45), pins=[("Washington", "United States: Federal Aviation Administration"), ("Paris", "France: national space agency"), ("London", "Britain: Civil Aviation Authority"), ("Ahmedabad", "India: IN-SPACe"), ("Tokyo", "Japan: Cabinet Office"), ("Beijing", "China: defence industry administration"), ("Wellington", "New Zealand: space agency")], src=P450SRC, pl=["faa", "cnes", "inspace", "uksa"]),
  S("Who Pays When Something Goes Wrong", """
If a rocket or a spacecraft hurts people in another country, the government that launched it has to pay, whoever built it. That is the rule of a treaty of 1972. It has been used openly once: in 1978 a Soviet spacecraft with a nuclear reactor broke up over northern Canada, and the Soviet Union paid 3 million Canadian dollars. At home the rules differ. An American company must carry insurance, and above that the public would cover about the next 3 billion dollars. Passengers have much less protection. They sign a paper accepting the risk, and in Texas, Florida and several other states their families cannot sue for ordinary carelessness.
""", y="1972 to today", p="North America", at=(-100, 45), z=2.5, pins=[("Great Slave Lake", "Where the Soviet spacecraft fell, 1978"), ("Washington", "American insurance law"), ("Van Horn", "Texas: passengers sign away the right to sue")], add=["United States", "Canada"], src=K954, pl=["faa", "unoosa"]),
  S("Who May Own What Is Found", """
No country may own the Moon. The treaties do not say plainly whether a company may own a rock it digs up there. In 2015 the United States passed a law saying that its companies may keep and sell what they extract. Luxembourg did the same in 2017, and the United Arab Emirates and Japan followed. The 79 countries in the American-led Artemis group have agreed that taking resources does not count as claiming territory. They also agreed that a country may set up a safety zone around its own equipment. Russia, China and some legal scholars object that a few countries are settling a question that belongs to all of them. A United Nations working group has been drafting shared principles since 2022.
""", y="2015 to today", w=1, cam=(20, 40), pins=[("Washington", "United States, 2015"), ("Luxembourg", "Luxembourg, 2017"), ("Abu Dhabi", "United Arab Emirates, 2019"), ("Tokyo", "Japan, 2021"), ("Vienna", "United Nations working group")], add=["United States", "Luxembourg", "United Arab Emirates", "Japan"], src=RESLAW, pl=["unoosa", "nasa", "interlune", "astroforge"]),
 ],
 src=[{"t": "United Nations Office for Outer Space Affairs, status of the treaties", "u": UNSTATUS},
      {"t": "United Nations, text of the Outer Space Treaty", "u": OSTTEXT},
      {"t": "Federal Aviation Administration, commercial space licences", "u": P450SRC},
      {"t": "Congressional Research Service, on launch insurance", "u": INDEM},
      {"t": "Wikipedia, Kosmos 954", "u": K954},
      {"t": "Chicago Journal of International Law, on property rights in space", "u": RESLAW}]))

# =====================================================================================  ALL OF IT
FLOWS.append(F("whole", 7, "The Whole Chain",
 "All four levels together, what runs through them, and the bodies that carry the most weight.",
 """
The four levels fit together like this. <b>1. International bodies</b> share the work: a few coordinating groups, the European Space Agency and two Moon groups. <b>2. Agencies</b> hold the public money: NASA, China's, Russia's, Europe's, India's and Japan's. <b>3. Builders</b> make the hardware: Boeing, Northrop Grumman, Lockheed Martin and Aerojet Rocketdyne for NASA's rocket and capsule, SpaceX and Blue Origin for the landers they own, and state corporations for China and Russia. Their factories are in places such as New Orleans, Starbase, Les Mureaux, Tianjin and Samara. <b>4. The ground</b> does the rest: crews train in Houston, Star City and Beijing, launch sites send them up, most from government or military land, and control rooms and antennas steer and hear them, from Houston, Pasadena, Darmstadt, Korolyov and Beijing.<br><br>Three things run through all four. <b>The money</b> starts mostly as taxes, and more than half of it is for defence. <b>The contracts</b> pass it to a dozen large firms, and newer ones leave the machine in the company's hands. <b>The law</b> makes each country answer for its own companies and leaves the question of who may own the Moon's resources unsettled.
""",
 "",
 "Four levels: international bodies, agencies, builders and the ground. Money, contracts and law run through all of them.",
 [
  S("The Bodies With the Most Weight", """
The map now shows only the bodies and people that carry the most weight. <b>The paymasters</b> are the space agencies of the United States, China, Russia, Europe, India and Japan. <b>The builders and owners</b> are SpaceX and Blue Origin, China's state rocket corporation, and Boeing, Lockheed Martin and Northrop Grumman, the contractors behind the American Moon rocket.
""", top=1, w=0, cam=(10, 55), m="The map shows the bodies and people in the directory marked as carrying the most weight. No country is shaded. The same selection can be switched on at any time with 'Show only the bodies with the most weight' in the key."),
 ],
 src=[]))
