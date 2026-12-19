# Round forty-one: federal countries, where the council and the head are set
# state by state, and the four that round forty could not read. Run as part
# of build_local_bodies.py (it is exec'd there, so L, cp and C are in scope).
# Each rule cites the text it was read from; a field is left out where that
# text does not state it.

# ---------------------------------------------------------------- Germany
# Basic Law art. 28(1): in every county (Kreis) and municipality (Gemeinde)
# the people must have a representative body chosen in general, direct,
# free, equal and secret elections. What the body and the head are called is
# each Land's own municipal code, cited Land by Land below.
GG = {'l': 'Grundgesetz (Basic Law), art. 28(1)', 'u': 'https://www.gesetze-im-internet.de/gg/art_28.html'}
DE_GEM = ['Q262166']          # municipality in Germany (subclasses: towns, independent cities)
DE_KRS = ['Q106658']          # district of Germany (Landkreis, Kreis)
BW, BY, BE, BB, HB, HH, HE, MV, NI, NW, RP, SL, SN, ST, SH, TH = (
    'Q985', 'Q980', 'Q64', 'Q1208', 'Q1209', 'Q1055', 'Q1199', 'Q1196', 'Q1197', 'Q1198',
    'Q1200', 'Q1201', 'Q1202', 'Q1206', 'Q1194', 'Q1205')
def DEG(land, nm, c, h, law, hs=''):
    return L('municipality of ' + nm, DE_GEM, c, h, hs, [law, GG], osm=True, inn=[land])
def DEK(land, nm, c, h, law, hs=''):
    return L('district of ' + nm, DE_KRS, c, h, hs, [law, GG], inn=[land])
