# Round forty-two: the next countries, one rule per level. Run by
# build_local_bodies.py (it shares its L() and cp()), after round forty-one.
#
# Each rule was written from the article itself: the constitution's text at
# the Constitute Project, or the national act where the constitution leaves
# the bodies to a law. A field the text does not state is left out, so many
# levels have a council and no head.
#
# Left out on purpose, because no elected council is sitting everywhere (see
# tools/govprofile/sub_hand.py and subnational.json): Tunisia, Egypt, Niger,
# Burkina Faso, Mali, Haiti, Afghanistan, Yemen, Sudan, Angola,
# Guinea-Bissau, Madagascar and Sri Lanka's provincial councils. Guinea
# elected its councils in 2026; its new constitution has not been read for
# this yet. The six one-party states stay out, as in round forty.
#
# `first=True` marks a state, province or region, so that the Every Seat,
# Every Office build, which draws those from its own list, does not draw them
# again as local councils.
def F(*a, **k):
    d = L(*a, **k); d['first'] = True; return d
def law(l, u): return {'l': l, 'u': u}

# ---------------------------------------------------------------- Europe
C['AUT'] = [
 L('municipality of Austria', ['Q667509'], ('Municipal council', 'Gemeinderat'), ('Mayor', 'Bürgermeister'), '',
   [cp('Austria_2013', 'Austria', 'art. 117(1)')], osm=True, notin=['Q1741']),
 F('state (Land) of Austria', ['Q261543'], ('State parliament', 'Landtag'), ('Governor', 'Landeshauptmann'),
   'heads the state government, which the state parliament elects', [cp('Austria_2013', 'Austria', 'arts. 95 and 101')]),
]
C['BEL'] = [
 L('municipality of Belgium', ['Q493522'], ('Municipal council', 'gemeenteraad / conseil communal'),
   law=[cp('Belgium_2025', 'Belgium', 'arts. 41 and 162')], osm=True),
 F('province of Belgium', ['Q83116'], ('Provincial council', 'provincieraad / conseil provincial'),
   law=[cp('Belgium_2025', 'Belgium', 'arts. 41 and 162')]),
]
C['DNK'] = [
 L('municipality of Denmark', ['Q2177636'], ('Municipal council', 'kommunalbestyrelse'), ('Mayor', 'borgmester'),
   'elected by the council from among its members; chairs the council',
   [law('Local Government Act (kommunestyrelsesloven), ss. 2, 3 and 6, ministry translation', 'https://admin.elections.im.dk/local-elections/act-on-local-government-web-accessible')], osm=True),
 F('region of Denmark', ['Q62326'], ('Regional council', 'regionsråd'), ('Chair of the regional council', 'regionsrådsformand'), '',
   [law('Act on Regions (regionsloven), s. 3, ministry translation', 'https://www.elections.im.dk/Media/638061785153051178/Act%20on%20Regions.pdf')]),
]
C['EST'] = [
 L('municipality of Estonia', ['Q28122896', 'Q21583365'], ('Municipal council', 'volikogu'),
   law=[cp('Estonia_2015', 'Estonia', 'arts. 155 and 156')], osm=True),
]
C['FIN'] = [
 L('municipality of Finland', ['Q856076'], ('Municipal council', 'valtuusto'),
   law=[law('Municipalities Act (410/2015), s. 14, ministry translation', 'https://www.finlex.fi/en/legislation/translations/2015/eng/410')], osm=True, notin=['Q5689']),
]
C['GEO'] = [
 L('municipality of Georgia', ['Q2655841', 'Q141223668'], ('Municipal assembly', 'საკრებულო (sakrebulo)'), ('Mayor', 'მერი (meri)'),
   'the municipality\u2019s highest official and its executive body',
   [law('Organic Law of Georgia, Local Self-Government Code, arts. 23 and 48', 'https://matsne.gov.ge/en/document/view/2244429')], osm=True),
]
C['GRC'] = [
 L('municipality of Greece', ['Q1349648'], ('Municipal council', 'δημοτικό συμβούλιο'), ('Mayor', 'δήμαρχος'), '',
   [law('Law 5056/2023, art. 3 (a municipality\u2019s organs: the council, the municipal committee and the mayor), Interior Ministry circular 1275 of 2023', 'https://www.ypes.gr/wp-content/uploads/2023/12/eggr103635-egk1275-20231201.pdf'),
    cp('Greece_2019', 'Greece', 'art. 102')], osm=True),
]
C['ISL'] = [
 L('municipality of Iceland', ['Q955655'], ('Municipal council', 'sveitarstjórn'), ('Municipal administrator (mayor)', 'sveitarstjóri, bæjarstjóri or borgarstjóri'),
   'employed by the council to carry out its decisions',
   [law('Local Authorities Act No. 138/2011, arts. 1, 8, 10 and 54, ministry translation', 'https://stjornarradid.is/library/02-Rit--skyrslur-og-skrar/Ensk%20%C3%BE%C3%BD%C3%B0ing%20sveitarstj%C3%B3rnarlaga.pdf')], osm=True),
]
IE = [law('Local Government Act 2001, s. 11 (county and city councils)', 'https://www.irishstatutebook.ie/eli/2001/act/37/section/11/enacted/en/html'),
      law('s. 31 (the Cathaoirleach)', 'https://www.irishstatutebook.ie/eli/2001/act/37/section/31/enacted/en/html')]
