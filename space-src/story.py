# -*- coding: utf-8 -*-
"""Free for All: the story. Five parts on space exploration beyond Earth orbit: what it is, who writes the rules,
who pays and who owns, the ground it leaves from, and the Moon and Mars. Satellites in Earth orbit are outside its scope."""
from common import *

FLOWS = []

# =====================================================================================  PART 1
FLOWS.append(F("beyond", 0, "Beyond Earth Orbit",
 "Space exploration means leaving Earth orbit for the Moon, the planets and the asteroids. Very few have done it, and public money pays for nearly all of it.",
 """
This map is about space exploration: the business of sending people and machines beyond Earth orbit. Satellites that circle the Earth are left out.

It starts with who has gone and what it costs. Then it works down from the treaties, through the governments that pay and the companies that end up owning the hardware, to the launch pads, and ends on the Moon and Mars.

<b>How to move through the map:</b> press Play the story to begin. The buttons along the bottom pause, go back or forward one slide, and jump between chapters. Any box can be closed with its ×.
""",
 "",
 "",
 [
  S("Twenty-Eight People, Five Countries", """
Twenty-eight people have left Earth orbit. Twenty-four flew to the Moon on the American Apollo missions between 1968 and 1972, and twelve of them walked on it. The other four flew around it on Artemis II in April 2026. Twenty-seven were American and one was Canadian.

Machines have a longer list, though a short one. Five governments have set a craft down gently on the Moon: the Soviet Union and the United States in 1966, China in 2013, India in 2023 and Japan in 2024. Two American companies, both paid by NASA, did it in 2024 and 2025. A Japanese company has tried twice and crashed both times.

The treaties speak of exploration by all countries. The list of governments that have landed on the Moon has five names on it.
""", y="1966 to 2026", p="The five countries that have landed on the Moon", at=(60, 35), z=1.5, cam=(40, 50),
    pins=[("Moscow", "Soviet Union, 1966"), ("Washington", "United States, 1966"), ("Beijing", "China, 2013"), ("New Delhi", "India, 2023"), ("Tokyo", "Japan, 2024")],
    add=["Russia", "United States", "China", "India", "Japan"], ex=["r_artemis2"], src=ART2, pl=["nasa", "roscosmos", "cnsa", "isro", "jaxa", "intuitive", "firefly", "ispace"]),
  S("27 Billion Dollars a Year of Public Money", """
A consulting firm in Paris, Novaspace, counts what governments spend. In 2024 they put 27 billion dollars into exploration, and 12 billion of that went to the Moon.

That is one dollar in five of the 135 billion governments spent on space that year. Defence took 73 billion, or 54 per cent.

The firm expects nearly 330 Moon missions between 2025 and 2034. The two companies that have landed on the Moon so far both did so under NASA contracts.
""", y="2024", p="Paris and the whole world", at="Paris", z=3.0, pins=[("Paris", "Novaspace, Paris")], ex=["r_explore27", "r_def54"], src=NOVAEXP, pl=["novaspace", "nasa", "cnsa", "esa"]),
  S("The Working Parts", """
A mission beyond Earth orbit needs five things.

<b>A heavy rocket.</b> Only a few can throw a spacecraft as far as the Moon.

<b>A spacecraft,</b> and for a landing, a separate lander. Few places build them. A NASA laboratory in California has built most American planetary craft, a design bureau near Moscow the Soviet and Russian ones, and an institute near Tokyo Japan's.

<b>A launch pad</b> with empty sea or land under the rocket's path.

<b>Antennas</b> large enough to hear a faint signal from millions of kilometres away. NASA's network has three sites, in California, Spain and Australia, placed so that one always faces the craft as the Earth turns.

<b>Permission</b> from the government of the country the mission leaves from.

Each part is held by a handful of agencies and companies. The rest of the story is about who they are and what rules they work under.
""", w=1, cam=(-30, 30), pins=[("Goldstone", "Goldstone, California"), ("Madrid", "Near Madrid, Spain"), ("Canberra", "Near Canberra, Australia")], pl=["jpl", "nasa", "lavochkin", "isas"]),
 ],
 src=[{"t": "NASA, Artemis II crew returns to Earth (10 April 2026)", "u": ART2},
      {"t": "Novaspace, Prospects for Space Exploration (April 2025)", "u": NOVAEXP},
      {"t": "Wikipedia, List of missions to the Moon", "u": MOONLIST}]))

