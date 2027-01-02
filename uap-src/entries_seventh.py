# -*- coding: utf-8 -*-
"""January 2027, second pass: clubs and societies found in national histories and directories rather than in the five outside lists.
The description here is the finished text shown in the box, so these entries have none in prose.py."""
from entries_base import *
from entries_third import V, S, US
from entries_fifth import w, UK
ONLY = "Only the country is known, so the marker is not at a real address."
GAR = ["GARPAN, chronology of UFO groups in Quebec", "https://garpan.ca/wp-content/uploads/Chronologie-des-organisations-ufologiques-et-des-ufologues-du-Qu%C3%A9bec-par-Garpan1.pdf"]
QC = "Only the province, Quebec, is known, so the marker is not at a real address."
CHN = ["Muufu astronomy forum, a survey of China's UFO societies, about 2003", "https://bbs.imufu.cn/thread-16876-1-1.html"]
CHN9 = ["Sina blog, list of provincial UFO societies, about 2009", "https://blog.sina.com.cn/s/blog_5ebb8f8c0100c4w8.html"]
SA = ["Keith Basterfield, South Australian UFO research, 1953 to 2017", "https://ufos-scientificresearch.blogspot.com/2017/07/south-australian-ufo-research-1953-2017.html"]
FRH = ["History of ufology in France", "https://ovni-extraterrestre.com/2018/01/l-histoire-de-l-ufologie-en-france.html"]
BRU = ["Biographies of Brazilian ufologists", "http://biografiaufologos.blogspot.com/2006_04_09_archive.html"]
BRU8 = ["Biographies of Brazilian ufologists, 8 April 2006", "http://biografiaufologos.blogspot.com/2006_04_08_archive.html"]
CUB = ["Crónica Subterránea, interview on UFO research in Cuba, 2009", "https://cronicasubterranea.blogspot.com/2009/12/expediente-cuba-materia-reservada.html"]
ARG = ["Ufoclopedia, Argentine UFO groups", "https://geocities.ws/fundacion2000/Ufoclopedia.htm"]
BRI = ["UFO Evidence, the state of British ufology", "http://www.ufoevidence.org/documents/doc1541.htm"]

# China
V("shanghai", "Shanghai UFO Research Society", "China", "Shanghai", 31.2304, 121.4737, 1981, None,
  "Founded on 15 April 1981, this is one of the oldest UFO societies in China. Wu Jialu chaired it, and a survey of about 2003 gave it more than 150 members. It was still named in a list of provincial societies some six years later, with the same chair. The city also has a UFO research centre that runs a club.",
  ppl=150, pt="More than 150 members, about 2003", src=[CHN, CHN9])
V("guangdong", "Guangdong UFO Research Society", "China", "Guangzhou", 23.1291, 113.2644, 1980, None,
  "With more than 500 members in a survey of about 2003, this society in Guangzhou was the largest provincial UFO group in China with a published size. It was founded in June 1980 and chaired by Wen Konghua. It stopped taking new members in 1999, and no later count was found. A list from about 2009 still named the society and its chair.",
  ppl=500, pt="More than 500 members, about 2003", src=[CHN, CHN9])
V("xinjiang", "Xinjiang UFO Research Society", "China", "Urumqi", 43.8256, 87.6168, 1990, None,
  "A preparatory committee met in Urumqi in 1989 and the society opened formally the next year. Du Zhenwu chaired it. A survey of about 2003 counted 200 members in four study groups, spread over a region three times the size of France. A later list gives its contact address in Tacheng, near the border with Kazakhstan. Whether it still works was not confirmed.",
  ppl=200, pt="200 members, about 2003", src=[CHN, CHN9])
V("guizhou", "Guizhou UFO Research Society", "China", "Guiyang", 26.6470, 106.6302, 1987, None,
  "This society for the province of Guizhou was formed in Guiyang in 1987 and chaired by Xie Houxian. A survey of about 2003 gave it 120 members. The list of provincial societies that circulated around 2009 no longer names it, which may mean that it had stopped by then or only that its compiler did not know of it. Nothing was found on the cases it studied.",
  ppl=120, pt="120 members, about 2003", src=[CHN, CHN9])
V("shanxi", "Shanxi UFO Research Society", "China", "Taiyuan", 37.8706, 112.5489, 1985, None,
  "This society was founded in Taiyuan on 28 March 1985. It took in organisations as well as people, and a survey of about 2003 counted 326 individual members and 4 member groups. A list from about 2009 names Professor Liu Fengjun as its chair, so it seems to have lasted at least a quarter of a century. Its own publications were not found.",
  ppl=326, pt="326 members and 4 member groups, about 2003", src=[CHN, CHN9])
