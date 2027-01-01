# -*- coding: utf-8 -*-
"""Founding years and headcounts found in round 12 (1 January 2027), laid over the entries after prose.py has run.
a, z: first and last year. ay: wording shown when only a rough date is known. ppl: number used to size a marker, left out
when the only figure is the staff of a whole agency or company. pt: wording shown. src: [label, url]. fix: [old, new] text."""
W = "https://en.wikipedia.org/wiki/"
F = {
 "moondust": dict(a=1957, z=1987, src=["A Different Perspective, on the Moon Dust papers, 2024", "https://kevinrandle.blogspot.com/2024/03/aaro-and-project-moon-dust.html"], fix=["The work was run", "The task was added to an Air Force unit's duties in 1957, and by July 1987 the service said that the name no longer existed. The work was run"]),
 "metabunk": dict(a=2010, src=["Metabunk, fourth anniversary post", "https://www.metabunk.org/goto/post?id=139403"], fix=[" Its founding year was not confirmed.", " The forum opened in December 2010."]),
 "ncas": dict(a=1987, src=["About NCAS", "https://www.ncas.org/p/about-ncas.html"]),
 "npi": dict(a=2023, ppl=344, pt="About 344 volunteers in early 2024", src=["UFO Community Blueprint, New Paradigm Institute", "https://issuu.com/saucerspin/docs/ufocommunityblueprint"]),
 "ifex": dict(a=2016, src=["University of Würzburg, IFEX was founded", "https://www.uni-wuerzburg.de/ifex/meldungen/single/news/ifex-was-founded/"]),
 "sufs": dict(a=2022, ppl=34, pt="3 officers and an advisory board of 31. Membership was not found.", src=["Ralph Bunche Institute, Mike Cifone", "https://ralphbuncheinstitute.org/?p=81419"]),
 "cadors": dict(a=1985, src=["Transport Canada, Aviation Safety Letter 2/2021", "https://tc.canada.ca/en/aviation/publications/aviation-safety-letter/issue-2-2021/civil-aviation-daily-occurrence-reporting-system-cadors"]),
 "auforn": dict(a=1998, u=1, src=["The Oz Files, February 2015", "https://theozfiles.blogspot.com/2015/02/the-national-spotlight-on-ufos-by-bill.html"]),
 "hakui": dict(a=1996, src=["Salon, May 2001", "https://www.salon.com/2001/05/31/noto/"], fix=[" The opening year was not in the sources read.", " It opened in July 1996."]),
 "capilla": dict(a=2013, src=["InfoNegocios, February 2018, on the sixth festival", "https://infonegocios.info/plus/capilla-del-monte-se-toma-en-serio-el-festival-alienigena-una-fiesta-de-otro-mundo"]),
 "disclosure": dict(a=2024, src=["Liberation Times, June 2024", "https://liberationtimes.squarespace.com/home/new-ufo-political-action-group-to-support-pro-uap-candidates-in-2024-elections"], fix=[" Its founding year was not found.", " It was launched in June 2024 as the UAP Disclosure Fund."]),
 "zare": dict(a=1992, z=2022, ppl=12, pt="About 12 members", src=["Deník, on Vladimír Šiška", "https://www.denik.cz/vesmir/ufo-cesko-vladimir-siska.html"],
   fix=["Projekt Záře, which means glow, is the place Czechs usually turn to with a sighting, since no ministry or institute takes them. Vladimír Šiška has led its small team of investigators for decades. Šiška says it receives about 100 reports a year. About 40 per cent are explained, just over half are closed because there is too little to go on, and between 2 and 10 per cent remain open. The country's sceptics' club and its astronomers argue with it in public, on fairly friendly terms. Its founding year was not confirmed.",
        "Projekt Záře, which means glow, was for thirty years the place Czechs usually turned to with a sighting, since no ministry or institute took them. Vladimír Šiška founded it in 1992 and led its team of about a dozen investigators until it ended in 2022. Šiška said it received about 100 reports a year. About 40 per cent were explained, just over half were closed because there was too little to go on, and between 2 and 10 per cent remained open. The country's sceptics' club and its astronomers argued with it in public, on fairly friendly terms."]),
 "uapcheck": dict(ppl=128, pt="128 members in 24 countries, by its own list", src=["UAP Check, team", "https://www.uapcheck.com/team/"]),
 "apro": dict(ppl=1500, pt="1,500 members at its peak in 1967", src=["UFO Visitors, list of groups, 2015", "https://ufovisitors.blogspot.com/2015/05/ufo-groups-organizations.html"]),
 "euroufo": dict(ppl=100, pt="About 100 researchers from 18 countries (2015)", src=["UFO Visitors, list of groups, 2015", "https://ufovisitors.blogspot.com/2015/05/ufo-groups-organizations.html"]),
 "asfan": dict(ppl=20, pt="About 20 members in 2010", src=["Adevărul, 2010", "https://adevarul.ro/stil-de-viata/foto-romanii-care-cauta-ozn-uri-1071977.html"]),
 "afsca": dict(ppl=5000, pt="More than 5,000 members in 24 countries at its peak", src=["Wikipedia, Amalgamated Flying Saucer Clubs of America", W + "Amalgamated_Flying_Saucer_Clubs_of_America"]),
 "rael": dict(ppl=55000, pt="About 55,000 by a scholar's estimate in 2003. The movement claimed 60,000 in the early 2010s, which other scholars doubted.", src=["Wikipedia, Raëlism", W + "Ra%C3%ABlism"]),
 "heaven": dict(ppl=39, pt="39 in March 1997, after several hundred followers in the 1970s", src=["Wikipedia, Heaven's Gate", W + "Heaven%27s_Gate_(religious_group)"]),
 "robertson": dict(ppl=6, pt="6 members", src=["Wikipedia, Robertson Panel", W + "Robertson_Panel"]),
 "fswp": dict(ppl=5, pt="5 members", src=["David Clarke, Flying Saucer Working Party", "https://drdavidclarke.co.uk/secret-files/flying-saucer-working-party/"]),
 "csila": dict(ppl=13, pt="13 scientists, engineers and writers in September 1952", src=["Sign Historical Group, CSI Los Angeles", "https://www.project1947.com/shg/csi/csiintro.html"]),
 "csi": dict(ppl=125, pt="About 125 fellows", src=["Wikipedia, Committee for Skeptical Inquiry", W + "Committee_for_Skeptical_Inquiry"]),
 "aether": dict(pt="Thousands worldwide, by a scholar's estimate in 2011", src=["Wikipedia, Aetherius Society", W + "Aetherius_Society"]),
 "curo": dict(pt="Thousands of members in the mid-1980s. No recent count was found."),
 "uapmed": dict(pt="3 founding members are named. No total was found.", ay="active by 2023"),
 "ufoil": dict(ay="founded in the early 1970s, closing year not found"),
 "icice": dict(ay="founded in the 1980s and since closed"),
 "apen": dict(ay="active from the mid-1970s into the 1980s"),
 "ufosoc_ie": dict(ay="founded after 1996"),
 "hungary": dict(ay="files from the 1950s to 1992"),
 "cufom": dict(ay="founded about 2009", src=["MeteoWeb, October 2013", "https://www.meteoweb.eu/2013/10/ufo-ufologi-e-alieni-sconcertanti-immagini-di-un-disco-volante-mostrate-al-congresso-c-ufo-m/232584/"]),
 "aiaa": dict(ay="active by 2023", src=["Aerospace America, December 2023", "https://aerospaceamerica.aiaa.org/year-in-review/u-s-government-studies-hearings-highlight-increasing-awareness-of-uap-as-an-aerospace-safety-concern"]),
 "uapafrique": dict(ay="active by 2024"),
}
# Whole bodies, of which UFO work is a small and uncounted part. These never size a marker.
for k, n, t in [("fbi", "About 38,000 staff", "Federal_Bureau_of_Investigation"), ("dia", "About 17,000 staff", "Defense_Intelligence_Agency"), ("afosi", "About 3,000 staff, 2,000 of them special agents,", "Air_Force_Office_of_Special_Investigations"),
  ("nga", "About 14,500 staff", "National_Geospatial-Intelligence_Agency"), ("nro", "About 3,000 staff (2007)", "National_Reconnaissance_Office"), ("nara", "2,424 staff (2025)", "National_Archives_and_Records_Administration"),
  ("doe", "14,382 civil servants (2018)", "United_States_Department_of_Energy"), ("dhs", "About 260,000 staff", "United_States_Department_of_Homeland_Security"), ("usaf", "About 322,000 people on active duty", "United_States_Air_Force"),
  ("mitre", "More than 9,000 staff (2022)", "Mitre_Corporation"), ("lockheed", "About 123,000 staff (2025)", "Lockheed_Martin"), ("northrop", "About 95,000 staff (2025)", "Northrop_Grumman"), ("rtx", "About 180,000 staff (2025)", "RTX_Corporation")]:
    F[k] = dict(pt=n + " in the whole " + ("company" if k in ("mitre", "lockheed", "northrop", "rtx") else "body") + ". No count of those on UFO matters was found.", src=["Wikipedia, " + t.replace("_", " "), W + t])

