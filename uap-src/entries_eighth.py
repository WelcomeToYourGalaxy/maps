# -*- coding: utf-8 -*-
"""January 2027, third pass: Spanish, Polish, Slovak and Italian clubs, American saucer faiths and a few others.
The description here is the finished text shown in the box, so these entries have none in prose.py."""
from entries_base import *
from entries_third import V, S, US
from entries_fifth import w, UK
ONLY = "Only the country is known, so the marker is not at a real address."
OT = "https://ovniteca.net/organizaciones/"
ov = lambda t, p: ["Ovniteca, " + t, OT + p]
FSG = ["Encyclopedia.com, flying saucer groups", "https://www.encyclopedia.com/religion/encyclopedias-almanacs-transcripts-and-maps/flying-saucer-groups"]
REL = ["List of UFO religions, Wikipedia", "https://en.wikipedia.org/wiki/List_of_UFO_religions"]
PL = ["Paranormalne.pl, ufology and ufologists in Poland", "https://www.paranormalne.pl/topic/19199-ufologia-i-ufologowie-w-polsce/"]
SK = ["AUFOB, history of ufology in Slovakia", "https://aufob.szm.com/historia.htm"]
CZ = ["KPUFO, history of Czech ufology, 1990 to 2000", "https://www.kpufo.cz/historie/historie-cz_90-00.htm"]
TUS = ["UFO Tuscia, groups of the Viterbo area", "https://www.ufotuscia.it/tuscia.php"]
LOM = ["CISU, UFOs and ufologists in Lombardy", "https://ufo.it/2017/08/22/ufo-ufologi-lombardia/"]
SIC = ["CISU Sicilia, UFOs in Sicily", "https://www.cisusicilia.it/p/gli-ufo-in-sicilia.html"]
FAQ1 = ["UFO FAQ of the 1990s, list of organisations", "https://stason.org/TULARC/new-age/alien-visitors/11-00-UFO-Organizations.html"]
FAQ4 = ["UFO FAQ of the 1990s, list of organisations, part 4", "https://stason.org/TULARC/new-age/alien-visitors/11-00-UFO-Organizations-Part-4.html"]
R = {"promo": "A faith or circle built on a contact claim."}
F = lambda k, n, c, city, la, lo, a, z, d, **q: e(k, n, "biz", c, city, la, lo, a, z, d, role=R, **q)

# Spain
V("ballena", "La Ballena Alegre circle", "Spain", "Madrid", 40.4168, -3.7038, 1954, 1969,
  "Fernando Sesma gathered people who believed in visitors from space every week in the basement of a Madrid café, and the room's name, the Happy Whale, became the circle's. The dramatist Antonio Buero Vallejo was among those who came. Messages from a being called Saliano arrived from 1962 and the Ummo letters from 1966. The historian Ignacio Cabria thinks that three people who attended probably made up both. The circle broke up in about 1969, and Sesma went on meeting friends at the café until 1982, the year Sesma died.",
  src=[ov("the circle", "tertulia-de-la-ballena-alegre")])
V("ciove", "CIOVE", "Spain", "Santander", 43.4623, -3.8100, 1967, 1982,
  "Five students founded this centre in Santander, and the civil governor legalised it on 20 February 1967. Julio Arcas, its president, was 15. It had about 70 members at its height in 1979, although only two or three worked there all the time. Its bulletin Vimana stopped in early 1981, and the group had faded by 1982. Arcas went on to edit Cuadernos de Ufología and to preside over the Fundación Anomalía.",
  ppl=70, pt="About 70 members in 1979", src=[ov("CIOVE", "centro-investigador-de-objetos-volantes-extraterrestres-ciove")])
V("eridani", "Eridani", "Spain", "Madrid", 40.4168, -3.7038, 1970, 1975,
  "This Madrid society was founded on 17 January 1970 and had about 40 members. It sorted sightings on punch cards at a time when few researchers had seen a computer, and it studied the wave of 1968 and 1969. Its president, José Luis Jordán Peña, later claimed to have written the Ummo letters. In 1971 a bitter dispute over those letters cost it about two thirds of its members. It was last active in October 1975.",
  ppl=40, pt="About 40 members before the split of 1971", src=[["Paradigma XXI, on Eridani", "https://elblogdemoisesyclaudia.blogspot.com/2020/07/luces-y-sombras-del-grupo-eridani-aec.html"], ov("CEI Madrid", "centro-de-estudios-interplanetarios-de-madrid-cei-madrid"), w("Ummo", "Ummo")])
V("ceimadrid", "CEI Madrid", "Spain", "Madrid", 40.4168, -3.7038, 1971, 1974,
  "Félix Ares, David G. López, Mari Carmen Tamayo and eight others left Eridani in the summer of 1971 and became the Madrid branch of Barcelona's Centro de Estudios Interplanetarios. Ares and López had written a study of the 1968 and 1969 wave that Ignacio Cabria calls the first scientific work in Spanish ufology. The branch ran a seminar on computing and UFOs, and it ended in October 1974 when its members moved away for work. In about 1985 Ares gave up ufology and helped to start the sceptical society ARP.",
  src=[ov("CEI Madrid", "centro-de-estudios-interplanetarios-de-madrid-cei-madrid"), ["Diccionario temático de ufología", "https://www.ovniteca.net/sites/default/files/2024-08/Diccionario_Tematico_de_Ufologia.pdf"]])