V("neimeng", "Inner Mongolia UFO Research Society", "China", "Yakeshi", 49.2856, 120.7117, 1986, None,
  "This regional society dates from 1 June 1986. A list from about 2009 places it in Yakeshi, a forestry town in the far north of the region, and names Liu Chengyi as a standing director. Its size was not found.",
  src=[CHN, CHN9])
V("jilin", "Jilin UFO Association", "China", "Gongzhuling", 43.5047, 124.8227, 2005, None,
  "One of the youngest provincial societies in China, it was founded on 26 September 2005 in Gongzhuling, a small city in the corn belt of the north-east. It began with 36 members under Gao Hui. Most of its counterparts go back to the 1980s, when the subject was at its height in the country. No sign of its recent work was found, and nothing shows how many of the 36 stayed.",
  ppl=36, pt="36 members at its founding in 2005", src=[CHN9])
V("icua", "World Chinese UFO Federation", "Hong Kong", "Hong Kong", 22.3193, 114.1694, 1998, None,
  "This federation tries to bring together Chinese-speaking researchers in many countries. It was announced in Hong Kong on 18 August 1998 and registered there in April 1999, with Sun Shili as its legal representative. It held a world conference in 2005 and seminars in 2002 and 2014. How many people or groups belong to it was not found.",
  src=[CHN, ["Kook Science, on the federation", "https://hatch.kookscience.com/wiki/International_Chinese_UFO_Association_(世界华人UFO联合会,_ICUA)"]])
# Canada
V("srpm", "SRPM", "Canada", "Canada", 46.35, -72.55, 1967, 1977,
  "Jean Casault was among the first members of this society for research on mysterious phenomena, which a later chronology puts near the start of organised ufology in Quebec. It lasted ten years. The chronology names five people and gives no town.",
  src=[GAR], pn=QC)
V("ufoquebec", "UFO-Québec", "Canada", "Canada", 45.95, -73.20, 1974, 1981,
  "Norbert Spehner ran this group in its first two years. It gathered at least 17 named people and lasted until 1981. Its size beyond those names was not found.",
  src=[GAR], pn=QC)
V("ccuq", "CCUQ", "Canada", "Canada", 46.70, -72.95, 1980, 1985,
  "François Bourbeau and five others ran this office for compiling UFO reports in Quebec. It ended in 1985, the year in which Bourbeau started the network OVNI-Alerte. How many reports it gathered was not found.",
  src=[GAR], pn=QC)
V("ovnialerte", "OVNI-Alerte", "Canada", "Canada", 46.15, -71.95, 1985, None,
  "François Bourbeau started this Quebec network in 1985, and it was registered as a non-profit body in 2010. The chronology that describes it was written by GARPAN, a group that has also published a long criticism accusing it of exaggeration. Thirteen people are named as having belonged to it. Its present size was not found.",
  src=[GAR, ["GARPAN, critique of OVNI-Alerte, 2017", "https://garpan.ca/wp-content/uploads/LE-M%C3%88TRE-DE-LEXAG%C3%89RATION-%C3%89valuation-critique-de-loeuvre-ufologique-du-R%C3%A9seau-OVNI-Alerte-Publication-libre-dacc%C3%A8s-2017-1.pdf"]], pn=QC)
V("sosovni", "SOS OVNI Québec", "Canada", "Canada", 46.55, -71.15, 1969, 1999,
  "This Quebec group was founded in 1969. It appears again between 1996 and 1999 in a registered form, with Christian Page among its shareholders. Whether it worked without a break through the thirty years is not stated.",
  src=[GAR], pn=QC)
V("garpan", "GARPAN", "Canada", "Canada", 47.10, -71.95, 2012, None,
  "This Quebec group began in 2012. Yann Vadnais registered it and has written the fullest history of the province's UFO organisations, which is also a source for several entries on this map. Its site offers help to witnesses and criticism of other groups. In 2016 it held a press conference in Quebec with 19 participants to mark fifty years of ufology there.",
  src=[GAR, ["GARPAN, fifty years of ufology in Quebec", "https://garpan.ca/en/quebec-disclosure-2016-conference-de-presse-50-ans-de-lufologie-quebec-19-participants/"]], pn=QC)
V("yukonufo", "UFO Yukon Research Society", "Canada", "Whitehorse, Yukon", 60.7212, -135.0568, 2001, None,
  "The engineer Martin Jasek founded this society in Whitehorse in 2001, after a UFO conference held in the town the previous October. About a dozen people took part at first. Hans Grasholm held it together until Grasholm's death in 2005. Jasek, who had moved to British Columbia, went on collecting Yukon cases with Cher Davidson, who lives in Whitehorse. Jasek's study of the lights seen along the Klondike Highway in 1996 is the territory's best-known case.",
  ppl=12, pt="About 12 people at the start in 2001", src=[["About the society", "https://www.ufobc.ca/yukon/ufoyukonaboutus.htm"]])