IEH = 'chairs the council and is elected under the act; a mayor in some places'
C['IRL'] = [
 L('county of Ireland', ['Q179872', 'Q85637361'], ('County council', 'county council'), ('Chair (Cathaoirleach)', 'Cathaoirleach'), IEH, IE,
   osm=True, notin=['Q173500']),
 L('city of Ireland', ['Q13455645'], ('City council', 'city council'), ('Chair (Cathaoirleach or Lord Mayor)', 'Cathaoirleach'), IEH, IE, notin=['Q133315']),
]
C['XKX'] = [
 L('municipality of Kosovo', ['Q2989682'], ('Municipal assembly', 'kuvendi komunal / skupština opštine'),
   law=[cp('Kosovo_2020', 'Kosovo', 'arts. 62 and 123')], osm=True),
]
C['LUX'] = [
 L('commune of Luxembourg', ['Q2919801'], ('Communal council', 'conseil communal'), ('Mayor', 'bourgmestre'),
   'governs with the aldermen as the college of mayor and aldermen',
   [law('Constitution of Luxembourg as in force since 1 July 2023, art. 122', 'https://www.te.gob.mx/vota_elections/page/download/16693')], osm=True),
]
C['LVA'] = [
 L('municipality of Latvia', ['Q3345345', 'Q109329953'], ('Municipal council', 'dome'), ('Chair of the council', 'domes priekšsēdētājs'),
   'elected by the council from among its members',
   [law('Local Government Law (Pašvaldību likums), ss. 2, 9 and 12', 'https://likumi.lv/ta/en/en/id/336956')], osm=True),
]
C['MLT'] = [
 L('locality of Malta', ['Q719592'], ('Local council', 'kunsill lokali'), law=[cp('Malta_2016', 'Malta', 'art. 115A')], osm=True),
]
C['MDA'] = [
 L('village, commune or town of Moldova', ['Q4229812', 'Q1963041'], ('Local council', 'consiliu local'), ('Mayor', 'primar'), 'elected, as the law provides',
   [cp('Moldova_2024', 'Moldova', 'art. 112')], osm=True),
 L('district of Moldova', ['Q15068450'], ('District council', 'consiliu raional'), law=[cp('Moldova_2024', 'Moldova', 'art. 113')]),
]
C['MNE'] = [
 L('municipality of Montenegro', ['Q838549'], ('Municipal assembly', 'skupština opštine'), ('President of the municipality', 'predsjednik opštine'), '',
   [cp('Montenegro_2013', 'Montenegro', 'art. 115')], osm=True),
]
C['SVN'] = [
 L('municipality of Slovenia', ['Q328584', 'Q6960199'], ('Municipal council', 'občinski svet'), ('Mayor', 'župan'), 'elected by the residents every four years',
   [law('Zakon o lokalni samoupravi, art. 28 (a municipality\u2019s organs), as set out by the Government of Slovenia', 'https://www.gov.si/teme/obcinski-organi/')], osm=True),
]
C['BLR'] = [
 L('district of Belarus', ['Q2043199'], ('District council of deputies', 'раённы Савет дэпутатаў / районный Совет депутатов'), law=[cp('Belarus_2004', 'Belarus', 'arts. 117 and 118')]),
 L('rural council area of Belarus', ['Q15071808'], ('Local council of deputies', 'сельскі Савет дэпутатаў / сельский Совет депутатов'), law=[cp('Belarus_2004', 'Belarus', 'arts. 117 and 118')], osm=True),
]
LGA72 = 'https://www.legislation.gov.uk/ukpga/1972/70/'
E2 = [law('Local Government Act 1972, s. 2 (councils for counties and districts)', LGA72 + 'section/2')]
C['GBR'] = [
 L('district or unitary area of England', ['Q1187580', 'Q1002812', 'Q1136601'], ('Council', 'district, borough or city council'), law=E2, osm=True, notcls=['Q15979307', 'Q15060255']),
 # Berkshire kept its county and lost its council in 1998
 L('county of England with a county council', ['Q769603'], ('County council', 'county council'), law=E2, notin=['Q23220']),
 L('London borough', ['Q211690'], ('Borough council', 'borough council'), ('Mayor', 'mayor'), 'elected each year by the council from among its members, unless the borough elects its mayor directly',
   [law('Local Government Act 1972, sch. 2, paras. 1 and 2', LGA72 + 'schedule/2')]),
 L('principal area of Wales', ['Q15979307'], ('Council', 'cyngor / county or county borough council'), law=[law('Local Government Act 1972, s. 21', LGA72 + 'section/21')], osm=True),
 L('council area of Scotland', ['Q15060255'], ('Council', 'council'), law=[law('Local Government etc. (Scotland) Act 1994, s. 2', 'https://www.legislation.gov.uk/ukpga/1994/39/section/2')], osm=True),
 L('district of Northern Ireland', ['Q1049540'], ('District council', 'district council'), law=[law('Local Government Act (Northern Ireland) 1972, s. 1', 'https://www.legislation.gov.uk/apni/1972/9/section/1')],
   osm=True, inn=['Q26'], notcls=['Q1317848', 'Q21497886']),
]
TR = 'https://www.mevzuat.gov.tr/mevzuatmetin/1.5.5393.pdf'
TRL = lambda s: [law('Belediye Kanunu (Law No. 5393), ' + s, TR)]
TRH = 'elected; heads the municipal administration'
TR30 = ['Q40249', 'Q43690', 'Q40549', 'Q47117', 'Q79846', 'Q80550', 'Q81551', 'Q82096', 'Q83069', 'Q83081', 'Q83965', 'Q123934', 'Q129387', 'Q130553', 'Q131293',
        'Q83274', 'Q132637', 'Q131384', 'Q344490', 'Q376797', 'Q388469', 'Q483040', 'Q388995', 'Q482834', 'Q483053', 'Q483472', 'Q483154', 'Q534799', 'Q483180', 'Q2297724']
