# -*- coding: utf-8 -*-
"""The text of the story played on the Wars, Militaries and Weapons map: parts, chapters, slides,
organisations and glossary.

build_story.py reads this file, checks every reference and folds the result into
wars_militaries_weapons.html. Every figure on a slide comes from a source linked at the foot of
that slide. The About text lists what is general knowledge and what could not be confirmed.
"""

TITLE = "Chain of Command"
LEDE = ("How the world's armed forces are organised, from the top down: the rules written for all states, "
        "the alliances, the national governments that command and pay, and the commands, bases and units "
        "that carry out their orders.")

PARTS = [
    {"t": "The Outline", "d": "The five levels of the structure, what they cost, and where the map's layers belong in them."},
    {"t": "The World Level", "d": "The law on starting a war, the soldiers the United Nations borrows, the law on fighting a war, and the treaties on weapons."},
    {"t": "The Alliances", "d": "NATO, the pacts led from Moscow, Beijing and Washington, and the African bodies."},
    {"t": "The National Government", "d": "Who may give the order, who can launch a nuclear weapon, and who pays and is paid."},
    {"t": "Commands, Bases and Units", "d": "How orders reach the field in the three largest spenders, the bases abroad, and the units from the corps down to the soldier."},
    {"t": "The Checks", "d": "What limits the structure at each level, from the top down."},
]


def S(u, t):
    return {"u": u, "t": t}


W = "https://en.wikipedia.org/wiki/"

# ----------------------------------------------------------------------------- sources used more than once
MILEX = S("https://www.sipri.org/publications/2026/sipri-fact-sheets/trends-world-military-expenditure-2025", "SIPRI, Trends in World Military Expenditure, 2025 (April 2026)")
MILEX_PDF = S("https://www.sipri.org/sites/default/files/2026-04/2604_milex_2025.pdf", "SIPRI fact sheet, table of the 15 largest spenders in 2025")
NUKE = S("https://www.sipri.org/media/press-release/2026/increasing-focus-nuclear-weapons-amid-heightened-escalation-risks-new-sipri-yearbook-out-now", "SIPRI Yearbook 2026, world nuclear forces (June 2026)")
NUKE_CH = S("https://www.sipri.org/sites/default/files/YB26%2008%20World%20Nuclear%20Forces.pdf", "SIPRI Yearbook 2026, chapter 8: World nuclear forces")
TOP100 = S("https://www.sipri.org/news/press-release/2026/global-arms-industry-revenues-reach-record-high-85-top-100-arms-companies-report-growth", "SIPRI, Top 100 arms-producing companies, 2025 (December 2026)")
TOP100_FS = S("https://www.sipri.org/node/8071", "SIPRI fact sheet, The SIPRI Top 100 Arms-producing and Military Services Companies, 2025")
ARMS = S("https://www.sipri.org/publications/2026/sipri-fact-sheets/trends-international-arms-transfers-2025", "SIPRI, Trends in International Arms Transfers, 2025 (March 2026)")
ARMS_PDF = S("https://www.sipri.org/sites/default/files/2026-03/fs_2603_at_2025.pdf", "SIPRI fact sheet on arms transfers, 2021 to 2025")
PK_RANK = S("https://peacekeeping.un.org/sites/default/files/02_country_ranking_90_september_2025.pdf", "UN Peacekeeping, uniformed personnel by contributing country, 30 September 2025")
PK_FUND = S("https://peacekeeping.un.org/en/how-we-are-funded", "UN Peacekeeping, How we are funded")
PK_BUDGET = S("https://press.un.org/en/2026/ga12766.doc.htm", "UN General Assembly adopts the 2026/27 peacekeeping budget (2026)")
PK_SIPRI = S("https://www.sipri.org/media/press-release/2026/peacekeeping-peril-amid-plummeting-troop-numbers-and-geopolitical-deadlock-new-sipri-report", "SIPRI, Peacekeeping in peril (2026)")
VETO = S("https://www.scprocedure.org/_files/ugd/54a569_47a3bba0927445feb99941a882152306.pdf", "Security Council Procedure, table of vetoes cast from 1946 to 7 April 2026")
VETO2 = S("https://www.securitycouncilreport.org/un-security-council-working-methods/the-veto.php", "Security Council Report, The Veto")
CHARTER = S(W + "Charter_of_the_United_Nations", "Charter of the United Nations: text and history")
CH7 = S(W + "Chapter_VII_of_the_United_Nations_Charter", "Chapter VII of the United Nations Charter")
ICC125 = S("https://www.icc-cpi.int/news/international-criminal-court-welcomes-decision-hungary-remain-state-party-rome-statute", "International Criminal Court, statement of 1 June 2026")
ICC_AP = S("https://pbs.org/newshour/world/as-trump-squeezes-the-international-criminal-court-more-countries-are-leaving", "Associated Press, more countries are leaving the International Criminal Court (September 2026)")
ICC_HRW = S("https://www.hrw.org/news/2026/07/02/sahel-countries-withdrawal-from-icc-betrays-victims", "Human Rights Watch, Sahel countries' withdrawal from the court (July 2026)")
MINES = S("https://www.armscontrol.org/act/2026-01/news/countries-leave-mine-ban-treaty", "Arms Control Association, Countries Leave Mine Ban Treaty (January 2026)")
NEWSTART = S("https://fas.org/publication/the-expiration-of-new-start/", "Federation of American Scientists, The Expiration of New START (February 2026)")
NEWSTART2 = S("https://www.armscontrol.org/act/2026-03/news/new-start-expires-us-urges-modernized-treaty", "Arms Control Association, New START Expires (March 2026)")
HAGUE = S("https://www.rferl.org/a/nato-summit-takeaways-hague-2025/33454668.html", "RFE/RL, takeaways from NATO's summit in The Hague (June 2025)")
HAGUE2 = S("https://www.osw.waw.pl/en/publikacje/osw-commentary/2025-06-26/nato-summit-hague-trumps-return-and-a-two-component-5-gdp", "Centre for Eastern Studies, NATO summit in The Hague (June 2025)")
AUDIT = S("https://www.militarytimes.com/pentagon/2026/11/17/pentagon-fails-ninth-straight-audit-despite-progress-in-organizing-finances/", "Reuters in Military Times, Pentagon fails ninth straight audit (November 2026)")
UCP = S("https://www.inquirer.com/news/nation-world/pentagon-united-states-military-command-plan-hegseth-20251216.html", "The Washington Post in the Philadelphia Inquirer, plan to merge military commands (December 2025)")
CRS_CMD = S("https://www.everycrsreport.com/files/2026-09-11_IF10542_fd9a8b18065e86235fa3eecb789bda719b0e3948.pdf", "Congressional Research Service, Defense Primer: Commanding US Military Operations (September 2026)")
GAO = S("https://www.gao.gov/products/gao-21-104311", "US Government Accountability Office, Post-Government Employment Restrictions (September 2021)")
QUINCY = S("https://quincyinst.org/research/drawdown-improving-u-s-and-global-security-through-military-base-closures-abroad/", "Vine, Deppen and Bolger, Drawdown (Quincy Institute, September 2021)")
FAS_EU = S("https://fas.org/publication/nato-tactical-nuclear-weapons-exercise-and-base-upgrades/", "Federation of American Scientists, NATO nuclear exercise and base upgrades")
FAS_SHARE = S("https://fas.org/wp-content/uploads/2023/11/Nuclear-weapons-sharing-2023.pdf", "Kristensen and others, Nuclear weapons sharing, 2023 (Nuclear Notebook)")

# ----------------------------------------------------------------------------- kinds of organisation
TYPES = [
    ["un", "United Nations bodies", "The Security Council and the department that runs peacekeeping."],
    ["law", "Courts and treaty bodies", "Courts that hear cases about war, and bodies that watch over a weapons treaty or the laws of war."],
    ["ally", "Alliances and their commands", "Groups of states bound by a defence treaty, and the headquarters that command their forces together."],
    ["gov", "National command", "Heads of state, legislatures, defence ministries and general staffs: where one country's orders start."],
    ["cmd", "Field commands and bases", "Headquarters that run forces in one region of the world, and bases kept abroad."],
    ["ind", "Arms makers", "The companies with the largest sales of weapons and military services."],
    ["watch", "Researchers and auditors", "Institutes and public auditors whose counts this story rests on."],
]


def P(k, n, t, city, c, lat, lng, d, url, top=0, seat=""):
    return {"k": k, "n": n, "t": t, "city": city, "c": c, "lat": lat, "lng": lng, "d": d, "url": url, "top": top, "seat": seat}