C['DEU'] = [
 DEG(BW, 'Baden-Württemberg', ('Municipal council', 'Gemeinderat'), ('Mayor', 'Bürgermeister'),
     {'l': 'Gemeindeordnung für Baden-Württemberg, § 23 (the organs: Gemeinderat and Bürgermeister)', 'u': 'https://www.anwalt24.de/gesetze/gemo'}),
 DEG(BY, 'Bavaria', ('Municipal council', 'Gemeinderat'), ('First mayor', 'erste Bürgermeisterin oder erster Bürgermeister'),
     {'l': 'Gemeindeordnung für den Freistaat Bayern, Art. 29 (Hauptorgane)', 'u': 'https://www.gesetze-bayern.de/Content/Document/BayGO-29'}),
 DEG(BB, 'Brandenburg', ('Municipal council', 'Gemeindevertretung (in towns, Stadtverordnetenversammlung)'), ('Mayor', 'Bürgermeister'),
     {'l': 'Brandenburgische Kommunalverfassung, § 27 (Gemeindevertretung) and §§ 51 and 53 (Bürgermeister); Brandenburgisches Kommunalwahlgesetz § 3', 'u': 'https://bravors.brandenburg.de/gesetze/bbgkverf'}),
 DEG(HE, 'Hesse', ('Municipal council', 'Gemeindevertretung'), ('Mayor', 'Bürgermeister'),
     {'l': 'Hessische Gemeindeordnung, § 9 (Organe: Gemeindevertretung and Gemeindevorstand, which the Bürgermeister chairs)', 'u': 'https://www.haufe.de/id/norm/gemeindeordnung-hessen-9-organe-HI1323835_p9.html'}),
 DEG(MV, 'Mecklenburg-Vorpommern', ('Municipal council', 'Gemeindevertretung'), ('Mayor', 'Bürgermeister'),
     {'l': 'Kommunalverfassung Mecklenburg-Vorpommern, §§ 21–22 (Organe; Gemeindevertretung) and § 37 (Bürgermeister)', 'u': 'https://www.regierung-mv.de/serviceassistent/download?id=1674185'}),
 DEG(NI, 'Lower Saxony', ('Municipal council', 'Rat'), ('Mayor', 'Bürgermeister (in large and independent towns, Oberbürgermeister)'),
     {'l': 'Niedersächsisches Kommunalverfassungsgesetz, § 7 (Organe der Kommunen)', 'u': 'https://www.mi.niedersachsen.de/download/112321'}),
 DEG(NW, 'North Rhine-Westphalia', ('Municipal council', 'Rat'), ('Mayor', 'Bürgermeister'),
     {'l': 'Gemeindeordnung NRW, § 40(2) (the citizens are represented by the Rat and the Bürgermeister, who chairs the Rat)', 'u': 'https://recht.nrw.de/system/files/BH/6784-768.htm'},
     'elected directly by the citizens'),
 DEG(RP, 'Rhineland-Palatinate', ('Municipal council', 'Gemeinderat'), ('Mayor', 'Bürgermeister'),
     {'l': 'Gemeindeordnung Rheinland-Pfalz, § 28(1) (Organe der Gemeinde)', 'u': 'https://www.anwalt24.de/browse/document/05a3e86a-e2dd-3c21-9388-ae3ec9c38476'}),
 DEG(SL, 'Saarland', ('Municipal council', 'Gemeinderat (in towns, Stadtrat)'), ('Mayor', 'Bürgermeisterin oder Bürgermeister'),
     {'l': 'Kommunalselbstverwaltungsgesetz (KSVG), § 29 (Organe)', 'u': 'https://sadaba.de/GSLT_KSVG_029_031.html'}),
 DEG(SN, 'Saxony', ('Municipal council', 'Gemeinderat'), ('Mayor', 'Bürgermeister'),
     {'l': 'Sächsische Gemeindeordnung, § 1(4) (Organe der Gemeinde)', 'u': 'https://www.revosax.sachsen.de/vorschrift/2754-Saechsiche-Gemeindeordnung'}),
 DEG(ST, 'Saxony-Anhalt', ('Municipal council', 'Gemeinderat'), ('Mayor', 'Bürgermeister'),
     {'l': 'Kommunalverfassungsgesetz Sachsen-Anhalt, § 7 (Organe), § 45 (the Gemeinderat) and § 96 (Bürgermeister)', 'u': 'https://www.anwalt24.de/gesetze/kvg_lsa'}),
 DEG(SH, 'Schleswig-Holstein', ('Municipal council', 'Gemeindevertretung'), ('Mayor', 'Bürgermeisterin oder Bürgermeister'),
     {'l': 'Gemeindeordnung für Schleswig-Holstein, § 7 (Organe der Gemeinde); in the 27 smallest municipalities a Gemeindeversammlung of all citizens takes the council\u2019s place', 'u': 'https://lexaris.de/library/tableofcontents/1280464'}),
 DEG(TH, 'Thuringia', ('Municipal council', 'Gemeinderat'), ('Mayor', 'Bürgermeister'),
     {'l': 'Thüringer Kommunalordnung, § 23 (Gemeinderat) and § 28 (Bürgermeister)', 'u': 'https://www.anwalt24.de/gesetze/thuerko'}),
 DEK(BW, 'Baden-Württemberg', ('District council', 'Kreistag'), ('District administrator', 'Landrat'),
     {'l': 'Landkreisordnung für Baden-Württemberg, § 19 (Kreistag) and § 37 (Landrat)', 'u': 'https://www.anwalt24.de/gesetze/lkro-1'}),
 DEK(BY, 'Bavaria', ('District council', 'Kreistag'), ('District administrator', 'Landrätin oder Landrat'),
     {'l': 'Landkreisordnung für den Freistaat Bayern, Art. 22 (Hauptorgane) and Art. 12 (the citizens elect the Kreistag and the Landrat)', 'u': 'https://www.gesetze-bayern.de/Content/Document/BayLKrO-22'},
     'elected by the district\u2019s citizens'),
 DEK(BB, 'Brandenburg', ('District council', 'Kreistag'), ('District administrator', 'Landrat'),
     {'l': 'Brandenburgische Kommunalverfassung, §§ 126–127 (election of the Landrat by the citizens or by the Kreistag)', 'u': 'https://bravors.brandenburg.de/gesetze/bbgkverf'}),
 DEK(HE, 'Hesse', ('District council', 'Kreistag'), None,
     {'l': 'Hessische Landkreisordnung, §§ 21–35 (Kreistag) and §§ 36–50 (Kreisausschuss)', 'u': 'https://www.lehmanns.ch/media/96976897'}),
 DEK(MV, 'Mecklenburg-Vorpommern', ('District council', 'Kreistag'), None,
     {'l': 'Kommunalverfassung Mecklenburg-Vorpommern, §§ 103–104 (Organe; Kreistag)', 'u': 'https://www.regierung-mv.de/serviceassistent/download?id=1674185'}),
 DEK(NI, 'Lower Saxony', ('District council', 'Kreistag'), ('District administrator', 'Landrätin oder Landrat'),
     {'l': 'Niedersächsisches Kommunalverfassungsgesetz, § 7(2) no. 4', 'u': 'https://www.mi.niedersachsen.de/download/112321'}),
 DEK(NW, 'North Rhine-Westphalia', ('District council', 'Kreistag'), ('District administrator', 'Landrat'),
     {'l': 'Kreisordnung NRW, §§ 25–41 (Kreistag) and §§ 42–49 (Landrat)', 'u': 'https://recht.nrw.de/system/files/BH/4063-26427.htm'}),
 DEK(SN, 'Saxony', ('District council', 'Kreistag'), ('District administrator', 'Landrat'),
     {'l': 'Sächsische Landkreisordnung, § 1(3) (Organe des Landkreises)', 'u': 'https://www.revosax.sachsen.de/vorschrift/3264.10'}),
 DEK(SH, 'Schleswig-Holstein', ('District council', 'Kreistag'), ('District administrator', 'Landrätin oder Landrat'),
     {'l': 'Kreisordnung für Schleswig-Holstein (Kreistag; Landrat, elected by the Kreistag)', 'u': 'https://www.schleswig-holstein.de/DE/landesregierung/themen/demokratie-gesellschaft/wahlen/Wahlen-in-SH/Kommunalwahl/documents/direktwahl_rechtsgrundlagen'},
     'elected by the Kreistag'),
 DEK(TH, 'Thuringia', ('District council', 'Kreistag'), ('District administrator', 'Landrat'),
     {'l': 'Thüringer Kommunalordnung, § 102 (Kreistag) and § 106 (Landrat)', 'u': 'https://www.anwalt24.de/gesetze/thuerko'}),
 # Rhineland-Palatinate, Saarland and Saxony-Anhalt: the district code was
 # not read this round, so only the Basic Law's own requirement is stated.
 L('district of Germany', DE_KRS, ('District council', ''), law=[GG], inn=[RP, SL, ST]),
]

