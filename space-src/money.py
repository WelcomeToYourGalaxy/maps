# -*- coding: utf-8 -*-
"""Who Runs Space: the money and contracts box. Rows are (name, what it is, amount, link, directory key or None).
NASA's contracts are read from data/nasa_awards.json, a copy of a search of USAspending.gov made on 30 December 2026: the 60 largest NASA
contracts with any payment order since October 2025, by the amount committed since each began. Contracts for satellites that watch the
Earth, for Earth science and for an aircraft are left out (SKIP), because satellites are outside this map."""
import json, os
import common as C
HERE = os.path.dirname(os.path.abspath(__file__)) + "/data/"
AW = "https://www.usaspending.gov/award/"
DESC = {  # award number: (who, what, directory key)
 "NAS1510000": ("Boeing", "Building and looking after the American part of the International Space Station", "boeing"),
 "NNJ06TA25C": ("Lockheed Martin", "The Orion crew capsule", "lockheed"),
 "NNM07AB03C": ("Boeing", "The main stages of NASA's Moon rocket, the Space Launch System", "boeing"),
 "NAS1510110": ("Roscosmos", "Joint flights and seats to the space station, paid to Russia's space agency", "roscosmos"),
 "NNM07AA75C": ("Northrop Grumman", "The solid boosters of the Moon rocket", "northrop"),
 "NNK17MA01T": ("SpaceX", "Flights that carry crews to the space station", "spacex"),
 "NNM16AA02C": ("Aerojet Rocketdyne", "The main engines of the Moon rocket", "aerojet"),
 "80MSFC20C0034": ("SpaceX", "The Starship lander for crews on the Moon", "spacex"),
 "80MSFC20C0052": ("Boeing", "More main stages for the Moon rocket", "boeing"),
 "80NM0018F0615": ("Jet Propulsion Laboratory", "Europa Clipper, a craft on its way to a moon of Jupiter", "jpl"),
 "MSFC0199911DNAS800016": ("Lockheed Martin", "Fuel tanks for the space shuttle, which stopped flying in 2011", "lockheed"),
 "80MSFC23CA014": ("Blue Origin", "The Blue Moon lander for crews on the Moon", "blue"),
 "GSFC0198106DNAS526555": ("Association of Universities for Research in Astronomy", "Running the science of the Hubble telescope", "stsci"),
 "80MSFC18C0011": ("Amentum", "Engineers for NASA's Marshall centre", "amentum"),
 "NNH15CN76C": ("Northrop Grumman", "A living module for crews near the Moon", "northrop"),
 "NAS503127": ("Association of Universities for Research in Astronomy", "Running the science of the James Webb telescope", "stsci"),
 "80NM0021F0008": ("Jet Propulsion Laboratory", "Bringing rock samples back from Mars, a mission Congress ended in January 2026", "jpl"),
 "80NM0018F0850": ("Jet Propulsion Laboratory", "Running the deep space antennas", "jpl"),
 "80GSFC19C0063": ("Peraton", "Communications with craft near the Earth", "peraton"),
 "80KSC019C0013": ("Bechtel", "A second mobile launch tower for the Moon rocket", "bechtel"),
 "NNJ10TB01C": ("Collins Aerospace (Hamilton Sundstrand)", "Looking after the spacesuits used outside the space station", "collins"),
 "80MSFC22F0048": ("Johns Hopkins Applied Physics Laboratory", "Dragonfly, a flying probe for Saturn's moon Titan", "apl"),
 "NNM12AA82C": ("Boeing", "The upper stage of the Moon rocket", "boeing"),
 "MSFC0200308DNAS803060": ("Smithsonian Institution", "Running the Chandra X-ray telescope", None),
 "80NM0018F0616": ("Jet Propulsion Laboratory", "The Perseverance rover on Mars", "jpl"),
 "80JSC017C0006": ("KBR", "Running NASA's control rooms in Houston", "kbr"),
 "NNN10AA08T": ("Johns Hopkins Applied Physics Laboratory", "The Parker probe, which flies close to the Sun", "apl"),
 "80NM0020F0054": ("Jet Propulsion Laboratory", "A telescope that will look for asteroids that could hit the Earth", "jpl"),
 "80NM0018F0645": ("Jet Propulsion Laboratory", "Psyche, a craft on its way to a metal asteroid", "jpl"),
 "NNJ08JA02C": ("PAE Applied Technologies", "Looking after the buildings of NASA's Johnson centre", None),
 "NNS15AA77T": ("Syncom Space Services", "Running and repairing NASA's Stennis and Michoud sites", None),
 "NNN13D820T": ("Jet Propulsion Laboratory", "Running the deep space antennas, 2012 to 2018", "jpl"),
 "80GSFC22CA020": ("KBR", "Control rooms at NASA's Goddard centre", "kbr"),
 "80KSC018C0017": ("Amentum", "Day-to-day running of Kennedy Space Center", "amentum"),
 "80GSFC18C0120": ("Science Systems and Applications", "Electrical engineers for NASA's Goddard centre", None),
 "80GSFC26C0032": ("Blue Origin", "A craft to relay messages between Mars and the Earth", "blue"),
 "NNG17HP02C": ("KBR", "Control rooms at NASA's Goddard centre, earlier contract", "kbr"),
 "GSFC0200208DNAS502105": ("University of Arizona", "The main camera of the James Webb telescope", None),
 "80GSFC21CA007": ("Aerodyne", "Mechanical engineers for NASA's Goddard centre", None),
 "NNG12FD66C": ("Lockheed Martin", "OSIRIS-REx, the craft that brought back pieces of an asteroid", "lockheed"),
 "80JSC024CA002": ("SpaceX", "The craft that will steer the space station down into the sea", "spacex"),
 "NNN05AA02C": ("National Institute of Aerospace Technology, Spain", "Running the deep space antennas near Madrid", "madrid"),
 "NNJ04AA03C": ("Lockheed Martin", "Packing and preparing cargo for the space station", "lockheed"),
 "80GSFC17C0010": ("Trax International", "Stores and technical records at NASA's Goddard centre", None),
 "80NM0018F0652": ("Jet Propulsion Laboratory", "An instrument for the Roman telescope that blocks starlight to show planets", "jpl"),
 "80MSFC21F0224": ("Johns Hopkins Applied Physics Laboratory", "IMAP, a craft that studies the wind from the Sun", "apl"),
}
SKIP = {"NNG09HR00C", "NNG10XA05C", "NNG04HZ07C", "NNG10XA06C", "80NM0018F0710", "NNG11XA04C", "NNG15VE05D", "80GSFC24CA001", "80GSFC20C0044", "NNG08HZ00C", "NNG10XA01C", "80GSFC23CA044", "80NM0021F0037", "80AFRC18C0018"}