# =====================================================================================  PART 2
FLOWS.append(F("treaty", 1, "Treaties Written for Two Governments",
 "The law of space says nobody may own the Moon and everyone must benefit. It has no inspector and no court.",
 """
The only binding world law on space is five United Nations treaties made between 1967 and 1979. They say no country may claim any part of space and that exploration is to benefit all countries.

They do not say who may dig, build or settle, and they set up nobody to decide.
""",
 "The first slide is what the main treaty promises. The second is what it leaves out and why nothing has been added. The third is the one treaty that tried to share the Moon.",
 "Twenty-eight people and five countries have gone beyond Earth orbit, on public money.",
 [
  S("The Promise: It Belongs to No One", """
The Outer Space Treaty took effect in October 1967. The map shades its 118 full parties and the 20 countries that signed and never ratified.

Its first article calls the exploration and use of space "the province of all mankind". Its second says the Moon and other bodies cannot be taken by any country, by a claim, by use or by occupation.

Its sixth article reaches companies. A country must authorise and keep supervising what its private firms do in space, and it answers for them.
""", y="1967 to 2026", data="ost", ex=["r_ost"], src=OSTTEXT, pl=["unoosa"]),
  S("What the Treaty Left Out", """
The treaty does not say whether a company may mine the Moon and keep what it digs. It does not say what happens when two countries want the same landing site. It creates no inspector, no licensing body and no court.

In 1967 nearly every launch was American or Soviet, and no company owned a rocket. The treaty was a truce between two governments.

New rules would have to come from a United Nations committee in Vienna. It has 110 member countries and decides by consensus, so any one of them can block. It wrote five treaties in its first twenty years and none in the forty-seven years since.
""", y="1967 to 2026", p="Vienna", at="Vienna", z=3.6, pins=[("Vienna", "United Nations Office for Outer Space Affairs, Vienna")], ex=["r_copuos"], src=SWF, pl=["unoosa", "swf"]),
  S("The Treaty That Said Share It", """
In 1979 the United Nations adopted the Moon Agreement. It called the Moon and its resources "the common heritage of mankind". Once mining became possible, countries were to set up an international system to manage it and share the benefits.

Seventeen countries are parties. Four more signed and stopped. None of the seventeen has sent a person to space on its own rocket. The United States, Russia and China never signed, and Saudi Arabia joined in 2012 and then withdrew.

The one treaty that treated the Moon's resources as shared property was refused by every country able to reach them.
""", y="1979 to 2026", data="moon", ex=["r_moon"], src=MOONTEXT, pl=["unoosa"]),
 ],
 src=[{"t": "United Nations Office for Outer Space Affairs, Outer Space Treaty (text)", "u": OSTTEXT},
      {"t": "United Nations Office for Outer Space Affairs, Status of International Agreements relating to Activities in Outer Space as at 1 January 2026", "u": UNSTATUS},
      {"t": "Secure World Foundation, COPUOS at a turning point (16 July 2026)", "u": SWF}]))