# Australia and New Zealand
V("afsrs", "Australian Flying Saucer Research Society", "Australia", "Adelaide", -34.9285, 138.6007, 1955, 2009,
  "Fred Stone founded this society in Adelaide in 1955, two years after starting an earlier saucer club in the city. Colin Norris led it from the 1960s, when it had about 100 members. It took a new name in 1978 and ended with the death of Norris in 2009. Several investigators left it over the years to found more cautious groups, and the break-up of 1973 fed what became UFO Research South Australia.",
  ppl=100, pt="About 100 members in the late 1960s", src=[SA, w("Australian ufology")])
V("uforsa", "UFO Research South Australia", "Australia", "Adelaide", -34.9285, 138.6007, 1968, 2007,
  "Vladimir Godic, Crystal Walsh and a third person whose name is not recorded started this Adelaide group in 1968. It became an incorporated body in 1975, and Keith Basterfield coordinated it at the end of that decade. It was suspended around 2007, four years after the death of Jim Atwell, who had led it. Its size was not found.",
  src=[SA])
V("ufora", "UFO Research Australia", "Australia", "Adelaide", -34.9285, 138.6007, 1980, 1995,
  "Vladimir and Pony Godic set up this national exchange in 1980 with Keith Basterfield, so that state groups could see one another's cases. Its first newsletter came out that January. It closed after the death of Vladimir Godic in 1995. Its size was not found.",
  src=[SA, ["The Oz Files, UFO groups in Australia", "https://theozfiles.blogspot.com/2015/02/the-national-spotlight-on-ufos-by-bill.html"]])
V("prism", "PRISM", "Australia", "Adelaide", -34.9285, 138.6007, 1980, 2007,
  "Arthur Holden started this group in South Australia in 1980 to study UFOs and renamed it two years later. It is one of the few small clubs whose growth can be followed, from 12 members in 1983 to 55 in 1992. Laurie Pearce led it later. By 2007 it had suspended its work, in the same year as the larger UFO Research South Australia, and it did not start again.",
  ppl=55, pt="55 members in 1992, up from 12 in 1983", src=[SA])
V("aura", "Australian UAP Research Association", "Australia", "Adelaide", -34.9285, 138.6007, 2002, None,
  "Keith Basterfield formed this association between 2002 and 2003 with seven others, after years in the older groups of South Australia. Jeff Fausch took over the lead a few years later. In 2017 it was still holding meetings, run by Roger Koch and Fausch, while most of the older groups in South Australia had closed. Its present size was not found.",
  ppl=8, pt="8 founding members", src=[SA])
V("capio", "CAPIO", "Australia", "Ballarat, Victoria", -37.5622, 143.8503, 1965, None,
  "Australian groups met at Ballarat on 27 February 1965 and agreed to work as one national organisation, with Peter Norris of the Victorian society at its head. A few years later it had fallen apart. The same attempt was made again in the 1970s and the 1980s, each time by a new body.",
  src=[["The Oz Files, UFO groups in Australia", "https://theozfiles.blogspot.com/2015/02/the-national-spotlight-on-ufos-by-bill.html"], w("Australian ufology")])
V("tauranga", "Tauranga UFO Investigation Group", "New Zealand", "Tauranga", -37.6878, 176.1651, 1957, None,
  "It began in 1957 as one of several groups that wrote to the contactee George Adamski, and became an investigation group in name in 1970. Harvey Cooke led it for decades and resigned shortly before dying in December 2005. Two others then took over its meetings. Another New Zealand group says that its interest has since moved towards the spiritual.",
  src=[["On Harvey Cooke and the group", "http://karenlyster.com/harveycooke.html"], ["UFOCUS NZ, on the country's UFO archives", "https://ufocusnz.org.nz/2020/07/22/ufo-archives-an-underrated-and-vanishing-resource/"]])
# Britain
V("bfsb", "British Flying Saucer Bureau", UK, "Bristol", 51.4545, -2.5879, 1953, 2001,
  "Edgar Plunkett and Plunkett's son Denis ran this bureau in Bristol, which counts as the first UFO society in Britain. Denis Plunkett said that it once had about 1,500 members around the world and received 30 letters a week. By 2001 about half a dozen pensioners came to the monthly meeting, and the hall could no longer be paid for. Newspapers reported that it had closed because there were no more UFOs. Plunkett answered that the meetings had only been suspended and blamed the internet for the empty chairs.",
  ppl=1500, pt="About 1,500 members at its height, by its own account", src=[["Spanish sceptics' society, on the bureau", "https://escepticos.es/node/2464"], ["Patrick Gross, on the reports of its closing", "https://ufologie.patrickgross.org/htm/plunkett.htm"], BRI])
