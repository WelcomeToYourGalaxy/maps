# -*- coding: utf-8 -*-
"""Free for All: the story. Four parts on the infrastructure of space exploration: what it is made of, who pays and who owns,
the ground it leaves from, and the ground it is heading for. Each slide is one paragraph."""
from common import *

FLOWS = []

# =====================================================================================  PART 1
FLOWS.append(F("beyond", 0, "Beyond Earth Orbit",
 "Space exploration means leaving Earth orbit for the Moon, the planets and the asteroids. Very few have done it, and public money pays for nearly all of it.",
 """
Space exploration is the business of sending people and machines beyond Earth orbit. The story starts with who has gone, what it costs and the parts a mission needs. It then follows the money to the companies that own the hardware, goes down to the launch pads, and ends at the Moon's south pole, where the next landings are planned.
""",
 "",
 "",
 [
  S("Twenty-Eight People, Five Countries", """
Twenty-eight people have left Earth orbit. Twenty-four flew to the Moon on the American Apollo missions between 1968 and 1972, and twelve of them walked on it. The other four flew around it on Artemis II in April 2026. Twenty-seven were American and one was Canadian. Five governments have set a craft down gently on the Moon: the Soviet Union and the United States in 1966, China in 2013, India in 2023 and Japan in 2024. Two American companies did it in 2024 and 2025, and a Japanese company has tried twice and crashed both times. The consulting firm Novaspace expects nearly 330 Moon missions between 2025 and 2034. The two companies that have landed on the Moon so far both did so under NASA contracts.
""", y="1966 to 2034", p="The five countries that have landed on the Moon", at=(60, 35), z=1.5, cam=(40, 50),
    pins=[("Moscow", "Soviet Union, 1966"), ("Washington", "United States, 1966"), ("Beijing", "China, 2013"), ("New Delhi", "India, 2023"), ("Tokyo", "Japan, 2024")],
    add=["Russia", "United States", "China", "India", "Japan"], ex=["r_artemis2", "r_explore27"], src=ART2, pl=["nasa", "roscosmos", "cnsa", "isro", "jaxa", "intuitive", "firefly", "ispace", "novaspace"]),
  S("27 Billion Dollars a Year of Public Money", """
Novaspace, which is based in Paris, adds up what governments spend on space each year. In 2024 they put 27 billion dollars into exploration, and 12 billion of that went to the Moon. Exploration took one dollar in five of the 135 billion that governments spent on space that year. Defence took 73 billion, or 54 per cent.
""", y="2024", p="Paris and the whole world", at="Paris", z=3.0, pins=[("Paris", "Novaspace, Paris")], ex=["r_explore27", "r_def54"], src=NOVAEXP, pl=["novaspace", "nasa", "cnsa", "esa"]),
  S("The Working Parts", """
A mission beyond Earth orbit needs four things. The first is <b>a heavy rocket</b>, such as NASA's Space Launch System, built mainly by Boeing and Northrop Grumman, SpaceX's Falcon Heavy, Blue Origin's New Glenn or China's Long March 5. The second is <b>a spacecraft</b>, and for a landing a separate lander. In the United States, NASA's Jet Propulsion Laboratory built the Mars rovers Curiosity and Perseverance, Lockheed Martin built the Mars Reconnaissance Orbiter and the Juno craft at Jupiter, and the Johns Hopkins Applied Physics Laboratory built New Horizons, which flew past Pluto. In Russia, the Lavochkin Association built the later Luna and Venera probes. In Japan, NEC built the asteroid craft Hayabusa2 for the Institute of Space and Astronautical Science. In China, the China Academy of Space Technology built the Chang'e Moon landers. In Europe, Airbus built Mars Express and the Juice craft now on its way to Jupiter, and Thales Alenia Space built the Trace Gas Orbiter at Mars. The third is <b>a launch pad</b> with empty sea or land under the rocket's path. The fourth is <b>antennas</b> large enough to hear a faint signal from millions of kilometres away. NASA's network has three sites, in California, Spain and Australia, placed so that one always faces the craft as the Earth turns.
""", w=1, cam=(-30, 30), pins=[("Goldstone", "Antennas, Goldstone, California"), ("Madrid", "Antennas, near Madrid, Spain"), ("Canberra", "Antennas, near Canberra, Australia")], src=MAKERS,
    pl=["nasa", "boeing", "northrop", "spacex", "blue", "casc", "jpl", "lockheed", "apl", "lavochkin", "nec", "isas", "cast", "airbus", "thales"]),
 ],
 src=[{"t": "NASA, Artemis II crew returns to Earth (10 April 2026)", "u": ART2},
      {"t": "Novaspace, Prospects for Space Exploration (April 2025)", "u": NOVAEXP},
      {"t": "Wikipedia, List of missions to the Moon", "u": MOONLIST},
      {"t": "Lockheed Martin, Mission Support Area", "u": MAKLM}, {"t": "NEC, Hayabusa2", "u": MAKNEC}, {"t": "China Academy of Space Technology, Lunar Exploration", "u": MAKCAST},
      {"t": "Airbus, Exploration", "u": MAKERS}, {"t": "Thales Alenia Space, Exploring the Solar System", "u": MAKTAS}]))

