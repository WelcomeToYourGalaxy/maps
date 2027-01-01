# -*- coding: utf-8 -*-
"""Who Runs Space: the story. A plain rundown of the industry from the top down, one level to a part:
groups of countries, space agencies, builders, the ground, and the people beside the pad. Each slide is one paragraph.
The sixth argument of F is the chapter's own one-line recap; the page shows it at the top of the chapter that follows."""
from common import *

FLOWS = []

# =====================================================================================  LEVEL 1
FLOWS.append(F("top", 0, "Above the Countries",
 "Two groups of countries are heading for the Moon, and Europe runs one agency for 23 of them.",
 """
Nobody is in charge of space. At the top of the industry are groups of countries that have agreed to work together, and almost all the money and hardware sits lower down.
""",
 "",
 "Two groups of countries are heading for the Moon, and Europe pools 23 countries in one agency.",
 [
  S("Five Levels", """
The space industry is stacked in five levels. At the top are groups of countries that agree to go to the Moon together. Under them are the national space agencies, which hold the public money and decide what flies. Under the agencies are the companies and state corporations that build the rockets, capsules and landers. Under the builders is the ground: launch pads, control rooms, antennas and the centres where crews train. At the bottom are the towns and people living beside the pads. This story goes down one level at a time and names who sits on each.
""", w=1),
  S("Two Teams for the Moon", """
Two groups of countries are heading for the Moon. The United States leads the first, called Artemis, and 79 countries have signed up to it. NASA runs it and partners supply parts. The European Space Agency pays for the module that powers the crew capsule, which Airbus builds in Bremen. Japan is developing a pressurised Moon rover with Toyota. Canada's MDA Space was building a robot arm for a station in orbit around the Moon, and when NASA dropped that station in March 2026 for a base on the surface, Canada set about reworking the arm for the ground. China and Russia lead the second group, the International Lunar Research Station, a base they plan to have working by 2035. Thirteen countries are in it. Four of them, Kazakhstan, Serbia, Thailand and Senegal, have signed up to both.
""", y="2020 to 2026", data="teams", cam=(40, 35), src=KAZ, pl=["nasa", "esa", "airbus", "jaxa", "toyota", "csa", "mda", "cnsa", "roscosmos"], ex=["r_moonbase", "r_teams"]),
  S("Europe's Shared Agency", """
Europe is the one place where countries have put their space work into a single agency. The European Space Agency has 23 member countries, a head office in Paris and 8.26 billion euros for 2026. Every three years the members' ministers meet to set the money, and in November 2025 they pledged a record 22.1 billion euros. The agency owns no factories. It hires Airbus, Thales Alenia Space and ArianeGroup to build its spacecraft and rockets, flies them from a control room in Darmstadt, Germany, and launches from Kourou in French Guiana.
""", y="2025 to 2026", p="Europe", at=(8, 49), z=3.2, pins=[("Paris", "European Space Agency, Paris"), ("Darmstadt", "Control room, Darmstadt"), ("Bremen", "Airbus, Bremen")], add=["France", "Germany"], ex=["r_esabudget"], src=ESABUD,
    pl=["esa", "airbus", "thales", "arianegroup", "esoc"]),
 ],
 src=[{"t": "Payload, ILRS member Kazakhstan joins the Artemis Accords (2026)", "u": KAZ},
      {"t": "Wikipedia, Artemis Accords (list of signatories, read 30 December 2026)", "u": ARTWIKI},
      {"t": "Wikipedia, International Lunar Research Station (list of members, read 30 December 2026)", "u": ILRSWIKI},
      {"t": "The Register, Goodbye, Lunar Gateway (24 March 2026)", "u": GATEWAY},
      {"t": "Canadian Space Agency, Canada intends to repurpose Canadarm3 investments (August 2026)", "u": CANARM},
      {"t": "Space.com, Europe passes record-breaking space budget (November 2025)", "u": ESABUD},
      {"t": "Advanced Television, ESA: 2026 budget rises 7.6% (12 January 2026)", "u": ESA2026}]))

