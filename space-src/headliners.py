# -*- coding: utf-8 -*-
"""The launches highlighted in the side box, each with one line on why it is news.
A launch is highlighted if it carries people or a craft built for them; goes to the Moon, a planet, an asteroid or a comet;
carries a telescope or observatory; is the first flight of a large new rocket; or is a first of its kind in business.
Every future mission on When Rockets Fly (https://whenrocketsfly.com/) is included. Each entry: pattern on the launch name, note, link."""
N = "https://www.nasa.gov/"; SN = "https://science.nasa.gov/mission/"; E = "https://www.esa.int/Science_Exploration/Space_Science/"
H = [
 (r"\| Starliner-1$", "Boeing's capsule goes to the space station with cargo and no crew. Its 2024 test flight left two astronauts waiting there for nine months.", ""),
 (r"\| Starliner-\d", "A crew flight to the space station booked on Boeing's capsule.", ""),
 (r"Starship Flight", "A test of the largest rocket ever built, carrying its owner's own Starlink satellites. It is planned as the rocket's first launch from Florida.", ""),
 (r"Griffin Mission One", "A private lander meant to carry NASA's water-hunting rover to the Moon. NASA took its rover off, and a company's rover rides in its place.", ""),
 (r"\| Crew-\d+", "A NASA crew rotation to the space station on SpaceX's capsule.", ""),
 (r"Soyuz MS-", "Two Russians and an American to the space station, from Kazakhstan.", ""),
 (r"\| Haven-1$", "Planned as the first space station owned by a single company, Vast.", ""),
 (r"Haven-1 Crew-1", "The first crew for a privately owned station: four people for ten days.", ""),
 (r"Nova-C IM-3", "Third Moon landing attempt by Intuitive Machines, with 130 kilograms of cargo. Its first two landers ended on their sides.", ""),
 (r"Nova-C IM-4", "Fourth Moon lander from Intuitive Machines, with two satellites to relay data from the surface.", ""),
 (r"Gaganyaan-1$", "First uncrewed test in orbit of the capsule meant to make India the fourth country to launch its own people.", ""),
 (r"Gaganyaan-4$", "Planned as the first Indian spacecraft with a crew on board.", ""),
 (r"Blue Moon Pathfinder$", "First flight of Blue Origin's cargo lander for the Moon.", ""),
 (r"Blue Moon Pathfinder Mission 2", "Carries NASA's VIPER rover to look for water ice at the Moon's south pole. NASA cancelled the rover in 2024 to save money, then gave it to Blue Origin to deliver.", ""),
 (r"Blue Origin HLS", "A test version of Blue Origin's Moon lander, for the Artemis III crew to dock with in Earth orbit.", N + "reference/human-landing-systems/"),
 (r"SpaceX HLS", "A test version of SpaceX's Moon lander, for the Artemis III crew to dock with in Earth orbit.", N + "reference/human-landing-systems/"),
 (r"Artemis III$", "Four astronauts test docking with the companies' landers in Earth orbit. It was once planned as the first landing.", N + "mission/artemis-iii/"),
 (r"Artemis IV$", "Planned as the first landing of people on the Moon since 1972.", N + "mission/artemis-iv"),
 (r"Artemis V$", "Planned as the second Artemis landing, near the Moon's south pole.", N + "event/artemis-v/"),
 (r"Artemis VII?$", "A later crewed Artemis flight. No firm date.", ""),
 (r"AstroForge", "First flight of a new reusable rocket from Stoke Space, carrying a test craft for a company that wants to mine asteroids.", ""),
 (r"PLATO", "European telescope with 26 cameras, looking for rocky planets around stars like the Sun.", E + "Plato"),
 (r"Turkish Lunar", "Türkiye's first spacecraft to the Moon. The mission ends with a deliberate crash.", ""),
 (r"Dream Chaser CRS 2 Flight 1", "First flight of a small cargo spaceplane.", ""),
 (r"Vast-PAM", "A company sells the seats. The crew named so far includes government astronauts from France, Czechia and Greece.", ""),
 (r"Axiom Space Mission", "Three private astronauts and a professional commander, for a month on the space station.", ""),
 (r"Purdue 1", "A professor, a student and three alumni of one American university, on a private flight to the edge of space.", ""),
 (r"COSI ", "NASA telescope for gamma rays, to study how matter is made and destroyed.", ""),
 (r"Blue Ghost Lunar Lander Mission 2", "A landing on the far side of the Moon, with a radio telescope experiment for NASA.", ""),
 (r"Astrobotic-3", "A third Moon mission by Astrobotic. No details are published.", ""),
 (r"Xuntian", "China's space telescope, built to survey about 17,500 square degrees of sky.", ""),
 (r"Chang'e 7", "China's search for water ice at the Moon's south pole. It was called off a day before launch in August 2026.", "https://scientificamerican.com/article/china-delays-ambitious-change-7-moon-mission-until-2027"),
 (r"Chang'e 8", "China's test of using lunar soil and ice, ahead of a base at the south pole.", ""),
 (r"Chandrayaan-4", "India's attempt to bring back rock from near the Moon's south pole. It takes two launches.", ""),
 (r"Long March 10A", "First flight of the rocket for China's new crew capsule.", ""),
 (r"Long March 10 ", "First flight of the rocket meant to take China's astronauts to the Moon.", ""),
 (r"Neutron \| Demo", "First flight of Rocket Lab's larger rocket.", ""),
 (r"Terran R \| Demo", "First flight of Relativity Space's large rocket.", ""),
 (r"Venus Life Finder", "A small privately run probe that will spend about five minutes in the clouds of Venus, looking for organic molecules.", ""),
 (r"Luna 26", "Russian orbiter to scout landing sites on the Moon. The last Russian Moon mission crashed in 2023.", ""),
 (r"Luna 27", "Russian lander to prospect for minerals and ice near the Moon's south pole.", ""),
 (r"MBR Explorer", "Emirati mission to seven asteroids, ending with a lander.", "https://space.gov.ae/en/initiatives-and-projects/uae-mission-to-asteroid-belt-ema"),
 (r"DESTINY\+", "Two asteroid missions on one rocket. The European one meets Apophis as it passes close to the Earth in April 2029.", "https://destiny.isas.jaxa.jp/"),
 (r"NEO Surveyor", "NASA telescope to find asteroids that could hit the Earth.", ""),
 (r"ispace Mission 3", "A Japanese company's third attempt to land on the Moon, with a larger lander. The first two crashed.", ""),
 (r"Dragonfly", "NASA's 875-kilogram drone, to fly between sites on Saturn's moon Titan.", SN + "dragonfly/"),
 (r"Comet Interceptor", "Three European and Japanese craft that wait in space for a comet arriving from the edge of the solar system.", E + "Comet_Interceptor"),
 (r"Rosalind Franklin", "European rover to drill two metres into Mars for traces of life. Europe dropped its Russian partner over the invasion of Ukraine.", "https://explorationscience.esa.int/project/exomars-rosalind-franklin-rfm/"),
 (r"Mars Telecommunications Orbiter", "A relay for all traffic between NASA's Mars missions and the Earth, built and run by Blue Origin.", ""),
 (r"PROMISE", "NASA's nuclear-powered rover, to prospect for resources at the Moon's south pole.", ""),
 (r"LUPEX", "Japan and India's rover to measure water at the Moon's south pole.", "https://humans-in-space.jaxa.jp/en/biz-lab/tech/lupex/"),
 (r"Astrolab CLV-1", "One of two company-built cars NASA has chosen for its crews on the Moon.", ""),
 (r"Lunar Outpost Pegasus", "The other company-built car NASA has chosen for its crews on the Moon.", ""),
 (r"MoonFall", "Three NASA drones to scout the Moon ahead of its astronauts.", ""),
 (r"Lazuli", "A three-metre space telescope paid for by Schmidt Sciences, a private foundation.", ""),
 (r"Terran R \| Mars", "A Mars mission on a rocket that has not flown yet.", ""),
 (r"Suncatcher", "Google's test of running artificial intelligence computers in orbit.", ""),
 (r"\| Starcloud", "A launch booked by a company that wants to put data centres in orbit.", ""),
 (r"\| Starlab", "A private space station planned by Voyager and Airbus.", ""),
 (r"Gateway PPE", "The core of a planned station in orbit around the Moon. No launch year is set.", ""),
 (r"Argonaut", "First flight of Europe's own Moon lander.", ""),
 (r"EnVision", "European orbiter to map Venus.", E + "Envision/Envision_factsheet"),
 (r"ARIEL", "European telescope to study the air of about a thousand planets around other stars.", E + "Ariel"),
 (r"LISA\)", "Three European craft 2.5 million kilometres apart, to detect ripples in space itself.", E + "LISA"),
]
# On When Rockets Fly but not yet given a launch entry in Launch Library, so added from the sources named.
# name, rocket, sort date, precision, place id, note, link
X = [
 ("Venus Orbiter Mission", "LVM3", "2028-03-29", "Day", 14, "India's first mission to Venus.", "https://en.wikipedia.org/wiki/Venus_Orbiter_Mission", "Indian Space Research Organization"),
 ("Tianwen-3", "Long March 5, two launches", "2028-12-31", "Year", 8, "China's plan to bring rock back from Mars by 2031, ahead of any American mission.", "https://www.space.com/astronomy/mars/china-on-track-to-launch-mars-sample-return-mission-in-2028-if-accurate-this-represents-a-sputnik-moment", "China National Space Administration"),
 ("Xihe-2", "Long March 3B", "2028-12-31", "Year", 16, "Chinese observatory to watch solar storms from the side.", "https://astronomy.nju.edu.cn/EN/NewsEvents/20260203/i358081.html", "China National Space Administration"),
 ("DAVINCI", "Rocket not chosen", "2030-12-31", "Month", None, "NASA probe to drop through the air of Venus. The White House proposed cancelling it, and Congress kept it funded.", "https://mezha.ua/en/news/nasa-davinci-veritas-venus-316207/", "NASA"),
 ("Tianwen-4", "Long March 5", "2030-12-31", "Year", 8, "China's mission to Jupiter and its moon Callisto.", "https://en.wikipedia.org/wiki/Tianwen-4", "China National Space Administration"),
 ("VERITAS", "Rocket not chosen", "2031-12-31", "Year", None, "NASA orbiter to map Venus by radar, no earlier than 2031. The White House proposed cancelling it, and Congress kept it funded.", "https://science.nasa.gov/mission/veritas/", "NASA"),
]