# =====================================================================================  PART 2
FLOWS.append(F("public", 1, "The Public Pays, the Companies Own",
 "The return to the Moon is paid for by taxpayers. The rocket was bought at whatever it cost, and the landers belong to two companies.",
 """
NASA buys its way to the Moon in two ways. The older contractors were paid whatever the job cost, plus a fee. The newer ones are paid a fixed price and keep the vehicle.
""",
 "",
 "Twenty-eight people and five countries have gone beyond Earth orbit, on public money.",
 [
  S("The Moon Rocket: Whatever It Costs, Plus a Fee", """
Suppose a builder agrees to put up a house on these terms: whatever it costs, the owner pays, plus a fee. If the job runs late, the builder is paid more. That is a cost-plus contract, and it is how the United States bought its Moon rocket from Boeing, Northrop Grumman, Lockheed Martin and Aerojet Rocketdyne. NASA's inspector reported in November 2021 that the Artemis programme would cost 93 billion dollars from 2012 to 2025, and that each launch of the rocket and its capsule cost 4.1 billion. A later audit found the rocket 6 billion dollars over its plan and six years late.
""", y="2012 to 2025", p="United States", at="Huntsville", z=3.2, pins=[("Huntsville", "Moon rocket programme, Huntsville, Alabama"), ("Washington", "NASA headquarters")], add=["United States"], ex=["r_oig"], src=OIG, pl=["nasa", "nasaoig", "boeing", "northrop", "lockheed", "airbus"]),
  S("The Landers Belong to the Companies", """
The craft that will carry astronauts down to the Moon are not NASA's. The agency chose SpaceX in April 2021, for 2.89 billion dollars, and Blue Origin in May 2023, for 3.4 billion. Each company designs, builds and owns its lander, and NASA buys the trip. By March 2026 the agency had committed nearly 7 billion dollars to the landers and expected to spend more than 18 billion by 2030. Both were late. NASA's inspector, who did the count, also found that if a lander fails on the Moon there is no way to rescue the crew. SpaceX had public help long before the lander: the Washington Post counted at least 38 billion dollars of contracts, loans, subsidies and tax credits to its owner's companies over twenty years.
""", y="2019 to 2030", p="United States", at=(-105, 36), z=2.9, pins=[("Starbase", "SpaceX lander, Starbase, Texas"), ("Kent WA", "Blue Origin lander, Kent, Washington"), ("Washington", "NASA")], add=["United States"], ex=["r_hls", "r_wapo"], src=HLSOIG, pl=["nasa", "nasaoig", "spacex", "blue"]),
  S("A Customer Becomes the Head of the Space Agency", """
Jared Isaacman became head of NASA in December 2025, after a Senate vote of 67 to 30. He is a billionaire who has been to orbit twice, on private flights he bought from SpaceX and commanded. SpaceX holds about 15 billion dollars in NASA contracts, among them one of the two Moon landers. In February 2026 he rewrote the Moon plan. The third Artemis mission, once planned as the landing, will instead test the two companies' landers in Earth orbit in 2027, and the landing is now planned for 2028. He gave up his private posts when he took the job.
""", y="December 2025 to 2026", p="United States", at="Washington", z=3.6, pins=[("Washington", "NASA headquarters, Washington")], add=["United States"], ex=["r_isaac"], src=ISAAC, pl=["nasa", "spacex"]),
  S("The Rocks Left on Mars", """
Since 2021 a NASA rover has been drilling rock on Mars and sealing it in tubes for a later mission to bring home. In 2011 a national panel of scientists ranked that return first among planetary missions. In January 2026 Congress ended it, leaving 110 million dollars for future Mars work, while the crewed Moon programme went ahead. China plans to launch its own mission to collect Mars rock in 2028.
""", y="2021 to 2028", p="United States", at=(-98, 37), z=2.9, pins=[("Pasadena", "The rover's control room, Pasadena, California")], add=["United States", "China"], ex=["r_msr"], src=MSR, pl=["nasa", "jpl", "cnsa"]),
 ],
 src=[{"t": "NASA Office of Inspector General, NASA's Management of the Artemis Missions (IG-22-003, November 2021)", "u": OIG},
      {"t": "NASA Office of Inspector General, NASA's Management of the Human Landing System Contracts (March 2026)", "u": HLSREP},
      {"t": "TechCrunch, NASA picks Blue Origin-led team to build second human landing system (19 May 2023)", "u": HLSBLUE},
      {"t": "Washington Post, Elon Musk's business empire is built on $38 billion in government funding (February 2025)", "u": WAPO},
      {"t": "NASA, NASA strengthens Artemis: adds mission, refines overall architecture (2026)", "u": ARTPLAN}]))