PLAYERS = [
    # United Nations
    P("unsc", "United Nations Security Council", "un", "New York", "United States", 40.7489, -73.9680,
      "Fifteen states, five of them permanent: China, France, Russia, the United Kingdom and the United States. It is the only body that can lawfully order the use of force against a state, and each permanent member can block any decision with a single vote.",
      "https://www.un.org/securitycouncil/", 1, "United Nations Headquarters"),
    P("dpo", "UN Department of Peace Operations", "un", "New York", "United States", 40.7500, -73.9672,
      "The office that runs the United Nations' peacekeeping missions. It has no soldiers of its own: every mission is staffed by troops and police lent by member states.",
      "https://peacekeeping.un.org/", 0, "United Nations Headquarters"),
    # courts and treaty bodies
    P("icrc", "International Committee of the Red Cross", "law", "Geneva", "Switzerland", 46.2274, 6.1375,
      "A private Swiss body founded in 1863. The Geneva Conventions give it the task of visiting prisoners of war and reminding warring states of the rules. It reports its findings to the governments concerned in confidence.",
      "https://www.icrc.org/", 0, "its headquarters on Avenue de la Paix"),
    P("icc", "International Criminal Court", "law", "The Hague", "Netherlands", 52.1055, 4.3180,
      "A court that tries individuals for genocide, crimes against humanity, war crimes and aggression. It opened in 2002 and has 125 member states. It has no police and depends on governments to make arrests.",
      "https://www.icc-cpi.int/", 0, "its premises in The Hague"),
    P("icj", "International Court of Justice", "law", "The Hague", "Netherlands", 52.0866, 4.2955,
      "The United Nations' court for disputes between states. It can rule that a state has used force unlawfully, but enforcing a ruling is left to the Security Council.",
      "https://www.icj-cij.org/", 0, "the Peace Palace"),
    P("iaea", "International Atomic Energy Agency", "law", "Vienna", "Austria", 48.2348, 16.4163,
      "The agency whose inspectors check that states without nuclear weapons are not diverting nuclear material to build them, as the Non-Proliferation Treaty requires.",
      "https://www.iaea.org/", 0, "the Vienna International Centre"),
    P("opcw", "Organisation for the Prohibition of Chemical Weapons", "law", "The Hague", "Netherlands", 52.0913, 4.2834,
      "The body that carries out the Chemical Weapons Convention. Its inspectors verified the destruction of the stockpiles that member states declared.",
      "https://www.opcw.org/", 0, "its headquarters in The Hague"),
    # alliances
    P("nato", "North Atlantic Treaty Organization (NATO)", "ally", "Brussels", "Belgium", 50.8794, 4.4263,
      "A defence alliance of 32 states founded in 1949. Its council decides by consensus. Under Article 5 of its treaty, an armed attack on one member is treated as an attack on all.",
      "https://www.nato.int/", 1, "NATO Headquarters"),
    P("shape", "Supreme Headquarters Allied Powers Europe (SHAPE)", "ally", "Casteau, near Mons", "Belgium", 50.5000, 3.9833,
      "The headquarters from which NATO's forces would be commanded in a war. Its commander, the Supreme Allied Commander Europe, has been an American officer since 1951 and also commands the United States' own forces in Europe.",
      "https://shape.nato.int/", 1, "its headquarters at Casteau"),
    P("act", "NATO Allied Command Transformation", "ally", "Norfolk, Virginia", "United States", 36.9280, -76.2990,
      "The second of NATO's two top commands. It plans training, exercises and the equipment the allies should buy so that their forces can work together.",
      "https://www.act.nato.int/", 0, "its headquarters in Norfolk"),
    P("csto", "Collective Security Treaty Organization", "ally", "Moscow", "Russia", 55.7570, 37.6150,
      "A defence pact of six former Soviet states led by Russia: Armenia, Belarus, Kazakhstan, Kyrgyzstan, Russia and Tajikistan. Armenia froze its participation in 2024.",
      W + "Collective_Security_Treaty_Organization", 0, "its secretariat in Moscow"),
    P("sco", "Shanghai Cooperation Organisation", "ally", "Beijing", "China", 39.9390, 116.4470,
      "A grouping of ten states that includes China, Russia, India, Pakistan and Iran. It holds joint exercises and shares intelligence on armed groups. It has no clause obliging its members to defend one another.",
      W + "Shanghai_Cooperation_Organisation", 0, "its secretariat in Beijing"),
    P("aupsc", "African Union Peace and Security Council", "ally", "Addis Ababa", "Ethiopia", 9.0000, 38.7436,
      "Fifteen elected African states that can send African forces into a conflict and suspend a member whose government is overthrown by its army.",
      W + "Peace_and_Security_Council", 0, "African Union Headquarters"),
    # national command
    P("wh", "President of the United States", "gov", "Washington", "United States", 38.8977, -77.0365,
      "Commander in chief of the United States' armed forces, and the only person who can order the use of its nuclear weapons.",
      "https://www.whitehouse.gov/", 1, "the White House"),
    P("congress", "United States Congress", "gov", "Washington", "United States", 38.8899, -77.0091,
      "The legislature that votes the military budget and holds the power to declare war. It last declared war in 1942.",
      "https://www.congress.gov/", 0, "the Capitol"),
    P("pentagon", "United States Department of Defense", "gov", "Arlington, Virginia", "United States", 38.8719, -77.0563,
      "The ministry that runs the United States' armed forces, with the largest military budget in the world: 954 billion dollars in 2025 by SIPRI's count. Since an executive order of September 2025 the administration calls it the Department of War.",
      "https://www.war.gov/", 1, "the Pentagon"),
    P("kremlin", "President of Russia", "gov", "Moscow", "Russia", 55.7520, 37.6175,
      "Supreme Commander-in-Chief of Russia's armed forces and holder of one of the three briefcases through which a Russian nuclear launch is authorised.",
      "http://en.kremlin.ru/", 1, "the Moscow Kremlin"),
    P("rugs", "Russian Ministry of Defence and General Staff", "gov", "Moscow", "Russia", 55.7275, 37.5890,
      "The ministry and the body of senior officers that plan and direct Russia's operations. Orders pass from the General Staff to five military districts and the fleets.",
      W + "General_Staff_of_the_Armed_Forces_of_the_Russian_Federation", 0, "the ministry's building on Frunzenskaya Embankment"),
    P("cmc", "Central Military Commission of China", "gov", "Beijing", "China", 39.9087, 116.3260,
      "The body that commands the People's Liberation Army. It is an organ of the Chinese Communist Party, and its chairman since 2012 has been the party's leader, Xi Jinping.",
      W + "Central_Military_Commission_(China)", 1, "the August 1st Building"),
    P("ukmod", "United Kingdom Ministry of Defence", "gov", "London", "United Kingdom", 51.5040, -0.1250,
      "The ministry that directs Britain's forces. Britain's nuclear weapons are carried on four submarines and can be fired only on the Prime Minister's order.",
      "https://www.gov.uk/government/organisations/ministry-of-defence", 0, "its Main Building in Whitehall"),
    P("elysee", "President of France", "gov", "Paris", "France", 48.8704, 2.3167,
      "Head of France's armed forces and the only person who can order the use of France's nuclear weapons.",
      "https://www.elysee.fr/", 0, "the Élysée Palace"),
    P("inmod", "Ministry of Defence of India", "gov", "New Delhi", "India", 28.6139, 77.2060,
      "The civilian ministry over India's forces, the fifth largest military spender in 2025. A single senior officer, the Chief of Defence Staff, has advised it on all three services since the post was created in 2019.",
      "https://mod.gov.in/", 0, "South Block"),
    P("pkghq", "General Headquarters of the Pakistan Army", "gov", "Rawalpindi", "Pakistan", 33.5950, 73.0480,
      "The headquarters of an army that has taken power from elected governments three times, in 1958, 1977 and 1999.",
      W + "General_Headquarters_(Pakistan_Army)", 0, "its headquarters in Rawalpindi"),
    P("mmr", "Office of the Commander-in-Chief of Myanmar's armed forces", "gov", "Naypyidaw", "Myanmar", 19.7475, 96.1150,
      "The command of an army that wrote itself a quarter of the seats in parliament in the 2008 constitution and removed the elected government on 1 February 2021.",
      W + "Tatmadaw", 0, "the capital, Naypyidaw"),
    # field commands and bases
    P("indopacom", "United States Indo-Pacific Command", "cmd", "Camp H. M. Smith, Hawaii", "United States", 21.3880, -157.9070,
      "The headquarters that commands United States forces across the Pacific and Indian Oceans, including those stationed in Japan and South Korea.",
      "https://www.pacom.mil/", 0, "Camp H. M. Smith"),
    P("centcom", "United States Central Command", "cmd", "Tampa, Florida", "United States", 27.8490, -82.5030,
      "The headquarters that commands United States forces in the Middle East and Central Asia. It is run from an air base in Florida.",
      "https://www.centcom.mil/", 0, "MacDill Air Force Base"),
    P("eucom", "United States European Command", "cmd", "Stuttgart", "Germany", 48.7360, 9.0810,
      "The headquarters that commands United States forces in Europe. Its commander is also NATO's Supreme Allied Commander Europe.",
      "https://www.eucom.mil/", 0, "Patch Barracks"),
    P("stratcom", "United States Strategic Command", "cmd", "near Omaha, Nebraska", "United States", 41.1190, -95.9120,
      "The headquarters that would carry out a presidential order to use nuclear weapons.",
      "https://www.stratcom.mil/", 0, "Offutt Air Force Base"),
    P("lemonnier", "Camp Lemonnier", "cmd", "Djibouti City", "Djibouti", 11.5440, 43.1490,
      "The United States' one permanent base in Africa, beside Djibouti's international airport.",
      W + "Camp_Lemonnier", 0, "the base beside Djibouti's airport"),
    P("plabase", "Chinese People's Liberation Army Support Base", "cmd", "Djibouti", "Djibouti", 11.5910, 43.0630,
      "China's first military base abroad, opened on 1 August 2017, a few kilometres from the American one.",
      W + "People%27s_Liberation_Army_Support_Base_in_Djibouti", 0, "the base at Doraleh"),
    P("ramstein", "Ramstein Air Base", "cmd", "Ramstein-Miesenbach", "Germany", 49.4369, 7.6003,
      "The headquarters of the United States Air Force in Europe and the main American air hub on the continent.",
      "https://www.ramstein.af.mil/", 0, "the air base"),
    # arms makers
    P("lockheed", "Lockheed Martin", "ind", "Bethesda, Maryland", "United States", 39.0300, -77.1370,
      "The company with the largest arms sales in the world: 68.3 billion dollars in 2025 by SIPRI's count. It builds the F-35 fighter aircraft.",
      "https://www.lockheedmartin.com/", 1, "its head office"),
    P("rtx", "RTX", "ind", "Arlington, Virginia", "United States", 38.8950, -77.0700,
      "Second in SIPRI's ranking for 2025. Formerly Raytheon Technologies; it makes missiles, radars and aircraft engines.",
      "https://www.rtx.com/", 0, "its head office"),
    P("rostec", "Rostec", "ind", "Moscow", "Russia", 55.7300, 37.5700,
      "A holding company owned by the Russian state that groups most of Russia's arms makers. Third in SIPRI's ranking for 2025, with arms sales of 40.3 billion dollars.",
      W + "Rostec", 0, "its head office"),
    P("bae", "BAE Systems", "ind", "London", "United Kingdom", 51.5060, -0.1330,
      "Britain's largest arms maker and the fourth largest in the world in 2025, with arms sales of 37.7 billion dollars.",
      "https://www.baesystems.com/", 0, "its head office"),
    P("northrop", "Northrop Grumman", "ind", "Falls Church, Virginia", "United States", 38.8600, -77.2260,
      "Fifth in SIPRI's ranking for 2025. It builds the B-21 bomber and the United States' next land-based nuclear missile.",
      "https://www.northropgrumman.com/", 0, "its head office"),
    P("gd", "General Dynamics", "ind", "Reston, Virginia", "United States", 38.9580, -77.3580,
      "Sixth in SIPRI's ranking for 2025, with arms sales of 36.6 billion dollars. It builds submarines and armoured vehicles.",
      "https://www.gd.com/", 0, "its head office"),
    P("boeing", "Boeing", "ind", "Arlington, Virginia", "United States", 38.8560, -77.0500,
      "Seventh in SIPRI's ranking for 2025, with arms sales of 34.2 billion dollars, alongside its airliner business.",
      "https://www.boeing.com/", 0, "its head office"),
    P("avic", "Aviation Industry Corporation of China (AVIC)", "ind", "Beijing", "China", 39.9500, 116.4500,
      "A Chinese state-owned group that builds China's military aircraft. Eighth in SIPRI's ranking for 2025, with arms sales of 21.3 billion dollars.",
      W + "Aviation_Industry_Corporation_of_China", 0, "its head office"),
    # researchers and auditors
    P("sipri", "Stockholm International Peace Research Institute (SIPRI)", "watch", "Solna, Stockholm", "Sweden", 59.3620, 18.0060,
      "An independent institute founded in 1966. Its yearly counts of military spending, arms sales, arms transfers and nuclear warheads are the figures most often quoted, and the ones this story uses.",
      "https://www.sipri.org/", 0, "its offices in Solna"),
    P("fas", "Federation of American Scientists", "watch", "Washington", "United States", 38.9050, -77.0400,
      "The body whose Nuclear Notebook estimates how many nuclear warheads each state holds and where they are stored. The map's storage layer is drawn from it.",
      "https://fas.org/", 0, "its offices in Washington"),
    P("gao", "United States Government Accountability Office", "watch", "Washington", "United States", 38.8990, -77.0170,
      "The auditor that works for the United States Congress. Its 2021 report counted the former defence officials working for the largest contractors.",
      "https://www.gao.gov/", 0, "its headquarters"),
    P("dodig", "Inspector General of the United States Department of Defense", "watch", "Alexandria, Virginia", "United States", 38.8280, -77.1170,
      "The department's own auditor. It has been unable to give an opinion on the department's accounts in each of the nine years it has audited them in full.",
      "https://www.dodig.mil/", 0, "the Mark Center"),
]

