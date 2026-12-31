# -*- coding: utf-8 -*-
"""First Come, First Served: parts 1 to 3 (what the space industry is; who writes the rules; who pays and what for)."""
from common import *

FLOWS = []

# =====================================================================================  PART 1
FLOWS.append(F("above", 0, "A Business Above Your Head",
 "Space is sold as exploration. Most of it is a business, and most of that business points down at the ground.",
 """
A person who has never thought about space uses it before breakfast. The map on the phone finds its position from satellites. The bank times each payment with a clock signal from orbit. The weather forecast, the match on television and a growing share of internet traffic all pass through machines that circle the Earth.

Those machines belong to somebody. In December 2026 there were 17,718 working satellites, and three out of four belonged to owners in one country. Nearly two out of three belonged to one company. The law says the place they fly through belongs to everyone.

This map explains how that happened. It starts with what the space industry is and how its parts work. Then it goes to the top, to the bodies that write the rules, and comes down through the governments that pay, the companies that own, the places rockets leave from and the things the industry leaves behind.

<b>How to move through the map:</b> press Play the story to begin. The buttons along the bottom pause, go back or forward one slide, and jump between chapters. Any box can be closed with its ×.
""",
 "",
 "The space industry is a 686 billion dollar business whose 17,718 working satellites are mostly owned in one country.",
 [
  S("What Reaches You From Orbit in One Day", """
Follow one person through a morning. She checks a map on her phone. The phone listens to four or more navigation satellites and works out where she is from the time each signal took to arrive.

She pays for a coffee by card. The bank's computers stamp the payment with a time taken from the same navigation satellites, because every computer in the chain has to agree on the order of events.

She reads the forecast. It was built from pictures and measurements taken by weather satellites. Her cousin on a farm, far from any cable, joins a video call through a dish that talks to a satellite 550 kilometres up.

None of this involves an astronaut. The space industry is mostly a set of services delivered to the ground, and people have come to depend on them without being asked who should own them.
""", w=1),
  S("17,718 Working Satellites, and Whose They Are", """
The public catalogue of everything in orbit listed 17,718 working satellites on 28 December 2026. The map shades each country by the number its government and companies own.

Owners in the United States hold 13,318 of them, which is 75 per cent. China is second with 1,660. Britain is third with 732, nearly all of them one internet network. Russia has 405. Seventy-seven countries own at least one, and for most of them the number is under ten.

One name accounts for most of the American total. The catalogue lists 11,167 working satellites called Starlink, the internet network of the company SpaceX. That is 63 per cent of every working satellite there is. The rest of the story keeps returning to this number, because rules written for a sky shared by many owners are now applied to a sky held largely by one.
""", y="28 December 2026", data="pay", cam=(10, 55), ex=["r_active"], src=CELES, pl=["spacex", "cfa"]),
  S("How Much Money It Is", """
The Space Foundation, an American industry body, counts the money once a year. For 2025 it put the world's space economy at 686 billion dollars, 12 per cent more than the year before.

Of that, 544.3 billion dollars was the revenue of companies, 79 per cent of the total. The other 141 billion was the space budgets of 53 governments, and the United States alone made up 57 per cent of that government spending.

Rockets are a small part of the money. Most of it is earned on the ground: satellite television and internet subscriptions, and the navigation chips in phones and cars. So the business depends less on reaching new places than on holding positions above this one, and the positions are limited.
""", y="2025", p="Colorado Springs and the whole world", at="Colorado Springs", z=3.0, pins=[("Colorado Springs", "Space Foundation, Colorado Springs")], ex=["r_economy"], src=SFREP, pl=["sfound"]),
  S("How Fast It Is Growing", """
For decades the number of satellites launched each year stayed in the low hundreds. In 2010 the catalogue records 121 new satellites. In 2019 it records 457. In 2020 it records 1,236, and in 2025 it records 4,495. One year now adds more than the first thirty years of spaceflight put together.

Launches rose with them: 83 in 2015 and 315 in 2025, close to one every day.

Almost all of the increase comes from a new kind of project called a megaconstellation, which is a fleet of thousands of small satellites in low orbit run by one owner. The treaties that govern space were written between 1967 and 1979, when about a hundred satellites went up in a year and nearly all belonged to two governments. Nothing binding has been added since.
""", y="2010 to 2026", ex=["r_growth"], src=CELES, pl=["cfa", "esasdo"]),
 ],
 src=[{"t": "CelesTrak, satellite catalogue (public copy of the United States Space Force catalogue)", "u": CELES},
      {"t": "Space Foundation, The State of the Global Space Economy (July 2026)", "u": SFPDF}]))