V("naro", "Northern Anomalies Research Organisation", UK, "Manchester", 53.4808, -2.2426, 1963, None,
  "This began in 1963 as the Manchester UFO Research Association and later widened its interest to other strange reports. Jenny Randles and Peter Hough, who wrote many of the popular British books on the subject, were among its members. It was still active in 1998.",
  src=[["UFO groups in Manchester, 1998", "https://groups.google.com/g/uk.rec.ufo/c/hVrHiOGswVI"]])
V("spiscot", "Strange Phenomena Investigations", UK, UK, 56.20, -4.00, 1979, None,
  "Malcolm Robinson set up this society in Scotland in November 1979, the month in which a forester near Livingston reported meeting an object in a clearing. Robinson has since written and lectured on Scottish cases, above all those around Bonnybridge. How many people belong to it was not found.",
  src=[["Konect, interview with Malcolm Robinson", "https://www.konect.scot/post/our-own-x-files"], BRI], pn="Only the part of the country, Scotland, is known, so the marker is not at a real address.")
S("ufomaguk", "UFO Magazine (UK)", UK, "Leeds", 53.8008, -1.5491, 1981, 2004,
  "The brothers Graham and Mark Birdsall founded this magazine in Leeds in 1981. Its circulation reached 35,000 at its peak. Graham Birdsall died in 2003, and the magazine stopped in March 2004.",
  src=[w("UFO Magazine (UK)", "UFO_Magazine_(UK)")])
S("magonia", "Magonia", UK, "Liverpool", 53.4084, -2.9916, 1966, None,
  "John Harney edited the bulletin of the Merseyside UFO Research Group from 1966, then left with the science teacher Alan Sharp to publish it independently. John Rimmer took it over in the 1970s, and in 1979 it became Magonia. It argued that UFO reports tell more about people and their beliefs than about visitors. Its articles are kept online.",
  src=[["On John Harney and the magazine", "https://pelicanist.blogspot.com/p/john-harney.html"]])
# France, Germany, Austria, Belgium, Sweden, Portugal, Hungary, Romania
V("ouranos", "Commission Ouranos", "France", "Paris", 48.8566, 2.3522, 1951, None,
  "The lawyer Marc Thirouin founded this commission in Paris on 24 June 1951, four years to the day after the sighting by Kenneth Arnold that gave the world the term flying saucer. It was the first UFO group in France. Aimé Michel, Jimmy Guieu and Charles Garreau worked with it, and its bulletin appeared from 1952. Some members left because it was drifting into the occult. After Thirouin's death in 1972 Pierre Delval led it towards parapsychology and then conspiracy theories of the far right. By 2011 it was no longer active.",
  src=[["RR0, on Ouranos", "https://rr0.org/Ouranos.html"], ["Commission Ouranos, French Wikipedia", "https://fr.wikipedia.org/wiki/Commission_Ouranos"]])
V("ldln", "Lumières dans la Nuit", "France", "Le Chambon-sur-Lignon", 45.0600, 4.3020, 1957, None,
  "Raymond Veillith started this magazine in 1957 in Le Chambon-sur-Lignon, a village in the hills of the Haute-Loire. Its readers became a network of volunteer investigators. It printed 15,000 copies in 1985. The number of its investigators was not found. A French history of the subject describes it as still appearing in 2018.",
  src=[FRH, ["French national library, record of the magazine", "https://data.bnf.fr/34382736/lumieres_dans_la_nuit/fr.pdf"]])
V("gepa", "GEPA", "France", "Paris", 48.8566, 2.3522, 1962, 1977,
  "René Hardy founded this study group in Paris in November 1962, and General Lionel Chassin became its president. René Fouéré ran its journal, Phénomènes spatiaux. It closed in 1977, the year in which the French space agency opened the official office that is now GEIPAN. Its size was not found.",
  src=[FRH, ["Jacques Vallée, UFO research in France, 1967", "https://www.ufoscans.com/valleefrench-ufo-researchfsr67v13n5/"]])
V("geos", "GEOS France", "France", "Villejust", 48.6817, 2.2300, 1968, 1981,
  "Gérard Lebat founded this group in 1968 in Villejust, south of Paris. Its bulletin had about 1,000 readers in the 1970s and 200 by 1981, when it stopped.",
  src=[FRH])
V("veronica", "VERONICA", "France", "Nîmes", 43.8367, 4.3601, 1974, None,
  "Charles Gouiran founded this group in Nîmes in 1974. It grew from about 100 members to more than 200 by the end of the decade, with readers and investigators well beyond the city. It published a magazine under its own name, whose seventh issue came out at the start of 1977. In 1982 it was one of the groups that formed a French federation of ufology. Its closing year was not found.",
  ppl=200, pt="More than 200 members in the late 1970s", src=[FRH, ["Cover of the group's magazine, 1977", "https://www.ufomagazines.com/veronica-veronica-no-07-1977-1er-trimestre/"]])
