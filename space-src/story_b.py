# -*- coding: utf-8 -*-
"""First Come, First Served: parts 4 to 7 (who holds the sky; the ground; what is left behind; the next claim and the whole)."""
from common import *

FLOWS = []

# =====================================================================================  PART 4
FLOWS.append(F("one", 3, "One Company Carries Most of What Goes Up",
 "A single firm launches most of the world's satellites, owns most of them, and is controlled by one person.",
 """
The rules reward whoever moves first, and public money paid for the first moves. This part looks at who ended up holding the sky.

In most industries a firm with a tenth of the market is large. In this one, a single company launched 85 per cent of all the satellites sent up in 2025 and owns 63 per cent of all that are working. It sells the rides its rivals need in order to compete with it.

That is a concentration with few parallels in any trade. It matters to anyone who uses a service from orbit, to any country that depends on one, and to every later chapter of this story.
""",
 "The first slide measures the launch share. The second measures the satellite share. The third asks who the network reaches. The fourth shows who controls the company after the largest share sale in history. The fifth is the day that control was used over a battlefield.",
 "The agencies that license the industry are told to promote it, are led by its customers and insure its accidents.",
 [
  S("85 Per Cent of Everything Launched", """
An American research firm, BryceTech, counts every launch. For 2025 it found that SpaceX launched 85 per cent of all the satellites placed in orbit that year. The rockets of all companies and countries together lifted about 2.7 million kilograms of satellites.

The gap in flights is as wide. SpaceX flew 171 times in 2025. Europe's launch company flew 7 times. The main American rival, owned by Boeing and Lockheed Martin, flew 6.

A company that wants to put up a competing internet network usually has to buy the launch from the firm it means to compete with. Amazon, OneWeb and others have all done so.

The rocket is reusable and the price is lower than anyone else's, which is how the share was won. But a market with one seller of the cheap ride is a market where that seller decides who else gets to orbit, when, and at what price.
""", y="2025", p="United States", at="Cape Canaveral", z=2.8, pins=[("Cape Canaveral", "Cape Canaveral, Florida"), ("Vandenberg", "Vandenberg, California"), ("Starbase", "Starbase, Texas")], add=["United States"], rings=1, ex=["r_bryce"], src=BRYCE, pl=["spacex", "ula", "ariane", "bryce", "amazon"]),
  S("63 Per Cent of Every Working Satellite", """
SpaceX launches so often because its main customer is itself. Most of its flights carry Starlink, its own internet network.

The catalogue listed 11,167 working Starlink satellites at the end of 2026, out of 17,718 of all kinds. The next largest fleets are far behind: 683 for the British-based OneWeb, 451 for Amazon's network and 288 and 275 for the two Chinese ones.

By 30 September 2026 Starlink had 13.6 million subscribers in 174 countries and territories. Its income pays for more launches, and each launch widens the lead.

This is what the chain from an earlier chapter looks like when one firm owns every link: the rocket, the satellite, the radio licence, the ground station and the customer. A rival has to build all five at once to compete, and has to rent the first from the firm it is competing with.
""", y="28 December 2026", ex=["r_active"], src=SUBS, pl=["spacex", "eutelsat", "amazon", "satnet", "spacesail"]),
  S("Who the Network Reaches", """
Satellite internet is promoted as the answer for the people cable never reached. The United Nations agency that counts them found 2.2 billion people still offline in 2025. Ninety-six per cent of them live in low- and middle-income countries. In high-income countries 94 per cent of people use the internet, and in low-income countries 23 per cent.

Against that, 13.6 million subscriptions is small. And a subscription needs a dish, a power supply and a monthly fee set by a company whose first duty is to its shareholders. The company's reports show the income it earns per subscriber falling as it expands abroad at lower prices.

Coverage from orbit is nearly worldwide, so the limit on who gets connected is price.

The people offline are mostly offline because they are poor. A sky filled in their name still charges them at the door, and the congestion it causes is shared by everyone, connected or not.
""", y="2025 to 2026", p="Geneva and the whole world", at="Geneva", z=3.0, pins=[("Geneva", "International Telecommunication Union, Geneva")], ex=["r_offline"], src=ITUFF, pl=["itu", "spacex"]),
  S("The Largest Share Sale in History", """
In February 2026 SpaceX absorbed its owner's artificial intelligence company. On 11 June 2026 it sold shares to the public for the first time.

It raised 75 billion dollars, the most any company has ever raised in such a sale. The previous record, set by Saudi Arabia's state oil company in 2019, was about 26 billion. The price valued SpaceX at 1.77 trillion dollars. Its revenue the year before was 18.7 billion dollars and it was running at a loss.

The new shareholders bought a claim on the profits. They did not buy control. After the sale Elon Musk kept about 82 per cent of the votes, and the sale made him the first person worth a trillion dollars.

So the company that holds most of the satellites in a sky the treaty calls the province of all mankind answers, on every decision that matters, to one man. The next slide shows a decision he made.
""", y="11 June 2026", p="New York and Starbase", at=(-88, 34), z=2.6, pins=[("New York", "Nasdaq stock exchange, New York"), ("Starbase", "SpaceX, Starbase, Texas")], add=["United States"], ex=["r_ipo"], src=IPONPR, pl=["spacex"]),
  S("Regional Example: The Switch Over Kherson", """
Regional Example: Ukraine. After Russia invaded in 2022, Ukraine's army came to rely on Starlink. Its drones, artillery spotters and field commanders used the network to talk to each other.

In July 2025 Reuters reported what happened during a Ukrainian advance in late September 2022. According to three people familiar with the order, Mr Musk told a senior engineer to cut coverage over an area that included parts of Kherson province. At least a hundred terminals went dark. Troops lost contact, drones lost their link, and an attempt to surround a Russian position failed.

Reuters called it the first known case of the owner switching off the network over a battlefield. He had written earlier that the company would never do such a thing.

The decision was made by a private citizen of another country, with no law, parliament or court involved. Any government, hospital or shipping line that depends on the network depends on the same switch.
""", y="September 2022", p="Ukraine", at="Kherson", z=4.2, reg=True, pins=[("Kherson", "Kherson province, Ukraine")], add=["Ukraine"], ex=["r_kherson"], src=KHERSON, pl=["spacex"]),
 ],
 src=[{"t": "BryceTech, Global Orbital Space Launches: 2025 Year in Review", "u": BRYCE},
      {"t": "National Public Radio, SpaceX IPO makes history as largest ever (12 June 2026)", "u": IPONPR},
      {"t": "International Telecommunication Union, Facts and Figures 2025", "u": ITUFF}]))