FLOWS.append(F("parts", 0, "The Working Parts",
 "An orbit, a rocket, a satellite, a radio channel and a dish on the ground. Each needs permission from a different desk.",
 """
Before asking who controls space, it helps to see what there is to control. There are five working parts, and none of them is hard to picture.

Each part is scarce in its own way. There are only so many useful orbits, only so many radio channels, and only a few places on Earth from which a rocket can safely leave. Whoever holds the scarce parts holds the industry.
""",
 "The slides take the parts in the order a satellite meets them: the orbit it will occupy, the chain from rocket to customer, and the places rockets leave from. The last slide lists who gives permission for each, which is where Part 2 begins.",
 "Space is sold as exploration, but it is mostly a business of services pointed at the ground, and most of its satellites have one owner.",
 [
  S("An Orbit Is a Road With No Brakes", """
Throw a ball and it falls. Throw it fast enough, about 27,000 kilometres an hour, and the ground curves away beneath it as fast as it falls. It keeps falling around the Earth without landing. That is an orbit.

A satellite in <b>low orbit</b>, a few hundred kilometres up, circles the Earth in about 90 minutes. It is close, so signals are quick and launches are cheap, but each satellite sees only a small patch of ground, so a network needs thousands.

A satellite in <b>geostationary orbit</b>, 35,786 kilometres above the equator, takes exactly one day to go round. From the ground it seems to hang still, which is why a television dish can point at it once and never move. There is one such ring, and it has a limited number of places.

Nothing in orbit can stop or pull over. A dead satellite keeps going at full speed until the thin upper air drags it down, which at 550 kilometres takes a few years and at 900 kilometres takes centuries.
""", w=1),
  S("From the Rocket to the Customer", """
A satellite service is a chain of five links.

<b>The launch.</b> A company or a state agency sells the ride to orbit.

<b>The satellite.</b> An operator owns it and flies it. The operator may have built it or bought it.

<b>The radio channel.</b> A satellite is useless without a band of radio frequencies to talk on. Two satellites using the same band over the same place drown each other out.

<b>The ground station.</b> Dishes on the ground send commands up and bring data down.

<b>The customer.</b> A household, an airline, a shipping firm or an army pays for the service.

In the older industry these were separate firms that had to deal with each other. The largest company today owns the rocket, the satellites, the ground stations and the customer account. A later chapter looks at what that does to prices and to rivals.
""", w=1),
  S("Where the Rockets Leave From", """
A rocket needs a launch site with empty sea or empty land under its path, because pieces fall off on the way up. The rings on the map are the 38 places from which satellites have reached orbit, sized by the number of launches each has made since 1957.

The countries are shaded by launches from their soil since 2020. Of the 1,499 launches in the catalogue for those seven years, 716 left from the United States and 434 from China. New Zealand comes third with 78, all by one American-owned company. Russia made 75 from its own soil and 57 more from Baikonur, which it rents from Kazakhstan. French Guiana, India and Japan follow.

Two sites in Florida and California made 697 of the American launches. So nearly half of everything the world sent to orbit in seven years passed through two gates on one country's coast.
""", y="2020 to 2026", data="lsite", rings=1, cam=(10, 55), src=CELES, pl=["ussf", "casc", "rocketlab"]),
  S("Five Parts, Three Kinds of Permission", """
Each part needs a permit, and the permits come from three levels.

<b>The home government.</b> A company needs a launch licence and a radio licence from the country it operates from. In the United States the launch licence comes from the aviation regulator and the radio licence from the telephone and broadcasting regulator.

<b>The radio registry.</b> The country then files the satellite's frequencies and position with a United Nations agency in Geneva, which records who asked first.

<b>The treaties.</b> Five United Nations treaties bind countries, and through them their companies.

Notice what is missing. No body anywhere decides how many satellites the sky can hold, who should get the places, or what the owners must pay for using them. Part 2 goes through the three levels from the top and shows that the gap is no accident.
""", w=1),
 ]))