# =====================================================================================  PART 3
FLOWS.append(F("ground", 2, "Whose Land the Rockets Leave From",
 "Every mission to the Moon or a planet starts at a launch pad. Some of the land around the pads was cleared of the people who lived on it.",
 """
A launch site needs empty land or sea beneath the rocket's path, because pieces fall off on the way up. Sites are built in remote places, and remote places are rarely empty.
""",
 "",
 "Taxpayers paid for the Moon rocket and the landers, and two companies own the landers.",
 [
  S("Thirty-Eight Places", """
The rings mark the 38 sites from which anything has reached orbit, sized by launches since 1957. Flights to the Moon and the planets leave from the same sites. Countries are shaded by launches from their soil since 2020. Of 1,499 launches in those seven years, 716 left from the United States and 434 from China. Cape Canaveral and Vandenberg are American military bases, and companies launch from them as tenants. Baikonur is a Soviet missile base that Russia rents from Kazakhstan. Europe launches from Kourou in French Guiana, a territory in South America that France has held since the seventeenth century.
""", y="1957 to 2026", data="lsite", rings=1, cam=(10, 55), src=CELES, pl=["ussf", "casc", "cnes", "roscosmos", "isro"]),
  S("Every Spaceport in the World", """
The map now shows every launch site on the public record: 229 sites in 58 countries and territories, merged from five public lists. Only 31 have been used to reach orbit since 2020. Another 45 are open and have not, 23 are planned, and the other 130 are closed or have no launch on record today. Many of the closed ones were on other people's land. France launched from the Algerian desert, Italy from a platform off Kenya, and the United States from the Pacific atolls where it tested nuclear bombs. Since 2020, 1,058 of the 1,499 launches to orbit, or 71 per cent, left from five places in two countries: Cape Canaveral, Vandenberg, Jiuquan, Xichang and Taiyuan.
""", y="1914 to 2026", ports=1, cam=(75, 32), src=SITESWP, pl=["ussf", "casc", "cnes"]),
  S("Cleared for the Launch Pad", """
At <b>Woomera, Australia</b>, in 1947, Britain and Australia set up a rocket range across the desert lands of Aboriginal peoples. At <b>Kourou, French Guiana</b>, from 1964, France took about 700 square kilometres, and more than 600 people, Creole and Indigenous, lost their land. At <b>Sriharikota, India</b>, around 1970, the Yanadi people were moved off the island that India's Moon missions now leave from. At <b>Alcântara, Brazil</b>, in the 1980s, the air force moved 312 families from communities founded by people who had escaped slavery. Each government said the land was needed for a national project.
""", y="1947 to the 1980s", p="Australia, French Guiana, India and Brazil", at=(40, 0), z=1.3, cam=(20, -20), pins=[("Woomera", "Woomera, 1947"), ("Kourou", "Kourou, 1964: more than 600 people"), ("Sriharikota", "Sriharikota, about 1970"), ("Alcantara", "Alcântara, 1980s: 312 families")],
    add=["Australia", "France", "India", "Brazil"], ex=["r_alcantara"], src=DISPLACE, pl=["cnes", "isro", "aeb"]),
 ],
 src=[{"t": "CelesTrak, satellite catalogue (public copy of the United States Space Force catalogue)", "u": CELES},
      {"t": "Room: The Space Journal, Space architecture on Earth", "u": DISPLACE},
      {"t": "Inter-American Court of Human Rights, press release on the communities of Alcântara (13 March 2025)", "u": ALCANCT}]))

