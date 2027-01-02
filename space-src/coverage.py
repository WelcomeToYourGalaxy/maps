# -*- coding: utf-8 -*-
"""Who Runs Space: how much of the industry the map covers, measured against lists made by other people.
MAJOR  every large thing named by four outside lists, each with the body or spaceport it is on this map ("@" = spaceport layer), or "" if it is missing
ALL    data/coverage.json: the open directory of New Space Tracker without its satellite-only entries, matched by name to the map
A list is never edited to fit the map. If a missing body is added to the map, write its name here and the figures follow."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__)) + "/data/"
# the space agency (or the body that does its work) of every government that spent 100 million dollars or more on space in 2025, from the Novaspace list in money.py
AGENCY = {"United States": "National Aeronautics and Space Administration", "China": "China National Space Administration", "Japan": "Japan Aerospace Exploration Agency", "European Space Agency, European Southern Observatory and Eumetsat": "European Space Agency",
 "Russia": "Roscosmos", "France": "Centre National d'Etudes Spatiales", "European Union": "European Union Agency for the Space Programme", "Italy": "Italian Space Agency", "Germany": "German Aerospace Center", "India": "Indian Space Research Organisation",
 "United Kingdom": "United Kingdom Space Agency", "South Korea": "Korea AeroSpace Administration", "Canada": "Canadian Space Agency", "Spain": "Spanish Space Agency", "Australia": "Australian Space Agency", "United Arab Emirates": "United Arab Emirates Space Agency",
 "Saudi Arabia": "Saudi Space Commission", "Belgium": "", "Poland": "Polish Space Agency", "Turkey": "Turkish Space Agency", "Luxembourg": "Luxembourg Space Agency", "Netherlands": "Netherlands Space Agency", "Switzerland": "Swiss Space Office", "Iran": "Iranian Space Agency",
 "Israel": "Israel Space Agency", "Taiwan": "Taiwan Space Agency", "Sweden": "Swedish National Space Agency", "Nigeria": "National Space Research and Development Agency", "Brazil": "Brazilian Space Agency", "Norway": "Norwegian Space Agency", "Qatar": "",
 "Turkmenistan": "Turkmenistan National Space Agency", "Czech Republic": "Czech Space Office", "Finland": "", "Austria": "Austrian Space Agency"}
# every organisation with a flight on the public launch calendar (data/launches.json)
LAUNCH = {"SpaceX": "SpaceX (Space Exploration Technologies)", "United Launch Alliance": "United Launch Alliance", "Rocket Lab": "Rocket Lab", "Arianespace": "Arianespace", "Blue Origin": "Blue Origin", "Avio S.p.A": "Avio", "Firefly Aerospace": "Firefly Aerospace",
 "Indian Space Research Organization": "Indian Space Research Organisation", "Mitsubishi Heavy Industries": "Mitsubishi Heavy Industries", "Isar Aerospace": "Isar Aerospace", "China Aerospace Science and Technology Corporation": "China Aerospace Science and Technology Corporation",
 "National Aeronautics and Space Administration": "National Aeronautics and Space Administration", "NASA": "National Aeronautics and Space Administration", "Relativity Space": "Relativity Space", "Russian Federal Space Agency (ROSCOSMOS)": "Roscosmos", "China National Space Administration": "China National Space Administration",
 "Japan Aerospace Exploration Agency": "Japan Aerospace Exploration Agency", "HyImpulse": "HyImpulse", "Payload Aerospace S.L.": "PLD Space", "MaiaSpace": "MaiaSpace", "Korea Aerospace Research Institute": "Korea Aerospace Research Institute", "Space One": "Space One", "Astra Space": "Astra",
 "Gilmour Space Technologies": "Gilmour Space Technologies", "Stoke Space": "Stoke Space", "Skyroot Aerospace": "Skyroot Aerospace", "Innospace": "Innospace", "Northrop Grumman Space Systems": "Northrop Grumman Space Systems", "Orienspace Technology": "Orienspace", "i-Space": "iSpace (Beijing Interstellar Glory)",
 "Agency for Defense Development": "", "Deep Blue Aerospace": "Deep Blue Aerospace", "Rocket Factory Augsburg": "Rocket Factory Augsburg", "Skyrora": "Skyrora", "Virgin Galactic": "Virgin Galactic", "European Space Agency": "European Space Agency", "Latitude": "Latitude", "Interstellar Technologies": "Interstellar Technologies",
 "National Center of Space Research": "Centre National d'Etudes Spatiales", "Orbex": "Orbex"}
# every holder of one of NASA's largest contracts (money.py)
NASAC = {"Boeing": "Boeing", "Lockheed Martin": "Lockheed Martin", "Roscosmos": "Roscosmos", "Northrop Grumman": "Northrop Grumman", "SpaceX": "SpaceX (Space Exploration Technologies)", "Aerojet Rocketdyne": "Aerojet Rocketdyne", "Jet Propulsion Laboratory": "Jet Propulsion Laboratory", "Blue Origin": "Blue Origin",
 "Association of Universities for Research in Astronomy": "", "Amentum": "Amentum", "Peraton": "Peraton", "Bechtel": "Bechtel", "Collins Aerospace (Hamilton Sundstrand)": "Collins Aerospace (Hamilton Sundstrand)", "Johns Hopkins Applied Physics Laboratory": "Johns Hopkins Applied Physics Laboratory",
 "Smithsonian Institution": "Smithsonian Astrophysical Observatory", "KBR": "KBR", "PAE Applied Technologies": "", "Syncom Space Services": "", "Science Systems and Applications": "Science Systems and Applications", "University of Arizona": "", "Aerodyne": "", "National Institute of Aerospace Technology, Spain": "National Institute of Aerospace Technology (INTA)", "Trax International": ""}


def measure(names, launches, budget, shared, nasa, norbit):
    """names: every organisation on the map. Returns the two shares and what they are made of."""
    provs = {launches["prov"][r["pr"]] for r in launches["rows"] if r["pr"] >= 0} - {"Unknown"}
    assert provs == set(LAUNCH), provs ^ set(LAUNCH)
    assert {n for n, v in budget if v >= 100} == set(AGENCY), {n for n, v in budget if v >= 100} ^ set(AGENCY)
    assert {r[0] for r in nasa} == set(NASAC), {r[0] for r in nasa} ^ set(NASAC)
    hit, miss = set(), set()
    for l in (AGENCY, LAUNCH, NASAC):
        for k, v in l.items():
            assert not v or v in names, (k, v)
            (hit if v else miss).add(v or k)
    C = json.load(open(HERE + "coverage.json", encoding="utf-8")); got = {r[1] for r in C["rows"] if r[1]}; lack = sum(not r[1] for r in C["rows"])
    for g in got: assert g[0] == "@" or g in names, g
    return {"maj": norbit + len(hit), "majn": norbit + len(hit) + len(miss), "morg": len(hit), "morgn": len(hit) + len(miss), "miss": sorted(miss), "sites": norbit, "nag": len(AGENCY), "nlp": len(set(LAUNCH.values())), "nco": len(NASAC),
            "all": len(got), "alln": len(got) + lack, "dsize": C["size"], "dout": C["satellite_only_left_out"], "din": len(C["rows"])}