# A launch is counted as leaving Earth orbit for the Moon, a planet, an asteroid or a comet if its name matches this pattern.
# Telescopes and crewed flights that stay in Earth orbit (Artemis III among them) are not counted. The page applies the same pattern to the live list.
BY = r"Artemis (IV|V|VI|VII)$|Lunar|Moon|Luna 2|Chang'e|Chandrayaan|Nova-C|Griffin|Blue Ghost|ispace|Astrobotic|LUPEX|PROMISE| LTV|Gateway|Argonaut|\bMars\b|Tianwen|Venus|DAVINCI|EnVision|VERITAS|Dragonfly|Comet|DESTINY|MBR Explorer|Rosalind"
MOON = r"Artemis|Lunar|Moon|Luna 2|Chang'e|Chandrayaan|Nova-C|Griffin|Blue Ghost|ispace|Astrobotic|LUPEX|PROMISE| LTV|Gateway|Argonaut"

# The database files military and secret flights under one heading. They are split by who the flight is for: SEC matches the two spy agencies
# (the United States National Reconnaissance Office and Japan's Cabinet Satellite Intelligence Center); the rest of the heading is military.
# MIL is used only for flights that are newer than the stored list, which reach the page without a heading.
SEC = r"NROL|\bNRO\b|^IGS\b"
MIL = r"^USSF|\(USSF|^SDA Tranche|^STP-|^VICTUS|^JSDF|COMSATBw|^WGS-|^SBS-|^NGG-"