C['TUR'] = [
 L('municipality of Turkey', ['Q815324', 'Q2460358', 'Q2716259', 'Q123165444'], ('Municipal council', 'belediye meclisi'), ('Mayor', 'belediye başkanı'), TRH, TRL('arts. 17 and 37'), osm=True),
 # Art. 4: a municipality must be set up in every province and district centre
 L('district centre of Turkey', ['Q1147395'], ('Municipal council', 'belediye meclisi'), ('Mayor', 'belediye başkanı'), TRH, TRL('arts. 4, 17 and 37')),
 # The 30 metropolitan provinces have no provincial assembly since 2014
 F('province of Turkey without a metropolitan municipality', ['Q48336'], ('Provincial assembly', 'il genel meclisi'), ('Governor', 'vali'), 'heads the provincial administration',
   [law('İl Özel İdaresi Kanunu (Law No. 5302), arts. 9 and 29', 'https://www.mevzuat.gov.tr/mevzuatmetin/1.5.5302.pdf')], notin=TR30),
]

# -------------------------------------------------------------- Americas
C['ARG'] = [F('province of Argentina', ['Q44753'], ('Provincial legislature', 'legislatura provincial'), ('Governor', 'gobernador'), 'elected by the province',
   [cp('Argentina_1994', 'Argentina', 'art. 122')])]