NATO32 = "ALB BEL BGR CAN HRV CZE DNK EST FIN FRA DEU GRC HUN ISL ITA LVA LTU LUX MNE NLD MKD NOR POL PRT ROU SVK SVN ESP SWE TUR GBR USA".split()
P5 = ["USA", "RUS", "CHN", "FRA", "GBR"]
NINE = ["USA", "RUS", "CHN", "FRA", "GBR", "IND", "PAK", "ISR", "PRK"]

NY = [-73.968, 40.749]
GENEVA = [6.14, 46.22]
HAGUE_LL = [4.31, 52.09]
WASH = [-77.04, 38.90]
MOSCOW = [37.62, 55.75]
BEIJING = [116.40, 39.91]
BRUSSELS = [4.43, 50.88]


def step(cap, t, y, p, ll, z, m, src, add=None, pins=None, arcs=None, pl=None, rows=None, top=False):
    return {"cap": cap, "t": t, "y": y, "p": p, "ll": ll, "z": z, "m": m, "src": src, "add": add or [], "pins": pins or [],
            "arcs": arcs or [], "pl": pl or [], "rows": rows or [], "top": top}


WORLD = [12, 22]

FLOWS = [
    # ============================================================================================ PART 0: the outline
    {"id": "whole", "part": 0, "title": "The Structure From the Top",
     "sum": "The world's armed forces cost 2.89 trillion dollars in 2025, the most ever recorded, and they are organised in five levels. At the top are rules agreed by nearly every state, beginning with the United Nations Charter. Below them are the alliances, of which NATO is the largest. Then come the national governments, which own the weapons and pay for them, followed by the commands and bases that carry out their orders and the units of soldiers at the bottom. The story takes the levels in that order. Each chapter opens with a page like this one, and words with a dotted underline are explained when the pointer rests on them.",
     "rec": "The structure has five levels: the world's rules, the alliances, the national governments, their commands and bases, and the units.",
     "src": [MILEX],
     "steps": [
         step("Five Levels of Command",
              "The United Nations Charter, signed in 1945, bans states from using force against one another except in self-defence or with the approval of the Security Council. The Council can authorise a war but has no army of its own. One level down, alliances commit states to fight together. NATO binds 32 of them under a headquarters in Belgium led by an American general. The third level is the national government: a president or prime minister commands, a legislature votes the money and a defence ministry spends it. The government's orders go to the fourth level, the regional commands and the bases they operate from. At the fifth are the units, from corps of up to 50,000 troops down to squads of about ten. The soldiers, weapons and budgets all belong to the national governments, so the rules and alliances above them work only as far as those governments cooperate.",
              "Today", "The whole world", WORLD, 1.2,
              "The eight bodies that carry the most weight in this story, each at its seat.",
              [CHARTER, CRS_CMD, S(W + "NATO", "NATO"), S(W + "Military_organization", "Military organization: units and their sizes")], top=True),
         step("What It Costs",
              "Governments spent 2.89 trillion dollars on their armed forces in 2025, according to the Stockholm International Peace Research Institute (SIPRI), which compiles the most widely quoted figures. It was the eleventh annual increase in a row and works out at 352 dollars for every person alive. Five countries accounted for 58 per cent of the total. The United States spent 954 billion dollars, about a third of it, followed by China with an estimated 336 billion, Russia with an estimated 190 billion, Germany with 114 billion and India with 92 billion. The 32 members of NATO together spent 1.58 trillion, or 55 per cent. Nuclear weapons are concentrated in even fewer hands: the United States and Russia hold about 86 per cent of all warheads.",
              "2025", "The whole world", WORLD, 1.2,
              "Each country is shaded by what it spends, darker for more. The five largest spenders are outlined.",
              [MILEX, MILEX_PDF, NUKE_CH], add=["USA", "CHN", "RUS", "DEU", "IND"], rows=["spend_usd"], pl=["sipri", "pentagon", "inmod"]),
         step("Where the Map's Layers Fit",
              "The layers in the map's left-hand panel follow the same structure. Alliance memberships, listed under Forces and alliances, belong to the second level. The third level appears under Armies and military spending, which shades each country by its budget and the size of its forces, and in the count of warheads each state holds under Nuclear weapons. The fourth and fifth levels are the bases, airfields, ports and firing ranges, along with the warships and military units shown at their headquarters. Three other groups record what those forces do: the wars being fought now, individual clashes and attacks, and the people who have been displaced. The story switches some of these layers on as it goes and names each one beneath the slide.",
              "Today", "The whole world", WORLD, 1.2,
              "Each dot is one base in use, from Wikidata and OpenStreetMap.",
              [S("https://welcometoyourgalaxy.github.io/maps/wars_militaries_weapons.html", "This map: About this map and its sources")],
              rows=["k_bases", "k_air", "k_naval"]),
     ]},
    # ============================================================================================ PART 1: the world level
    {"id": "charter", "part": 1, "title": "The Law on Going to War",
     "sum": "The United Nations Charter, signed in June 1945, made it illegal for one state to attack another. An earlier treaty, the Kellogg-Briand Pact of 1928, had renounced war but created no body to enforce the promise. The Charter gave that job to the Security Council, where five countries hold permanent seats and can veto any decision. It now binds 193 states. This chapter covers the ban on force, the veto that limits it, and the United Nations army that was planned in 1945 and never formed.",
     "rec": "The Charter bans the use of force except in self-defence or with the Security Council's approval, which any of five permanent members can veto.",
     "src": [CHARTER, CH7, S(W + "Kellogg%E2%80%93Briand_Pact", "Kellogg-Briand Pact")],
     "steps": [
         step("A Ban With Two Exceptions",
              "Article 2(4) of the Charter requires every member state to refrain from the threat or use of force against another. The document allows two exceptions. Under Article 51, a state that suffers an armed attack may defend itself, alone or with allies. Under Chapter VII, the Security Council may find that a situation threatens peace and authorise force, as it did in 1990 after Iraq invaded Kuwait. Governments that go to war usually claim one of the two. The United States and Britain argued that earlier Council resolutions covered their invasion of Iraq in 2003, and Russia described its invasion of Ukraine in 2022 as collective self-defence. The Charter leaves the judgement on such claims to the Security Council, where all three governments hold a veto.",
              "1945", "New York", [-73.97, 40.75], 3.2, "",
              [CHARTER, CH7, S(W + "Use_of_force_in_international_law", "Use of force in international law")], pl=["unsc"]),
         step("The Veto",
              "Five of the Security Council's fifteen members are permanent: China, France, Russia, the United Kingdom and the United States. The other ten are elected for two-year terms. A decision needs nine votes and fails if any permanent member votes against it. Members cast 320 vetoes between 1946 and 7 April 2026, according to the Security Council Procedure project, 156 of them by the Soviet Union and later Russia and 94 by the United States. Since 1990 Russia has cast 42, the United States 27 and China 19, while Britain and France have cast none. The Council therefore cannot act against any of the five, or against a government that one of them protects. The same five are the only states allowed nuclear weapons under the Non-Proliferation Treaty, and four of them were among the five largest arms exporters from 2021 to 2025.",
              "1946–2026", "The five permanent members", WORLD, 1.2,
              "The five permanent members are outlined.",
              [VETO, VETO2, ARMS], add=P5, pl=["unsc"]),
         step("The Army That Was Never Formed",
              "The Charter was written on the assumption that the Security Council would have troops. Article 43 calls on members to sign agreements placing forces at its disposal, and Article 47 creates a Military Staff Committee, made up of the chiefs of staff of the five permanent members, to direct them. No such agreement was ever signed. The Soviet Union and the United States could not agree on the size or location of a shared force, and the Cold War ended the attempt. The committee still meets but has no forces to direct. When the Council authorises military action, it has to ask governments to supply the troops. The coalition that drove Iraq out of Kuwait in 1991 fought with the Council's approval and under American command.",
              "1945–today", "New York and Kuwait", [-13, 34], 1.9,
              "The dashed line runs from the Security Council to Kuwait, the subject of its 1990 decision to authorise force.",
              [S(W + "Military_Staff_Committee", "Military Staff Committee"), CH7], add=["KWT"], pl=["unsc"], arcs=[[NY, [47.98, 29.37]]]),
     ]},
    {"id": "peace", "part": 1, "title": "The United Nations' Borrowed Troops",
     "sum": "The United Nations had 60,566 peacekeepers in the field at the end of September 2025, all of them soldiers and police lent by member states. They wear the organisation's blue helmets with their own national uniforms, and their governments can call them home. The Charter does not mention peacekeeping. The practice began in 1948 with a small group of military observers and expanded in 1956, when lightly armed troops were placed between two sides that had agreed to stop fighting. Poorer countries supply most of the soldiers and richer ones most of the money, and both have been falling.",
     "rec": "The United Nations borrows its peacekeepers from member states, and the number it can field has been falling.",
     "src": [PK_FUND, PK_SIPRI],
     "steps": [
         step("Who Sends Troops and Who Pays",
              "Nepal was the largest contributor in September 2025, with 6,031 soldiers and police on United Nations missions. Bangladesh, India and Rwanda are regularly among the others near the top of the list. The costs are divided by a separate formula. Every member state is assessed a share of the peacekeeping budget, and the five permanent members of the Security Council pay a surcharge. The United States was assessed 26.95 per cent for 2024 and 2025, China 18.69 per cent and Japan 8.03 per cent. The United Nations reimburses the lending governments about 1,428 dollars a month for each soldier. Those governments set the soldiers' pay themselves, and where military wages are low they can keep the difference. The Security Council decides where peacekeepers are sent, and none of the four contributors named here has a permanent seat on it.",
              "2025", "South Asia and New York", WORLD, 1.2,
              "Outlined: Nepal, Bangladesh, India and Rwanda, which supply troops, and the United States, China and Japan, the three largest payers.",
              [PK_RANK, PK_FUND, S("https://www.asianews.it/news-en/Peacekeeping-missions:-Asians-lead-in-terms-of-soldiers-61702.html", "AsiaNews, peacekeeping contributions by country (October 2024)")],
              add=["NPL", "BGD", "IND", "RWA", "USA", "CHN", "JPN"], pl=["dpo"]),
         step("A Shrinking Force",
              "More than 100,000 uniformed peacekeepers were deployed at the peak in the middle of the last decade. Unpaid dues have added to the decline since then. By July 2025 missions were short of 2 billion dollars, more than 35 per cent of their 5.6 billion dollar budget, because member states had not paid their shares, SIPRI reported, and several missions cut their numbers as a result. The General Assembly approved 5.4 billion dollars for the year to June 2026 and 5.1 billion for the year after. The Security Council has not sent a new peacekeeping mission to a country without one since 2014, and disagreements among its permanent members have made approval harder to obtain. The peacekeeping budget is less than one five-hundredth of what governments spend on their own armed forces.",
              "2014–2027", "New York", [-73.97, 40.75], 3.2, "",
              [PK_SIPRI, PK_BUDGET, MILEX], pl=["unsc", "dpo"]),
     ]},
    {"id": "conduct", "part": 1, "title": "The Law on How War Is Fought",
     "sum": "Once a war has started, a separate body of law governs how it is fought, and it binds both sides whether or not the war itself is legal. Its core is the four Geneva Conventions of 1949, which all 196 states have joined. They forbid attacks on civilians, the killing of prisoners and torture. Two courts in The Hague hear cases arising from war, one against individuals and one between states. Neither has any police, and several of the largest military powers have stayed out of the first.",
     "rec": "The Geneva Conventions bind every state, but the courts in The Hague depend on governments to carry out their rulings.",
     "src": [S(W + "Geneva_Conventions", "Geneva Conventions"), S(W + "International_humanitarian_law", "International humanitarian law")],
     "steps": [
         step("The Geneva Conventions",
              "The conventions protect people who are not fighting or can no longer fight: wounded soldiers, shipwrecked sailors, prisoners of war and civilians. Protocols added in 1977 set out the rule of distinction, which requires an attacker to aim only at military targets and forbids strikes expected to cause civilian harm that is excessive beside the military gain. Each state undertakes to teach the rules to its forces and to prosecute its own soldiers who break them. The conventions also give a role to one outside body, the International Committee of the Red Cross in Geneva. Its delegates visit prisoners of war and report what they find to the governments concerned in private, so that they will be allowed to return. The committee has no power to punish anyone.",
              "1949–today", "Geneva", GENEVA, 4.2, "",
              [S(W + "Geneva_Conventions", "Geneva Conventions"), S("https://www.icrc.org/en/law-and-policy/geneva-conventions-and-their-commentaries", "ICRC, The Geneva Conventions and their Commentaries")], pl=["icrc"]),
         step("The International Criminal Court",
              "The International Criminal Court, which opened in The Hague in 2002, tries individuals for genocide, crimes against humanity, war crimes and aggression when national courts cannot or will not. It had 125 member states in June 2026. The United States, Russia, China, India and Israel do not belong. The court has no police and relies on member states to make arrests. It issued a warrant for President Vladimir Putin of Russia in March 2023 and for Prime Minister Benjamin Netanyahu of Israel in November 2024, and neither has been arrested. Niger, Burkina Faso and Mali, all under military rule, gave notice of withdrawal in June 2026, and Venezuela and Chad followed. The United States has imposed sanctions on members of the court's staff.",
              "2002–2026", "The Hague", WORLD, 1.2,
              "Five large military powers that are not members of the court are outlined.",
              [ICC125, ICC_HRW, ICC_AP], add=["USA", "RUS", "CHN", "IND", "ISR"], pl=["icc"]),
         step("The International Court of Justice",
              "Disputes between states go to a second court in The Hague, the International Court of Justice, which can rule that a government has used force illegally. In 1984 Nicaragua sued the United States there for arming rebels against its government and laying mines in its harbours. Washington said it would not accept the court's authority in the case. The court ruled for Nicaragua in 1986 and ordered the United States to stop and to pay compensation. The Charter allows the Security Council to enforce the court's judgments. When a resolution calling for compliance came to a vote that year, the United States vetoed it. No compensation was paid.",
              "1984–1986", "The Hague, Managua and New York", [-42, 32], 2.2,
              "The dashed lines follow the case from Nicaragua to the court in The Hague, and from there to the Security Council in New York.",
              [S(W + "Nicaragua_v._United_States", "Nicaragua v. United States (1986)")],
              add=["NIC", "USA"], pl=["icj", "unsc"], arcs=[[[-86.25, 12.13], [4.30, 52.09]], [[4.30, 52.09], NY]]),
     ]},
    {"id": "weapons", "part": 1, "title": "The Weapons Treaties",
     "sum": "No general law prevents a state from owning weapons. Separate treaties cover nuclear, chemical and biological arms, landmines and the arms trade, and each binds only the governments that join it. A member can usually leave after giving notice, as five European countries did with the landmine ban in 2025 and 2026. The United States, Russia and China remain outside that ban, and no nuclear-armed state has joined the treaty that would outlaw nuclear weapons. The last agreement limiting American and Russian long-range warheads expired in February 2026.",
     "rec": "Weapons treaties bind only the states that join them, and the last limit on American and Russian long-range warheads expired in February 2026.",
     "src": [S(W + "Arms_control", "Arms control")],
     "steps": [
         step("The Non-Proliferation Treaty",
              "The Treaty on the Non-Proliferation of Nuclear Weapons, in force since 1970, sorts its members into two classes. Countries that had exploded a nuclear device before 1967 may keep their weapons: the United States, Russia, the United Kingdom, France and China. All other members promise never to acquire one and accept inspections by the International Atomic Energy Agency in Vienna. In return the five agreed, in Article VI, to negotiate in good faith towards disarmament. India, Pakistan and Israel never joined, and all three built weapons. North Korea joined, announced its withdrawal in 2003 and carried out its first test in 2006. A separate treaty banning nuclear weapons altogether took effect in 2021, and none of the nine countries that have them has joined it.",
              "1970–2021", "The nine nuclear-armed states", WORLD, 1.2,
              "The nine countries with nuclear weapons are outlined.",
              [S(W + "Treaty_on_the_Non-Proliferation_of_Nuclear_Weapons", "Treaty on the Non-Proliferation of Nuclear Weapons"), S(W + "Treaty_on_the_Prohibition_of_Nuclear_Weapons", "Treaty on the Prohibition of Nuclear Weapons")],
              add=NINE, pl=["iaea"]),
         step("Chemical Weapons, Germs and Landmines",
              "The Chemical Weapons Convention of 1997 has the widest reach of the bans, with 193 members and an inspectorate in The Hague that verified the destruction of declared stockpiles. The United States destroyed the last of its own in 2023. The Biological Weapons Convention of 1975 bans germ weapons but has no inspectors. The Ottawa Convention of 1997 bans landmines that explode under a person's foot. The United States, Russia, China, India and Pakistan never joined it. Estonia, Latvia and Lithuania left in December 2025 and Finland and Poland in early 2026, the first countries to do so, and all five cited the threat from Russia. The Arms Trade Treaty of 2014 asks members not to sell arms that would be used for war crimes. Russia never signed it, and the United States, which had signed, said in 2019 that it would not ratify.",
              "1975–2026", "The Baltic Sea", [18, 56], 3.4,
              "The five countries that left the landmine ban are outlined.",
              [MINES, S(W + "Chemical_Weapons_Convention", "Chemical Weapons Convention"), S(W + "Biological_Weapons_Convention", "Biological Weapons Convention"), S(W + "Arms_Trade_Treaty", "Arms Trade Treaty")],
              add=["EST", "LVA", "LTU", "FIN", "POL"], pl=["opcw"]),
         step("The End of New START",
              "The treaty that capped the two largest nuclear arsenals expired on 5 February 2026. New START, signed by the United States and Russia in 2010, limited each side to 1,550 warheads deployed on long-range missiles and bombers and to 700 of those missiles and bombers. It also allowed each to inspect the other's bases. Russia suspended its participation in 2023. Moscow offered to observe the limits for another year if Washington did the same, but no agreement was announced, and a State Department official said on 17 February that he knew of none. The first treaty limits on the two arsenals date from 1972. For the first time in more than fifty years, none restricts how many long-range nuclear weapons either country may deploy.",
              "1972–2026", "Washington and Moscow", [-18, 46], 2.0,
              "Countries are shaded by the number of warheads they hold, and the dots are storage sites. The dashed line joins the two parties to the treaty.",
              [NEWSTART, NEWSTART2, S("https://www.globalsecurity.org/wmd/library/news/usa/2026/usa-260217-rferl01.htm", "RFE/RL, State Department: no agreement on the expired treaty (17 February 2026)")],
              rows=["warheads", "storage"], arcs=[[WASH, MOSCOW]], pl=["fas"]),
     ]},
    # ============================================================================================ PART 2: the alliances
    {"id": "nato", "part": 2, "title": "NATO",
     "sum": "An alliance is a treaty in which states promise to fight for one another. The largest is the North Atlantic Treaty Organization, founded by twelve countries in 1949 to deter the Soviet Union. It now has 32 members, which accounted for 55 per cent of the world's military spending in 2025. Unlike the United Nations, it has a permanent military headquarters, shared war plans and forces that train together every year. The officer who would command those forces in a war has always been an American.",
     "rec": "NATO's 32 members promise to treat an attack on one as an attack on all, and an American general holds the top command.",
     "src": [S(W + "NATO", "NATO"), S(W + "North_Atlantic_Treaty", "North Atlantic Treaty")],
     "steps": [
         step("Article 5",
              "Article 5 of the North Atlantic Treaty says that an armed attack on one member in Europe or North America shall be considered an attack on them all. Each government then takes the action it deems necessary, which may include armed force, so the treaty leaves every member to decide what it will send. The article has been invoked once, on behalf of the United States after the attacks of 11 September 2001. Decisions are made by the North Atlantic Council in Brussels, where each member has one seat and nothing passes unless all agree. NATO has almost no forces of its own. Soldiers, ships and aircraft belong to the member states, which place them under NATO command for a particular operation or exercise.",
              "1949–today", "North America and Europe", [-32, 50], 2.0,
              "NATO's 32 members are outlined.",
              [S(W + "North_Atlantic_Treaty", "North Atlantic Treaty: text and history"), HAGUE], add=NATO32, pl=["nato"]),
         step("The Commanders",
              "The council directs two commands. Allied Command Operations, based at Casteau in Belgium in a headquarters known as SHAPE, would lead NATO's forces in a war. Allied Command Transformation, in Norfolk, Virginia, handles training and planning. The head of SHAPE, the Supreme Allied Commander Europe, has been an American officer since Dwight Eisenhower took the post in 1951. The council approved the latest, General Alexus Grynkewich of the United States Air Force, in June 2025. The same officer commands American forces in Europe from Stuttgart, so in a European war the troops of 31 other countries would serve under a general who also answers to the American president. The civilian secretary general, who chairs the council, has by custom been a European.",
              "1951–today", "Belgium, Germany and Virginia", [-34, 44], 2.4,
              "The dashed lines run from NATO Headquarters to its two commands, and from SHAPE to the commander's second post in Stuttgart.",
              [S(W + "Supreme_Allied_Commander_Europe", "Supreme Allied Commander Europe"), HAGUE2],
              pl=["nato", "shape", "act", "eucom"], arcs=[[BRUSSELS, [3.98, 50.50]], [BRUSSELS, [-76.30, 36.93]], [[3.98, 50.50], [9.08, 48.74]]]),
         step("The 5 Per Cent Target",
              "NATO's members agreed at a summit in The Hague in June 2025 to raise military and related spending to 5 per cent of each economy by 2035, up from the 2 per cent target set in 2014. The United States had pressed for the increase. The new figure covers 3.5 per cent for armed forces and 1.5 per cent for related items such as roads, ports and protection against cyber attack. Spain said it could not meet it. NATO's shared budget is small and pays for its headquarters and staff, so nearly all the money is spent by the national governments. Together they spent 1.58 trillion dollars in 2025, of which the 29 European members accounted for 559 billion. The United States supplied 58 per cent of the arms that those European members imported between 2021 and 2025, according to SIPRI.",
              "2014–2035", "NATO's members", [-32, 50], 2.0,
              "Each country is shaded by its military spending as a share of its economy. NATO's members are outlined.",
              [HAGUE, HAGUE2, MILEX, S("https://www.dn.pt/internacional/europa-tornou-se-no-maior-importador-de-armas-do-mundo-eua-continuam-a-dominar-exportaes", "Diário de Notícias on SIPRI's arms transfers data (March 2026)")],
              add=NATO32, rows=["spend_gdp"], pl=["nato"]),
     ]},
    {"id": "blocs", "part": 2, "title": "The Other Pacts",
     "sum": "NATO is unusual in having a joint command that operates in peacetime, and most other security ties are looser. Russia leads a six-country defence pact that has sent troops abroad once. China's main security grouping has ten members and no obligation to defend one another. The United States deals with its allies in Asia through a separate treaty with each. African states have set up a council that can send soldiers into a conflict or suspend a member after a coup.",
     "rec": "Outside NATO, Russia leads a six-country pact, the United States holds separate treaties with its Pacific allies, and the African Union can send forces of its own.",
     "src": [S(W + "Military_alliance", "Military alliance")],
     "steps": [
         step("The Pacts Led by Moscow and Beijing",
              "Russia's counterpart to NATO is the Collective Security Treaty Organization, whose six members are Armenia, Belarus, Kazakhstan, Kyrgyzstan, Russia and Tajikistan. Its treaty contains a mutual defence clause. It has sent troops once, to Kazakhstan in January 2022 during protests against the government there. Armenia asked for help against Azerbaijan later that year and received none, and it froze its participation in 2024. The Shanghai Cooperation Organisation, based in Beijing, is larger and asks less of its members. The ten, among them China, Russia, India, Pakistan and Iran, hold joint exercises and share intelligence on armed groups but have made no promise to defend one another. India and Pakistan fought each other in May 2025 while both belonged to it. China's one formal defence treaty, with North Korea, dates from 1961.",
              "1961–2025", "Eurasia", [75, 46], 2.2,
              "The six members of the Collective Security Treaty Organization are outlined.",
              [S(W + "Collective_Security_Treaty_Organization", "Collective Security Treaty Organization"), S(W + "Shanghai_Cooperation_Organisation", "Shanghai Cooperation Organisation"), S(W + "Sino-North_Korean_Mutual_Aid_and_Cooperation_Friendship_Treaty", "China and North Korea's treaty of 1961")],
              add=["RUS", "BLR", "KAZ", "KGZ", "TJK", "ARM"], pl=["csto", "sco"]),
         step("America's Treaties in the Pacific",
              "The United States has no equivalent of NATO in Asia. It has separate defence treaties with the Philippines and Australia, both signed in 1951, with South Korea, signed in 1953, and with Japan, in its present form since 1960. No joint treaty binds those four allies to defend one another. American forces across the region answer to Indo-Pacific Command in Hawaii. The ties with South Korea go further, and in a war its troops would come under a joint command led by an American general. Under AUKUS, an agreement announced in 2021, the United States and Britain are helping Australia to acquire nuclear-powered submarines. Australia is to buy American boats first and later build its own to a British design.",
              "1951–2021", "The Pacific", WORLD, 1.2,
              "The dots are US Navy ships at sea, from the weekly tracker of USNI News. Japan, South Korea, the Philippines and Australia are outlined.",
              [S(W + "United_States_Indo-Pacific_Command", "United States Indo-Pacific Command"), S(W + "ROK/US_Combined_Forces_Command", "The combined command in South Korea"), S(W + "AUKUS", "AUKUS")],
              add=["JPN", "KOR", "PHL", "AUS"], rows=["usni"], pl=["indopacom"]),
         step("The African Union and the Sahel",
              "The African Union's Peace and Security Council, set up in 2004, has fifteen elected members and can send African troops into a conflict, as it did in Somalia from 2007. It can also suspend a member whose army seizes power. Mali, Guinea, Sudan, Burkina Faso, Niger and Gabon were all suspended after coups between 2020 and 2023, and none of the ousted governments was restored. Mali, Burkina Faso and Niger then formed a pact of their own, signing a mutual defence charter in September 2023 as the Alliance of Sahel States. They expelled French troops and brought in Russian ones, and in June 2026 they gave notice that they would leave the International Criminal Court.",
              "2004–2026", "West and Central Africa", [16, 10], 2.8,
              "The six countries whose armies took power between 2020 and 2023 are outlined.",
              [S(W + "Peace_and_Security_Council", "Peace and Security Council of the African Union"), S(W + "Coup_Belt", "The coups of 2020 to 2023"), S(W + "Alliance_of_Sahel_States", "Alliance of Sahel States"), ICC_HRW],
              add=["MLI", "GIN", "SDN", "BFA", "NER", "GAB"], pl=["aupsc"]),
     ]},
    # ============================================================================================ PART 3: the national level
    {"id": "civil", "part": 3, "title": "Who Gives the Order",
     "sum": "The United Nations and the alliances have only the forces that governments lend them, so the decision to use an army is made in national capitals. Most constitutions divide that decision in the same way. The head of state or government commands, a defence minister runs the forces from day to day, and the legislature approves the budget and any declaration of war. Practice often differs. The United States Congress last declared war in 1942, and in several countries the army has removed the government it was meant to serve.",
     "rec": "Most constitutions place elected civilians over the army and give the legislature a vote on war. In several countries the army has taken power itself.",
     "src": [S(W + "Civilian_control_of_the_military", "Civilian control of the military")],
     "steps": [
         step("The Force a State Keeps for Itself",
              "Governments claim the sole right to use organised force on their territory. Police exercise it inside the borders, and the military is built to fight other armed forces. Soldiers are bound to obey lawful orders from a higher rank and can be tried by a military court for refusing. Nearly every country maintains an army, but a few have chosen not to. Costa Rica abolished its army in 1948 and wrote the ban into its constitution the following year. Panama did the same after 1990. Iceland has never had a standing army, although it was a founding member of NATO.",
              "Today", "The whole world", WORLD, 1.2,
              "Costa Rica, Panama and Iceland, three countries with no standing army, are outlined.",
              [S(W + "List_of_countries_without_armed_forces", "List of countries without armed forces"), S(W + "Military", "Military: definition and history")],
              add=["CRI", "PAN", "ISL"], pins=[[-84.09, 9.93, "Costa Rica: no army since 1948"], [-21.9, 64.1, "Iceland: no standing army"]]),
         step("Civilian Control",
              "In most countries the person at the head of the armed forces is a civilian. A president or prime minister serves as commander in chief. Next in line is a defence minister, who in many countries may not be a serving officer and whose ministry writes the budget and buys the equipment. The most senior officer advises them both and passes their orders down to the forces. The legislature votes the budget each year, and its committees can call generals to testify. In a one-party state, the army answers to the party. The principle is known as civilian control, and it depends on convention as well as law: officers accept orders from leaders who may never have served, and politicians refrain from using the army against their rivals at home.",
              "Today", "The whole world", WORLD, 1.2,
              "Each country is shaded by the number of people in its armed forces, darker for more.",
              [S(W + "Civilian_control_of_the_military", "Civilian control of the military"), S(W + "Commander-in-chief", "Commander-in-chief")],
              rows=["personnel"]),
         step("Congress and the Power to Declare War",
              "The United States Constitution gives Congress the power to declare war and makes the president commander in chief. Congress has made eleven declarations, covering five wars. The last three, against Bulgaria, Hungary and Romania, date from 5 June 1942. American forces have since fought in Korea, Vietnam, Iraq, Afghanistan and elsewhere on the orders of a president, sometimes with a vote of Congress authorising the use of force. The War Powers Resolution, passed over a presidential veto in 1973, requires a president to notify Congress within 48 hours of sending troops into hostilities and to withdraw them within 60 days unless Congress approves. Presidents of both parties have disputed that the law binds them, and Congress has never used it to end a war.",
              "1942–today", "Washington", [-77.02, 38.89], 9.5, "",
              [S(W + "Declaration_of_war_by_the_United_States", "Declarations of war by the United States"), S(W + "War_Powers_Resolution", "War Powers Resolution")],
              pl=["wh", "congress"]),
         step("Armies That Govern",
              "In some countries the army has taken over the government. Myanmar's generals wrote a constitution in 2008 that reserves a quarter of the seats in parliament for serving officers, enough to block any amendment. After their party lost an election badly, they arrested the elected leaders on 1 February 2021 and seized power. Pakistan's army removed civilian governments in 1958, 1977 and 1999 and has ruled directly for more than thirty years in all. In Africa, soldiers took power in Mali in 2020 and 2021, in Chad, Guinea and Sudan in 2021, in Burkina Faso in 2022, and in Niger and Gabon in 2023.",
              "1958–2023", "Africa and South Asia", [48, 14], 2.0,
              "The nine countries named in the text are outlined.",
              [S(W + "2021_Myanmar_coup_d%27%C3%A9tat", "The 2021 coup in Myanmar"), S(W + "Military_coups_in_Pakistan", "Military coups in Pakistan"), S(W + "Coup_Belt", "The coups of 2020 to 2023")],
              add=["MMR", "PAK", "MLI", "TCD", "GIN", "SDN", "BFA", "NER", "GAB"], pl=["pkghq", "mmr"]),
     ]},
    {"id": "nuclear", "part": 3, "title": "The Order to Use Nuclear Weapons",
     "sum": "Nine countries held an estimated 12,187 nuclear warheads in January 2026, and in several of them a single leader can order their use. A missile fired from a submarine can reach its target in under half an hour, so nuclear states have built a separate chain of command that can pass on a decision within minutes. This chapter gives the count for each country, describes who may order a launch, and locates the American bombs kept at bases in five other NATO countries.",
     "rec": "The United States and Russia hold about 86 per cent of all nuclear warheads, and the American president can order their use without anyone else's consent.",
     "src": [NUKE, NUKE_CH],
     "steps": [
         step("Nine Countries, 12,187 Warheads",
              "Russia holds an estimated 5,420 nuclear warheads and the United States 5,042, together about 86 per cent of the world total, according to SIPRI's count for January 2026. China has 620, about 20 more than a year earlier. India has 190, Pakistan 170, Israel 90 and North Korea about 60, and a little under 600 are divided between France and the United Kingdom. Israel has never confirmed that it has any. Of the total, 9,745 are in military stockpiles for possible use, and the rest are retired and waiting to be dismantled. About 4,012 are deployed, meaning fitted to missiles or kept at bomber bases. Between 2,100 and 2,200 of those are on high alert, ready for launch within minutes, and nearly all of them are American or Russian.",
              "January 2026", "The nine nuclear-armed states", WORLD, 1.2,
              "Each country is shaded by the number of warheads it holds. The dots are storage, test and launch sites.",
              [NUKE, NUKE_CH, S("https://www.kyivpost.com/post/84340", "Kyiv Post on SIPRI's figures for Russia (June 2026)")],
              add=NINE, rows=["warheads", "storage", "k_nuclear"], pl=["sipri", "fas"]),
         step("Who Can Order a Launch",
              "The American president can order a nuclear strike without a vote of Congress or the consent of any other official. A military aide stays close by with a briefcase that holds the plans and the means to send an order, which goes to the Pentagon's command centre and from there to the crews. Officers must confirm that the order comes from the president but have no authority to overrule it. Russia has three such briefcases, held by the president, the defence minister and the chief of the General Staff. In Britain the decision belongs to the prime minister, and each of the four missile submarines carries a sealed, handwritten letter from the prime minister with instructions in case the government has been destroyed. India and Pakistan each have a council chaired by the prime minister.",
              "Today", "Washington, Moscow, London and Paris", [-28, 46], 2.0, "",
              [S(W + "Nuclear_football", "The American president's briefcase"), S(W + "Cheget", "Cheget: the Russian briefcases"), S(W + "Letters_of_last_resort", "Letters of last resort"), S(W + "National_Command_Authority_(Pakistan)", "Pakistan's National Command Authority")],
              pl=["wh", "stratcom", "kremlin", "rugs", "ukmod", "elysee"]),
         step("American Bombs Abroad",
              "The United States keeps roughly 100 B61 nuclear bombs at six air bases in Belgium, Germany, Italy, the Netherlands and Turkey, according to estimates by the Federation of American Scientists. The bombs are stored in underground vaults and remain in American custody. In a war, and only on the American president's order, some would be loaded onto the host countries' own aircraft and dropped by their pilots, an arrangement NATO calls nuclear sharing. All five hosts have promised under the Non-Proliferation Treaty not to acquire nuclear weapons, and the United States has promised not to transfer them. The governments involved maintain that no transfer takes place unless war has begun. Lakenheath, an air base in eastern England, was added in 2022 to the list of storage sites being upgraded.",
              "Today", "Western Europe and Turkey", [14, 46], 3.4,
              "The dots are nuclear weapons storage sites. The five host countries are outlined.",
              [FAS_EU, FAS_SHARE, S("https://fas.org/blogs/security/2022/04/lakenheath-air-base", "Federation of American Scientists, Lakenheath added to storage site upgrades (April 2022)")],
              add=["BEL", "DEU", "ITA", "NLD", "TUR"], rows=["storage"], pl=["fas"]),
     ]},
    {"id": "money", "part": 3, "title": "Who Pays and Who Is Paid",
     "sum": "Military budgets pass from the legislature to the defence ministry, and much of the money goes on to a small group of manufacturers. The hundred largest sold 766 billion dollars' worth of arms and military services in 2025. Their main customer is usually their own government, which also decides which foreign countries they may sell to. The biggest buyer of all, the United States Department of Defense, has failed every full audit of its accounts since the first in 2018.",
     "rec": "The hundred largest arms makers sold 766 billion dollars of arms and services in 2025. The United States supplied 42 per cent of the world's arms exports from 2021 to 2025.",
     "src": [MILEX, TOP100, ARMS],
     "steps": [
         step("The Budget",
              "Each armed service submits its requests to the defence ministry, which trims them, and the government sends a budget to the legislature for a vote. The United States Congress passes two laws a year for the purpose, one setting policy and one releasing the money. It has approved more than 1 trillion dollars for 2026, and the president has proposed 1.5 trillion for 2027. American spending fell in 2025 because Congress approved no new military aid for Ukraine. Worldwide, military budgets took an average of 6.9 per cent of government spending that year, according to SIPRI. The burden is far heavier for countries at war. Ukraine spent an estimated 40 per cent of its entire economy on its forces, and Russia an estimated 7.5 per cent.",
              "2025–2027", "The whole world", WORLD, 1.2,
              "Each country is shaded by the share of government spending that goes to its military, darker for more.",
              [MILEX, MILEX_PDF, S("https://www.defensenews.com/global/2026/04/27/global-military-spending-surges-and-reaches-record-high/", "Defense News on SIPRI's figures (April 2026)")],
              rows=["spend_gov"], pl=["pentagon", "congress"]),
         step("The Arms Makers",
              "Thirty-eight of the hundred largest arms companies are American, and they accounted for 352 billion of the 766 billion dollars in sales that SIPRI recorded for 2025, the highest total in its records. Lockheed Martin, which builds the F-35 fighter, led the ranking with 68.3 billion, followed by RTX, formerly Raytheon Technologies. Rostec, a holding company owned by the Russian state, was third with 40.3 billion, and Britain's BAE Systems was fourth with 37.7 billion. Northrop Grumman, General Dynamics, Boeing and AVIC, a Chinese state aircraft group, completed the top eight. The leading manufacturers in Russia and China belong to the government. Those in the United States and Britain are private companies that sell mainly to their own government and need its permission to export.",
              "2025", "The United States, Europe and China", WORLD, 1.2, "",
              [TOP100, TOP100_FS], pl=["lockheed", "rtx", "rostec", "bae", "northrop", "gd", "boeing", "avic", "sipri"]),
         step("The Arms Trade",
              "The United States supplied 42 per cent of the world's major arms exports between 2021 and 2025, up from 36 per cent in the previous five years, according to SIPRI. France supplied 9.8 per cent, Russia 6.8, Germany 5.7 and China 5.6. Ukraine was the largest importer, with 9.7 per cent, followed by India, Saudi Arabia, Qatar and Pakistan. Exports need the approval of the seller's government. In Washington the State Department approves major sales and notifies Congress, which has 30 days to pass a law blocking them. It has never succeeded in stopping one this way. In 2019 it voted to halt sales to Saudi Arabia, and the president vetoed the measures. Buyers often remain tied to a supplier for decades, because spare parts, software and training come from the same source.",
              "2021–2025", "The whole world", WORLD, 1.2,
              "The five largest exporters and the five largest importers are outlined.",
              [ARMS, ARMS_PDF, S("https://www.timesofisrael.com/israel-surpassed-uk-as-7th-largest-global-arms-exporter-report-shows/", "Times of Israel on SIPRI's export shares (March 2026)"), S(W + "Arms_Export_Control_Act", "Arms Export Control Act")],
              add=["USA", "FRA", "RUS", "DEU", "CHN", "UKR", "IND", "SAU", "QAT", "PAK"], pl=["sipri"]),
         step("The Audits",
              "The United States Department of Defense failed its ninth consecutive audit in November 2026. Its inspector general reported that the auditors could not give an opinion on the accounts, which cover more than 4.8 trillion dollars in assets, because the department could not produce the records to support them. Fourteen of the 25 parts of the department that report separately did pass, the first time a majority has. The department says it aims to pass as a whole in 2028. Many of its former officials work for the companies it pays. In 2021 the Government Accountability Office found that 14 large contractors employed 1,718 former senior or purchasing officials who had left the department since 2014. Spending on classified programmes is published only as totals, which keeps its details from public view.",
              "2018–2026", "Washington", [-77.10, 38.89], 9.0, "",
              [AUDIT, S("https://justthenews.com/government/federal-agencies/pentagon-fails-financial-audit-ninth-consecutive-fiscal-year", "Just the News, Pentagon fails audit for the ninth year (November 2026)"), GAO],
              pl=["pentagon", "dodig", "gao", "congress"]),
     ]},
    # ============================================================================================ PART 4: commands, bases, units
    {"id": "chain", "part": 4, "title": "From the Capital to the Commands",
     "sum": "The United States, China and Russia account for half of the world's military spending, and each sends orders to its forces by a different route. American orders go from the president through the defence secretary to regional commanders. In China they come from a commission of the Communist Party, and in Russia they pass through the General Staff. In all three, the services that recruit and train troops are separate from the regional commands that direct them in war.",
     "rec": "American orders go from the president to regional commanders, China's come from a Communist Party commission, and Russia's pass through the General Staff.",
     "src": [CRS_CMD],
     "steps": [
         step("The United States",
              "Orders to American forces run from the president to the secretary of defense and then directly to the head of a combatant command. The Joint Chiefs of Staff, who lead the armed services, advise the president but do not command troops in action. The arrangement dates from the Goldwater-Nichols Act of 1986. The Army, Navy, Marine Corps, Air Force, Space Force and Coast Guard recruit, train and equip forces, and then assign them to the commands. There were eleven commands in 2025. Seven covered regions of the globe and space, and four handled tasks such as nuclear forces and transport. The Washington Post reported in December 2025 that the Pentagon planned to merge them into eight. Such changes are made in the Unified Command Plan, a classified document signed by the president.",
              "1986–2025", "The United States and Germany", [-78, 38], 1.7,
              "The dashed lines run from Washington to four of the combatant commands.",
              [CRS_CMD, UCP, S(W + "Goldwater%E2%80%93Nichols_Act", "Goldwater-Nichols Act of 1986"), S(W + "Unified_combatant_command", "Unified combatant command")],
              pl=["wh", "pentagon", "indopacom", "centcom", "stratcom", "eucom"],
              arcs=[[WASH, [-157.91, 21.39]], [WASH, [-82.50, 27.85]], [WASH, [-95.91, 41.12]], [WASH, [9.08, 48.74]]]),
         step("China",
              "The People's Liberation Army belongs to the Chinese Communist Party, which founded it in 1927, more than twenty years before it came to power. Orders come from the party's Central Military Commission, chaired since 2012 by Xi Jinping, who is also the party's general secretary and the country's president. The defence ministry handles military diplomacy and has no command role. From the commission, orders go to five theatre commands, which replaced seven military regions in 2016 and are each responsible for one direction of possible war. The commission also controls the missile force and, since 2018, the People's Armed Police, an internal security force of several hundred thousand. Within each unit, a political officer shares authority with the commander and reports through party channels.",
              "1927–2018", "China", [106, 34], 2.8,
              "China is outlined.",
              [S(W + "Central_Military_Commission_(China)", "Central Military Commission of China"), S(W + "People%27s_Liberation_Army", "People's Liberation Army"), S(W + "People%27s_Armed_Police", "People's Armed Police")],
              add=["CHN"], pl=["cmc"]),
         step("Russia",
              "Russia's constitution makes the president supreme commander-in-chief. Below the president are the defence minister and the chief of the General Staff, who, unlike the American Joint Chiefs, directs operations. The General Staff plans campaigns and sends orders to the military districts, which command the land, air and naval forces in their territory. There have been five since March 2024: Leningrad, Moscow, Southern, Central and Eastern. Parliament plays little part. The upper house voted unanimously to approve the use of forces abroad in February 2022, on the day the president asked for it. A separate National Guard of several hundred thousand, formed in 2016 from interior troops, reports directly to the president.",
              "2016–2024", "Russia", [96, 58], 1.7,
              "Russia is outlined.",
              [S(W + "General_Staff_of_the_Armed_Forces_of_the_Russian_Federation", "General Staff of the Russian armed forces"), S(W + "Military_districts_of_Russia", "Military districts of Russia"), S(W + "National_Guard_of_Russia", "National Guard of Russia")],
              add=["RUS"], pl=["kremlin", "rugs"]),
     ]},
    {"id": "bases", "part": 4, "title": "The Foreign Bases",
     "sum": "Commands operate from bases, and most of the dots in the map's Bases layer stand on the home soil of the army that uses them. A smaller number are in other countries, where they allow a distant power to keep forces close to a region. The host is usually an ally, but the base answers to the visiting country's own chain of command. The United States holds about three quarters of the world's foreign bases, according to a 2021 count.",
     "rec": "The United States had about 750 base sites abroad in 2021, at least three times as many as all other countries combined.",
     "src": [QUINCY],
     "steps": [
         step("About 750 Sites in 80 Countries",
              "The United States had about 750 base sites in 80 foreign countries and territories in 2021, according to a count by David Vine of American University, Patterson Deppen and Leah Bolger. That was nearly three times the number of American embassies and consulates and, by their estimate, at least three times the number of foreign bases held by all other countries combined. The government stopped publishing its own list after 2018. The largest groups are in Japan, Germany and South Korea, which American troops occupied or fought in during the 1940s and 1950s. Host countries sign a status of forces agreement, which usually gives American military courts the first right to try a soldier for acts committed on duty. Britain, France, Russia, Turkey and China also have bases abroad, in far smaller numbers.",
              "2021", "The whole world", WORLD, 1.2,
              "The dots are army, air and naval bases of every country, at home and abroad. Japan, Germany and South Korea are outlined.",
              [QUINCY, S(W + "Status_of_forces_agreement", "Status of forces agreement")],
              add=["JPN", "DEU", "KOR"], rows=["k_bases", "k_air", "k_naval"], pl=["ramstein"]),
         step("Regional Example: Djibouti",
              "Djibouti, a country of about one million people, hosts the forces of five foreign states. It lies on the strait between the Red Sea and the Indian Ocean, where a large share of the trade between Asia and Europe passes. France has kept troops there since before Djibouti's independence in 1977. The United States took over Camp Lemonnier, beside the airport, in 2002, and it is the only permanent American base in Africa. Japan opened a base in 2011, its first abroad since 1945, and Italy also has one. China opened its first overseas base there on 1 August 2017, a few kilometres from the American camp. All of them rent their land from Djibouti's government.",
              "1977–2017", "Djibouti", [43.05, 11.62], 7.6,
              "Djibouti is outlined.",
              [S(W + "Camp_Lemonnier", "Camp Lemonnier"), S(W + "People%27s_Liberation_Army_Support_Base_in_Djibouti", "People's Liberation Army Support Base in Djibouti"), S(W + "Japan_Self-Defense_Force_Base_Djibouti", "Japan Self-Defense Force Base Djibouti")],
              add=["DJI"], pl=["lemonnier", "plabase"]),
     ]},
    {"id": "units", "part": 4, "title": "From the Corps to the Soldier",
     "sum": "Below the commands, armies are organised in much the same way almost everywhere. Large formations are divided into smaller ones, each under a commander who answers to the one above, and the divisions continue down to a squad of about ten soldiers. This is the bottom of the structure and the part most often named in news reports from a war. Other armed bodies, including national guards, reserves and private contractors, stand outside it and are often left out when a country's army is counted.",
     "rec": "Armies divide from corps of up to 50,000 troops down to squads of about ten. National guards and contractors stand outside that order.",
     "src": [S(W + "Military_organization", "Military organization: units and their sizes")],
     "steps": [
         step("From Fifty Thousand Troops to Ten",
              "The largest formation in most armies is the corps, made up of two or more divisions and as many as 50,000 troops. A division has 10,000 to 20,000 soldiers and is split into brigades of 3,000 to 5,000, so a report that a brigade has moved to a border means several thousand soldiers with their vehicles and guns. A brigade contains several battalions of 500 to 1,000, a battalion several companies of 100 to 200, and a company several platoons of 30 to 40. A lieutenant leads the platoon, which is divided into three or four squads of about ten, each under a sergeant. Navies and air forces use other names, such as flotilla, squadron and wing. Commissioned officers, from general down to lieutenant, hold command by appointment from the head of state. Sergeants and other enlisted soldiers rank below them.",
              "Today", "The whole world", WORLD, 1.2,
              "Each dot is one military unit at its headquarters, from an army down to a battalion.",
              [S(W + "Military_organization", "Military organization: units and their sizes"), S(W + "Military_rank", "Military rank")],
              rows=["units"]),
         step("Forces Outside the Army",
              "Many countries keep a second armed force for use at home, such as France's gendarmerie, China's People's Armed Police and Russia's National Guard. Most also keep reserves of former soldiers who can be recalled. Fewer than a third still drafted their citizens in 2019, according to the Pew Research Center. Governments also hire private companies, whose employees are outside the military's chain of rank. Contractors working for the United States guarded convoys and bases in Iraq and Afghanistan, and in 2007 guards from one of them, Blackwater, shot dead 17 civilians in a Baghdad square. Russia used the Wagner Group in Ukraine, Syria and Africa until its owner, Yevgeny Prigozhin, led a mutiny in June 2023 and died in an aircraft crash two months later. A defence ministry unit called the Africa Corps then took over its work in Africa.",
              "2007–2023", "Iraq and Russia", [34, 42], 2.6,
              "The two marked cities are where the Blackwater shooting and the Wagner mutiny took place.",
              [S("https://www.pewresearch.org/short-reads/2019/04/23/fewer-than-a-third-of-countries-currently-have-a-military-draft-most-exclude-women/", "Pew Research Center, countries with a military draft (April 2019)"), S(W + "Nisour_Square_massacre", "Nisour Square massacre"), S(W + "Wagner_Group", "Wagner Group"), S(W + "Africa_Corps_(Russia)", "Africa Corps")],
              pins=[[44.36, 33.30, "Baghdad, 2007"], [39.71, 47.24, "Rostov-on-Don, June 2023"]]),
     ]},
    # ============================================================================================ PART 5: the checks
    {"id": "checks", "part": 5, "title": "What the Structure Leaves Unchecked",
     "sum": "Each level of the structure has a check written into it, from the Security Council's power to judge a war to the auditors' power to examine a budget. This last chapter returns to the top and takes those checks in the same order as the story, first at the world level and then inside the state. When the story closes, the map's own layers come back on.",
     "rec": "",
     "src": [],
     "steps": [
         step("Between States",
              "The Security Council is supposed to judge whether a war is legal, but each of its five permanent members can veto a judgement against itself. The International Criminal Court can try individuals for war crimes, but the United States, Russia, China, India and Israel are not members, and it depends on other governments to make arrests. Treaties limit some weapons, but a state can withdraw after giving notice. Five countries have left the landmine ban since December 2025, and no treaty has limited American and Russian long-range nuclear weapons since February 2026. In the alliances, a decision by NATO needs the agreement of all 32 members, and each still decides for itself what forces to send.",
              "Today", "The world level and the alliances", WORLD, 1.2,
              "Outlined: the five permanent members of the Security Council, and India and Israel, which like three of the five are outside the International Criminal Court.",
              [VETO, ICC125, MINES, NEWSTART, S(W + "North_Atlantic_Treaty", "North Atlantic Treaty")], add=["USA", "RUS", "CHN", "FRA", "GBR", "IND", "ISR"], pl=["unsc", "icc", "nato"]),
         step("Inside the State",
              "Legislatures, courts, auditors and the press are the checks inside a country, and their strength varies widely. The United States Congress holds the power to declare war and has not used it since 1942, and the department it funds has failed nine consecutive audits. China's army answers to the ruling party. In Russia, the upper house approved the use of force abroad on the day the president asked. In Myanmar, Mali, Burkina Faso and Niger, the army removed the government that was meant to control it. Elsewhere parliaments still vote on budgets, courts still hear cases against soldiers, and reporters and auditors still publish what they find, although not every country has all of these.",
              "Today", "The whole world", WORLD, 1.2,
              "The wars still being fought, or ended since 2020, from Wikipedia's list of wars by death toll.",
              [S(W + "Declaration_of_war_by_the_United_States", "Declarations of war by the United States"), AUDIT, S(W + "Central_Military_Commission_(China)", "Central Military Commission of China"), S(W + "2021_Myanmar_coup_d%27%C3%A9tat", "The 2021 coup in Myanmar"), S(W + "Coup_Belt", "The coups of 2020 to 2023")],
              rows=["wars"]),
     ]},
]