# =====================================================================================  PART 2
FLOWS.append(F("treaty", 1, "Five Treaties, Written Before the Industry Existed",
 "The law of space says nobody may own it and everyone must benefit. It was written when two governments flew everything, and it has no inspector and no court.",
 """
At the top of the system are five treaties made at the United Nations between 1967 and 1979. They are the only binding world law on space.

They contain strong promises. Space is to be free for all countries to use. No country may claim any part of it. What is done there is to be for the benefit of all. A country is responsible for what its companies do.

The treaties have no body to enforce them, no way to hand out the places and no rule on crowding. This chapter matters for everything below it. Each later level, from the radio registry to the launch licence, works in the space the treaties left open.
""",
 "The first slide sets out what the main treaty promises and who has joined it. The second lists what it leaves out, which is the opening the industry grew through. The third shows what happened to the one treaty that tried to close that opening. The fourth is the committee that would have to agree any new rule, and why it cannot.",
 "Five working parts make up the industry, and no body decides how many satellites the sky can hold or who gets the places.",
 [
  S("The Promise: It Belongs to No One", """
The Outer Space Treaty took effect in October 1967. The map shades the 118 countries that are full parties to it and the 20 that signed but never completed the step of ratifying.

Its first article says the exploration and use of space is to be carried out for the benefit of all countries and calls it "the province of all mankind". Its second article says space, the Moon and other bodies cannot be taken by any country, whether by a claim, by using them or by occupying them.

Its sixth article is the one that reaches companies. A country must authorise and keep supervising whatever its private firms do in space, and it answers for them. Its seventh makes the launching country liable for damage.

So on paper every satellite has a government behind it that has promised the rest of the world it is being watched.
""", y="1967 to 2026", data="ost", ex=["r_ost"], src=OSTTEXT, pl=["unoosa"]),
  S("What the Treaty Left Out", """
Read the treaty for the questions a crowded sky raises, and the answers are missing.

It sets no limit on how many satellites a country or company may launch. It says nothing about junk. It does not say what counts as taking a place by "use", when one owner's fleet fills an orbit so that nobody else can safely enter it. It does not define where the air ends and space begins. It creates no inspector, no licensing body and no court.

The reason is the date. In 1967 the catalogue records 127 launches, nearly all by the United States and the Soviet Union, and no private company owned a rocket. The treaty was a truce between two governments. It kept nuclear weapons out of orbit and flags off the Moon.

A rule that says nobody may own the sky, with nobody appointed to share it out, leaves the places to whoever gets there first.
""", y="1967", p="The whole world", at=(-20, 48), z=2.0, pins=[("Washington", "United States, 1967"), ("Moscow", "Soviet Union, 1967")], add=["United States", "Russia"], src=OSTTEXT, pl=["unoosa"]),
  S("The Treaty That Said Share It", """
In 1979 the United Nations adopted a fifth treaty, the Moon Agreement. It went further than the first. It called the Moon and its resources "the common heritage of mankind" and said that once mining became possible, countries would set up an international system to manage it and share the benefits, with special regard for poorer countries.

The map shows who joined. Seventeen countries are parties. Four more signed and stopped. None of the seventeen has ever sent a person to space on its own rocket. The United States, Russia and China never signed. Saudi Arabia joined in 2012 and then withdrew.

So the one treaty that would have treated space resources as shared property was refused by every country able to reach them. The rules that those countries wrote for themselves in its place come up in the last chapter of this part.
""", y="1979 to 2026", data="moon", ex=["r_moon"], src=MOONTEXT, pl=["unoosa"]),
  S("A Committee Where One No Is Enough", """
New rules for space would have to come from the United Nations Committee on the Peaceful Uses of Outer Space, which meets in Vienna. It had 110 member countries in 2026.

Since 1962 the committee has decided by consensus. That means nothing passes unless nobody objects, so each of the 110 holds a veto, including the countries with the most satellites.

The result is on the record. The committee produced five treaties in its first twenty years and none in the forty-seven years since. What it has agreed since are guidelines, such as its 2007 text on limiting junk and its 2019 text on keeping space usable. A guideline asks. It does not bind, and nobody checks.

The office that serves the committee is a small part of the United Nations staff in Vienna. It keeps a register of launched objects that countries fill in themselves, and has no power to refuse an entry.
""", y="1962 to 2026", p="Vienna", at="Vienna", z=3.6, pins=[("Vienna", "United Nations Office for Outer Space Affairs, Vienna")], ex=["r_copuos"], src=SWF, pl=["unoosa", "swf"]),
 ],
 src=[{"t": "United Nations Office for Outer Space Affairs, Outer Space Treaty (text)", "u": OSTTEXT},
      {"t": "United Nations Office for Outer Space Affairs, Status of International Agreements relating to Activities in Outer Space as at 1 January 2026", "u": UNSTATUS},
      {"t": "Secure World Foundation, COPUOS at a turning point (16 July 2026)", "u": SWF}]))