C['GTM'] = [L('municipality of Guatemala', ['Q1872284'], ('Municipal council', 'concejo municipal'), ('Mayor', 'alcalde'), 'elected directly for four years; sits on the council',
   [cp('Guatemala_1993', 'Guatemala', 'art. 254')], osm=True)]
C['HND'] = [L('municipality of Honduras', ['Q2602693'], ('Municipal corporation', 'corporación municipal'), law=[cp('Honduras_2013', 'Honduras', 'art. 294')], osm=True)]
C['NIC'] = [L('municipality of Nicaragua', ['Q318727'], ('Municipal council', 'concejo municipal'), ('Mayor', 'alcalde'), 'elected by the people with the vice mayor and the councillors',
   [cp('Nicaragua_2014', 'Nicaragua', 'art. 178')], osm=True)]
C['PAN'] = [L('district of Panama', ['Q3710488'], ('Municipal council', 'concejo municipal'), ('Mayor', 'alcalde'), 'elected by direct popular vote for five years',
   [cp('Panama_2004', 'Panama', 'arts. 237 and 241')], osm=True)]
C['PRY'] = [
 L('municipality of Paraguay', ['Q917092'], ('Municipal board', 'junta municipal'), ('Mayor', 'intendente'), 'elected by direct suffrage', [cp('Paraguay_2011', 'Paraguay', 'art. 167')], osm=True),
 F('department of Paraguay', ['Q815068'], ('Departmental board', 'junta departamental'), ('Governor', 'gobernador'), 'elected by direct vote for five years', [cp('Paraguay_2011', 'Paraguay', 'art. 161')]),
]
C['PER'] += [F('region of Peru', ['Q861184'], ('Regional council', 'consejo regional'), ('Regional governor', 'gobernador regional'), 'the region\u2019s executive', [cp('Peru_2023', 'Peru', 'art. 191')])]
C['VEN'] = [
 L('municipality of Venezuela', ['Q3327920'], ('Municipal council', 'concejo municipal'), ('Mayor', 'alcalde'), 'elected for four years', [cp('Venezuela_2009', 'Venezuela', 'arts. 174 and 175')], osm=True),
 F('state of Venezuela', ['Q501094'], ('Legislative council', 'consejo legislativo'), ('Governor', 'gobernador'), 'elected for four years', [cp('Venezuela_2009', 'Venezuela', 'arts. 160 and 162')]),
]
C['GUY'] = [F('region of Guyana', ['Q2087773'], ('Regional democratic council', 'regional democratic council'), law=[cp('Guyana_2016', 'Guyana', 'art. 73')])]

# ---------------------------------------------------------------- Africa
C['BDI'] = [L('commune of Burundi', ['Q1577513'], ('Communal council', 'conseil communal'), ('Communal administrator', 'administrateur communal'), 'manages the commune under the communal council\u2019s supervision',
   [cp('Burundi_2018', 'Burundi', 'art. 271')], osm=True)]
C['DZA'] = [L('commune of Algeria', ['Q2989398'], ('Communal people\u2019s assembly', 'assemblée populaire communale / المجلس الشعبي البلدي'), ('President of the communal people\u2019s assembly', 'président de l\u2019assemblée populaire communale'),
   'elected for the assembly\u2019s term; heads the commune\u2019s executive', [law('Loi n° 11-10 du 22 juin 2011 relative à la commune, arts. 15 and 62, Journal officiel No. 37 of 2011', 'https://www.joradp.dz/FTP/JO-FRANCAIS/2011/F2011037.pdf')], osm=True)]
C['CMR'] = [F('region of Cameroon', ['Q869042'], ('Regional council', 'conseil régional'), ('President of the regional council', 'président du conseil régional'), '', [cp('Cameroon_2008', 'Cameroon', 'art. 57')])]
C['COD'] = [F('province of the Democratic Republic of the Congo', ['Q654140'], ('Provincial assembly', 'assemblée provinciale'), ('Governor', 'gouverneur'), 'elected by the provincial deputies for five years',
   [cp('Democratic_Republic_of_the_Congo_2011', 'the Democratic Republic of the Congo', 'arts. 197 and 198')])]