FLOWS.append(F("mega", 3, "The Race to Fill the Shell",
 "A rule that gives the place to whoever arrives first produces a race to arrive. The race is now measured in tens of thousands of satellites, and the room to avoid a crash is measured in days.",
 """
Put the pieces together. Places in orbit are free. Priority goes to whoever files first. A filing lapses unless satellites are launched within a set number of years. And one company can launch more cheaply than all others combined.

Under those rules the sensible thing for every operator to do is to claim more than it needs and launch as fast as it can. Each is acting reasonably. The sum of their actions is a low orbit filling faster than anyone can study what that does.
""",
 "The first slide counts the fleets being built and the sizes they are licensed for. The second is the largest request ever made. The third shows what the crowding already costs in near misses, and how little time there would be if the dodging stopped.",
 "One company launches 85 per cent of the world's satellites, owns 63 per cent of them and answers to one person.",
 [
  S("Five Fleets, Tens of Thousands of Places", """
Five megaconstellations are being built at once, and each is licensed for far more satellites than it has.

<b>Starlink</b>, United States: 11,167 working. Licensed for 15,000 of its second generation, with nearly 15,000 more requested.

<b>Amazon Leo</b>, United States: 451 working. Licensed for 3,236, with 4,500 more since approved.

<b>Guowang</b>, China: 288 working. Filed for 12,992.

<b>Qianfan</b>, China: 275 working. Plans more than 15,000.

<b>OneWeb</b>, based in Britain: 683 working.

A licence comes with a deadline. Amazon's required half its fleet in orbit by July 2026, and it had to ask for more time. A deadline of that kind pushes every operator to launch as soon as the factory allows, whether or not the customers exist yet. Leaving a place empty means losing it.
""", y="2026", p="United States, China and Britain", at=(20, 40), z=1.5, cam=(10, 66), pins=[("Starbase", "Starlink: 11,167"), ("Redmond", "Amazon Leo: 451"), ("Beijing", "Guowang: 288"), ("Shanghai", "Qianfan: 275")], add=["United States", "China", "United Kingdom"], src=CONST, pl=["spacex", "amazon", "satnet", "spacesail", "eutelsat", "fcc"]),
  S("A Million More", """
On 30 January 2026 SpaceX filed its largest request. It asked the American regulator for permission to launch up to one million satellites to act as data centres in orbit, running artificial intelligence on solar power. They would fly between 500 and 2,000 kilometres up.

The company's filing called the plan a "first step towards becoming a Kardashev II-level civilization", a term coined by a Soviet astronomer for a society that uses all the energy of its star. Five days later the regulator accepted the application for consideration.

One million is about 56 times the number of working satellites in the sky today.

The regulator will probably approve fewer, as it has before. That does not change the effect of the filing. It stakes a claim on the remaining room in low orbit, it arrived four months before the company sold its shares, and the only body that will rule on it is the American telephone regulator, which does not study environmental effects.
""", y="30 January 2026", p="United States", at="Washington", z=3.4, pins=[("Washington", "Federal Communications Commission"), ("Starbase", "SpaceX")], add=["United States"], ex=["r_million"], src=FCCODC, pl=["spacex", "fcc"]),
  S("355,000 Dodges a Year, and Four Days of Margin", """
Satellites in the same shell cross each other's paths. When two are predicted to pass too close, one fires a thruster to move aside.

SpaceX must report its dodges to the regulator twice a year. From December 2025 to May 2026 its satellites made 207,152 of them, up from 148,696 in the six months before. That is more than 355,000 in a year, or about one every 90 seconds.

In December 2025 four astronomers in Canada and the United States asked a simple question: if every satellite suddenly lost the ability to steer, as could happen in a severe solar storm, how long until a serious collision? In 2018 the answer was 164 days. By June 2025 it was 5.5 days. By late January 2026 it was 3.8 days.

The sky still works because thousands of machines are steering around each other without pause. The margin for anything going wrong has shrunk from months to days in eight years, and no authority set that margin.
""", y="2018 to 2026", p="The whole world", ex=["r_maneuv", "r_crash"], src=MANEUV, pl=["spacex", "osi", "fcc"]),
 ],
 src=[{"t": "Federal Communications Commission, Public Notice DA 26-113: SpaceX application for orbital data centers (4 February 2026)", "u": FCCODC},
      {"t": "Thiele, Heiland, Boley and Lawler, An Orbital House of Cards: Frequent Megaconstellation Close Conjunctions (2025)", "u": CRASH}]))

