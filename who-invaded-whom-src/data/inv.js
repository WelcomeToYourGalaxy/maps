/* which states in the border data are the invading side of each account, where the account's own wording does not match a state's name.
   The map draws each of these states' successive outlines during the invasion as the advancing frontier. Names not in the border data are ignored. */
WI.inv = {
sargon_akkad: ["Akkadian Empire"], egypt_new_kingdom: ["New Kingdom of Egypt"], assyria: ["Neo-Assyrian Empire"], babylon_judah: ["Neo-Babylonian Empire"],
persia_cyrus: ["Achaemenid Empire"], persian_greece: ["Achaemenid Empire"], alexander: ["Macedonian Empire"], maurya: ["Maurya Empire"], qin_unification: ["Qin", "Qin Dynasty", "State of Qin"],
han_xiongnu: ["Han Dynasty"], punic_wars: ["Roman Republic"], roman_expansion: ["Roman Republic", "Roman Empire"], roman_judea: ["Roman Empire"],
arab_conquests: ["Rashidun Caliphate", "Umayyad Caliphate"], charlemagne: ["Kingdom of the Franks", "Carolingian Empire"], norman_conquest: ["Duchy of Normandy", "Norman England"],
seljuks: ["Seljuk Dynasty", "Great Seljuk Empire"], ghurid_delhi: ["Ghaznavid Empire", "Ghurid Dynasty"], mongol_china: ["Mongol Empire"], mongol_west: ["Mongol Empire", "Golden Horde"],
mongol_baghdad: ["Mongol Empire", "Ilkhanate"], mongol_song: ["Mongol Empire", "Yuan Dynasty"], timur: ["Timurid Empire"], hundred_years_war: ["Kingdom of England"],
ottoman_conquest: ["Ottoman Empire", "Ottoman Sultanate", "Ottoman Beylik"], ottoman_peak: ["Ottoman Empire"], aztec_expansion: ["Aztec Triple Alliance", "Tenochtitlan"], inca_expansion: ["Inca Empire", "Kingdom of Cusco"],
portugal_route: ["Portuguese Empire", "Kingdom of Portugal"], columbus_caribbean: ["Spanish Empire", "Kingdom of Spain"], cortes_aztec: ["Spanish Empire", "Kingdom of Spain"], pizarro_inca: ["Spanish Empire", "Kingdom of Spain"],
mughal_conquest: ["Mughal Empire"], russia_expansion: ["Tsardom of Russia", "Grand Principality of Moscow"], spanish_philippines: ["Spanish Empire"], japan_korea_1592: ["Toyotomi Japan", "Azuchi-Momoyama Japan"],
dutch_indies: ["Dutch East India Company", "Dutch East Indies"], english_north_america: ["Kingdom of England", "British Colonial Empire"], manchu_conquest: ["Qing Dynasty", "Later Jin"],
british_india: ["British East India Company", "British Raj"], british_australia: ["British Colonial Empire", "British Empire"], napoleon: ["French Empire", "First French Empire", "French Republic", "First French Republic"],
us_westward: ["United States of America"], mexican_american_war: ["United States of America"], french_algeria: ["Bourbon Kingdom of France", "Kingdom of France", "French Africa"],
russia_caucasus: ["Russian Empire"], french_indochina: ["French Indochina"], scramble_africa: ["French Africa", "British Africa", "German Africa", "Belgian Congo", "Italian Africa", "Portuguese Africa"],
spanish_american_war: ["United States of America"], japan_empire: ["Empire of Japan"], japan_china: ["Empire of Japan"], ww2_pacific: ["Empire of Japan"], italy_ethiopia: ["Kingdom of Italy", "Italian Africa"],
ww2_europe: ["Nazi Germany"], soviet_formation: ["Republics of the Soviet Union", "Union of Soviet Socialist Republics"], soviet_eastern_europe: ["Union of Soviet Socialist Republics"], winter_war: ["Union of Soviet Socialist Republics"],
israel_1948: ["State of Israel"], six_day_war: ["State of Israel"], korean_war: ["Democratic People's Republic of Korea"], china_tibet: ["People's Republic of China"], chinese_civil_war: ["Communist Party of China", "Chinese Communists", "People's Republic of China"],
turkey_cyprus: ["Republic of Turkey", "Turkish Republic of Northern Cyprus"], indonesia_east_timor: ["Republic of Indonesia"], vietnam_cambodia: ["Socialist Republic of Vietnam"], iran_iraq: ["Iraqi Republic"], gulf_war: ["Iraqi Republic"],
russia_ukraine: ["Russian Federation", "Russian-occupied territories"], almoravids: ["Almoravid Dynasty"], english_ireland: ["Norman England", "Kingdom of England"], nader_shah_india: ["Afsharid Dynasty"],
qing_dzungar: ["Qing Dynasty"], qing_mongolia: ["Qing Dynasty"], burma_ayutthaya: ["Konbaung Dynasty"], sokoto_jihad: ["Sokoto Caliphate"], mfecane_zulu: ["Zulu Kingdom", "Zululand"],
franco_prussian: ["Kingdom of Prussia", "North German Confederation", "German Empire"], diadochi: ["Seleucid Empire", "Ptolemaic Kingdom", "Antigonid Kingdom", "Kingdom of Lysimachus"], parthia_rise: ["Parthian Empire"],
three_kingdoms: ["Cao Wei", "Shu Han", "Eastern Wu", "Western Jin"], sasanian_rise: ["Sasanian Empire", "Palmyrene Empire"], hephthalites: ["Hephthalites"], gokturks: ["Göktürk Khaganate", "Western Göktürks", "Eastern Göktürks"],
sui_tang: ["Sui Dynasty", "Tang Dynasty"], tibetan_empire: ["Tibetan Empire"], abbasid_breakup: ["Saffarid Dynasty", "Samanid Empire", "Fatimid Caliphate", "Buyid Dynasty"], five_dynasties_song: ["Northern Song"],
jurchen_jin: ["Great Jin"], mongol_breakup: ["Yuan Dynasty", "Golden Horde", "Ilkhanate", "Chagatai Khanate"], delhi_deccan: ["Khalji Dynasty", "Tughlaq Dynasty"], ming_yuan: ["Ming Dynasty"],
moscow_novgorod: ["Grand Principality of Moscow"], uzbek_timurid: ["Shaybanids"], afghan_persia: ["Hotaki Dynasty"], egypt_sudan: ["Muhammad Ali Dynasty", "Khedivate of Egypt"],
peru_bolivia: ["Peru-Bolivian Confederation"], xianbei: ["Xianbei"], uyghur_khaganate: ["Uyghur Khaganate"], oirat_tumu: ["Four Oirats"], kalmar_sweden: ["Kingdom of Sweden"],
great_northern_war: ["Tsardom of Russia", "Russian Empire"], partitions_poland: ["Russian Empire", "Kingdom of Prussia", "Habsburg Monarchy"], alaska_purchase: ["United States of America"],
thirty_years_war: ["Swedish Empire", "Kingdom of Sweden"], seven_years_war: ["Kingdom of Great Britain", "Kingdom of Prussia"], vikings: ["Viking settlements"], anglo_saxons: ["Anglo-Saxon England"]
};