FLOWS.append(F("itu", 1, "First Come, First Served",
 "The one working system for handing out places in orbit gives them, free, to whoever files a form first.",
 """
The treaties hand out nothing. The handing out is done one level down, by a United Nations agency in Geneva that most people have never heard of, the International Telecommunication Union.

It was set up to stop radio stations from drowning each other out, and it treats satellites the same way. A country files a description of the satellite system it intends to build. If the filing is in order, later arrivals must work around it. There is no fee for the place and no test of need.

This is the rule the map is named after. It rewards whoever has the money and the rockets to move first, and it has produced a rush of filings for satellites that may never exist.
""",
 "The first slide explains why a satellite needs a radio channel at all. The second sets out the filing rule and who it favoured from the start. The third is the small country that tried to play the same game. The fourth counts the filings now on the books. The fifth shows where the decision is really made, which is in one country's telephone regulator.",
 "The treaties promise that space belongs to everyone, and they appoint nobody to share it out.",
 [
  S("Why a Satellite Needs a Slice of Radio", """
Two people talking at once in a small room cannot be understood. Radio works the same way. If two satellites send on the same frequency to the same area, receivers on the ground hear noise.

So every satellite needs a band of frequencies that no neighbour is using, and for the geostationary ring it also needs a parking place far enough from the next satellite. These two things together are called a slot.

Slots are limited by physics. The useful frequency bands were set aside decades ago. The geostationary ring has room for a limited number of satellites on the same band, because neighbours must sit far enough apart not to interfere. Low orbit has more room, but each large fleet takes up whole layers of altitude, called shells, that others then have to avoid.

A slot costs nothing to hold and is worth a great deal, since without one a satellite cannot earn. Something that is free, valuable and limited will be grabbed.
""", w=1),
  S("The Rule: Whoever Files First", """
The International Telecommunication Union is a United Nations agency in Geneva. A government files with it on behalf of its companies. The agency checks the paperwork and records the date.

From that date the filing has priority. Anyone who files later for the same frequencies must design around the earlier system or negotiate with its owner. The country then has seven years to put a satellite into use, or the claim lapses.

The rule sounds neutral and never was. A country can only claim what it can plausibly launch. In 1982, when the system was already 20 years old, 74 satellites sat in the geostationary ring and four of them belonged to developing countries.

In 1976 eight countries on the equator, meeting in Bogotá, declared that the part of the ring above their land was theirs. No country with satellites accepted the claim, and the ring kept filling from the north.
""", y="1976 to 2026", p="Geneva", at="Geneva", z=3.4, pins=[("Geneva", "International Telecommunication Union, Geneva")], src=GEO82, pl=["itu"]),
  S("Regional Example: Tonga Claims Sixteen Places", """
Regional Example: Tonga. In 1988 a small company acting for the Pacific kingdom of Tonga, which had about 100,000 people and no rocket, read the rules and saw that they applied to everyone.

It filed for 16 of the last unclaimed places in the geostationary ring over Asia and the Pacific. It had no satellites. It planned to rent each place to foreign operators for 2 million dollars a year, which would have added a fifth to Tonga's national budget.

The countries that already held most of the ring were furious. Under pressure, Tonga cut its request to six and was later granted nine. It rented several to operators using second-hand Russian satellites.

Tonga had done what the large powers did, which was to claim first and build later. The response showed that the rule was open to all only while those who could not use it stayed away.
""", y="1988 to 1991", p="Tonga", at="Nuku'alofa", z=3.2, reg=True, pins=[("Nuku'alofa", "Tonga: 16 places claimed, 9 granted")], add=["Tonga"], ex=["r_tonga"], src=TONGA, pl=["tongasat", "itu"]),
  S("Paper Satellites by the Hundred Thousand", """
Filings for satellites that do not exist are called paper satellites. In low orbit they have reached a scale nobody planned for.

In September 2021 Rwanda filed for two fleets totalling 327,320 satellites on behalf of a private venture. Rwanda had put one small satellite in orbit. In the last week of December 2025 a Chinese institute filed for about 203,000. On 30 January 2026 SpaceX asked the American regulator for permission to launch up to one million.

One astronomer who reads the registry counted 746,909 satellites applied for before the SpaceX request. There are 17,718 working satellites today. The filings on paper are more than forty times that.

Most will never fly. That is the point of filing them. Each claim sits ahead of anyone who comes later, and each can be traded, held as a bargaining chip or used to make a rival's plans look impossible.
""", y="2021 to 2026", p="Kigali, Beijing and Washington", at=(40, 25), z=1.6, cam=(10, 55), pins=[("Kigali", "Rwanda, 2021: 327,320"), ("Beijing", "China, December 2025: about 203,000"), ("Washington", "SpaceX, January 2026: up to 1,000,000"), ("Geneva", "The registry, Geneva")],
    add=["Rwanda", "China", "United States"], ex=["r_rwanda", "r_china200", "r_million"], src=CHINA200, pl=["itu", "rwandasa", "spacex", "cfa"]),
  S("The Desk That Decides: One Country's Telephone Regulator", """
The Geneva agency only records. The decision to let a fleet fly is made by the government that licenses it, and for three-quarters of the world's satellites that is the United States.

The licence comes from the Federal Communications Commission, the agency that also regulates American telephone and television companies. On 9 January 2026 it approved a further 7,500 second-generation Starlink satellites, bringing that one licence to 15,000. The company had asked for nearly 30,000.

American law requires a study of the environmental effects of major federal decisions. In 1986 the commission exempted its own licensing from that study, at a time when a licence meant one satellite. In November 2022 the auditors of the United States Congress found that the commission was still applying the exemption to fleets of thousands and had never written down why.

So the number of objects in a sky that every country shares is set, case by case, by a five-member American board that is not required to study the consequences.
""", y="1986 to 2026", p="Washington", at="Washington", z=3.6, pins=[("Washington", "Federal Communications Commission, Washington")], add=["United States"], ex=["r_gao"], src=GAOFCC, pl=["fcc", "gao", "spacex"]),
 ],
 src=[{"t": "International Telecommunication Union, space services (Radiocommunication Sector)", "u": ITUABOUT},
      {"t": "New York University, Paper Satellites and the Free Use of Outer Space", "u": PAPER},
      {"t": "Government Accountability Office, Satellite Licensing: FCC Should Reexamine Its Environmental Review Process for Large Constellations (November 2022)", "u": GAOFCC}]))