# =====================================================================================  PART 5
FLOWS.append(F("ground", 4, "Whose Land the Rockets Leave From",
 "A launch site needs empty land or sea beneath the rocket's path. Around the world, the land was made empty by moving the people who lived on it.",
 """
Everything in orbit left from somewhere. This part comes down to the ground, to the 38 places rockets have been launched from and the people who live beside them.

Launch sites are built in remote places for safety. Remote places are rarely empty. They tend to be the home of people with little power to refuse: Indigenous communities, descendants of enslaved people, villagers in the interior of a one-party state, residents of a colony.

The pattern on the ground matches the pattern in the sky. Those who decide gain from the site, and the people living beside it bear the cost.
""",
 "The first slide shows the sites that have reached orbit. The second shows every other spaceport in the world, open, closed or planned. The third lists the communities moved to make room for four of them. The fourth is a court ruling on one. The fifth is a town founded by a rocket company on a public beach. The sixth is what the public paid for spaceports that rockets do not use. The seventh is what falls on villages downrange. The eighth is what happens to the people who build the rockets.",
 "The race to claim places has shrunk the margin for error in low orbit from months to days.",
 [
  S("Thirty-Eight Places", """
The rings mark every site from which a satellite has reached orbit. Their size shows the number of launches since 1957.

The two largest, Plesetsk in northern Russia and Baikonur in Kazakhstan, were Soviet missile bases. Cape Canaveral and Vandenberg in the United States are military bases to this day, and private companies launch from them as tenants. Europe launches from Kourou in French Guiana, a territory in South America that France has held since the seventeenth century.

A site near the equator gives a rocket a free push from the Earth's spin, and a site on an east coast lets debris fall in the sea. That is why rich countries in the north have so often built on land in the south or on islands.

Each site closes sea, air and often land around it on launch days. As launches go from a few a year to one a day, the closures stop being occasional.
""", y="1957 to 2026", rings=1, src=CELES, pl=["ussf", "cnes", "roscosmos", "casc", "isro"]),
  S("Every Spaceport in the World", """
The map now shows every launch site on the public record, open, closed or planned. Five public lists were merged to make it. They come to 229 sites in 58 countries and territories.

<b>Working.</b> Only 31 of them have been used to reach orbit since 2020.

<b>Open.</b> Another 45 are open and have sent nothing to orbit in that time. They are missile ranges, stations that fire small science rockets, and runways with a spaceport licence.

<b>Waiting.</b> 23 are planned, or built and not yet used.

<b>Closed.</b> The other 130 are closed, or have no launch on record today. Many were on other people's land. France launched from the Algerian desert, Italy from a platform off Kenya, a German company from Zaire and then Libya, and the United States from the Pacific atolls where it tested nuclear bombs.

The traffic is narrower than the map. Since 2020, 1,499 launches have reached orbit, and 1,058 of them left from five places: Cape Canaveral, Vandenberg, Jiuquan, Xichang and Taiyuan. That is 71 per cent, from two countries.
""", y="1914 to 2026", ports=1, cam=(75, 32), src=SITESWP, pl=["ussf", "casc", "cnes", "faa"]),
  S("Cleared for the Launch Pad", """
Four sites on four continents were founded the same way.

<b>Woomera, Australia, 1947.</b> Britain and Australia set up a rocket range across the desert lands of Aboriginal peoples, who contested it at the time.

<b>Kourou, French Guiana, from 1964.</b> France took about 700 square kilometres for its space centre. More than 600 people, Creole and Indigenous, lost their land.

<b>Sriharikota, India, around 1970.</b> The Yanadi people who lived on the island were moved off for the national launch site. A second site now being built in Tamil Nadu is displacing villages again.

<b>Alcântara, Brazil, 1980s.</b> The air force moved 312 families from 32 communities founded by people who had escaped slavery.

In each case the state said the land was needed for a national project in the interest of all. In none of them did the people on the land have a right to say no.
""", y="1947 to today", p="Australia, French Guiana, India and Brazil", at=(40, 0), z=1.3, cam=(20, -20), pins=[("Woomera", "Woomera, 1947"), ("Kourou", "Kourou, 1964: more than 600 people"), ("Sriharikota", "Sriharikota, about 1970"), ("Alcantara", "Alcântara, 1980s: 312 families")],
    add=["Australia", "France", "India", "Brazil"], src=DISPLACE, pl=["cnes", "isro", "aeb"]),
  S("Regional Example: Alcântara Goes to Court", """
Regional Example: Brazil. The communities around Alcântara are called quilombos. They were founded from the eighteenth century by people who escaped or outlived slavery, and about 3,300 families in more than 170 villages live there by small farming and fishing.

When the air force built its launch centre in the 1980s it moved 312 families inland to planned settlements, away from the sea they fished. For forty years the state then refused to give the remaining communities legal title to their land, while planning to expand the base and rent it to foreign launch companies.

The communities took the case to the Inter-American Court of Human Rights. In a judgment made public on 13 March 2025, the court found that Brazil had violated their rights to property, to be consulted and to move freely, and it barred expansion of the base.

It is one of the few times a court anywhere has ruled for the people beside a launch pad. It took four decades.
""", y="1980s to 2025", p="Alcântara, Brazil", at="Alcantara", z=4.4, reg=True, pins=[("Alcantara", "Alcântara launch centre, Maranhão")], add=["Brazil"], arcs=[("Alcantara", "San Jose")], ex=["r_alcantara"], src=ALCAN, pl=["aeb", "iacourt"]),
  S("Regional Example: A Company Town on a Public Beach", """
Regional Example: the United States. SpaceX builds and launches its largest rocket at Boca Chica on the coast of Texas, beside a public beach and a wildlife refuge. The Carrizo/Comecrudo people hold the area sacred.

In May 2025 the people living around the site voted to make it a city, called Starbase. Most of the voters were company employees. That same month the federal regulator raised the number of launches allowed there each year from 5 to 25.

Texas law says its beaches belong to the public. The company's licence already let the beach and its only road be closed for up to 500 hours a year. In June 2025 the state legislature gave the new city the power to order those closures on weekdays, taking it from the elected county government, which had opposed the change.

A company founded a town, staffed its government and gained the power to shut a public beach for its own operations. Each step was lawful.
""", y="2025", p="Boca Chica, Texas", at="Starbase", z=4.6, reg=True, pins=[("Starbase", "Starbase and Boca Chica Beach, Texas")], add=["United States"], ex=["r_starbase"], src=STARBASE, pl=["spacex", "faa"]),
  S("Regional Example: Spaceports Without Rockets", """
Regional Example: the United States. The aviation regulator's list of American spaceports has 18 names on it. Seven of them have sent something to orbit. Another seven are airports: Huntsville, Midland, Houston, Titusville, Jacksonville, Burns Flat in Oklahoma, and Watkins outside Denver. The launch records used for this map show no flight to space from any of the seven.

New Mexico built its spaceport in the desert with about 220 million dollars of public money. Its main tenant, the space tourism company Virgin Galactic, stopped flying there in 2024 to build a new craft. It then used a clause in its agreement to cut what it pays the state agency by 1.66 million dollars a year.

Camden County in Georgia has about 55,000 people. It spent some 12 million dollars trying to open a spaceport, and won a federal licence in 2021. In March 2022 about seven in ten voters rejected it. The county went to court to have the vote thrown out, and lost at the state's highest court in February 2023. Nothing was built.

The licence covers whether a launch would be safe. Whether any rocket company has agreed to use the site is not part of the test.
""", y="2006 to 2026", p="United States", at=(-93, 33), z=3.4, cam=(-93, 34), camz=3.05, reg=True, pins=[("Upham", "Spaceport America: about 220 million dollars"), ("Camden County", "Camden County: 12 million dollars, nothing built"), "Huntsville", "Midland", "Houston", "Titusville", "Jacksonville", "Burns Flat", "Watkins"], add=["United States"], ex=["r_camden"], src=FAASPT, pl=["faa"]),
  S("Regional Example: Boosters Over Villages", """
Regional Example: China. Three of China's four main launch sites are far inland, placed there in the 1960s and 1970s to be out of reach of attack. A rocket leaving them drops its used first stage on Chinese territory.

On 22 June 2024 a rocket left Xichang carrying a French-Chinese science satellite. Minutes later, residents of a village in Guizhou province, about 600 kilometres away, filmed its first stage tumbling out of the sky and trailing orange smoke. They ran. The smoke was rocket propellant of a type that burns the lungs and causes cancer.

The launch was announced as a complete success. A similar fall had been filmed that January.

Villagers under the flight paths are often told to leave their homes before a launch. That has been the arrangement for decades, and the number of launches from the three inland sites has more than tripled since 2015.
""", y="22 June 2024", p="Sichuan and Guizhou, China", at=(104.5, 27.5), z=4.0, reg=True, pins=[("Xichang", "Xichang launch site"), ("Xianqiao", "Booster fell near a village, Guizhou")], arcs=[("Xichang", "Xianqiao")], add=["China"], ex=["r_guizhou"], src=CHINABOOST, pl=["casc"]),
  S("The People Who Build the Rockets", """
The speed that gives one company its lead is paid for partly by its workers.

In November 2023 Reuters published the result of an investigation into SpaceX. From court files, medical records and emergency calls it documented at least 600 injuries to workers since 2014 that had not been made public: crushed limbs, amputations, electric shocks, head and eye wounds, and one death.

At the company's Texas launch site the injury rate in 2022 was 4.8 for every 100 workers. The average for the space industry was 0.8. The next year the site's rate rose to 5.9. After the death, the safety regulator settled with the company for a fine of 7,000 dollars.

For most of those years the company had not filed the yearly injury reports the regulator requires, and was not penalised for that.

The pattern from the earlier chapters holds inside the factory. The rules exist, and the body that should enforce them does not.
""", y="2014 to 2024", p="United States", at="Starbase", z=3.6, pins=[("Starbase", "SpaceX launch site, Texas")], add=["United States"], ex=["r_injury"], src=INJURY, pl=["spacex"]),
 ],
 src=[{"t": "Room: The Space Journal, Space architecture on Earth", "u": DISPLACE},
      {"t": "Inter-American Court of Human Rights, press release on Quilombola Communities of Alcântara v. Brazil (13 March 2025)", "u": ALCANCT},
      {"t": "Texas Tribune, Texas gives Starbase authority over beach closures (June 2025)", "u": STARBEACH},
      {"t": "Albuquerque Journal, Spaceport America says Virgin Galactic has slashed payments for services (2026)", "u": SPAMER},
      {"t": "Georgia Public Broadcasting, 5 things in Spaceport Camden spending (August 2023)", "u": CAMDENCOST}]))