FLOWS.append(F("accords", 1, "Rules Written by Those Already There",
 "With no new treaty possible, the countries that can reach the Moon wrote the next rules themselves.",
 """
The open question is whether a company may dig something out of the Moon or an asteroid and own it. Four countries answered with their own laws. The largest then turned its answer into a document and collected signatures, and its rivals formed a camp of their own.
""",
 "The first slide is the four national laws. The second is the two camps.",
 "The treaties say nobody may own the Moon, and appoint nobody to share it out.",
 [
  S("Four Countries Write Ownership Into Law", """
On 25 November 2015 the United States passed a law saying an American citizen or company that recovers a resource from an asteroid or from space may own it, use it and sell it.

Luxembourg passed a similar law in 2017, the United Arab Emirates in 2019 and Japan in 2021.

In April 2020 an order by the American president said the United States does not view space as a "global commons".

The four laws say they respect the ban on claiming territory. Their argument is that owning the ore is different from owning the ground. Other countries have told the Vienna committee the laws break the treaty. There is no court to take the dispute to, so the laws stand.
""", y="2015 to 2021", p="United States, Luxembourg, United Arab Emirates and Japan", at=(40, 35), z=1.5, cam=(30, 60), pins=[("Washington", "United States, 2015"), ("Luxembourg", "Luxembourg, 2017"), ("Abu Dhabi", "United Arab Emirates, 2019"), ("Tokyo", "Japan, 2021")],
    add=["United States", "Luxembourg", "United Arab Emirates", "Japan"], ex=["r_reslaw"], src=RESLAW, pl=["nasa", "lsa", "uaesa", "jaxa"]),
  S("Two Camps: 79 Signatures and 13 Members", """
In October 2020 NASA and the American State Department published the Artemis Accords. They were drafted in Washington and are signed one country at a time. The United Nations had no part. By December 2026 there were 79 signatures.

Two parts of the text are new. One says taking resources from the Moon is not a claim to territory. The other lets a signatory declare a "safety zone" around its equipment and ask others to keep clear.

China and Russia announced their own project in 2021, the International Lunar Research Station. It has 13 members and is built the same way: a power with rockets signs up partners one at a time.

A country with no rocket can choose which camp to stand behind. Sharing the Moon among all countries, as the 1979 treaty proposed, is on offer in neither. Hover over a country to see which it joined; four joined both.
""", y="2020 to 2026", data="bloc", cam=(40, 45), ex=["r_artemis79"], src=ARTEMIS, pl=["nasa", "cnsa", "roscosmos"]),
 ],
 src=[{"t": "NASA, The Artemis Accords", "u": ACCTEXT},
      {"t": "Chicago Journal of International Law, Who Dares, Wins: How Property Rights in Space Could Be Dictated by the Countries Willing to Make the First Move", "u": RESLAW},
      {"t": "Wikipedia, International Lunar Research Station", "u": ILRSWIKI}]))