FLOWS.append(F("accords", 1, "Rules Written by Those Already There",
 "With no new treaty possible, the countries that can reach space have written the next rules themselves, in national laws and in agreements signed one country at a time.",
 """
The treaties say nobody may take any part of space. The question they left open is whether a company may dig something out of the Moon or an asteroid and own what it dug.

A country that wanted a world rule on that would have to get it through the Vienna committee, where any member can block. Four countries chose a shorter road and passed their own laws. Then the largest of them turned its view into a set of principles and collected signatures.

This is how the rules for the next stage are being made: outside the United Nations, by the parties with the most to gain, and before most of the world has any way to take part.
""",
 "The first slide is the four national laws. The second is the American-led agreement and its 79 signatures. The third is the rival camp. Together they show two blocs forming around a question the world was never asked to settle.",
 "Places in orbit go free to whoever files first, and the real decision is made by one country's regulator.",
 [
  S("Four Countries Write Ownership Into Law", """
On 25 November 2015 the United States passed a law saying that an American citizen or company that recovers a resource from an asteroid or from space is entitled to own it, move it, use it and sell it.

Luxembourg passed a similar law on 20 July 2017 and offered itself as a home for space mining firms. The United Arab Emirates followed in 2019 and Japan in 2021.

In April 2020 an order by the American president stated the position openly. The order said the United States does not view space as a "global commons" and rejected the Moon Agreement as a statement of the law.

The four laws all say they respect the ban on claiming territory. Their argument is that owning the ore is different from owning the ground. At the Vienna committee other countries have said the laws break the treaty's second article. The dispute has no court to go to, so the laws stand.
""", y="2015 to 2021", p="United States, Luxembourg, United Arab Emirates and Japan", at=(40, 35), z=1.5, cam=(30, 60), pins=[("Washington", "United States, 2015"), ("Luxembourg", "Luxembourg, 2017"), ("Abu Dhabi", "United Arab Emirates, 2019"), ("Tokyo", "Japan, 2021")],
    add=["United States", "Luxembourg", "United Arab Emirates", "Japan"], ex=["r_reslaw"], src=RESLAW, pl=["nasa", "lsa", "uaesa", "jaxa"]),
  S("The Artemis Accords: 79 Signatures, No Treaty", """
In October 2020 the American space agency NASA and the State Department published a document called the Artemis Accords, named after the American programme to return to the Moon. Eight countries signed on the first day.

The Accords were drafted in Washington and are signed by one country at a time. No conference negotiated them and the United Nations had no part. By December 2026 there were 79 signatures, and the map shades them.

Most of the text repeats the treaties. Two parts are new. The first says that taking resources out of the Moon or an asteroid does not in itself amount to claiming territory, which is the American reading written down for others to sign. The second lets a signatory declare a "safety zone" around its operations and asks others to keep clear.

The map also shades the 13 members of a rival project. Hover over a country to see which it has joined; four have joined both.
""", y="2020 to 2026", data="bloc", cam=(-20, 45), ex=["r_artemis79"], src=ARTEMIS, pl=["nasa"]),
  S("The Other Camp", """
China and Russia announced their own Moon project in 2021, the International Lunar Research Station. It has 13 member countries, among them Venezuela, Pakistan, South Africa, Egypt, Belarus and Thailand.

It is organised the same way as the American one. A leading power with rockets signs agreements with partners one at a time. The partners get a place in the project and the leader gets support for its reading of the rules.

Both camps are aiming at the same small region near the Moon's south pole, for reasons the last part of this story explains.

For a country with no rocket, the choice on offer is which bloc to stand behind. The option the 1979 treaty described, in which the Moon's resources are managed by all countries together, is not on the table in either camp.
""", y="2021 to 2026", p="China, Russia and their partners", at=(75, 35), z=1.7, pins=[("Beijing", "China"), ("Moscow", "Russia")],
    add=["China", "Russia", "Venezuela", "South Africa", "Azerbaijan", "Pakistan", "Belarus", "Egypt", "Thailand", "Nicaragua", "Serbia", "Kazakhstan", "Senegal"], src=ILRSWIKI, pl=["cnsa", "roscosmos"]),
 ],
 src=[{"t": "NASA, The Artemis Accords", "u": ACCTEXT},
      {"t": "Chicago Journal of International Law, Who Dares, Wins: How Property Rights in Space Could Be Dictated by the Countries Willing to Make the First Move", "u": RESLAW}]))