# =====================================================================================  PART 6
FLOWS.append(F("junk", 5, "The Junk",
 "Three countries left nearly all the wreckage in orbit. No rule makes anyone remove it, and it is now multiplying by itself.",
 """
The last part of the chain is what the industry leaves behind. This part follows the waste: what stays in orbit, what falls back, what it does to the air and what it does to the night sky.

In every case the benefit goes to the owner of the satellite and the cost is spread over everyone else, including people in countries that own nothing in orbit. Economists call that kind of cost an externality. The treaties have no mechanism to charge for it.
""",
 "The first slide counts the junk and names its owners. The second explains why small pieces matter and why the amount can grow with no new launches. The third shows that nobody is obliged to clean up, and the one time a country was made to pay.",
 "On the ground, the people beside the launch pad and inside the factory bear the costs.",
 [
  S("14,838 Large Pieces, and Three Owners", """
Radar on the ground can follow objects in low orbit larger than about ten centimetres. The public catalogue lists 12,524 pieces of wreckage and 2,314 dead rocket stages, 14,838 in all. Another 2,961 satellites are in orbit and no longer working.

The map shades each country by the wreckage and rocket stages registered to it. Russia, as heir to the Soviet Union, has 4,926. The United States has 4,593. China has 4,506. Together the three own 95 per cent.

That is only what can be tracked. The European Space Agency estimates 1.2 million pieces between one and ten centimetres across, and 140 million smaller than that. Its total for everything in orbit is more than 14,000 tonnes.

Almost every country that depends on satellites had no part in making this. Their satellites have to fly through it all the same.
""", y="28 December 2026", data="junk", cam=(10, 55), ex=["r_junk"], src=ESASTAT, pl=["esasdo", "ussf", "cfa"]),
  S("Why a Fleck Matters, and Why It Multiplies", """
In low orbit everything moves at about 27,000 kilometres an hour. Two objects crossing paths can meet at more than ten times the speed of a rifle bullet. At that speed a piece the size of a marble hits with the force of a hand grenade and can end a satellite.

When a satellite is hit it does not stop. It breaks into hundreds or thousands of pieces, each on its own path at the same speed. Each piece can hit something else.

In 1978 a NASA scientist, Donald Kessler, showed where this leads. Past a certain density, collisions create wreckage faster than the thin air can drag it down, and the amount grows by itself even if nothing more is launched.

The European Space Agency's 2025 report says the scientific consensus is that this point has been passed: with no further launches at all, the debris would keep increasing. It has counted more than 650 break-ups, explosions and collisions so far.
""", w=1, src=ESA25, pl=["esasdo"]),
  S("Nobody Has to Clean Up", """
No treaty requires anyone to remove a dead satellite or a spent rocket. The international guideline suggests getting them out of low orbit within 25 years. It is voluntary.

In 2022 the American regulator set a five-year limit for the satellites it licenses. That binds its own licence-holders and nobody else, and it says nothing about the thousands of older objects.

There is a treaty on damage, the Liability Convention of 1972. A claim under it has been made once. In January 1978 a Soviet spy satellite with a nuclear reactor on board fell across northern Canada and scattered radioactive wreckage over the tundra. Canada asked for 6 million Canadian dollars for the clean-up. In 1981 the Soviet Union paid 3 million.

That is the whole record of anyone paying under space law in nearly sixty years: half the bill, once. A company weighing whether to spend money on removing its dead satellites knows that record.
""", y="1972 to 2026", p="Northern Canada", at="Great Slave Lake", z=2.8, pins=[("Great Slave Lake", "Canada: 6 million dollars claimed, 3 million paid")], add=["Canada", "Russia"], ex=["r_k954"], src=K954, pl=["unoosa", "fcc"]),
 ],
 src=[{"t": "European Space Agency, Space Environment Statistics", "u": ESASTAT},
      {"t": "European Space Agency, Space Environment Report 2026", "u": ESA26},
      {"t": "Federal Communications Commission, five-year rule for deorbiting satellites (2022)", "u": FCC5}]))