# ---------------------------------------------------------- United States
# County governing bodies, state by state, as the U.S. Census Bureau's
# Individual State Descriptions: 2022 Census of Governments summarises each
# state's law. Connecticut and Rhode Island have no county government;
# Vermont's counties have no governing board (two assistant judges); in
# Massachusetts only four of the five surviving county governments have a
# board of commissioners. Consolidated city-counties (Q3301053) and the
# boroughs of New York City are left out: their council is the city's.
ISD = 'https://www.census.gov/content/dam/Census/library/publications/2024/econ/2022ISD.pdf'
US_CTY = ['Q47168']                      # county of the United States
US_NOT = ['Q3301053', 'Q408804']         # consolidated city-county; borough of New York City
def USC(st, nm, council, head=None, hs='', cls=None, unit=None, inn=None):
    law = [{'l': 'U.S. Census Bureau, Individual State Descriptions: 2022 Census of Governments, ' + nm + ' (county governments), summarising the state\u2019s law', 'u': ISD}]
    return L(unit or ('county of ' + nm), cls or US_CTY, (council, council.lower()), (head, head.lower()) if head else None, hs, law,
             inn=inn or [st], notcls=US_NOT)
C['USA'] = [
 USC('Q173', 'Alabama', 'County commission'),
 USC('Q797', 'Alaska', 'Borough assembly', cls=['Q13410522'], unit='organized borough of Alaska'),
 USC('Q816', 'Arizona', 'Board of supervisors'),
 USC('Q1612', 'Arkansas', 'Quorum court', 'County judge', 'chairs the quorum court and administers most county affairs'),
 USC('Q99', 'California', 'Board of supervisors'),
 USC('Q1261', 'Colorado', 'Board of county commissioners'),
 USC('Q1393', 'Delaware', 'County council (in Kent County, the levy court)'),
 USC('Q812', 'Florida', 'Board of county commissioners'),
 USC('Q1428', 'Georgia', 'Board of county commissioners (in some counties, a sole commissioner)'),
 USC('Q782', 'Hawaii', 'County council'),
 USC('Q1221', 'Idaho', 'Board of county commissioners'),
 USC('Q1204', 'Illinois', 'County board'),
 USC('Q1415', 'Indiana', 'County council (with a board of commissioners as the executive)'),
 USC('Q1546', 'Iowa', 'County board of supervisors'),
 USC('Q1558', 'Kansas', 'Board of county commissioners'),
 USC('Q1603', 'Kentucky', 'Fiscal court', 'County judge/executive', 'elected; a member and the presiding officer of the fiscal court'),
 USC('Q1588', 'Louisiana', 'Police jury (in home-rule parishes, the parish council)', cls=['Q13410524'], unit='parish of Louisiana'),
 USC('Q724', 'Maine', 'Board of county commissioners'),
 USC('Q1391', 'Maryland', 'County council (in counties without a home-rule charter, the board of county commissioners)'),
 USC('Q771', 'Massachusetts', 'Board of county commissioners', inn=['Q54082', 'Q54091', 'Q54079', 'Q54086'],
     unit='county of Massachusetts with a county government (Bristol, Dukes, Norfolk, Plymouth)'),
 USC('Q1166', 'Michigan', 'Board of county commissioners'),
 USC('Q1527', 'Minnesota', 'County board of commissioners'),
 USC('Q1494', 'Mississippi', 'County board of supervisors'),
 USC('Q1581', 'Missouri', 'County commission (in St. Louis, Jefferson and St. Charles counties, a county council; in Jackson County, a county legislature)'),
 USC('Q1212', 'Montana', 'County board of commissioners'),
 USC('Q1553', 'Nebraska', 'Board of commissioners (in counties under township organization, a board of supervisors)'),
 USC('Q1227', 'Nevada', 'Board of county commissioners'),
 USC('Q759', 'New Hampshire', 'Board of county commissioners'),
 USC('Q1408', 'New Jersey', 'Board of county commissioners'),
 USC('Q1522', 'New Mexico', 'Board of county commissioners'),
 USC('Q1384', 'New York', 'County legislative body (a board of supervisors, county legislature, board of representatives, legislative board or board of legislators)'),
 USC('Q1454', 'North Carolina', 'Board of county commissioners'),
 USC('Q1207', 'North Dakota', 'Board of county commissioners'),
 USC('Q1397', 'Ohio', 'Board of county commissioners (in charter counties, the county council)'),
 USC('Q1649', 'Oklahoma', 'Board of county commissioners'),
 USC('Q824', 'Oregon', 'Board of county commissioners or county court'),
 USC('Q1400', 'Pennsylvania', 'Board of county commissioners'),
 USC('Q1456', 'South Carolina', 'County council (or a board of commissioners, as the county\u2019s voters chose)'),
 USC('Q1211', 'South Dakota', 'Board of county commissioners'),
 USC('Q1509', 'Tennessee', 'County legislative body'),
 USC('Q1439', 'Texas', 'Commissioners court'),
 USC('Q829', 'Utah', 'Board of county commissioners or county council'),
 USC('Q1370', 'Virginia', 'Board of supervisors'),
 USC('Q1223', 'Washington', 'Board of county commissioners (in home-rule counties, the county council)'),
 USC('Q1371', 'West Virginia', 'County commission'),
 USC('Q1537', 'Wisconsin', 'County board of supervisors'),
 USC('Q1214', 'Wyoming', 'County board of commissioners'),
]