# =====================================================================================  PART 3
FLOWS.append(F("public", 2, "The Public Pays, the Companies Own",
 "The return to the Moon is paid for by taxpayers. The rocket was bought at any price, the landers belong to two companies, and the science budget covered the difference.",
 """
No company goes to the Moon on its own money. NASA pays, in two ways. The older contractors were paid whatever the job cost, plus a fee. The newer ones are paid a fixed price and keep the vehicle.
""",
 "The first slide is the Moon rocket and its price. The second is the landers and who owns them. The third is the man now running the agency. The fourth is the mission that was cancelled.",
 "The countries able to reach the Moon wrote the rules on owning it, in two rival camps.",
 [
  S("The Moon Rocket: Whatever It Costs, Plus a Fee", """
Suppose a builder agrees to put up a house on these terms: whatever it costs, the owner pays, plus a fee. If the job runs late, the builder is paid more. That is a cost-plus contract.

It is how the United States bought its Moon rocket. NASA's inspector reported in November 2021 that the Artemis programme would cost 93 billion dollars from 2012 to 2025, and that each launch of the rocket and its capsule cost 4.1 billion.

A later audit found the rocket 6 billion dollars over its plan and six years late. The contractors were Boeing, Northrop Grumman, Lockheed Martin and Aerojet Rocketdyne. Congress, whose members have the factories in their districts, required that kind of contract.
""", y="2012 to 2025", p="United States", at="Huntsville", z=3.2, pins=[("Huntsville", "Moon rocket programme, Huntsville, Alabama"), ("Washington", "NASA and Congress")], add=["United States"], ex=["r_oig"], src=OIG, pl=["nasa", "nasaoig", "boeing", "northrop", "lockheed", "airbus"]),
  S("The Landers Belong to the Companies", """
The craft that will carry astronauts down to the Moon are not NASA's. The agency chose SpaceX in April 2021, for 2.89 billion dollars, and Blue Origin in May 2023, for 3.4 billion. Each company designs, builds and owns its lander. NASA buys the trip.

In March 2026 NASA's inspector counted the bill so far. The agency had committed nearly 7 billion dollars to the landers since 2019 and expected to spend more than 18 billion by 2030. Both were late.

The same report said that if a lander fails on the Moon, NASA has no way to rescue the crew.

The Washington Post counted at least 38 billion dollars of public contracts, loans, subsidies and tax credits to the companies of SpaceX's owner over twenty years. The public paid for the vehicles and holds no share in them.
""", y="2019 to 2030", p="United States", at=(-105, 36), z=2.9, pins=[("Starbase", "SpaceX lander, Starbase, Texas"), ("Kent WA", "Blue Origin lander, Kent, Washington"), ("Washington", "NASA")], add=["United States"], ex=["r_hls", "r_wapo"], src=HLSOIG, pl=["nasa", "nasaoig", "spacex", "blue"]),
  S("A Customer Becomes the Head of the Space Agency", """
On 17 December 2025 the United States Senate confirmed Jared Isaacman as head of NASA by 67 votes to 30.

Mr Isaacman is a billionaire who has been to orbit twice, on private flights he bought from SpaceX and commanded. SpaceX holds about 15 billion dollars in NASA contracts, among them one of the two Moon landers.

In February 2026 he rewrote the Moon plan. The third Artemis mission, once planned as the landing, will instead test the two companies' landers in Earth orbit in 2027. The landing is now planned for 2028.

He gave up his private posts. The agency that buys the most from the largest space company is still run by someone who was its customer.
""", y="December 2025 to 2026", p="United States", at="Washington", z=3.6, pins=[("Washington", "NASA headquarters, Washington")], add=["United States"], ex=["r_isaac"], src=ISAAC, pl=["nasa", "spacex"]),
  S("The Rocks Left on Mars", """
Since 2021 a NASA rover has been drilling rock on Mars and sealing it in tubes for a later mission to bring home. In 2011 a national panel of scientists ranked that return first among planetary missions.

In January 2026 Congress passed a budget whose report says it "does not support the existing Mars Sample Return program". It left 110 million dollars for future Mars work. The White House had asked to cut NASA by 24 per cent. Congress refused most of that cut and accepted this one.

China plans to launch its own mission to collect Mars rock in 2028.

The crewed Moon programme went ahead. Its landers alone are expected to cost more than 18 billion dollars by 2030.
""", y="January 2026", p="United States", at=(-98, 37), z=2.9, pins=[("Washington", "Congress, Washington"), ("Pasadena", "The rover's control room, Pasadena, California")], add=["United States", "China"], ex=["r_msr"], src=MSR, pl=["nasa", "jpl", "cnsa"]),
 ],
 src=[{"t": "NASA Office of Inspector General, NASA's Management of the Artemis Missions (IG-22-003, November 2021)", "u": OIG},
      {"t": "NASA Office of Inspector General, NASA's Management of the Human Landing System Contracts (March 2026)", "u": HLSREP},
      {"t": "TechCrunch, NASA picks Blue Origin-led team to build second human landing system (19 May 2023)", "u": HLSBLUE},
      {"t": "Washington Post, Elon Musk's business empire is built on $38 billion in government funding (February 2025)", "u": WAPO},
      {"t": "NASA, NASA strengthens Artemis: adds mission, refines overall architecture (2026)", "u": ARTPLAN}]))