def bn(m, cur="$"):
    return "%s%.1f billion" % (cur, m / 1000.0) if m >= 1000 else "%s%d million" % (cur, round(m))


AWARDS = json.load(open(HERE + "nasa_awards.json"))
assert len(AWARDS) == 60 and {a["Award ID"] for a in AWARDS} == set(DESC) | SKIP and not set(DESC) & SKIP, {a["Award ID"] for a in AWARDS} ^ (set(DESC) | SKIP)
NASA = [(DESC[a["Award ID"]][0], DESC[a["Award ID"]][1] + ", since " + a["Start Date"][:4], bn(a["Award Amount"] / 1e6), AW + a["generated_internal_id"], DESC[a["Award ID"]][2]) for a in AWARDS if a["Award ID"] in DESC]

BUDGET = [  # million dollars, 2025: Novaspace figures as listed by New Space Economy, 26 January 2026
 ("United States", 77126), ("China", 20370), ("Japan", 6804), ("European Space Agency, European Southern Observatory and Eumetsat", 6763), ("Russia", 6324), ("France", 3611), ("European Union", 3311), ("Italy", 3280),
 ("Germany", 2642), ("India", 1794), ("United Kingdom", 1175), ("South Korea", 1167), ("Canada", 1113), ("Spain", 782), ("Australia", 612), ("United Arab Emirates", 574), ("Saudi Arabia", 530), ("Belgium", 407), ("Poland", 395),
 ("Turkey", 338), ("Luxembourg", 280), ("Netherlands", 280), ("Switzerland", 258), ("Iran", 218), ("Israel", 205), ("Taiwan", 186), ("Sweden", 180), ("Nigeria", 176), ("Brazil", 175), ("Norway", 141), ("Qatar", 120),
 ("Turkmenistan", 118), ("Czech Republic", 115), ("Finland", 110), ("Austria", 102), ("Portugal", 99), ("Vietnam", 99), ("South Africa", 96), ("Romania", 91), ("Argentina", 86), ("Greece", 81), ("Denmark", 78), ("Azerbaijan", 65),
 ("Singapore", 62), ("Thailand", 56), ("Egypt", 52), ("Hungary", 50), ("Bangladesh", 44), ("Ireland", 41), ("Kazakhstan", 36), ("New Zealand", 29), ("Ethiopia", 29), ("Oman", 29), ("Chile", 28), ("Pakistan", 27), ("Venezuela", 27),
 ("Belarus", 25), ("Morocco", 25), ("Angola", 25), ("Mexico", 23), ("Malaysia", 23), ("Philippines", 22), ("Algeria", 20), ("Colombia", 19), ("Laos", 17), ("Slovenia", 16), ("Uzbekistan", 14), ("Estonia", 11), ("Myanmar", 11)]