# ----------------------------------------------------------------------------- glossary: a word with a dotted underline
GLOSS = {
    "treaty": "A written agreement between states. It binds only the states that have joined it.",
    "veto": "The power to block a decision alone. In the Security Council, a 'no' vote by any one of the five permanent members stops a resolution.",
    "resolution": "A formal decision of a body such as the Security Council.",
    "ratify": "To give a state's final consent to a treaty, usually by a vote of its legislature.",
    "alliance": "A group of states that have promised by treaty to defend one another.",
    "mutual defence clause": "The part of a treaty in which each member promises to help any other member that is attacked.",
    "self-defence": "The right of a state to use force when it has been attacked. It is one of the two cases in which the Charter allows force.",
    "peacekeepers": "Soldiers and police lent by member states to the United Nations to watch over a ceasefire or protect civilians. They wear blue helmets or berets.",
    "war crimes": "Serious breaches of the laws of war, such as killing prisoners or deliberately attacking civilians.",
    "sanctions": "Penalties one state places on another state, a company or a person, such as freezing bank accounts or banning trade.",
    "commander in chief": "The person with final command of a country's armed forces, usually the head of state or government.",
    "general staff": "The group of senior officers who plan operations and advise the government.",
    "Joint Chiefs of Staff": "The heads of the United States' armed services. They advise the president and do not command forces in action.",
    "combatant command": "A United States headquarters that commands forces from all the services in one region of the world or for one task.",
    "theatre commands": "The five regional commands of China's forces, each responsible for one direction of possible war.",
    "military districts": "The regional commands of Russia's forces, each covering part of the country.",
    "status of forces agreement": "A treaty between a host country and a state that stations troops there. It sets out what the visiting troops may do and whose courts try them.",
    "civilian control": "The rule that elected or appointed officials who are not soldiers decide how the armed forces are used.",
    "coup": "The sudden removal of a government by force, usually by its own army.",
    "gendarmerie": "A police force organised and armed like an army.",
    "reserves": "Former soldiers and part-time soldiers who can be called up when needed.",
    "contractors": "Companies, and the people they employ, paid by a government to do work for its armed forces.",
    "warhead": "The explosive part of a missile or bomb. A nuclear warhead is one nuclear weapon.",
    "warheads": "The explosive parts of missiles or bombs. A nuclear warhead is one nuclear weapon.",
    "deployed": "For a nuclear warhead: fitted to a missile, or kept at a base with the aircraft that would carry it, and so ready for use.",
    "stockpiles": "The stores of a weapon that a state keeps.",
    "arms exports": "Weapons sold or given by one state to another.",
    "audit": "An independent check of an organisation's accounts to see whether they are complete and accurate.",
    "holding company": "A company whose business is owning other companies.",
    "brigade": "An army formation of about 3,000 to 5,000 soldiers.",
    "division": "An army formation of about 10,000 to 20,000 soldiers, made up of several brigades.",
    "Charter": "The Charter of the United Nations, the treaty signed in 1945 that founded the organisation and bans the use of force between states.",
}