# ----------------------------------------------------------------- Canada
CA_MUN = ['Q3788231']    # municipal government in Canada
C['CAN'] = [
 L('municipality of Ontario', CA_MUN + ['Q3327899'], ('Municipal council', 'council'), ('Head of council', 'mayor, reeve, warden or chair'),
   'presides over council and acts as the municipality\u2019s chief executive officer',
   [{'l': 'Municipal Act, 2001 (Ontario), s. 5 (powers exercised by council), s. 224 (role of council) and s. 225 (role of head of council)', 'u': 'https://www.ontario.ca/laws/statute/01m25'}],
   inn=['Q1904'], notin=['Q172']),
 L('municipality of Quebec', CA_MUN + ['Q3327873'], ('Municipal council', 'conseil municipal'), ('Mayor', 'maire'), '',
   [{'l': 'Municipal Code of Québec, Title II (municipal councils), and Cities and Towns Act (C-19); a council is a mayor and councillors', 'u': 'https://www.legisquebec.gouv.qc.ca/en/document/cs/c-27.1%20'}],
   inn=['Q176'], notin=['Q340']),
 L('municipality of British Columbia', CA_MUN, ('Municipal council', 'council'), ('Mayor', 'mayor'), 'the head and chief executive officer of the municipality',
   [{'l': 'Community Charter (British Columbia), s. 114 (the members of a council are the mayor and the councillors) and s. 116 (the mayor)', 'u': 'https://free.bcpublications.ca/civix/document/id/complete/statreg/03026_05'}],
   inn=['Q1973'], notin=['Q24639']),
 L('municipality of Alberta', CA_MUN + ['Q123433484'], ('Municipal council', 'council'), ('Chief elected official', 'mayor or reeve'),
   'elected by the voters, or appointed by council from among the councillors where the council so decides',
   [{'l': 'Municipal Government Act (Alberta), councils and chief elected officials, as the province summarises them', 'u': 'https://www.alberta.ca/roles-and-responsibilities-of-municipal-officials'}],
   inn=['Q1951']),
 L('municipality of Saskatchewan', CA_MUN, ('Municipal council', 'council'), ('Mayor or reeve', 'mayor or reeve'), 'elected at large',
   [{'l': 'The Municipalities Act (Saskatchewan), s. 79 (councils as governing bodies) and s. 93 (mayor or reeve); The Cities Act', 'u': 'https://publications.saskatchewan.ca/api/v1/products/11455/formats/17013/download'}],
   inn=['Q1989']),
 L('municipality of Manitoba', CA_MUN, ('Municipal council', 'council'), ('Head of council', 'mayor or reeve'), '',
   [{'l': 'The Municipal Act (Manitoba), s. 77 (council is governing body), s. 78 (composition) and s. 80 (titles of councillors and head of council)', 'u': 'https://web2.gov.mb.ca/laws/statutes/archive/m225(2022-12-31)ei.php'}],
   inn=['Q1948'], notin=['Q2135']),
 L('municipality of Nova Scotia', CA_MUN, ('Municipal council', 'council'), ('Mayor or warden', 'mayor or warden'), '',
   [{'l': 'Municipal Government Act (Nova Scotia), s. 3 (definitions of council and mayor) and the provisions on the mayor or warden', 'u': 'https://nslegislature.ca/sites/default/files/legc/statutes/municipal%20government.pdf'}],
   inn=['Q1952']),
 L('local government of New Brunswick', CA_MUN, ('Council', 'council'), ('Mayor', 'mayor'), '',
   [{'l': 'Local Governance Act (New Brunswick), s. 1 (council means the mayor and councillors) and ss. 42–49 (composition)', 'u': 'https://www2.gnb.ca/content/gnb/en/departments/elg/local_government/content/reference_guide_localgovernanceact/part-4.html'}],
   inn=['Q1965']),
 L('town of Newfoundland and Labrador', CA_MUN, ('Town council', 'town council'), ('Mayor', 'mayor'), '',
   [{'l': 'Towns and Local Service Districts Act, SNL 2023 c. T-6.2, ss. 23–31 (town council; mayor)', 'u': 'https://assembly.nl.ca/Legislation/sr/statutes/t06-2.htm'}],
   inn=['Q2003']),
]