# =====================================================================================  LEVEL 2
FLOWS.append(F("agencies", 1, "The Space Agencies",
 "Six agencies hold most of the public money. In China and Russia the state owns the builders as well.",
 """
A space agency is the part of a government that is given the space budget. It decides which missions fly and who is paid to build them.
""",
 "",
 "Six agencies hold most of the money, and NASA holds the most.",
 [
  S("The Paymasters", """
The paymasters are the space agencies of the United States, China, Russia, Europe, India and Japan. NASA is the largest, with about 24.4 billion dollars for 2026 and Jared Isaacman at its head. Shan Zhongde runs the China National Space Administration, Dmitry Bakanov runs Russia's Roscosmos, Josef Aschbacher runs the European Space Agency, V. Narayanan runs the Indian Space Research Organisation and Hiroshi Yamakawa runs the Japan Aerospace Exploration Agency. The consulting firm Novaspace counted 27 billion dollars of government money going into exploration beyond Earth orbit in 2024, and 12 billion of that was for the Moon.
""", y="2024 to 2026", cam=(60, 40), pins=[("Washington", "NASA, Washington"), ("Beijing", "China National Space Administration, Beijing"), ("Moscow", "Roscosmos, Moscow"), ("Paris", "European Space Agency, Paris"), ("Bengaluru", "Indian Space Research Organisation, Bengaluru"), ("Tokyo", "Japan Aerospace Exploration Agency, Tokyo")],
    add=["United States", "China", "Russia", "India", "Japan"], ex=["r_explore27"], src=NOVAEXP,
    pl=["nasa", "cnsa", "roscosmos", "esa", "isro", "jaxa", "novaspace", "p_isaacman", "p_shan", "p_bakanov", "p_aschbacher", "p_narayanan", "p_yamakawa"]),
  S("A Customer Becomes the Head of the Space Agency", """
Jared Isaacman became head of NASA in December 2025, after a Senate vote of 67 to 30. Isaacman is a billionaire who has been to orbit twice, on private flights bought from SpaceX, a company that holds about 15 billion dollars in NASA contracts. By the end of March 2026 the Moon plan had been rewritten. The next crewed flight, Artemis III, will stay in Earth orbit in 2027 and practise docking with the Moon landers of SpaceX and Blue Origin. Randy Bresnik commands it, with Luca Parmitano of the European Space Agency, Andre Douglas and Frank Rubio. The first landing moved to Artemis IV, planned for 2028.
""", y="December 2025 to 2026", p="United States", at="Washington", z=3.6, pins=[("Washington", "NASA headquarters, Washington")], add=["United States"], ex=["r_isaac", "r_art3"], src=ISAAC,
    pl=["nasa", "spacex", "blue", "esa", "p_isaacman", "p_bresnik", "p_parmitano", "p_douglas", "p_rubio"]),
  S("China and Russia: The State Owns the Builders", """
In China and Russia the government owns the builders too. The China National Space Administration speaks for the programme and the China Manned Space Agency runs the crewed flights. One state corporation, the China Aerospace Science and Technology Corporation, builds the Long March rockets and, through its spacecraft arm, the Chang'e Moon landers. China plans to land a crew on the Moon by 2030 with a new rocket, the Long March 10, a capsule called Mengzhou and a lander called Lanyue, and the rocket and capsule made a first low test flight in February 2026. China launched 99 rockets in 2026, its highest count. In Russia, Roscosmos is agency and manufacturer in one. It controls Energia, which builds the Soyuz crew ships, and Lavochkin, which builds the Luna probes.
""", y="2026", p="China and Russia", at=(80, 48), z=2.2, pins=[("Beijing", "Beijing: agency and state corporation"), ("Wenchang", "Wenchang: Long March 10 test, February 2026"), ("Moscow", "Roscosmos, Moscow")], add=["China", "Russia"], ex=["r_china99"], src=CNTEST,
    pl=["cnsa", "cmsa", "casc", "cast", "roscosmos", "energia", "lavochkin"]),
 ],
 src=[{"t": "Novaspace, Prospects for Space Exploration (April 2025)", "u": NOVAEXP},
      {"t": "The Planetary Society, The FY 2027 NASA budget request (2026)", "u": NASABUD},
      {"t": "CBS News, NASA announces major overhaul of Artemis moon program (27 February 2026)", "u": OVERHAUL},
      {"t": "NASA, NASA marches toward Artemis III mission in 2027, names crew members (9 June 2026)", "u": ART3CREW},
      {"t": "China Daily, China successfully conducts key flight test for manned lunar mission (11 February 2026)", "u": CNTEST},
      {"t": "Global Times, China conducted a record 99 space launches in 2026 (29 December 2026)", "u": CN99}]))

