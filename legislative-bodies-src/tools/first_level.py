"""States, provinces, regions and counties whose own law gives each of them an assembly or council.
    python3 first_level.py RAW_DIR      -> RAW_DIR/first_level.json
Wikidata has an item for few of these bodies, so each week this reads the units themselves (one class per row of LAWS) with
the legislature Wikidata records for them, if any. assemble.py then puts on the map one body for every unit that has none.
A row that cannot be read, or gives far fewer units than the country has, keeps its last good list.
Rows: ISO3, Wikidata classes (or iso:XX, every unit with an ISO 3166-2 code of that country), name of the body (%s is the
unit's name without "Province" and the like, %S the whole name), name in the country's own language, units expected, source of
the rule, its address, and words or whole names of units left out (they have no such body, share one, or are no longer units);
"only:" turns that into the list of units to take. Names of several words are written with _ for the space."""
import sys, os, json, re, time, datetime
CON = 'https://www.constituteproject.org/constitution/%s?lang=en'
WP = 'https://en.wikipedia.org/wiki/'
LB = 'local_bodies'     # the rule is already in ../../tools/local_bodies.json, with its article
METRO = 'Adana Ankara Antalya Aydın Balıkesir Bursa Denizli Diyarbakır Erzurum Eskişehir Gaziantep Hatay Istanbul İzmir Kahramanmaraş Kayseri Kocaeli Konya Malatya Manisa Mardin Mersin Muğla Ordu Sakarya Samsun Şanlıurfa Tekirdağ Trabzon Van'
LAWS = [
 ('ALB', ['Q104251'], '%s County Council', 'këshilli i qarkut', 12, 'Constitution of Albania, article 110', CON % 'Albania_2016', ''),
 ('DZA', ['Q240601'], "People's Provincial Assembly of %s", 'المجلس الشعبي الولائي', 69, "Wikipedia, People's Provincial Assembly", WP + "People%27s_Provincial_Assembly", ''),
 ('BEL', ['Q83116'], 'Provincial Council of %s', 'provincieraad / conseil provincial', 10, 'Constitution of Belgium, article 162', CON % 'Belgium_2025', ''),
 ('BTN', ['Q831889'], '%s Dzongkhag Tshogdu', '', 20, 'Constitution of Bhutan, article 22', CON % 'Bhutan_2008', ''),
 ('BOL', ['Q250050'], 'Departmental Legislative Assembly of %s', 'asamblea legislativa departamental', 9, LB, '', ''),
 ('BIH', ['Q18279'], 'Assembly of %s', 'skupština kantona', 10, 'Wikipedia, Assemblies of the cantons of the Federation of Bosnia and Herzegovina', WP + 'Assemblies_of_the_cantons_of_the_Federation_of_Bosnia_and_Herzegovina', ''),
 ('KHM', ['Q7252589'], '%s Provincial Council', '', 24, 'Wikipedia, 2024 Cambodian provincial elections', WP + '2024_Cambodian_provincial_elections', 'municipality'),
 ('CMR', ['Q869042'], '%s Regional Council', 'conseil régional', 10, 'Constitution of Cameroon, article 57', CON % 'Cameroon_2008', ''),
 ('TCD', ['Q640262'], 'Provincial Council of %s', 'conseil provincial', 23, 'Tchadinfos, how the provincial councils work, March 2025', 'https://tchadinfos.com/2025/03/01/voici-comment-fonctionnent-les-conseils-provinciaux/', "N'Djamena"),
 ('COD', ['Q654140'], 'Provincial Assembly of %s', 'assemblée provinciale', 26, 'Constitution of the Democratic Republic of the Congo, article 197', CON % 'Democratic_Republic_of_the_Congo_2011', 'Kasai-Oriental'),
 ('HRV', ['Q57053'], '%s County Assembly', 'županijska skupština', 20, LB, '', '=Zagreb'),
 ('CUB', ['Q115291'], 'Provincial Council of %s', 'consejo provincial', 15, 'Wikipedia, Provinces of Cuba', WP + 'Provinces_of_Cuba', ''),
 ('CZE', ['Q38911'], '%s Regional Assembly', 'zastupitelstvo kraje', 13, LB, '', 'Prague'),
 ('ECU', ['Q719987'], 'Provincial Council of %s', 'consejo provincial', 24, LB, '', ''),
 ('ETH', ['Q1057504'], 'State Council of %s', '', 12, 'Constitution of Ethiopia, article 50', CON % 'Ethiopia_1994', 'Addis_Ababa Dire_Dawa'),
 ('FJI', ['Q3064474'], '%s Provincial Council', '', 14, 'Wikipedia, Provinces of Fiji', WP + 'Provinces_of_Fiji', ''),
 ('FRA', ['Q6465'], 'Departmental Council of %s', 'conseil départemental', 91, LB, '', 'Paris Bas-Rhin Haut-Rhin Corse-du-Sud Haute-Corse departmental'),
 ('GRC', ['Q207299'], 'Regional Council of %s', 'περιφερειακό συμβούλιο', 13, 'Wikipedia, Administrative regions of Greece', WP + 'Regions_of_Greece', 'Athos'),
 ('GUY', ['Q2087773'], '%s Regional Democratic Council', '', 10, 'Constitution of Guyana, articles 72 and 73', CON % 'Guyana_2016', ''),
 ('HUN', ['Q188604'], '%s County Assembly', 'vármegyei közgyűlés', 19, LB, '', ''),
 ('IRN', ['Q1344695'], '%s Provincial Council', 'شورای اسلامی استان', 31, 'Constitution of Iran, article 100', CON % 'Iran_1989', ''),
 ('IRQ', ['Q841753'], '%s Governorate Council', 'مجلس المحافظة', 15, 'Constitution of Iraq, article 122', CON % 'Iraq_2005', 'Erbil Duhok Dohuk Sulaymaniyah Halabja'),
 ('KAZ', ['Q836672', 'Q12266391'], '%S Maslikhat', 'мәслихат', 20, 'Constitution of Kazakhstan (2026), the articles on maslikhats', CON % 'Kazakhstan_2026', 'Baikonur'),
 ('KEN', ['Q269218'], '%s County Assembly', '', 47, LB, '', ''),
 ('KOR', ['iso:KR'], '%s Council', '의회', 16, LB, '', ''),
 ('LAO', ['Q15673297'], "%S People's Assembly", 'ສະພາປະຊາຊົນແຂວງ', 18, 'Constitution of Laos (2025), article 78', CON % 'Laos_2025', ''),
 ('MRT', ['Q846327'], 'Regional Council of %s', 'conseil régional', 13, 'Wikipedia, Regional councils of Mauritania', WP + 'Regional_councils_of_Mauritania', 'Nouakchott'),
 ('MDA', ['Q15068450'], '%s District Council', 'consiliul raional', 32, 'Constitution of Moldova, article 113', CON % 'Moldova_2024', ''),
 ('MNG', ['Q50399'], "Citizens' Representative Khural of %s", 'Аймгийн Иргэдийн Төлөөлөгчдийн Хурал', 21, 'Constitution of Mongolia, article 59', CON % 'Mongolia_2001', ''),
 ('MOZ', ['Q695469'], 'Provincial Assembly of %s', 'assembleia provincial', 10, 'Constitution of Mozambique, articles 142 and 304', CON % 'Mozambique_2007', ''),
 ('NAM', ['Q608843'], '%s Regional Council', '', 14, 'Constitution of Namibia, article 102', CON % 'Namibia_2014', ''),
 ('NPL', ['Q22049119'], '%s Provincial Assembly', 'प्रदेश सभा', 7, 'Constitution of Nepal, article 175', CON % 'Nepal_2016', ''),
 ('NLD', ['Q134390'], 'States-Provincial of %s', 'Provinciale Staten', 12, LB, '', ''),
 ('NZL', ['Q216712'], '%s Regional Council', '', 11, 'Wikipedia, Regions of New Zealand', WP + 'Regions_of_New_Zealand', 'Auckland Gisborne Marlborough Nelson Tasman'),
 ('NOR', ['Q192299'], '%s County Council', 'fylkesting', 14, LB, '', 'Oslo'),
 ('PRK', ['Q15620174'], "%s Provincial People's Assembly", '도인민회의', 9, 'Wikipedia, 2023 North Korean local elections', WP + '2023_North_Korean_local_elections', ''),
 ('PLW', ['Q1044181'], '%s State Legislature', '', 16, 'Constitution of Palau, article XI', CON % 'Palau_1992', ''),
 ('PAN', ['Q1382893'], 'Provincial Council of %s', 'consejo provincial', 10, 'Constitution of Panama, article 254', CON % 'Panama_2004', ''),
 ('PNG', ['Q1053630'], '%s Provincial Assembly', '', 20, 'Constitution of Papua New Guinea, Part VIA', CON % 'Papua_New_Guinea_2016', 'Capital'),
 ('PER', ['Q861184'], 'Regional Council of %s', 'consejo regional', 24, 'Constitution of Peru, article 191', CON % 'Peru_2023', 'Lima'),
 ('PHL', ['Q24746'], '%s Provincial Board', 'Sangguniang Panlalawigan', 82, LB, '', '=Misamis'),
 ('SAU', ['iso:SA'], '%s Province Council', 'مجلس المنطقة', 13, 'Law of the Provinces of Saudi Arabia, article 15', CON % 'Saudi_Arabia_2013', ''),
 ('SVK', ['Q15057583'], '%s Regional Council', 'zastupiteľstvo samosprávneho kraja', 8, LB, '', ''),
 ('SLB', ['Q1025116'], '%s Provincial Assembly', '', 9, 'Constitution of Solomon Islands, section 114', CON % 'Solomon_Islands_2018', ''),
 ('SSD', ['Q496539'], '%s State Legislative Assembly', '', 10, 'Transitional Constitution of South Sudan, article 164', CON % 'South_Sudan_2013', 'Abyei Administrative Central_Upper_Nile_State'),
 ('ESP', ['Q162620'], 'Provincial Council of %s', 'diputación provincial', 38, LB, '', 'Asturias Cantabria Madrid Murcia Navarre Rioja Balearic Palmas Tenerife Biscay Gipuzkoa Álava Araba Ceuta Melilla Oviedo Santander'),
 ('SUR', ['Q1649296'], '%s District Council', 'districtsraad', 10, 'Constitution of Suriname, chapter XXI', CON % 'Surinam_1992', ''),
 ('SWE', ['Q200547'], '%s Regional Assembly', 'regionfullmäktige', 20, LB, '', 'Gotland'),
 ('THA', ['Q50198'], '%s Provincial Administrative Organization Council', 'สภาองค์การบริหารส่วนจังหวัด', 76, 'Wikipedia, Provincial Administrative Organization', WP + 'Provincial_Administrative_Organization', 'Bangkok'),
 ('TGO', ['Q139228'], '%s Regional Council', 'conseil régional', 5, 'Republic of Togo, end of the decentralisation process', 'https://www.republicoftogo.com/toutes-les-rubriques/politique/decentralisation-derniere-etape-bouclee', ''),
 ('TUN', ['Q690084'], 'Regional Council of %s', 'المجلس الجهوي', 24, 'Constitution of Tunisia (2022), article 81', CON % 'Tunisia_2022', ''),
 ('TUR', ['Q48336'], '%s Provincial Council', 'il genel meclisi', 51, 'Wikipedia, 2013 Turkish local government reorganisation', WP + '2013_Turkish_local_government_reorganisation', METRO),
 ('TKM', ['Q12014176'], "%s People's Council", 'halk maslahaty', 5, 'Constitution of Turkmenistan, article 109', CON % 'Turkmenistan_2016', ''),
 ('UKR', ['Q3348196'], '%s Oblast Council', 'обласна рада', 24, LB, '', ''),
 ('URY', ['Q56059'], 'Departmental Board of %s', 'junta departamental', 19, LB, '', ''),
 ('UZB', ['Q842420'], '%s Regional Council', "xalq deputatlari viloyat Kengashi", 12, 'Constitution of Uzbekistan (2023), the articles on local representative bodies', CON % 'Uzbekistan_2023', ''),
 ('VUT', ['Q847299'], '%s Provincial Government Council', '', 6, 'Constitution of Vanuatu, article 83', CON % 'Vanuatu_2023', ''),
 ('VEN', ['Q501094'], 'Legislative Council of %s', 'consejo legislativo', 23, 'Wikipedia, States of Venezuela', WP + 'States_of_Venezuela', ''),
 ('VNM', ['Q2824648', 'Q1381899'], "People's Council of %s", 'Hội đồng nhân dân', 34, 'Constitution of Vietnam, article 113', CON % 'Socialist_Republic_of_Vietnam_2013',
  'only:Hanoi Haiphong Huế Da_Nang Ho_Chi_Minh_City Cần_Thơ An_Giang Bắc_Ninh Cà_Mau Cao_Bằng Đắk_Lắk Điện_Biên Đồng_Nai Đồng_Tháp Gia_Lai Hà_Tĩnh Hưng_Yên Khánh_Hòa Lai_Châu Lâm_Đồng Lạng_Sơn Lào_Cai Nghệ_An Ninh_Bình Phú_Thọ Quảng_Ngãi Quảng_Ninh Quảng_Trị Sơn_La Tây_Ninh Thái_Nguyên Thanh_Hóa Tuyên_Quang Vĩnh_Long'),
 ('CIV', ['Q851830'], 'Regional Council of %s', 'conseil régional', 31, 'Wikipedia, Regions of Ivory Coast', WP + 'Regions_of_Ivory_Coast', 'Daoukro Dimbokro Divo Duékoué Korhogo'),
 ('JPN', ['iso:JP'], '%s Prefectural Assembly', '議会', 47, LB, '', ''),
 ('CHN', ['iso:CN'], "%s People's Congress", '人民代表大会', 31, 'Constitution of China, article 95', CON % 'China_2018', 'Taiwan Hong Macau Macao'),
 ('NIC', ['iso:NI'], 'Regional Council of the %s', 'consejo regional autónomo', 2, 'Constitution of Nicaragua, on the autonomous regions', CON % 'Nicaragua_2014', 'Department Zelaya'),
 ('FSM', ['Q15618452'], '%s State Legislature', '', 4, 'Constitution of the Federated States of Micronesia, article I', CON % 'Micronesia_1990', ''),
 # Finland's wellbeing services counties have elected councils, but Wikidata has no class that holds all 21
 #('FIN', ['find:wellbeing services county', 'find:wellbeing services county of Finland'], '%s Wellbeing Services County Council', 'aluevaltuusto', 21, 'Wikipedia, Wellbeing services counties of Finland', WP + 'Wellbeing_services_counties_of_Finland', ''),
]
LAB = 'SERVICE wikibase:label { bd:serviceParam wikibase:language "en,mul,fr,es,de,pt,ru,ar,zh,ja" }'
def read(iso, cls):
    """Two light questions, the units and then their details: asked together the query service runs out of time for some countries."""
    import q
    ids = set()
    for c in cls:
        if c.startswith('iso:'): w = '?x wdt:P300 ?code . FILTER(STRSTARTS(?code, "%s-"))' % c[4:]
        elif c.startswith('find:'): w = '?cls rdfs:label "%s"@en . ?x wdt:P31 ?cls .' % c[5:]
        else: w = '?x p:P31 ?s . ?s ps:P31 wd:%s . MINUS { ?s pq:P582 [] }' % c
        ids |= {r['x'] for r in q.run('SELECT DISTINCT ?x WHERE { %s MINUS { ?x wdt:P576 [] } }' % w, 'wdqs', timeout=90)}
        time.sleep(1)
    out = {}
    if not ids: return []
    for r in q.run('''SELECT ?x ?xLabel ?ll ?capll ?b ?bLabel ?web ?seats ?dis WHERE { VALUES ?x { %s }
      OPTIONAL { ?x wdt:P625 ?ll } OPTIONAL { ?x wdt:P36 ?cap . ?cap wdt:P625 ?capll }
      OPTIONAL { ?x wdt:P194 ?b . OPTIONAL { ?b wdt:P856 ?web } OPTIONAL { ?b wdt:P1342 ?seats } OPTIONAL { ?b wdt:P576 ?dis } } %s }''' % (' '.join('wd:' + x for x in sorted(ids)), LAB), 'wdqs', timeout=90):
        u = out.setdefault(r['x'], {'q': r['x'], 'n': r.get('xLabel', ''), 'll': r.get('capll') or r.get('ll') or '', 'legs': {}})
        if r.get('b') and not r.get('dis'): u['legs'][r['b']] = [r.get('bLabel', ''), r.get('web', ''), r.get('seats', '')]
    # an item with no place at all is a former or disputed unit
    return [u for u in out.values() if u['ll'] and not re.fullmatch(r'Q\d+', u['n'])]