# =====================================================================================  PART 4
FLOWS.append(F("ground", 3, "Whose Land the Rockets Leave From",
 "Every mission to the Moon or a planet starts at a launch pad. The land around the pads was often cleared of the people who lived on it.",
 """
A launch site needs empty land or sea beneath the rocket's path, because pieces fall off on the way up. Sites are built in remote places, and remote places are rarely empty.
""",
 "The first slide shows the sites that have reached orbit. The second shows every launch site on record. The third lists communities moved to make room for four of them.",
 "Taxpayers paid for the Moon rocket and the landers, and two companies own the landers.",
 [
  S("Thirty-Eight Places", """
The rings mark the 38 sites from which anything has reached orbit, sized by launches since 1957. Flights to the Moon and the planets leave from the same sites.

Countries are shaded by launches from their soil since 2020. Of 1,499 launches in those seven years, 716 left from the United States and 434 from China.

Cape Canaveral and Vandenberg are American military bases, and companies launch from them as tenants. Baikonur is a Soviet missile base that Russia rents from Kazakhstan. Europe launches from Kourou in French Guiana, a territory in South America that France has held since the seventeenth century.
""", y="1957 to 2026", data="lsite", rings=1, cam=(10, 55), src=CELES, pl=["ussf", "casc", "cnes", "roscosmos", "isro"]),
  S("Every Spaceport in the World", """
The map now shows every launch site on the public record: 229 sites in 58 countries and territories, merged from five public lists.

Only 31 have been used to reach orbit since 2020. Another 45 are open and have not. 23 are planned. The other 130 are closed or have no launch on record today.

Many of the closed ones were on other people's land. France launched from the Algerian desert, Italy from a platform off Kenya, and the United States from the Pacific atolls where it tested nuclear bombs.

The traffic is narrow. Since 2020, 1,058 of the 1,499 launches to orbit left from five places in two countries: Cape Canaveral, Vandenberg, Jiuquan, Xichang and Taiyuan. That is 71 per cent.
""", y="1914 to 2026", ports=1, cam=(75, 32), src=SITESWP, pl=["ussf", "casc", "cnes", "faa"]),
  S("Cleared for the Launch Pad", """
Four sites on four continents were founded the same way.

<b>Woomera, Australia, 1947.</b> Britain and Australia set up a rocket range across the desert lands of Aboriginal peoples.

<b>Kourou, French Guiana, from 1964.</b> France took about 700 square kilometres. More than 600 people, Creole and Indigenous, lost their land.

<b>Sriharikota, India, around 1970.</b> The Yanadi people were moved off the island. India's Moon missions leave from it.

<b>Alcântara, Brazil, 1980s.</b> The air force moved 312 families from communities founded by people who had escaped slavery. In March 2025 a human rights court ruled that Brazil had violated their rights.

In each case the state said the land was needed for a national project. In none did the people on it have a right to refuse.
""", y="1947 to 2025", p="Australia, French Guiana, India and Brazil", at=(40, 0), z=1.3, cam=(20, -20), pins=[("Woomera", "Woomera, 1947"), ("Kourou", "Kourou, 1964: more than 600 people"), ("Sriharikota", "Sriharikota, about 1970"), ("Alcantara", "Alcântara, 1980s: 312 families")],
    add=["Australia", "France", "India", "Brazil"], ex=["r_alcantara"], src=DISPLACE, pl=["cnes", "isro", "aeb", "iacourt"]),
 ],
 src=[{"t": "CelesTrak, satellite catalogue (public copy of the United States Space Force catalogue)", "u": CELES},
      {"t": "Room: The Space Journal, Space architecture on Earth", "u": DISPLACE},
      {"t": "Inter-American Court of Human Rights, press release on Quilombola Communities of Alcântara v. Brazil (13 March 2025)", "u": ALCANCT}]))