# =====================================================================================  LEVEL 3
FLOWS.append(F("builders", 2, "The Builders",
 "Who builds the rockets, capsules, landers, suits and rovers, and who owns them afterwards.",
 """
Agencies design very little themselves. They pay companies, and in China and Russia state corporations, to build the hardware. Some of it the government owns, and some of it the company keeps.
""",
 "",
 "Contractors build NASA's rocket, two companies own the Moon landers, and state corporations build for China and Russia.",
 [
  S("The Working Parts", """
A mission beyond Earth orbit needs four things. The first is <b>a heavy rocket</b>, such as NASA's Space Launch System, built mainly by Boeing and Northrop Grumman, SpaceX's Falcon Heavy, Blue Origin's New Glenn or China's Long March 5. The second is <b>a spacecraft</b>, and for a landing a separate lander. In the United States, NASA's Jet Propulsion Laboratory built the Mars rovers Curiosity and Perseverance, Lockheed Martin built the Mars Reconnaissance Orbiter and the Juno craft at Jupiter, and the Johns Hopkins Applied Physics Laboratory built New Horizons, which flew past Pluto. In Russia, the Lavochkin Association built the later Luna and Venera probes. In Japan, NEC built the asteroid craft Hayabusa2 for the Institute of Space and Astronautical Science. In China, the China Academy of Space Technology built the Chang'e Moon landers. In Europe, Airbus built Mars Express and the Juice craft now on its way to Jupiter, and Thales Alenia Space built the Trace Gas Orbiter at Mars. The third is <b>a launch pad</b> with empty sea or land under the rocket's path. The fourth is <b>antennas</b> large enough to hear a faint signal from millions of kilometres away.
""", w=1, cam=(-30, 30), src=MAKERS,
    pl=["nasa", "boeing", "northrop", "spacex", "blue", "casc", "jpl", "lockheed", "apl", "lavochkin", "nec", "isas", "cast", "airbus", "thales"]),
  S("The Moon Rocket: One Owner, Four Contractors", """
NASA's Moon rocket, the Space Launch System, and the Orion capsule on top of it belong to the government, and four American contractors build them. Boeing makes the rocket's core stage in New Orleans. Northrop Grumman makes its two boosters in Utah. Aerojet Rocketdyne makes its engines. Lockheed Martin makes Orion, the capsule the crew rides in. Airbus makes the module that powers Orion, and Europe pays for that. NASA pays the four American firms whatever the work costs plus a fee. The agency's inspector put one launch of the rocket and capsule at 4.1 billion dollars.
""", y="2012 to 2026", p="United States", at=(-98, 36), z=2.9, pins=[("New Orleans", "Boeing: core stage, New Orleans"), ("Promontory", "Northrop Grumman: boosters, Utah"), ("Canoga Park", "Aerojet Rocketdyne: engines"), ("Huntsville", "NASA's rocket office, Huntsville"), ("KSC", "Launch, Kennedy Space Center")],
    add=["United States"], ex=["r_oig"], src=OIG, pl=["nasa", "nasaoig", "boeing", "northrop", "aerojet", "lockheed", "airbus", "msfc", "ksc"]),
  S("The Landers Belong to the Companies", """
The craft that will carry astronauts down to the Moon are not NASA's. The agency chose SpaceX in April 2021, for 2.89 billion dollars, and Blue Origin in May 2023, for 3.4 billion. Each company designs, builds and owns its lander, and NASA buys the trip. SpaceX's lander is a version of its Starship rocket, built at Starbase in Texas. Blue Origin's is called Blue Moon. SpaceX had public help long before the lander: the Washington Post counted at least 38 billion dollars of contracts, loans, subsidies and tax credits to its owner's companies over twenty years.
""", y="2021 to 2026", p="United States", at=(-105, 36), z=2.9, pins=[("Starbase", "SpaceX lander, Starbase, Texas"), ("Kent WA", "Blue Origin lander, Kent, Washington"), ("Washington", "NASA")], add=["United States"], ex=["r_hls", "r_wapo"], src=HLSOIG,
    pl=["nasa", "spacex", "blue"]),
  S("Suits and Moon Cars", """
Smaller firms supply what the crews will wear and drive. Axiom Space in Houston makes the Moon suits, designed with the fashion house Prada, and the Artemis III crew will try one in orbit. In May 2026 NASA hired two companies to build the first cars for astronauts on the Moon: Astrolab of Hawthorne, California, for 219 million dollars, and Lunar Outpost of Golden, Colorado, for 220 million. Blue Origin was hired to carry the cars to the surface on its cargo lander. As with the crew landers, NASA is buying a service and the companies keep the vehicles.
""", y="2026", p="United States", at=(-104, 35), z=3.0, pins=[("JSC", "Axiom Space: suits, Houston"), ("Hawthorne", "Astrolab: Moon car, Hawthorne"), ("Golden", "Lunar Outpost: Moon car, Golden"), ("Kent WA", "Blue Origin: delivery")], add=["United States"], ex=["r_ltv"], src=LTV,
    pl=["nasa", "axiom", "astrolab", "lunaroutpost", "blue"]),
  S("Cargo for the Moon", """
NASA pays private firms to deliver cargo to the Moon. By 2026 it had placed 11 such orders with five companies, and four landers had launched. Three reached the surface: two from Intuitive Machines of Houston, which both ended on their sides, and one from Firefly Aerospace of Texas, which landed upright in March 2025. The one that left in January 2024, built by Astrobotic of Pittsburgh, also carried capsules from two firms that sell memorial flights, holding the ashes and DNA of about 70 people. It failed on the way and burned up over the Pacific.
""", y="2024 to 2026", p="United States", at=(-90, 34), z=3.0, pins=[("Pittsburgh", "Astrobotic, Pittsburgh"), ("JSC", "Intuitive Machines, Houston"), ("Cedar Park", "Firefly Aerospace, Cedar Park"), ("Cape Canaveral", "Launch, Florida")], add=["United States"], ex=["r_ashes"], src=CLPSOIG,
    pl=["nasa", "astrobotic", "intuitive", "firefly", "celestis"]),
  S("The First Sale From the Moon", """
In 2025 an American company, Interlune, agreed to sell the Finnish firm Bluefors up to 10,000 litres of helium-3 from the Moon every year from 2028 to 2037. Helium-3 is a rare gas used in very cold refrigeration, and Bluefors makes the refrigerators that quantum computers run in. Interlune has yet to dig any.
""", y="2025 to 2037", p="United States and Finland", at=(-40, 58), z=1.9, cam=(-40, 58), pins=[("Seattle", "Interlune, Seattle"), ("Helsinki", "Bluefors, Helsinki")], add=["United States", "Finland"], ex=["r_he3"], src=HE3, pl=["interlune"]),
 ],
 src=[{"t": "Airbus, Exploration", "u": MAKERS}, {"t": "Lockheed Martin, Mission Support Area", "u": MAKLM}, {"t": "NEC, Hayabusa2", "u": MAKNEC}, {"t": "China Academy of Space Technology, Lunar Exploration", "u": MAKCAST}, {"t": "Thales Alenia Space, Exploring the Solar System", "u": MAKTAS},
      {"t": "NASA Office of Inspector General, NASA's Management of the Artemis Missions (IG-22-003, November 2021)", "u": OIG},
      {"t": "NASA Office of Inspector General, NASA's Management of the Human Landing System Contracts (March 2026)", "u": HLSREP},
      {"t": "Washington Post, Elon Musk's business empire is built on $38 billion in government funding (February 2025)", "u": WAPO},
      {"t": "GeekWire, NASA taps Blue Origin to deliver lunar rovers for Moon Base initiative (May 2026)", "u": LTV},
      {"t": "NASA, NASA provides update on Moon Base rovers, landers, missions (26 May 2026)", "u": LTVNASA},
      {"t": "Scientific American, NASA reveals astronauts who will fly Artemis III (June 2026)", "u": SUITS},
      {"t": "NASA Office of Inspector General, Examining the commercial lander services powering NASA's return to the Moon (May 2026)", "u": CLPSOIG},
      {"t": "National Public Radio, 7 January 2024", "u": NAVAJO},
      {"t": "Bluefors, press release of 16 September 2025", "u": HE3}]))