V("ceoni", "CEONI", "Spain", "Valencia", 39.4699, -0.3763, 1968, 1972,
  "Vicente-Juan Ballester Olmos led this circle of students in Valencia, legalised in February 1968. That November it held a seminar on unidentified objects, paid for by the university residence. Ballester did not claim that the objects came from space, which was rare then. Ballester closed it in 1972 because running a club left too little time for research, and in 1991 asked the Spanish Air Force to release its files and then helped it to do so.",
  src=[ov("CEONI", "circulo-de-estudios-sobre-objetos-no-identificados-ceoni"), ["Valencia Plaza, on Ballester Olmos and the files", "https://valenciaplaza.com/el-hombre-tras-la-desclasificacion"]])
V("rnc", "Red Nacional de Corresponsales", "Spain", "Seville", 37.3891, -5.9845, 1969, None,
  "José Ruesga Montiel set up this network of correspondents in Seville on 27 February 1969, and it had more than 100 of them within the year. They interviewed witnesses across Andalusia and published a yearbook of cases. It fell dormant in the early 1980s without a formal end. Ruesga started Cuadernos de Ufología in 1983 and later published a study of 177 Andalusian cases.",
  ppl=100, pt="More than 100 correspondents in 1969", src=[ov("RNC", "red-nacional-de-corresponsales-rnc"), ["Factor El Blog, on Cuadernos de Ufología", "http://factorelblog.com/2012/05/05/sin-cuadernos-de-la-ufologia-hispana-solo-queda-un-hilito-de-voz/"]])
V("charlesfort", "Grupo Charles Fort", "Spain", "Valladolid", 41.6523, -4.7245, 1969, None,
  "University students in Valladolid named this group after the American collector of odd reports. It had about 50 members within a few years, and the psychiatrist José Ángel Macías was its secretary. Its honorary director, the Dominican priest Antonio Felices, gave it a private archive of cases. The group studied a reported landing at Puente Herrera in 1970 and a tractor driver's encounter at Villaester in 1975. The last event found was a series of talks in 1979.",
  ppl=50, pt="About 50 members in the 1970s", src=[["OvniSpain, on the group", "https://www.ovnispain.com/foro-ufologia/main-forum/el-grupo-pionero-en-la-investigacion-sobre-ovnis-en-espana/"]])
V("fcne", "Federation of Centres of Northern Spain", "Spain", "San Sebastián", 43.3183, -1.9812, 1973, None,
  "Groups from San Sebastián, Santander and Valladolid formed this federation on 3 and 4 March 1973. It put on talks, symposia and radio programmes. A plan for a larger federation came to nothing, and the last contact on record is from 1976. The idea returned in December 1978 with a national coordinating body, which lasted three years.",
  src=[ov("the federation", "federacion-de-centros-del-norte-de-espana-fcne")], pn="The marker is at the town where it was founded, because no office was found.")
V("aaovnis", "A.A. Ovnis", "Spain", "Gallarta", 43.3130, -3.0750, 1970, None,
  "Jesús María Sánchez led this group in Gallarta, a mining town near Bilbao. It began in 1970 and was last heard of in 1978. The 1989 list that records it does not say what the initials stand for.",
  src=[ov("the group", "aa-ovnis")], pn="No office was found, so the marker is in the middle of the town.")
V("ceosi", "CEOSI", "Spain", "Barcelona", 41.3874, 2.1686, 1968, 1970,
  "José Vera González led this centre for the study of unidentified objects in Barcelona. It lasted from the first months of 1968 to November 1970, in the city that already had Spain's oldest UFO society.",
  src=[ov("CEOSI", "centro-de-estudios-de-objetos-sin-identificar-ceosi")])
V("uneicc", "UNEICC", "Spain", "Barcelona", 41.3874, 2.1686, 1971, 1980,
  "This national union for cosmological studies was formed in Barcelona in July 1971 under Fernando Cerdá Guardia. A body of the same name was working in Santiago de Compostela from 1977 to January 1980 under Jorge Lozano Arce. It is not clear whether the first one moved or the second was a new group.",
  src=[ov("UNEICC", "union-nacional-de-estudios-e-investigaciones-cientifico-cosmologicas-uneicc")])
V("sepic", "SEPIC", "Spain", "Zaragoza", 41.6488, -0.8891, 1972, 1973,
  "Amadeo Romanos led this society for research on the cosmos in Zaragoza. It began in about 1972 and closed in October 1973. Two more groups started in the city before the end of the decade.",
  src=[ov("SEPIC", "sociedad-espanola-para-investigacion-del-cosmos-sepic")])