/* round thirteen: 21 more accounts given the states whose outlines move with them (names as the border data spells them) */
Object.assign(WI.inv, {
  songhai_fall: ["Saadi Sultanate"], ww1: ["German Empire", "Austria-Hungary"], ottoman_partition: ["Kingdom of Greece"], yugoslav_wars: ["Serbia-Montenegro", "Republic of Croatia"],
  chola_srivijaya: ["Chola Empire"], adal_ethiopia: ["Adal Sultanate"], anglo_afghan: ["British East India Company", "British Raj"], paraguay_war: ["Paraguay", "Empire of Brazil", "Argentine Republic"],
  ww2_africa: ["Italian Africa"], crusades: ["Kingdom of Jerusalem", "County of Edessa", "Principality of Antioch", "County of Tripoli"],
  reconquista: ["Kingdom of Castile", "Crown of Castile", "Kingdom of Portugal", "Crown of Aragon"],
  huns_goths: ["Hunnic Empire", "Visigoths", "Visigothic Kingdom", "Vandals", "Vandal Kingdom", "Ostrogoths", "Kingdom of the Franks"],
  india_partition: ["Islamic Republic of Pakistan", "Republic of India"], suez_1956: ["State of Israel"], american_revolution: ["United States of America"],
  south_africa_namibia: ["South Africa"], vietnam_wars: ["Democratic Republic of Vietnam"], gaza_2023: ["State of Israel"], falklands: ["Argentine Republic"],
  congo_wars: ["Republic of Rwanda", "Republic of Uganda"], soviet_afghanistan: ["Union of Soviet Socialist Republics"]
});