FLOWS.append(F("starship", 3, "The Rocket for the Moon and Mars",
 "The rocket chosen first to land Americans on the Moon is also meant for Mars. Its neighbours, the aircraft under it and the people who build it carry the costs of testing it.",
 """
SpaceX's Moon lander is a version of Starship, the largest rocket ever built. The company builds and tests it at Boca Chica on the coast of Texas.
""",
 "The first slide is the town the company founded there. The second is what two failed test flights did to air traffic. The third is the injury record of its workers.",
 "Launch sites were built on land cleared of the people who lived there.",
 [
  S("Regional Example: A Company Town on a Public Beach", """
Regional Example: the United States. Boca Chica sits beside a public beach and a wildlife refuge. The Carrizo/Comecrudo people hold the area sacred.

In May 2025 the people living around the launch site voted to make it a city, called Starbase. Most of the voters were SpaceX employees. That month the federal regulator raised the launches allowed there each year from 5 to 25.

Texas law says its beaches belong to the public. In June 2025 the state gave the new city the power to close the beach and its road on weekdays, taking it from the elected county government, which had opposed the change.

A company founded a town, staffed its government and gained the power to shut a public beach. Each step was lawful.
""", y="2025", p="Boca Chica, Texas", at="Starbase", z=4.6, reg=True, pins=[("Starbase", "Starbase and Boca Chica Beach, Texas")], add=["United States"], ex=["r_starbase"], src=STARBASE, pl=["spacex", "faa"]),
  S("Two Test Flights Close the Sky", """
On 16 January 2025 the upper part of a Starship broke apart minutes after leaving Texas. Burning pieces fell across the Turks and Caicos Islands. Airliners over the Caribbean were told to hold or turn back.

On 6 March 2025 the next test ended the same way. The American aviation regulator said that explosion disrupted about 240 flights.

The islands are a British territory. Their government had no part in licensing the rocket and was left to check its beaches for wreckage.

The regulator has two duties in law: to license commercial spaceflight and to promote it. It ordered the company to investigate itself. Two months later it raised the company's limit from 5 launches a year to 25.
""", y="January and March 2025", p="Texas and the Caribbean", at=(-82, 24), z=3.4, pins=[("Starbase", "Launch site, Texas"), ("Turks and Caicos", "Debris fell, Turks and Caicos Islands"), ("Miami", "Flights held and diverted")], arcs=[("Starbase", "Turks and Caicos")],
    add=["United States", "Turks and Caicos Islands"], ex=["r_starship240"], src=STARSHIP, pl=["spacex", "faa"]),
  S("The People Who Build the Rocket", """
In November 2023 Reuters published an investigation into SpaceX. From court files, medical records and emergency calls it documented at least 600 worker injuries since 2014 that had not been made public: crushed limbs, amputations, electric shocks, head and eye wounds, and one death.

At the Texas launch site the injury rate in 2022 was 4.8 for every 100 workers. The average for the space industry was 0.8. The next year the site's rate rose to 5.9.

After the death, the safety regulator settled with the company for a fine of 7,000 dollars. For most of those years the company had not filed the yearly injury reports the regulator requires, and was not penalised for that.
""", y="2014 to 2024", p="United States", at="Starbase", z=3.6, pins=[("Starbase", "SpaceX launch site, Texas")], add=["United States"], ex=["r_injury"], src=INJURY, pl=["spacex"]),
 ],
 src=[{"t": "Texas Tribune, Texas gives Starbase authority over beach closures (June 2025)", "u": STARBEACH},
      {"t": "ProPublica, SpaceX, the FAA and airline safety over Florida and the Caribbean", "u": PROPUB},
      {"t": "TechCrunch, Starbase injury rates outpace rivals (July 2025)", "u": INJURY2}]))