V("adem", "ADEM", "Spain", "Zaragoza", 41.6488, -0.8891, 1978, None,
  "This Zaragoza association for what it called metascientific studies was led by A. Mendi Forniés. In December 1978 it helped to found CEFO, a body meant to coordinate Spanish UFO groups, which met in Zaragoza the next year and dissolved in 1981. ADEM itself was last heard of in November 1980.",
  src=[ov("ADEM", "asociacion-de-estudios-metacientificos-adem")])
V("caufex", "CAUFEX", "Spain", "Zaragoza", 41.6488, -0.8891, 1979, 1980,
  "Miguel Martínez Tomey led this Aragonese centre for ufology and exobiology. It was first recorded in 1979 and had gone by the next year.",
  src=[ov("CAUFEX", "centro-aragones-de-ufologia-y-exobiologia-caufex")])
V("safup", "SAFUP", "Spain", "Seville", 37.3891, -5.9845, 1979, 1980,
  "Julio Marvizón led this Seville group, which lasted for about a year. Only its initials are recorded.",
  src=[ov("SAFUP", "safup")])
V("inovas", "INOVAS", "Spain", "Oviedo", 43.3619, -5.8494, 1979, 1982,
  "J. Suárez and I. Fuente led this group for UFO research in Asturias. It was founded in Oviedo in April 1979 and closed in 1982.",
  src=[ov("INOVAS", "investigacion-ovni-asturias-inovas")])
V("giup", "GIUP", "Spain", "Villanueva de la Serena", 38.9765, -5.7974, 1979, None,
  "Pedro María Fernández led this group for the province of Badajoz, founded in Villanueva de la Serena in April 1979. Nothing later than that year was found.",
  src=[ov("GIUP", "grupo-de-investigacion-ufologica-pacense-giup")])
V("com", "Colectivo OVNI de Madrid", "Spain", "Madrid", 40.4168, -3.7038, 1979, 1984,
  "Enrique Vicente started this collective in December 1979, and it was gone within a year. A second one with almost the same name and the same leader ran from November 1983 to 1984.",
  src=[ov("the collective", "colectivo-ovni-de-madrid-com")])
# Poland
V("kkk", "Klub Kontaktów Kosmicznych", "Poland", "Bydgoszcz", 53.1235, 18.0084, 1978, None,
  "Poland's first UFO club was founded on 8 July 1978 by Lucjan Znicz, a writer on the subject, with Krzysztof Piechota as deputy. Eighty-five people had joined it by 2018. In its first years its investigators questioned about 100 witnesses of one sighting, on 20 August 1979. One history says that it dissolved in 1998. Piechota says that it only slowed down, moved to Warsaw in 2004 and was later revived. A comment from 2023 says that its website has gone.",
  ppl=85, pt="85 people had joined by 2018", src=[["Czas Tajemnic, interview with Krzysztof Piechota, 2018", "http://czastajemnic.blogspot.com/2018/03/ufo-proba-retrospekcji-rozmowa-z.html"], PL, ["Arkadiusz Miazga, on the club's return, 2017", "https://arekmiazga.blogspot.com/2017/04/klub-kontaktow-kosmicznych-reaktywacja.html"]])
V("ufovideo", "UFO-Video", "Poland", "Warsaw", 52.2297, 21.0122, 1981, None,
  "This Warsaw society, founded on 24 June 1981, was the first UFO group in Poland to be registered as a legal body. Janusz Marczak was its president. It signed an agreement to work with the Klub Kontaktów Kosmicznych in July 1982. It still existed in the 1990s, when it was investigating less and less.",
  src=[PL, ["Czas Tajemnic, interview with Krzysztof Piechota, 2018", "http://czastajemnic.blogspot.com/2018/03/ufo-proba-retrospekcji-rozmowa-z.html"]])
V("gbnol", "GBNOL", "Poland", "Kraków", 50.0647, 19.9450, 1983, 2005,
  "Bronisław Rzepecki led UFO research in Kraków for two decades. A local society begun in 1983 helped to hold the first national UFO congress and broke up in 1985, and Rzepecki replaced it with this private group. Its helpers across the country recorded witnesses and wrote for the UFO magazines. A history of Polish ufology calls it the most active organisation of the late 1990s. It folded in 2005.",
  src=[PL, ["Arkadiusz Miazga, does Polish ufology still exist, 2022", "https://arekmiazga.blogspot.com/2022/05/czy-polska-ufologia-jeszcze-istnieje.html"]])
V("cbufoiza", "CBUFOiZA", "Poland", "Kraków", 50.0647, 19.9450, 1998, 2007,
  "Robert Leśniakiewicz and others founded this centre for UFOs and anomalies in Kraków, with branches in three smaller towns. In 2003 it took part in a watch at Wylatowo, a village known for its crop circles, that brought more than 30 reports. Accounts differ by a year on both dates. They put its start in 1998 or 1999 and its end in 2006 or 2007.",
  src=[PL, ["Arkadiusz Miazga, does Polish ufology still exist, 2022", "https://arekmiazga.blogspot.com/2022/05/czy-polska-ufologia-jeszcze-istnieje.html"]])