V("aesv", "AESV", "France", "Aix-en-Provence", 43.5297, 5.4474, 1974, None,
  "Perry Petrakis founded this association in Aix-en-Provence in 1974. What it published and how many people belonged to it were not found, and a French history of the subject gives no closing year.",
  src=[FRH])
V("duist", "DUIST", "Germany", "Wiesbaden", 50.0782, 8.2398, 1958, None,
  "Karl Veit led this society in Wiesbaden and edited its paper, UFO-Nachrichten. Veit believed in friendly visitors from space and published the messages of people who claimed to be in touch with them. Its international congress in October 1960 drew between several hundred and a thousand people, depending on the newspaper. A criminologist who studied such movements spoke of several thousand followers, and a fraud inquiry was still open in 1962. German sceptics say that it shaped the public picture of the subject into the late 1980s. The society was at work by 1958, and its founding year was not found.",
  src=[["CENAP chronicle, the 1960 congress", "https://alien.de/cenap/chronicles/4willen2.htm"], ["CENAP chronicle, the movements of 1960 to 1962", "https://alien.de/cenap/chronicles/4willen3.htm"], ["On Karl Veit", "https://aeceiiikp.blogspot.com/2022/10/karl-l-veit.html"]])
V("ipaa", "Interplanetarik Austria", "Austria", "Austria", 47.90, 15.20, 1959, None,
  "Felix Maschek founded the first Austrian society devoted only to UFOs in 1959. Maschek died in 2001. Mario Rank, who runs the Austrian branch of DEGUFO, was given part of its papers in 2012 and more in 2017. When the society ended was not found.",
  src=[["Grenzwissenschaft-aktuell, November 2017", "https://www.grewi.de/wiener-ufo-forscher-sichert-weitere-teile-des-archivs-der-interplanetarik-austria20171108"], ["Journal für UFO-Forschung, on UFOs over Austria", "https://www.jufof.de/2020/11/mario-rank-ufos-ueber-oesterreich/"]], pn=ONLY)
V("ufowest", "UFO-West Belgium", "Belgium", "Ingelmunster", 50.9200, 3.2550, 1996, 2003,
  "Three friends from Ingelmunster in West Flanders founded this group on 2 July 1996. They took reports and looked into them for about seven years, until late 2003. Its story is told in a history by Frederick Delaere, who runs the Belgian reporting point.",
  src=[["Belgisch UFO-meldpunt, ten years of research", "https://www.ufomeldpunt.be/rapporten/10jaarUFO-onderzoek.pdf"]])
V("malmo", "Malmö Interplanetary Society", "Sweden", "Malmö", 55.6050, 13.0038, 1958, None,
  "Karl Veit, who led the German group DUIST, lectured in Malmö in October 1958, and this society was formed that month. The publisher Edith Nicolaisen took the first step, and a vicar was its first chair. Ebbe Johansson has led it for most of its life. It holds monthly lectures on astronomy, UFOs and philosophy, often by professors from Lund. It joined UFO-Sverige in 2010. A Swedish historian of the subject has asked whether it is the oldest UFO society in the world still meeting.",
  src=[["UFO-historian Håkan Blomqvist, the world's oldest UFO society?", "https://ufoarchives.blogspot.com/2014/12/the-worlds-oldest-ufo-society.html"], ["History of the society, in Swedish", "https://sites.google.com/site/ufologist52/Home/artiklar/artiklar-2010/malmoe-interplanetariska-saellskap"]])
V("ceafi", "CEAFI, later CNIFO", "Portugal", "Portugal", 41.00, -8.10, 1973, 1993,
  "Young enthusiasts founded this centre in 1973, a year before the revolution that brought democracy to Portugal. Its magazine, Insólito, followed about two years later under the historian Joaquim Fernandes. In 1982 it became a national commission for the study of UFOs and the magazine was renamed Anomalia. It ended in 1993. Fernandes took the subject to the university in Porto.",
  src=[["Forty years of Insólito", "https://www.exopoliticsportugal.com/40anosinsolito/"], ["UFO Portugal, a short history", "https://ufoportugal.blogspot.com/2019/03/um-pouco-de-historia-do-fenomeno-ovni.html"]], pn=ONLY)
V("mufosz", "Hungarian UFO Researchers' Federation", "Hungary", "Budapest", 47.4979, 19.0402, 1993, None,
  "This federation joins clubs, research groups and single researchers across Hungary. Its own site gives 1993 as its founding year and another page gives 1994. István Botka is its president. It helps to organise conferences, runs an archive and has worked on a book of ten years of Hungarian sightings. It does not say how many people belong to it.",
  src=[["The federation's own page", "https://ufoszovetseg.hu/"], ["Ufóvilág, on the federation", "https://ufovilag.hu/magyar-ufokutato-szovetseg/"]])