# =====================================================================================  PART 3
FLOWS.append(F("public", 2, "The Public Pays First",
 "Governments spend 137 billion dollars a year on space. The rockets, the launch pads and the first customers of every large space company were paid for with public money.",
 """
The rules come from governments, and so does the money. No space company began by selling to households. Each began by selling to a government, usually its own, and most still do.

That matters for the argument about who owns the sky. The industry describes itself as private enterprise opening a new frontier. The accounts show an industry built on public contracts, public launch sites and public research, with the ownership ending up private.
""",
 "The first slide is the size of the public budget and who spends it. The second shows that most of it is military. The third explains the kind of contract that made the old space companies rich. The fourth shows that the newest and largest company grew on the same money.",
 "The countries able to reach space are writing the next rules themselves, in two rival blocs.",
 [
  S("137 Billion Dollars a Year of Public Money", """
A consulting firm in Paris, Novaspace, adds up government space budgets each year. For 2025 it counted 137.4 billion dollars, the highest figure it has recorded.

The United States spent 77.1 billion dollars of that, more than every other government combined. China was second with an estimated 20.3 billion.

To picture the American figure: it is more than 200 dollars a year for every person in the country, most of whom could not name one thing it bought.

Public spending on this scale is the base the rest stands on. It pays for the launch sites, trains the engineers and gives companies their first and steadiest customer.
""", y="2025", p="United States and China", at=(20, 45), z=1.6, cam=(10, 55), pins=[("Washington", "United States: 77.1 billion dollars"), ("Beijing", "China: about 20.3 billion dollars")], add=["United States", "China"], ex=["r_gov137"], src=NOVA25, pl=["novaspace", "nasa", "cnsa"]),
  S("More Than Half Is Military", """
In the public mind a space budget means astronauts and telescopes. The same firm's count for 2024 found that defence took 73 billion of the 135 billion dollars governments spent that year, which is 54 per cent.

The civil share, covering science, weather and human spaceflight together, was the smaller part and has been shrinking as a share for several years.

So when a government says it is investing in space, the larger part of the investment is in spy satellites, missile warning, military communications and the means to attack other countries' satellites. The next chapter looks at what that buys.
""", y="2024", ex=["r_def54"], src=NOVA24, pl=["novaspace", "ussf"]),
  S("How the Old Companies Were Paid: Cost Plus", """
Suppose a builder agrees to put up a house on these terms: whatever it costs, the owner pays, plus a fee on top. If the job runs late and over budget, the builder is paid more. That is a cost-plus contract.

It is how the United States bought its Moon rocket. NASA's own inspector reported in November 2021 that the Artemis programme would cost 93 billion dollars from 2012 to 2025, and that each launch of the rocket and its capsule cost 4.1 billion dollars, a price the inspector called unsustainable.

A later audit found the rocket 6 billion dollars over its plan and six years late. The inspector named the cause: contracts awarded without competition that paid costs plus a fee.

The contractors were Boeing, Northrop Grumman, Lockheed Martin and Aerojet Rocketdyne. Congress, whose members have the factories in their districts, required NASA to use that kind of contract.
""", y="2012 to 2025", p="United States", at="Huntsville", z=3.2, pins=[("Huntsville", "Moon rocket programme, Huntsville, Alabama"), ("Washington", "NASA and Congress")], add=["United States"], ex=["r_oig"], src=OIG, pl=["nasa", "nasaoig", "boeing", "northrop", "lockheed"]),
  S("The New Company Grew on the Same Money", """
SpaceX is presented as the opposite of the old contractors: a private firm that risks its own money and charges a fixed price.

In February 2025 the Washington Post added up the public record. Elon Musk's companies had received at least 38 billion dollars in government contracts, loans, subsidies and tax credits over about twenty years, most of it for SpaceX and nearly two-thirds of it in the previous five years. The count leaves out secret military and intelligence contracts.

The company's president said in 2024 that it held about 22 billion dollars in government contracts. NASA accounts for roughly 15 billion of that.

The fixed prices are real and the rockets are cheaper. But the customer that made the company possible was the taxpayer, and the launch pads it flies from in Florida and California are government bases. What the public received in return is a service it must keep buying. It owns no share of the company.
""", y="2003 to 2025", p="United States", at="Starbase", z=3.0, pins=[("Starbase", "SpaceX, Starbase, Texas"), ("Washington", "NASA and the Department of Defense")], add=["United States"], ex=["r_wapo"], src=WAPO, pl=["spacex", "nasa", "ussf"]),
 ],
 src=[{"t": "Novaspace, Government Space Programs, 25th edition (January 2026)", "u": NOVA25},
      {"t": "NASA Office of Inspector General, NASA's Management of the Artemis Missions (IG-22-003, November 2021)", "u": OIG},
      {"t": "Washington Post, Elon Musk's business empire is built on $38 billion in government funding (February 2025)", "u": WAPO}]))