# Slovakia and Czechia
V("ufokosice", "UFO centrum Košice", "Slovakia", "Košice", 48.7164, 21.2611, 1990, None,
  "People from the Czechoslovak association for archaeo-astronautics, which looked for traces of ancient visitors, founded this centre in Košice in 1990. After Czechoslovakia divided in 1993 it coordinated the Slovak clubs. Sixteen of them sent people to the first national meeting in 1994. When it stopped was not found.",
  src=[SK])
V("aufob", "AUFOB", "Slovakia", "Slovakia", 48.67, 19.70, 1996, None,
  "This association of UFO researchers was agreed on in the middle of 1996, and clubs began to join in early 1998. Its own history names some two dozen clubs across Slovakia, from Bratislava and Nitra to Michalovce near the Ukrainian border. How many of them still meet was not found.",
  src=[SK], pn=ONLY)
V("savpj", "SAVPJ", "Slovakia", "Slovakia", 48.90, 19.30, None, None,
  "This volunteer association studies the paranormal in general. Its project UFO klub Slovensko records and assesses sightings, and it offers anonymity to witnesses from the armed forces and the police. It has held a conference called Phoenix since 2018 and was still listing one for 2026. Its founding year was not found.",
  src=[["SAVPJ, UFO klub Slovensko", "https://ufoklubslovensko.webnode.sk/"], ["KPUFO, on SAVPJ", "https://kpufo.eu/2025/08/22/savpj-o-z/"]], pn=ONLY)
V("csaaa", "ČsAAA", "Czechia", "Czechia", 49.80, 15.50, 1990, 1992,
  "Months after the fall of communism, UFO researchers from across Czechoslovakia held the founding congress of this association on 12 May 1990, with Vladimír Liška as president. Quarrels and lack of money broke it up by the end of 1992. Two of its offshoots lasted longer. Its Plzeň branch became KPUFO, and its Záře project became a group of its own.",
  src=[CZ], pn=ONLY)
V("ffc", "Fantastic Facts Club", "Czechia", "Czechia", 50.00, 14.80, 1997, None,
  "Readers of the magazine Fantastická fakta got a club of their own on 13 May 1997. Petr Vokáč chaired it, and the five founders included the writer Ivan Mackerle, known for expeditions in search of unknown animals. It capped its membership at 200, sent out a bulletin and held congresses in Prague in 1997 and 1998. Nothing later was found.",
  ppl=200, pt="At most 200 members, by its own rule", src=[CZ], pn=ONLY)
# Italy
V("cisaer", "CISAER", "Italy", "Rome", 41.9028, 12.4964, 1957, None,
  "The diplomat Alberto Perego founded this centre in Rome in 1957 to study what Perego called electromagnetic aviation, meaning craft from other worlds. It had sections in Milan, Como, Varese, Brescia, Catania and Palermo, and about 100 correspondents abroad by one account. Perego wrote four books between 1957 and 1970 and read the sightings as a turn in world politics. The centre broke up after the foreign ministry sent Perego to Brazil as consul in the 1960s. Later Italian groups took the word Centro from its name.",
  ppl=100, pt="About 100 correspondents, by one account", src=[["CICAP, Alberto Perego and extraterrestrial politics", "https://www.cicap.org/n/articolo.php?id=1801152"], ["Periscopio, on Perego", "https://www.periscopionline.it/un-ferrarese-fra-le-stelle-162660.html"], LOM, SIC])
F("csfc", "Centro Studi Fratellanza Cosmica", "Italy", "Nicolosi", 37.6133, 15.0258, None, 1982,
  "Eugenio Siragusa of Catania claimed to have met two beings on the slopes of Etna in 1962. Followers lived in a community at Nicolosi, on the same volcano, and a local history says that their gifts paid for most of the work. The centre had a branch in Milan and closed in the early 1980s. The movement Nonsiamosoli, led by Giorgio Bongiovanni, grew out of it and spread to Spain and Latin America. Its founding year was not found.",
  src=[SIC, LOM, ["GRIS, on the Cosmic Brotherhood", "https://www.gris.org/2019/01/22/fratellanza-cosmica-nonsiamosoli/"]])
V("quartadim", "Quarta Dimensione", "Italy", "Caprarola", 42.3275, 12.2367, 1972, None,
  "This was the first research group in the area around Viterbo, founded in the hill town of Caprarola in December 1972. It divided its time between UFOs, archaeology and parapsychology. Eight more groups opened in the same small province before the end of 1976, and at least two of them took no interest in UFOs.",
  src=[TUS])
V("arcadia99", "Arcadia '99", "Italy", "Viterbo", 42.4207, 12.1077, 1999, None,
  "Cristiano De Amicis, Mauro Garberoli and Sara Di Gregorio had run three earlier groups in Viterbo between them, none of which lasted two years. They founded this one in January 1999. It held talks and debates and took part in programmes on a local radio station. By the time its history was written it existed only on paper.",
  src=[TUS])