# =====================================================================================  LEVEL 4
FLOWS.append(F("ground", 3, "The Ground",
 "The pads rockets leave from, the rooms they are flown from, the dishes that hear them and the centres where crews train.",
 """
Everything sent into space stays tied to a few places on the ground: the pad it leaves from, the control room that flies it and the antennas that hear it.
""",
 "",
 "Rockets reach orbit from 38 sites, and five of them handle most launches.",
 [
  S("Thirty-Eight Launch Sites", """
The rings mark the 38 sites from which anything has reached orbit, sized by launches since 1957. Countries are shaded by launches from their soil since 2020: 716 of the 1,499 left from the United States and 434 from China. Who owns the pad differs from place to place. Kennedy Space Center in Florida is NASA's. Cape Canaveral next door and Vandenberg in California are military bases where companies launch as tenants. Starbase in Texas belongs to SpaceX. Russia rents Baikonur from Kazakhstan. Europe launches from Kourou in French Guiana. China's Moon rockets leave from Wenchang on Hainan island, India's from Sriharikota and Japan's from Tanegashima.
""", y="1957 to 2026", data="lsite", rings=1, cam=(10, 55), src=CELES, pl=["ksc", "ussf", "spacex", "roscosmos", "cnes", "casc", "isro", "jaxa"]),
  S("Every Spaceport in the World", """
The map now shows every launch site on the public record: 229 in 58 countries and territories. Only 31 have been used to reach orbit since 2020. Another 45 are open and have not, 23 are planned, and 130 are closed or have no launch on record today. Five sites in two countries, Cape Canaveral, Vandenberg, Jiuquan, Xichang and Taiyuan, handled 1,058 of the 1,499 launches since 2020, or 71 per cent.
""", y="1914 to 2026", ports=1, cam=(75, 32), src=SITESWP, pl=["ussf", "casc"]),
  S("The Control Rooms", """
Once a craft leaves the pad, a control room takes over. NASA flies its crews from the Johnson Space Center in Houston and its robot craft from the Jet Propulsion Laboratory in Pasadena, which the California Institute of Technology manages. The European Space Agency flies from Darmstadt in Germany, China from the Beijing Aerospace Control Center, Russia from Korolyov outside Moscow, Japan from Tsukuba and India from Bengaluru. NASA's launches are run from the Kennedy Space Center in Florida, and its Moon rocket is managed from the Marshall Space Flight Center in Huntsville, Alabama.
""", w=1, cam=(20, 40), pins=[("JSC", "Johnson Space Center, Houston"), ("Pasadena", "Jet Propulsion Laboratory, Pasadena"), ("Darmstadt", "Darmstadt"), ("Beijing", "Beijing"), ("Korolyov", "Korolyov"), ("Tsukuba", "Tsukuba"), ("Bengaluru", "Bengaluru")], src=CALTECH,
    pl=["jsc", "jpl", "esoc", "bacc", "tsup", "tsukuba", "ksc", "msfc", "isro", "nasa", "esa"]),
  S("The Antennas", """
A craft near Mars is heard through a dish the size of a building. NASA has three antenna sites, at Goldstone in California, near Madrid in Spain and near Canberra in Australia, spaced around the world so that one always faces the craft as the Earth turns. The Jet Propulsion Laboratory runs them. Europe has three of its own, at New Norcia in Australia, Cebreros in Spain and Malargüe in Argentina. China listens from Jiamusi and Kashgar and from a station in Neuquén, Argentina. Japan uses Usuda, in the mountains of Nagano, and India uses Byalalu, outside Bengaluru.
""", w=1, cam=(60, 10), pins=[("Goldstone", "NASA: Goldstone"), ("Madrid", "NASA: near Madrid"), ("Tidbinbilla", "NASA: near Canberra"), ("New Norcia", "Europe: New Norcia"), ("Cebreros", "Europe: Cebreros"), ("Malargue", "Europe: Malargüe"), ("Jiamusi", "China: Jiamusi"), ("Kashgar", "China: Kashgar"), ("Neuquen", "China: Neuquén"), ("Usuda", "Japan: Usuda"), ("Byalalu", "India: Byalalu")], src=DSNWP,
    pl=["jpl", "goldstone", "madrid", "canberra", "newnorcia", "cebreros", "malargue", "jiamusi", "kashgar", "neuquen", "usuda", "byalalu"]),
  S("The Crews", """
Twenty-eight people have left Earth orbit. Twenty-four flew to the Moon on the American Apollo missions between 1968 and 1972. The other four flew around it on Artemis II in April 2026: Reid Wiseman, Victor Glover and Christina Koch of NASA and Jeremy Hansen of the Canadian Space Agency. NASA had 32 active astronauts in November 2026 and was recruiting more. They train at the Johnson Space Center in Houston. Russia's cosmonauts train at Star City near Moscow, Europe's astronauts in Cologne, Japan's in Tsukuba and China's in Beijing.
""", y="1968 to 2026", w=1, cam=(10, 45), pins=[("JSC", "Johnson Space Center, Houston"), ("Star City", "Star City"), ("Cologne", "Cologne"), ("Tsukuba", "Tsukuba"), ("Beijing", "Beijing")], ex=["r_artemis2", "r_astro32"], src=ART2,
    pl=["jsc", "starcity", "eac", "tsukuba", "cmsa", "csa", "p_wiseman", "p_glover", "p_koch", "p_hansen", "nasa"]),
 ],
 src=[{"t": "CelesTrak, satellite catalogue (public copy of the United States Space Force catalogue)", "u": CELES},
      {"t": "Wikipedia, List of rocket launch sites", "u": SITESWP},
      {"t": "Wikipedia, NASA Deep Space Network", "u": DSNWP}, {"t": "Wikipedia, ESTRACK", "u": ESTRACK}, {"t": "Wikipedia, Chinese Deep Space Network", "u": CDSN},
      {"t": "NASA, Artemis II crew returns to Earth (10 April 2026)", "u": ART2},
      {"t": "Associated Press, NASA is looking for new astronauts (9 November 2026)", "u": ASTRO32}]))

