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
 "icice": dict(ay="founded in the 1980s and since closed"),
 "ufosoc_ie": dict(ay="founded after 1996"),
 "hungary": dict(ay="files from the 1950s to 1992"),
 "uapafrique": dict(ay="active by 2024"),
 # second search, 2 January 2027
 "fufora": dict(ppl=200, pt="About 200 members, 60 of them investigators", src=["FUFORA, about the association", "https://www.fufora.fi/yhdistys/info"]),
 "cisu": dict(ppl=68, pt="68 members on its own list", src=["CISU, list of members", "https://www.cisu.org/soci-del-cisu/"]),
 "gep": dict(ppl=140, pt="About 140 members, by its own count", src=["Exomagazin, the GEP introduces itself", "https://www.exomagazin.tv/deutsche-ufo-forschung-gep-e-v-stellt-sich-vor/"]),
 "degufo": dict(a=1993, ppl=57, pt="57 members, in an undated comparison of the German groups", src=["Sebastian Bartoschek, comparison of the German groups", "https://www.sebastian-bartoschek.de/ufos-im-vergleich/"], src2=["Psiram, DEGUFO", "https://www.psiram.com/de/index.php/DEGUFO"], fix=["German investigators founded this national association in the 1990s.", "German investigators founded this national association in June 1993."]),
 "cenap": dict(ppl=5, pt="3 to 5 active members, according to the GEP", src=["CENAP, German Wikipedia", "https://de.wikipedia.org/wiki/Centrales_Erforschungsnetz_au%C3%9Fergew%C3%B6hnlicher_Himmelsph%C3%A4nomene"]),
 "ufonorge": dict(ppl=800, pt="About 800 members, in an undated article", src=["Forskning.no, on the UFO movement", "https://forskning.no/a/1070609"]),
 "cobeps": dict(ppl=15, pt="About 15 investigators", src=["COBEPS, the investigators", "http://www.cobeps.org/fr/enqueteurs"]),
 "belmeld": dict(ppl=3, pt="3 volunteers in 2019", src=["21bis, November 2019, interview with Frederick Delaere", "https://21bis.be/2019/11/freaky-friday-frederick-delaere-coordinator-ufomeldpunt-rechtstreeks-bij-de-bron-zitten-is-de-beste-manier-om-met-ufos-bezig-te-zijn/"]),
 "sirius": dict(ppl=200, pt="Close to 200 members, in an undated newspaper report", src=["Hürriyet, on the Sirius centre", "https://www.hurriyet.com.tr/gundem/ufocular-geliyor-39063910"]),
 "dalian": dict(ppl=400, pt="More than 400 members in 2005", src=["Sina News, August 2005", "https://news.sina.com.cn/o/2005-08-02/07136586965s.shtml"]),
 "chengdu": dict(ppl=100, pt="Over 100 members, in an undated list", src=["Mufu astronomy forum, UFO organisations across China", "https://bbs.imufu.cn/thread-16876-1-1.html"]),
 "gsw": dict(ppl=500, pt="About 500 in 1979", src=["New York Times, January 1979, as copied by RR0", "https://rr0.org/time/1/9/7/9/01/14/CiaPapersDetailUfoSurveillance/index.html"]),
 "cei": dict(ppl=200, pt="Nearly 200 members in 1978 and 1979", src=["Ovniteca, Centro de Estudios Interplanetarios", "http://ovniteca.net/organizaciones/centro-de-estudios-interplanetarios-cei"]),
 "figu": dict(a=1975, ppl=300, pt="About 300 members by a newspaper's estimate, 37 of them active", src=["WOZ, on FIGU", "https://woz.ch/-5438"], src2=["Eduard Albert Meier, German Wikipedia", "https://de.wikipedia.org/wiki/Eduard_Albert_Meier"], fix=["founded in the late 1970s and based", "founded in 1975 and based"]),
 "unarius": dict(ppl=60, pt="About 60 local members in 1991. Home students brought it to fewer than 1,000 by a reporter's estimate. The group claimed 300,000.", src=["San Diego Reader, June 1991", "https://www.sandiegoreader.com/news/1991/jun/06/cover-latter-days-of-el-cajon-unarius/"]),
 "sse": dict(ppl=800, pt="About 800 members and associates in more than 45 countries", src=["Open Sciences, Society for Scientific Exploration", "https://opensciences.org/organizations/the-society-for-scientific-exploration"]),
 "aen": dict(ppl=32, pt="32 people on its list of members", src=["Ecology of the Unknown, members", "https://taegorov.wixsite.com/ecology-unknown/chleny-associacii"]),
 "rufors": dict(ppl=30, pt="30 members", src=["Cyclowiki, organisations that study anomalous phenomena", "https://cyclowiki.org/wiki/Циклопедия:Списки:Организации_по_изучению_аномальных_явлений"]),
 "nlcoal": dict(ppl=10, pt="A team of 10", ay="registered with the EU in 2023", src=["UAP Coalition Netherlands, the team", "https://uapcoalitienederland.nl/en/about-us/the-team/"], fix=[" Its founding year was not confirmed.", " A team of ten runs it. Its founding year was not found, and it entered the EU's register of lobbyists in October 2023."]),
 "aiaa": dict(a=2022, ppl=55, pt="55 to 60 members in 2023", src=["Roswell Daily Record, February 2023", "https://www.rdrnews.com/news/national/aiaa-seeks-answers-on-uap-topic/article_868bde0e-b24b-11ed-a797-b31191bd555d.html"], src2=["UAP News Center, on the AIAA committee", "https://uapnewscenter.com/uap-library/uap-research-organizations/american-institute-of-aeronautics-and-astronautics-uap-integrated-engagement-committee/"]),
 "zond": dict(pt="No figure for the group. About 15 people study such things in all of Ukraine.", src=["Hromadske, on Ukraine's anomaly researchers", "https://hromadske.ua/ru/posts/nlo-privideniya-i-krugi-na-polyah-kto-i-zachem-issleduet-anomalnye-yavleniya-v-ukraine"]),
 "igap": dict(pt="22 main contacts in 17 countries in 1959", src=["The Adamski Case, Get Acquainted Program", "https://www.the-adamski-case.nl/his-mission/global-reach/gap/"]),
 "contactint": dict(pt="Members in more than 30 countries in the 1980s. No total was found.", src=["Contact International, Encyclopedia of Occultism and Parapsychology", "https://www.encyclopedia.com/science/encyclopedias-almanacs-transcripts-and-maps/contact-international"]),
 "ufonesia": dict(a=2008, pt="Thousands of followers online in 2016", src=["detikTravel, November 2016", "https://travel.detik.com/travel-news/d-3336058/mengenal-komunitas-ufo-di-indonesia"], fix=["This Indonesian group appears in lists of UFO organisations next to the much larger BETA-UFO. Nothing more about it could be confirmed.", "Muhammad Irfan founded this Indonesian community in Bandung in January 2008, when BETA-UFO had already been going for ten years. It has no office and lives on a Facebook page and a busier WhatsApp group. A travel writer reported in 2016 that it reached thousands of people."]),
 "cbpdv": dict(a=1983, src=["Revista UFO, obituary of A. J. Gevaerd", "https://ufo.com.br/falece-a-j-gevaerd-um-dos-maiores-contribuidores-da-ufologia-de-todos-os-tempos/"]),
 "cufom": dict(a=2010, src2=["MeteoWeb, October 2013", "https://www.meteoweb.eu/2013/10/ufo-ufologi-e-alieni-sconcertanti-immagini-di-un-disco-volante-mostrate-al-congresso-c-ufo-m/232584/"], src=["C.UFO.M., who we are", "https://www.centroufologicomediterraneo.it/wp/chi-siamo/"]),
 "acern": dict(a=1997, src=["ACERN", "https://acern.com.au/"]),
 "aufosg": dict(a=1990, src=["UFO Evidence, newspaper article on Canadian groups", "http://www.ufoevidence.org/documents/doc1740.htm"], fix=["Jim Moroney, who worked in occupational health and safety, was the public face of this small group in Edmonton and", "Gord Kijek founded this group in Edmonton in 1990, and it went private in 1994. Jim Moroney, who worked in occupational health and safety, became its public face and"]),
 "disin": dict(a=2016, src=["Hindustan Times, August 2021", "https://iarf.res.in/wp-content/uploads/2021/08/IARF-The-truth-is-out-there-tales-India-UFO-investigators-Hindustan-Times.pdf"], fix=["when this group began.", "when this group began in January 2016."]),
 "spo": dict(a=2005, src=["UFO Portugal, a short history", "https://ufoportugal.blogspot.com/2019/03/um-pouco-de-historia-do-fenomeno-ovni.html"], fix=[" Its founding year and whether it still works were not confirmed.", " It was founded in February 2005. Whether it still works was not confirmed."]),
 "ufoil": dict(ay="founded in the early 1970s, closing year not found", src=["UFO Investigators League, Wikipedia", W + "UFO_Investigators_League"]),
 "citefa": dict(a=1991, z=1999, src=["CEFORA, on the release of the Argentine files", "https://www.cefora.com.ar/archivos/15"]),
 "aqu": dict(a=1997, src=["GARPAN, chronology of Quebec's UFO groups", "https://garpan.ca/wp-content/uploads/Chronologie-des-organisations-ufologiques-et-des-ufologues-du-Qu%C3%A9bec-par-Garpan1.pdf"], fix=[" Its founding year was not confirmed.", " It was founded in 1997."]),
 "soyuz": dict(a=1990, src=["Soyuzufocenter", "https://ufocenter.tb.ru/"], fix=["When controls eased, Azhazha", "When controls eased, in March 1990, Azhazha"]),
 "nautilus": dict(a=2001, src=["Fundacja Nautilus, about us", "https://www.nautilus.org.pl/o-nas.html"], fix=[" Its founding year was not confirmed.", " It was founded in 2001."]),
 "mora": dict(a=1990, z=1999, src=["MORA, a history", "https://anomalyresponse.com/history/MORA.html"]),
 "anomarch": dict(a=2003, src=["LibraryThing, December 2020", "https://blog.librarything.com/2020/12/tinycats-december-library-of-the-month-the-anomaly-archives-library/"], fix=[" Its founding year was not confirmed.", " It opened in 2003."]),
 "ufoprsa": dict(a=2000, src=["UFO Investigation Centre Australia, on New South Wales groups", "https://ufoicaustralia.blogspot.com/2014/12/the-new-south-wales-spotlight-on-ufos_11.html?m=1"]),
 "kgb": dict(ay="reports from 1984 to 1990", src=["Bagira, on the KGB's blue folder", "https://www.bagira.guru/ufo/sinyaya-papka-kgb-nablyudenie-nlo-v-sssr.html"], fix=[" The source gives no dates for when the collecting began.", " The incidents in the folder run from 1984 to 1990."]),
 "apen": dict(a=1974, z=1992, src=["Keith Basterfield, on British intelligence and UFO researchers, 2012", "https://ufos-scientificresearch.blogspot.com/2012/08/uk-intelligence-agencies-and-their.html"], fix=["The letters stopped in the 1980s.", "The last contact on record was in 1992."]),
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
 "fufora": "It has about 200 members, and 60 of them investigate reports.", "gep": "With about 140 members it is the largest of the German groups.", "cenap": "The GEP, once a partner, says that three to five people are active in it.",
 "ufonorge": "It has had about 800 members.", "cobeps": "About fifteen people investigate for it.", "belmeld": "Three volunteers were running it in 2019.", "dalian": "The society had more than 400 members in 2005.",
 "gsw": "In 1979 it had about 500 supporters, many of them scientists and engineers.", "cei": "It came close to 200 members at the end of the 1970s, a great many for a group of its kind.",
 "figu": "A Swiss newspaper put the membership at about 300, with 37 in the inner circle. The group has claimed 400 active members, which a Swiss expert on sects doubts.",
 "unarius": "A San Diego reporter counted about 60 local members in 1991 and guessed at fewer than 1,000 students in all, where the group's own literature claimed 300,000.",
 "aiaa": "The society's directors approved the committee in November 2022.", "igap": "A contact list of October 1959 names 22 people in 17 countries.",
 "cbpdv": "The centre dates from 1983.", "cufom": "It began in Benevento in March 2010 and took its present name two years later.", "acern": "The network dates from 1997.",
 "mora": "The group was formed in 1990 and was renamed OHMUFON in 1999.",
 "ufoprsa": "It started in August 2000 as the UFO Society of Western Sydney.",
}

def add(E):
    D = {q["k"]: q for q in E}
    for k, f in F.items():
        q = D[k]
        for j in ("a", "z", "u", "ppl", "pt", "ay"):
            if j in f: q[j] = f[j]
        for g in ("src", "src2"):
            if g in f and all(s[1] != f[g][1] for s in q["src"]): q["src"] = q["src"] + [f[g]]
        if "fix" in f:
            t = "tx" if q.get("tx") else "d"; assert f["fix"][0] in q[t], k; q[t] = q[t].replace(*f["fix"])
        say = SAY.get(k)
        if say:
            t = "tx" if q.get("tx") else "d"; q[t] += " " + say
    assert set(SAY) <= set(F)