# Britain
V("luforo", "LUFORO", UK, "London", 51.5074, -0.1278, 1959, 1963,
  "The London UFO Research Organisation published a bulletin from December 1959 until the winter of 1963 to 1964. It was the largest British group when it joined with others to form what became the British UFO Research Association in the early 1960s. Its bulletins have been reprinted as a book.",
  src=[["BUFORA, the LUFORO bulletin", "https://www.bufora.org.uk/bufora-publications/luforo-bulletin"], ["UFO Evidence, the state of British ufology", "http://www.ufoevidence.org/documents/doc1541.htm"]])
V("digap", "DIGAP", UK, "Manchester", 53.4808, -2.2426, 1965, None,
  "The Direct Investigation Group on Aerial Phenomena was founded in 1965 and chaired for many years by Arthur Tomlinson. It met every month in a Manchester pub and was still doing so around 1998. An obituary of Tomlinson called it one of the longest-running groups in the country. Whether it outlived Tomlinson was not found.",
  src=[["UFOinfo, obituary of Arthur Tomlinson", "https://www.ufoinfo.com/news/tomlinson.shtml"], ["UFO groups in Manchester, 1998 list", "https://groups.google.com/g/uk.rec.ufo/c/hVrHiOGswVI"]])
V("yufos", "Yorkshire UFO Society", UK, "Leeds", 53.8008, -1.5491, 1981, None,
  "The brothers Graham and Mark Birdsall founded this society in 1981. They also published UFO Magazine, which sold up to 35,000 copies. The society promoted photographs of lights on a cliff at Cracoe as its strongest case. A rival Yorkshire group found a rock face there that reflects the sun and reproduced the effect in 1986. The society went on listing the case as unexplained and broke off relations with the rival group and the British UFO Research Association that year.",
  src=[["David Clarke in Magonia, why Cracoe fell", "http://magoniamagazine.blogspot.com/2013/11/why-cracoe-fell.html"], w("UFO Magazine (UK)", "UFO_Magazine_(UK)")], pn="The marker is at the city where the founders' magazine was published.")
# Denmark, Japan, Indonesia
V("disc", "DISC", "Denmark", "Denmark", 56.00, 9.60, 1957, None,
  "The teacher William Kiørboe founded this contact society on 23 November 1957, three weeks before Denmark's main UFO group began. The name stood for the Danish Interplanetary Society for Contact. Kiørboe collected sighting reports from the public. When it stopped was not found.",
  src=[["Skeptica, on Danish UFO groups", "https://www.skeptica.dk/?p=1078"], ["SUFOI, UFO-Mail 296", "http://www.sufoi.dk/ufo-mails/um-2019/um19-296.php"]], pn=ONLY)
V("msfa", "Modern Space Travel Association", "Japan", "Japan", 35.20, 136.20, 1956, None,
  "Jun'ichi Takanashi founded this association in 1956, a year after the country's first saucer society, and went on publishing research under its name into the 1980s. That society went into recess in 1960, which left Takanashi's as one of the few still working. Its closing year was not found.",
  src=[["Mu magazine, on the first Japanese UFO societies", "https://web-mu.jp/column/64870/"]], pn=ONLY)
V("iun", "Indonesia UFO Network", "Indonesia", "Yogyakarta", -7.7956, 110.3695, 2019, None,
  "Venzha Christ and Setyawan Haryanto declared this network in Yogyakarta on 21 July 2019. It joins 28 community groups, from UFO researchers such as BETA-UFO to astronomy clubs. Scientists from the national space agency have spoken at its yearly conference, and it works with the Bosscha Observatory. The number of people behind the 28 groups was not found.",
  src=[["Liputan6, on the network, 2020", "https://www.liputan6.com/regional/read/4282115/mengenal-iun-jawaban-untuk-rasa-penasaran-soal-ufo-dan-sains-antariksa-di-indonesia"]])
# Latin America
V("somie", "SOMIE", "Mexico", "Mexico City", 19.4326, -99.1332, 1989, None,
  "Mexico's sceptical society was registered on 23 August 1989 with 14 founding members, among them the writer Mauricio José Schwarz and the UFO researchers Luis Ruiz Noguez and Héctor Escobar. It published seven issues of the journal Perspectivas Ufológicas in the 1990s. Its members organised a congress in Mexico City in 1996. It also gave the sceptical side of a subject that Mexican television was covering with enthusiasm. Whether it still exists was not found.",
  ppl=14, pt="14 founding members in 1989", src=[["El Detractor, on SOMIE, 2015", "http://elespaciodeldebunker.blogspot.com/2015/07/zetetic-y-la-critica-desde-la.html"]])