FLOWS.append(F("fall", 5, "What Comes Down",
 "What goes up falls on farms and houses, closes the sky to airliners, and leaves metal in the air that shields the Earth from the sun.",
 """
A satellite in low orbit is built to last about five years. Then it is steered down to burn up, or left to fall. With tens of thousands in orbit, that means several coming down every day.

The industry's word for this is disposal. The upper air and the ground beneath it are being used as the dump.
""",
 "The first slide lists where pieces have landed in two years. The second is what a failed launch did to air traffic. The third is what burning satellites leave in the upper air. The fourth is what the launches themselves do to the ozone layer.",
 "Three countries own 95 per cent of the tracked junk, and space law has made someone pay for damage once.",
 [
  S("It Lands on Farms and Houses", """
Operators say their hardware burns up completely. Here is what reached the ground in twelve months.

<b>26 February 2024, Canada.</b> Charred panels from a SpaceX capsule, the largest about two metres across, fell on farmland in Saskatchewan.

<b>8 March 2024, United States.</b> A metal cylinder thrown out from the space station went through the roof and two floors of a house in Naples, Florida. A child was at home.

<b>May 2024, United States.</b> Capsule fragments were found on a mountain trail in North Carolina.

<b>30 December 2024, Kenya.</b> A metal ring weighing about half a tonne, part of a rocket, landed in Mukuku village.

<b>19 February 2025, Poland.</b> A SpaceX rocket stage that failed to steer itself down broke up over Europe, and a fuel tank landed behind a warehouse near Poznań.

Nobody was killed. With re-entries rising every year, that is luck. No public register of falls exists, and people who find debris have to work out for themselves whom to call.
""", y="February 2024 to February 2025", p="Canada, United States, Kenya and Poland", at=(-30, 30), z=1.5, cam=(-30, 40), pins=[("Ituna", "Saskatchewan, February 2024"), ("Naples", "Florida, March 2024"), ("Haywood County", "North Carolina, May 2024"), ("Mukuku", "Kenya, December 2024"), ("Komorniki", "Poland, February 2025")],
    add=["Canada", "United States", "Kenya", "Poland"], ex=["r_fall"], src=FALLPL, pl=["spacex", "nasa", "esasdo"]),
  S("It Closes the Sky to Aircraft", """
On 16 January 2025 the upper part of SpaceX's largest rocket broke apart minutes after leaving Texas. Burning pieces fell across the Turks and Caicos Islands. Airliners over the Caribbean were told to hold or turn back, some of them low on fuel.

On 6 March 2025 the next test flight ended the same way. The American aviation regulator said that explosion disrupted about 240 flights. It delayed 171 departures, diverted 28 aircraft and held 40 more in the air.

The islands are a British territory. Their government had no part in licensing the rocket that flew over them and was left to check its beaches for wreckage.

The regulator ordered the company to investigate itself. Two months later it raised the company's limit from 5 launches a year to 25.
""", y="January and March 2025", p="Texas and the Caribbean", at=(-82, 24), z=3.4, pins=[("Starbase", "Launch site, Texas"), ("Turks and Caicos", "Debris fell, Turks and Caicos Islands"), ("Miami", "Flights held and diverted")], arcs=[("Starbase", "Turks and Caicos")],
    add=["United States", "Turks and Caicos Islands"], ex=["r_starship240"], src=STARSHIP, pl=["spacex", "faa"]),
  S("It Stays in the Air", """
When a satellite burns up, its metal does not vanish. It becomes a fine dust that stays for years in the stratosphere, the layer of air between about 10 and 50 kilometres up that holds the ozone shield.

In 2023 American government scientists flew a research aircraft through that layer and sampled it. About one particle in ten of the kind they tested contained aluminium and other metals in the mix used to build spacecraft. More than 20 such elements turned up.

A second study found that aluminium oxide dust from burning satellites had risen eightfold between 2016 and 2022. A third, in 2025, calculated that within 15 years the amount could be enough to change winds and temperatures in the stratosphere.

SpaceX brought down 260 of its satellites in six months. Nobody studied in advance what this would do to the air. The measurements began after the fleets were in orbit.
""", y="2023 to 2026", p="Boulder and the whole world", at="Boulder", z=3.0, pins=[("Boulder", "Government atmospheric laboratory, Boulder, Colorado")], ex=["r_noaa"], src=NOAA23, pl=["noaacsl", "spacex"]),
  S("The Launch Itself", """
A rocket is the only machine that puts its exhaust directly into the ozone layer on the way through. Kerosene-burning rockets leave soot there, and rockets with solid fuel leave chlorine. Both destroy ozone.

In June 2025 scientists in New Zealand and Switzerland published a study of what happens as launches multiply. There were 102 launches in 2019 and 258 in 2024. At 2,040 launches a year, a level the industry talks of reaching, their model showed the ozone layer thinning by 0.29 per cent worldwide and by 3.9 per cent over Antarctica in spring.

The ozone layer is recovering from the damage done by spray-can and refrigerator chemicals, thanks to a treaty that banned them. It is the one clear success of world environmental law. The study found that launches at that rate would slow the recovery.

Rocket exhaust is not covered by that treaty or by any other.
""", y="2019 to 2030", src=OZONE, ex=["r_ozone"], pl=["noaacsl"]),
 ],
 src=[{"t": "National Oceanic and Atmospheric Administration, scientists link exotic metal particles in the upper atmosphere to rockets and satellites (October 2023)", "u": NOAA23},
      {"t": "Revell and others, Near-future rocket launches could slow ozone recovery, npj Climate and Atmospheric Science (June 2025)", "u": OZONE},
      {"t": "Wikipedia, List of space debris fall incidents", "u": FALLWIKI}]))

