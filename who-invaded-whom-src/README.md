# Who Invaded Whom — source

`python3 build.py ../who_invaded_whom.html` joins these parts into the single page.

- `data/events1-4.js` — the invasions: dates, route, the one-line why, before / invasion / after, links to what each led to, and what it has to do with today.
- `data/eras.js` — the world at one moment, one writeup per period.
- `data/entities.js`, `data/people.js` — goods, diseases, faiths, languages, organisations, holidays, countries, places and people that the search can connect.
- `borders.json` — every state's outline for every stretch of years from 3400 BCE to 2024, plus the worked-out changes of land between states. Made by `build_borders.py` from Cliopatria (Seshat Global History Databank, github.com/Seshat-Global-History-Databank/cliopatria, CC BY 4.0) after `mapshaper cliopatria.geojson -filter 'Type=="POLITY"' -simplify visvalingam weighted interval=1500 keep-shapes -filter-islands min-area=120km2 -o clio_1500.geojson precision=0.01`.
- `snaps_early.json` — five pictures of the world's peoples before 3400 BCE, packed from github.com/aourednik/historical-basemaps (GPL-3.0) with `pack_borders.py`.
- `engine.html` — the basemap code shared with the other maps (copied from medical_industry.html).
- `app.js`, `style.css`, `page.html` — the map itself.

## Outside data sets (round five)

`extra.json` is made by `build_extra.py` from query results that are not kept in the repo (about 40 MB):