FLOWS.append(F("starship", 2, "The Rocket for the Moon and Mars",
 "The rocket chosen first to land Americans on the Moon is also meant for Mars. Its neighbours, the aircraft under it and the people who build it carry the costs of testing it.",
 """
SpaceX's Moon lander is a version of Starship, the largest rocket ever built. The company builds and tests it at Boca Chica on the coast of Texas.
""",
 "",
 "Several launch sites were built on land cleared of the people who lived there.",
 [
  S("Regional Example: A Company Town on a Public Beach", """
Regional Example: the United States. Boca Chica sits beside a public beach and a wildlife refuge, in an area the Carrizo/Comecrudo people hold sacred. In May 2025 the people living around the launch site, most of them SpaceX employees, voted to make it a city called Starbase. That month the number of launches allowed from the site each year went from 5 to 25. In June the new city took over the power to close the beach and its road on weekdays, which had belonged to the elected county government.
""", y="2025", p="Boca Chica, Texas", at="Starbase", z=4.6, reg=True, pins=[("Starbase", "Starbase and Boca Chica Beach, Texas")], add=["United States"], ex=["r_starbase"], src=STARBASE, pl=["spacex"]),
  S("Two Test Flights Close the Sky", """
On 16 January 2025 the upper part of a Starship broke apart minutes after leaving Texas. Burning pieces fell across the Turks and Caicos Islands, a British territory, and airliners over the Caribbean were told to hold or turn back. On 6 March the next test ended the same way and disrupted about 240 flights. The islands were left to check their own beaches for wreckage.
""", y="January and March 2025", p="Texas and the Caribbean", at=(-82, 24), z=3.4, pins=[("Starbase", "Launch site, Texas"), ("Turks and Caicos", "Debris fell, Turks and Caicos Islands"), ("Miami", "Flights held and diverted")], arcs=[("Starbase", "Turks and Caicos")],
    add=["United States", "Turks and Caicos Islands"], ex=["r_starship240"], src=STARSHIP, pl=["spacex"]),
  S("The People Who Build the Rocket", """
In November 2023 Reuters reported on injuries at SpaceX. From medical records, emergency calls and other files it documented at least 600 since 2014 that had not been made public, among them crushed limbs, amputations, electric shocks, head and eye wounds, and one death. At the Texas launch site the injury rate in 2022 was 4.8 for every 100 workers, against an average of 0.8 for the space industry. The next year the site's rate rose to 5.9.
""", y="2014 to 2023", p="United States", at="Starbase", z=3.6, pins=[("Starbase", "SpaceX launch site, Texas")], add=["United States"], ex=["r_injury"], src=INJURY, pl=["spacex"]),
 ],
 src=[{"t": "Texas Tribune, Texas gives Starbase authority over beach closures (June 2025)", "u": STARBEACH},
      {"t": "ProPublica, SpaceX and airline safety over Florida and the Caribbean", "u": PROPUB},
      {"t": "TechCrunch, Starbase injury rates outpace rivals (July 2025)", "u": INJURY2}]))