S("szinesufo", "Színes UFO", "Hungary", "Budapest", 47.4979, 19.0402, 1993, 2007,
  "This colour magazine first appeared in December 1993, when Hungarians had been free to read about the subject for only a few years. The first issue sold more than 17,000 copies and that of October 1995 sold 28,700. Sales later fell by about 70 per cent. A former contributor says that it stopped in 2007.",
  src=[["Prusi Dosszié, looking back at the magazine", "https://prusi.blog.hu/2013/11/27/visszatekintes_a_szines_ufo-ra?token=ae98c84f3757519f134847f91e1d30a9"]])
V("hobana", "OZN Scientific Circle", "Romania", "Bucharest", 44.4268, 26.1025, 1971, None,
  "The writer Ion Hobana led this circle in Bucharest from 1971. It came six years before RUFOR, the country's other early group. Its closing year was not found.",
  src=[["ASFAN, history of Romanian ufology", "http://www.asfanufo.ro/index.php/romanian-history/182-short-history-of-the-romanian-ufology"]])
V("uralcouncil", "Ural coordination council", "Russia", "Yekaterinburg", 56.8389, 60.6057, 2007, None,
  "This council was set up in Yekaterinburg in 2007 to join the many small groups that study strange events in the Urals, and a Russian encyclopedia of such bodies gives it 30 members under Aleksey Kamenev. The same list counts 100 people in the Ural branch of Kosmopoisk, founded in 1999, another 100 in its Tyumen branch and 10 in a group called Fakel. None of the figures has a date.",
  ppl=30, pt="30 members by an undated Russian list", src=[["Cyclowiki, organisations that study anomalous events", "https://cyclowiki.org/wiki/Циклопедия:Списки:Организации_по_изучению_аномальных_явлений"]])
# Latin America
V("sbedv", "SBEDV", "Brazil", "Brazil", -21.90, -43.60, 1957, None,
  "The physician Walter Bühler, who had come to Brazil from Germany in 1933, founded this society for the study of flying saucers in 1957 and later presided over it. Its bulletin ran for decades. Its closing year and size were not found.",
  src=[["Revista UFO, on the surveillance of ufologists under the dictatorship", "https://ufo.com.br/ditadura-militar-investigou-ufologos/"], BRU8], pn=ONLY)
V("cicoani", "CICOANI", "Brazil", "Belo Horizonte", -19.9167, -43.9345, 1954, None,
  "Húlvio Brant Aleixo founded this centre in 1954, and it is remembered as one of the first UFO groups in Latin America. Its members looked into reports from the valley of the Rio das Velhas, north of Belo Horizonte. Its closing year was not found.",
  src=[["On Húlvio Brant Aleixo", "http://biografiaufologos.blogspot.com/2006/04/hulvio-brant-aleixo-in-memorian-nasceu.html"], ["Bob Pratt, Brazilian ufologists", "https://documents.theblackvault.com/documents/MUFON/Pratt/BrazilianUFOlogists.pdf"]])
V("gug", "Grupo Ufológico de Guarujá", "Brazil", "Guarujá, São Paulo", -23.9931, -46.2564, 1985, None,
  "Edison Boaventura Jr. founded this group in the seaside town of Guarujá on 4 August 1985. Boaventura later became vice-president of the national institute INFA. The size of the group was not found.",
  src=[BRU])
V("cpuce", "Centro de Pesquisas Ufológicas", "Brazil", "Ceará", -5.20, -39.50, 1959, None,
  "This centre in the north-eastern state of Ceará was founded on 9 April 1959 under another name, which makes it one of the longest-lived UFO groups in Brazil. Reginaldo de Athayde presided over it. It was described as active in 2006.",
  src=[BRU8], pn="Only the state, Ceará, is known, so the marker is not at a real address.")
V("ufobahia", "UFO Bahia", "Brazil", "Bahia", -12.60, -41.70, 1970, None,
  "Alberto Romero founded a space research group called G-PAZ in the state of Bahia in 1970. Thirty years later it merged with a society from the town of Lauro de Freitas, and the joint group took the name UFO Bahia under the same leader. The year shown is that of the older group.",
  src=[BRU], pn="Only the state, Bahia, is known, so the marker is not at a real address.")
V("codovni", "CODOVNI", "Argentina", "Argentina", -34.30, -60.20, 1955, None,
  "This commission for observing unidentified flying objects dates from the middle of the 1950s and is among the first UFO groups in Argentina. By 1964 the American group NICAP named it as one of its contacts abroad. Its exact founding year, its size and its end were not found.",
  src=[ARG, ["NICAP, The UFO Evidence, 1964, groups abroad", "https://www.nicap.org/ufoe/section_10.htm"]], pn=ONLY)