SHARED = {"European Space Agency, European Southern Observatory and Eumetsat", "European Union"}
GOVKEY = {"United States": None, "China": "cnsa", "Japan": "jaxa", "Russia": "roscosmos", "India": "isro"}

SECTIONS = [  # (title, explanation, rows)
 ("NASA's largest contracts", "The largest contracts NASA was still paying on in the year to December 2026, with the amount committed since each began. Each opens its public record.", NASA),
 ("Launches for the American military", "The United States Space Force shared out 54 launches on 4 April 2025, to be ordered by 2029.", [
   ("SpaceX", "28 launches", "$5.9 billion", C.NSSL3, "spacex"), ("United Launch Alliance", "19 launches", "$5.4 billion", C.NSSL3, "ula"), ("Blue Origin", "7 launches", "$2.4 billion", C.NSSL3, "blue")]),
 ("Europe's support for its rockets", "Agreed by France, Germany and Italy in November 2023.", [
   ("ArianeGroup", "The Ariane 6 rocket", "up to \u20ac340 million a year", C.ESF340, "arianegroup"), ("Avio", "The Vega C rocket", "\u20ac21 million a year", C.ESF340, "avio")]),
 ("Moon cars, cargo and mining", "Smaller orders that started a market of private Moon companies.", [
   ("Lunar Outpost", "A car for astronauts on the Moon, from NASA, May 2026", "$220 million", C.LTVNASA, "lunaroutpost"), ("Astrolab", "A car for astronauts on the Moon, from NASA, May 2026", "$219 million", C.LTVNASA, "astrolab"),
   ("Interlune", "Helium-3 from the Moon for Bluefors of Finland, 2028 to 2037, if Interlune can deliver it", "over $300 million", C.HE3, "interlune"), ("Interlune", "A machine to test gas collection from Moon soil, from NASA, May 2026", "$6.9 million", C.MINING, "interlune")]),
 ("All American federal contracts, by company", "Everything committed by every federal department from October 2007 to September 2026, as recorded on USAspending.gov. Secret contracts are not in the record.", [
   ("United Launch Alliance", "Mainly military launches", "$26.3 billion", C.USAS, "ula"), ("SpaceX", "$5.0 billion of it in the last year", "$19.5 billion", C.USAS, "spacex"), ("Blue Origin", "$1.6 billion of it in the last year", "$4.0 billion", C.USAS, "blue"),
   ("Axiom Space", "Spacesuits and a station module", "$604 million", C.USAS, "axiom"), ("Firefly Aerospace", "Moon cargo and launches", "$573 million", C.USAS, "firefly"), ("Astrobotic", "Moon cargo", "$573 million", C.USAS, "astrobotic"), ("Intuitive Machines", "Moon cargo", "$539 million", C.USAS, "intuitive")]),
 ("What the companies took in and lost in 2025", "From their published accounts, or from news reports for Blue Origin, which publishes none. SpaceX's figure includes its satellite internet and artificial intelligence businesses.", [
   ("SpaceX", "Lost $4.9 billion. Rockets and crew flights brought in about $4 billion", "$18.7 billion", C.SPXFIN, "spacex"), ("Blue Origin", "As reported in 2026", "about $800 million", C.BLUE10, "blue"), ("Rocket Lab", "Lost $198 million", "$602 million", C.RKLB25, "rocketlab"),
   ("Intuitive Machines", "Lost $83 million", "$210 million", C.LUNR25, "intuitive"), ("Firefly Aerospace", "Lost $298 million", "$160 million", C.FLY25, "firefly")]),
 ("What governments spent on space in 2025", "Every government in the source, civil and military together, satellites included. China's figure is an estimate.", [
   (n, "", bn(v), C.NOVACTY, GOVKEY.get(n)) for n, v in sorted(BUDGET, key=lambda x: -x[1])]),
]
NROWS = sum(len(s[2]) for s in SECTIONS)
