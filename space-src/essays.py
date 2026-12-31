# -*- coding: utf-8 -*-
"""First Come, First Served: the reference library. Eight essays, each gathering one criticism (or the defence) from across the chapters."""
from common import *


def E(id, title, kick, paras, src, flows):
    return {"id": id, "title": title, "kick": kick, "html": "".join("<p>" + " ".join(p.split()) + "</p>" for p in paras), "src": [{"t": t, "u": u} for t, u in src], "flows": flows}


T_CAT = ("CelesTrak, satellite catalogue", CELES)
T_OST = ("United Nations Office for Outer Space Affairs, Outer Space Treaty (text)", OSTTEXT)
T_GAO = ("Government Accountability Office, GAO-23-105005 (November 2022)", GAOFCC)

ESSAYS = [
 E("commons", "A Commons Taken by Filing",
   "The charge that a place the law says nobody may own is being divided among those who arrived first.",
   ["""The Outer Space Treaty forbids any country to take any part of space by claim, by use or by occupation. It does not say what counts as taking by use. When the treaty was written the question was academic, since a few dozen satellites could not fill anything.""",
    """<b>The evidence.</b> Positions and frequencies are recorded by the International Telecommunication Union for whoever files first, at no charge. In 1982 four of the 74 satellites in the geostationary ring belonged to developing countries. In low orbit, filings now stand at more than 700,000 satellites against 17,718 working, and one company has applied for a million more. A fleet that fills a layer of altitude does not claim it in law. In practice later arrivals have to go elsewhere.""",
    """<b>Why it matters.</b> A resource that is limited, valuable and free will be taken by whoever can move fastest, and that is a small number of countries and companies. The treaty's promise that space is to be used for the benefit of all countries has no mechanism behind it: no rent, no quota, no reserve for late arrivals in low orbit.""",
    """<b>The reply.</b> Defenders say low orbit is large, that satellites there come down within years if left alone, and that an unused filing lapses. They add that the service reaches people in every country. Each point is true. None of them answers who decided the sharing, and the answer is that nobody did."""],
   [T_OST, ("New York University, Paper Satellites and the Free Use of Outer Space", PAPER), T_CAT], ["treaty", "itu", "mega"]),
 E("publicprivate", "Public Money, Private Sky",
   "The charge that taxpayers paid for the industry and own none of it.",
   ["""The space industry presents itself as private enterprise. Its accounts tell a different story. Governments spent 137.4 billion dollars on space in 2025, and every large space company began with a government as its main customer.""",
    """<b>The evidence.</b> NASA's inspector found that the Moon rocket was bought under contracts that paid costs plus a fee, at 4.1 billion dollars a launch. The Washington Post counted at least 38 billion dollars of public contracts, loans, subsidies and tax credits to one owner's companies. The largest commercial launch sites are military bases. American law has the public cover about 3 billion dollars of damage if a launch goes badly wrong.""",
    """<b>Why it matters.</b> When the public pays for the research, the launch pad and the first orders, and carries the largest risk, it might expect a share of the result. It has none. In June 2026 the largest company sold shares at a value of 1.77 trillion dollars and the proceeds went to the company and its shareholders.""",
    """<b>The reply.</b> The companies answer that government bought a service at a fixed price and got it cheaper than it could have built it, which for launches is correct. The objection is about ownership of what the money built. Price is a separate matter."""],
   [("Novaspace, Government Space Programs, 25th edition", NOVA25), ("NASA Office of Inspector General, IG-22-003", OIG), ("Washington Post, 26 February 2025", WAPO), ("Congressional Research Service, IF12403", INDEM)], ["public", "door", "one"]),
 E("oneswitch", "One Company, One Switch",
   "The charge that a service whole countries depend on is controlled by a single person.",
   ["""Concentration is ordinary in business. What is unusual here is the degree, and what is concentrated.""",
    """<b>The evidence.</b> SpaceX launched 85 per cent of the satellites sent to orbit in 2025. Its Starlink network is 63 per cent of all working satellites. Rivals buy their launches from it. After its share sale the founder kept about 82 per cent of the votes. In September 2022, according to Reuters, he ordered the network switched off over part of a battlefield in Ukraine.""",
    """<b>Why it matters.</b> Armies, ships, aircraft, hospitals and remote communities now rely on one network. A decision about where it works is made inside one company by one person, and no regulator, court or parliament in the countries affected has a say. The same company builds the American government's spy satellites, which makes that government a dependent customer as well as the regulator.""",
    """<b>The reply.</b> The company's lead comes from a better and cheaper rocket, and others are free to build one. Several are trying. Until one succeeds, the position is what it is, and the rules that might limit it are written by a government that needs the company."""],
   [("BryceTech, Global Orbital Space Launches: 2025 Year in Review", BRYCE), T_CAT, ("Reuters, 25 July 2025, as reported by the Kyiv Independent", KHERSON), ("National Public Radio, 12 June 2026", IPONPR)], ["one", "mega", "military"]),
 E("military", "A Military Industry in Civilian Dress",
   "The charge that the public is shown astronauts and sold internet while most of the money goes to war.",
   ["""Space budgets are announced with pictures of the Moon. The same budgets are mostly spent on something else.""",
    """<b>The evidence.</b> Defence took 54 per cent of government space spending in 2024. The United States Space Force asked for 71.1 billion dollars for 2027, more than twice its previous budget, much of it for a missile shield with weapons in orbit. Four countries have destroyed satellites with missiles. The catalogue lists 652 working American satellites under the military's naming and 202 in China's military observation series.""",
    """<b>Why it matters.</b> The Outer Space Treaty bans nuclear weapons in orbit and military bases on the Moon. It bans little else. Civilian services such as navigation run on military systems and can be degraded for military reasons. And when the same company supplies both the household and the army, its satellites become targets, with the debris from any attack falling on everyone's orbits.""",
    """<b>The reply.</b> Governments say satellites keep the peace by letting each side see what the other is doing, and that defending them is prudent. The first point has history behind it. It does not explain why the rules on weapons in orbit have not been updated since 1967."""],
   [("Novaspace, 24th edition, as reported by Advanced Television", NOVA24), ("Government Executive, April 2026", SFBUD), ("Arms Control Association, December 2021", ASAT), T_OST], ["military", "public"]),
 E("waste", "Waste With No Owner",
   "The charge that the industry dumps its waste in orbit, in the air and on the ground, and pays for none of it.",
   ["""Every industry produces waste. Most are made to pay something toward dealing with it. This one is not.""",
    """<b>The evidence.</b> There are 14,838 tracked pieces of wreckage and dead rocket stages in orbit, 95 per cent of them left by three countries, and an estimated 1.2 million smaller pieces. The European Space Agency says the amount would now grow even with no new launches. On the way down, burned satellites leave metal in the stratosphere, found in about one particle in ten. Pieces that survive have landed on a house in Florida, a farm in Canada, a village in Kenya and a warehouse yard in Poland.""",
    """<b>Why it matters.</b> No treaty requires removal. The one treaty on damage has produced a single payment, in 1981, for half the amount claimed. So the cost of the waste falls on other operators, on the air and on people under the flight paths, most of them in countries that launched nothing.""",
    """<b>The reply.</b> Operators point out that new satellites in low orbit are designed to come down within a few years and that some fleets steer themselves into the ocean. That deals with future satellites in the lowest orbits. It leaves the old wreckage higher up, and it turns the upper air into the disposal site."""],
   [("European Space Agency, Space Environment Statistics", ESASTAT), ("NOAA Chemical Sciences Laboratory, October 2023", NOAA23), ("Wikipedia, Kosmos 954", K954)], ["junk", "fall", "military"]),
 E("unasked", "Decided in One Country, Felt in All",
   "The charge that changes to everyone's sky are approved by one national agency with no duty to anyone else.",
   ["""The sky has no borders. The licences do.""",
    """<b>The evidence.</b> Three-quarters of working satellites are American, licensed by the Federal Communications Commission. That agency exempted its licensing from environmental review in 1986. Congress's auditors found in 2022 that it still applied the exemption to fleets of thousands without recording a reason. A study in Nature in 2025 found that the fleets now proposed would streak about a third of the Hubble telescope's images.""",
    """<b>Why it matters.</b> Astronomers in Chile, navigators in the Pacific and anyone who looks up at night are affected by a decision in which they had no hearing. The United Nations committee that might set a common standard needs all 110 members to agree, including the countries whose companies benefit.""",
    """<b>The reply.</b> The regulator says it considers each application on its merits and accepts comments from anyone. In law that is so. A comment process in one country's capital is a thin substitute for a say."""],
   [T_GAO, ("Borlaff, Marcum and Howell, Nature (3 December 2025)", HUBBLE), ("Secure World Foundation, COPUOS at a turning point", SWF)], ["itu", "night", "treaty"]),
 E("ground", "The Ground Under the Pad",
   "The charge that launch sites were built on land taken from people with no power to refuse.",
   ["""A rocket needs empty land or sea downrange. Around the world the land was emptied first.""",
    """<b>The evidence.</b> France took land from more than 600 people for its site in French Guiana. India moved the Yanadi people off Sriharikota. Brazil removed 312 families of quilombo communities from Alcântara, and in 2025 a human rights court ruled against it. In Texas a rocket company founded a city beside its launch pad and gained the power to close a public beach. In China, boosters fall near villages downrange of inland sites.""",
    """<b>Why it matters.</b> The benefits of a launch go to the satellite's owner, often in another country. The closures, the noise, the falling stages and the lost land stay with the neighbours. As launches go from a few a year to several a week, what was an occasional disturbance becomes a permanent one.""",
    """<b>The reply.</b> Launch sites bring jobs and, in some places, the only skilled employment for hundreds of kilometres. Governments also argue that a national space programme serves everyone. The court in the Alcântara case accepted that a state may build a launch centre. It held that the state could not do so without consulting the people on the land or respecting their title to it."""],
   [("Room: The Space Journal, Space architecture on Earth", DISPLACE), ("Inter-American Court of Human Rights, press release of 13 March 2025", ALCANCT), ("Scientific American, Starbase", STARBASE)], ["ground", "fall"]),
 E("defence", "The Defence",
   "The case the industry and its supporters make, set out as they would make it.",
   ["""A fair reader should hear the other side.""",
    """<b>What satellites give.</b> Weather forecasts that save lives in storms. Navigation for every ship and aircraft. Warning of crop failure and wildfire. Communications after earthquakes, when everything on the ground is down. Internet for villages no cable company would ever reach. These are real, and they reach people in every country.""",
    """<b>What competition did.</b> For decades launch prices fell little under government contractors. A private company cut them several times over with a reusable rocket, and its government customers paid less as a result. Supporters say first-come rules are what made that investment possible: nobody spends billions on a fleet without being sure of a place to put it.""",
    """<b>Where the argument stops.</b> None of this is in dispute in this map. The dispute is about terms: who decides how much of a shared sky is used, who pays for the waste, and who controls a service once everyone depends on it. A service can be valuable and still be supplied on terms that nobody but its owner chose."""],
   [("Space Foundation, The State of the Global Space Economy (July 2026)", SFPDF), ("International Telecommunication Union, Facts and Figures 2025", ITUFF)], ["above", "one", "whole"]),
]