# =====================================================================================  LEVEL 5
FLOWS.append(F("local", 4, "Beside the Pad",
 "The bottom level: the land the pads stand on, and the people who lived there.",
 """
A launch site needs empty land or sea beneath the rocket's path, because pieces fall off on the way up. Sites are built in remote places, and remote places are rarely empty.
""",
 "",
 "Land was cleared for the pads, and at Boca Chica the launch company became the town.",
 [
  S("Cleared for the Launch Pad", """
At <b>Woomera, Australia</b>, in 1947, Britain and Australia set up a rocket range across the desert lands of Aboriginal peoples. At <b>Kourou, French Guiana</b>, from 1964, France took about 700 square kilometres, and more than 600 people, Creole and Indigenous, lost their land. At <b>Sriharikota, India</b>, around 1970, the Yanadi people were moved off the island that India's Moon missions now leave from. At <b>Alcântara, Brazil</b>, in the 1980s, the air force moved 312 families from communities founded by people who had escaped slavery. Each government said the land was needed for a national project.
""", y="1947 to the 1980s", p="Australia, French Guiana, India and Brazil", at=(40, 0), z=1.3, cam=(20, -20), pins=[("Woomera", "Woomera, 1947"), ("Kourou", "Kourou, 1964: more than 600 people"), ("Sriharikota", "Sriharikota, about 1970"), ("Alcantara", "Alcântara, 1980s: 312 families")],
    add=["Australia", "France", "India", "Brazil"], ex=["r_alcantara"], src=DISPLACE, pl=["cnes", "isro", "aeb"]),
  S("Regional Example: A Company Town on a Public Beach", """
Regional Example: the United States. Boca Chica sits beside a public beach and a wildlife refuge, in an area the Carrizo/Comecrudo people hold sacred. In May 2025 the people living around the launch site, most of them SpaceX employees, voted to make it a city called Starbase. That month the number of launches allowed from the site each year went from 5 to 25. In June the new city took over the power to close the beach and its road on weekdays, which had belonged to the elected county government.
""", y="2025", p="Boca Chica, Texas", at="Starbase", z=4.6, reg=True, pins=[("Starbase", "Starbase and Boca Chica Beach, Texas")], add=["United States"], ex=["r_starbase"], src=STARBASE, pl=["spacex"]),
 ],
 src=[{"t": "Room: The Space Journal, Space architecture on Earth", "u": DISPLACE},
      {"t": "Inter-American Court of Human Rights, press release on the communities of Alcântara (13 March 2025)", "u": ALCANCT},
      {"t": "Scientific American, Starbase", "u": STARBASE},
      {"t": "Texas Tribune, Texas gives Starbase authority over beach closures (June 2025)", "u": STARBEACH}]))