FLOWS.append(F("military", 2, "The Military Sky",
 "The largest single purpose of the space industry is war. The same satellites and the same companies serve both the public and the armed forces.",
 """
Space has never been separate from the military. The first rockets were missiles, the first satellites were built to photograph the other side, and the signal a phone uses to find itself is run by an air force.

What has changed is the scale and the mixing. Military budgets for space are rising faster than any other part. And the armed forces now buy from the same companies that sell internet to households, so a civilian network and a military one can be the same hardware.

For a person on the ground this has two results. A service they rely on can be switched for military reasons. And the sky above them is being prepared as a place to fight.
""",
 "The first slide is the budget of the newest American armed service. The second is a spy network built by an internet company. The third lists the times countries have destroyed satellites on purpose and what was left behind. The fourth is the navigation signal that the whole civilian world uses and one military controls.",
 "Public money built the industry, and more than half of that money is military.",
 [
  S("A Budget That More Than Doubles", """
The United States created a separate armed service for space in December 2019, the Space Force. In the 2026 budget year it received 31.6 billion dollars. For 2027 the government asked for 71.1 billion.

Much of the increase is for a missile shield called Golden Dome, which is to include weapons based in orbit that can shoot down missiles. The general in charge put its cost at about 185 billion dollars.

The treaty of 1967 bans nuclear weapons in orbit. It does not ban other weapons there. A shield of armed satellites over one country passes over every other country on each lap, and they have no say in it.

Other powers are following. China and Russia have their own military space forces, and France, Britain, Japan and India have each set up a space command since 2019.
""", y="2019 to 2027", p="United States", at="Washington", z=3.2, pins=[("Washington", "United States Space Force, the Pentagon")], add=["United States"], ex=["r_sf71"], src=SFBUD, pl=["ussf", "plaasf", "vks"]),
  S("Spy Satellites Built by an Internet Company", """
In March 2024 the news agency Reuters reported that SpaceX was building a network of hundreds of spy satellites for the National Reconnaissance Office, the American agency that runs them. The contract, signed in 2021, was worth 1.8 billion dollars. The satellites are a military version of Starlink, called Starshield, able to track targets on the ground almost anywhere.

By January 2026 the agency said it had hundreds of them in orbit.

The public catalogue gives a sense of the whole. It lists 652 working satellites under the name "USA" followed by a number, the label the United States uses for its military and intelligence craft. China's military observation series, called Yaogan, has 202.

The same factory builds the satellite that carries a family's video call and the one that watches a border. A government that depends on a company for both is poorly placed to regulate it.
""", y="2021 to 2026", p="United States", at="Chantilly", z=3.6, pins=[("Chantilly", "National Reconnaissance Office, Chantilly, Virginia")], add=["United States", "China"], ex=["r_starshield"], src=STARSHIELD, pl=["nro", "spacex", "plaasf"]),
  S("Four Countries Have Blown Up Satellites", """
Four countries have destroyed a satellite in orbit with a missile to show that they can. Each test scattered wreckage that other countries' satellites must dodge.

<b>United States, 1985 and 2008.</b> The 2008 strike made 174 tracked pieces, all since fallen.

<b>China, 11 January 2007.</b> It hit one of its own weather satellites 860 kilometres up and made more than 3,400 tracked pieces, the largest cloud of wreckage ever created. Most is still there.

<b>India, 27 March 2019.</b> It struck a low target, and most pieces fell within months.

<b>Russia, 15 November 2021.</b> It hit a dead Soviet satellite and made more than 1,500 tracked pieces. The crew of the space station took shelter in their return capsules.

One research group counts about 6,700 trackable pieces from weapons tests since the 1960s. No treaty forbids a test, and nobody has been made to pay for the debris.
""", y="1985 to 2021", p="United States, China, India and Russia", at=(60, 35), z=1.5, cam=(30, 60), pins=[("Washington", "United States: 1985, 2008"), ("Beijing", "China: 2007"), ("New Delhi", "India: 2019"), ("Moscow", "Russia: 2021")],
    add=["United States", "China", "India", "Russia"], ex=["r_asat07", "r_asat21"], src=ASAT, pl=["swf", "ussf", "plaasf", "vks"]),
  S("The Signal Everyone Uses Belongs to One Military", """
The Global Positioning System, known as GPS, is the navigation signal in nearly every phone, car, ship and aircraft. It also sets the clocks of banks, power grids and telephone networks.

It is owned by the United States government and operated by the Space Force. The civilian signal is given away free. It is given on the owner's terms, and the owner can degrade or deny it over a region, which it did as a matter of policy for civilian users everywhere until the year 2000.

Other powers drew the conclusion. Russia built its own system, China built its own, and the European Union spent more than a decade building a civilian one, each because relying on a rival's military for something so basic was a risk they would not take.

Most countries cannot afford that choice. Their aircraft, their ports and their banks run on a signal another country's armed forces can switch.
""", y="1978 to 2026", p="United States", at="Colorado Springs", z=3.0, pins=[("Colorado Springs", "GPS control, Colorado")], add=["United States"], src=GPSGOV, pl=["ussf", "esa", "roscosmos"]),
 ],
 src=[{"t": "Air and Space Forces Magazine, Space Force 2027 budget request", "u": SFBUD2},
      {"t": "Arms Control Association, Russian ASAT Test Creates Massive Debris (December 2021)", "u": ASAT},
      {"t": "Center for Security and Emerging Technology, Mapping Space Debris", "u": ASATCSET}]))