# =====================================================================================  PART 4
FLOWS.append(F("moon", 3, "The Next Ground: The Moon's South Pole",
 "Two programmes are heading for the same few craters, and gas from the Moon has already been sold.",
 """
The Moon is large, and the places that matter on it are few. Near its south pole a handful of crater rims get almost constant sunlight, beside craters that never see the sun and hold ice. Ice means water, air and rocket fuel.
""",
 "",
 "The Moon rocket's test flights closed airspace, and its builders were injured at six times the industry rate.",
 [
  S("The Same Few Craters", """
The United States plans to land a crew near the Moon's south pole in 2028. China plans to land its own crew by 2030 and to build a base there with Russia. In 2022 NASA published 13 candidate landing regions, and Chinese mission planners had published a list of 10. Several are the same places, near the craters Shackleton, Haworth and Nobile. The sunlit ridges beside the icy craters add up to a small area, so there are few alternatives.
""", y="2022 to 2030", p="United States and China", at=(20, 45), z=1.6, cam=(10, 55), pins=[("Washington", "United States: crewed landing planned for 2028"), ("Beijing", "China: crewed landing planned by 2030")], add=["United States", "China", "Russia"], ex=["r_southpole"], src=SOUTHPOLE, pl=["nasa", "cnsa", "roscosmos"]),
  S("Moon Gas, Sold in Advance", """
In 2025 an American company, Interlune, agreed to sell the Finnish firm Bluefors up to 10,000 litres of helium-3 from the Moon every year from 2028 to 2037. Helium-3 is a rare gas used in very cold refrigeration, and Bluefors makes the refrigerators that quantum computers run in. The price was reported as more than 300 million dollars, the largest purchase of a natural resource from space so far. Interlune has yet to dig any.
""", y="2025 to 2037", p="United States", at="Seattle", z=3.0, pins=[("Seattle", "Interlune, Seattle")], add=["United States", "Finland"], ex=["r_he3"], src=HE3, pl=["interlune"]),
  S("Cargo for the Moon", """
NASA pays private firms to deliver cargo to the Moon. By 2026 it had placed 11 such orders with five companies, and four landers had launched. The one that left in January 2024, built by Astrobotic, also carried capsules from two firms that sell memorial flights, holding the ashes and DNA of about 70 people. The president of the Navajo Nation had asked NASA for a delay. The Moon is sacred in Navajo belief, he wrote, and leaving human remains on it would be a desecration. NASA replied that it did not control what a private company carried. The lander failed on the way and burned up over the Pacific, and the memorial firm Celestis said it would try again.
""", y="January 2024", p="United States", at="Window Rock", z=3.4, pins=[("Window Rock", "Navajo Nation, Window Rock, Arizona"), ("Cape Canaveral", "Launch, Florida")], add=["United States"], ex=["r_navajo"], src=NAVAJO, pl=["navajo", "nasa", "astrobotic", "celestis"]),
 ],
 src=[{"t": "SpaceNews, NASA and China are eyeing the same landing sites near the lunar south pole (2022)", "u": SOUTHPOLE},
      {"t": "NASA Office of Inspector General, Examining the commercial lander services powering NASA's return to the Moon (May 2026)", "u": CLPSOIG}]))

FLOWS.append(F("whole", 3, "The Whole in One View",
 "Every level of the story on one page, what is booked to fly next, and the bodies that carry the most weight.",
 """
The last three slides put the levels together: the money, the hardware, the ground it leaves from and the ground it is heading for.
""",
 "",
 "Two programmes are heading for the same craters, and gas from the Moon has already been sold.",
 [
  S("From the Budget to the Crater", """
<b>Governments</b> put 27 billion dollars a year into exploration. Each launch of the American Moon rocket was priced at 4.1 billion. <b>Companies</b> build the hardware, and two of them own the Moon landers, which are expected to cost the public more than 18 billion dollars. <b>Launch sites</b> are few: rockets have reached orbit from 31 since 2020, and five of those handled 71 per cent of the launches. Communities were moved for some of those sites, and at the Texas site workers were injured at six times the industry rate. <b>On the Moon,</b> the American and Chinese programmes want the same few craters, and gas from the Moon has already been sold.
""", w=1),
  S("41 Flights Beyond Earth Orbit on the Calendar", """
The public launch calendar is kept by volunteers from what agencies and companies announce. On 30 December 2026 it listed 501 flights still to come, counting six added by hand for this map. Forty-one of them, or 8 per cent, leave Earth orbit: 26 for the Moon and 15 for Mars, Venus, Jupiter, asteroids, a comet and Saturn's moon Titan. Sixteen of the 41 are booked on the rockets of two American companies, SpaceX and Blue Origin. Twenty-two leave from Florida, more than from the rest of the world combined. Only four have a launch day. The others are targets for a month, a quarter or a year, and most will slip. The box headed Upcoming launches lists every flight, and its <i>Moon and planets</i> button shows these 41.
""", y="As listed on 30 December 2026", ports=1, cam=(-55, 25), p="Where the 41 leave from", pins=[("Cape Canaveral", "Florida: 22"), ("Wenchang", "Wenchang: 4"), ("Tanegashima", "Tanegashima: 4"), ("Sriharikota", "Sriharikota: 3"), ("Kourou", "Kourou: 3"), ("Vostochny", "Vostochny: 2")], src=LL2, pl=["spacex", "blue", "nasa", "casc", "isro", "jaxa"]),
  S("The Bodies With the Most Weight", """
The map now shows only the bodies that carry the most weight, whether or not the story used them as examples. <b>The paymasters</b> are the space agencies of the United States, China, Russia, Europe, India and Japan. <b>The builders and owners</b> are SpaceX and Blue Origin, China's state rocket corporation, and Boeing, Lockheed Martin and Northrop Grumman, the contractors behind the American Moon rocket.
""", top=1, w=0, cam=(10, 55), m="The map shows the bodies in the directory marked as carrying the most weight. No country is shaded. The same selection can be switched on at any time with 'Show only the bodies with the most weight' in the key."),
 ]))