def wanted(name, rule):
    ws = {w.replace('_', ' ') for w in rule.replace('only:', '').split()}
    if rule.startswith('only:'): return name in ws or re.sub(r' (Province|City)$', '', name) in ws
    return not (name in ws or '=' + name in ws or set(re.split(r'[\s-]', name)) & {w for w in ws if '-' not in w})
def main(raw):
    p = raw + '/first_level.json'; D = json.load(open(p)) if os.path.exists(p) else {}
    for iso, cls, en, loc, n, src, url, out in LAWS:
        try:
            us = [u for u in read(iso, cls) if wanted(u['n'], out)]
            if not n * .8 <= len(us) <= n * 1.25 + 1: raise ValueError('%d units, expected about %d: %s' % (len(us), n, ', '.join(sorted(u['n'] for u in us))[:900]))
            D[iso] = {'read': datetime.date.today().isoformat(), 'en': en, 'loc': loc, 'n': n, 'src': src, 'url': url, 'cls': cls, 'units': sorted(us, key=lambda u: u['n'])}
            print(iso, len(us), 'of', n, '; with a legislature on Wikidata:', sum(1 for u in us if u['legs']), flush=True)
        except Exception as e: print(iso, 'not read:', str(e)[:1200], flush=True)
        time.sleep(1.5)
    json.dump(D, open(p, 'w'), ensure_ascii=False)
if __name__ == '__main__':
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); main(sys.argv[1])