FLOWS.append(F("night", 5, "The Night Sky",
 "The view of the stars is the oldest thing people everywhere have in common. It is being altered by decisions on which almost none of them were consulted.",
 """
Every culture has looked at the same sky. It has been a calendar, a map, a set of stories and the raw material of science. Nobody owns it and until 2019 nobody could change it.

Satellites in low orbit catch sunlight after dusk and before dawn, and move across the stars as points and streaks. A few hundred made little difference. Tens of thousands do.
""",
 "The first slide is what the streaks are doing to astronomy. The second is the question of who agreed to it.",
 "Falling hardware lands on houses, closes airspace and leaves metal in the ozone layer.",
 [
  S("A Third of Hubble's Pictures", """
Astronomers on the ground saw the problem first, as bright lines across long-exposure pictures. The largest new survey telescope, in Chile, expects streaks in 30 to 80 per cent of the images it takes around dusk and dawn.

The usual answer was to put telescopes in space. In December 2025 a study led from NASA, published in the journal Nature, tested that. Telescopes in low orbit share it with the satellites. If the fleets now proposed are built, about a third of the Hubble Space Telescope's pictures will have at least one streak, and for three newer wide-view space telescopes the figure is about 96 per cent.

A streak can hide the faint object being studied, or a distant asteroid on its way toward Earth.

The telescopes were paid for by the public. The companies whose satellites spoil their pictures owe nothing for it.
""", y="December 2025", p="The whole world", ex=["r_hubble"], src=HUBBLE, pl=["nasa", "iaucps", "spacex"]),
  S("Nobody Was Asked", """
Go back to how a fleet is approved. A company applies to its own government. In the largest case that is the American telephone regulator, which exempted itself in 1986 from studying environmental effects and which the auditors of Congress told in 2022 to think again.

The people affected are everyone who can see the sky, which is everyone. A herder in Mongolia, a navigator in the Pacific and an observatory in Chile had no notice, no hearing and no vote.

Astronomers have set up an office to ask operators to darken their satellites, and some operators have tried. It works by request. A company may decline, and the brightest new satellites are larger than the old ones.

The treaty's promise was that space would be used for the benefit of all countries. In practice one country's agency grants the licence, one company gains from it, and the change is made to everyone's sky.
""", y="1986 to 2026", p="Washington and the whole world", at="Washington", z=2.4, pins=[("Washington", "Where the licences are granted"), ("Tucson", "Astronomers' office for dark and quiet skies")], ex=["r_gao"], src=GAOFCC, pl=["fcc", "gao", "iaucps"]),
 ],
 src=[{"t": "Borlaff, Marcum and Howell, Satellite megaconstellations will threaten space-based astronomy, Nature (3 December 2025)", "u": HUBBLE}]))