V("apu", "Peruvian Association of Ufology", "Peru", "Lima", -12.0464, -77.0428, 2012, None,
  "Anthony Choy, who had worked in the air force's own UFO office, directed this association when it was new. On 13 April 2012, at an event in a hall of the Peruvian Congress, it asked for the release of the state's UFO files under the country's information law. It had representatives in Arequipa, Huánuco, Piura and Ica. Whether it received an answer was not found.",
  src=[["Astroufo, on the event in Congress, 2012", "http://astroufoperu.blogspot.com/2012/04/presentacion-de-la-apu-en-el-congreso.html"], ["Anthony Choy, Spanish Wikipedia", "https://es.wikipedia.org/wiki/Anthony_Choy"]])
V("proyectobo", "Proyecto Ovni", "Bolivia", "Bolivia", -17.20, -65.10, 2012, None,
  "Researchers from Bolivia and Colombia began this project in Bolivia in 2012. In late 2016 the Colombian ufologist Ana Victoria Cano took its films and talks to La Paz, Cochabamba, Santa Cruz, Sucre and Tarija. It is the only Bolivian group for which a source was found.",
  src=[["Opinión, Cochabamba, October 2016", "https://www.opinion.com.bo/articulo/tendencias/ldquo-mirar-cielo-rdquo/20161002185400671506.html"]], pn=ONLY)
V("vcp", "Vigilantes del Cielo del Paraguay", "Paraguay", "Paraguay", -23.60, -57.90, 2012, 2014,
  "Ronald Maidana, the author of a book on UFO reports in Paraguay, founded this team to watch the night sky with low-light cameras. It lasted two years. The only source is the founder's own page.",
  src=[["Ronald Maidana's own page", "https://maidanainvestigaciones.wordpress.com/about/"]], pn=ONLY)
# United States, clubs
V("cleveland", "Cleveland Ufology Project", US, "Cleveland, Ohio", 41.4993, -81.6944, 1952, None,
  "This club says that it was founded in March 1952 and is the oldest UFO group in the world, though a newspaper in 2001 dated it to 1958. It still meets on the third Saturday of the month and speaks at public libraries. Some of its members also investigate for the Mutual UFO Network. A member of the 1960s, Rick Hilberg, helped to bring the first national UFO convention to the city in 1964.",
  src=[["Cleveland Ufology Project", "https://clevelandufo.com/?page_id=31"], ["Cleveland Scene, January 2001", "https://www.clevescene.com/news/unidentified-1476029/"]])
V("uapa", "United Aerial Phenomena Agency", US, "Cleveland, Ohio", 41.4993, -81.6944, 1966, None,
  "This Cleveland group was founded in 1966 and is known for its quarterly newsletter, Flying Saucer Digest, which Rick Hilberg edited. It had about 650 subscribers at its height in the 1970s and fewer than 200 by 2001, a fall that follows the fading of printed newsletters in general. Hilberg also belonged to the Cleveland Ufology Project. Whether the newsletter still appears was not found.",
  ppl=650, pt="About 650 subscribers in the 1970s, under 200 by 2001", src=[FAQ4, ["Cleveland Scene, January 2001", "https://www.clevescene.com/news/unidentified-1476029/"]])
V("liufon", "Long Island UFO Network", US, "Long Island, New York", 40.80, -73.00, 1988, None,
  "This network had about 400 members and looked into about 70 reports in 1991. Its leaders believed that a craft had come down in Southaven Park, near Brookhaven National Laboratory. In 1996 its chairman was arrested over an alleged plot to harm three local officials with radioactive material. The chairman was found unfit for trial, later pleaded not responsible by reason of insanity and was sent to a psychiatric hospital. Nothing was found on the group after that.",
  ppl=400, pt="About 400 members in the 1990s", src=[["Article on the arrest of the chairman, copy", "https://bibliotecapleyades.net/bb/ford.htm"], ["The Cinemaholic, on the case", "https://thecinemaholic.com/john-ford/"], ["Long Island UFO Update, December 1991", "https://www.ufomagazines.com/long-island-ufo-update-john-ford-long-island-ufo-update-vol-02-no-12/"]], pn="The marker is in the middle of Long Island, because no public office was found.")
V("saucernews", "Saucer News", US, US, 40.55, -74.40, 1954, 1968,
  "James Moseley helped to start this magazine in July 1954 under the name Nexus. Its tone was irreverent, and it mixed research with gossip and hoaxes. Moseley sold it to Gray Barker in 1968 and two years later began the newsletter that became Saucer Smear. The year shown as its end is the year of the sale.",
  src=[w("James W. Moseley")], pn="Only the region around New York is known, so the marker is not at a real address.")
V("indianagroup", "Aerial Phenomenon Research, the Indiana Group", US, "Mount Vernon, Indiana", 37.9323, -87.8950, 1986, None,
  "This group answered sighting reports across Indiana and published a newsletter. It was founded in 1986 in Mount Vernon, a river town that was already home to a one-person filter centre that had sorted reports from six states since 1971. Nothing later than the 1990s was found.",
  src=[FAQ1, FAQ4])
