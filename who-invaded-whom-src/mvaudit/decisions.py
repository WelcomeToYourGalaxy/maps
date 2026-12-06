"""Hand decisions of round seventy-six. S.txt lists the 307 changes where a state new in the border data covers 70 per cent or more of
its predecessor's land (iou >= 0.7, from audit_moves.py); S_KEEP are the line numbers that are real takeovers or independence and keep
their ordinary meaning. X.txt lists 288 changes whose written note calls the border data wrong or unmatched; each line number is sorted
into x (no such change happened), l (a real change, but the border data names the wrong state on one side), s (a renaming), d (doubtful
or thin record) or left as it is."""
S_KEEP = {9,20,22,23,26,41,42,43,48,56,64,69,78,80,85,88,89,92,123,124,125,139,145,150,156,157,165,173,179,188,196,207,220,224,236,247,249,256,259,261,262,265,269,271,283,284,288,291}
X_X = {5,6,7,8,9,10,12,13,15,17,18,19,20,23,24,35,36,37,41,42,44,46,53,56,57,58,63,65,67,68,70,72,73,74,76,77,78,79,82,83,84,85,86,92,100,101,103,104,107,108,109,110,111,112,117,118,119,121,122,125,133,
       143,145,147,149,151,154,156,157,160,161,162,163,164,166,167,170,173,177,178,180,181,184,185,186,187,188,189,193,194,195,196,197,198,199,200,203,204,205,206,212,213,215,217,219,220,221,223,224,225,226,231,233,234,236,237,238,239,240,241,242,243,244,245,246,247,248,249,250,251,252,253,254,255,256,259,260,261,263,264,265,269,272,273,274,276,277,279,280,282,284}
X_S = {22,91,120,134,135,190,201,211,235}
X_D = {25,26,90,98,99,102,136,175,262,270,287}
X_L = {0,1,2,3,4,11,14,16,21,27,28,29,30,31,32,33,38,39,40,43,45,47,48,49,50,51,52,54,55,59,60,61,62,64,66,69,71,75,80,81,87,88,89,93,94,95,96,97,105,106,113,114,115,116,123,124,126,127,128,129,130,131,132,137,138,139,
       140,141,142,144,146,148,150,152,153,155,158,159,165,168,169,171,172,174,176,179,182,183,191,192,202,207,208,209,210,214,216,218,222,227,228,229,232,257,258,266,267,268,271,275,278,281,283,285,286}

# Round seventy-seven. A.txt (mvaudit/list_a.py) lists the 205 unclassified changes into a state new in the border data whose outline
# covers 40 to 70 per cent of its predecessor's. Line numbers sorted by reading each note. Left ordinary: conquests from outside,
# civil-war victories, a state splitting into parts, independence.
A_S = {1,5,8,13,15,16,18,32,34,38,45,54,55,60,63,64,70,73,76,78,79,81,82,83,88,90,91,92,94,98,104,106,107,108,110,113,118,122,129,130,131,132,135,136,137,142,145,146,147,148,151,154,156,157,158,160,162,164,167,176,177,178,179,180,183,187,189,193,197,199,202}
A_X = {89}
A_L = {48,67,123,140,161,182,194,195}
A_D = {7,14,17,21,52,59,69,77,109,115,134}
# B.txt (same round): unclassified changes between two labels of one empire, family or country. Civil wars, conquests and
# splits are left ordinary.
B_S = {5,15,16,17,18,19,21,24,27,30,31,39,40,41,42,44,46,47,49,52,53,54,58,60,67,71,72,74,75,82,83}
B_X = {37,51}
B_L = {22,26,28,38,45,48,50}
B_D = {55,64}
# C.txt (same round): the 1,267 remaining notes that say something about the border data, a label, a name or an approximation.
# 474 of them only remark on a date and were left ordinary without a decision; the other 793 (mvaudit/C2.txt) were read.
# s: the note calls it a change of label or name for the same rule. x: the note says nothing passed (a raid, a claim or a march drawn
# as held land and its "return", an entry with no event behind it, a drawing error). l: a real change with a wrong or misleading
# name on one side. d: the note calls the drawing rough, loose or doubtful, or the data draws an occupation as the occupier's land.
C_S = {11,13,14,15,16,17,18,19,20,21,26,27,31,36,40,55,65,66,86,95,112,152,157,159,168,209,217,226,227,235,246,248,251,254,255,256,260,291,307,312,314,322,323,329,330,331,332,341,346,348,351,353,356,357,358,360,
       364,368,380,382,386,387,389,393,398,401,405,411,448,451,462,480,482,483,489,492,493,513,538,539,540,552,575,582,601,613,620,633,638,647,660,667,673,678,681,682,689,695,696,698,
       717,736,739,740,747,751,754,755,758,764,777,787,799,800,802,806,812,815,823,826,828,837,838,875,904,928,934,954,959,967,971,976,977,978,987,995,996,999,1000,1017,1032,1070,1071,1072,1073,1074,1075,1076,1077,1078,
       1128,1142,1154,1169,1180,1234,1251,1253}