SAY = {
 "sufs": "It was set up in early 2022 and has three officers and an advisory board of 31.",
 "uapcheck": "Its site lists 128 members in 24 countries.",
 "apro": "At its peak in 1967 it had 1,500 members.",
 "euroufo": "A list of 2015 put it at about 100 researchers from 18 countries.",
 "asfan": "It had about 20 members in 2010.",
 "afsca": "At its height it had more than 5,000 members in 24 countries.",
 "rael": "One scholar estimated about 55,000 members in 2003.",
 "robertson": "The panel had six members.",
 "fswp": "Five people sat on it, from the technical intelligence branches of the three services and the ministry.",
 "csila": "Thirteen scientists, engineers and writers were doing its work in September 1952.",
 "csi": "About 125 people are fellows of the committee.",
 "ncas": "The society was founded in 1987.", "ifex": "The university founded it in September 2016.",
 "cadors": "The database was started in 1985.", "auforn": "It was formed in 1998.",
 "npi": "The institute was launched in 2023.",
 "fbi": "The bureau employs about 38,000 people.", "dia": "It employs about 17,000 people.", "afosi": "It has about 3,000 staff, 2,000 of them special agents.",
 "nga": "It employs about 14,500 people.", "nro": "In 2007 it described itself as an organisation of some 3,000 people.", "nara": "The whole archives had 2,424 staff in 2025.",
 "doe": "The department had 14,382 civil servants in 2018, and far more contractors.", "dhs": "The department employs about 260,000 people.", "usaf": "About 322,000 people are on active duty in it.",
 "mitre": "It had more than 9,000 staff in 2022.", "lockheed": "The company had about 123,000 staff in 2025.", "northrop": "The company had about 95,000 staff in 2025.", "rtx": "The company had about 180,000 staff in 2025.",
}

def add(E):
    D = {q["k"]: q for q in E}
    for k, f in F.items():
        q = D[k]
        for j in ("a", "z", "u", "ppl", "pt", "ay"):
            if j in f: q[j] = f[j]
        if "src" in f and all(s[1] != f["src"][1] for s in q["src"]): q["src"] = q["src"] + [f["src"]]
        if "fix" in f:
            t = "tx" if q.get("tx") else "d"; assert f["fix"][0] in q[t], k; q[t] = q[t].replace(*f["fix"])
        say = SAY.get(k)
        if say:
            t = "tx" if q.get("tx") else "d"; q[t] += " " + say
    assert set(SAY) <= set(F)