FLOWS.append(F("door", 2, "The Door Between Regulator and Regulated",
 "The agencies that license the industry are told to promote it, are led by its customers, and insure its accidents with public money.",
 """
Part 2 showed that the binding decisions are made by national regulators, above all American ones. This chapter looks at how independent those regulators are.

In a healthy arrangement the body that grants a licence has no stake in the applicant's success. In the space industry the regulator is given the job of helping the industry grow, the largest applicant's owner has worked inside the government, and the head of the space agency was that applicant's paying customer.

None of this is hidden. It is written into laws and announced in press releases.
""",
 "The first slide is the aviation regulator's two jobs. The second is the space agency's new head. The third is the company owner's time in government and what has been disclosed since. The fourth is the law under which the public covers the cost of a launch disaster.",
 "The same satellites serve households and armies, and one country's military controls the signal the world finds its way by.",
 [
  S("The Agency Told to Promote What It Polices", """
In the United States a rocket launch is licensed by the Federal Aviation Administration, the body that keeps airliners safe. The law gives the agency two duties toward commercial spaceflight: to regulate it and to encourage and promote it.

The news organisation ProPublica examined how this worked when SpaceX's largest rocket broke apart over the Caribbean twice in early 2025. It found the agency under pressure to do both jobs at once: keep approving test flights for the company while protecting the airliners flying under them.

When a launch fails, the investigation is carried out by the company. The agency orders it and reviews the result.

A regulator with a duty to promote has a reason to say yes. The later chapter on what falls from the sky shows what yes has meant for people in aircraft and on islands.
""", y="1984 to 2025", p="United States", at="Washington", z=3.6, pins=[("Washington", "Federal Aviation Administration, Washington")], add=["United States"], src=PROPUB, pl=["faa", "spacex"]),
  S("A Customer Becomes the Head of the Space Agency", """
On 17 December 2025 the United States Senate confirmed Jared Isaacman as head of NASA by 67 votes to 30.

Mr Isaacman is a billionaire who made his money in payment processing. He has been to orbit twice, on private flights he bought from SpaceX and commanded himself. Senators at his hearing raised his closeness to the company's owner.

SpaceX holds about 15 billion dollars in NASA contracts. It builds the lander for the Moon programme and carries the agency's astronauts to the space station.

He promised to give up his private posts. The question that remains is one of habit. The agency that buys the most from the largest space company is run by a man who was its customer, at the moment that company's rivals are asking for the same contracts.
""", y="17 December 2025", p="United States", at="Washington", z=3.6, pins=[("Washington", "NASA headquarters, Washington")], add=["United States"], ex=["r_isaac"], src=ISAAC, pl=["nasa", "spacex"]),
  S("The Owner Inside the Government", """
In the first months of 2025 the owner of SpaceX worked inside the American government as a special employee, leading a cost-cutting team. The Washington Post found that the team sought cuts at all seven agencies where his companies held contracts, including the ones that regulate and pay SpaceX.

The company keeps a permanent presence in the capital. It reported 750,000 dollars of lobbying in the first three months of 2026 alone. In November 2026, with a new Congress preparing inquiries into the owner's businesses, it hired five lobbyists with long careers around the other party.

In June 2026, days before SpaceX sold shares to the public for the first time, Bloomberg reported that officials of the administration in office held millions of dollars of its stock.

A company whose business depends on licences, radio rights and contracts from one government has every reason to be close to it. The record shows it is.
""", y="2025 to 2026", p="United States", at="Washington", z=3.6, pins=[("Washington", "Washington")], add=["United States"], src=LOBBY, pl=["spacex", "fcc", "faa", "nasa"]),
  S("The Public Insures the Launch", """
A rocket is a tower of fuel that flies over the public. If one fell on a town, who would pay?

Under an American law of 1988, the company must buy insurance for the worst damage that is reasonably likely, an amount the regulator sets and caps at 500 million dollars. If the damage is greater, the government pays the next slice, about 3 billion dollars, from public funds. Above that the company is liable again.

The cover has never been used. Its value to the industry is that it exists. Without it, a launch company would have to buy insurance against a catastrophe at whatever price insurers demanded, and that price would be part of every ticket to orbit.

France, China and Russia give their launch firms the same help with no upper limit. Everywhere the pattern is the same: the profit of a successful launch is private and the largest risk of a failed one is public.
""", y="1988 to 2026", p="United States", at="Washington", z=3.6, pins=[("Washington", "Congress, Washington")], add=["United States"], ex=["r_indem"], src=INDEM, pl=["faa", "gao"]),
 ],
 src=[{"t": "ProPublica, SpaceX, the FAA and airline safety over Florida and the Caribbean", "u": PROPUB},
      {"t": "Congressional Research Service, Commercial Space Launch and Reentry Regulations (IF12403)", "u": INDEM}]))
