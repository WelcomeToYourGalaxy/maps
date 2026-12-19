"""Regional and local heads read by hand (round thirty-seven).

Applied by compose.py on top of subnational.json (V-Dem). Three groups:

  1. Countries under military or transitional rule, which compose.py otherwise leaves blank because
     V-Dem cannot keep up with councils being dissolved and replaced by appointees.
  2. The 27 small states and territories V-Dem does not cover.
  3. Spot checks of V-Dem's 2025 coding against national sources. Twelve were checked this round:
     Togo, Ghana, Egypt, Liberia, Gabon, Benin and Sierra Leone match V-Dem and are not listed here;
     Chad, Tunisia, Zimbabwe and Senegal were out of date or miscoded; Cameroon needed a qualifier.
  4. Round thirty-eight: Haiti, Yemen, Syria, Libya, Sudan (war or no functioning national government) and Singapore,
     Kuwait and Qatar (V-Dem codes no local government), each read from national sources.

Fields:
  text  the sentence printed on the page, replacing the generated one (required)
  rg, reg, lg, loc  V-Dem-style codes, kept in the profile's facts for anyone reading the data
         (reg/loc: 0 none elected, 2 council only, 5 council and head; rg/lg: level exists)
  src   sources, each {'l': label, 'u': link}, added to the country's source list

A country listed here is shown even under military rule or one-party rule. Keep `text` to what the
sources say, with dates, so the next reader can tell when it may have gone stale.
"""

CLGF = 'Commonwealth Local Government Forum, country profile: '
def clgf(name, file):
    return {'l': CLGF + name, 'u': 'https://www.clgf.org.uk/default/assets/File/Country_profiles/' + file + '.pdf'}
def cp(name, slug):
    return {'l': 'Constitution: ' + name + ', via the Constitute Project',
            'u': 'https://www.constituteproject.org/constitution/' + slug + '?lang=en'}