C['ETH'] = [F('regional state of Ethiopia', ['Q1057504'], ('State council', 'state council'), law=[cp('Ethiopia_1994', 'Ethiopia', 'art. 50')], notin=['Q3624', 'Q193486'])]
C['GHA'] = [L('district of Ghana', ['Q545769'], ('District assembly', 'district, municipal or metropolitan assembly'), ('District chief executive', 'district chief executive'),
   'appointed by the President with the approval of two thirds of the assembly members present', [cp('Ghana_1996', 'Ghana', 'arts. 241, 242 and 243')], osm=True)]
C['GMB'] = [L('local government area of the Gambia', ['Q2054441'], ('Area or city council', 'area, municipal or city council'), ('Mayor or chairperson', 'mayor or chairperson'), 'elected directly',
   [cp('Gambia_2018', 'the Gambia', 'secs. 193 and 194')], osm=True)]
C['MWI'] = [L('district of Malawi', ['Q1058387'], ('District council', 'district council'), law=[cp('Malawi_2017', 'Malawi', 'secs. 146 and 147')], osm=True)]
C['MAR'] = [
 L('commune of Morocco', ['Q2989400', 'Q17318027', 'Q3327862'], ('Communal council', 'conseil communal'), ('President of the council', 'président du conseil communal'), 'carries out the council\u2019s decisions',
   [cp('Morocco_2011', 'Morocco', 'arts. 135 and 138')], osm=True),
 F('region of Morocco', ['Q845643'], ('Regional council', 'conseil régional'), ('President of the council', 'président du conseil régional'), 'carries out the council\u2019s decisions', [cp('Morocco_2011', 'Morocco', 'arts. 135 and 138')]),
]
C['MOZ'] = [
 L('municipality of Mozambique', ['Q56036687'], ('Municipal assembly', 'assembleia municipal'), ('President of the municipal council', 'presidente do conselho municipal'), 'elected; heads the municipal executive',
   [cp('Mozambique_2007', 'Mozambique', 'arts. 273 and 275')], osm=True),
 F('province of Mozambique', ['Q695469'], ('Provincial assembly', 'assembleia provincial'), law=[cp('Mozambique_2007', 'Mozambique', 'art. 142')]),
]
C['NAM'] = [F('region of Namibia', ['Q608843'], ('Regional council', 'regional council'), ('Chairperson of the management committee', 'chairperson'), 'elected by the regional council\u2019s members',
   [cp('Namibia_2014', 'Namibia', 'arts. 102, 103 and 109')])]
C['STP'] = [L('district of São Tomé and Príncipe', ['Q911736'], ('District assembly', 'assembleia distrital'), ('Chair of the district council', 'presidente da câmara distrital'),
   'elected from among the members of the district assembly', [cp('Sao_Tome_and_Principe_2003', 'São Tomé and Príncipe', 'arts. 139 and 142')], osm=True)]
C['SEN'] = [L('commune of Senegal', ['Q2989649'], ('Municipal council', 'conseil municipal'), law=[cp('Senegal_2016', 'Senegal', 'art. 102 (assemblies elected by universal direct suffrage)')], osm=True)]
C['UGA'] = [L('district of Uganda', ['Q3539870'], ('District council', 'district council'), ('District chairperson', 'district chairperson'), 'elected by universal adult suffrage; the district\u2019s political head',
   [cp('Uganda_2017', 'Uganda', 'arts. 180, 181 and 183')], osm=True, notin=['Q3894'])]
C['ZMB'] = [L('district of Zambia', ['Q2744064'], ('City, municipal or town council', 'council'), ('Mayor or council chairperson', 'mayor or council chairperson'), 'sits on the council with the elected councillors',
   [cp('Zambia_2016', 'Zambia', 'arts. 152, 153 and 154')], osm=True)]
C['ZAF'] += [L('metropolitan or district municipality of South Africa', ['Q1530824', 'Q1589568'], ('Municipal council', 'municipal council'), law=[cp('South_Africa_2012', 'South Africa', 'secs. 155 and 157')])]

# ------------------------------------------------------------------ Asia
C['ARM'] = [L('municipality of Armenia', ['Q3685430'], ('Community council', 'համայնքի ավագանի'), ('Community mayor', 'համայնքի ղեկավար'), 'elected for five years',
   [cp('Armenia_2020', 'Armenia', 'art. 181')], osm=True)]