C_X = {25,57,64,74,83,99,102,134,138,139,141,142,184,185,186,188,189,199,201,202,210,237,249,261,264,378,383,392,396,397,400,452,454,455,463,516,524,526,529,533,534,556,627,671,677,685,693,694,701,705,
       761,776,810,817,885,922,973,979,998,1038,1114,1133,1146,1157,1197}
C_L = {2,29,30,32,33,37,44,45,53,58,60,61,62,63,78,79,89,92,96,101,103,121,124,164,171,173,176,178,180,182,183,195,205,206,216,222,228,233,240,266,269,272,277,287,294,298,300,301,313,320,321,326,327,335,340,345,359,
       370,371,375,377,384,391,399,404,413,419,430,431,432,436,441,447,449,461,467,472,485,494,496,501,507,514,517,519,520,521,527,530,531,535,536,543,544,558,581,585,588,594,611,612,628,635,642,643,644,646,650,651,653,655,676,690,691,699,700,707,708,711,712,715,
       720,721,730,742,748,757,759,762,770,771,775,781,789,824,825,830,842,845,857,870,884,892,898,903,912,915,943,944,945,948,952,962,964,965,966,975,989,991,992,993,1001,1005,1006,1009,1011,1012,1013,1014,1029,1036,1037,1046,1047,1057,1059,1063,1065,1066,1067,1086,1090,1092,1095,1108,1113,
       1116,1123,1126,1130,1132,1135,1137,1140,1141,1152,1166,1172,1179,1194,1206,1208,1229,1247,1250,1254,1256,1258}
C_D = {7,35,46,49,52,75,81,88,91,94,110,120,125,126,127,128,135,140,149,156,158,163,165,177,187,192,204,211,219,221,229,234,236,238,242,250,252,257,259,265,284,285,290,293,318,328,352,
       365,372,374,376,385,406,433,440,444,445,446,459,464,465,466,468,470,471,477,479,481,488,495,497,500,502,510,511,525,560,562,567,573,576,578,579,607,621,631,632,645,656,658,661,669,683,686,692,704,709,
       746,767,774,779,819,829,883,897,923,925,930,932,942,955,961,968,970,972,984,1024,1048,1049,1055,1100,1109,
       1117,1118,1120,1121,1122,1124,1129,1134,1139,1159,1163,1165,1178,1181,1184,1186,1187,1188,1189,1190,1191,1192,1193,1214,1218,1222,1223,1226,1235,1242,1243,1245,1249}

# Round seventy-eight: step c. mvaudit/D.txt (written once by mvaudit/list_d.py) lists 880 unclassified changes that form 440
# back-and-forth pairs: a change and its return between the same two states within 40 years, about the same place and size.
# All 880 notes were read. Most are real: a conquest or wartime occupation and its loss, a revolt and its end. Marked here:
# x: a raid, march, siege or camp drawn as held land, and its "return" (Alaric in Greece and Italy, the Vandals' two weeks in
#    Rome, Khosrow I's raid of 540, the Avars before Constantinople in 626, the Tibetans' two weeks in Chang'an, the Vikings before
#    Paris, the Mongols in Hungary in 1241, Timur in Syria, the Crimean raid on Moscow, armies passing through in the wars of
#    1618 to 1648 and 1740 to 1748, Lettow-Vorbeck's march through Mozambique), or a change the note says did not happen.
# d: overlordship, tribute or a protectorate drawn as held land; an occupation under which the country's own government went on
#    (Russia, Britain and the Soviet Union in Iran, Britain in Iraq, the United States in Haiti, Russia in Manchuria); a
#    rebellion drawn as a state with wide borders; or a note that calls the drawing approximate.
# l: a real change with a wrong name on one side.
D_X = {49,66,80,81,92,93,98,99,100,101,114,115,120,121,128,129,138,139,140,141,156,157,180,181,182,183,192,193,201,218,226,
       230,231,233,244,245,334,335,336,337,390,391,400,401,430,431,438,439,446,447,496,497,508,509,536,588,589,598,599,
       688,689,814,815,816,817,878,879}