# =====================================================================================  PART 7
FLOWS.append(F("moon", 6, "The Next Claim: The Moon",
 "What happened in orbit is being repeated on the Moon: a few valuable places, a rule of first arrival, and sales agreed before anyone else has a say.",
 """
Low orbit filled in about seven years. The same parties are now moving outward with the same rules.

The Moon is far larger than any orbit, but the places that matter are few. Near its south pole a handful of crater rims get almost constant sunlight, and beside them are craters that never see the sun and hold ice. Ice means water, air and rocket fuel. Whoever sets up at those spots first will be hard to move.
""",
 "The first slide shows the two blocs heading for the same craters. The second shows how a claim is being built without calling it one. The third asks whose Moon it is.",
 "Everyone's night sky is being changed on the say of one country's regulator.",
 [
  S("The Same Few Craters", """
In April 2026 four astronauts flew around the Moon and back on the American Artemis II mission, the first people to go that far since 1972. The United States plans to land a crew near the south pole in 2028. China plans to land its own crew by 2030 and to build a base there with Russia.

In 2022 NASA published 13 candidate landing regions. Chinese mission planners had published their own list of 10. Several are the same places, near the craters Shackleton, Haworth and Nobile.

There are few alternatives. The sunlit ridges beside the dark, icy craters add up to a small area.

The 1967 treaty says neither country may claim the ground. It does not say what happens when both want to park on it. A professor of space law told the reporter who first noticed the overlap that a lot would depend on who got there first.
""", y="2022 to 2030", p="United States and China", at=(20, 45), z=1.6, cam=(10, 55), pins=[("Washington", "United States: crewed landing planned for 2028"), ("Beijing", "China: crewed landing planned by 2030")], add=["United States", "China", "Russia"], ex=["r_southpole"], src=SOUTHPOLE, pl=["nasa", "cnsa", "roscosmos"]),
  S("A Claim That Is Not Called One", """
Three tools from earlier chapters come together on the Moon.

<b>The national laws</b> of four countries say a company owns whatever it extracts.

<b>The Artemis Accords</b> let a signatory declare a safety zone around its equipment and ask others to stay out. The text says a zone is temporary and is not a claim. A base that stays for decades has a zone that stays for decades.

<b>The contract.</b> In 2025 an American company, Interlune, agreed to sell a Finnish firm up to 10,000 litres of helium-3 from the Moon, for delivery between 2028 and 2037. Helium-3 is a rare gas used in very cold refrigeration and wanted for future reactors. It was described as the first commercial contract for a resource from beyond the Earth.

So a substance on the Moon has been sold before any world rule exists on who may take it. When the rule is finally discussed, the firms already operating will be in the room as established interests.
""", y="2015 to 2037", p="United States", at="Seattle", z=3.0, pins=[("Seattle", "Interlune, Seattle"), ("Washington", "NASA and the Artemis Accords")], add=["United States", "Finland"], ex=["r_he3"], src=HE3, pl=["interlune", "nasa"]),
  S("Whose Moon", """
In January 2024 an American company launched a lander toward the Moon under a NASA programme that pays private firms to deliver cargo. Among its paying cargo were capsules from two firms that sell memorial flights, holding the ashes and DNA of about 70 people.

The president of the Navajo Nation, the largest Indigenous nation in the United States, wrote to NASA asking for a delay. The Moon is sacred in Navajo belief, he said, and leaving human remains on it would be a desecration. NASA had promised to consult the Navajo after a similar flight in 1998.

NASA replied that it did not control what a private company carried. The lander failed on the way and burned up over the Pacific, and the memorial firm said it would try again.

The exchange shows how the decision is made. A company sells space on a lander, a regulator approves the launch, and nobody is required to ask anyone else. The Moon is the one object every person on Earth can see.
""", y="January 2024", p="United States", at="Window Rock", z=3.4, pins=[("Window Rock", "Navajo Nation, Window Rock, Arizona"), ("Cape Canaveral", "Launch, Florida")], add=["United States"], ex=["r_navajo"], src=NAVAJO, pl=["navajo", "nasa", "astrobotic", "celestis"]),
 ],
 src=[{"t": "SpaceNews, NASA and China are eyeing the same landing sites near the lunar south pole (2022)", "u": SOUTHPOLE},
      {"t": "NASA, Artemis II crew returns to Earth (10 April 2026)", "u": ART2}]))