V("aoarosario", "Asociación Observadora de los Astros", "Argentina", "Rosario", -32.9442, -60.6505, 1966, None,
  "This association for watching the sky was founded in Rosario on 24 June 1966, and Guillermo Albunatti directed it. In 1978 the city also became the seat of a federation of Argentine UFO groups. Nothing recent was found on either.",
  src=[ARG])
V("faolaplata", "Fundación Argentina de Ovnilogía", "Argentina", "La Plata", -34.9215, -57.9545, 1984, None,
  "Luis Burgos presides over this foundation in La Plata, which dates from 28 December 1984, and counts its work from 1969. Burgos describes it as open to anyone, with office workers, doctors, engineers and police officers among its members. It meets every week. Its size was not found.",
  src=[ARG, ["Inexplicata, interview with Luis Burgos, 2012", "https://inexplicata.blogspot.com/2012/07/luis-burgos-4-out-of-10-argentineans.html"]])
V("einsteincuba", "Círculo Albert Einstein", "Cuba", "Matanzas", 23.0411, -81.5775, 1985, None,
  "This circle began in the city of Matanzas in April 1985 and grew to about 200 members by 1989, more than the national association counted twenty years later. Thirteen people in the same city founded a smaller group, PIFAAM, in 1997. The circle is remembered by Cuban researchers as one of the roots of the movement in their country. Whether the circle was ever formally closed was not found.",
  ppl=200, pt="About 200 members in 1989", src=[CUB])
V("pifaam", "PIFAAM", "Cuba", "Matanzas", 23.0411, -81.5775, 1997, None,
  "Thirteen people in Matanzas founded this group on 21 April 1997. The city had already had one of the largest Cuban circles on the subject in the 1980s. The next year a committee met in Havana to prepare a national association, which the government has never registered. That leaves local groups such as this one without a legal standing of their own. Nothing later than 2009 was found on its work.",
  ppl=13, pt="13 founders in 1997", src=[CUB])
# United States
V("aprg", "Aerial Phenomena Research Group", US, "Seattle", 47.6062, -122.3321, 1957, 1969,
  "The firefighter Robert Gribble ran a saucer club in Seattle under two other names before settling on this one in 1957. Its bulletin came out until 1969, when Gribble gave up the subject and is said to have taken the files to the dump. Five years later Gribble came back to it and opened the telephone line that became the National UFO Reporting Center.",
  src=[["Podcast UFO, Robert Gribble and the reporting centre", "https://podcastufo.com/?p=3929"], ["Kook Science, on the group", "https://hatch.kookscience.com/wiki/Aerial_Phenomena_Research_Group"]])
V("icufon", "ICUFON", US, "Jackson Heights, New York", 40.7557, -73.8831, 1966, None,
  "Colman von Keviczky founded this network in Queens in 1966 to warn governments of a danger from space. Von Keviczky wanted the United Nations to create a world authority for UFO affairs and sent it one memorandum after another. In 1978 the prime minister of Grenada, who had put the subject before the General Assembly, reportedly asked for that help and then withdrew the invitation. Von Keviczky died in 1998. The size of the network was not found.",
  src=[["Podcast UFO, the UN, ICUFON and SBI", "https://podcastufo.com/?p=7664"], ["Kook Science, on the network", "https://hatch.kookscience.com/wiki/Intercontinental_U.F.O._Galactic_Spacecraft_Research_and_Analytic_Network_(ICUFON)"]])
V("sbi", "Scientific Bureau of Investigation", US, US, 41.20, -74.60, 1979, None,
  "Pete Mazzola, a New York police officer for 12 years, founded this bureau in January 1979 with the builder Jim Fillow. One witness whose case it studied for two years says that most of its members were police officers. Its journal began in March of that year. Its size and its closing year were not found.",
  src=[["Podcast UFO, the UN, ICUFON and SBI", "https://podcastufo.com/the-u-n-ufos-icufon-and-sbi"], ["A witness, on the bureau's investigation", "https://intergalacticmission.com/pages/photos/documentation.html"]], pn="Only the region around New York is known, so the marker is not at a real address.")
S("nufoc", "National UFO Conference", US, "Cleveland, Ohio", 41.4993, -81.6944, 1964, 2005,
  "This yearly meeting began in Cleveland in 1964 as the Congress of Scientific Ufologists and moved from city to city. Its New York session of 1967 drew about 8,000 people to four public shows, which the organiser James Moseley thought the largest indoor UFO convention ever held. The last one found was the 42nd, in Hollywood in September 2005.",
  src=[["James Moseley, a brief history of the conference", "https://jimmoseley.com/2014/03"], w("National UFO Conference")])
