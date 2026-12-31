import json
def cp(cid, name, arts):
    return {'l': 'Constitution of %s, %s (Constitute Project translation)' % (name, arts),
            'u': 'https://www.constituteproject.org/constitution/%s?lang=en' % cid}
def L(unit, cls, c, h=None, hs='', law=(), osm=False, inn=None, notin=None, notcls=None):
    """One level's rule. Round forty-one: `inn` (written `in` in the JSON)
    limits the rule to places inside one of these units, so a federal
    country can state its rule state by state; `notin` leaves places inside
    these units out; `notcls` leaves out a place that is also an instance of
    one of these classes (a consolidated city-county is a county on
    Wikidata, but its council is the city's)."""
    d={'unit':unit,'cls':cls,'c':{'en':c[0],'loc':c[1]}}
    if h: d['h']={'en':h[0],'loc':h[1]}
    if hs: d['hs']=hs
    d['law']=list(law)
    if osm: d['osm']=True
    if inn: d['in']=list(inn)
    if notin: d['notin']=list(notin)
    if notcls: d['notcls']=list(notcls)
    return d
CGCT='https://www.legifrance.gouv.fr/codes/texte_lc/LEGITEXT000006070633'
C={}
C['FRA']=[
 L('commune of France',['Q484170'],('Municipal council','conseil municipal'),('Mayor','maire'),
   'elected by the municipal council from among its members',
   [{'l':'Code général des collectivités territoriales, art. L2121-1 (the municipal council) and L2122-1 (the mayor)','u':CGCT},
    cp('France_2024','France','art. 72')],osm=True),
 L('department of France',['Q6465'],('Departmental council','conseil départemental'),
   law=[cp('France_2024','France','art. 72 (communities administered by elected councils)')]),
 L('region of France',['Q36784'],('Regional council','conseil régional'),
   law=[cp('France_2024','France','art. 72 (communities administered by elected councils)')]),
]
C['ITA']=[
 L('comune of Italy',['Q747074'],('Municipal council','consiglio comunale'),('Mayor','sindaco'),'',
   [{'l':'Testo unico degli enti locali (D.Lgs. 267/2000), art. 36','u':'https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2000-08-18;267'}],osm=True),
 L('region of Italy',['Q16110'],('Regional council','consiglio regionale'),('President of the region','presidente della regione'),
   'heads the Regional Executive',[cp('Italy_2020','Italy','art. 121')]),
]
C['ESP']=[
 L('municipality of Spain',['Q2074737'],('Town council','ayuntamiento (pleno)'),('Mayor','alcalde'),
   'elected by the councillors or by the residents',[cp('Spain_2011','Spain','sec. 140'),
   {'l':'Ley 7/1985 Reguladora de las Bases del Régimen Local, art. 19','u':'https://www.boe.es/buscar/act.php?id=BOE-A-1985-5392'}],osm=True),
 L('province of Spain',['Q162620'],('Provincial council','diputación provincial'),law=[cp('Spain_2011','Spain','sec. 141')]),
]
C['POL']=[
 L('gmina of Poland',['Q15334','Q3504085','Q3491915','Q2616791'],('Municipal council','rada gminy'),('Mayor','wójt, burmistrz or prezydent miasta'),'',
   [{'l':'Ustawa o samorządzie gminnym (8 March 1990), art. 11a','u':'https://api.sejm.gov.pl/eli/acts/DU/2024/1465/text.html'}],osm=True),
]
C['BRA']=[
 L('municipality of Brazil',['Q3184121'],('Municipal chamber','câmara municipal'),('Mayor','prefeito'),
   'elected directly with the deputy mayor for four years',[cp('Brazil_2017','Brazil','art. 29')],osm=True),
]
C['MEX']=[
 L('municipality of Mexico',['Q1952852'],('Municipal council','ayuntamiento'),('Municipal president','presidente municipal'),
   'sits on the council with the councillors',[cp('Mexico_2015','Mexico','art. 115')],osm=True),
]
C['COL']=[
 L('municipality of Colombia',['Q2555896'],('Municipal council','concejo municipal'),('Mayor','alcalde'),
   'elected by popular vote for four years',[cp('Colombia_2015','Colombia','arts. 312 and 314')],osm=True),
 L('department of Colombia',['Q215655'],('Departmental assembly','asamblea departamental'),('Governor','gobernador'),'',
   [cp('Colombia_2015','Colombia','arts. 299 and 303')]),
]
C['PER']=[
 L('district of Peru',['Q2179958'],('Municipal council','concejo municipal'),('Mayor','alcalde'),
   'elected by direct vote for four years',[cp('Peru_2023','Peru','art. 194')],osm=True),
 L('province of Peru',['Q509686'],('Provincial municipal council','concejo municipal provincial'),('Provincial mayor','alcalde provincial'),
   'elected by direct vote for four years',[cp('Peru_2023','Peru','art. 194')]),
]
C['CHL']=[
 L('commune of Chile',['Q1840161'],('Municipal council','concejo municipal'),('Mayor','alcalde'),
   'elected by universal suffrage for four years',[cp('Chile_2021','Chile','art. 118')],osm=True),
 L('region of Chile',['Q590080'],('Regional council','consejo regional'),('Regional governor','gobernador regional'),'',
   [cp('Chile_2021','Chile','arts. 111 and 113')]),
]
C['ECU']=[
 L('canton of Ecuador',['Q1724017'],('Canton council','concejo municipal'),('Mayor','alcalde'),
   'elected by universal suffrage; chairs the council',[cp('Ecuador_2021','Ecuador','art. 253')],osm=True),
 L('province of Ecuador',['Q719987'],('Provincial council','consejo provincial'),('Prefect','prefecto'),
   'elected by universal suffrage in the province',[cp('Ecuador_2021','Ecuador','art. 252')]),
]
C['BOL']=[
 L('municipality of Bolivia',['Q1062710'],('Municipal council','concejo municipal'),('Mayor','alcalde'),
   'presides over the municipal executive',[cp('Bolivia_2009','Bolivia','arts. 283 and 284')],osm=True),
 L('department of Bolivia',['Q250050'],('Departmental assembly','asamblea departamental'),law=[cp('Bolivia_2009','Bolivia','arts. 277 and 278')]),
]
C['BGR']=[
 L('municipality of Bulgaria',['Q1906268'],('Municipal council','общински съвет'),('Mayor','кмет'),
   'elected for four years by the residents or by the municipal council, as the law provides',[cp('Bulgaria_2015','Bulgaria','arts. 138 and 139')],osm=True),
]
C['ROU']=[
 L('commune, town or municipality of Romania',['Q659103','Q16858213','Q640364'],('Local council','consiliul local'),('Mayor','primar'),
   'elected, as the law provides',[cp('Romania_2003','Romania','art. 121')],osm=True),
 L('county of Romania',['Q1776764'],('County council','consiliul județean'),law=[cp('Romania_2003','Romania','art. 122')]),
]
C['SVK']=[
 L('municipality of Slovakia',['Q6784672'],('Municipal council','obecné zastupiteľstvo'),('Mayor','starosta'),
   'elected directly for four years; the municipality\u2019s executive body',[cp('Slovakia_2017','Slovakia','art. 69')],osm=True),
 L('self-governing region of Slovakia',['Q15057583','Q12775789'],('Regional council','zastupiteľstvo samosprávneho kraja'),('Chair of the region','predseda samosprávneho kraja'),
   'elected directly',[cp('Slovakia_2017','Slovakia','art. 69')]),
]
C['HUN']=[
 L('municipality of Hungary',['Q2590631','Q13218690'],('Local representative body','képviselő-testület'),('Mayor','polgármester'),
   'elected directly; heads the representative body',[cp('Hungary_2016','Hungary','arts. 33 and 35')],osm=True),
 L('county of Hungary',['Q188604'],('County assembly','megyei közgyűlés'),('President of the county assembly','a megyei közgyűlés elnöke'),
   'elected by the county assembly from among its members',[cp('Hungary_2016','Hungary','art. 33')]),
]
C['CZE']=[
 L('municipality of the Czech Republic',['Q5153359'],('Municipal council','zastupitelstvo obce'),law=[cp('Czech_Republic_2013','the Czech Republic','arts. 101 and 102')],osm=True),
 L('region of the Czech Republic',['Q38911'],('Regional council','zastupitelstvo kraje'),law=[cp('Czech_Republic_2013','the Czech Republic','arts. 101 and 102')]),
]
C['PRT']=[
 L('municipality of Portugal',['Q13217644'],('Municipal assembly','assembleia municipal'),law=[cp('Portugal_2005','Portugal','arts. 250 and 251')]),
 L('parish of Portugal',['Q1131296'],('Parish assembly','assembleia de freguesia'),law=[cp('Portugal_2005','Portugal','arts. 244 and 245')],osm=True),
]
C['NLD']=[
 L('municipality of the Netherlands',['Q2039348'],('Municipal council','gemeenteraad'),('Mayor','burgemeester'),
   'appointed by Royal Decree',[cp('Netherlands_2008','the Netherlands','arts. 125 and 131')],osm=True),
 L('province of the Netherlands',['Q134390'],('Provincial council','Provinciale Staten'),('King\u2019s Commissioner','Commissaris van de Koning'),
   'appointed by Royal Decree',[cp('Netherlands_2008','the Netherlands','arts. 125 and 131')]),
]
JP=[cp('Japan_1946','Japan','art. 93')]; JPS='elected by direct popular vote'
C['JPN']=[
 L('city of Japan',['Q494721'],('City assembly','市議会'),('Mayor','市長'),JPS,JP,osm=True),
 L('town of Japan',['Q1059478'],('Town assembly','町議会'),('Mayor','町長'),JPS,JP),
 L('village of Japan',['Q4174776'],('Village assembly','村議会'),('Mayor','村長'),JPS,JP),
 L('special ward of Tokyo',['Q5327704'],('Ward assembly','区議会'),('Mayor','区長'),JPS,JP),
 L('prefecture of Japan',['Q50337'],('Prefectural assembly','議会'),('Governor','知事'),JPS,JP),
]
C['KOR']=[
 L('province of South Korea',['Q4925355'],('Provincial council','도의회'),law=[cp('Republic_of_Korea_1987','the Republic of Korea','art. 118')]),
 L('metropolitan city of South Korea',['Q482821'],('Metropolitan council','시의회'),law=[cp('Republic_of_Korea_1987','the Republic of Korea','art. 118')]),
]
IDN=[cp('Indonesia_2002','Indonesia','art. 18')]
C['IDN']=[
 L('regency of Indonesia',['Q3191695'],('Regency council','DPRD Kabupaten'),('Regent','bupati'),'elected democratically',IDN,osm=True),
 L('city of Indonesia',['Q3199141'],('City council','DPRD Kota'),('Mayor','wali kota'),'elected democratically',IDN),
 L('province of Indonesia',['Q5098'],('Provincial council','DPRD Provinsi'),('Governor','gubernur'),'elected democratically',IDN),
]
C['UKR']=[
 L('hromada of Ukraine',['Q104841013'],('Hromada council','сільська, селищна або міська рада'),('Head of the hromada','сільський, селищний або міський голова'),
   'elected directly; leads the council\u2019s executive body and presides at its meetings',[cp('Ukraine_2019','Ukraine','art. 141')],osm=True),
 L('city of Ukraine',['Q12131624','Q5123999','Q12131640'],('City council','міська рада'),('City head (mayor)','міський голова'),
   'elected directly; leads the council\u2019s executive body and presides at its meetings',[cp('Ukraine_2019','Ukraine','arts. 140 and 141')]),
 L('oblast of Ukraine',['Q3348196'],('Oblast council','обласна рада'),law=[cp('Ukraine_2019','Ukraine','art. 141')]),
]
C['SRB']=[L('municipality or city of Serbia',['Q783930'],('Municipal assembly','скупштина општине / skupština opštine'),law=[cp('Serbia_2006','Serbia','art. 191')],osm=True)]
C['HRV']=[
 L('municipality or town of Croatia',['Q57058','Q15105893'],('Municipal or town council','općinsko vijeće / gradsko vijeće'),law=[cp('Croatia_2013','Croatia','art. 128')],osm=True),
 L('county of Croatia',['Q57053'],('County assembly','županijska skupština'),law=[cp('Croatia_2013','Croatia','art. 128')]),
]
C['LTU']=[L('municipality of Lithuania',['Q1363145','Q17301072','Q17166803'],('Municipal council','savivaldybės taryba'),law=[cp('Lithuania_2022','Lithuania','art. 119')],osm=True)]
C['SWE']=[
 L('municipality of Sweden',['Q127448'],('Municipal assembly','kommunfullmäktige'),law=[cp('Sweden_2012','Sweden','ch. 14, art. 1')],osm=True),
 L('region of Sweden',['Q200547'],('Regional assembly','regionfullmäktige'),law=[cp('Sweden_2012','Sweden','ch. 14, art. 1')]),
]
C['KEN']=[L('county of Kenya',['Q269218'],('County assembly','county assembly'),('County governor','county governor'),'sits on the county executive committee with the deputy governor and members the governor appoints with the assembly\u2019s approval',[cp('Kenya_2010','Kenya','arts. 176 and 179')])]
C['ZAF']=[L('local municipality of South Africa',['Q1500352'],('Municipal council','municipal council'),law=[cp('South_Africa_2012','South Africa','secs. 43 and 156')],osm=True)]
C['ALB']=[L('municipality of Albania',['Q768307'],('Municipal council','këshilli bashkiak'),('Mayor','kryetari i bashkisë'),'elected directly',[cp('Albania_2016','Albania','art. 109')],osm=True)]
C['DOM']=[L('municipality of the Dominican Republic',['Q6005581'],('Council of aldermen','concejo de regidores'),('Mayor','alcalde'),'heads the mayor\u2019s office, the town council\u2019s executive organ',[cp('Dominican_Republic_2015','the Dominican Republic','art. 201')],osm=True)]
C['CRI']=[L('canton of Costa Rica',['Q953822'],('Municipal council','concejo municipal'),law=[cp('Costa_Rica_2020','Costa Rica','art. 169')],osm=True)]
C['SLV']=[L('municipality of El Salvador',['Q3556889'],('Municipal council','concejo municipal'),('Mayor','alcalde'),'sits on the council, which is elected for three years',[cp('El_Salvador_2014','El Salvador','art. 202')],osm=True)]
C['URY']=[L('department of Uruguay',['Q56059'],('Departmental board','junta departamental'),('Intendant','intendente'),'',[cp('Uruguay_2004','Uruguay','art. 262')])]
exec(open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'build_local_bodies_41.py'),encoding='utf-8').read())
exec(open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'build_local_bodies_42.py'),encoding='utf-8').read())
out={'about':'What the law itself says every local unit of a level has: its council and its head, with the article that requires them. '
     'Read by how_to_reach_them.html, which adds the council or the head to a place\u2019s page only where the record for that place has none. '
     'Built by hand in round forty from each constitution\u2019s own text (Constitute Project) and, where the constitution names no body, the national act. '
     'A field is left out where the cited text does not state it.',
     'round':42,'c':{k:{'levels':v} for k,v in C.items()}}
json.dump(out,open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'local_bodies.json'),'w'),ensure_ascii=False,indent=1)
print(len(C),'countries',sum(len(v) for v in C.values()),'levels')