V("fsic", "Flying Saucer Information Center", US, "Pasadena, Maryland", 39.1073, -76.5711, 1954, None,
  "Founded in 1954, this centre in Maryland handed out literature on saucers and taught that beings from space would help people through coming changes in the atmosphere. It was still listed in the 1990s. Its later history was not found.",
  src=[FAQ1])
V("frcneb", "Fortean Research Center", US, "Lincoln, Nebraska", 40.8136, -96.7026, 1982, None,
  "Ray Boeche founded this centre in 1982 to study UFOs together with other reports that science sets aside. It ran a computer bulletin board in the years before the web. It was last found in a list from the 1990s.",
  src=[FAQ1])
V("ufoirc", "UFO Information Retrieval Center", US, "Phoenix, Arizona", 33.4484, -112.0740, 1966, None,
  "This centre took no members. It collected and published information, kept a library of 200 volumes and issued a bibliography of the subject. It was founded in 1966 and was still listed in the 1990s.",
  src=[FAQ4])
# United States, faiths and contact circles
V("understanding", "Understanding, Inc.", US, "El Monte, California", 34.0686, -118.0276, 1955, 1989,
  "Daniel Fry, a rocket technician, claimed to have ridden in a craft from White Sands in 1950, and started this society in El Monte in 1955 with nine members. It wanted nations and creeds to find what they agree on. By 1975 it had registered 86 local units, 48 of them in California, three in Canada and one in Nigeria. Five people were enough to form one, and most were active in the early 1960s. Its magazine ended in 1979 and its last newsletter came out in June 1989.",
  src=[["Håkan Blomqvist, the rise and fall of Understanding, Inc.", "https://danielfry.com/news/2018/08/02/hakan-blomqvist-on-the-rise-and-fall-of-understanding-inc/"], FSG, w("Daniel Fry")], role={"promo": "Spread its founder's contact story through 86 local units."})
F("sananda", "Association of Sananda and Sanat Kumara", US, "Mount Shasta, California", 41.3099, -122.3106, 1965, None,
  "In December 1954 Dorothy Martin of Chicago told a small circle that a flood would come on the 21st and that saucers would carry believers away. Nothing came. Social psychologists who had joined in secret wrote that failure made most of the circle believe more firmly, and their book, When Prophecy Fails, made the idea of cognitive dissonance famous. A study published in November 2025 says that they steered the group and misreported what it did afterwards. Martin went to Peru, returned in 1961 as Sister Thedra and founded this association in 1965. It kept no membership count. One reference work guessed at thousands.",
  src=[FSG, w("The Seekers (rapturists)"), ["The Debrief, on the study of 2025", "https://thedebrief.org/alarm-bells-went-off-new-research-takes-a-critical-look-at-the-landmark-ufo-cult-study-when-prophecy-fails/"]])
F("cosmiccircle", "Cosmic Circle of Fellowship", US, "Chicago", 41.8781, -87.6298, 1954, None,
  "William Ferguson, who had served a year in prison for fraud over a healing device, founded this circle in Chicago in 1954 with Edward Surine and Edna Valverde. It teaches that a brotherhood in space is making the earth ready for the return of Jesus. Ferguson died in 1967. The circle had 41 members in the Chicago area in 2002 and was still printing Ferguson's booklets. Nothing more recent was found.",
  ppl=41, pt="41 members in the Chicago area in 2002", src=[FSG, REL])
F("delval", "Delval UFO", US, "Ivyland, Pennsylvania", 40.2079, -75.0727, 1972, None,
  "Anthony and Lynn Volpe founded this group north of Philadelphia in 1972 to receive messages from what they call the Space Brothers and Sisters. It reported about 400 members in the United States in 1992, with others in Japan and Australia, and it published a magazine called The Awakening. A reference work from the following decade says that one group still met every month at its base. Its present state was not found.",
  ppl=400, pt="About 400 members in the United States in 1992", src=[FSG, FAQ1])
F("markage", "Mark-Age", US, "Pioneer, Tennessee", 36.5148, -84.3130, 1962, None,
  "Scholars call this one of the largest contact groups, although it has published no count. Charles Gentzel and Pauline Sharpe incorporated it in Miami in 1962, and by 1999 it had moved to a small town in Tennessee. It expected Jesus to return with a fleet of craft in about the year 2000 and went on after the date had passed. Sharpe led it from Gentzel's death in 1981 until dying in 2005. It was still working in about 2007.",
  src=[w("Mark-Age"), FSG], pn="No office was found, so the marker is in the middle of the town.")
F("starlight", "Star Light Fellowship", US, "New York", 40.7128, -74.0060, 1962, None,
  "Sterling Warren and Jackie Altisi started this circle in New York in 1962. Altisi was the main channel for messages from beings on other worlds, one of whom was introduced as an aide to the King of the Moon. Its courses were said to be given by masters without bodies. It was busiest in the 1970s and published a magazine, The Star Light Messenger, twice a year. No later trace was found.",
  src=[FSG, REL])