S("aas", "Ancient Astronaut Society", US, "Chicago", 41.8781, -87.6298, 1973, 1998,
  "The lawyer Gene Phillips founded this society in 1973 for readers of Erich von Däniken, who argues that visitors from space shaped early civilisations. Archaeologists reject the idea. It opened with a conference in Chicago and took members on tours from Yugoslavia to Brazil. In 1998 it was turned into a society for archaeology, astronautics and SETI, whose yearly meetings in German-speaking countries usually draw several hundred people. Its American side went on in the magazine of Giorgio Tsoukalos.",
  src=[["Encyclopedia of Occultism and Parapsychology, on the society", "https://encyclopedia.com/science/encyclopedias-almanacs-transcripts-and-maps/ancient-astronaut-society"], ["Handbook of scientific anomalistics, ancient astronauts", "https://www.anomalistik.de/images/pdf/handbuch/Anomalistik-Handbuch_26_Richter_Palaeo-SETI.pdf"], ["Jason Colavito, the many names of the society", "https://www.jasoncolavito.com/blog/whats-in-a-name-the-many-names-of-the-ancient-astronaut-society"]])
S("clipping", "UFO Newsclipping Service", US, US, 35.20, -92.30, 1969, 2011,
  "Before the internet, researchers learned of sightings in other states from this monthly bundle of newspaper cuttings. Roderick Dyke started it in May 1969 at the age of 17, with eight subscribers. Lucius Farish edited it for most of its life. It ended in August 2011 with issue 505. All the issues can be read online.",
  src=[["Podcast UFO, the clipping service", "https://podcastufo.com/?p=2652"], ["Anomaly Archives, the clipping service", "https://anomalyarchives.org/collections/periodicals/ufo-newsclipping-service"]], pn=ONLY)
S("cufon", "Computer UFO Network", US, "Seattle", 47.6062, -122.3321, 1985, None,
  "Dale Goudie of Seattle put government UFO papers on a computer bulletin board that anyone with a modem could call free of charge. It had run for about two years by May 1987 and had more than 1,400 users, at a time when few homes were online. Jim Klotz looked after the system. The founding year is worked out from the 1987 article.",
  ppl=1400, pt="More than 1,400 users in 1987", src=[["Article on Dale Goudie, May 1987, copy", "https://mirror.cyberbits.eu/textfiles.com/ufo/UFOBBS/1000/1066.ufo"], ["Anomaly Archives, James Klotz", "https://anomalyarchives.org/collections/file/klotz-james"]])
V("bsra", "Borderland Sciences", US, "San Diego", 32.7157, -117.1611, 1945, 2004,
  "Meade Layne started this circle in San Diego in 1945 to study what lay between science and spiritualism. It was discussing strange craft before the sightings of 1947. Its medium, Mark Probert, described an object over the city in October 1946. Layne taught that the craft came from an unseen level of this world and not from other planets. Riley Crabb led it from 1959. Its journal stopped in 2004.",
  src=[["Podcast UFO, borderland science and UFOs", "https://podcastufo.com/?p=477"], ["Kook Science, on the foundation", "https://hatch.kookscience.com/wiki/BSRA"]])
V("situ", "Society for the Investigation of the Unexplained", US, "Little Silver, New Jersey", 40.3368, -74.0471, 1965, None,
  "The naturalist Ivan Sanderson founded this society in 1965 and gathered accounts of everything from unknown animals to unidentified objects in the sea. Robert Warth led the society after Sanderson died in 1973. Its journal, Pursuit, stopped around the end of the 1980s, and its files passed to a collector in Michigan.",
  src=[["The Big Study, on the society", "http://thebiggeststudy.blogspot.com/2011/03/society-for-investigation-of.html"], ["UFO FAQ, list of organisations", "https://stason.org/TULARC/new-age/alien-visitors/11-00-UFO-Organizations-Part-4.html"]])
V("stlouis", "UFO Study Group of Greater St. Louis", US, "St. Louis, Missouri", 38.6270, -90.1994, 1968, None,
  "This local group was founded in 1968 and recognised as a charity by the tax office in 1981. It is small enough to file only the shortest yearly form, and it has since dropped out of the tax office's list, so it may have closed.",
  src=[["UFO FAQ, list of organisations", "https://stason.org/TULARC/new-age/alien-visitors/11-00-UFO-Organizations-Part-4.html"], ["GuideStar, the group's record", "https://www.guidestar.org/profile/43-1221948"]])
E_ = set("""guizhou neimeng jilin capio naro ouranos veronica aesv duist ipaa hobana sbedv cicoani codovni aoarosario einsteincuba pifaam icufon sbi cufon situ stlouis xinjiang magonia""".split())   # no sign of recent work, no closing year found
