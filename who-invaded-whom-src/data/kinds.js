/* What each account is. Only an armed move by one state or people into another's land is called an invasion; the rest are named for what they were.
   [label shown at the top of the box, title of the middle section] */
WI.kindDefs = {
  migration: ["Their spread", "What happened"], trade: ["The forced trade", "What happened"], consequence: ["The consequence", "What happened"],
  conquest: ["Conquest", "The conquests"], war: ["War", "The war"], civil: ["Civil war or break-up", "What happened"], collapse: ["Collapse", "What happened"],
  revolt: ["Revolt or war of independence", "The revolt"], colony: ["Colonisation", "The colonisation"], partition: ["Partition", "The partition"], raid: ["Raid", "The raid"],
  covert: ["Covert interventions", "The interventions"], force: ["Show of force", "What happened"], occupation: ["Occupation", "The occupation"]
};
WI.kindOf = {
  migration: "out_of_africa neolithic_farmers indo_european bantu_expansion austronesian",
  trade: "atlantic_slave_trade",
  conquest: "sargon_akkad egypt_new_kingdom assyria persia_cyrus alexander maurya qin_unification roman_expansion arab_conquests charlemagne seljuks ghurid_delhi mongol_china timur ottoman_conquest ottoman_peak aztec_expansion inca_expansion mughal_conquest russia_expansion manchu_conquest british_india us_westward russia_caucasus french_indochina japan_empire almoravids english_ireland qing_dzungar qing_mongolia sokoto_jihad mfecane_zulu parthia_rise sasanian_rise gokturks sui_tang tibetan_empire jurchen_jin delhi_deccan moscow_novgorod uzbek_timurid egypt_sudan xianbei uyghur_khaganate cortes_aztec pizarro_inca french_algeria",
  war: "punic_wars hundred_years_war thirty_years_war seven_years_war napoleon ww1 ww2_europe ww2_pacific ww2_africa iran_iraq franco_prussian great_northern_war paraguay_war korean_war six_day_war falklands han_xiongnu opium_wars anglo_afghan vietnam_wars israel_1948 peru_bolivia adal_ethiopia burma_ayutthaya yugoslav_wars congo_wars crusades reconquista oirat_tumu",
  civil: "diadochi three_kingdoms abbasid_breakup five_dynasties_song mongol_breakup china_1911 chinese_civil_war soviet_formation",
  collapse: "bronze_collapse",
  revolt: "american_revolution haiti latin_independence algerian_war kalmar_sweden ming_yuan portuguese_colonial_war afghan_persia",
  colony: "columbus_caribbean english_north_america british_australia scramble_africa spanish_philippines dutch_indies portugal_route south_africa_namibia",
  partition: "partitions_poland ottoman_partition india_partition",
  raid: "chola_srivijaya nader_shah_india",
  covert: "us_interventions", force: "perry_japan", occupation: "soviet_eastern_europe"
};
/* a recording from each period, tried in order when the account's own Wikipedia article carries none: [last year of the period, article titles] */
WI.sounds = [[-1201, ["Hurrian songs"]], [-31, ["Seikilos epitaph", "Delphic Hymns", "Hurrian songs"]], [631, ["Seikilos epitaph", "Oxyrhynchus hymn"]], [1094, ["Gregorian chant", "Adhan"]], [1345, ["Sumer is icumen in", "Cantigas de Santa Maria", "Gregorian chant"]],
  [1599, ["L'homme armé", "Greensleeves", "Pavane"]], [1755, ["Lillibullero", "Canon in D (Pachelbel)", "Greensleeves"]], [1815, ["La Marseillaise", "Yankee Doodle"]], [1869, ["Battle Hymn of the Republic", "La Marseillaise"]],
  [1913, ["The Internationale", "Rule, Britannia!"]], [1918, ["It's a Long Way to Tipperary", "Over There"]], [1938, ["The Internationale", "Brother, Can You Spare a Dime?"]], [1945, ["Lili Marleen", "Katyusha (song)", "We'll Meet Again"]],
  [1989, ["We Shall Overcome", "I Have a Dream", "Sputnik 1"]], [2026, ["We Shall Overcome", "Ode to Joy"]]];