ABOUT = """
<p><i>Chain of Command</i> explains how the world's armed forces are organised, from the rules agreed by all states down to a squad of ten soldiers, in {parts} parts, {chapters} chapters and {slides} slides played on this map. It was written for a reader new to the subject, as background for reading the map's own layers. It names {players} organisations, each drawn at its seat, and marks {top} of them as carrying the most weight.</p>
<h3>Where the figures come from</h3>
<p>Every figure on a slide comes from a source linked at the foot of that slide. The counts of military spending, arms companies, arms transfers and nuclear warheads are those of the Stockholm International Peace Research Institute, in its publications of March, April, June and December 2026. Peacekeeping figures are the United Nations' own. Where a slide rests on a newspaper or agency report of a source, the report is the one linked.</p>
<h3>Figures worked out for the story</h3>
<ul>
<li>The share of warheads held by Russia and the United States (about 86 per cent) is the two countries' totals, 5,420 and 5,042, divided by the world total of 12,187, all three from SIPRI's table for January 2026.</li>
<li>The number given for France and the United Kingdom together (a little under 600) is the world total less the other seven states' figures in the same table.</li>
<li>"Less than one five-hundredth" compares the peacekeeping budget of 5.4 billion dollars with world military spending of 2,887 billion, the figure rounded on the slides to 2.89 trillion.</li>
<li>"More than thirty years in all" adds up Pakistan's periods of military rule after the coups of 1958, 1977 and 1999: 1958 to 1971, 1977 to 1988 and 1999 to 2008.</li>
<li>"About three quarters" of the world's foreign bases restates the 2021 estimate that the United States holds at least three times as many as all other countries combined.</li>
</ul>
<h3>General knowledge not checked against a linked source</h3>
<p>The sizes given for a squad, platoon, company, battalion, brigade and division are the usual ranges for a Western army and differ between countries. The descriptions of how an order to use nuclear weapons is passed on are those in the public reference works linked, since the procedures themselves are secret. The dates of treaties, coups and wars, and the membership of the alliances, are as recorded in the Wikipedia articles linked on each slide.</p>
<h3>What could not be confirmed</h3>
<ul>
<li>The United States' combatant commands numbered eleven in 2025. A plan to merge them into eight was reported in December 2025. Whether and when that plan was put into effect was not confirmed for this story, so the slide gives the 2025 arrangement and says a change was planned.</li>
<li>The count of 60,566 United Nations peacekeepers is for 30 September 2025, the latest ranking table this story checked. The number has been falling.</li>
<li>The count of about 750 United States base sites abroad dates from 2021. The United States government has not published its own list since 2018.</li>
</ul>
<h3>Where organisations are placed</h3>
<p>Each organisation is drawn at its headquarters or seat, to within a few kilometres. The position marks the city or site and should not be read as a particular building.</p>
<h3>What the story shows on the map</h3>
<p>While the story plays, the map's own layers are switched off and the map is shown flat. Some slides switch one or more of the map's layers back on, and the note under the slide names them. Those layers read their data when they are switched on, so they show what the sources held on the day the map is opened. Everything is put back as it was when the story is closed.</p>
"""