C['BTN'] = [
 L('gewog of Bhutan', ['Q1352019'], ('Gewog council', 'gewog tshogde'), ('Gup', 'gup'), 'elected by the people of the gewog; chairs the gewog tshogde', [cp('Bhutan_2008', 'Bhutan', 'art. 22')], osm=True),
 F('dzongkhag (district) of Bhutan', ['Q831889'], ('District council', 'dzongkhag tshogdu'), law=[cp('Bhutan_2008', 'Bhutan', 'art. 22')]),
]
IR = [cp('Iran_1989', 'Iran', 'arts. 7 and 100')]
C['IRN'] = [
 L('city of Iran', ['Q56557504'], ('City council', 'شورای اسلامی شهر'), law=IR, osm=True),
 L('district (bakhsh) of Iran', ['Q11353'], ('District council', 'شورای اسلامی بخش'), law=IR),
 L('county (shahrestan) of Iran', ['Q137535'], ('County council', 'شورای اسلامی شهرستان'), law=IR),
 F('province of Iran', ['Q1344695'], ('Provincial council', 'شورای اسلامی استان'), law=IR),
]
KZ = [cp('Kazakhstan_2026', 'Kazakhstan', 'arts. 88 and 89')]
C['KAZ'] = [
 L('district or city of Kazakhstan', ['Q2643128', 'Q129725870'], ('Local representative body', 'мәслихат / маслихат'), ('Akim', 'әкім / аким'), 'heads the local executive and represents the President and the Government', KZ, osm=True),
 F('region or city of republican significance of Kazakhstan', ['Q836672', 'Q12266391'], ('Local representative body', 'мәслихат / маслихат'), ('Akim', 'әкім / аким'),
   'appointed by the President with the consent of the maslikhat\u2019s deputies', KZ),
]
C['MNG'] = [
 L('soum of Mongolia', ['Q1518096'], ('Assembly of citizens\u2019 representatives', 'Иргэдийн Төлөөлөгчдийн Хурал'), ('Governor', 'Засаг дарга'), 'nominated by the local assembly and appointed by the governor of the province',
   [cp('Mongolia_2001', 'Mongolia', 'arts. 59 and 60')], osm=True),
 F('province (aimag) of Mongolia', ['Q50399'], ('Assembly of citizens\u2019 representatives', 'Иргэдийн Төлөөлөгчдийн Хурал'), ('Governor', 'Засаг дарга'), 'nominated by the province\u2019s assembly and appointed by the Prime Minister',
   [cp('Mongolia_2001', 'Mongolia', 'arts. 59 and 60')]),
]
C['NPL'] = [
 L('rural municipality of Nepal', ['Q29467088'], ('Village assembly', 'गाउँ सभा'), ('Head of the village executive', 'गाउँपालिका अध्यक्ष'), 'elected by the voters of the area', [cp('Nepal_2016', 'Nepal', 'arts. 215, 221 and 222')], osm=True),
 L('municipality of Nepal', ['Q3492039', 'Q28544871'], ('Municipal assembly', 'नगर सभा'), ('Mayor', 'नगर प्रमुख'), 'elected by the voters of the municipality', [cp('Nepal_2016', 'Nepal', 'arts. 216, 221 and 223')]),
 L('district of Nepal', ['Q2537537'], ('District assembly', 'जिल्ला सभा'), law=[cp('Nepal_2016', 'Nepal', 'art. 220')]),
 F('province of Nepal', ['Q22049119'], ('Provincial assembly', 'प्रदेश सभा'), ('Chief minister', 'मुख्यमन्त्री'), 'appointed from the party with a majority in the provincial assembly', [cp('Nepal_2016', 'Nepal', 'arts. 168 and 175')]),
]
TWN = 'https://law.moj.gov.tw/ENG/LawClass/LawAll.aspx?pcode=A0040003'
TWL = lambda s: [law('Local Government Act (地方制度法), ' + s, TWN)]
TWH = 'elected by the residents for four years'
C['TWN'] = [
 L('township or county-administered city of Taiwan', ['Q2367508', 'Q12039044', 'Q17194218', 'Q713146'], ('Township or city council', '鄉鎮市民代表會'), ('Mayor', '鄉鎮市長'), TWH, TWL('arts. 5, 33 and 57'), osm=True),
 F('county or provincial city of Taiwan', ['Q706447', 'Q83020'], ('County or city council', '縣市議會'), ('Magistrate or mayor', '縣市長'), TWH, TWL('arts. 5, 33 and 56')),
 F('special municipality of Taiwan', ['Q2225003'], ('City council', '市議會'), ('Mayor', '市長'), TWH, TWL('arts. 5, 33 and 55')),
]
TJ = [cp('Tajikistan_2016', 'Tajikistan', 'arts. 77 and 78')]
C['TJK'] = [L('district of Tajikistan', ['Q4389115'], ('Assembly of people\u2019s deputies', 'Маҷлиси вакилони халқ'), ('Chairman', 'раис'), 'appointed by the President with the assembly\u2019s approval', TJ, osm=True)]
C['THA'] = [L('local administrative organisation of Thailand', ['Q15140073', 'Q15141625', 'Q13025342', 'Q15141632'], ('Local assembly', 'สภาท้องถิ่น'), ('Local administrator (mayor or chief executive)', 'ผู้บริหารท้องถิ่น'),
   'elected, or installed with the local assembly\u2019s approval', [cp('Thailand_2017', 'Thailand', 'sec. 252')], osm=True)]