D_L = {752,753}
D_D = {48,74,75,90,91,124,125,162,163,166,167,168,169,170,171,190,200,203,211,215,232,252,253,308,309,340,341,348,349,
       380,381,392,393,428,429,465,470,471,514,526,527,533,537,554,579,597,611,641,736,737,740,772,773,778,779,780,781,
       783,791,792,793,794,795,797,802,803,808,809,852,853,856,857}

# Round eighty: step d. mvaudit/E.txt (written once by mvaudit/list_e.py) lists the 840 changes marked d (doubtful) in round
# seventy-nine's mvkind.js, with their notes. All 840 were read a second time. Most stay d: their notes say the record is thin,
# which is what d means. Marked here:
# E_X: the note says plainly that the change did not happen: the land stayed with the loser (Carthage's home land in 247 BCE,
#   Lemnos under Athens, Portoferraio under Tuscany, Kinsale after 1602, Tashkent under the Kazakhs, the Belgian strip behind the
#   Yser, south Lebanon until 2000), the gainer never ruled there (the country north-east of Ankara, the Kuwait coast, Ewe land
#   east of the Volta, Phari in Tibet), the direction is the reverse of the treaty (the Danube delta in 1812 and 1836), the writer
#   knows of no event for it (Auvergne 1352, Nevers 1521), or it is the "return" of a change already false.
# E_L: a real change or real period of control with the wrong state named on one side, or drawn in the wrong place: Cai's land
#   around Zhengzhou, which was Zheng's; the Habbari of Sindh sixty years after they ended; the Germiyanids of Kütahya put in
#   upper Mesopotamia; Berg given land in the Rhön it never held; western New Guinea taken by American forces drawn as Australia's.
E_X = {1,46,62,113,151,166,177,215,239,268,272,313,493,507,519,549,569,570,579,592,595,602,605,612,614,616,622,623,625,692,698,
       723,732,741,745,752,793,838}
E_L = {10,15,17,20,25,32,47,51,81,171,174,203,233,255,260,261,266,289,314,318,319,346,381,390,392,403,407,409,423,427,430,444,
       445,452,490,504,527,538,539,547,550,556,561,563,575,581,585,588,596,600,708,715,717,721,726,728,729,735,743,750,758,759,
       760,764,773,783,791,805,809,812,813,825,830}

# Round eighty-one: step e, first batch. mvaudit/H.txt (written once by mvaudit/list_h.py) holds the 430 unclassified changes that
# fail one of two mechanical tests on borders.json: "grew" (the loser's outline in the year of the change is no smaller than the
# year before, so the gainer takes land while the loser loses none) and "swap" (the gainer has no earlier outline, the loser none
# after, and the land is most of the loser: the shape of a renaming). All 430 were read.
# H_S: the same state under a new name, a union of the same lands, or a dissolution (Norway out of Denmark-Norway, Bavaria into
#   the German Empire, South Yemen into Yemen, East Germany into the Federal Republic, Curaçao out of the Netherlands Antilles).
# H_X: the change did not happen: Cornwallis's camp at Yorktown drawn as a British gain, the failed British attack on Buenos
#   Aires, the Versilia that stayed Tuscan, a Japanese landing on the Fujian coast that withdrew in five months.
# H_L: a real change with the wrong state named (Thessaloniki taken from Venice, not Byzantium; Qeshm and Ambon taken from
#   Portugal, not Spain; Białystok and Kraków taken from Prussia and Austria, not from France).
# H_D: tribute, a protectorate, a lease, a joint occupation, or a wartime occupation under which the country's own government
#   went on (Britain in Egypt, the Majeerteen treaty with Italy, the Alaska panhandle lease, Oregon held jointly).
H_S = {56,77,114,142,148,158,163,186,187,197,217,219,223,284,332,340,353,354,357,366,369,404,419,420,422,425,426,427,429}
H_O = {1}
H_X = {55,78,88,100,171,185,234,298,322,323,334,409}
H_L = {5,8,9,74,192,227,228,271,314,324,325,381,389,396}
H_D = {6,11,45,54,69,80,82,94,101,116,149,150,205,210,226,243,257,265,274,277,278,279,286,352,355,356,374,376,377,385,386,388,395,406}