# =====================================================================================  PART 5
FLOWS.append(F("moon", 4, "The Next Claim: The Moon and Mars",
 "A few valuable places, a rule of first arrival, and sales agreed before anyone else has a say.",
 """
The Moon is large, and the places that matter on it are few. Near its south pole a handful of crater rims get almost constant sunlight, beside craters that never see the sun and hold ice. Ice means water, air and rocket fuel. Whoever sets up there first will be hard to move.
""",
 "The first slide shows both camps heading for the same craters. The second shows how a claim is being built without the name. The third asks whose Moon it is. The fourth is what one company has written about Mars.",
 "The Moon rocket's test flights closed airspace, and its builders were injured at six times the industry rate.",
 [
  S("The Same Few Craters", """
The United States plans to land a crew near the Moon's south pole in 2028. China plans to land its own crew by 2030 and to build a base there with Russia.

In 2022 NASA published 13 candidate landing regions. Chinese mission planners had published a list of 10. Several are the same places, near the craters Shackleton, Haworth and Nobile. The sunlit ridges beside the icy craters add up to a small area, so there are few alternatives.

The 1967 treaty says neither country may claim the ground. It does not say what happens when both want to park on it. A professor of space law told the reporter who noticed the overlap that a lot would depend on who got there first.
""", y="2022 to 2030", p="United States and China", at=(20, 45), z=1.6, cam=(10, 55), pins=[("Washington", "United States: crewed landing planned for 2028"), ("Beijing", "China: crewed landing planned by 2030")], add=["United States", "China", "Russia"], ex=["r_southpole"], src=SOUTHPOLE, pl=["nasa", "cnsa", "roscosmos"]),
  S("A Claim That Is Not Called One", """
Three tools come together on the Moon.

<b>The national laws</b> of four countries say a company owns whatever it extracts.

<b>The Artemis Accords</b> let a signatory declare a safety zone around its equipment. The text says a zone is temporary and is not a claim. A base that stays for decades has a zone that stays for decades.

<b>The contract.</b> In 2025 an American company, Interlune, agreed to sell a Finnish firm up to 10,000 litres of helium-3 from the Moon, for delivery between 2028 and 2037. Helium-3 is a rare gas used in very cold refrigeration. It was described as the first commercial contract for a resource from beyond the Earth.

A substance on the Moon has been sold before any world rule exists on who may take it.
""", y="2015 to 2037", p="United States", at="Seattle", z=3.0, pins=[("Seattle", "Interlune, Seattle"), ("Washington", "NASA and the Artemis Accords")], add=["United States", "Finland"], ex=["r_he3"], src=HE3, pl=["interlune", "nasa"]),
  S("Whose Moon", """
NASA pays private firms to deliver cargo to the Moon. By 2026 it had placed 11 such orders with five companies, and four landers had launched.

One left in January 2024. Among its paying cargo were capsules from two firms that sell memorial flights, holding the ashes and DNA of about 70 people.

The president of the Navajo Nation, the largest Indigenous nation in the United States, asked NASA for a delay. The Moon is sacred in Navajo belief, he wrote, and leaving human remains on it would be a desecration. NASA replied that it did not control what a private company carried.

The lander failed on the way and burned up over the Pacific. The memorial firm said it would try again. Nobody was required to ask anyone before sending it.
""", y="January 2024", p="United States", at="Window Rock", z=3.4, pins=[("Window Rock", "Navajo Nation, Window Rock, Arizona"), ("Cape Canaveral", "Launch, Florida")], add=["United States"], ex=["r_navajo"], src=NAVAJO, pl=["navajo", "nasa", "astrobotic", "celestis"]),
  S("Mars: 'A Free Planet'", """
SpaceX says Starship is built to settle Mars. In 2020 customers of its Starlink internet service found a clause about the planet in the terms they had to accept.

The clause says the parties recognise Mars as "a free planet", and that no government on Earth has authority or sovereignty over what is done there. Disputes would be settled by principles of self-government set up by the settlers.

Space lawyers answered that the clause is void. Under the 1967 treaty the United States must authorise and supervise whatever its companies do on Mars, and answers for them.

The clause binds nobody. It shows what the company with the public contract for the Moon lander expects the rules on the next world to be: its own.
""", y="2020", p="United States", at="Starbase", z=3.2, pins=[("Starbase", "SpaceX, Starbase, Texas")], add=["United States"], ex=["r_mars"], src=MARSFREE, pl=["spacex"]),
 ],
 src=[{"t": "SpaceNews, NASA and China are eyeing the same landing sites near the lunar south pole (2022)", "u": SOUTHPOLE},
      {"t": "NASA Office of Inspector General, Examining the commercial lander services powering NASA's return to the Moon (May 2026)", "u": CLPSOIG},
      {"t": "Universe Today, One of the terms of service for Starlink is that you recognize Mars as a free planet", "u": MARSUT}]))