TK = [cp('Turkmenistan_2016', 'Turkmenistan', 'arts. 109, 111 and 112')]
C['TKM'] = [
 L('district or city of Turkmenistan', ['Q5283544', 'Q828658'], ('People\u2019s council', 'halk maslahaty'), ('Governor (hyakim)', 'häkim'), 'appointed and dismissed by the President', TK, osm=True),
 F('province of Turkmenistan', ['Q12014176'], ('People\u2019s council', 'halk maslahaty'), ('Governor (hyakim)', 'häkim'), 'appointed and dismissed by the President', TK),
]
UZ = [cp('Uzbekistan_2023', 'Uzbekistan', 'arts. 120 and 121')]
C['UZB'] = [
 L('district of Uzbekistan', ['Q2631599'], ('Council of people\u2019s deputies', 'xalq deputatlari Kengashi'), ('Governor (khokim)', 'hokim'), 'heads the executive; may not chair the council', UZ, osm=True),
 F('region of Uzbekistan', ['Q842420'], ('Council of people\u2019s deputies', 'xalq deputatlari Kengashi'), ('Governor (khokim)', 'hokim'), 'heads the executive; may not chair the council', UZ),
]
KR = [cp('Republic_of_Korea_1987', 'the Republic of Korea', 'art. 118')]
C['KOR'] += [
 # Jeju's two cities are administrative cities without a council of their own
 L('city, county or autonomous district of South Korea', ['Q29045252', 'Q17143371', 'Q15901936', 'Q15634846', 'Q18545121', 'Q18545295'], ('Local council', '의회'), law=KR, osm=True,
   notin=['Q42142', 'Q42103', 'Q27289020']),
]

# --------------------------------------------------------------- Oceania
NZL = 'https://www.cms.int/cami/sites/default/files/document/cms_nlp_nzl_government_act_2002.pdf'
C['NZL'] = [
 L('territorial authority of New Zealand', ['Q941036', 'Q2881272'], ('City or district council', 'council'), ('Mayor', 'mayor'), 'elected; leads the council\u2019s members',
   [law('Local Government Act 2002, s. 41(2) and s. 41A (reprint of January 2020)', NZL)], osm=True),
 F('region of New Zealand', ['Q216712'], ('Regional council', 'regional council'), ('Chairperson', 'chairperson'), 'elected by the council\u2019s members',
   [law('Local Government Act 2002, s. 41(1) (reprint of January 2020)', NZL)], notin=['Q726917']),
]

# ----------------------------------------- More levels of round-40 countries
C['ALB'] += [F('county of Albania', ['Q104251'], ('County council', 'këshilli i qarkut'), law=[cp('Albania_2016', 'Albania', 'art. 110')])]
C['UKR'] += [L('raion of Ukraine', ['Q1267632'], ('Raion council', 'районна рада'), law=[cp('Ukraine_2019', 'Ukraine', 'art. 141')])]