# Round eighty-five. F.txt (mvaudit/F.txt) lists the 1,045 changes that the weak-signal screen flagged on their geometry alone:
# [solo] the only change of its year for that pair, [far Nkm] land far from the gainer's other ground, [flood N] the same pair
# N times over. The flag is not a doubt about the history, so each note was read. Lines 0 to 149 were read in round seventy-eight
# and nearly all were real. Lines 150 to 429 were read in this round, with two rules written down:
#   x  the note itself says no transfer took place, or that the record does not support one, or describes a raid whose army left.
#   d  overlordship changed but the land stayed under its own ruler: tribute, vassalage, a trading fort, a dynasty that survived.
# Splits of one state into parts stay ordinary, as in rounds seventy-seven and eighty-one.
# Lines 430 to 1,044 were read in round eighty-six, by the same two rules. Leases to a chartered company and protectorates
# where the ruler kept his throne go to d; an army that left within months, and a note that says the record shows no change,
# go to x; a union, a dissolution or a personal union of the same lands goes to s. Colonial labels that stand for many separate
# holdings (New France, Portuguese Empire, the East Africa Protectorate) are explained in WI.stlabel instead of marked here.
F_X = {178, 181, 310, 311, 341, 383, 425,
       430, 431, 525, 530, 558, 589, 624, 625, 762, 841, 843}
F_D = {189, 190, 308, 324, 347, 351, 422,
       433, 439, 451, 452, 454, 462, 471, 548, 549, 595, 660, 699, 715, 722, 733, 772, 773, 774, 775, 783, 788, 789, 828, 884}
F_S = {239, 282, 340,
       465, 505, 687, 939, 1006, 1008, 1041}
F_L = {196, 294,
       468, 476, 488, 500, 501, 520, 521, 596, 646, 655, 674, 679, 692, 856, 857, 990, 1026}