# -------------------------------------------------------------- Australia
AU_LGA = ['Q1867183']    # local government area of Australia
def AU(st, nm, law, head=('Mayor', 'mayor'), hs=''):
    return L('local government area of ' + nm, AU_LGA, ('Council', 'council'), head, hs, [law], osm=True, inn=[st])
C['AUS'] = [
 AU('Q3224', 'New South Wales', {'l': 'Local Government Act 1993 (NSW), s. 222 (the councillors are the governing body) and s. 226 (role of the mayor)', 'u': 'https://legislation.nsw.gov.au/view/html/inforce/current/act-1993-030'}),
 AU('Q36687', 'Victoria', {'l': 'Local Government Act 2020 (Vic), Part 2 (Councillors; s. 18, role of the Mayor)', 'u': 'https://www.legislation.vic.gov.au/in-force/acts/local-government-act-2020'}),
 AU('Q36074', 'Queensland', {'l': 'Local Government Act 2009 (Qld), s. 8 and s. 12 (councillors and the mayor); Brisbane under the City of Brisbane Act 2010', 'u': 'https://www.legislation.qld.gov.au/view/whole/html/inforce/2026-09-24/act-2009-017'}),
 AU('Q35715', 'South Australia', {'l': 'Local Government Act 1999 (SA), s. 51 (principal member, the mayor) and s. 52 (councillors)', 'u': 'https://www.legislation.sa.gov.au/_legislation-documents/lz/c/a/local-government-act-1999/current/1999.62.un.rtf'}),
 AU('Q3206', 'Western Australia', {'l': 'Local Government Act 1995 (WA), s. 2.6 (local governments run by elected councils) and s. 2.8 (the mayor or president)', 'u': 'https://www.legislation.wa.gov.au/legislation/prod/filestore.nsf/FileURL/mrdoc_47482.htm/$FILE/Local%20Government%20Act%201995%20-%20%5B07-al0-01%5D.html'},
    head=('Mayor or president', 'mayor or shire president')),
 AU('Q34366', 'Tasmania', {'l': 'Local Government Act 1993 (Tas), s. 25 (constitution of council) and s. 26 (mayors and deputy mayors)', 'u': 'https://www.legislation.tas.gov.au/view/whole/html/inforce/current/act-1993-095'},
    hs='elected directly by the municipal area\u2019s electors'),
 AU('Q3235', 'the Northern Territory', {'l': 'Local Government Act 2019 (NT), s. 58 (Mayor or President, the principal member)', 'u': 'https://legislation.nt.gov.au/api/sitecore/Act/PDF?id=12389'},
    head=('Mayor or president', 'mayor or president')),
]