FLOWS.append(F("whole", 4, "The Whole in One View",
 "Every level of the story on one page, what is booked to fly next, and the bodies that carry the most weight.",
 """
The story began with a promise made in 1967: the Moon belongs to no one and exploration is for the benefit of all. Nothing since has been secret or, for the most part, against the law. Each level did what the level above allowed.
""",
 "",
 "Two camps are heading for the same craters, and Moon resources have been sold before any rule exists.",
 [
  S("From the Treaty to the Crater", """
<b>At the top,</b> the treaties say nobody may own the Moon. They appoint no one to share it out, and the committee that could write new rules needs all 110 members to agree.

<b>Below them,</b> four countries passed laws letting their companies own what they dig up, and two camps of 79 and 13 countries formed around the question.

<b>Governments</b> pay: 27 billion dollars a year for exploration. The Moon rocket cost 4.1 billion dollars a launch.

<b>Companies</b> own what the money built. Two of them hold the landers, at a public cost of more than 18 billion dollars.

<b>On the ground,</b> communities were moved for the launch sites, and at the Moon rocket's test site workers are injured at six times the industry rate.

<b>On the Moon,</b> both camps want the same few craters, and a resource has already been sold.
""", w=1),
  S("41 Flights Beyond Earth Orbit on the Calendar", """
The public launch calendar is kept by volunteers from what agencies and companies announce. On 30 December 2026 this map's copy of it listed 501 flights still to come.

<b>How many leave Earth orbit.</b> 41, or 8 per cent. Twenty-six are bound for the Moon and 15 for Mars, Venus, Jupiter, asteroids, a comet and Saturn's moon Titan.

<b>Whose rockets.</b> Sixteen of the 41 are booked on the rockets of two American companies, SpaceX and Blue Origin.

<b>Where from.</b> Twenty-two leave from Florida, more than from the rest of the world combined.

<b>How firm.</b> Four have a launch day. The others are targets for a month, a quarter or a year, and most will slip.

The box headed Upcoming launches lists every flight. <i>Moon and planets</i> shows these 41.
""", y="As listed on 30 December 2026", ports=1, cam=(-55, 25), p="Where the 41 leave from", pins=[("Cape Canaveral", "Florida: 22"), ("Wenchang", "Wenchang: 4"), ("Tanegashima", "Tanegashima: 4"), ("Sriharikota", "Sriharikota: 3"), ("Kourou", "Kourou: 3"), ("Vostochny", "Vostochny: 2")], src=LL2, pl=["spacex", "blue", "nasa", "casc", "isro", "jaxa"]),
  S("The Bodies With the Most Weight", """
The map now shows only the bodies that carry the most weight, whether or not the story used them as examples.

<b>The rule-keeper:</b> the United Nations office in Vienna, which holds the treaties and can enforce none of them.

<b>The licensing desks:</b> the American aviation regulator and China's space administration.

<b>The paymasters:</b> the space agencies of the United States, China, Russia, Europe, India and Japan.

<b>The builders and owners:</b> SpaceX and Blue Origin, China's state rocket corporation, and the contractors behind the American Moon rocket.

They sit in a handful of cities in a handful of countries.
""", top=1, w=0, cam=(10, 55), m="The map shows the bodies in the directory marked as carrying the most weight. No country is shaded. The same selection can be switched on at any time with 'Show only the bodies with the most weight' in the key."),
 ]))