SUB_HAND = {
    # ------------------------------------------------------------ 1. military and transitional rule
    'MLI': dict(rg=1, lg=1, text=
        'Many local councils elected before military rule still sit, but the government has been dissolving them one '
        'by one and replacing them with special delegations it appoints; bills it adopted on 9 December 2026 would let '
        'such delegations run every local government until the next general elections.',
        src=[{'l': 'APA News, "Mali: vers un élargissement des pouvoirs des délégations spéciales", 10 December 2026',
              'u': 'https://fr.apanews.net/community/mali-vers-un-elargissement-des-pouvoirs-des-delegations-speciales/'}]),
    'BFA': dict(rg=1, reg=0, lg=1, loc=0, text=
        'All regional and municipal councils were dissolved by decree on 1 February 2022 (Decree 2022-004/PRES/MPSR), '
        'and regions and municipalities have since been run by special delegations the government appoints.',
        src=[{'l': 'Sidwaya, statement of the civil administrators\u2019 union on the special delegations, 10 February 2022',
              'u': 'https://www.sidwaya.info/2022/02/10/burkina-le-syndicat-des-administrateurs-civils-interpelle-lensemble-des-acteurs-pour-la-mise-en-place-des-delegations-speciales/'}]),
    'GIN': dict(rg=1, lg=1, loc=5, text=
        'Municipal councils were elected on 31 May 2026, replacing the special delegations appointed after the councils '
        'were dissolved in March 2024, and the councils chose their mayors in July 2026. The first regional councils were '
        'chosen on 29 November 2026 by municipal councillors, not by voters directly.',
        src=[{'l': 'ISS Africa, "En Guinée, la transition s\u2019achève mais le défi de la stabilité demeure"',
              'u': 'https://issafrica.org/fr/iss-today/en-guinee-la-transition-s-acheve-mais-le-defi-de-la-stabilite-demeure'},
             {'l': 'APA News, "Guinée: premières élections des conseillers régionaux", 29 November 2026',
              'u': 'https://fr.apanews.net/news/guinee-premieres-elections-des-conseillers-regionaux-une-etape-inedite-de-la-decentralisation/'}]),
    'GNB': dict(rg=1, reg=0, lg=1, loc=0, text=
        'No local government has ever been elected: regions and sectors are run by administrators the government '
        'appoints. The military government says the first municipal elections will be held in 2027.',
        src=[{'l': 'Le Temps, "Guinea-Bissau\u2019s transition extended by two years", November 2026',
              'u': 'https://www.letemps.ch/en/world/guinea-bissau-s-transition-extended-by-two-years-after-presidential-election-is-postponed'}]),
    'MDG': dict(rg=1, reg=0, lg=1, loc=5, text=
        'Mayors and municipal councils elected in December 2024 still run most municipalities, but the transitional '
        'government has put some under special delegations it appoints, including Antananarivo after a court annulled '
        'its election in March 2026, and Toliara in September 2026. Regions are run by governors the government appoints.',
        src=[{'l': 'L\u2019Express de Madagascar, "Commune d\u2019Antananarivo: le député Ralambomanana nommé PDS", April 2026',
              'u': 'https://www.lexpress.mg/2026/04/commune-dantananarivo-le-depute.html'},
             {'l': 'AllAfrica, "Madagascar: Toliara, un nouveau PDS nommé", 8 September 2026',
              'u': 'https://fr.allafrica.com/stories/202609080355.html'}]),
    'MMR': dict(rg=1, reg=2, lg=1, loc=0, text=
        'State and region assemblies were elected in the same 2025-2026 election, alongside military appointees, and '
        'first met on 20 March 2026; each state or region is headed by a chief minister the President appoints, and in '
        'April 2026 most of the posts went to former military and police officers. Local governments are run by appointed officials.',
        src=[{'l': 'The Irrawaddy, "Ex-military, police officers fill chief minister posts in junta\u2019s new govt", 7 April 2026',
              'u': 'https://www.irrawaddy.com/news/politics/ex-military-police-officers-fill-chief-minister-posts-in-juntas-new-govt.html'},
             {'l': 'BNI, "Myanmar\u2019s third parliament to convene in March"',
              'u': 'https://www.bnionline.net/en/node/113644'}]),

    # ------------------------------------------------------------ 2. small states V-Dem does not cover
    'AND': dict(rg=0, lg=1, loc=5, text=
        'Each of the seven parishes is run by an elected local council (comú), whose leaders are chosen democratically.',
        src=[cp('Andorra 1993 (Article 79)', 'Andorra_1993')]),
    'MCO': dict(rg=0, lg=1, loc=5, text=
        'The whole country is a single commune, run by a 15-member Communal Council elected by voters, which chooses '
        'the mayor and deputies from among its members.',
        src=[cp('Monaco 1962 (rev. 2002), Articles 78-80', 'Monaco_2002')]),
    'LIE': dict(rg=0, lg=1, loc=5, text=
        'Each of the 11 municipalities elects its own council and mayor.',
        src=[cp('Liechtenstein 1921 (rev. 2020), Article 110', 'Liechtenstein_2020')]),
    'SMR': dict(rg=0, lg=1, loc=5, text=
        'Each of the nine castelli elects a Captain of the Castle and a castle council (giunta di castello).',
        src=[{'l': 'Consiglio Grande e Generale, Law of 24 September 2020 no. 158 on the Giunte di Castello',
              'u': 'https://www.consigliograndeegenerale.sm/on-line/home/documento17119867.html'}]),
    'VAT': dict(rg=0, lg=0, text=
        'There are no regional or local governments; the Governorate of Vatican City State runs the whole territory.',
        src=[]),
    'ABW': dict(rg=0, lg=0, text='There are no regional or local governments: Aruba has a single tier of government.',
        src=[{'l': 'ECLAC Gender Equality Observatory, Aruba: electoral and political system',
              'u': 'https://oig.cepal.org/en/country/electoral-political-system?q=abw'}]),
    'CUW': dict(rg=0, lg=0, text=
        'There are no regional or local governments: when Curaçao became a country in 2010, its island council became '
        'the national parliament.', src=[]),
    'SXM': dict(rg=0, lg=0, text=
        'There are no regional or local governments: when Sint Maarten became a country in 2010, its island council '
        'became the national parliament.', src=[]),
    'BRN': dict(rg=0, lg=0, text=
        'There are no elected councils. Each district is run by a district officer the government appoints; since 2015 '
        'the head of each mukim (subdistrict), the penghulu, has been chosen by a vote of its residents.',
        src=[{'l': 'Pang, "Penghulus and Ketua Kampongs: relevancy and challenges in Brunei Darussalam", AAPA 2018',
              'u': 'https://download.atlantis-press.com/article/25896112.pdf'}]),
    'BLZ': dict(rg=0, lg=1, loc=5, text=
        'City, town and village councils are elected, and so are mayors and village chairpersons. In Toledo and parts '
        'of the south, village alcaldes are recommended at local meetings and then appointed by the government.',
        src=[clgf('Belize, 2017-18', 'Belize')]),
    'TUV': dict(rg=0, lg=1, loc=5, text=
        'Each of the eight main islands has an elected council (kaupule), whose councillors choose its president.',
        src=[clgf('Tuvalu, 2017-18', 'Tuvalu')]),
    'TON': dict(rg=0, lg=1, text=
        'There are no elected local councils, but district and town officers are elected by local voters every three years.',
        src=[clgf('Tonga, 2017-18', 'Tonga')]),
    'WSM': dict(rg=0, lg=1, loc=0, text=
        'There is no elected local government. Each village is run by its council of chiefs (fono), whose members sit '
        'as heads of their families, and the council chooses the village representative.',
        src=[clgf('Samoa, 2017-18', 'Samoa')]),
    'KIR': dict(rg=0, lg=1, loc=5, text=
        'Each island and town has an elected council, and its mayor is elected directly by the island\u2019s voters.',
        src=[clgf('Kiribati, 2017-18', 'Kiribati')]),
    'NRU': dict(rg=0, lg=0, text=
        'There is no local government: the Nauru Island Council was dissolved in 1999, and the national government '
        'provides services directly.',
        src=[clgf('Nauru, 2019', 'Nauru')]),
    'NIU': dict(rg=0, lg=1, loc=5, text=
        'Each of the 14 villages elects a village council every three years, which chooses its own chair.',
        src=[{'l': 'Niue Village Councils Act 1967, PacLII', 'u': 'https://paclii.org/nu/legis/consol_act/vca1967170'}]),
    'COK': dict(rg=0, lg=1, loc=5, text=
        'Each of the outer islands has an island government with an elected mayor and councillors, alongside members '
        'appointed from the traditional leaders; the island-government law does not cover Rarotonga, the main island.',
        src=[{'l': 'Cook Islands Office of the Prime Minister, Pa Enua Governance (Island Government Act 2012-13)',
              'u': 'https://www.pmoffice.gov.ck/?p=22'}]),
    'PLW': dict(rg=1, reg=5, lg=0, text=
        'Each of the 16 states has its own constitution and elects its own governor and legislature; some states also '
        'give roles to traditional chiefs.',
        src=[cp('Palau 1981 (rev. 1992), Article XI', 'Palau_1992'),
             {'l': 'Consulate of Palau, Palau Sixteen States', 'u': 'https://palauconsulate.be/index.php/en/about/states-e'}]),
    'FSM': dict(rg=1, reg=5, lg=1, loc=5, text=
        'Each of the four states has its own constitution, elected legislature and elected governor, and municipalities '
        'are run by officials their residents elect.',
        src=[cp('Micronesia 1978 (rev. 1990), Article VII', 'Micronesia_1990'),
             {'l': 'Freedom House, Freedom in the World 2008: Micronesia', 'u': 'https://www.refworld.org/node/60615'}]),
    'MHL': dict(rg=0, lg=1, loc=5, text=
        'Each inhabited atoll or island has its own local government, and voters elect its mayor and council members.',
        src=[cp('Marshall Islands 1979 (rev. 1995), Article IX', 'Marshall_Islands_1995'),
             {'l': 'RNZ, "Low-key Marshall Islands election campaign belies vote importance", 18 November 2023',
              'u': 'https://www.rnz.co.nz/international/pacific-news/502703/low-key-marshall-islands-election-campaign-belies-vote-importance'}]),
    'VCT': dict(rg=0, lg=1, loc=0, text=
        'There is no elected local government: it was dissolved in 1973, and local authorities are run by clerks the '
        'national government appoints.',
        src=[clgf('Saint Vincent and the Grenadines, 2017-18', 'Saint_Vincent_and_the_Grenadines')]),
    'LCA': dict(rg=0, lg=1, loc=0, text=
        'There is no elected local government: local elections were suspended in 1979, and the minister for local '
        'government appoints all members of the 15 constituency councils.',
        src=[clgf('Saint Lucia, 2017-18', 'Saint_Lucia')]),
    'KNA': dict(rg=1, reg=5, lg=0, text=
        'Nevis has its own Island Assembly, with five elected members and three appointed, and a Premier; Saint Kitts '
        'has no local government.',
        src=[clgf('Saint Kitts and Nevis, 2019', 'Saint_Kitts_and_Nevis')]),
    'GRD': dict(rg=0, lg=0, text=
        'There is no local government; the constitution calls for a council for Carriacou and Petite Martinique.',
        src=[clgf('Grenada, 2019', 'Grenada')]),
    'BHS': dict(rg=0, lg=1, loc=5, text=
        'Every district outside New Providence has an elected district council, whose councillors choose a chief '
        'councillor; New Providence, where Nassau is, is run directly by the national government.',
        src=[{'l': 'UCLG GOLD, SDG localisation country profile: Bahamas, 2018',
              'u': 'https://www.gold.uclg.org/sites/default/files/2022-07/bahamas_2018.pdf'}]),
    'ATG': dict(rg=0, lg=1, loc=5, text=
        'The only local government is the Barbuda Council, nine of whose eleven members are elected by voters; Antigua '
        'has none.',
        src=[clgf('Antigua and Barbuda, 2017-18', 'Antigua_and_Barbuda')]),
    'DMA': dict(rg=0, lg=1, loc=5, text=
        'City, town and village councils are partly elected and partly nominated, and each council chooses its own '
        'mayor or chair; the Kalinago chief is elected by the Kalinago people.',
        src=[clgf('Dominica, 2017-18', 'Dominica')]),

    # ------------------------------------------------------------ 3. spot checks against national sources
    'BRB': dict(rg=0, lg=0, text=
        'There is no elected local government; the 30 constituency councils created in 2009 are appointed.',
        src=[clgf('Barbados, 2017-18', 'Barbados')]),
    'TCD': dict(rg=1, reg=5, lg=1, loc=5, text=
        'Provincial and municipal councils were elected by voters for the first time together on 29 December 2024, and '
        'each council elects its own president or mayor.',
        src=[{'l': 'Tchadinfos, "Dix choses à savoir sur les élections locales", 5 September 2024',
              'u': 'https://tchadinfos.com/2024/09/05/politique-dix-choses-a-savoir-sur-les-elections-locales/'}]),
    'TUN': dict(rg=1, reg=0, lg=1, loc=0, text=
        'The elected municipal councils were dissolved in March 2023 (Decree-Law 2023-9) and municipalities have since '
        'been run by special delegations under the Interior Ministry; no new municipal election had been held by '
        'September 2026. Regions are run by governors the President appoints.',
        src=[{'l': 'Business News, "Le ministère de l\u2019Intérieur remue ses troupes dans les communes", 25 September 2026',
              'u': 'https://businessnews.com.tn/2026/09/25/le-ministere-de-linterieur-remue-ses-troupes-dans-les-communes/1420273/'}]),
    'ZWE': dict(rg=1, reg=0, lg=1, loc=5, text=
        'Urban and rural district councillors are elected, and they elect the mayors and council chairpersons from among '
        'themselves. Provinces are run by officials the President appoints.',
        src=[{'l': 'Urban Councils Act [Chapter 29:15], section 2 (mayor elected by councillors under section 103), ZimLII',
              'u': 'https://zimlii.org/akn/zw/act/1995/24/eng@2018-01-01'}]),
    'SEN': dict(rg=1, reg=5, lg=1, loc=5, text=
        'Departmental and municipal councils are elected, and since 2022 the head of the winning list becomes the '
        'council president or mayor; the 14 regions are run by governors the President appoints.',
        src=[{'l': 'NdarInfo, "Locales 2022: les maires et présidents de conseil départemental seront élus au suffrage universel direct"',
              'u': 'https://www.ndarinfo.com/Locales-2022-les-maires-et-presidents-de-Conseil-departemental-seront-desormais-elus-au-suffrage-universel-direct_a31836.html'}]),
    'CMR': dict(rg=1, reg=0, lg=1, loc=5, text=
        'Municipal councils are elected, and each chooses its mayor. The regional councils first chosen in '
        'December 2020 were elected indirectly, not by voters.',
        src=[{'l': 'ConstitutionNet, "Cameroon holds first regional elections as step toward decentralization", 6 December 2020',
              'u': 'https://constitutionnet.org/es/news/cameroon-holds-first-regional-elections-step-toward-decentralization'}]),

    # ------------------------------------------------------------ 4. round thirty-eight: the eight left blank
    # War, no functioning government, or no local government in V-Dem's sense. Each was read from national sources.
    'HTI': dict(rg=1, reg=0, lg=1, loc=0, text=
        'No local official has been elected since 2016. Municipalities are run by municipal commissions the government '
        'appoints by decree, such as the one named for Port-au-Prince on 7 February 2026, and each department by a delegate '
        'the government appoints (Constitution, Article 85). Local elections are part of the national electoral calendar, '
        'whose first round was moved on 28 October 2026 to 18 July 2027.',
        src=[{'l': 'Le Relief Haïti, "Port-au-Prince: a new municipal commission installed to ensure transition", February 2026',
              'u': 'https://www.lereliefhaiti.com/en/articles/port-au-prince-a-new-municipal-commission-installed-to-ensure-transition'},
             {'l': 'The Rio Times, "Haiti election delayed to July 2027", 28 October 2026',
              'u': 'https://www.riotimesonline.com/haiti-election-delayed-to-july-2027-2026/'}]),
    'YEM': dict(rg=1, reg=2, lg=1, loc=2, text=
        'The governorate and district councils elected in 2006 formally remain, because the local elections due in 2012 '
        'have been postponed ever since. Governors, who head those councils, are appointed by decree of the Presidential '
        'Leadership Council in the areas it holds; it named new governors for Lahj, Abyan and al-Dhalea in 2026.',
        src=[{'l': 'Sanaa Center for Strategic Studies, local governance in Yemen',
              'u': 'https://sanaacenter.org/publications/policy-research/3770'},
             {'l': 'Office of the President of the Presidential Leadership Council, "Republican decrees appoint governors for Lahj, Abyan, and Al-Dhalea"',
              'u': 'https://www.presidentalalimi.net/en/news1654.html'}]),
    'SYR': dict(rg=1, reg=0, lg=1, loc=0, text=
        'No regional or local office is elected at present. Governors are appointed by presidential decree (four were '
        'replaced on 9 May 2026), and local councils are run by temporary executive offices the government appoints under '
        'the Local Administration Law (Legislative Decree 107 of 2011) until new local elections are held.',
        src=[{'l': 'Enab Baladi, "A secretary general, two ministers, and four governors: who are Syria\u2019s new appointees?", May 2026',
              'u': 'https://english.enabbaladi.net/archives/2026/05/a-secretary-general-two-ministers-and-four-governors-who-are-syrias-new-appointees/'},
             {'l': 'Enab Baladi, "al-Hasakah continues forming temporary executive offices", 1 October 2026',
              'u': 'https://english.enabbaladi.net/archives/2026/10/al-hasakah-continues-forming-temporary-executive-offices/'}]),
    'LBY': dict(rg=0, lg=1, loc=5, text=
        'Municipal councils were elected by voters in 119 municipalities between November 2024 and February 2026, and '
        'each is headed by a mayor (Law 59 of 2012). The provinces that the same law provides for have never been set up.',
        src=[{'l': 'UNDP Libya, "Promoting Elections for the People of Libya" (municipal council elections 2024\u20132026)',
              'u': 'https://www.undp.org/libya/projects/promoting-elections-people-libya-0'},
             {'l': 'Law No. 59 of 2012 concerning the local administration system, English text, DCAF',
              'u': 'https://security-legislation.ly/?p=17824'}]),
    'SDN': dict(rg=1, reg=0, lg=1, loc=0, text=
        'No regional or local office is elected. State governors are appointed by the army-led Sovereign Council (it '
        'replaced the governor of Kassala in November 2026), and, in areas the Rapid Support Forces hold, by their parallel '
        'administration, which named governors for the five Darfur states and West Kordofan on 17 November 2026.',
        src=[{'l': 'Sudan Tribune, "Burhan appoints former Bashir aide as Eastern Sudan\u2019s adviser", 11 November 2026',
              'u': 'https://sudantribune.com/article/321117'},
             {'l': 'The Rio Times, "Sudan paramilitary names 6 state governors", 18 November 2026',
              'u': 'https://www.riotimesonline.com/sudan-paramilitary-names-6-darfur-governors/'}]),
    'SGP': dict(rg=0, lg=1, loc=0, text=
        'Singapore has no elected local government. Each of its five districts has a Community Development Council '
        'whose chair, the district\u2019s mayor, is appointed by the People\u2019s Association, a government body chaired by '
        'the Prime Minister.',
        src=[{'l': 'Community Development Councils, "Swearing-in ceremony of Mayors 2020" (media release)',
              'u': 'https://www.cdc.gov.sg/files/Press%20Releases/final-media-release-mayors-swearing-in-ceremony-2020%20(1).pdf'},
             {'l': 'People\u2019s Association (Community Development Councils) Rules, Singapore Statutes Online',
              'u': 'https://sso.agc.gov.sg/SL/PAA1960-R2'}]),
    'KWT': dict(rg=1, reg=0, lg=0, text=
        'No regional or local office is elected. The six governorates are run by governors appointed by decree, and the '
        'Municipal Council, which had 10 elected and 6 appointed members, has been fully appointed (12 members, by decree) '
        'since a decree-law of 24 May 2026 ended its elections.',
        src=[{'l': 'Gulf Centre for Human Rights, "Kuwait: citizens denied right to elect representatives to Municipal Council", 29 May 2026',
              'u': 'https://www.gc4hr.org/?p=37935'},
             {'l': 'Kuwait Times, "Kuwait Cabinet OKs amendments to Municipal Law"',
              'u': 'https://kuwaittimes.com/article/43927/kuwait/kuwait-cabinet-oks-amendments-to-municipal-law/amp'}]),
    'QAT': dict(rg=1, reg=0, lg=0, text=
        'Voters elect the 29 members of the Central Municipal Council, most recently on 22 June 2023, but the council only '
        'advises the Ministry of Municipality, which runs the municipalities itself.',
        src=[{'l': 'Government Communications Office of Qatar, "Central Municipal Council"',
              'u': 'https://www.gco.gov.qa/en/about-qatar/municipal-council/'},
             {'l': 'Luciano Zaccara, "Qatar: Central Municipal Council elections 22 June 2023", Gulf Insight 80, Qatar University',
              'u': 'https://qataruniversity-prd.qu.edu.qa/siteimages/static_file/qu/research/gulf%20studies/documents/gulf%20insights%2080%20qatar%20cmc%202023%20elections%20zaccara.pdf'}]),
}
