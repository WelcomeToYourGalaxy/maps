# -*- coding: utf-8 -*-
"""The text of the story played on the Wars, Militaries and Weapons map: parts, chapters, slides,
organisations and glossary.

build_story.py reads this file, checks every reference and folds the result into
wars_militaries_weapons.html. Every figure on a slide comes from a source linked at the foot of
that slide. The About text lists what is general knowledge and what could not be confirmed.
"""

TITLE = "Chain of Command"
LEDE = ("How the world's armed forces are organised, from the top down: the rules written for all states, "
        "the alliances that tie armies together, the chain inside one country from the head of state to the "
        "soldier, and the money that pays for it.")

PARTS = [
    {"t": "The Whole Picture", "d": "What a military is, how large the world's forces are, and the ladder of units and levels the rest of the story climbs."},
    {"t": "The World Level: Rules and Their Keepers", "d": "The law on starting a war, the law on fighting one, the soldiers the United Nations borrows, and the treaties on weapons."},
    {"t": "The Alliances: Armies Tied Together", "d": "NATO, the pacts led from Moscow, Beijing and Washington, the African bodies, and the bases one state keeps on another's land."},
    {"t": "The National Level: One Country's Chain", "d": "Who may give the order, how it travels from a president to a soldier in three large states, the armed bodies outside the army, and the order to use a nuclear weapon."},
    {"t": "The Money", "d": "Who votes the budget, which companies are paid, which states sell weapons to which, and how the spending is checked."},
    {"t": "The Whole Chain", "d": "Every level in one view, and the bodies that carry the most weight."},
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
    # ============================================================================================ PART 0
    {"id": "what", "part": 0, "title": "What a Military Is",
     "kick": "A military is the body a state pays and arms to fight on its orders. Nearly every state has one, and together they cost 2,887 billion dollars in 2025.",
     "sum": "This map shows wars, bases, warships, nuclear stores and spending. Each dot belongs to a structure, and the dots are hard to read without it. A base belongs to a command. A command answers to a ministry. The ministry answers to a head of state, and that state may be tied by treaty to thirty others.<br><br>This story sets the structure out from the top down. It starts with the rules written for every state, moves to the alliances, then follows the chain inside one country from the president to the soldier. It ends with the money.<br><br>How to move through it: the chapters are listed on the left. Each one opens with a page like this. The bar along the bottom pauses, moves one slide or one chapter, and closes the story. Words with a dotted underline are explained when the pointer rests on them.",
     "rec": "A military is a state's own armed force. The world's forces cost 2,887 billion dollars in 2025, and the United States alone spent a third of that.",
     "src": [MILEX],
     "steps": [
         step("The Force a State Keeps for Itself",
              "A state claims one power that no person or company inside it may hold: the power to use organised force. Police use it inside the borders. The military is built to use it against other armed forces. Its members wear a uniform, hold a rank, and must obey orders from the rank above. A soldier who refuses a lawful order can be tried by a military court. That duty to obey is what turns several hundred thousand armed people into one instrument that a few people at the top can direct. A handful of states have chosen to have no military. Costa Rica abolished its army in 1948 and wrote the ban into its constitution the next year. Panama did the same after 1990. Iceland has never had a standing army, and it is still a founding member of NATO.",
              "Today", "The whole world", WORLD, 1.2,
              "Outlined: Costa Rica, Panama and Iceland, three states with no standing army.",
              [S(W + "List_of_countries_without_armed_forces", "List of countries without armed forces"), S(W + "Military", "Military: definition and history")],
              add=["CRI", "PAN", "ISL"], pins=[[-84.09, 9.93, "Costa Rica: no army since 1948"], [-21.9, 64.1, "Iceland: no standing army"]]),
         step("How Large It Is",
              "The Stockholm International Peace Research Institute, known as SIPRI, adds up what every government spends on its forces. For 2025 the total was 2,887 billion dollars, the highest it has recorded and the eleventh yearly rise in a row. That is 352 dollars for every person alive. Five states spent 58 per cent of it. The United States spent 954 billion dollars, a third of the world total. China spent an estimated 336 billion, Russia an estimated 190 billion, Germany 114 billion and India 92 billion. The 32 members of NATO together spent 1,581 billion, or 55 per cent. A reader looking at the map should keep these shares in mind: most of the world's bases, ships and aircraft belong to a small number of states.",
              "2025", "The whole world", WORLD, 1.2,
              "The map's own layer is switched on: military spending in US dollars, country by country, from SIPRI through Our World in Data. The darker the country, the more it spends. Outlined: the five largest spenders. Ringed circles: SIPRI in Stockholm, and the defence ministries of the largest spender and the fifth largest.",
              [MILEX, MILEX_PDF], add=["USA", "CHN", "RUS", "DEU", "IND"], rows=["spend_usd"], pl=["sipri", "pentagon", "inmod"]),
         step("What the Map's Layers Are",
              "When the story is closed, the panel on the left lists the map's layers in groups. Wars being fought now shows each current war and the countries it covers. Fighting and attacks shows single clashes and reported attacks. Refugees shades the countries people have fled and the countries that took them in. Forces and alliances shows warships, units and treaty memberships. Bases shows army posts, airfields, naval stations and firing ranges. Nuclear weapons shows test sites, storage sites and the number of warheads each state holds. Armies and spending shades each country by its budget and the size of its forces. The story switches some of these layers on, one slide at a time, and names the layer in the note under each slide. Everything else on the screen during the story is drawn by the story itself.",
              "Today", "The whole world", WORLD, 1.2,
              "The map's own layer is switched on: army bases, air bases and naval bases in use, from Wikidata and OpenStreetMap. Each dot is one site.",
              [S("https://welcometoyourgalaxy.github.io/maps/wars_militaries_weapons.html", "This map: About this map and its sources")],
              rows=["k_bases", "k_air", "k_naval"]),
     ]},
    {"id": "ladder", "part": 0, "title": "The Ladder of Command",
     "kick": "Every army is built as a ladder. Small groups are stacked into larger ones, and each has one commander who answers to the commander above.",
     "sum": "Two ladders are described in this chapter. The first is inside an army. It runs from a group of about ten soldiers up to formations of tens of thousands. The names differ a little from country to country, but the pattern is the same almost everywhere, because armies have copied one another for two centuries.<br><br>The second ladder is above the army. It runs from a country's own high command up through alliances to the rules agreed by all states. The rest of the story climbs down that second ladder one level at a time.",
     "rec": "Units are stacked from the squad to the corps, each under one commander. Above the army sit the national command, the alliances and the world's rules.",
     "src": [S(W + "Military_organization", "Military organization: units and their sizes")],
     "steps": [
         step("From Ten Soldiers to Fifty Thousand",
              "The smallest unit is the squad, about ten soldiers led by a sergeant. Three or four squads form a platoon of 30 to 40 under a lieutenant. Several platoons form a company of 100 to 200 under a captain. Several companies form a battalion of 500 to 1,000. Battalions are grouped into a brigade of 3,000 to 5,000, brigades into a division of 10,000 to 20,000, and two or more divisions into a corps. Navies and air forces use other names, such as flotilla, squadron and wing, for the same stacking. Two kinds of rank run through it. Enlisted soldiers and sergeants do the work and lead the small groups. Commissioned officers, from lieutenant to general, hold command by appointment from the head of state. When a news report says a brigade has moved to a border, it means several thousand soldiers with their vehicles and guns.",
              "Today", "The whole world", WORLD, 1.2,
              "The map's own layer is switched on: military units at their headquarters, from Wikidata. Each dot is one unit, from a battalion to an army.",
              [S(W + "Military_organization", "Military organization: units and their sizes"), S(W + "Military_rank", "Military rank")],
              rows=["units"]),
         step("The Levels Above the Army",
              "Above the divisions and fleets, most states have the same four layers. Field commands run all the forces in one region or one task. A general staff of senior officers plans operations and advises the government. A defence ministry, usually led by a civilian, sets the budget and buys the weapons. The head of state or government holds final command. Above the state there are two more levels. A state may belong to an alliance whose joint headquarters would command its forces in a war. And every state has signed the United Nations Charter, which says when force may lawfully be used. The levels do not carry equal weight. The world level has rules and few means to enforce them. The national level has the soldiers, the weapons and the money. The next part starts at the top.",
              "Today", "New York, Brussels and Washington", [-30, 44], 2.6,
              "Ringed circles: one body from each level. The Security Council in New York, NATO's headquarters in Brussels, and the White House and the Department of Defense in and beside Washington. Lines: the direction in which authority is meant to run.",
              [CHARTER, CRS_CMD],
              pl=["unsc", "nato", "wh", "pentagon"], arcs=[[NY, BRUSSELS], [BRUSSELS, WASH]]),
     ]},
    # ============================================================================================ PART 1
    {"id": "charter", "part": 1, "title": "The Law on Going to War",
     "kick": "Since 1945 the use of force between states has been banned, with two exceptions. Five states can block any decision on what counts.",
     "sum": "Before 1945 a state could lawfully go to war for almost any reason. The United Nations Charter, signed that year by the states that had won the Second World War, changed the rule. Every state that joins the United Nations, and 193 have, promises not to use force against another.<br><br>The Charter also set up the body meant to enforce that promise, the Security Council, and it gave five states a permanent seat and a veto. This chapter explains the rule, the two exceptions, the veto, and the world army the Charter planned and never received.",
     "rec": "The Charter bans the use of force except in self-defence or with the Security Council's approval, and five permanent members can veto that approval.",
     "src": [CHARTER, CH7],
     "steps": [
         step("Force Is Banned, With Two Exceptions",
              "Article 2(4) of the Charter requires every member to refrain from the threat or use of force against any other state. Two exceptions are written into the same document. Article 51 keeps a state's right to defend itself, alone or with allies, if an armed attack occurs. Chapter VII lets the Security Council decide that a situation threatens peace and authorise force to deal with it, as it did against Iraq in 1990 after the invasion of Kuwait. Any other war is unlawful on paper. In practice, states that start wars describe them as one of the two exceptions. The United States and Britain argued that earlier Council resolutions covered their invasion of Iraq in 2003. Russia called its invasion of Ukraine in 2022 an act of collective self-defence. The Charter leaves the judgement on such claims to the Security Council.",
              "1945", "New York", [-73.97, 40.75], 3.2,
              "Ringed circle: the Security Council, at United Nations Headquarters in New York.",
              [CHARTER, CH7, S(W + "Use_of_force_in_international_law", "Use of force in international law")], pl=["unsc"]),
         step("Five States With a Veto",
              "The Security Council has fifteen members. Ten are elected for two years. Five are permanent: China, France, Russia, the United Kingdom and the United States. A decision needs nine votes, and it fails if any permanent member votes against it. A count kept by the Security Council Procedure project recorded 320 vetoes from 1946 to 7 April 2026. The Soviet Union and Russia cast 156 of them and the United States 94. Since 1990 Russia has cast 42, the United States 27 and China 19, while Britain and France have cast none. The effect is that the Council cannot act against a permanent member or a state one of them protects. The same five are the only states the Non-Proliferation Treaty allows to hold nuclear weapons, and four of them were among the five largest arms exporters of 2021 to 2025.",
              "1946–2026", "The five permanent members", WORLD, 1.2,
              "Outlined: the five permanent members of the Security Council. Ringed circle: the Council.",
              [VETO, VETO2, ARMS], add=P5, pl=["unsc"]),
         step("The Army the Charter Planned",
              "The Charter's authors expected the Security Council to have forces of its own. Article 43 asks every member to sign an agreement placing troops at the Council's call. Article 47 sets up a Military Staff Committee, made of the chiefs of staff of the five permanent members, to direct those troops. No Article 43 agreement was ever signed. The Cold War began within two years, and the Soviet Union and the United States could not agree on the size or basing of a shared force. The Military Staff Committee still exists and still meets, with nothing to command. So when the Council authorises force, it has to ask willing states to supply it. The war against Iraq in 1991 was fought by a coalition under United States command, acting on a Council resolution.",
              "1945–today", "New York", [-73.97, 40.75], 3.2,
              "Ringed circle: the Security Council. No forces are drawn, because the Council has none.",
              [S(W + "Military_Staff_Committee", "Military Staff Committee"), CH7], pl=["unsc"]),
     ]},
    {"id": "peace", "part": 1, "title": "Peacekeepers: A Borrowed Army",
     "kick": "The United Nations has no soldiers. Its peacekeepers are lent by member states, mostly poorer ones, and paid for mostly by richer ones.",
     "sum": "The blue helmets seen in news pictures are the nearest thing to a world army, and they are not one. Each soldier remains a member of a national army, wears that army's uniform with a blue helmet or beret, and can be called home by that government.<br><br>Peacekeeping was not in the Charter. It was improvised in 1948 and 1956 as a way to place lightly armed troops between two sides that had agreed to stop fighting. This chapter shows who sends the troops, who pays, and how fast the force is shrinking.",
     "rec": "Peacekeepers are national soldiers on loan. The largest contributors of troops are in South Asia and Africa, and the largest payers are the United States and China.",
     "src": [PK_FUND, PK_SIPRI],
     "steps": [
         step("Who Sends Soldiers and Who Pays",
              "On 30 September 2025 the United Nations counted 60,566 soldiers and police serving in its missions. Nepal had sent the most, 6,031. Bangladesh, India and Rwanda are regularly among the other large contributors. The bill is divided by a different rule. Every member state pays a set share of the peacekeeping budget, and the five permanent members of the Security Council pay extra. For 2024 and 2025 the United States was assessed 26.95 per cent, China 18.69 per cent and Japan 8.03 per cent. The United Nations pays each lending government a flat rate, about 1,428 dollars a month for each soldier, and the government pays the soldier at its own rate. For a country with low army wages the difference is income. The states that vote for a mission in the Security Council are seldom the states whose soldiers serve in it.",
              "2025", "South Asia and New York", [60, 28], 2.4,
              "Outlined: Nepal and Bangladesh, two of the largest lenders of troops, and the United States, China and Japan, the three largest payers. Ringed circle: the Department of Peace Operations.",
              [PK_RANK, PK_FUND, S("https://www.asianews.it/news-en/Peacekeeping-missions:-Asians-lead-in-terms-of-soldiers-61702.html", "AsiaNews, peacekeeping contributions by country (October 2024)")],
              add=["NPL", "BGD", "USA", "CHN", "JPN"], pl=["dpo"]),
         step("A Force That Is Shrinking",
              "At their peak, in the middle of the last decade, more than 100,000 uniformed peacekeepers were deployed. The number has fallen since, and the money has fallen with it. In July 2025, SIPRI reports, peacekeeping missions were short of 2 billion dollars, more than 35 per cent of their budget of 5.6 billion, because member states had not paid their shares, and several missions cut their numbers. The General Assembly approved 5.4 billion dollars for the year to June 2026 and 5.1 billion for the year to June 2027. The Security Council has not created a new United Nations peacekeeping mission since 2014. Its permanent members now disagree too often to approve one. The total for peacekeeping in a year is less than one five-hundredth of what states spend on their own forces.",
              "2014–2027", "The whole world", WORLD, 1.2,
              "Ringed circles: the Security Council, which creates missions, and the Department of Peace Operations, which runs them.",
              [PK_SIPRI, PK_BUDGET, MILEX], pl=["unsc", "dpo"]),
     ]},
    {"id": "conduct", "part": 1, "title": "The Law on How War Is Fought",
     "kick": "A separate body of law covers conduct once a war has begun. Every state has signed it. The courts that apply it have no police.",
     "sum": "The Charter deals with whether a war may be started. Another set of treaties deals with what soldiers may do in one, whoever started it. They forbid attacking civilians, killing prisoners and torturing anyone. A soldier on either side of a lawful or unlawful war is bound by them equally.<br><br>These rules are the most widely signed treaties in existence. This chapter sets out the rules, the private Swiss body that watches over them, and the two courts in The Hague that can hear cases about war.",
     "rec": "The Geneva Conventions bind all 196 states. The International Criminal Court can try individuals but relies on governments to arrest them, and the largest military powers have not joined it.",
     "src": [S(W + "Geneva_Conventions", "Geneva Conventions"), S(W + "International_humanitarian_law", "International humanitarian law")],
     "steps": [
         step("Four Conventions Signed by Every State",
              "The four Geneva Conventions of 1949 protect people who are not fighting or can no longer fight: wounded soldiers, shipwrecked sailors, prisoners of war and civilians. All 196 states have joined them. Protocols added in 1977 spell out the central rule, called distinction. An attacker must tell soldiers from civilians and aim only at the first, and may not cause civilian harm that is excessive beside the military gain expected. Each state promised to teach these rules to its forces and to prosecute its own soldiers who break them. The conventions name one outside body, the International Committee of the Red Cross in Geneva. Its delegates visit prisoners and tell governments, in private, what they find. The committee keeps its reports confidential so that it will be let in again. It cannot punish anyone.",
              "1949", "Geneva", GENEVA, 4.2,
              "Ringed circle: the International Committee of the Red Cross, in Geneva.",
              [S(W + "Geneva_Conventions", "Geneva Conventions"), S("https://www.icrc.org/en/law-and-policy/geneva-conventions-and-their-commentaries", "ICRC, The Geneva Conventions and their Commentaries")], pl=["icrc"]),
         step("A Court Without Police",
              "The International Criminal Court opened in The Hague in 2002. It tries individuals, up to heads of state, for genocide, crimes against humanity, war crimes and aggression. It acts only when a country's own courts will not or cannot. In June 2026 it had 125 member states. The United States, Russia, China, India and Israel are not among them. The court has no police force, so a warrant is carried out only if a member state makes the arrest. It issued a warrant for Russia's president in March 2023 and for Israel's prime minister in November 2024, and neither has been arrested. In June 2026 Niger, Burkina Faso and Mali, each ruled by its army, gave notice that they are leaving. Venezuela and Chad followed. The United States has placed sanctions on the court's own staff.",
              "2002–2026", "The Hague", HAGUE_LL, 1.2,
              "Outlined: five large military powers that are not members of the court. Ringed circle: the court, in The Hague.",
              [ICC125, ICC_HRW, ICC_AP], add=["USA", "RUS", "CHN", "IND", "ISR"], pl=["icc"]),
         step("The Court for States",
              "A second court in The Hague, the International Court of Justice, hears disputes between states. It can rule that a state has broken the ban on force. Its weakness shows in one case. In 1984 Nicaragua sued the United States for arming rebels against its government and laying mines in its harbours. In 1986 the court ruled for Nicaragua and ordered the United States to stop and to pay compensation. The United States had already declared that it would not accept the court's authority in the case. The Charter says the Security Council may enforce the court's judgments. When a resolution calling for compliance came to the Council that year, the United States vetoed it. No compensation was paid. A permanent member can lose in the court and block the only body that could carry out the ruling.",
              "1984–1986", "The Hague, Managua and Washington", [-40, 30], 2.4,
              "Lines: the case, from Nicaragua to the court in The Hague, and the judgment's path to the Security Council in New York, where it was vetoed. Outlined: Nicaragua and the United States.",
              [S(W + "Nicaragua_v._United_States", "Nicaragua v. United States (1986)")],
              add=["NIC", "USA"], pl=["icj", "unsc"], arcs=[[[-86.25, 12.13], [4.30, 52.09]], [[4.30, 52.09], NY]]),
     ]},
    {"id": "weapons", "part": 1, "title": "The Weapons Treaties",
     "kick": "States have banned some weapons by treaty and capped others. Each treaty binds only the states that join it, and the states with the most weapons often stay out.",
     "sum": "There is no world law against owning weapons. There is a set of separate treaties, each covering one kind: nuclear, chemical, biological, landmines, the trade in ordinary arms. A state is bound by a treaty only if it chooses to join, and it may leave after giving notice.<br><br>The pattern across them is consistent. A ban gathers many members when the large powers no longer want the weapon. When they still want it, they stay outside. This chapter goes through the main treaties and ends with one that expired in 2026.",
     "rec": "The nuclear treaty allows five states to keep their weapons. The United States, Russia and China are outside the landmine ban, and the last limit on American and Russian warheads ended in February 2026.",
     "src": [S(W + "Arms_control", "Arms control")],
     "steps": [
         step("Five States Allowed, the Rest Forbidden",
              "The Treaty on the Non-Proliferation of Nuclear Weapons took effect in 1970. It sorts states into two classes. A state that had exploded a nuclear device before 1 January 1967 may keep its weapons. Five qualified: the United States, the Soviet Union, the United Kingdom, France and China, the same five that hold permanent seats on the Security Council. Every other member promises never to acquire one and accepts inspections by the International Atomic Energy Agency in Vienna. In return the five promised, in Article VI, to negotiate in good faith toward disarmament. That was 56 years ago. India, Pakistan and Israel never joined, and all three built weapons. North Korea joined, announced its withdrawal in 2003 and tested its first device in 2006. A newer treaty that bans nuclear weapons outright took effect in 2021, and none of the nine states that have them has joined it.",
              "1970–2021", "The nine nuclear-armed states", WORLD, 1.2,
              "Outlined: the nine states with nuclear weapons. Ringed circle: the International Atomic Energy Agency, in Vienna.",
              [S(W + "Treaty_on_the_Non-Proliferation_of_Nuclear_Weapons", "Treaty on the Non-Proliferation of Nuclear Weapons"), S(W + "Treaty_on_the_Prohibition_of_Nuclear_Weapons", "Treaty on the Prohibition of Nuclear Weapons")],
              add=NINE, pl=["iaea"]),
         step("The Bans, and Who Stayed Out",
              "The Chemical Weapons Convention of 1997 is the most complete ban. It has 193 members and an inspectorate in The Hague that watched the declared stockpiles being destroyed. The United States finished destroying its own in 2023. The Biological Weapons Convention of 1975 bans germ weapons and has no inspectorate at all. The Ottawa Convention of 1997 bans landmines that explode under a person's foot. The United States, Russia, China, India and Pakistan never joined it. Estonia, Latvia and Lithuania left in December 2025, and Finland and Poland followed in early 2026, the first states ever to leave. Each cited the threat from Russia. The Arms Trade Treaty of 2014 asks members not to sell arms that would be used for war crimes. The United States signed it and said in 2019 that it would not ratify, and Russia never signed.",
              "1975–2026", "The Baltic Sea", [24, 58], 3.6,
              "Outlined: the five states that left the landmine ban in 2025 and 2026. Ringed circle: the Organisation for the Prohibition of Chemical Weapons, in The Hague.",
              [MINES, S(W + "Chemical_Weapons_Convention", "Chemical Weapons Convention"), S(W + "Biological_Weapons_Convention", "Biological Weapons Convention"), S(W + "Arms_Trade_Treaty", "Arms Trade Treaty")],
              add=["EST", "LVA", "LTU", "FIN", "POL"], pl=["opcw"]),
         step("The Last Limit on Warheads Ends",
              "The two largest nuclear arsenals were capped by treaty from 1972. The last of those treaties, called New START, was signed by the United States and Russia in 2010. It limited each side to 1,550 warheads ready on long-range missiles and bombers and to 700 such missiles and bombers, and it let each side inspect the other's bases. Russia suspended its part in the treaty in 2023, and the inspections ended. The treaty could be extended only once, and it expired on 5 February 2026. Russia had offered to keep observing the limits for one more year if the United States did the same. No agreement was announced, and a State Department official said twelve days later that he knew of none. For the first time in more than fifty years, no treaty limits the number of long-range nuclear weapons either state may field.",
              "1972–2026", "Washington and Moscow", [-20, 50], 2.2,
              "The map's own layers are switched on: nuclear warheads held by each state, from the Federation of American Scientists through Our World in Data, and nuclear weapons storage sites from the Nuclear Notebook. Line: the two parties to the treaty.",
              [NEWSTART, NEWSTART2, S("https://www.globalsecurity.org/wmd/library/news/usa/2026/usa-260217-rferl01.htm", "RFE/RL, State Department: no agreement on the expired treaty (17 February 2026)")],
              rows=["warheads", "storage"], arcs=[[WASH, MOSCOW]], pl=["fas"]),
     ]},
    # ============================================================================================ PART 2
    {"id": "nato", "part": 2, "title": "NATO: Thirty-Two Armies, One Command",
     "kick": "NATO is the largest alliance in the world. Its members spent 55 per cent of all military money in 2025, and its top commander is always an American.",
     "sum": "An alliance is a treaty in which states promise to fight for one another. It sits between the world level and the national level, and it has what the United Nations lacks: a standing headquarters, shared plans and forces that train together every year.<br><br>The North Atlantic Treaty Organization was founded in 1949 by twelve states to deter the Soviet Union. It now has 32 members. This chapter explains what the members have promised, who would command their forces in a war, and how the bill is shared.",
     "rec": "NATO's members promise to treat an attack on one as an attack on all. Each keeps its own army, and an American general holds the top command.",
     "src": [S(W + "NATO", "NATO"), S(W + "North_Atlantic_Treaty", "North Atlantic Treaty")],
     "steps": [
         step("The Promise in Article 5",
              "The treaty that founded NATO has fourteen short articles. The fifth says that an armed attack on one member in Europe or North America shall be considered an attack against them all. Each member must then take such action as it deems necessary, including the use of armed force. The wording leaves each government to decide what it will send. Article 5 has been invoked once, by the allies on behalf of the United States after the attacks of 11 September 2001. NATO has almost no forces of its own. Its decisions are taken by the North Atlantic Council in Brussels, where every member has one seat and nothing passes unless all agree. The soldiers, ships and aircraft belong to the members and are placed under NATO command for an operation or an exercise.",
              "1949–today", "North America and Europe", [-25, 50], 2.2,
              "Outlined: NATO's 32 members. Ringed circle: NATO Headquarters, in Brussels.",
              [S(W + "North_Atlantic_Treaty", "North Atlantic Treaty: text and history"), HAGUE], add=NATO32, pl=["nato"]),
         step("Who Commands",
              "NATO's forces answer to two top commands. Allied Command Operations is run from a headquarters called SHAPE at Casteau in Belgium. Allied Command Transformation, in Norfolk, Virginia, handles training and planning. The officer at the head of SHAPE is the Supreme Allied Commander Europe. Every holder of that post since Dwight Eisenhower in 1951 has been an American. The council approved the latest, a United States Air Force general named Alexus Grynkewich, in June 2025. The same officer commands the United States' own forces in Europe from Stuttgart. So in a war in Europe the armies of 31 other states would take orders from a general who also answers, in a second role, to the American president. The civilian Secretary General, who chairs the council, has by custom been a European.",
              "1951–today", "Belgium, Germany and Virginia", [-30, 46], 2.6,
              "Ringed circles: NATO Headquarters in Brussels, SHAPE at Casteau, Allied Command Transformation in Norfolk and United States European Command in Stuttgart. Lines: the two commands, and the American commander's second post.",
              [S(W + "Supreme_Allied_Commander_Europe", "Supreme Allied Commander Europe"), HAGUE2],
              pl=["nato", "shape", "act", "eucom"], arcs=[[BRUSSELS, [3.98, 50.50]], [BRUSSELS, [-76.30, 36.93]], [[3.98, 50.50], [9.08, 48.74]]]),
         step("The Bill",
              "NATO has a small shared budget for its headquarters and staff. The real cost is each member's own military budget. In 2014 the allies set a target of 2 per cent of each economy. At their summit in The Hague in June 2025, pressed by the United States, they raised it to 5 per cent by 2035: 3.5 per cent for armed forces and 1.5 per cent for related items such as roads, ports and protection against cyber attack. Spain said it could not meet the figure. SIPRI counts the members' combined spending in 2025 at 1,581 billion dollars. The 29 European members spent 559 billion of it. Much of the new money buys American weapons: by SIPRI's count the United States supplied 58 per cent of the arms the European members imported between 2021 and 2025.",
              "2014–2035", "NATO's members", [-25, 50], 2.2,
              "The map's own layer is switched on: military spending as a share of each economy, from SIPRI through Our World in Data. Outlined: NATO's 32 members.",
              [HAGUE, HAGUE2, MILEX, S("https://www.dn.pt/internacional/europa-tornou-se-no-maior-importador-de-armas-do-mundo-eua-continuam-a-dominar-exportaes", "Diário de Notícias on SIPRI's arms transfers data (March 2026)")],
              add=NATO32, rows=["spend_gdp"], pl=["nato"]),
     ]},
    {"id": "blocs", "part": 2, "title": "The Other Pacts",
     "kick": "Outside NATO, alliances are looser. Some are a promise between two states. Some have a headquarters and no duty to fight.",
     "sum": "NATO is unusual in having a joint command that exists in peacetime. Most other security ties are simpler. A large state signs a treaty with one smaller state, stations troops there and sells it weapons. Or a group of neighbours agrees to hold exercises together without promising to defend one another.<br><br>This chapter covers the groupings centred on Moscow and Beijing, the web of two-state treaties the United States keeps in the Pacific, and the bodies African states have built for themselves.",
     "rec": "Russia leads a six-state pact, China leads a ten-state forum with no defence clause, the United States holds separate treaties with its Pacific allies, and the African Union can send its own forces.",
     "src": [S(W + "Military_alliance", "Military alliance")],
     "steps": [
         step("The Groupings Led From Moscow and Beijing",
              "The Collective Security Treaty Organization is Russia's counterpart to NATO. It has six members: Armenia, Belarus, Kazakhstan, Kyrgyzstan, Russia and Tajikistan. Its treaty contains a mutual defence clause. It sent troops once, to Kazakhstan in January 2022 during protests against that country's government. When Armenia asked for help against Azerbaijan later that year, none came, and Armenia froze its participation in 2024. The Shanghai Cooperation Organisation is wider and weaker. Its ten members include China, Russia, India, Pakistan and Iran, and it holds joint exercises and shares intelligence on armed groups. It has no mutual defence clause, and two of its members, India and Pakistan, fought each other in May 2025. China has one formal defence treaty, signed with North Korea in 1961.",
              "1992–2025", "Eurasia", [70, 46], 2.4,
              "Outlined: the six members of the Collective Security Treaty Organization. Ringed circles: its secretariat in Moscow and the Shanghai Cooperation Organisation's secretariat in Beijing.",
              [S(W + "Collective_Security_Treaty_Organization", "Collective Security Treaty Organization"), S(W + "Shanghai_Cooperation_Organisation", "Shanghai Cooperation Organisation"), S(W + "Sino-North_Korean_Mutual_Aid_and_Cooperation_Friendship_Treaty", "China and North Korea's treaty of 1961")],
              add=["RUS", "BLR", "KAZ", "KGZ", "TJK", "ARM"], pl=["csto", "sco"]),
         step("Washington's Treaties in the Pacific",
              "In Asia the United States has no NATO. It has separate defence treaties with the Philippines and with Australia, both signed in 1951, with South Korea, signed in 1953, and with Japan, signed in its present form in 1960. Each runs between Washington and one capital, and the allies have no treaty with one another. American forces in the region answer to one headquarters, Indo-Pacific Command in Hawaii. In South Korea the arrangement goes further: if war broke out, South Korea's own army would come under a joint command led by an American general. A newer agreement, called AUKUS and announced in 2021, has the United States and Britain helping Australia to acquire nuclear-powered submarines. Australia is to buy American submarines first and later build boats to a British design.",
              "1951–2021", "The western Pacific", [135, 15], 2.4,
              "The map's own layer is switched on: US Navy ships at sea, from the weekly tracker of USNI News. Outlined: Japan, South Korea, the Philippines and Australia. Ringed circle: Indo-Pacific Command, in Hawaii.",
              [S(W + "United_States_Indo-Pacific_Command", "United States Indo-Pacific Command"), S(W + "ROK/US_Combined_Forces_Command", "The combined command in South Korea"), S(W + "AUKUS", "AUKUS")],
              add=["JPN", "KOR", "PHL", "AUS"], rows=["usni"], pl=["indopacom"]),
         step("Africa's Own Bodies",
              "The African Union, to which every African state belongs, set up a Peace and Security Council in 2004. Its fifteen elected members can send African troops into a conflict, as they did in Somalia from 2007. They can also suspend a member whose government is removed by its army. Between 2020 and 2023 the armies of Mali, Guinea, Sudan, Burkina Faso, Niger and Gabon each took power, and each country was suspended. Suspension did not restore any of the governments. Three of the new military rulers then formed a pact of their own. In September 2023 Mali, Burkina Faso and Niger signed a mutual defence charter and named their group the Alliance of Sahel States. They expelled French troops, brought in Russian ones, and in June 2026 gave notice that they are leaving the International Criminal Court.",
              "2004–2026", "West and Central Africa", [8, 12], 3.0,
              "Outlined: the six states where the army took power between 2020 and 2023. Ringed circle: the African Union's Peace and Security Council, in Addis Ababa.",
              [S(W + "Peace_and_Security_Council", "Peace and Security Council of the African Union"), S(W + "Coup_Belt", "The coups of 2020 to 2023"), S(W + "Alliance_of_Sahel_States", "Alliance of Sahel States"), ICC_HRW],
              add=["MLI", "GIN", "SDN", "BFA", "NER", "GAB"], pl=["aupsc"]),
     ]},
    {"id": "bases", "part": 2, "title": "Bases on Other People's Land",
     "kick": "An alliance on paper becomes soldiers on the ground through bases. One state holds about three quarters of all the foreign bases in the world.",
     "sum": "Most of the dots in the map's Bases layer stand on the home soil of the army that uses them. A smaller number stand in someone else's country, under an agreement that sets out what the visiting force may do there and whose courts try its soldiers.<br><br>Foreign bases are how a distant state keeps forces within reach of a region. They are also where the national level and the alliance level meet: the host is an ally, and the base answers to the visitor's own chain of command. This chapter gives the count and then looks at one small country that hosts five foreign forces.",
     "rec": "The United States keeps about 750 base sites in 80 countries and territories, at least three times as many as all other states combined.",
     "src": [QUINCY],
     "steps": [
         step("About 750 Sites in 80 Countries",
              "The United States government stopped publishing its list of overseas bases after 2018. The fullest public count was made in 2021 by David Vine of American University with Patterson Deppen and Leah Bolger. They found about 750 American base sites in 80 foreign countries and territories, nearly three times the number of American embassies and consulates. By their estimate that is at least three times as many foreign bases as all other countries hold together. The largest groups are in Japan, Germany and South Korea, countries the United States occupied or fought in during the 1940s and 1950s. Each host has signed a status of forces agreement. It usually gives American military courts the first right to try a soldier for acts done on duty. Britain, France, Russia, Turkey and China also keep bases abroad, in far smaller numbers.",
              "2021", "The whole world", WORLD, 1.2,
              "The map's own layers are switched on: army bases, air bases and naval bases in use, from Wikidata and OpenStreetMap. They show bases of every country, at home and abroad. Outlined: Japan, Germany and South Korea. Ringed circle: Ramstein Air Base.",
              [QUINCY, S(W + "Status_of_forces_agreement", "Status of forces agreement")],
              add=["JPN", "DEU", "KOR"], rows=["k_bases", "k_air", "k_naval"], pl=["ramstein"]),
         step("Regional Example: Djibouti",
              "Regional Example: Djibouti. Djibouti is a country of about one million people on the strait between the Red Sea and the Indian Ocean. A large share of the trade between Asia and Europe passes its coast. It rents land to foreign forces. France has kept troops there since before Djibouti's independence in 1977. The United States took over Camp Lemonnier, beside the airport, in 2002, and it is the only permanent American base in Africa. Japan opened a base in 2011, its first abroad since 1945. Italy has one as well. On 1 August 2017 China opened its first military base outside its own territory, a few kilometres from the American one. Forces of states that plan for war against each other sit within sight of one another, each on a lease from the same government.",
              "1977–2017", "Djibouti", [43.05, 11.62], 7.6,
              "Ringed circles: Camp Lemonnier and the Chinese support base, both in Djibouti. Outlined: Djibouti.",
              [S(W + "Camp_Lemonnier", "Camp Lemonnier"), S(W + "People%27s_Liberation_Army_Support_Base_in_Djibouti", "People's Liberation Army Support Base in Djibouti"), S(W + "Japan_Self-Defense_Force_Base_Djibouti", "Japan Self-Defense Force Base Djibouti")],
              add=["DJI"], pl=["lemonnier", "plabase"]),
     ]},
    # ============================================================================================ PART 3
    {"id": "civil", "part": 3, "title": "Who Gives the Order",
     "kick": "In most constitutions, elected civilians command the army and the legislature decides on war. In practice the decision has moved to one office, and in some states to the army itself.",
     "sum": "The national level is where the weapons are. The rules and alliances above it have only the force that governments lend them. So the question of who inside a country may order the army to act matters more than any treaty.<br><br>Most constitutions give the same answer on paper. The head of state or government commands. A minister, usually a civilian, runs the forces from day to day. The legislature votes the money and approves a war. This chapter sets out that model, shows how far the largest military power has moved from it, and then turns to the states where the army holds power itself.",
     "rec": "The model is civilian command with the legislature's consent. The United States Congress has not declared war since 1942, and in several states the army governs.",
     "src": [S(W + "Civilian_control_of_the_military", "Civilian control of the military")],
     "steps": [
         step("Civilians Over Soldiers",
              "The principle is called civilian control. The people who carry the weapons do not choose when to use them. That choice belongs to officials who answer to voters or, in a one-party state, to the party. It takes a standard form. A president or prime minister is commander in chief. A defence minister, who in many countries may not be a serving officer, heads a ministry that writes the budget and buys equipment. The most senior officer advises them and passes their orders down. A legislature approves the budget each year, and its committees can summon generals to answer questions. The arrangement depends on habits as much as on law. Officers have to accept orders from people who have never served, and politicians have to refrain from using the army against their rivals at home.",
              "Today", "The whole world", WORLD, 1.2,
              "The map's own layer is switched on: armed forces personnel in each country, from the World Bank through Our World in Data. The darker the country, the more people it keeps under arms.",
              [S(W + "Civilian_control_of_the_military", "Civilian control of the military"), S(W + "Commander-in-chief", "Commander-in-chief")],
              rows=["personnel"]),
         step("No Declared War Since 1942",
              "The United States Constitution gives Congress the power to declare war and makes the president commander in chief. Congress has declared war eleven times, in five wars. The last three declarations were on 5 June 1942, against Bulgaria, Hungary and Romania. Since then American forces have fought in Korea, Vietnam, Iraq, Afghanistan and many smaller actions on a president's order, sometimes backed by a looser vote of Congress called an authorisation to use force. In 1973 Congress passed the War Powers Resolution over a presidential veto. It requires a president to report within 48 hours of sending forces into hostilities and to withdraw them within 60 days unless Congress approves. Presidents of both parties have disputed that it binds them, and Congress has never used it to end a war. The power to start one now rests in practice with the president.",
              "1942–today", "Washington", [-77.02, 38.89], 9.5,
              "Ringed circles: the White House and the Capitol, about two and a half kilometres apart.",
              [S(W + "Declaration_of_war_by_the_United_States", "Declarations of war by the United States"), S(W + "War_Powers_Resolution", "War Powers Resolution")],
              pl=["wh", "congress"]),
         step("Where the Army Rules",
              "In some states the chain runs the other way, and the army commands the government. Myanmar's generals wrote a constitution in 2008 that reserves a quarter of the seats in parliament for serving officers, enough to block any amendment. When their party lost an election badly, they arrested the elected leaders on 1 February 2021 and took power. Pakistan's army removed civilian governments in 1958, 1977 and 1999 and has ruled directly for nearly half the years since independence. In Africa, soldiers took power in Mali in 2020 and 2021, in Chad, Guinea and Sudan in 2021, in Burkina Faso in 2022, and in Niger and Gabon in 2023. An army is the one body in a country organised to take over the others. Whether it does depends on its officers, since no outside body can stop it.",
              "1958–2023", "Africa and South Asia", [45, 15], 2.2,
              "Outlined: the states named in the slide. Ringed circles: the army headquarters at Rawalpindi and the command in Naypyidaw.",
              [S(W + "2021_Myanmar_coup_d%27%C3%A9tat", "The 2021 coup in Myanmar"), S(W + "Military_coups_in_Pakistan", "Military coups in Pakistan"), S(W + "Coup_Belt", "The coups of 2020 to 2023")],
              add=["MMR", "PAK", "MLI", "TCD", "GIN", "SDN", "BFA", "NER", "GAB"], pl=["pkghq", "mmr"]),
     ]},
    {"id": "chain", "part": 3, "title": "From the President to the Soldier",
     "kick": "Three states account for half of the world's military spending. Each runs its chain of command differently.",
     "sum": "This chapter follows an order downward in the United States, China and Russia, the three largest spenders. They were chosen because most of the forces on the map are theirs or their allies'.<br><br>The three share a feature that is easy to miss. In each one, the people who build and train the forces are separate from the people who command them in action. An army, a navy and an air force each recruit, train and equip. Regional commands then borrow units from all of them and fight with the mixture. The last slide covers the armed bodies that sit outside this chain altogether.",
     "rec": "In the United States, orders go from the president through the defence secretary to regional commanders. China's army answers to the Communist Party, and Russia's to the president through the General Staff.",
     "src": [CRS_CMD],
     "steps": [
         step("The United States: Two Chains",
              "The United States has six armed services: the Army, Navy, Marine Corps, Air Force, Space Force and Coast Guard. They do not fight wars as services. Under a law of 1986, the Goldwater-Nichols Act, each service recruits, trains and equips its forces and then hands them to a combatant command. Orders to fight run from the president to the Secretary of Defense and straight to the commander of that command. The Joint Chiefs of Staff, the heads of the services, advise the president and command nothing. In 2025 there were eleven combatant commands. Seven divided the globe and space by region, and four handled tasks such as nuclear forces and transport. In December 2025 the Washington Post reported a Pentagon plan to merge them into eight. Any change is made in a classified document the president signs, the Unified Command Plan.",
              "1986–2025", "The United States", [-110, 36], 2.6,
              "Ringed circles: the White House, the Department of Defense, and four combatant commands: Indo-Pacific Command in Hawaii, Central Command in Florida, Strategic Command in Nebraska and European Command in Germany. Lines: the chain of command to each.",
              [CRS_CMD, UCP, S(W + "Goldwater%E2%80%93Nichols_Act", "Goldwater-Nichols Act of 1986"), S(W + "Unified_combatant_command", "Unified combatant command")],
              pl=["wh", "pentagon", "indopacom", "centcom", "stratcom", "eucom"],
              arcs=[[WASH, [-157.91, 21.39]], [WASH, [-82.50, 27.85]], [WASH, [-95.91, 41.12]], [WASH, [9.08, 48.74]]]),
         step("China: The Party's Army",
              "China's forces are called the People's Liberation Army. They were founded in 1927 as the armed wing of the Chinese Communist Party, more than twenty years before the party governed China, and they remain the party's army. Command belongs to the Central Military Commission, a party body. Its chairman since 2012 has been Xi Jinping, who is also the party's general secretary and China's president. The defence ministry carries out diplomacy and has no command role. Inside each unit a political officer shares authority with the commander and reports through party channels. In 2016 the commission replaced seven military regions with five theatre commands, each responsible for one direction of possible war. It also commands the missile force and, since 2018, the People's Armed Police, an internal security force of several hundred thousand.",
              "1927–2018", "China", [108, 34], 3.0,
              "Outlined: China. Ringed circle: the Central Military Commission, in Beijing.",
              [S(W + "Central_Military_Commission_(China)", "Central Military Commission of China"), S(W + "People%27s_Liberation_Army", "People's Liberation Army"), S(W + "People%27s_Armed_Police", "People's Armed Police")],
              add=["CHN"], pl=["cmc"]),
         step("Russia: The President and the General Staff",
              "Russia's constitution makes the president Supreme Commander-in-Chief. Below the president are the defence minister and the Chief of the General Staff, the most senior officer, who unlike the American Joint Chiefs does direct operations. The General Staff plans a campaign and passes orders to the military districts, which command the army, air and naval forces on their territory. Since March 2024 there have been five: Leningrad, Moscow, Southern, Central and Eastern. The parliament has little part. The upper house approved the use of forces abroad in February 2022 on the day the president requested it, and by a unanimous vote. Russia also keeps a National Guard of several hundred thousand, formed in 2016 from interior troops. It reports to the president directly and stands outside the army's chain.",
              "2016–2024", "Russia", [60, 58], 2.2,
              "Outlined: Russia. Ringed circles: the Kremlin, and the Ministry of Defence and General Staff, in Moscow.",
              [S(W + "General_Staff_of_the_Armed_Forces_of_the_Russian_Federation", "General Staff of the Russian armed forces"), S(W + "Military_districts_of_Russia", "Military districts of Russia"), S(W + "National_Guard_of_Russia", "National Guard of Russia")],
              add=["RUS"], pl=["kremlin", "rugs"]),
         step("The Armed Bodies Outside the Army",
              "A count of a country's army leaves out several kinds of armed body. Many states keep a second force for use at home, such as France's gendarmerie, China's armed police and Russia's National Guard. Most keep reserves, former soldiers who can be recalled. In 2019 the Pew Research Center found that fewer than a third of countries still drafted their citizens. Governments also hire companies. Private contractors working for the United States guarded convoys and bases in Iraq and Afghanistan, and in 2007 guards employed by the firm Blackwater shot dead 17 civilians in a Baghdad square. Russia used the Wagner Group in Ukraine, Syria and Africa until its owner led a mutiny in June 2023 and died in an aircraft crash two months later. A unit of the defence ministry called the Africa Corps then took over its work in Africa. A contractor is outside the military courts and the chain of rank that bind a soldier.",
              "2007–2023", "The whole world", WORLD, 1.2,
              "No country is shaded, because this slide describes kinds of force found in most states.",
              [S("https://www.pewresearch.org/short-reads/2019/04/23/fewer-than-a-third-of-countries-currently-have-a-military-draft-most-exclude-women/", "Pew Research Center, countries with a military draft (April 2019)"), S(W + "Nisour_Square_massacre", "Nisour Square massacre"), S(W + "Wagner_Group", "Wagner Group"), S(W + "Africa_Corps_(Russia)", "Africa Corps")],
              pins=[[44.36, 33.30, "Baghdad, 2007"], [39.71, 47.24, "Rostov-on-Don, June 2023"]]),
     ]},
    {"id": "nuclear", "part": 3, "title": "The Nuclear Chain",
     "kick": "Nine states hold about 12,187 nuclear warheads. In most of them, one person can order their use.",
     "sum": "Nuclear weapons have a chain of command of their own, shorter than the one for any other weapon. It was built for speed. A missile fired from a submarine can reach its target in under half an hour, so each nuclear state has arranged for a decision to be taken and passed on within minutes.<br><br>This chapter gives the count, state by state, then describes who may give the order, and ends with the American bombs kept on the soil of five other countries.",
     "rec": "The United States and Russia hold about 86 per cent of all nuclear warheads. The American president can order their use without anyone else's consent.",
     "src": [NUKE, NUKE_CH],
     "steps": [
         step("Nine States, 12,187 Warheads",
              "SIPRI's count for January 2026 is 12,187 nuclear warheads in nine states. Russia has an estimated 5,420 and the United States 5,042, together about 86 per cent of the total. China has 620, about 20 more than a year earlier. India has 190, Pakistan 170, Israel 90 and North Korea about 60. France and the United Kingdom hold the rest, a little under 600 between them. Of the world total, 9,745 are in military stockpiles for possible use, and the others are retired and waiting to be taken apart. About 4,012 are deployed, meaning fitted to missiles or kept at bomber bases. Between 2,100 and 2,200 of those are on high alert, ready to be launched within minutes, and nearly all of them are American or Russian. Israel has never confirmed that it has any.",
              "January 2026", "The nine nuclear-armed states", WORLD, 1.2,
              "The map's own layers are switched on: nuclear warheads held by each state, from the Federation of American Scientists through Our World in Data, with storage sites, test sites and missile launch sites. Outlined: the nine states.",
              [NUKE, NUKE_CH, S("https://www.kyivpost.com/post/84340", "Kyiv Post on SIPRI's figures for Russia (June 2026)")],
              add=NINE, rows=["warheads", "storage", "k_nuclear"], pl=["sipri", "fas"]),
         step("One Person's Order",
              "In the United States the president alone can order a nuclear strike. A military aide carries a briefcase with the plans and the means to send an order wherever the president goes. The order goes to the Pentagon's command centre and on to the crews. No vote of Congress is needed, and no other official's consent. Officers must check that the order truly comes from the president, and they have no power to overrule it. Russia divides the step among three briefcases, held by the president, the defence minister and the Chief of the General Staff. In Britain the Prime Minister decides, and each of the four missile submarines carries a sealed handwritten letter from the Prime Minister saying what to do if the government has been destroyed. India and Pakistan each have a council chaired by the prime minister. The procedures were designed to make sure an order is carried out quickly.",
              "Today", "Washington, Moscow and London", [-20, 50], 2.2,
              "Ringed circles: the White House, Strategic Command in Nebraska, the Kremlin, the Russian General Staff, the Ministry of Defence in London and the Élysée Palace in Paris.",
              [S(W + "Nuclear_football", "The American president's briefcase"), S(W + "Cheget", "Cheget: the Russian briefcases"), S(W + "Letters_of_last_resort", "Letters of last resort"), S(W + "National_Command_Authority_(Pakistan)", "Pakistan's National Command Authority")],
              pl=["wh", "stratcom", "kremlin", "rugs", "ukmod", "elysee"]),
         step("Bombs Kept Abroad",
              "Some nuclear weapons are stored in countries that do not own them. The Federation of American Scientists estimates that the United States keeps roughly 100 nuclear bombs of a type called the B61 at six air bases in five NATO countries: Belgium, Germany, Italy, the Netherlands and Turkey. The bombs stay in American custody in underground vaults. In a war, and on the American president's order, some would be loaded onto the host country's own aircraft and dropped by its own pilots. NATO calls this nuclear sharing. The five hosts have all promised, under the Non-Proliferation Treaty, never to acquire nuclear weapons, and the United States has promised never to transfer them. Both governments hold that no transfer takes place unless war has begun. A base in eastern England, Lakenheath, was added in 2022 to the list of storage sites being rebuilt.",
              "Today", "Western Europe and Turkey", [14, 46], 3.6,
              "The map's own layer is switched on: nuclear weapons storage sites as the Nuclear Notebook states them. Outlined: the five host countries.",
              [FAS_EU, FAS_SHARE, S("https://fas.org/blogs/security/2022/04/lakenheath-air-base", "Federation of American Scientists, Lakenheath added to storage site upgrades (April 2022)")],
              add=["BEL", "DEU", "ITA", "NLD", "TUR"], rows=["storage"], pl=["fas"]),
     ]},
    # ============================================================================================ PART 4
    {"id": "money", "part": 4, "title": "Who Pays and Who Is Paid",
     "kick": "The chain of command runs on public money. It passes from taxpayers through a ministry to a few dozen companies.",
     "sum": "A defence ministry is a state's largest buyer. It pays wages and pensions, and it buys aircraft, ships and missiles that only a handful of firms can build and that only governments may buy.<br><br>That gives the arms business an unusual shape. In each country there is one main customer and a few suppliers, and the same people often work for both in turn. This chapter follows the money: how a budget is set, which companies receive it, which states sell to which, and how well the spending can be checked.",
     "rec": "The hundred largest arms makers sold 766 billion dollars of arms in 2025. The United States supplied 42 per cent of the world's arms exports, and its defence department has never passed an audit.",
     "src": [MILEX, TOP100, ARMS],
     "steps": [
         step("The Budget",
              "A military budget starts in the defence ministry. Each service lists what it wants, the minister trims the list, and the government sends it to the legislature for a vote. In the United States the vote is taken every year in two laws, one that sets policy and one that releases the money. The total is large enough to shape the rest of public spending. SIPRI puts the world average at 6.9 per cent of all government spending in 2025. The burden varies widely. Ukraine spent an estimated 40 per cent of its whole economy on its forces, and Russia an estimated 7.5 per cent. American spending fell in 2025 because Congress approved no new military aid for Ukraine. For 2026 it has approved more than 1,000 billion dollars, and the president's proposal for 2027 is 1,500 billion.",
              "2025–2027", "The whole world", WORLD, 1.2,
              "The map's own layer is switched on: military spending as a share of all government spending, from SIPRI through Our World in Data.",
              [MILEX, MILEX_PDF, S("https://www.defensenews.com/global/2026/04/27/global-military-spending-surges-and-reaches-record-high/", "Defense News on SIPRI's figures (April 2026)")],
              rows=["spend_gov"], pl=["pentagon", "congress"]),
         step("The Arms Makers",
              "SIPRI ranks the hundred companies with the largest sales of weapons and military services. In 2025 they sold 766 billion dollars' worth, the most it has recorded. Thirty-eight of them are American, and they took 352 billion, or 46 per cent. Lockheed Martin was first with 68.3 billion dollars. RTX was second. Third was Rostec, a holding company owned by the Russian state, with 40.3 billion. Britain's BAE Systems was fourth with 37.7 billion. Northrop Grumman, General Dynamics and Boeing followed, and the Chinese state aircraft group AVIC was eighth. Two patterns show in the list. In Russia and China the largest makers belong to the government. In the United States and Britain they are private companies whose main customer is their own government, which also decides who else they may sell to.",
              "2025", "The United States, Europe and China", [-20, 45], 2.2,
              "Ringed circles: the eight largest arms makers of 2025 that SIPRI names, at their head offices, and SIPRI in Stockholm.",
              [TOP100, TOP100_FS], pl=["lockheed", "rtx", "rostec", "bae", "northrop", "gd", "boeing", "avic", "sipri"]),
         step("The Arms Trade",
              "Weapons cross borders only with a government's permission. SIPRI measures the trade in five-year blocks. From 2021 to 2025 the United States supplied 42 per cent of all major arms exported, up from 36 per cent in the five years before. France supplied 9.8 per cent, Russia 6.8, Germany 5.7 and China 5.6. Together the five made 70 per cent of all exports. The largest buyers were Ukraine, with 9.7 per cent of imports, then India, Saudi Arabia, Qatar and Pakistan. An American sale is arranged by the government. The State Department approves it and notifies Congress, which has 30 days to pass a law blocking it. Congress has never succeeded in blocking a sale this way. In 2019 it voted to stop sales to Saudi Arabia, and the president vetoed the votes. A sale ties the buyer to the seller for decades, because spare parts, software and training come from the same source.",
              "2021–2025", "The whole world", WORLD, 1.2,
              "Outlined: the five largest exporters and the five largest importers of major arms from 2021 to 2025.",
              [ARMS, ARMS_PDF, S("https://www.timesofisrael.com/israel-surpassed-uk-as-7th-largest-global-arms-exporter-report-shows/", "Times of Israel on SIPRI's export shares (March 2026)"), S(W + "Arms_Export_Control_Act", "Arms Export Control Act")],
              add=["USA", "FRA", "RUS", "DEU", "CHN", "UKR", "IND", "SAU", "QAT", "PAK"], pl=["sipri"]),
         step("Books That Cannot Be Checked",
              "The United States Department of Defense has been audited in full every year since 2018. In November 2026 its inspector general reported the ninth result, the same as the first eight: the auditors could not give an opinion, because the department could not produce records to support its accounts. The audit covered more than 4.8 trillion dollars in assets. Of 25 parts of the department that report separately, 14 passed, the first time a majority has. The department says it aims to pass in 2028. The people who spend the money and the people who receive it also overlap. In 2021 the Government Accountability Office found that 14 large contractors employed 1,718 former senior or purchasing officials of the department who had left it since 2014. A good deal of the budget cannot be examined at all, because programmes classified as secret are published only as totals.",
              "2018–2026", "Washington", [-77.10, 38.89], 9.0,
              "Ringed circles: the Department of Defense, its inspector general, the Government Accountability Office and Congress.",
              [AUDIT, S("https://justthenews.com/government/federal-agencies/pentagon-fails-financial-audit-ninth-consecutive-fiscal-year", "Just the News, Pentagon fails audit for the ninth year (November 2026)"), GAO],
              pl=["pentagon", "dodig", "gao", "congress"]),
     ]},
    # ============================================================================================ PART 5
    {"id": "whole", "part": 5, "title": "The Whole Structure in One View",
     "kick": "From the Charter down to a squad of ten, the structure has the same weakness at each level: the body that holds the weapons is checked mainly by itself.",
     "sum": "The story has gone down five levels. The world's rules ban war and limit how it is fought. Alliances join armies under shared commands. National governments hold the forces. Commands and units carry out orders. And a stream of public money pays for all of it.<br><br>This last chapter puts the levels side by side and then lists what the structure leaves unchecked. When the story is closed, the map's own layers return. The bases, ships, warheads and budgets on it are the working parts of the structure described here.",
     "rec": "",
     "src": [],
     "steps": [
         step("Five Levels, Top to Bottom",
              "At the world level, the Charter bans the use of force and the Geneva Conventions limit how it is used. The Security Council can authorise a war and has no army. The United Nations borrows about 60,000 peacekeepers. At the alliance level, NATO joins 32 states under a command an American general heads, and looser pacts are centred on Moscow, Beijing and Washington. At the national level, a head of state commands, a ministry pays, and a general staff plans. Below it, regional commands direct the units, which are stacked from squads of ten to corps of fifty thousand. Under every level is the money, 2,887 billion dollars in 2025, a third of it American. Authority is meant to flow from the top of this list to the bottom. The forces and the money are at the national level, and that is where the decisions are made.",
              "Today", "The whole world", WORLD, 1.2,
              "Ringed circles: the bodies that carry the most weight in the story, at their seats.",
              [CHARTER, MILEX, PK_RANK], top=True),
         step("What the Structure Leaves Unchecked",
              "Each level has a check written into it, and each check has a gap that this story has shown. The Security Council is meant to judge whether a war is lawful, and five states can veto its judgement of themselves. The International Criminal Court is meant to try war crimes, and the largest powers are not members. Treaties are meant to limit weapons, and a state may leave one on six months' or a year's notice, as five did with the landmine ban. Legislatures are meant to decide on war, and the United States Congress has not declared one since 1942. Auditors are meant to follow the money, and the largest defence department has failed nine audits in nine years. The checks that still work are mostly national ones: a parliament that votes, a court that rules, a press that reports. They exist in some states and are absent in others.",
              "Today", "The whole world", WORLD, 1.2,
              "The map's own layer is switched on: wars still being fought, or ended since 2020, from Wikipedia's list of wars by death toll.",
              [VETO, ICC125, MINES, S(W + "Declaration_of_war_by_the_United_States", "Declarations of war by the United States"), AUDIT],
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
<li>"Less than one five-hundredth" compares the peacekeeping budget of 5.4 billion dollars with world military spending of 2,887 billion.</li>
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