FLOWS.append(F("whole", 6, "The Whole in One View",
 "Every level of the story on one page, from the treaty at the top to the sky above your house, and the bodies that carry the most weight in it.",
 """
The story began with a promise made in 1967: that space belongs to no one and is to be used for the benefit of all. It ends with 63 per cent of working satellites in the hands of one company, a million more applied for, and the first sale of a piece of the Moon.

Nothing on the way was a secret or, for the most part, against the law. Each level did what the level above allowed. The treaties appointed nobody to share out the places. The registry gave them to whoever filed first. Governments paid for the rockets and licensed their own companies. The companies moved first.

The following slides put the chain in order, look at what is already booked to launch, and then turn the map from the organisations used as examples to the bodies with the most weight in the system.
""",
 "",
 "On the Moon, two blocs are heading for the same few craters, and a resource has been sold before any rule exists.",
 [
  S("From the Treaty to Your Sky", """
<b>At the top,</b> five treaties say nobody may own space and all must benefit. They create no body to share out places, and the committee that could write new rules needs all 110 members to agree.

<b>Below them,</b> a registry in Geneva gives each place, free, to whoever files first. Filings now stand at more than forty times the satellites that exist.

<b>Below that,</b> national regulators grant the licences. Three satellites in four are licensed by one country, by an agency that does not study environmental effects.

<b>Governments</b> supply 137 billion dollars a year, more than half of it military, and insure the launches.

<b>Companies</b> hold the result. One of them launches 85 per cent of what goes up, owns 63 per cent of what works and answers to one shareholder.

<b>On the ground,</b> communities beside launch sites were moved, and at the largest company's launch site workers are injured at six times the industry rate.

<b>Left behind</b> are 14,838 large pieces of junk, metal in the ozone layer and streaks across the stars. Almost nobody on Earth was asked about any of it.
""", w=1),
  S("495 Launches on the Calendar", """
The public launch calendar is kept by volunteers from what companies and agencies announce. On 30 December 2026 it held 495 launches still to come.

<b>What they carry.</b> One in three puts up communications satellites, 165 in all. Ninety of those are for a single customer, Amazon's network. Another 68, or 14 per cent, are listed as government or top secret.

<b>What the public hears about.</b> Crews, Moon landers, planet missions, telescopes and first flights of large rockets come to 74, or 15 per cent.

<b>Who launches them.</b> Five companies have 72 per cent of the bookings. SpaceX has the most, with 138.

<b>Where from.</b> 293 leave from the United States, or 59 per cent. The labels give the count for the five busiest places.

The calendar is short in two places. China announces most launches a few days ahead, so only 10 from its sites are listed. SpaceX lists its own Starlink flights close to the day, so the largest single stream of launches is mostly missing.

The box headed Upcoming launches lists every one, with the headliners highlighted.
""", y="As listed on 30 December 2026", ports=1, cam=(-75, 12), p="The five busiest places", pins=[("Cape Canaveral", "Cape Canaveral and Kennedy: 211"), ("Kourou", "Kourou: 78"), ("Vandenberg", "Vandenberg: 62"), ("Mahia", "Mahia: 49"), ("Sriharikota", "Sriharikota: 21")], src=LL2, pl=["spacex", "faa", "ussf"]),
  S("The Bodies With the Most Weight", """
The map now shows only the bodies that carry the most weight in the system, whether or not the story used them as examples.

<b>The rule-keepers:</b> the United Nations office in Vienna and the radio registry in Geneva, which hold the treaties and the filings and can enforce neither.

<b>The licensing desks:</b> the American telephone and aviation regulators, and their counterparts in China.

<b>The paymasters:</b> the space agencies and military space forces of the United States, China, Russia, Europe, India and Japan.

<b>The owners:</b> SpaceX above all, then Amazon, the two Chinese state networks, and the old contractors that still build most military satellites.

They sit in a handful of cities in a handful of countries. The sky they are dividing passes over all the rest.
""", top=1, w=0, cam=(10, 55), m="The map shows the bodies in the directory marked as carrying the most weight. No country is shaded. The same selection can be switched on at any time with 'Show only the bodies with the most weight' in the key."),
 ]))