# ------------------------------------------------------------------ India
# Part IX of the Constitution: a panchayat at the district level in every
# State (art. 243B), its chairperson elected by and from its elected members
# (art. 243C(5)(b)). Part IX does not apply to Nagaland, Meghalaya, Mizoram,
# the hill areas of Manipur, the tribal areas of the Sixth Schedule or the
# Darjeeling hills (art. 243M), so Manipur and Tripura are left out whole,
# with Assam's Sixth Schedule districts, Darjeeling and Kalimpong; Union
# territories are left out (their panchayats vary); and so are the wholly
# urban districts, which have no rural panchayat.
IN_STATES = ['Q1159', 'Q1162', 'Q1164', 'Q1165', 'Q1168', 'Q1171', 'Q1061', 'Q1174', 'Q1177', 'Q1184',
             'Q1185', 'Q1186', 'Q1188', 'Q1191', 'Q22048', 'Q22424', 'Q1437', 'Q1505', 'Q1445', 'Q677037',
             'Q1498', 'Q1499', 'Q1356']
IN_NOT = ['Q110661970', 'Q29025081', 'Q24949218', 'Q42558', 'Q42774', 'Q42618', 'Q2574898', 'Q2360266', 'Q321998',  # Assam, Sixth Schedule
          'Q1134759', 'Q28769140',                                   # Darjeeling, Kalimpong
          'Q2088496', 'Q2341660', 'Q2085374', 'Q15116', 'Q15340']    # Kolkata, Mumbai City and Suburban, Chennai, Hyderabad
C['IND'] = [
 L('district of India', ['Q1149652'], ('District panchayat', 'panchayat at the district level (zila parishad or zilla panchayat, as state law names it)'),
   ('Chairperson of the district panchayat', 'chairperson'), 'elected by and from among the panchayat\u2019s elected members',
   [cp('India_2023', 'India', 'arts. 243B, 243C and 243M')], inn=IN_STATES, notin=IN_NOT),
]

# ---------------------------------------------------------------- Nigeria
C['NGA'] = [
 L('local government area of Nigeria', ['Q1639634'], ('Local government council', 'local government council'),
   law=[cp('Nigeria_2023', 'Nigeria', 'sec. 7(1)')], osm=True),
]

# ----------------------------------------------------------------- Russia
# Federal Law No. 33-FZ of 20 March 2025, art. 14(2): a representative
# body, a head of the municipal formation and a local administration are
# required in every municipal formation.
RU33 = [{'l': 'Federal Law No. 33-FZ of 20 March 2025 on the general principles of local self-government, art. 14(2)', 'u': 'https://www.zakonrf.info/doc-38736408/gl3-st14/'}]
C['RUS'] = [
 L('municipal formation of Russia (urban or municipal okrug, municipal district, urban or rural settlement)',
   ['Q13626398', 'Q3350075', 'Q2198484', 'Q60849925', 'Q2661988', 'Q634099'],
   ('Representative body', 'представительный орган муниципального образования'),
   ('Head of the municipal formation', 'глава муниципального образования'), '', RU33, osm=True),
]