# Round eighty-six, step e. With F.txt finished, the 4,005 changes nobody had looked at were screened on the words of their own
# notes, for the five shapes that the hand reading had shown produce false changes: a note that says no transfer took place, a
# raid, a change of overlordship only, a lease, and a note that calls the border data's own moves or labels approximate or
# doubtful. 211 of the 4,005 matched and all 211 were read. mvaudit/screen_notes.py writes the list again.
# The rules are the ones written down for F.txt, with one addition: a note that calls the moves, the line, the drawing or the
# labels approximate or doubtful goes to d, while a note that says only that the date is approximate stays ordinary, since a
# wrong date is handled by data/mvyear.js.
G_X = {
  "1385|Golden Horde|Qara Qoyunlu",
  "1395|Holy Roman Empire Minor States|Kingdom of Sweden",
  "1395|Timurid Empire|Chagatai Khanate",
  "1830|Dutch East Indies|Sultan of Yogyakarta",
  "1917|British Empire|Kingdom of Greece",
  "970|Kievan Rus'|Byzantine Empire",
}
G_D = {
  "1973|Arab Republic of Egypt|State of Israel",  # round 105: all of Sinai drawn as Egypt's; Egypt held only strips by the canal
  "-1700|Assyria|Babylonia",
  "-284|Qi|Lu",
  "-50|Han Dynasty|Wusun",
  "-600|Median Kingdom|Kingdom of Urartu",
  "-63|Kingdom of Osroene|Parthian Empire",
  "-700|Neo-Assyrian Empire|Elam",
  "-700|Neo-Assyrian Empire|Phoenicia",
  "-800|Neo-Assyrian Empire|Babylonia",
  "-91|Shunga Empire|Indo-Greeks",
  "1056|Ghaznavid Empire|Chauhan Dynasty",
  "1056|Sind-Habbari Dynasty|Chauhan Dynasty",
  "1085|Great Seljuk Empire|Kingdom of Georgia",
  "1085|Great Seljuk Empire|Shirvan",
  "1094|Almoravid Dynasty|Taifa of Toledo",
  "1111|Hoysala Kingdom|Western Chalukya Empire",
  "1139|Kara-Khitans|Qocho Kingdom",
  "1147|Kara-Khitans|Khwarezmid Dynasty",
  "1236|Mamluk Dynasty|Paramara Dynasty",
  "1250|Crown of Castile|Taifa of Murcia",
  "1250|Mongol Empire|Southern Song",
  "1305|Kingdom of Bohemia|Duchy of Racib\u00f3rz",
  "1326|Beylik of Teke|Beylik of Hamid",
  "1326|Hoysala Kingdom|Yadava Dynasty",
  "1333|Kingdom of Poland|Kingdom of Bohemia",
  "1333|Teutonic Order|Duchy of Masovia",
  "1352|Majapahit|Samudera Pasai Sultanate",
  "1395|Timurid Empire|Golden Horde",
  "1402|Ottoman Empire|Moravian Serbia",
  "1402|Timurid Empire|Golden Horde",
  "1440|Sultanate of Bengal|Eastern Ganga Kingdom",
  "1507|Safavid Dynasty|Samtskhe-Saatabago",
  "1521|Golconda Sultanate|Vijayanagara Empire",
  "1547|Toungoo Dynasty|Shan States",
  "1564|Nogai Horde|Crimean Khanate",
  "1564|Toungoo Dynasty|Kingdom of Mrauk U",
  "1579|Ottoman Empire|Kingdom of Imereti",
  "1636|Later Jin Dynasty|Ming Dynasty",
  "1640|Sultanate of Johor|Sultanate of Aceh",
  "1653|Toungoo Dynasty|Southern Ming",
  "1702|Qing Dynasty|Tibet",
  "1744|Afsharid Iran|Ottoman Empire",
  "1791|Emirate of Bukhara|Durrani Empire",
  "1811|Emirate of Diriyah|Sultanate of Oman",
  "1811|Sultanate of Oman|Qajar Dynasty",
  "1820|Talpur Dynasty|Durrani Empire",
  "1822|Talpur Dynasty|Durrani Empire",
  "1836|Sokoto Caliphate|Oyo Empire",
  "1846|California Republic|Centralist Republic of Mexico",
  "1866|French Indochina|Cambodia",
  "1885|French Indochina|Nguy\u1ec5n Dynasty",
  "1890|British Africa|Sultanate of Zanzibar",
  "1890|British Colonial Empire|Negeri Sembilan",
  "1890|British Colonial Empire|Pahang Kingdom",
  "1890|British Colonial Empire|Sultanate of Zanzibar",
  "1890|Dutch East Indies|Sultanate of Bima",
  "1890|Italian Africa|Sultanate of Hobyo",
  "1895|British Colonial Empire|Kingdom of Sarawak",
  "1905|British Colonial Empire|Kelantan",
  "1905|British Colonial Empire|Sultanate of Terengganu",
  "1911|British Colonial Empire|Kedah-Perlis District",
  "1911|British Colonial Empire|Sultanate of Kedah",
  "1912|French Africa|Sharifian Empire",
  "1912|Kingdom of Spain|Sharifian Empire",
  "1914|Russian Empire|Republic of Uryankhay",
  "306|Late Pallava Empire|Early Cheras",
  "306|Late Pallava Empire|Early Cholas",
  "306|Late Pallava Empire|Early Pandyas",
  "353|Kamarupa Kingdom|Gupta Empire",
  "441|Vandal Kingdom|Western Roman Empire",
  "546|Ch\u00e1mpa|Liang Dynasty",
  "638|Kingdom of Armenia|Byzantine Empire",
  "644|Rashidun Caliphate|Kingdom of Armenia",
  "647|Rashidun Caliphate|Kingdom of Armenia",
  "661|Byzantine Empire|Rashidun Caliphate",
  "724|Umayyad Caliphate|Byzantine Empire",
  "806|Rashtrakuta Dynasty|Late Pallava Empire",
  "960|Utpala Dynasty|Samanid Empire",
  "990|Caliphate of C\u00f3rdoba|Kingdom of Le\u00f3n",
}
G_S = {
  "1868|Empire of Japan|Tokugawa Shogunate",
}
G_L = {
  "1094|Norman Italy|Fatimid Caliphate": "the Arab rulers of Malta, under the Kalbids of Sicily",
  "1564|Toungoo Dynasty|Ming Dynasty": "the Shan hill states, which sent tribute to the Ming",
  "1572|Tsardom of Russia|Nogai Horde": "the Bashkir clans, who had paid tribute to the Nogai and to Kazan",
  "1900|Belgian Congo|Mahdist State": "Britain, which leased the Lado Enclave to the Congo Free State"
}