F("solarlight", "Solar Light Retreat", US, "White City, Oregon", 42.4374, -122.8592, 1966, None,
  "Marianne Francis, who later took the name Aleuti Francesca, moved to Oregon in 1965 and incorporated this retreat the next year. It passed on messages said to come from a mother ship of the Saturn Command, which announced the end of an age of 2,600 years and a golden one to follow. It took no members and reached people through a newsletter called Starcraft and through Francesca's lectures abroad. When it closed was not found.",
  src=[FSG, REL])
F("startemple", "Cosmic Star Temple", US, "Grants Pass, Oregon", 42.4390, -123.3284, 1960, None,
  "Violet Gilbert claimed a journey to Venus in 1939 and another to Mars in 1955, and an order from the space brothers to say nothing until 1960, the year this temple opened. Gilbert dated a first contact to 1937. The temple taught healing with colours and described the space brothers as kindly beings who wanted to stop humanity from destroying itself. The last sources are from 1968 and 1969.",
  src=[FSG, REL])
F("universariun", "Universariun Foundation", US, "Tucson, Arizona", 32.2226, -110.9747, 1958, None,
  "Zelrun and Daisy Karsleigh formed this foundation in Portland, Oregon, in 1958 and led it for decades. It teaches messages that they received from ascended masters and space masters, who were said to want to free the earth from fear. An elected board of seven ran it beside the founders. It later moved to Tucson, where it had a sanctuary and a bookshop. Its size was not found, and its present state was not confirmed.",
  src=[FSG, REL])
F("unisoc", "Universe Society Church", US, "Hollywood, California", 34.0928, -118.3287, 1951, None,
  "Hal Wilcox founded this church as an institute of parapsychology in 1951 and changed its course after claiming contact in 1963 with a being from the planet Selo. It taught that the universe has seven sectors, that saucers are the ships of colonists and that people return in life after life until they learn to live by God's laws. It took its present name in the early 1980s. It had a single centre in 1988, and nothing later was found.",
  src=[FSG, REL])
F("whitestar", "White Star", US, "Joshua Tree, California", 34.1347, -116.3131, 1957, None,
  "Doris LeVesque worked in Joshua Tree, near the site of the saucer conventions of the 1950s, and started to publish messages from the Ashtar Command in 1957. The messages said that the atomic age had put the earth in danger and that love and meditation could still prevent a disaster. Followers across the country received them by post in a newsletter called White Star Illuminator. When it ended was not found.",
  src=[FSG, REL])
F("etearth", "Extraterrestrial Earth Mission", US, "Sedona, Arizona", 34.8697, -111.7610, 1986, None,
  "This group teaches that visitors take over human bodies with the owner's consent. It dates itself from 3 March 1986, when a being called Avinash was said to have entered a man in Bellevue, Washington. New leaders with new names have been announced in the same way several times since. It was chartered in Arizona through the Universal Life Church, which ordains anyone who asks, and moved from Sedona to Hawaii in 1993. Its size was not found.",
  src=[FSG, REL])
F("oneworld", "One World Family Commune", US, "Berkeley, California", 37.8715, -122.2730, 1967, 2010,
  "Allen Noonan, who claimed contact near Giant Rock in 1954, formed this commune in San Francisco in 1967. It opened vegetarian restaurants and taught that beings called the Galactic Elohim would rescue the earth. More than 100 people belonged at its height. Fifty-five adults and 25 children lived in its two Berkeley houses in 1973, and about 20 adults were left by 1978. Four members still lived together when Noonan died in 2010, the year shown here as its end.",
  ppl=100, pt="More than 100 members at its height in the 1970s", src=[w("One World Family Commune")])
F("groundcrew", "Ground Crew Project", US, US, 37.40, -120.80, None, None,
  "Sheldan Nidle founded this movement in the 1980s, and it was among the first contact faiths to live on the internet. It expected a mass landing in 1996 and 1997. When none came it split in two. Nidle's part, the Planetary Activation Organization, claimed hundreds of local groups in 29 countries by 2000, a number that nobody has checked. A scholar who followed it says that its members cannot be counted.",
  src=[w("Ground Crew Project")], pn=ONLY)
F("gaf", "George Adamski Foundation", US, "Vista, California", 33.2000, -117.2425, 1965, None,
  "After the contact claimant George Adamski died in 1965, two close followers, Alice Wells and Charlotte Blob, formed groups to carry on the teaching. Wells's became this foundation, in Vista. It kept the story of Adamski's meeting with a man from Venus in 1952 in print, along with photographs of saucers that have long been judged fakes. Wells led it until dying in 1980, and Fred Steckling after that. Its present state was not confirmed.",
  src=[FSG, REL, w("George Adamski")])
E_ = set("""rnc charlesfort fcne aaovnis adem giup ufovideo ufokosice aufob ffc cisaer quartadim arcadia99 digap yufos disc msfa somie apu proyectobo uapa liufon indianagroup fsic frcneb ufoirc
  cosmiccircle delval markage starlight solarlight startemple universariun unisoc whitestar etearth groundcrew gaf kkk sananda""".split())   # no sign of recent work, no closing year found