# ----------------------------------------------- Round forty's catch-ups
C['NOR'] = [
 L('municipality of Norway', ['Q755707'], ('Municipal council', 'kommunestyre'), ('Mayor', 'ordfører'),
   'elected by the municipal council from among the members of the executive committee; chairs the council',
   [{'l': 'Local Government Act 2018 (kommuneloven), s. 5-1 (popularly elected bodies), s. 6-1 and s. 6-2 (the mayor)', 'u': 'https://cms12.regjeringen.no/contentassets/fe1cd53af88443308daa6be8d6704d1e/21.0421/act-relating-to-municipalities-and-county-authorities.pdf'}], osm=True),
 L('county of Norway', ['Q192299'], ('County council', 'fylkesting'), ('County mayor', 'fylkesordfører'),
   'elected by the county council from among the members of the executive committee',
   [{'l': 'Local Government Act 2018 (kommuneloven), s. 5-1 and s. 6-2', 'u': 'https://cms12.regjeringen.no/contentassets/fe1cd53af88443308daa6be8d6704d1e/21.0421/act-relating-to-municipalities-and-county-authorities.pdf'}]),
]
RA7160 = 'https://faolex.fao.org/docs/pdf/phi93246.pdf'
C['PHL'] = [
 L('barangay of the Philippines', ['Q61878'], ('Barangay council', 'sangguniang barangay'), ('Barangay captain', 'punong barangay'),
   'elected at large; presides over the barangay council',
   [{'l': 'Local Government Code of 1991 (Republic Act 7160), ss. 389–390', 'u': RA7160}]),
 L('municipality of the Philippines', ['Q24764'], ('Municipal council', 'sangguniang bayan'), ('Municipal mayor', 'municipal mayor'),
   'elected at large; the vice-mayor presides over the council',
   [{'l': 'Local Government Code of 1991 (Republic Act 7160), ss. 443 and 446', 'u': RA7160}], osm=True),
 L('city of the Philippines', ['Q104157', 'Q106078286', 'Q29946056', 'Q106079704'], ('City council', 'sangguniang panlungsod'), ('City mayor', 'city mayor'),
   'elected at large; the vice-mayor presides over the council',
   [{'l': 'Local Government Code of 1991 (Republic Act 7160), ss. 454 and 457', 'u': RA7160}]),
 L('province of the Philippines', ['Q24746'], ('Provincial board', 'sangguniang panlalawigan'), ('Governor', 'governor'), 'elected at large',
   [{'l': 'Local Government Code of 1991 (Republic Act 7160), s. 463 (and s. 467, the provincial board)', 'u': RA7160}]),
]
C['POL'] += [
 L('powiat of Poland', ['Q247073'], ('County council', 'rada powiatu'), ('Starosta', 'starosta'),
   'elected by the county council; chairs the county board (zarząd powiatu)',
   [{'l': 'Ustawa o samorządzie powiatowym (5 June 1998), art. 8(2), art. 26(2) and art. 27(1)', 'u': 'https://api.sejm.gov.pl/eli/acts/DU/1998/578/text.html'}]),
 L('voivodeship of Poland', ['Q150093'], ('Regional assembly', 'sejmik województwa'), ('Marshal of the voivodeship', 'marszałek województwa'),
   'elected by the regional assembly from among its members; chairs the voivodeship board',
   [{'l': 'Ustawa o samorządzie województwa (5 June 1998), art. 15, art. 31(2) and art. 32(1)', 'u': 'https://api.sejm.gov.pl/eli/acts/DU/1998/576/text.html'}]),
]
IT_ORD = ['Q1216', 'Q1210', 'Q1243', 'Q1256', 'Q1263', 'Q1273', 'Q1280', 'Q1279', 'Q1282', 'Q1284', 'Q1443', 'Q1438', 'Q1447', 'Q1452', 'Q1458']
L56 = 'https://www.normattiva.it/eli/id/2014/04/07/14G00069/CONSOLIDATED/20260706'
C['ITA'] += [
 L('province of Italy (regions with an ordinary statute)', ['Q15089'], ('Provincial council', 'consiglio provinciale'), ('President of the province', 'presidente della provincia'),
   'elected by the mayors and councillors of the province\u2019s municipalities; chairs the council and the assembly of mayors',
   [{'l': 'Legge 7 aprile 2014, n. 56, art. 1, commi 54, 55 and 58', 'u': L56}], inn=IT_ORD),
 L('metropolitan city of Italy (regions with an ordinary statute)', ['Q15110'], ('Metropolitan council', 'consiglio metropolitano'), ('Metropolitan mayor', 'sindaco metropolitano'), '',
   [{'l': 'Legge 7 aprile 2014, n. 56, art. 1, comma 7', 'u': L56}], inn=IT_ORD),
]