- Battles: DBpedia (`fetch/dbp.py`, `fetch/dbp2.py`: every `dbo:MilitaryConflict`, with coordinates, date, result, sides and parent war) and Wikidata (`fetch/q.sh` with the query in `build_extra.py`'s header: every instance of battle, Q178561, or a subclass, with coordinates). Joined on the Wikipedia article. Records with no year are left out and counted.
- Wars: the list that used to sit in `wars_militaries_weapons.html` (Wikipedia, List of wars by death toll, read 19 October 2026). That page now keeps only wars still being fought or ended since 2020.
- Pirate attacks: github.com/newzealandpaul/Maritime-Pirate-Attacks (Benden, Feng and Wang 2021, CC BY 4.0).

`build.py` puts `extra.json` in the page at `/*EXTRA*/`.

## Round six

- `places.json` (from `build_places.py`): today's countries (Natural Earth 50m outlines, simplified; who held each capital, read from the border set), and the dated records older than 2020 copied from the culprits-tiles-more files that the Wars, Militaries and Weapons map reads (attacks, nuclear explosions, units, bases, forts), plus UCDP clashes 1989 to 2019 summed by half-degree square and year.
- `data/now2.js`: the second pass of each account's "Around You Today" note. **Standard from here on:** a new account's `now` text carries about five or six concrete present-day ties (a word, a border, a holiday, a figure, a dispute still running), the combined length of the first and second pass.
- `plate.webp` (from `make_plate.py`): the Atlas basemap plate with this map's cartouche.
- Links marked `loc` (a route crossing a country, a battle inside a war, a state holding a capital) join things but are not followed as causes.

## Round seven

- `routes.json` (from `build_routes.py`): each leg of each route bent around coastlines by a least-cost path over a half-degree land and sea grid. Accounts listed in `SEA` travel by ship. It follows coasts, not roads, rivers or passes.
- `data/now3.js`: Around You Today for every person and thing. `data/events8.js`: eight more accounts.
- The search no longer explains how two things are connected (the code is kept, switched off in `pairOf`).
- Country pages now open with a written rundown assembled from the accounts and records.

### Known limits, kept on the list
- **Undated records.** About 73,000 castles and forts and most bases have no date in Wikidata or OpenStreetMap. They cannot be placed on the timeline. The forts can be switched on as an all-years layer read live from the tiles file; the bases stay on the Wars map only.
- **Armed clashes 1989 to 2019** are one circle per half-degree square per year, summed from UCDP, not single events. The single events are in a 58 MB tile file the Wars map reads.
- **Borders** come as dated outlines, so a state's land changes in steps at the dates the border set gives. A newly changed outline is traced in a bright line for a few years; there is no data for the frontier's movement between two dates.

## Round eight

- The wars-by-death-toll timeline from the Wars map is a panel above the main timeline (`buildWarTL`).
- `data/inv.js` names the invading states of each account; the map keeps each of their outlines during the invasion as a dashed, dated line (the advancing frontier, at the border set's dates).
- `data/hand.js`: `WI.hand` holds routes drawn by hand leg by leg (Alexander, Columbus's first voyage, Hannibal so far); `WI.coText` holds country histories written by hand (twelve so far). Both are to be extended batch by batch.
- Organisations listed as terrorist and dissolved before 2020 are a record layer here (category 6), taken off the present-day map.

## Round nine

- `data/kinds.js`: what each account is (conquest, war, revolt, colonisation, partition, their spread, the forced trade, the consequence…); only 30 of 150 are labelled Invasion. Also the list of period recordings tried when an account's own Wikipedia article has no audio.
- Clicking a territory opens the state's full page, which now starts with a written Before / Its history / After built from the border set.
- The wars-by-death-toll bars sit on the main timeline's own scale and are shown with a button.
- Every record layer is on by default, including the undated forts (read from the 33 MB tiles file six seconds after load).
- Hand-drawn routes: Alexander, Columbus, Hannibal, the First Crusade, Cortés. Hand-written country histories: 32.

## Round ten
- New category: 41 entries for changes that were not invasions (`data/progress.js`, kinds `progress` and `science`), with a row of their own on the timeline, a Progress tab, a map layer and an About section.
- Recordings: the fall-back table is now by region and period (`WI.sounds` in `data/progress.js`), chosen from the account's location; no title serves two periods, and places outside the six regions get none. Each recording is offered as MP3 first (Wikimedia's own transcode), then Ogg.
- Speed: the 33 MB file of undated forts is read in a worker and only once the map is zoomed to where forts show; battles and armed clashes are handed to the map a few years at a time; year filters are applied at most four times a second while playing.
- Not measurable in the build sandbox, which draws without a graphics card: playing speed was the same before and after there. Recordings and the forts file were tested against stand-in responses only.

## Round eleven
- Atlas is the default basemap again; its plate was bent onto the true coastlines (`plate-tools/`, original kept as `plate_orig.webp`).
- 370 one-line notes for route places that had none (`data/notes.js`), shown as each route reaches them and in the place-by-place list.
- Recordings: the region tables are gone. A stand-in is used only where one was picked by hand for that account, and its reason is printed under it (`WI.sndPick`).
- Country pages: "Play its history on the map" plays the linked accounts in order.
- Territory steps are laid out like the place-by-place list; single-battle entries no longer carry the connected-entries block.
- See HANDOFF.md.

## Round twelve
- **Speed.** Measured this time by counting what the map is asked to do while it plays (tests/perf.js) and by profiling the page and its worker (tests/wprof.js). Before: three `setData` calls on every frame for the moving routes and their labels, two `setFilter` calls on every change of year, and a clock that fell behind whenever a frame took over a tenth of a second. Now: routes are redrawn about 15 times a second and their labels 4 times; every `setData` and `setFilter` goes through `put()` and `filt()`, which do nothing when the data or filter is unchanged; earlier routes and dots are filtered by id, so the filter only changes when a route joins or leaves; the 22,000 dated records are re-filtered only when one appears or drops out, at most about once a second; the clock follows real time down to about four frames a second; and if frames stay slow while playing, the map is drawn at a lower resolution until paused (`pacer()`). Still not measured on a real graphics card.
- **Undated forts.** `build_forts.py` packs the 72,661 castles and forts with no date into `forts_undated.json` (4.9 MB in place of the 33 MB file), each with one of 40 spans of years set by its type (rules at the top of the script, written from general knowledge, unsourced). The map shows each only inside its span. Nothing dated or undated is drawn before 3000 BCE.
- **Recordings.** `data/sounds.js` (`WI.snd`) names an exact file for each entry that has one, with what it is and why it belongs. The map no longer looks for audio in an entry's own article (those were mostly spoken readings of the article or pronunciation clips) and has no stand-ins by region or period. 13 entries have a recording. `WI.sndPick` in data/notes.js is no longer read.
- **Turning points.** The category once called Progress and Discovery is now "Turning points other than invasions" everywhere; its boxes no longer carry the connected-entries block or the draw-links button. The timeline has a titled row for the turning points and a titled row for the wars.
- **Around You Today** for the 41 turning points rewritten at full length (`data/now4.js`).
- **Countries.** 12 more written histories (`data/hand2.js`: Bangladesh, DR Congo, Thailand, Tanzania, Myanmar, Kenya, Colombia, Algeria, Sudan, Morocco, Peru, Uzbekistan), longer than the first 32 and covering belief, language, government and daily life as well as wars. An account is now tied to a country when its drawn route passes through it or its title or sides name it, not only when a named stop lies inside. "Play its history on the map" plays those accounts, then the listed wars fought on its soil that no account covers, then its remaining battles grouped by period, in date order, with the country's page left open beside the map.
- `tests/` holds the scripts used this round (they expect the built page served on localhost:8765).

## Round thirteen
- **Timeline and map in step.** `setYear(y, keep, soft)`: while playing, a new year is taken up only when the map has finished drawing the last one (`isSourceLoaded` on the borders and records), and the clock in `frame()` waits rather than running ahead. The year label, the cursor and every layer now change together, so at 4× and 8× the timeline cannot outrun the map; a slow machine plays slower instead of showing the wrong year.
- The three lists inside an account (place by place, territory step by step, battles) are drop-downs, closed until clicked.
- "All of history" and "Major events, one by one" both switch to the flat map, go back to the start and begin playing. Country and state playback also use the flat map.
- The category is named **Progressions and discoveries** (the user's wording; replaces "Turning points other than invasions").
- **State playthroughs.** Every state opened from the map has "Play its history on the map" (`stPlay`): the accounts that name it, and one stop per period it lived through, in which the years run, its outline changes on the map, and the note lists its largest gains and losses.
- 21 more accounts have invading states (`data/inv.js`), so their frontiers are drawn; 22 still have none (mostly migrations and overseas wars where no outline moves).
- 10 more country histories (`data/hand3.js`: Malaysia, Ghana, Angola, Mozambique, Yemen, Nepal, Venezuela, Sri Lanka, Syria, Chile). 54 of 239.

## Round fourteen
- 18 more country histories (`data/hand4.js`: Uganda, North Korea, Taiwan, Cambodia, Kazakhstan, Romania, Netherlands, Greece, Portugal, Cuba, Haiti, Rwanda, Zimbabwe, Somalia, Mali, Senegal, Lebanon, Guatemala). 72 of 239.
- Six of the first 32 rewritten at full length (`data/hand5.js`, loaded after hand.js so it replaces them: United States, China, India, Russia, United Kingdom, France). 26 of the first 32 are still the short versions.
- The First World War account has two recordings made during the war (`data/sounds.js`); 14 entries now carry one.

## Round fifteen
- **Full resolution always.** The drop in drawing resolution while playing (`pacer()`, round twelve) is removed; it made the map look worse. Lag is reduced in three other ways that leave the picture alone:
  - `maplibregl.setWorkerCount` in page.html: Chrome starts the map library with one background thread, so borders, records and routes queued behind each other. It now gets two to four, by processor count.
  - Borders are sent as differences (`updateData`, add and remove by id) when only some outlines change between ticks; the whole set is sent only after a jump or a basemap change. Checked: after playing, the outlines the map holds equal the full set for that year.
  - The timeline cursor moves by CSS transform, so the browser no longer lays out the 2,000-item timeline at every tick.
- 16 more country histories (`data/hand6.js`: Ireland, Sweden, Hungary, Serbia, Belgium, Libya, Tunisia, Cameroon, Côte d'Ivoire, Madagascar, Bolivia, Ecuador, New Zealand, Mongolia, Armenia, Georgia). 88 of 239.
- Six more of the first 32 rewritten at full length (`data/hand7.js`: Germany, Japan, Brazil, Mexico, Egypt, Iran). 20 of the first 32 are still short.
- Gap found: the map has no account of the war the United States and Israel began against Iran on 28 February 2026; the Gaza and Lebanon material also stops before it.

## Round sixteen
- **New account: the war on Iran from 28 February 2026** (`data/events9.js`, id `iran_war_2026`). It postdates what the drafting model knew, so it was written from a reading of Wikipedia's "2026 Iran war" on 30 November 2026 and news reports, and says so in its text. Figures are that article's. It was unfinished business when written and will date. The latest period text in eras.js mentions it. The Gaza account and the today-map have not been updated for it.
- An account can now be marked `air: true` (its lines join places struck and are not ground routes, so countries under them are not tied to it) and can list countries by code in `co`.
- 12 more country histories and four early ones rewritten (`data/hand8.js`: Austria, Switzerland, Czechia, Denmark, Norway, Finland, Bulgaria, Jordan, Singapore, Zambia, Papua New Guinea, Dominican Republic; rewritten: Turkey, Spain, Italy, Poland). 100 of 239 have a history; 16 of the first 32 are still short.

## Round seventeen
- The Gaza account's closing section was brought up to 30 November 2026 from that week's news reports (Board of Peace, the international force, the health ministry's count), and says so.
- 14 more country histories and four early ones rewritten (`data/hand9.js`: Burkina Faso, Niger, Chad, South Sudan, Eritrea, Liberia, Sierra Leone, El Salvador, Honduras, Nicaragua, Panama, Paraguay, Uruguay, Laos; rewritten: South Korea, Vietnam, Indonesia, Philippines). 114 of 239 have a history; 12 of the first 32 are still short (UKR IRQ ISR AFG PAK ETH SAU NGA ZAF CAN AUS ARG).

## Round eighteen
- 12 more country histories and six early ones rewritten (`data/hand10.js`: Croatia, Bosnia and Herzegovina, Albania, Belarus, Azerbaijan, United Arab Emirates, Oman, Jamaica, Costa Rica, Botswana, Namibia, Guinea; rewritten: Canada, Australia, Argentina, South Africa, Nigeria, Ethiopia). 126 of 239 have a history; six of the first 32 are still short (UKR IRQ ISR AFG PAK SAU).

## Round nineteen
- The last six short country histories rewritten at full length (`data/hand11.js`: Ukraine, Iraq, Israel, Afghanistan, Pakistan, Saudi Arabia). Their sentences on 2026 (Ukraine talks in Abu Dhabi, Iraq's new government, the Israeli election of 27 October, the Pakistan–Afghanistan fighting, strikes on Saudi Arabia) were taken from news reports and reference articles read on 30 November 2026; the rest is from model knowledge. All 126 country histories are now full-length; 113 countries have none.
- HANDOFF.md rewritten for a new chat: how to work on the map, the standing rules gathered over nineteen rounds, the state of each part, and what is outstanding.

## Round twenty
- 16 more country histories (`data/hand12.js`: Slovakia, Slovenia, Lithuania, Latvia, Estonia, Moldova, North Macedonia, Kosovo, Cyprus, Iceland, Kyrgyzstan, Tajikistan, Turkmenistan, Kuwait, Qatar, Bahrain). 142 of 239 have a history; 97 have none.
- Written from model knowledge and not checked against sources, except the sentences on 2026, which were taken from news reports and reference pages read on 30 November 2026: the governments and elections of Slovakia, Slovenia, Lithuania, Latvia, Estonia, Kosovo and Cyprus; Moldova's and North Macedonia's talks with the European Union; Iceland's referendum of 29 August; the Kyrgyz election set for January 2027; and the Iranian strikes on Kuwait, Qatar and Bahrain.
- Hungary's history (`data/hand6.js`) said Viktor Orbán was still prime minister. It now records his defeat in the election of 12 April 2026. Other histories written before round nineteen have not been re-read for sentences about the present that have since dated.

## Round twenty-one
- **23 more Progressions and discoveries** (`data/progress2.js`), 64 in all: written law, examinations for office, the magnetic compass, the university, the mechanical clock, banks and double-entry bookkeeping, longitude at sea, school for every child, photography, surgery without pain, clean water and sewers, cheap steel, the eight-hour day and the trade union, refrigeration, X-rays and radioactivity, moving pictures and television, plastics, the assembly line, social insurance and the welfare state, the transistor and the chip, the shipping container, smallpox wiped out, genomes read and edited. Each has its Around You Today at full length (five or six present-day ties, the weightiest first) and links to the accounts it fed or grew out of. Gunpowder, paper and printing, the alphabet, the horse and the stock market were left out because they are already entries under Things.
- All 23 are from model knowledge and unchecked. Their reference article titles could not be confirmed: Wikipedia refused the sandbox's requests twice this round. If a box shows no picture, its title (`w`) is the first thing to check.
- 12 more country histories (`data/hand13.js`: Benin, Togo, Gabon, Republic of the Congo, Central African Republic, Burundi, Malawi, Lesotho, Eswatini, Mauritania, The Gambia, Guinea-Bissau). 154 of 239 have a history; 85 have none. Their sentences on 2026 were taken from news reports read on 30 November 2026; the rest is from model knowledge. The Gambian and Guinea-Bissau elections of 5 and 6 December 2026 had not been held when the text was written, and both pages will need their last sentence replaced.
- Round twenty, held back for a day because the push was refused, went out at the start of this round.

## Round twenty-two
- 14 more country histories (`data/hand14.js`: Equatorial Guinea, Djibouti, Trinidad and Tobago, Guyana, Suriname, Fiji, Timor-Leste, Brunei, Bhutan, Maldives, Montenegro, Luxembourg, Malta, Mauritius). 168 of 239 have a history; 71 have none. Sentences on 2026 were taken from news reports and official pages read on 30 November 2026, except for Brunei and Bhutan, which were not looked up and say so in their text. Guyana's page says a World Court ruling on the border with Venezuela was expected between November 2026 and January 2027, and Fiji's that a referendum was announced for 9 December 2026 and an election is due by 6 February 2027; each will need its last sentence replaced.
- **Terse passages, first batch** (`data/revise1.js`, loaded after the event files): the twelve shortest accounts rewritten at about twice the length, keeping what they said and adding who the people were, why one step led to the next, and the tie to the accounts before and after. They are the Aztec and Inca expansions, the Anglo-Saxon settlement, the Falklands, Nader Shah, the Chola raid, the Seljuks, the Ghurid conquest, Cyrus, Babylon and Judah, Charlemagne and the Seven Years' War. From model knowledge, unchecked. 138 accounts have not had this pass (Ukraine was done earlier).
- **Frontiers.** The 23 accounts with no invading state were looked at again. None was given one: they are migrations, a plague, a trade, independence wars and wars fought overseas in which no state's outline on the map advances, so there is no frontier to draw. This item is closed unless the border set changes.
- Not done this round: hand-drawn routes, recordings, the source check. Wikipedia again refused the sandbox's requests, so the 23 reference titles from round twenty-one are still unconfirmed.

## Round twenty-three
- 14 more country histories (`data/hand15.js`: Palestine, Hong Kong, Puerto Rico, Somaliland, Western Sahara, Comoros, Solomon Islands, Cabo Verde, Belize, Bahamas, Barbados, Vanuatu, Samoa, São Tomé and Príncipe). 182 of 239 have a history; 57 have none. From model knowledge, unchecked. Sentences on 2026 were taken from news reports and official pages read on 30 November 2026. Three of them rest on thin ground: the end of the United Nations mission in Western Sahara comes from a single report and the page says "it was reported"; the result of São Tomé's parliamentary election of 27 September 2026 was not found, so the page gives only the date; and reports differ on the 2027 date of the postponed Palestinian election, so the page gives only the year. Belize's page ends on World Court hearings set for February and March 2027.
- **Terse passages, second batch** (`data/revise2.js`, loaded after revise1): fourteen more accounts rewritten at about twice the length: the Türks, the Austronesian voyages, the Mongol conquest of Song China, the Mughal conquest, Japan's invasion of Korea in 1592, Japan's empire to 1910, the Mongols in Russia and Europe, the Black Death, French Indochina, the Anglo-Afghan wars, the fall of Songhai, the Tibetan empire, Cyprus in 1974 and the Mauryas. From model knowledge, unchecked; army sizes and death tolls before 1800 are the figures usually quoted. 27 of 151 accounts have now had this pass.
- Population figures in the new country texts were brought into line with the figure the page prints in its heading.
- Not done this round: the dated endings from rounds twenty-one and twenty-two, hand-drawn routes, recordings, the source check, the 23 unconfirmed reference titles.

## Round twenty-four
Asked for by the user on 30 November 2026.
- **Border changes have their own words.** Each of the 6,354 changes in the border set now carries a line made from what the set records: which state lost the land, which gained it, whether that was most or the last of the loser's land, and whether the gainer is new to the map ("Part of X passes to Y", "Last of X passes to Y", "X replaced by Y", "Y appears, on land of X"). The line is the label beside the ring on the map (now at every zoom; far out, only changes of about 60,000 km² and more are named, in a second layer `wi-mv-lab0`), the heading of the pop-up, and the rows under "Land Changing Hands". The sentence on hover and in the pop-up rounds the area to two figures and, where one fits within about an eighth, compares it with a present-day country (`SIZES` in app.js, areas from general knowledge). These words are generated, not written by hand, and repeat the border set's mistakes (for example a 1805 line that has French Louisiana passing to the Portuguese Empire).
- **Timeline.** Progressions and discoveries get as many rows as it takes for none to overlap (eight at present, up to twelve); the wars rows move down and the strip is taller. While "Major events, one by one" is on, the strip shows only the 151 accounts, each bar with its name (`.mlanes`), and goes back to the full strip in "All of history". The wars button reads "Expand the deadliest wars on this timeline".
- **Speed.** What was "4× faster" is now "Normal speed" (the menu's values are 1, 2, 4, 8, 16, 32 with 4 selected). New button **Even pace**: the years run at a rate set by how much is changing (border changes 1, start of an account 3, start of a war 1, a battle a quarter, averaged over 25 years either side), scaled so that the run from the first states to today takes the same time as before. Measured rates at the base speed, years a second, even against set: 3000 BCE 116 against 40; 300 BCE 12 against 14; 1000 CE 7 against 10; 1260 3.5 against 10; 1810 1.0 against 2; 1942 1.0 against 1.2; 2010 2.3 against 1.2. So early history runs faster and 1000 to 1950 slower, but the years after 1950 run faster, not slower, because the border set records few changes there.
- "Show it on the map" in the war and battle boxes is now under the title, above the picture.
- 14 more country histories (`data/hand16.js`: Macao, Northern Cyprus, New Caledonia, French Polynesia, Saint Lucia, Guam, Curaçao, Kiribati, Micronesia, Grenada, Saint Vincent and the Grenadines, Jersey, United States Virgin Islands, Aruba). 196 of 239; 43 have none. From model knowledge, unchecked. Sentences on 2026 for Macao, Northern Cyprus, New Caledonia, French Polynesia, Guam and the Virgin Islands were read on 30 November 2026; New Caledonia's (the National Assembly voting the bill down) rests on one report and says so. The other eight were not looked up for 2026 and stop at mid-2026 knowledge.
- New test `tests/t8.js` (speed default, button text, no overlapping progressions, major-only strip, even-pace rates, button position, pop-up text). t1 now measures the timeline labels by their inner span.
- Not done this round: terse-passage batch three, dated endings, hand-drawn routes, recordings, the source check.

## Round twenty-five
- **Terse passages, third batch** (`data/revise3.js`, loaded after revise2): fourteen more accounts rewritten at about twice the length: the Sasanians, the Qing in Mongolia, the Hephthalites, the Peru-Bolivian Confederation, the Christian conquest of Muslim Spain, Sargon, Rome and Judea, France in Algeria, Assyria, the founding of the Ming, the Sui and Tang, the Uyghurs, Sweden and the Kalmar Union, and Spain in the Philippines. From model knowledge, unchecked. Where one ancient writer is behind a figure (Josephus, Cassius Dio, Procopius, a king's own inscription) the text names him. 41 of 151 accounts have had this pass.
- 14 more country histories (`data/hand17.js`: Tonga, Seychelles, Antigua and Barbuda, Isle of Man, Andorra, Dominica, Cayman Islands, Bermuda, Guernsey, Marshall Islands, Northern Mariana Islands, Greenland, American Samoa, Saint Kitts and Nevis). 210 of 239; 29 have none. From model knowledge, unchecked. Sentences on late 2025 and 2026 for Tonga, Seychelles, the Isle of Man, the Marshall Islands, the Northern Marianas and Greenland were read on 30 November 2026. The winner of the Northern Marianas' run-off of 20 November 2026 was not found; the page says only that it was held. The other eight were not looked up for 2026.
- Not done this round: dated endings (the first of them, The Gambia's election, is on 5 December), hand-drawn routes, recordings, the source check.

## Round twenty-six
- **The last 29 country histories** (`data/hand18.js`: Faeroe Islands, Sint Maarten, Monaco, Turks and Caicos Islands, Liechtenstein, Saint-Martin, San Marino, British Virgin Islands, Åland, Palau, Cook Islands, Anguilla, Nauru, Tuvalu, Wallis and Futuna; `data/hand19.js`: Saint-Barthélemy, Saint Pierre and Miquelon, Montserrat, Saint Helena, Antarctica, Falkland Islands, British Indian Ocean Territory, Norfolk Island, Niue, Vatican, French Southern and Antarctic Lands, Pitcairn, South Georgia, Heard and McDonald Islands). All 239 now have one. From model knowledge, unchecked. Read on 30 November 2026 and so marked in the files: the Faeroese election of 26 March 2026 and the new government (the government's own page), the Cook Islands election of 12 August, Niue's of 2 May, the agreement San Marino and Andorra signed with the European Union on 19 October, Tuvalu's visa ballots, and the stalled treaty on the Chagos Islands. The other 21 were not looked up for 2026.
- **Dated endings replaced** from reports read on 30 November 2026: São Tomé (the MLSTP won 24 of 55 seats on 27 September, the ADI 23; the prime minister was reappointed in November); Western Sahara (several reports now agree that the Security Council passed neither of two texts on 30 October and the mission's mandate lapsed); New Caledonia (the French government's own site confirms the Assembly's rejection on 2 April by 190 to 107; local elections were held on 28 June); Palestine (both elections set by decree for 11 September 2027); the Northern Marianas (run-off count: Torres 6,352, Attao 5,609, from a reference page that still showed the winner as to be declared); Andorra (agreement signed). Guyana's page now says no ruling had been given by 30 November.
- Not replaced because the events have not happened: The Gambia (5 December), Guinea-Bissau (6 December), Fiji (9 December), Belize (2027).
- Things in the new texts that rest on memory of late 2025 and deserve a check first: Monaco's prince declining to sign an abortion bill; the Amsterdam Island fire of January 2025; bird flu on Heard Island; Nauru's 2025 agreement with Australia; Norfolk Island's promised new assembly.
- Not done this round: terse-passage batch four, hand-drawn routes, recordings, the source check.

## Round twenty-seven
- **Terse passages, fourth batch** (`data/revise4.js`, loaded after revise3): fourteen more accounts rewritten at about three times the length: Italy in Ethiopia, the Xianbei, the Hundred Years' War, Russia in the Caucasus and Central Asia, the Alaska purchase, Pizarro and the Inca, Persia's invasions of Greece, the Qing and the Dzungars, the break-up of the Abbasid caliphate, the Han wars on the Xiongnu, the Sokoto jihad, the Afghans in Persia, Alexander, and Timur. Each keeps what it said and adds who the people were, why one step led to the next, and the tie to the accounts before and after it on the map. From model knowledge, unchecked. Where one writer is behind a figure (Herodotus for Marathon and Xerxes's army, the Qing scholar for the Dzungar dead, Timur's chroniclers for the towers of heads) the text says so. 55 of 151 accounts have had this pass.
- Not done this round: hand-drawn routes, recordings, the source check. The dated endings for The Gambia, Guinea-Bissau and Fiji wait on votes of 5, 6 and 9 December.

## Round twenty-eight
- **Terse passages, fifth batch** (`data/revise5.js`, loaded after revise4): fourteen more accounts rewritten at about three times the length: Adal and Ethiopia, the rise of Parthia, Delhi in the Deccan, the Qin unification, the Norman conquest, the Five Dynasties and the Song, the Paraguayan War, the Ottoman conquest to 1453, Rome from Caesar to Trajan, Perry in Japan, Alexander's successors, Burma's sack of Ayutthaya, the Ottomans at their height, and Egypt's New Kingdom. From model knowledge, unchecked. Where a figure rests on one writer or one side (Sima Qian for the Qin, Caesar for the dead of Gaul, the monk Orderic for the north of England, the court poet for Malik Kafur's plunder) the text says so. 69 of 151 accounts have had this pass.
- Not done this round: hand-drawn routes, recordings, the source check. The dated endings for The Gambia, Guinea-Bissau and Fiji wait on votes of 5, 6 and 9 December.

## Round twenty-nine
- **State boxes no longer list border figures as history.** The user's example was the Parthian Empire, whose "Its history" was a run of "In 164 BCE it took about 1,242,609 km² from Seleucid Empire" sentences. `stStory` in app.js now does one of two things. If the state has an entry in `WI.sthist` (new file `data/states1.js`, keyed by the state's exact name in the border set, loaded last in build.py), the box shows that written history under Before / Its history / After. If not, the box shows the opening paragraph of the state's Wikipedia article, fetched live and credited (`wikiLead`), and under "Its borders" a two-sentence summary of whom it grew against and whom it lost land to, with years and no km² figures (`stArc`). The full lists of gains and losses with sizes are still below, under "Land It Gained" and "Land It Lost".
- **Written state histories, first batch: 37 texts for 38 names** (the British Empire text also serves the set's "British Colonial Empire"): Parthian, Sasanian, Achaemenid, Macedonian, Seleucid, Ptolemaic, Carthage, Roman Republic, Roman Empire, Western Roman, Eastern Roman, Byzantine, Franks, Holy Roman Empire, France, England, British Empire, Spanish Empire, Portuguese Empire, Habsburg Monarchy, Ottoman, Umayyad, Abbasid, Great Seljuk, Mongol, Golden Horde, Timurid, Safavid, Mughal, Han, Tang, Ming, Qing, Tsardom of Russia, Russian Empire, Soviet Union, United States, Empire of Japan. About 290 words each. Written from model knowledge, not checked against sources; the box says so.
- **State playback stops** use the same summary (`stArc`) in place of the three largest km² changes.
- New test `tests/t9.js`: opens all 1,551 state boxes and builds every playback list, checks that written states show their text, that unwritten ones show the Wikipedia opening (mocked), and that no "it took about N km²" sentence remains.
- Not tested: the live Wikipedia fetch from a real browser (the test stands in a fake reply; the same address already serves the pictures). Wikipedia openings are quoted as they stand, so their wording is not the map's plain style, and a few of the set's reference titles may point at the wrong article.
- Still to do for states: 1,513 of 1,551 have no written history. To find the next batch, rank states by size, years and number of border changes and skip the names already in states1.js; put them in `data/states2.js` as `Object.assign(WI.sthist, {...})` and add it to build.py after states1.js.
- Not done this round: terse-passage batch six, hand-drawn routes, recordings, the source check. The dated endings for The Gambia, Guinea-Bissau and Fiji wait on votes of 5, 6 and 9 December.

## Round thirty
- **Written state histories, second batch** (`data/states2.js`, loaded after states1): 31 texts for 32 names (the Kingdom of Sweden text also serves the set's "Swedish Empire"): Greek City-States, Kingdom of Spain, Hungary, Sweden, Armenia, Kazakh Khanate, Venice, Kingdom of Portugal, British East India Company, British Raj, Polish-Lithuanian Commonwealth, Kingdom of Poland, Tibet, Tibetan Empire, Qajar, First Bulgarian Empire, Babylonia, Neo-Assyrian Empire, Dutch East Indies, Grand Principality of Moscow, Kievan Rus', Ayutthaya, Khmer, Fatimid, Mamluk, Almohad, German Empire, Prussia, Papal States, Chola, Republic of China. About 300 words each. 70 of 1,551 state names now have a written history.
- Written from model knowledge, not checked against sources. One present-day figure was looked up: twelve states recognised the Republic of China in reports of May and August 2026. The sentences about the present in Tibet (the Dalai Lama's succession), Sweden (NATO, March 2024), Spain and Taiwan rest on memory up to mid-2026 and were not looked up.
- `tests/t9.js` now checks the Wikipedia opening on two states that have no written history (Kingdom of Georgia, Swiss Confederation).
- Not done this round: terse-passage batch six, hand-drawn routes, recordings, the source check. The dated endings for The Gambia, Guinea-Bissau and Fiji wait on votes of 5, 6 and 9 December.

## Round thirty-one
- **Written state histories, third batch** (`data/states3.js`, loaded after states2): 30 states: Holy Roman Empire Minor States, British Africa, French Africa, Crown of Aragon, Crown of Castile, West Franks, Toungoo, Old Kingdom of Norway, Bohemia, Almoravids, Viking settlements, Northern Yuan, Visigoths, Denmark-Norway, Genoa, Elam, Second Bulgarian Empire, Georgia, Lithuania, Xiongnu, Goguryeo, Austrian Empire, Zhou, Chu, Western Jin, Swiss Confederation, Ilkhanate, Dzungar Khanate, Ghaznavids, Gupta. About 300 words each. 100 of 1,551 state names now have a written history.
- Written from model knowledge, not checked against sources; nothing was looked up this round. Sentences about the present (the CFA franc and the expulsion of French troops from the Sahel in 2022 and 2023, Switzerland, Greenland and the Faeroes) rest on memory up to mid-2026.
- Four of the names are the border set's own groupings, and each text says what the name covers.
- `tests/t9.js`: the wait after opening a box was 0.7 s and once missed the Wikipedia opening on a loaded machine; now 1.8 s. The unwritten states it checks are Kingdom of Mercia and Pala Empire.
- Not done this round: terse-passage batch six, hand-drawn routes, recordings, the source check. The dated endings for The Gambia, Guinea-Bissau and Fiji wait on votes of 5, 6 and 9 December.

## Round thirty-two
Seven things the user asked for.
- **Even pace hover box.** Hovering (or focusing) the Even pace button shows a short explanation in the page's own tooltip box above the button; the slow browser `title` was removed.
- **Hide the timeline while a box is open.** The "Hide the timeline" button is now the first button on the left of the bar, clear of the box on the right; hiding does not close the box.
- **One list of a state's land changes.** "Land It Gained" and "Land It Lost" are replaced by "Land Gained and Lost, in Order": every change (no longer the 14 largest), by year, gains and losses told apart by wording and a muted green or red-brown, each with a line of how or why. The list scrolls inside the box. Clicking a row goes to the year and place and opens the change's box.
- **Pause stops at once.** In "Major events, one by one" the route used to finish drawing after Pause. The pause button and the spacebar now freeze it mid-bar (`A.run`); Play resumes from the same point. An account opened by itself still draws without Play.
- **Play from the start returns to the whole world.** The start button now calls `wholeWorld()` and scrolls the timeline to its left end, so it no longer plays at whatever close zoom the map was left at.
- **How or why each border change happened** (`mvWhy` in app.js; shown in every change's box and in the state list). In order: a hand-written note (`data/moves1.js`, `WI.mvwhy`, keyed "year|gainer|loser"; 74 entries covering the 75 largest changes by area, many of which are renamings in the border set and say so); else an account that names one of the two states in those years (2,857 changes); else a listed war that names one (288); else an account whose route passes the place (1,404); else battles within 450 km in the years before (598); else a plain statement that nothing on the map explains it (1,132). Each kind is labelled in the box with how far to trust it. Only the 75 hand-written ones are real explanations; the automatic matches point to where an explanation may be and can be wrong. The hand notes are from model knowledge, unchecked.
- **The one-by-one run no longer leaps ahead.** "Seafarers from Taiwan" runs from 3000 BCE to 1280 CE and used to carry the clock to 1280 before the run went back to Sargon. In the one-by-one run (not when an account is opened by itself), an account that goes on more than 400 years past the start of the next one now holds the clock at the next one's start (`A.cap`), and its note says so. Held: the steppe herders, the seafarers from Taiwan, the Bantu expansion, and any later account of that kind.
- New test `tests/t10.js` covers all seven. t1, t2, t4, t6, t7, t8, t9 pass.
- Not tested on a real browser or a touch screen: the hover box (touch has no hover; focus shows it). 
- Not done this round: more state histories (100 of 1,551), terse-passage batch six, routes, recordings, the source check.

## Round thirty-three
- **How or why each border change happened, second batch** (`data/moves2.js`, loaded after moves1): 110 more hand-written notes, for the next largest changes by area. 185 of 6,354 changes now have one. Those 185 are 53 per cent of all the land that changes hands in the border set, because the changes are very uneven in size: the largest 806 make up 80 per cent and the largest 1,494 make up 90 per cent.
- Written from model knowledge, not checked against sources.
- **An error found in the border data:** for 1895 to 1898 Iran (Qajar Dynasty) and the Dutch East Indies carry each other's names, which produces four false changes of over a million km² each. The notes on those four say so. The map still draws the wrong names on those two territories in those years; not fixed in borders.json this round.
- Other things the notes had to explain as labelling and not events: Xinjiang drawn as Communist (1938), Soviet (1940) and Republic of China (1943); the Tümed and Blue Horde labels; "Assyrian Egypt"; the Colombian renamings, one of which the set dates to 1866 where the event was 1886.
- Counts after this round (tests/t10.js): hand 185, account names a state 2,783, war 287, account route nearby 1,398, battles nearby 595, nothing 1,106.
- Not done this round: more state histories (100 of 1,551), terse-passage batch six, routes, recordings, the source check.

## Round thirty-four
- **How or why each border change happened, third batch** (`data/moves3.js`): 112 more hand-written notes. 293 of 6,350 changes now have one, which is 61 per cent of all land that changes hands. Written from model knowledge, not checked. One note (Shunga and Kalinga, 164 BCE) says plainly that what happened is not known.
- **Terse passages, sixth batch** (`data/revise6.js`, loaded after revise5): fourteen more accounts rewritten at about three times the length (500 to 730 words each): the Uzbeks and the Timurids, the Dutch East India Company, Genghis Khan, the Vikings, the Oirats and the Ming emperor, Egypt in Sudan, the steppe herders, Indonesia in East Timor, the Jurchen, the Great Northern War, France in Mexico, the partitions of Poland, the Bronze Age collapse, the Punic Wars. 83 of 151 accounts have had the pass. From model knowledge, not checked. They point to other accounts in words, and only to accounts that exist on the map (checked against the list of ids).
- **Border data fixed** (`fix_qajar_dei.py`, run once): for 1895 to 1897 Iran (Qajar Dynasty) and the Dutch East Indies carried each other's names. The two records are swapped back in borders.json, the four false changes of land are removed (6,354 changes became 6,350), places.json's per-change country list is kept in step, and the lists of who held Tehran and Jakarta in those years are corrected. The four notes written for the false changes in moves2.js were removed.
- Tests t2, t4, t6, t10 pass after the data fix.
- Not done this round: more state histories (100 of 1,551), routes, recordings, the source check.

## Round thirty-five
- **How or why each border change happened, fourth batch** (`data/moves4.js`): 112 more hand-written notes. 405 of 6,350 changes now have one, which is 67 per cent of all land that changes hands. From model knowledge, not checked. Notes on the Deccan in the second century BCE and on the Tarim oasis states say where the record is thin.
- **Terse passages, seventh batch** (`data/revise7.js`, loaded after revise6): fourteen more accounts rewritten at about three times the length (545 to 690 words each): Russia in Kazan and Siberia, Moscow and Novgorod, the Huns and Goths, the Winter War and the Baltic states, the Almoravids, the Spanish-American War, Portugal's route round Africa, the Mongols at Baghdad, the American Revolution, Columbus and the Caribbean, Vietnam in Cambodia, the first farmers, the Bantu expansion, the Arab conquests. 97 of 151 accounts have had the pass. From model knowledge, not checked. Each reference to another account was checked against the list of accounts on the map.
- Present-day sentences in the new accounts rest on memory up to mid-2026 and were not looked up: Finland in NATO (2023), Hun Sen handing over to his son (2023), Guantánamo.
- Tests t2, t4, t10 pass.
- Not done this round: more state histories (100 of 1,551), routes, recordings, the source check.

## Round thirty-six
- **How or why each border change happened, fifth batch** (`data/moves5.js`): 112 more hand-written notes. 517 of 6,350 changes now have one, which is 72 per cent of all land that changes hands. From model knowledge, not checked. Notes on the peoples who held Bactria between 350 and 470 and on the steppe in the eleventh and fifteenth centuries say that the record is thin. Twelve changes whose meaning was unclear from the names were located by their coordinates first (the 1930 change is the Kufra oases in Libya; the 1700 change is Kokonor, now Qinghai; the 882 change is the three-year reunion of the Frankish kingdoms).
- **Terse passages, eighth batch** (`data/revise8.js`, loaded after revise7): fourteen more accounts rewritten at 620 to 700 words each: the Manchu conquest, the Opium Wars, Spanish American independence, the Six-Day War, Cortés and the Aztecs, the Iran-Iraq war, the Mexican-American War, African independence, China in Tibet, South Africa in Namibia, Britain in Australia and New Zealand, Suez, the Franco-Prussian War, the East India Company in India. 111 of 151 accounts have had the pass. From model knowledge, not checked. Each reference to another account was checked against the list of accounts on the map.
- Present-day sentences in the new accounts rest on memory up to mid-2026 and were not looked up: settlers in the West Bank and East Jerusalem, the Dalai Lama's succession, Namibia's president (2025) and Germany's 2021 offer, Australia's 2023 referendum.
- Tests t2, t4, t10 pass.
- Not done this round: more state histories (100 of 1,551), routes, recordings, the source check.

## Round thirty-seven
- **How or why each border change happened, sixth batch** (`data/moves6.js`): 112 more hand-written notes. 629 of 6,350 changes now have one, which is 75 per cent of all land that changes hands. Every change in this batch was located by its coordinates before writing (for example, "British Colonial Empire from British Africa, 1920" is Iraq becoming a mandate). From model knowledge, not checked; thin records (the Karakhanids about 850, the Western Satraps about 270, the Mongols north-east of Beijing about 1516) are flagged in the notes.
- **Terse passages, ninth batch** (`data/revise9.js`, loaded after revise8): fourteen more accounts rewritten at 600 to 800 words each: the Second World War in Africa, the Thirty Years' War, the Crusades, the Zulu kingdom and the Mfecane, Japan in Manchuria and China, England's North American colonies, the United States in Iraq, the Algerian War, the fall of the Qing, China's civil war, England in Ireland, the division of the Mongol empire, the Gulf War, the wars of the French Revolution and Napoleon. 125 of 151 accounts have had the pass. From model knowledge, not checked. Each reference to another account was checked against the list of accounts on the map.
- Tests t2, t4, t10 pass.
- Not done this round: more state histories (100 of 1,551), routes, recordings, the source check.

## Round thirty-eight
- **How or why each border change happened, seventh batch** (`data/moves7.js`): 112 more hand-written notes. 741 of 6,350 changes now have one, which is 78 per cent of all land that changes hands. Each was located by its coordinates first. From model knowledge, not checked. Labelling oddities found: Norway itself is drawn for 1046 to 1056 under "Viking settlements"; central Poland is drawn under the Soviet name until 1953; Iraq and southern Iran move between three British labels. The notes say so; the data is not changed.
- **Terse passages, tenth batch** (`data/revise10.js`, loaded after revise9): thirteen more accounts rewritten at 620 to 800 words each: the Atlantic slave trade, the Three Kingdoms, Haiti, the Soviet hold on Eastern Europe, the United Nations and the post-war order, the scramble for Africa, Portugal's colonial wars, the partition of India, the Pacific War, the United States in the West, the Soviet breakup, the Congo Wars, the Bolsheviks' civil war. 138 of 151 accounts have had the pass. From model knowledge, not checked. Each reference to another account was checked against the list of accounts on the map.
- Present-day sentences rest on memory up to mid-2026 and were not looked up: the India-Pakistan strikes of 2025, Goma and the Washington agreement of 2025, the count of recognised Native nations.
- Tests t2, t4, t10 pass.
- Not done this round: more state histories (100 of 1,551), routes, recordings, the source check.

## Round thirty-nine

- **Accounts:** the pass for passages too terse to follow is finished. `data/revise11.js` rewrites the last thirteen (out_of_africa, ww1, ottoman_partition, ww2_europe, israel_1948, korean_war, vietnam_wars, us_interventions, soviet_afghanistan, us_afghanistan, yugoslav_wars, chola_srivijaya, inca_expansion) at about 650 to 760 words each. All 151 accounts have now had it. Written from model knowledge and not checked against sources; death tolls are the usual estimates. The sentences about the present (the Taliban government and Russia's recognition of it in 2025, Kosovo's recognition, Bosnia under Dayton) rest on memory up to mid-2026 and were not looked up.
- **How and why per border change:** `data/moves8.js` adds 112 notes (675 BCE to 1991), bringing the hand-written total to 853 of 6,350, which is 81 per cent of all land that changes hands. Every key was checked against the border set; none is duplicated. Also from model knowledge, unchecked.
- Both files were added to the list in `build.py` (revise11 after revise10, moves8 after moves7).
- Tests t2, t4, t6, t9 and t10 pass in headless Chromium. Not tested on a real browser or a touch screen.

## Round forty

- **How and why per border change:** `data/moves9.js` adds 112 notes (326 BCE to 1992). 965 of 6,350 changes are now hand-written, 83 per cent of all land that changes hands. Keys checked against the border set, no duplicates. From model knowledge, unchecked. Where the set's date differs from the usual date (Shun 1636, Algiers 1706, Senegal 1961, Uganda 1963, Guyana 1967 and others) or the record is thin (Minyue, the Wusun, Khiva's Kazakh frontier, the Brazil and New Granada line, Lower Burgundy), the note says so. One note (Armenia, 154) says plainly that no event is known to explain the set's date.
- **State histories:** `data/states4.js` adds 15 (Duchy of Bavaria, Brythons, Principality of Moldavia, Gurjara-Pratihara Dynasty, Indo-Scythians, Himyarite Kingdom, Sultanate of Johor, Kimek-Kipchak confederation, Assyria, Kingdom of Wessex, Kingdom of Castile, Chámpa, Kingdom of Pontus, Satavahana Dynasty, Durrani Empire), about 300 to 345 words each. 115 of 1,551 states now have one. From model knowledge, unchecked. Present-day figures (speakers of Welsh, Breton and Spanish, Cham population, Bavaria's population) are from memory up to mid-2026. Kingdom of Mercia and Pala Empire were left unwritten because tests/t9.js uses them as its examples of unwritten states.
- Both files added to `build.py` (states4 after states3, moves9 after moves8).
- Tests t2, t4, t9 and t10 pass in headless Chromium. Not tested on a real browser or a touch screen.

## Round forty-one

- **How and why per border change:** `data/moves10.js` adds 112 notes (333 BCE to 1996). 1,077 of 6,350 changes are now hand-written, 85 per cent of all land that changes hands. Keys checked against the border set, no duplicates. From model knowledge, unchecked. Notes say where the set's drawing is the cause and not an event: raids drawn as held land (Aelius Gallus in Arabia, the Huns in 395), American bases in South Vietnam drawn as American land 1967 to 1973, Romania drawn as Soviet from 1945, northern Afghanistan relabelled in 1996 while still held by the Taliban's opponents, Iraq shown changing hands in 1612, and several late dates (Poland 1940, Baghdad 1260, Cambodia 1956 and 1996, Khmer Rouge 1976). Thin records are flagged (Xionites and Kidarites, Mongol Kashmir, the set's "Zengid" label in eastern Anatolia in 1250).
- **State histories:** `data/states5.js` adds 15 (British Colonial Empire, Swedish Empire, Kingdom of Gwynedd, House of Habsburg, Kashmir, Kingdom of Denmark, Kingdom of León, Principality of Wallachia, Dutch Republic, Sunda Kingdom, Dutch East India Company, Kingdom of the Lombards, Teutonic Order, Kingdom of Kush, Kingdom of Serbia), about 305 to 355 words each. 130 of 1,551 states now have one. From model knowledge, unchecked. Present-day sentences (Sweden in NATO 2024, fighting in Sudan since 2023, speaker counts) are from memory up to mid-2026.
- Both files added to `build.py`.
- Tests t2, t4, t9 and t10 pass in headless Chromium. Not tested on a real browser or a touch screen.

## Round forty-two

- **How and why per border change:** `data/moves11.js` adds 112 notes (1000 BCE to 2014). 1,189 of 6,350 changes are now hand-written, 87 per cent of all land that changes hands. Keys checked against the border set, no duplicates. From model knowledge, unchecked. Labels in the set that the notes call doubtful: "Assyrian Egypt" for late Assyria, "Zengid" for the governors of Azerbaijan in 1202, "Germiyanids" near Mardin in 1344, "Aq Qoyunlu" in Iraq in 1440, "West Franks" in northern Italy 860 to 887, "British Africa" for British-occupied Syria in 1919, "Western Jin" for the southern Jin state after 317. Events the set draws larger or later than they were: Attila's march of 451, William Walker's Baja California 1853 to 1856, Saudi reach into highland Yemen 1803, Nepal 2014, Yemen 1973.
- **State histories:** `data/states6.js` adds 15 (Despotate of Epirus, Kingdom of Sardinia, Kingdom of Northumbria, Vijayanagara Empire, Qin, Duchy of Benevento, Kingdom of Italy, Kamarupa Kingdom, Sultanate of Brunei, Khanate of Khiva, Zengid Dynasty, Yuezhi, New Kingdom of Egypt, Khazaria, Caliphate of Córdoba), about 290 to 355 words each. 145 of 1,551 states now have one. From model knowledge, unchecked. Present-day figures (Brunei's and Assam's population, Brunei's sultan) are from memory up to mid-2026.
- Both files added to `build.py`.
- Tests t2, t4, t9 and t10 pass in headless Chromium. Not tested on a real browser or a touch screen.

## Round forty-three

- **How and why per border change:** `data/moves12.js` adds 112 notes (1500 BCE to 1992). 1,301 of 6,350 changes are now hand-written, 88 per cent of all land that changes hands. Keys checked against the border set, no duplicates. From model knowledge, unchecked. Notes that say the set's drawing, not an event, is the cause: Fujian drawn as Japanese 1920 to 1924 (a sphere of interest, never governed), Czechoslovakia drawn as Soviet to 1947 and from 1969, the Hun raid of 395 in Armenia, Majapahit's claimed dependencies on the Malay peninsula, the Frankish sub-kingdom shuffles of 666, 724 and 732, Silesia drawn under "Kingdom of Spain" in 1529, the Nanda Empire named as holder of the lower Indus in 323 BCE. Thin records flagged: the Kalabhras, the Yemeni coast 1066 to 1072, Srivijaya's end.
- **State histories:** `data/states7.js` adds 15 (English Colonial Empire, Hunnic Empire, Sabaeans, French Indochina, Western Satraps, Avar Khaganate, Antigonid Macedonia, Sumerian City-States, Qi, Rashtrakuta Dynasty, Ethiopian Empire, New France, Novgorod Republic, Khanate of Bukhara, Majapahit), about 315 to 355 words each. 160 of 1,551 states now have one. From model knowledge, unchecked. Present-day figures (Ethiopia's population, French speakers in Quebec) are from memory up to mid-2026.
- Both files added to `build.py`.
- Tests t2, t4, t9 and t10 pass in headless Chromium. Not tested on a real browser or a touch screen.

## Round forty-four

- **How and why per border change:** `data/moves13.js` adds 112 notes (323 BCE to 1992). 1,413 of 6,350 changes are now hand-written, 89 per cent of all land that changes hands. Keys checked against the border set, no duplicates. From model knowledge, unchecked. Labels the notes call wrong or doubtful: "Ptolemaic Kingdom" as holder of Syria and Babylon before 323 BCE, "Karkota Dynasty" north of the Hindu Kush in 592, "Uqaylid" in Azerbaijan in 1046, "Kapisa" for Timurid Kabul, "Konbaung" from 1741 (the dynasty began in 1752), Australia for Dutch New Guinea in 1945, and the British Empire and British Africa labels swapping in Palestine in 1936 and 1940 with no event behind it. The four Greek entries (1924, 1936, 1967, 1976) and the three Cuban ones (1905, 1908, 1911) are dated a year or two late in the set.
- **State histories:** `data/states8.js` adds 15 (Kingdom of Mercia, Pala Empire, County of Ribagorza, Lohara Dynasty, Late Pallava Empire, Scandinavian minor kingdoms, Denmark, First French Empire, Phoenicia, French Third Republic, Maratha Empire, Sultanate of Rum, Kingdom of Greece, Vakataka Kingdom, Western Chalukya Empire), about 315 to 345 words each. 175 of 1,551 states now have one. From model knowledge, unchecked. Denmark's text stops at Greenland's 2009 self-rule law and says nothing of events since, which were not looked up.
- `tests/t9.js` now uses Shirvan and Kalmar Union as its two examples of states with no written history, since Mercia and Pala have one. Change them again when those are written.
- Both data files added to `build.py`. Tests t2, t4, t9 and t10 pass in headless Chromium. Not tested on a real browser or a touch screen.