# =====================================================================================  ALL FIVE
FLOWS.append(F("whole", 5, "The Whole Chain",
 "Every level on one slide, what is booked to fly next, and the bodies that carry the most weight.",
 """
The last three slides put the five levels back together.
""",
 "",
 "Five levels: groups of countries, agencies, builders, the ground, and the people beside the pad.",
 [
  S("From the Top to the Beach", """
<b>Groups of countries:</b> 79 have signed up to the American-led Artemis programme and 13 to the Chinese and Russian Moon base, and 23 share the European Space Agency. <b>Agencies:</b> six hold most of the public money, and NASA holds the most. <b>Builders:</b> Boeing, Northrop Grumman, Lockheed Martin and Aerojet Rocketdyne build NASA's rocket, SpaceX and Blue Origin own the Moon landers, and state corporations build for China and Russia. <b>The ground:</b> 38 sites have reached orbit, five of them handle 71 per cent of launches, and a few control rooms and antenna sites fly and hear everything sent further. <b>Beside the pad:</b> people were moved off the land at Woomera, Kourou, Sriharikota and Alcântara, and at Boca Chica the company became the town.
""", w=1),
  S("What Flies Next", """
The box headed Upcoming launches lists every flight on the public launch calendar. On 30 December 2026 it held 501. Forty-one of them leave Earth orbit: 26 for the Moon and 15 for Mars, Venus, Jupiter, asteroids, a comet and Saturn's moon Titan. Twenty-two of the 41 leave from Florida, and 16 ride on the rockets of SpaceX or Blue Origin. Only four have a launch day. The <i>Moon and planets</i> button shows these 41.
""", y="As listed on 30 December 2026", ports=1, cam=(-55, 25), p="Where the 41 leave from", pins=[("Cape Canaveral", "Florida: 22"), ("Wenchang", "Wenchang: 4"), ("Tanegashima", "Tanegashima: 4"), ("Sriharikota", "Sriharikota: 3"), ("Kourou", "Kourou: 3"), ("Vostochny", "Vostochny: 2")], src=LL2, pl=["spacex", "blue", "nasa", "casc", "isro", "jaxa", "mhi"]),
  S("The Bodies With the Most Weight", """
The map now shows only the bodies and people that carry the most weight. <b>The paymasters</b> are the space agencies of the United States, China, Russia, Europe, India and Japan. <b>The builders and owners</b> are SpaceX and Blue Origin, China's state rocket corporation, and Boeing, Lockheed Martin and Northrop Grumman, the contractors behind the American Moon rocket.
""", top=1, w=0, cam=(10, 55), m="The map shows the bodies and people in the directory marked as carrying the most weight. No country is shaded. The same selection can be switched on at any time with 'Show only the bodies with the most weight' in the key."),
 ]))
