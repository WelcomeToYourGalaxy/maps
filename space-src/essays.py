# -*- coding: utf-8 -*-
"""Free for All: the reference library. Four essays, each gathering one criticism of space exploration from across the chapters."""
from common import *


def E(id, title, kick, paras, src, flows):
    return {"id": id, "title": title, "kick": kick, "html": "".join("<p>" + " ".join(p.split()) + "</p>" for p in paras), "src": [{"t": t, "u": u} for t, u in src], "flows": flows}


T_OST = ("United Nations Office for Outer Space Affairs, Outer Space Treaty (text)", OSTTEXT)

ESSAYS = [
 E("commons", "A Commons Taken by Arrival",
   "The charge that a place the law says nobody may own is being divided among those who get there first.",
   ["""The Outer Space Treaty forbids any country to take any part of the Moon by claim, by use or by occupation. It does not say what counts as taking by use, and in 1967 nobody could stay long enough for the question to matter.""",
    """<b>The evidence.</b> Seventeen countries joined the 1979 agreement that would have shared the Moon's resources, and none of them can reach it. Four countries have passed laws letting their companies own what they extract. Seventy-nine have signed an American text that allows safety zones around a signatory's equipment. American and Chinese planners have listed overlapping landing regions at the south pole. One company has already sold helium-3 it has yet to collect.""",
    """<b>Why it matters.</b> The useful ground near the Moon's south pole is small. A base there, with a zone around it, keeps others out for as long as it stays. The treaty's promise that exploration is for the benefit of all countries has nothing behind it: no rent, no quota and no place held back for those who arrive later.""",
    """<b>The reply.</b> Supporters say nobody will invest in the Moon without knowing they can keep what they produce, that a safety zone only prevents accidents, and that the Accords are open to any country. Each point can be granted. None of them says who agreed to the arrangement, and the answer is the countries that already had rockets."""],
   [T_OST, ("Chicago Journal of International Law, Who Dares, Wins", RESLAW), ("SpaceNews, NASA and China are eyeing the same landing sites near the lunar south pole", SOUTHPOLE)], ["treaty", "accords", "moon"]),
 E("publicprivate", "Public Money, Private Moon",
   "The charge that taxpayers pay for the return to the Moon and own none of what takes them there.",
   ["""Exploration is presented as private enterprise opening a frontier. The accounts show public contracts at every step.""",
    """<b>The evidence.</b> Governments put 27 billion dollars into exploration in 2024. NASA's inspector priced each launch of the Moon rocket at 4.1 billion dollars, under contracts that paid costs plus a fee. The two Moon landers are expected to cost the public more than 18 billion dollars by 2030, and each belongs to the company that builds it. The two companies that have landed cargo on the Moon were both paid by NASA to do it. The agency is led by a former customer of its largest contractor.""",
    """<b>Why it matters.</b> When the public pays for the design, the test flights and the first orders, it might expect a share of the result. It has none. It will pay again for each trip. In January 2026 the mission to bring Mars rock home was ended, while work on the landers went on.""",
    """<b>The reply.</b> The companies answer that a fixed price shifts the risk of overruns onto them, and NASA's inspector agrees the lander contracts have held their cost far better than the rocket did. The objection is about ownership of what the money built. Price is a separate matter."""],
   [("Novaspace, Prospects for Space Exploration", NOVAEXP), ("NASA Office of Inspector General, IG-22-003", OIG), ("NASA Office of Inspector General, Human Landing System contracts (March 2026)", HLSOIG), ("The Register, 16 January 2026", MSR)], ["beyond", "public"]),
 E("ground", "The Ground Under the Pad",
   "The charge that launch sites were built on land taken from people with no power to refuse, and that the neighbours still carry the costs.",
   ["""A rocket needs empty land or sea downrange. Around the world the land was emptied first.""",
    """<b>The evidence.</b> France took land from more than 600 people for its site in French Guiana. India moved the Yanadi people off Sriharikota. Brazil removed 312 families from Alcântara, and in 2025 a human rights court ruled against it. In Texas the company building the Moon lander founded a city beside its launch pad and gained the power to close a public beach. Two of its test flights broke up over the Caribbean and disrupted hundreds of airline flights. Reuters documented at least 600 unreported injuries among its workers.""",
    """<b>Why it matters.</b> The gains from a launch go to whoever owns the rocket and its cargo. The closures, the noise, the falling wreckage and the lost land stay with the people nearby, who had no vote on the licence.""",
    """<b>The reply.</b> Launch sites bring jobs and, in some places, the only skilled employment for hundreds of kilometres. The court in the Alcântara case accepted that a state may build a launch centre. It held that the state could not do so without consulting the people on the land or respecting their title to it."""],
   [("Room: The Space Journal, Space architecture on Earth", DISPLACE), ("Inter-American Court of Human Rights, press release of 13 March 2025", ALCANCT), ("Scientific American, Starbase", STARBASE), ("National Public Radio on the Reuters investigation, 16 November 2023", INJURY)], ["ground", "starship"]),
 E("unasked", "Decided by Those Who Can Get There",
   "The charge that the rules for other worlds are being settled by a few governments and companies, with everyone else left to sign or stay out.",
   ["""The Moon is the one object every person on Earth can see. Decisions about it are made in very few rooms.""",
    """<b>The evidence.</b> The United Nations committee that could write a rule needs all 110 members to agree and has produced no treaty in forty-seven years. The Artemis Accords were drafted in Washington and are signed one country at a time. A lander carrying human ashes was sent to the Moon over the objection of the Navajo Nation, and NASA said it had no control over a private company's cargo. The terms of service of one company describe Mars as a free planet outside the authority of any government on Earth.""",
    """<b>Why it matters.</b> A country with no rocket can join one of two camps or neither. It cannot change the terms. A community that holds the Moon sacred has no office to object to. Once bases and contracts exist, any later rule will be written around them.""",
    """<b>The reply.</b> Those who go first say rules made in advance by countries with no experience of the place would be worse, and that practice has always come before law at sea and in the air. That is a fair account of how law has grown. It is also how the first arrivals have usually kept what they took."""],
   [("Secure World Foundation, COPUOS at a turning point", SWF), ("NASA, The Artemis Accords", ACCTEXT), ("National Public Radio, 7 January 2024", NAVAJO), ("SpaceNews, 5 December 2020", MARSFREE)], ["treaty", "accords", "moon"]),
]
