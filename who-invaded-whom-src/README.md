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

## Round forty-five

- **How and why per border change:** `data/moves14.js` adds 112 notes (750 BCE to 2000). 1,525 of 6,350 changes are now hand-written, which passes 90 per cent of all land that changes hands. Keys checked against the border set, no duplicates. From model knowledge, unchecked. Drawing in the set that the notes call wrong: Upper Egypt as Seleucid in 170 BCE, the Ottomans in central Anatolia in 1344, Spanish rule over Mindanao from 1609, Oman's interior as the sultan's from 1920, the Karkota name north of the Hindu Kush again in 644, Bulgaria as Soviet land 1945 to 1947. Late dates noted: Qi 218 BCE, Poland 1834, Germany 1991, the Arab Federation to 1960, Greece and Yugoslavia 1945, Iceland's American garrison 1942.
- **State histories:** `data/states9.js` adds 15 (Austria-Hungary, Republic of Peru, Samanid Empire, Kushan Empire, Sultanate of Oman, Rattanakosin Kingdom, Emirate of Córdoba, Lan Xang, Kingdom of Powys, County of Flanders, House of Savoy, Jin, Nogai Horde, Cambodia, Nabataeans), about 310 to 350 words each. 190 of 1,551 states now have one. From model knowledge, unchecked. Present-day sentences (Peru's presidents to 2022 and population, Oman's sultan and population, Nogai and Lao speaker numbers) are from memory up to mid-2026.
- Both files added to `build.py`. Tests t2, t4, t9 and t10 pass in headless Chromium. Not tested on a real browser or a touch screen.

## Round forty-six

- **How and why per border change:** `data/moves15.js` adds 112 notes (2500 BCE to 1990). 1,637 of 6,350 changes are now hand-written, 91 per cent of all land that changes hands. Keys checked against the border set, no duplicates. From model knowledge, unchecked. Errors or doubtful drawing in the set that the notes point out: "New Caledonia" named as the holder of Saigon before 1860, Tashkent returned to Bukhara in 1609, "Germiyanids" near Lake Van again in 1375, Michael the Brave's conquests shown under Moldavia's name, the "East Africa Protectorate" label for Nyasaland, the British zone of Germany shown as American from 1947. Late dates noted: Babylon's fall (550 BCE), the Old Kingdom (2500 BCE), the Trưng sisters (43 and 51), Naples 1762, Malawi 1967, Portugal 1976, the Hungarian rising kept on the map to 1958.
- **State histories:** `data/states10.js` adds 15 (Kalmar Union, Shirvan, Protectorate of the Western Regions, Principality of Smolensk, Lu, Electorate of Saxony, Georgia, German Confederation, Ayyubid Sultanate, Turk Shahis, House of Jagiellon, Haudenosaunee, Bijapur Sultanate, Kingdom of Nepal, Đại Việt), about 315 to 355 words each. 205 of 1,551 states now have one. From model knowledge, unchecked. Georgia's last sentences (Russian troops on a fifth of its territory, protests over its governments since 2012) and the population figures for Georgia, Nepal and the Haudenosaunee are from memory up to mid-2026 and were not looked up.
- `tests/t9.js` now uses County of Nevers and Duchy of Sandomierz as its two examples of states with no written history.
- Both data files added to `build.py`. Tests t2, t4, t9 and t10 pass in headless Chromium. Not tested on a real browser or a touch screen.

## Round forty-seven

Three things the user asked for after seeing the border changes on the map.

- **Border-change labels were too hard to read.** They were 11.5-point italic and faded to 40 per cent. They are now upright semi-bold at 13.5 points with a wider halo and fade no further than 65 per cent (`wi-mv-lab`, `wi-mv-lab0` in app.js). The rows under "Land Changing Hands" in the side list are larger and brighter (style.css).
- **The reason, not only "X passes to Y".** Where a note has been written for a change (data/moves*.js; 1,637 of 6,350, 91 per cent of land moved), its opening sentence is now printed under the label on the map, in the "Land Changing Hands" rows, in the account and state lists of changes, and in the box that appears on hover; the popup puts "How and why" first and the border set's own sentence second. `mvBrief(i, max)` in app.js takes the opening of the note. The other 4,713 changes still show only who and whom on the map, and in lists show the automatic pointer (an account or war that matches), because no reason has been written for them yet.
- **Spotlight on what is being watched.** While an account is open or playing, or a stop in a state's or country's playback is on screen, everything else is drawn faint: other states' colours, outlines and names, earlier routes, other border changes and their labels, battles (kept bright in a country's stops, which are about its battles), records, pirate attacks and progressions. The states that belong to it (an account's invading states; the state itself) keep full colour and a heavier outline, and the route line is thicker. It ends on moving to another year or closing the box in the all-of-history mode. `spot()` in app.js; state name labels now carry the state's index (`si`) for this.
- `tests/t11.js` checks all three. Tests t2, t4, t6, t9, t10 and t11 pass in headless Chromium. Not tested on a real browser or a touch screen; the spotlight's strength (how faint the rest goes) is a guess and is set by the numbers in `spot()`.

## Round forty-eight

Asked for by the user: lines and border changes on the map did not say what they were.

- **Icons on routes (round badges).** The head of every route now carries an icon for the kind of movement, and the dot that marks each account is replaced by the same icon: invasion on land (crossed swords), invasion by steppe horsemen (bow), a stretch by sea (ship), migration on foot (walker), raid (flame), forced trade in people (chain), revolt or independence (flag), civil war (cracked circle), collapse (broken column), partition, covert intervention (eye), show of naval force (anchor), occupation (tower), epidemic (skull), attack from the air (aircraft), settlement by treaty (scroll), sale (coin). The kind comes from data/kinds.js plus a few rules in app.js (`evIcon`: accounts with `air: true`, a list of steppe peoples, five named accounts). A stretch of a land route switches to the ship while it crosses sea (`seaLeg`: most of the straight line between two places lies outside every present-day country). There are no travels or pilgrimages among the routes on the map yet, so there are no icons for them.
- **Icons on border changes (square badges).** Twenty-one kinds: conquest, siege, raid drawn as held land, revolt or breakaway, independence from an empire, treaty or cession, sale, inheritance or marriage, coup or new ruling house, break-up, union, withdrawal, submission or tribute, migration, change of name only, a choice of drawing in the data, another kind (see the note), and four for changes with no written note that say only what the border set shows (new state, last land, one state replaces another, land changes hands). `mvCat(i)` in app.js sorts each change by counting words in its written note (weights in `CATRX`), so some are wrong; the popup and the icon list say it is automatic. Counts at this round: 2,639 "no reason written yet", 1,121 new state, 923 replaced, 272 last land; among the 1,637 with notes, conquest 600 or so, breakaway 135, union 103, name only 82, coup 66, submission 54, treaty 50 or so, independence 42, migration 41, inheritance 39, siege 33, break-up 35, drawing 28, withdrawal 23, sale 19.
- **Clicking.** The icon and the words of a border change now open the how-and-why box, as the ring already did; they are checked before routes and dots. Hovering shows the kind and the reason. The box shows the kind with its icon above "How and why".
- **The list of icons** is in "Basemap and what is on the map" at the top right, under "What the icons mean". It is redrawn in the colours of the basemap in use.
- **Intro.** A paragraph says how to reach the reason for a border change and the history of a state; the key table has four new entries.
- **"Under way in" list** has a pull-up and pull-down button at its top right (S.feedMin).
- **Map buttons.** "Whole world" and the zoom buttons now sit to the left of the right-hand column, just above the timeline, and follow the timeline's height; they move left of the detail box when one is open. Before this the "Whole world" button had a fixed height above the bottom and could sit on the box or behind the timeline.
- `tests/t12.js` checks all of it. Tests t2, t4, t6, t9, t10, t11 and t12 pass in headless Chromium. Not tested on a real browser or a touch screen. The icons were looked at in screenshots on the atlas basemap only.

## Round forty-nine

Asked for by the user: figures (actual characters) in place of symbols, conquests that spread instead of jumping, figures that can be clicked over the dots under them, and every name in the text underlined and clickable.

- **Figures.** All icons are now figures from game-icons.net (CC BY 3.0; authors Lorc, Delapouite, Cathelineau, Sbed, Skoll), kept as SVG path data in `data/figures.js` and drawn into round or square badges in the basemap's colours (`badge()` in app.js). Routes and account markers: a soldier that changes with the period (hoplite before 500, swordsman to 1500, pikeman to 1900, modern soldier after), steppe horseman, mounted knight (crusades, Reconquista, Normans, Hundred Years' War, Ireland), conquistador planting a flag (the Spanish and Portuguese voyages of conquest), covered wagon (settler colonies after 1500), ships by period (trireme, galley, galleon, steam warship) on stretches by sea, Viking ship, canoe (the Austronesian voyages), migrant on foot, farmer (the first farmers), raider with a sack, prisoner (the slave trade), people on a barricade (revolt), speaker at a podium (end of colonial rule), two guards facing (civil war), falling figure (collapse), split figure (partition), spy, guard (occupation), plague doctor (the Black Death), pilot (air war), handshake (treaty), money changing hands (sale). Border changes, 21 kinds: the period soldier (conquest), siege tower, raider, barricade, speaker, handshake, money, a crowning (inheritance or marriage), a stabbing (coup), split figure (break-up), three figures together (union), a figure walking away (withdrawal), a kneeling figure (submission or tribute), a walker with a staff (migration), a quill (name only), a teacher at a board (a choice of drawing in the data), a king on a throne (a new state, no note yet), a falling figure (last land), a figure planting a flag (replaced), a plain figure (land changes hands, no note yet), a bust (another kind). The list is in "What the icons mean" with the credit. There are still no travels or pilgrimages drawn as routes, so the pilgrim figure is not used.
- **Clicking a figure.** Figures are checked before anything else on a click, in a small box under the pointer, and the forts layer ignores a click that lands on a figure; head-of-route figures carry their account's id, so clicking one opens that account.
- **Conquests spread.** `growSpan`, `growCompute`, `grow` in app.js, with polygon-clipping 0.15.7 (MIT) inlined from `lib/polygon-clipping.js`. For a change whose kind is conquest or siege, or whose automatic match is a conquest, war, colony, occupation or raid account, the land gained by the conqueror at that date (new outline minus old) is filled in in six steps over the years before, from the start of the explaining account or the start of the old outline, at most 25 years, spreading from the point of the old border nearest the gain. Drawn as layer `wi-grow` (fill in the conqueror's colour) and `wi-grow-line` (dashed edge). Computed when first needed, one at a time, nearest year first; outlines over 24,000 points or gains more than 70 degrees across are left as a jump. 2,260 of the 6,350 changes qualify. The steps are a picture, not data: the border set has no dates between its own, and the intro and method say so. Not measured for speed on a real machine; each computation can take a fraction of a second for the largest empires.
- **Names as links.** `lx(text, ctx)` in app.js links names in accounts, state histories, country histories, period descriptions, people and things, and written border notes. Matching is against the map's own states (with short forms: Wessex, Mongols, Visigoths), countries, people and things, wars, battles ("Battle of Hastings") and route places, with the state alive in the passage's years preferred; any other capitalised name opens `openWiki()`, which fetches the opening of the Wikipedia article (REST summary, falling back to a Wikipedia search with words from the page when the name is ambiguous) and flies the map there when it has coordinates. The box says the article was found by the name and may be wrong. Words skipped: sentence openers seen nowhere else capitalised, common words, months, titles alone, and nationality or religion adjectives (a list in LXADJ). Solid underline for this map, dotted for Wikipedia; the intro explains both. The Wikipedia lookup could not be tried from the sandbox (localhost is refused by Wikipedia's cross-site rules); it uses the same address as the existing Wikipedia openings, which work on the live site.
- `tests/t13.js` checks figures, the spread of a conquest, name links and clicking a figure; `tests/growshot.js` takes pictures of one conquest at four years. Tests t2, t4, t6, t9, t10, t11, t12 and t13 pass in headless Chromium. Not tested on a real browser or a touch screen.

## Round fifty

- **Default speed** is the old 2× (the speed list now calls it Normal speed; the old 4× is "2× faster").
- **Large empires spread too.** The step-by-step fill of a conquest is now worked out on a background thread (a Web Worker built from the same polygon-clipping text, `#pclib` in page.html, plus `growCore`), so the map does not freeze while it works. The limit rose from 24,000 to 400,000 outline points; nothing in the border set is over it. Changes still qualify only if they are judged conquests (kind conquest or siege in a written note, or an automatic match to a conquest, war, colony, occupation or raid account): 2,260 of 6,350. Treaties, inheritances, revolts, name changes and the many small changes with no note and no match stay as one step.
- **Spreading fill easier to see.** The filling land now has a diagonal hatch (`hatchImg`, layer `wi-grow-hatch`), a pale halo under its edge (`wi-grow-halo`) and a heavier dashed edge, so a conqueror whose colour is close to the basemap still shows.
- **Movements as bands with figures, not arrows.** Every route leg is drawn as a band (`wi-band`, `wi-band-edge`) whose width is the width of the movement, with one to three files of figures marching along the whole length (`wi-row`), and past routes carry figures along their length too (`wi-past-fig`). The arrow heads are hidden. The figure is chosen per leg (`legFig`): ships at sea by period, horsemen for steppe and knightly armies, soldiers by period, wagons and walkers for migrations, canoes for the Pacific, and the kind's own figure otherwise. Band colour is by kind (`KCOL`: muted red for conquest, green for migration, brown for colonies, and so on; listed in the key). Width (`legW`): for an invasion with a known invader, the square root of the land the invader took within 700 km of the leg in the same years, between 50 and 950 km; otherwise a set width per kind (`KW`, migrations 600 km, conquests 140 km, raids 60 km, sea legs 70 km). These widths are a way of drawing, not measurements of how wide any army or migration was, and the key says so.
- **Border notes:** data/moves16.js adds the next 112 largest changes (1,749 written; 92 per cent of land that changes hands). **State histories:** data/states11.js adds 15 (Rashidun Caliphate, Northern Wei, Tibetans, Pagan Kingdom, Lavo Kingdom, Makuria, Armenian Kingdom of Cilicia, County of Urgell, Duchy of Masovia, Duchy of Lorraine, Duchy of Aquitaine, Duchy of Burgundy, Portuguese Colonies, Empire of Brazil, French Fifth Republic). Both from model knowledge, not checked against sources.
- `tests/t14.js` checks the default speed, bands and figure files on four routes and in all-routes mode, and the worker's growth steps. Tests t2, t4, t6, t9 to t14 pass in headless Chromium (t11 logs Wikipedia refusing the sandbox). Not tested on a real browser or a touch screen.

## Round fifty-one

- The user asked for the gaps named in the round-fifty coverage estimate to be filled: state histories, border notes, errors in the border set, and depth beyond rulers and borders (daily life, economies, religion, ideas, art, peoples without states, the time before writing).
- **Border notes:** data/moves17.js adds the next 112 largest changes (1,861 written; 93 per cent of land that changes hands). Twelve of them say the set's label or date is wrong or doubtful (for example Czech land labelled Soviet in 1992, Hispaniola labelled French Louisiana in 1805, Chitral and Gilgit labelled Talpur in 1840); the border data itself is not changed.
- **State histories:** data/states12.js adds 15, chosen this time by the total area of land each state gained or lost, which brought up large states missed by the earlier ranking: Xin, Cao Wei, Sui, the Göktürk Khaganate, the Saffarids, Northern Song, the Khwarezmid Empire, Yuan, the Four Oirats, Southern Ming, Afsharid Iran, Gran Colombia, the Peru-Bolivian Confederation, Italian Africa and Nazi Germany (234 written). From model knowledge, not checked against sources.
- Tests t2, t4, t6, t9 to t14 pass in headless Chromium (t11 logs Wikipedia refusing the sandbox).

## Round fifty-two

- **Figures.** The modern hiker (out of Africa, migrations) and the farmer with a pitchfork are gone. New figures from game-icons.net: a caveman with a spear for early humans, a chariot (about 1800 to 1000 BCE, and the Indo-European spread), a bowman (armies before 1800 BCE, the Aztec and Inca), a camel (the Arab conquests), a cloaked horseman (the Almoravids), a dugout boat for sea crossings before 1500 BCE (the Neolithic farmers had been shown with a Greek trireme). Two figures can be drawn as one (`c` in FIG, built with Path2D.addPath): a cloaked herder with a sheep (`herders`, Neolithic farmers, Khoe herders, other later migrations) and with a cow (`cattle`, Bantu, Tai). Credit adds Caro Asercion.
- **Movements as bodies.** The files of figures along a route (`wi-row`) and the figures along past routes (`wi-past-fig`) are removed; one figure rides at the front. The band is redrawn in `routeGeo` as a body: narrow where it set out and widening over the first stretch, edges that wander by a fixed pattern measured along the ground (so the drawn part does not change as it grows), a rounded uneven front (more lobed for migrations), a small rounded tail, and three nested layers of the same shape, darker towards the middle (`shade`), with a soft halo in the basemap's contrast colour (`wi-band-edge`) and a thin rim in the darker kind colour (`wi-band-rim`). The dashed centre line (`wi-cur`, `wi-cur-halo`) is hidden. The wandering is drawn, not recorded; the key says so.
- **Map labels.** The reason line under each border-change label on the map is removed; the label names who took land from whom. The reason stays in the hover box, the feed, the lists and the full box.
- **Boxes.** The running note at the top (`#dock`) has a pull-up button that shrinks it to its title and stays that way for the accounts that follow (`dockOn`, `S.dockMin`). Buttons that show something on the map are moved to the top of every box, under the title (`topActs`, run on every box). The box on the right has a widen button (`#detWide`, body class `det-wide`, up to 880 px); map padding follows its real width.
- **Peoples without states.** data/events10.js adds six accounts of movements the border data cannot show because it only maps states: the Thule ancestors of the Inuit crossing the Arctic, Khoe herders reaching southern Africa, the Tai peoples moving into Southeast Asia, the Tupi spreading along the coast of Brazil, the Athabaskan ancestors of the Navajo and Apache moving south, and the Comanche taking the southern Plains. 157 accounts in all.
- **Border notes:** data/moves18.js, 112 more (1,973 written; about 94 per cent of land that changes hands). **State histories:** data/states13.js, 15 more (249 written): Liu Song, Hephthalites, Western and Eastern Göktürks, Kara-Khitans, Ghurids, White Horde, Tümed, Khalkha Mongols, Muhammad Ali's dynasty, the Mahdist state, the East Africa Protectorate, the Kuomintang and Communist Party of China as the set names them, and the Russian Republic of 1917. All from model knowledge, not checked against sources.
- `tests/t15.js` checks the map labels, the buttons at the top of boxes, the widen button and the pull-up note; `tests/t14.js` now checks one figure at the front and three layers per body; `tests/bodyshot.js` takes pictures of four movements. Tests t2, t4, t6, t9 to t15 pass in headless Chromium (t11 logs Wikipedia refusing the sandbox). Not tested on a real browser or a touch screen.

## Round fifty-three

- **Peoples without states, second batch.** data/events11.js adds six: the Slavs spreading across eastern and central Europe (500 to 700), the Oromo moving into the Ethiopian highlands (from 1522), Fulani herders across the Sahel (1000 to 1800), Maasai herders down the Rift Valley (1500 to 1800), the Lakota moving west and taking the Black Hills (1700 to 1876, kind conquest), and the Arawak and Kalinago peoples settling the Caribbean (500 BCE to 1450). Figures in EFIG. 163 accounts in all.
- **Border notes:** data/moves19.js, 112 more (2,085 written; about 94.3 per cent of land that changes hands). Several say the set's labels are wrong (central Java labelled Johor in 1677, Saigon labelled New Caledonia in 1859, Cameroon labelled Gold Coast in 1916, the Pamirs labelled Lohara in 1152).
- **State histories:** data/states14.js, 15 more (264 written): the Maurya Empire, the Rouran Khaganate, Southern Qi, Liang, the Uyghur Khaganate, Southern Song, the Chagatai Khanate, Joseon, the Duchy of Brittany, the Iberian Union, the Pahlavi dynasty, the Khedivate of Egypt, the Free French, the Estado Novo and Zaire.
- All from model knowledge, not checked against sources. Tests t2, t4, t6, t9 to t15 pass in headless Chromium (t11 and t12 log Wikipedia refusing the sandbox).

## Round fifty-four

- The user asked to finish the border notes and state histories before anything else. Left before this round: 4,265 border changes without a note and 1,287 states without a written history.
- **Border notes:** data/moves20.js, 150 (2,235 written; 95 per cent of land that changes hands). Several say the set's labels are wrong (Ladakh labelled Afghan in 1834, Santo Domingo labelled Portuguese in 1809 and French Louisiana in 1803, central Java labelled Johor in 1683).
- **State histories:** data/states15.js, 20 (284 written): Qin, Former Qin, Northern Zhou, Later Tang, the Buyids, the Türgesh, the Jurchen Jin (the set's Great Jin), the Tughlaqs, the Blue Horde, the Aq Qoyunlu, Moghulistan, the Shaybanids, the Hotaki and Zand dynasties, the Later Jin of Nurhaci, the United Provinces of the Río de la Plata, the First and Second Mexican Empires, the Confederate States and German Africa.
- All from model knowledge, not checked against sources. Tests t2, t4, t9, t10 and t15 pass.

## Round fifty-five

- **Border notes:** data/moves21.js, 150 more (2,385 written; 95.7 per cent of land that changes hands; 3,965 left). Several flag wrong labels in the set (Gilgit labelled Talpur in 1895, Baltistan labelled Afghan in 1840, Slovakia labelled Soviet in 1992, central Java labelled Johor in 1552 and 1572).
- **State histories:** data/states16.js, 25 more (309 written; 1,242 left). Mostly the border set's names for a country under one regime: the Russian State of Kolchak, the Soviet republics of 1920 to 1922, the Russian Federation, Yuan Shikai's Empire of China, the Bogd Khanate (the set's Great Mongol State), the Mongolian People's Republic, the Emirate of Afghanistan, the three Libyan states, the Republic of Sudan, the Republic of India, Portugal's First Republic, the Brazilian republics and Vargas's Estado Novo, the Democratic Republic of the Congo, the three Mexican republics of 1824 to 1865, Bolivia, Canada, Australia and the People's Republic of China. Those that are present states end by pointing to the country page and say the text stops at mid-2026.
- All from model knowledge, not checked against sources. Tests t2, t4, t9 and t15 pass.

## Round fifty-six

- **Movements.** `routeGeo` rewritten again at the user's request: one even colour (no darker middle), drawn in the map's Mercator frame so turns keep their shape, the path resampled and smoothed over about the band's width so turns are curves, the inside of a turn narrowed below the curve's radius so the band never folds over itself, a rounded front and start, and no wandering edges. All strands of one movement are merged into one shape with polygon-clipping (`mergeBands`), so crossings and shared starts are not drawn twice. Measured in headless Chromium, the merge did not change frame times.
- **Conquest and movement tied together.** While an account is watched, every gain of its invading side in its years spreads in steps (not only those judged conquests), starting from the point of the old border nearest the account's route where it passes the land, and starting when the route reaches it (`growSpan`, `growCore`, key `si:year:account`).
- **Clicks.** Dots and marks are tested before the shapes under them: a moving body, a past route and territories come last; a click on a fort is left to the fort's own handler.
- **Wording.** "The set" and "border set" replaced by "the border data" in all notes, histories and map text (the user asked why a "set" was mentioned).
- **Layout.** When the right-hand boxes are all folded, the whole-world and zoom buttons move into the bottom-right corner above the timeline (`rcol-min`). The major-events strip shows about five rows and scrolls up and down inside itself; the row being played is kept in view (`MAJ_VIS`, `majInView`).
- **Clearing.** Closing a box, closing the note at the top, or pressing Escape takes off the map what the box put there: the route being watched and its spotlight, drawn links, markers and popups (`clearShown`).
- **Notes and histories:** data/moves22.js (150; 2,535 written; 3,815 left; 96.3 per cent of land), data/states17.js (25; 334 written; 1,217 left), from model knowledge, not checked.
- `tests/t16.js` checks the corner buttons, the strip height, clearing on close, spreading from the route, and timing. Tests t2, t4, t6, t9 to t16 pass.

## Round fifty-seven

- **Movement widths.** Bands were far too wide (a fleet in the Caribbean drawn hundreds of kilometres across). Widths now follow a kind table (`KW` in app.js, in km across: migration 300, conquest, war and collapse 60, civil 50, partition and occupation 50, revolt and colony 40, raid 25, trade and force 20, covert 15); sea legs are 12 km; land invasions take the square root of the land taken times 0.12, between 40 and 220 km. A thin centre line in the movement's colour (`wi-cur`) is shown again, so narrow bands stay readable. These widths are a drawing convention, not measured army or fleet widths.
- **Grey shapes while watching.** While an account is watched, the rest of the world is drawn pale. Border-change marks and labels for unrelated changes are now hidden (not just pale), and the note at the top carries a line saying the grey shapes are other states and their own changes at the same time, not part of the account (`.s-x`).
- **Stopping.** Closing the account's box, the × on the note, or Escape stops playback and clears the map (`closeDet`, `clearShown`).
- **Matches by name.** A border change's automatic "Part of what the account ... tells" line now needs the account's route to pass within 1,200 km of the change (`mvWhy`, `nearR`). Before, a Sasanian change north of the Black Sea or anywhere else could be tied to the Sasanian account by the state's name alone.
- **State playback.** On wide screens, Play no longer closes the state's box. The case where "Play its history on the map" did not start by itself could not be reproduced in headless Chromium.
- **Notes and histories:** data/moves23.js (150; 2,685 written; 3,665 left; 96.8 per cent of land), data/states18.js (28; 362 written; 1,156 left), from model knowledge, not checked. Pointers to accounts were checked against the account titles.
- Tests t2, t4, t9, t10, t14, t15, t16 pass.

## Round fifty-eight

- **Accounts and border changes tied by hand.** The user asked for something more accurate than tying a change to an account by the state's name and a distance from its route. Every gain of an account's invading side in its years (1,395 changes across 127 accounts) was read against the account's route and story, and 849 were kept as part of what it tells (data/evmv.js, `WI.evmv`). Relabels and changes on other frontiers of the same state were left out (for example the Sasanian gains in the Caucasus are no longer tied to the account of the Sasanian rise in Syria and Mesopotamia). `mvWhy` now gives only a written note, a hand link, or "no note yet"; the automatic matches by name, distance, war years and nearby battles are gone. While an account is watched, only its linked changes keep their marks and spread from its route (`mvIn`, `evMvIdx`, `growSpan`); unlinked conquests still fill in steps but from their own old border, not from any route. Chosen from model knowledge; not checked against sources.
- **The clock waits for the basemap.** Playback holds while the basemap's own tiles are loading (`baseBusy`, sources listed in `BASESRC`), for at most 8 seconds at a time, with a note at the bottom of the map (`#ldg`). Checked in headless Chromium: after the camera moves to an account the clock held about two seconds, then ran.
- **Relief and 3D.** The Atlas basemap has shaded relief from the Mapterhorn heights over both the painted plate and the photographs (`atlas-relief` in engine.html, earthy browns, easing off from zoom 10 where Esri's relief takes over). A "Ground in 3D" box in the right-hand panel turns on terrain from the AWS heights, as on the Culprits map, raised 4.5 times at zoom 3 down to 1.4 times at zoom 12, and lets the map tilt and turn (`BM.terrain`). Whole world lays the map flat again. Not tried on a real screen or graphics card.
- **Notes and histories:** data/moves24.js (150; 2,835 written; 3,515 left; 97.2 per cent of land), data/states19.js (45, shorter; 407 written; 1,111 left), from model knowledge, not checked.
- `tests/t17.js` checks the relief layer, the links, the 3D switch and the clock's wait. Tests t2, t4, t9, t10, t14, t15, t16, t17 pass.

## Round fifty-nine

- **Every account reviewed for its border changes.** The 36 accounts with no invading state in the border data were reviewed too: every change in their years within 600 km of their route (409 changes), kept where the account is about that change (independence won, a state formed by the people the account follows, an occupation); 94 kept. All 163 accounts now have an entry in data/evmv.js, an empty list where nothing applies. `build.py` warns about any account without one, so a new account cannot slip in unreviewed.
- **States falling.** data/evfall.js (hand-chosen, 38 accounts) lists the states an account brings down and the year. While the account plays, the state's outline goes grey with a broken edge, a ruin mark and a line saying what happened, then fades (`falls`, layers `wi-fall`, `wi-fall-line`, `wi-fall-pt`; figure ancient-ruins from game-icons.net, delapouite, CC BY 3.0). The Bronze Age collapse (`seq: true`) is drawn as ruin marks appearing at its places in order with their notes, and no moving band: it was not one body of people moving.
- **Movement widths** about halved again (migration 120 km, army 25, raid 12, ships 5, land invasions 15 to 90) and now the same the whole way: no narrowing at the start, and one scale for the whole route (the middle of its latitudes), so the Beringia crossing is not drawn wider in the north on the flat map.
- **Titles under figures.** The account's title rides under its leading figure while it is watched (`wi-tag`, anchored below).
- **Outposts.** The border data marks forts, trading posts, towns and small islands held away from a state's main land with small hexagons of about 800 km² (4,465 of them; most British, Spanish, American, French, Byzantine). They showed as rows of diamonds with dark edges, which the user asked about across the United States. They are now small round marks in the state's colour (`wi-out`, `tinyPart`, `recOut`) with a box saying what they are.
- **Conquests fill in from the frontier.** `growCore` now grows the land taken outward from the stretch of old border it touches (union of discs around frontier points, polygon-clipping), not as circles from one point (the user saw large circles spreading across Russia). Where a hand-linked route passes, the frontier nearest it moves first. The filling land can be hovered and clicked for the change it draws.
- **Controls.** Stepping back or forward while paused stays paused. The account box has × (close the box only, playback carries on), ■ (close and stop and clear, as Escape) and ▴ (pull the box up to its title). The Under way list is wired once to the press of the pointer, so its pull-up button and rows work while the list is being redrawn during play; pulled up, only its heading updates.
- **Switches** for each part of what plays, under "Parts of what plays" in the right-hand panel (`TOG`): bands, centre lines, figures, titles, places on a watched route, account dots, change icons, rings, labels, newly moved borders, conquests filling in, outposts, earlier outlines of a watched invader, falling states.
- **Notes and histories:** data/moves25.js (150; 2,985 written; 3,365 left; 97.6 per cent of land), data/states20.js (45; 452 written; 1,066 left), from model knowledge, not checked.
- `tests/t18.js` checks the titles, falling states, outposts, growth year, the Under way pull-up while playing, stepping while paused, the box buttons and the switches. Tests t2, t4, t9, t10, t14 to t18 pass.

## Round sixty

- **Height of the land.** The user found the 3D view raised the map but showed no height data like the Culprits map. The Atlas now carries a height tint over both its halves (`atlas-tint`, a color-relief layer from the Mapterhorn heights: lowlands clear, olive and earth browns, grey and pale stone on the high ranges) and the sea floor darkening with depth (`atlas-depth`, from the AWS heights, which carry the sea floor), under the shaded relief. The key has a line for it. In 3D the ground is raised far more when zoomed out (25 times at zoom 1, 8 at zoom 3, 4 at zoom 5, easing to 1.4 at zoom 12), and switching 3D on tilts the map at once so the heights show. In headless Chromium with software drawing the 3D view drew about one frame a second, so the heights took long to appear there; on a real graphics card it should be quick, but this has not been tried.
- **Right-hand boxes.** The Basemap box now holds only the basemaps, the Round and Flat buttons and, on the same row, the 3D switch with an information mark whose note opens on hover or focus (`.info`, shown in the map's hover box so the panel does not clip it). A new box under it, "Key and what is on the map" (`#tr2`), holds the key, then the switches for what is on the map, then "Parts of what plays" and "What the icons mean". It folds like the others; the corner buttons move when all three boxes are folded.
- **No modern names.** With `noModern` (engine.html), today's country, state, city, town, village and road names, points of interest, CARTO's names and today's borders are never shown on any basemap; seas, lakes, rivers and peaks keep their names. The Bioluminescent and Standard basemaps showed them before. The painted Atlas plate keeps whatever is painted into it.
- `tests/t19.js` checks the boxes, the 3D row and its note, that no modern names or borders show on any basemap, and the height layers.

## Round sixty-one

- The title "Who Invaded Whom" fits on one line (23 px, no wrapping).
- In the "Key and what is on the map" box, "What the icons mean" is no longer a drop-down inside the box: it follows the key directly. The switches for what is on the map come next, then the switches for each part of what plays, renamed "Toggle any part playing" and also shown in full rather than in a drop-down.
- The height tint on the Atlas is stronger, most of all zoomed out over the painted plate (alpha about half again higher, layer opacity 1 at world view easing to 0.7 close in), and the shaded relief is stronger far out (exaggeration 1 at zoom 0 easing to 0.3 at zoom 10).
- **Notes and histories:** data/moves26.js (150; 3,135 written; 3,215 left; 97.9 per cent of land), data/states21.js (44; 496 written; 1,022 left; Duchy of Sandomierz left unwritten for tests/t9.js), from model knowledge, not checked.

## Round sixty-two

The user picked six of the fourteen ways offered in round sixty-one to show what kind of movement each one is, after seeing a drawn example of each: soldiers in formation (1), battle marks (7), banners (8), small scenes (11), sound (13) and a hover card (14). No notes or histories were written this round.

- **What each account is made of** (data/scenes.js, `WI.sc`, one line for each of the 163 accounts): the stops on its own route that its notes say were a battle, siege, sack, capture, treaty, crowning or declaration, a ruler taken or killed, people deported or massacred, a landing, a founding, an epidemic, a revolt, an attack from the air or a withdrawal (887 marks), the key stops among them that get a drawn scene (211), the kinds of troops in its formation, who led it and what it was made of. The kind of each mark was read from the account's own note for that stop; leaders and forces are from model knowledge, not checked against sources, and the card on the map says so. `WI.scEm` gives the seven accounts whose banner carries an emblem (Roman eagle, Napoleon's eagles, the crusaders' cross, the Japanese army's rising sun).
- **Formation** (`formImg`, layer `wi-fm`, from zoom 3.6): behind the front figure, along the way it came, a block of full-length figures in three ranks: two columns for each letter of the account's units (foot soldiers of the period, archers, horsemen, knights, chariots, elephants, camels, guns, tanks, aircraft). A fleet of the period's ships at sea or for ship-borne accounts; a loose group of families with animals for peoples on the move; none for epidemics, treaties and covert work. Same size for every movement: it shows what the force was made of, not how many.
- **Banners** (`banImg`, layer `wi-ban`, from zoom 1.8): beside the front figure, in the colour the map gives the invading side (the kind's colour where there is none), with an emblem only where data/scenes.js gives one.
- **Pins** (`pinImg`, layers `wi-mk` for a watched account, `wi-mk2` for the rest from zoom 2.6, words in `wi-mk-lab` from zoom 3.4): appear as the route reaches the stop and fade like the falling states. The figure in the pin is the kind (crossed swords, siege tower, trebuchet or cannon by period, flames, a falling tower, a scroll, and so on); the 15 kinds are listed with their pins in the Key box under "Along a route".
- **Scenes** (`sceneImg`, layers `wi-sc` for a watched account from zoom 2.2, `wi-sc2` for the rest from zoom 4): a small drawing on an oval above the pin, with the note above it, at the latest key stop reached. Figures change with the period (swordsmen, pikemen, riflemen; siege tower, trebuchet, cannon, field gun; the period's ships).
- **Card** (`evCard`, `mkCard`): pointing at a movement's band, figure, block, banner or title shows its kind and years, who and whom, where and when it set out, who led it, what it was made of, the last place reached, and what its banner is; pointing at a pin or scene shows the kind, place, year and note.
- **Sound** (`MSND`, button "Sound: off" under the timeline): off until switched on. Made by the page with the Web Audio API, nothing downloaded: drums for an army on foot, hooves for horsemen and chariots, oars and waves for a fleet, footsteps and wind for a people on the move, engines for tanks, guns and aircraft after 1900; a clash of blades (gunfire after 1500), a thud, crackling fire or a roar when a route reaches a battle, siege, sack or air attack. It follows the watched account, or in All of history the movement under way nearest the middle of the map, and stops when the map stops. Its note says the sounds are not recordings of the events. Not heard by anyone yet: the test machine has no speakers, so only that it starts, picks a voice and stops was checked.
- Switches for each under "Toggle any part playing" (`tForm`, `tBan`, `tMk`, `tSc`); the Key box and the opening text explain each.
- New figures from game-icons.net (CC BY 3.0) in data/figures.js: crossed-swords, castle, tower-fall, flame (carl-olsen), tank, cannon, jet-fighter, tombstone, scroll-unfurled, eagle-emblem, trebuchet, ladder, village, coins, field-gun (quoting), battleship, catapult (heavenly-dog), walking-scout.
- `tests/t20.js` checks that every account has its line, the block, banner with its emblem, pins and scenes of a watched account, the card's rows, the pins in All of history, the four switches, and that the sound button starts and stops. Tests t2, t4, t12, t14, t18, t19, t20 pass (t12 and t14 log a missing Mapterhorn height tile, which is outside the page).

## Round sixty-three

The user saw round sixty-two on their screen and found it too busy: a movement carried a round badge, a flag and (zoomed in) a block of figures, with more for each strand. They asked for one icon per thing, the small figures only, on every movement; one width along a movement and thinner lines; icons that grow and shrink with zoom; the same kind of visuals for cities and villages rising, growing and falling; and more notes and histories.

- **One group of small figures per movement.** The round badge at the front (`wi-head-ic` for movements) and the banner (`wi-ban`, removed) are gone. `formImg(e, sea, y, fl, small)` draws two pictures: three figures in a tight group for far out (`wi-fm0`, below zoom 4.5) and the block in ranks from zoom 4.5 (`wi-fm`). An account with no troops (an epidemic, a treaty, covert work) gets its one figure with no circle. In a watched account only the strand now moving carries the group (`mh` in `drawCur`); in All of history each strand under way has one. The picture is pinned by the edge facing the way it is going (`an`, used as `icon-anchor`). The earlier `icon-offset` from a feature property never worked: MapLibre turns an array property into a string, so the offset fell back to zero with a console warning. Switch `tFig` now governs the group; `tForm` and `tBan` are gone. The dots where an account took place keep their round badges.
- **More kinds of people.** `FOOT(y, e)`: a hunter before 3000 BCE, a walker with a staff for Egypt and the Near East before 500 BCE, a bowman elsewhere before 1000 BCE, then swordsman, pikeman, rifleman, and a soldier of the 1940s on. Archers are a standing archer from 500 BCE; civilians wear a toga between 800 BCE and 600 CE. New figures in data/figures.js: egyptian-walk, roman-toga, archer (delapouite). The choice is still narrow: game-icons.net has few full-length people of a given time and place.
- **One width.** `legW(e)` gives one width for the whole of an account, every strand and stretch (it had been 5 km on stretches at sea and wider where land was taken, which is what the user saw changing between points). `KW` is about halved again: migration 60 km, army 14, raid 8, ships 5. The centre line, the halo and the rim are thinner, and so are the lines of earlier routes.
- **Icons scale with zoom.** `zs(base, prop)` gives every icon layer a size that rises with zoom from a floor (0.66 of base at world view to 2.1 at zoom 11); `scOff` keeps the words over a scene at its top edge.
- **Cities** (data/cities.js, built by build_cities.py from cities-src/): all 1,726 cities in the tables of Chandler and Modelski as mapped by Reba, Reitsma and Seto, Scientific Data 2016, CC BY 4.0 (10,253 figures; 317 rows joined across the three files; Chandler's figure kept where two files give one for the same year; Chandler's BC_100 column moved to AD 100, see the script's header). `ctAt(c, y)` gives the number of people in a year, drawn evenly between two figures; `ctFig` picks one of eleven settlement figures by size, period and broad region; `ctImg` adds a green or red arrow for a higher or lower next figure, swaps in a broken wall while a city loses half its people or more, and greys it after its last figure. A gap of more than three benchmark spans between two figures is treated as a break in the record, not a slow change. A green ring (`wi-ct-new`) marks the years after a first figure. Layers `wi-ct0` to `wi-ct3` show the 25, 90 and 300 largest and then all, by zoom. Hover card `ctCard`, popup `cityPopup` with every figure. Switch: "Cities rising, growing and shrinking" under On the map. Limits, stated in the key and popup: the tables list only cities above a cut-off, so there are no villages, a first figure is not a founding and a last figure is not an end; the figures are the tables' own and were not checked.
- **Notes and histories:** data/moves27.js (150; 3,285 written; 3,065 left), data/states22.js (44; 540 written; 978 left; Duchy of Sandomierz still left for tests/t9.js), from model knowledge, not checked.
- `tests/t21.js` checks the group, the width, the zoom sizing, the cities and the new texts; `tests/t20.js` was changed to expect no badge and no banner. The headless browser is killed for lack of memory at zoom 6.6 over Europe in this sandbox, on the previous build too, so pictures were checked up to zoom 5.4 only.
- Not seen on a real screen. Not done: figures of a settlement for villages (no worldwide data found yet); Wikidata founding and abandonment dates could add smaller places.

## Round sixty-four

The user asked: stop titles and subtitles on the map lying on each other, without moving them so far they can no longer be tied to what they name; remove the sounds; stop the groups of figures cluttering the map when they pass over other entries and their words; show every city at every zoom; continue notes and histories.

- **Labels.** No label layer may overlap text any more (`text-allow-overlap` is off everywhere, including scene captions and connection labels, which had it on). Each label tries the eight sides of its point (`ANY`; pins use `BELOW`, the sides under or beside the pin) at a distance just clear of its icon, `rad(half, fs, prop)`, which grows with the icon as the map zooms. Where no side is free, the label is left out until zoomed in; the hover card still names it. The icons of border changes, route stops and pins no longer ignore placement, so labels below them in the stack keep clear of them.
- **Stacking order** (`MY`, now applied at the end of `addLayers` as well as on basemap change; before, the first load used the order of creation and a basemap change used `MY`, which differed). Labels are placed from the top down: `wi-conn-lab`, `wi-tag` (the moving title) and `wi-wp-lab` first, then the icons that labels avoid, then the other labels, with state names lowest, then scene pictures and cities.
- **Figures** (`wi-fm0`, `wi-fm`) sit under every other mark and every word, at 0.82 opacity and a little smaller (far out 0.64 to 0.98; close 0.9 to 1.8). The key says so.
- **Sounds** removed: the round sixty-two sound section, the Sound button, its tooltip, key text and opening line. The hand-picked recordings in account boxes (data/sounds.js) are separate and stay.
- **Cities:** one layer, `wi-ct0`, no zoom limits or filter: every city of the time at every zoom. Figures a little smaller (`zs(0.74, "z")`) since all are drawn far out; names give way where crowded.
- **Notes and histories:** data/moves28.js (150; 3,435 written; 2,915 left), data/states23.js (44; 584 written; 934 left), from model knowledge, not checked.
- Tests: t20 now checks the sound is gone; t21 checks all cities in one layer, no text layer allowing overlap, and figures under every label and icon layer.

## Round sixty-five

The user asked for as many state histories and border notes as possible, and an estimate of the rounds left.

- data/moves29.js (150) and data/moves30.js (151): 3,736 of 6,350 border changes now have a written how-and-why; 2,614 left.
- data/states24.js and data/states25.js (44 each, a little shorter than before, since the states left are smaller): 672 written; 846 of the states with border changes still without one.
- All from model knowledge, not checked against sources. More of the remaining border changes are relabellings or thin in the record, and more carry labels the notes flag as wrong.
- Estimate given to the user: about nine more rounds at this round's pace (300 notes and 88 histories), or about eighteen at the old pace.
- t21 checks some of the new keys.

## Round sixty-six

The user confirmed ten more rounds of notes and histories, and asked for a Why button, a shorter opening box and a guided tour.

- **Why switch** (`#tlWhy` beside Even pace; `S.why`). While on, a click on the map opens a small box headed "Why it happened" in place of the full page. `whyArm(ev)` at the top of both click handlers sets `WHYC` to the click's place for that click only; `openEvent`, `movePopup`, `openState`, `openWar`, `openBattle`, `battlePopup` and `openEnt` return early through `whyEv`, `whyMove`, `whyState`, `whyTied`, `whyEnt`. An account shows its one-line reason and its Before text; a border change its how-and-why note; a state what came before it and how it ended (or says no history is written yet); a battle or war what it was part of. Everything else (cities, forts, records, pirate attacks, today's countries) keeps its usual popup with a line saying the record gives no reason (`WHY_NONE`, added in `popup()`). Each box links to the full page.
- **Opening box**: one sentence, the war-dead figures and charts (`#istat`), and four buttons: Brief guided tour, then the three ways in as before. The five paragraphs and the table of keys are gone; their content is in the tour.
- **Guided tour** (`TOUR`, `tourShow`, `tourEnd`; `#tour`, `#tourRing`): nine steps, each two or three sentences, with a ring round the part of the screen it speaks of (the modes, the timeline, Play, Why, the Key box, the search panel) and the card placed clear of it. Add a step by adding a row to `TOUR`.
- data/moves31.js, moves32.js (150 each; 4,036 written, 2,314 left); data/states26.js, states27.js (44 each; 760 written, 758 left). From model knowledge, not checked.
- `tests/t22.js` checks the opening box, each tour step (ring, card on screen and clear of the ring) and the Why box on a state, a border change and an account, and that with Why off a click opens the full page.

## Round sixty-seven

The user asked for the guided tour to show all its steps at once rather than one slide at a time, and for more notes and histories.

- **Guided tour**: `tourShow()` now builds one panel (`#tour`, header with Close) holding all nine steps in a grid (`.tgrid`; three columns from 640px wide, two from 440px), each with a number in a circle. Every step that points at part of the screen gets a ring there (`.tring`) carrying the same number; steps about the map itself have no ring. The panel sits between the Key box and the right-hand column and above the timeline, so it covers none of the rings, and is rebuilt on resize. Escape, Close or a click on the dimmed screen ends it. Three step texts were shortened so all nine fit without scrolling at 1400×850.
- data/moves33.js, moves34.js (150 each; 4,336 written, 2,014 left); data/states28.js, states29.js (88 together; 848 written, 670 left). From model knowledge, not checked.
- `tests/t22.js` now checks that all nine steps show at once, that the panel is on screen without scrolling and covers no ring, and that Close ends the tour.


## Round sixty-eight

The user asked for more notes and histories; a more elaborate timeline view behind a button, pointing to the Histomap (John B. Sparks, 1931, David Rumsey Map Collection); the four buttons of the opening box on one row; a tour that needs no scrolling; a way to tell tour steps that have a numbered ring from those that have none; better wording for "that spread is drawn, since the border data has no dates in between"; and for "Reading a box" to say first what a box is.

- **Chart of states** (`#tlChart` beside Why; `#hm`; `HM`, `hmBuild`, `hmDraw`, `hmRegShow`, `hmInit` in app.js). A full-screen panel: time runs down the page (`HM_SC`, 3400 BCE to today, early millennia squeezed), each of the 1,551 states is a coloured stream (SVG path, one outline per unbroken run of years) whose width is its land in the border data that year. Areas are worked out on the sphere from the outlines on first opening (`hmSph`; Roman Empire in 117: 5.26 million km²; all states in 2024: 135 million km²). Two widths: share of land held by states (fills the chart, as the Histomap does) or share of all land outside Antarctica (`HM_LAND` 134 million km², blank sides). States are ordered west to east inside seven parts of the world (`hmRegion`, from the area-weighted middle of each state's records) and keep their place, so streams never cross; the headings follow the year at the top of the window. Names are written across a stream where it is wide enough, down it where it is narrow and long, and left out where they would overlap; hover names every stream with its km² and share. A click opens the state on the map in the year clicked. The written accounts are dots down the right side, with titles where there is room; a click opens the account. A dashed line marks the map's year. − and + change the height. Escape or Close shuts it. Nothing is merged or left out. The button sits on the left of the timeline because a box open on the right covers the timeline's right end. Method and sources has a paragraph on it. Width is land, not power, and the texts say so.
- **Opening box**: the four buttons stay on one row (`#intro .go` no longer wraps above 600px; the box is 800px wide).
- **Guided tour**: steps with a ring are numbered 1 to 7 under the heading "Numbered: each of these has a ring with the same number on the screen"; the three about the map and its boxes have no number, under "No number and no ring". Texts shortened; the steps flow in columns. `tourShow` tries three layouts until nothing scrolls: between the side boxes; the same with the timeline's rows folded to a strip (`#tl.tourc`); then the full width above the timeline, where the two steps about the side boxes lose their rings and say in words where the boxes are (fourth item of their `TOUR` rows). The text shrinks to a floor of 0.9 and then 0.82 of its size. Rings are drawn again after 450 ms, once the side boxes have settled. Checked without scrolling at 1400×850, 1280×720, 1100×650 and 1000×600.
- **Wording**: "A conquest fills in step by step behind a dashed edge. The border data records only the border before and the border after, so the steps between the two are this map's estimate, not a record." The Boxes step opens: "A box is the panel of text that opens on the right when you click something on the map or in a list."
- data/moves35.js, moves36.js (150 each; 4,636 written, 1,714 left); data/states30.js, states31.js (44 each; 936 written, 582 of the states with border changes left). From model knowledge, not checked. Several notes say the border data's label or date is wrong for the place (New Caledonia drawn in southern Vietnam, "Nassau" for Berg, "Uyghur" for Karluk, the plain of Vic).
- `tests/t23.js` checks the one row of buttons, the tour at four screen sizes (no scrolling, numbers match rings, the unnumbered group), and the chart (every state drawn, areas, hover, both widths, height, a click opening the state in the clicked year, Escape).
- Not seen on a real screen. The chart's colours repeat (ten muted colours in turn), so a colour does not identify a state.

## Round sixty-nine

The user asked to continue with more histories and notes. Nothing else was changed.

- data/moves37.js, moves38.js (150 each; 4,936 of 6,350 border changes written, 1,414 left).
- data/states32.js (46), states33.js (42): 1,024 of 1,551 states written; 494 of the states with border changes still without one. Duchy of Sandomierz is still left unwritten for tests/t9.js.
- All from model knowledge, not checked against sources. 93 of the 300 notes carry a flag of some kind (a date or label that is the data's own, a change of label only, a thin record); 50 of those say the record is thin or that the border data's label, date or direction is doubtful or wrong for the place, among them: Guadeloupe drawn as Portuguese (1811), Gilgit under the Talpur label (1842 to 1860), Fujairah under the Qatar label (1905), Réunion as New Caledonia and French India (1848, 1856), Gotland passing to Denmark in 1333, the Gepids gaining Sirmium in 510, the Ankara district under Aq Qoyunlu and Germiyanid labels (1440 to 1463), Kaiserslautern under the Brandenburg label (1326).
- In the state histories, the border data's reference for "Cuban Nationalists" (1895 to 1899) points to Fidel Castro, which is wrong; the text says so. "Polish Armed Forces" (1918) is drawn around Babruysk and was written as the Polish First Corps there.
- Tests run: t2, t4, t9, t11, t21, t22, t23, no errors from the page (t11 logs Wikipedia refusing the sandbox). The rest were not run this round.
- This was the fifth of the ten agreed rounds of 300 notes and 88 histories.

## Round seventy

The user asked to continue with more histories and notes. Nothing else was changed.

- data/moves39.js, moves40.js (150 each; 5,236 of 6,350 border changes written, 1,114 left). The changes left are small (about 3,000 to 4,200 km² each). 168 of the 300 notes say the record is thin or that the border data's label, date or direction is doubtful or wrong for the place, among them: the upper Severn around Newtown passed among Powys, Gwynedd, Seisyllwg and Deheubarth (860 to 1040); Berga and Ribagorza labels on the Berguedà, Roussillon and the Solsonès; Mạc labels around Phan Rang (1653, 1677); Portuguese labels at Aden (1516 to 1547); Cabo Verde and French India labels on Grande Comore (1842, 1976); a Cape label on Freetown (1797) and on the Petite Côte of Senegal (1653); Yerevan passing to the Ottomans in 1636 (they lost it that year); land near Tilsit passing to Russia in 1807 and back in 1809; a point in today's Flevoland (1552), which was then sea.
- data/states34.js, states35.js (44 each): 1,112 of 1,551 states written; 406 of the states with border changes still without one. County of Nevers and Duchy of Sandomierz are left unwritten for tests/t9.js. Present states written this round: Second Republic of Austria, Republic of Panama, Czech Republic, United Arab Emirates, Republic of Serbia, Éire, Sierra Leone, Sri Lanka, Republic of Croatia, Kingdom of Bhutan; each points to its country page.
- Labels that do not fit their place are said so in the text: "Syrian Mujahideen" (one shape around Raqqa and Tal Abyad from 2014 to 2024, held in turn by the Islamic State, the Syrian Democratic Forces and Turkish-backed groups; the text stops at December 2024), "Merovingian Empire" and "Carolingian Empire" (drawn only in Provence, 710 to 723), "House of Ascania" (drawn around Zeitz and Altenburg), "Portuguese Africa" (Morocco, then Mozambique, then Angola), "Bessarabia" (passing to Moldavia in 1814, which did not happen).
- All from model knowledge, not checked against sources.
- Tests run: t2, t4, t9, t11, t21, t22, t23, no errors from the page (t11 logs Wikipedia refusing the sandbox). The rest were not run this round.
- This was the sixth of the ten agreed rounds of 300 notes and 88 histories.

## Round seventy-one

The user asked to continue with more histories and notes. One stale sentence was fixed; nothing else was changed.

- data/moves41.js, moves42.js (150 each; 5,536 of 6,350 border changes written, 814 left). The changes left are about 2,000 to 3,000 km² each. 139 of the 300 notes say the record is thin or that the border data's label, date or direction is doubtful or wrong for the place, among them: "Maynila" on central Okinawa (1521, 1572); "Free City of Lübeck" on Neubrandenburg (1806, 1871); "New Netherland" on Dutch Brazil near Recife (1659); "Earldom of Desmond" on Belfast and the Ards (1333); Dzungar, Bukhara and Qing labels on the Alay valley (1636, 1822); "Kingdom of Lunda" north of Luanda (1856); the Danube delta passing to the Ottomans in 1812 and 1836; Iraq gaining Iranian land in 1990, the year it gave land back; Hong Kong's New Territories in 1842 and its return in 2000; "Grand Duchy of Berg" in the Wetterau and near Saalfeld.
- data/states36.js (48) and states37.js (40): 1,200 of 1,551 states written; 318 of the states with border changes still without one. County of Nevers and Duchy of Sandomierz are still left unwritten for tests/t9.js. Present states written this round: Togo, Republic of Costa Rica, Bosnia and Herzegovina, Slovakia, State of Kuwait, Republic of Estonia, Republic of Armenia; each points to its country page. Swaziland points to Eswatini, and the Qatar Dynasty text to Qatar.
- Labels and dates that do not fit are said so in the text: the Revolutionary Roman Republic and the Ambrosian Republic drawn a year or more after they fell; the Sixteenth Dynasty of Egypt drawn near Memphis; the Qatar label's last outline at Fujairah; Slovakia and Estonia drawn as gaining from the Soviet Union in 1992; British Ceylon passing to the East India Company in 1815; the Republic of Florence label in Greece for the Acciaioli dukes of Athens; "Italian Nationalists" for the Sicilian revolution of 1848.
- **Wording fixed**: the source line at the foot of every state page still said the changes without a hand-written note were "matched automatically" to accounts, wars and battles. That matching was removed in round fifty-eight. It now says that where a change was chosen by hand as part of an account, the account is named, and otherwise the line says no note is written yet.
- All from model knowledge, not checked against sources. The present-day sentences in the seven present states were not looked up; they stop at what was known by mid-2026 and point to the country pages.
- Tests run: t2, t4, t9, t11, t21, t22, t23, no errors from the page (t11 logs Wikipedia refusing the sandbox). The rest were not run this round.
- This was the seventh of the ten agreed rounds of 300 notes and 88 histories.

## Round seventy-two

The user asked to continue with more histories and notes. Nothing else was changed.

- data/moves43.js, moves44.js (150 each; 5,836 of 6,350 border changes written, 514 left). The changes left are about 1,300 to 2,000 km² each and smaller. More than half of this round's notes say the record is thin or that the border data's label, date or direction does not fit the place, among them: "Grand Duchy of Berg" near Bamberg, Frankfurt, Obernburg, Vacha and Saalfeld; "Lohara Dynasty" (Kashmir) in Badakhshan; "Sukhothai Kingdom" in Nghệ An; "Kingdom of Spain" in Slavonia in 1540; "Earldom of Desmond" in County Wexford; "Confederation of the Rhine" at Memel; "Mali Empire" at Cacheu; Britain gaining Dhofar in 1898, 1900 and 1922; the state of Xu in 450 BC, sixty years after it ended. Places were found with the reverse_geocoder package (pip), which named the nearest town to each change's coordinates; a few islands (Natuna, Nicobar, Basilan) were placed by hand where it named a mainland town.
- data/states38.js and states39.js (44 each): 1,288 of 1,551 states written; 230 of the states with border changes still without one. County of Nevers and Duchy of Sandomierz are still left unwritten for tests/t9.js. Present states written this round: Solomon Islands, Republic of Guinea-Bissau, Lesotho, Equatorial Guinea, Republic of Albania, Republic of Moldova, Republic of Rwanda, Former Yugoslav Republic of Macedonia (now North Macedonia), Republic of Burundi, Belize, Republic of Djibouti, Republic of Fiji; each points to its country page. The Qatar label (1913 to 1972) points to the country page too.
- Labels and dates that do not fit are said so in the text: Lesotho taken from the "East Africa Protectorate", Rwanda and Burundi from the "Belgian Congo"; French India's largest outline on Madagascar; the Duchy of Styria's near the Brenner; Sai and Yin placed north of where they lay; the Electorate of Trier drawn only to 1618.
- All from model knowledge, not checked against sources. The present-day sentences in the twelve present states were not looked up; they stop at what was known by mid-2026 and point to the country pages. Guinea-Bissau's text stops at 2020 on purpose; check the country page for later events.
- Tests run: t2, t4, t9, t11, t21, t22, t23, no errors from the page (t11 logs Wikipedia refusing the sandbox). The rest were not run this round.
- This was the eighth of the ten agreed rounds of 300 notes and 88 histories.

## Round seventy-three

The user asked to continue with more histories and notes. Nothing else was changed.

- data/moves45.js, moves46.js (150 each; 6,136 of 6,350 border changes written, 214 left). The changes left are about 700 km² each and smaller. 138 of the 300 notes say the record is thin or that the border data's label, date or direction does not fit the place, among them: "Barghawata" for Suqut al-Barghawati's rule at Ceuta (1040, 1066); a Spanish hold at Kinsale from 1602 to 1609 and an English one at St. Augustine from 1702 to 1706, where both attacks failed within months; "Zengid" for the Salghurid conquest of Bahrain (1236) and an Ottoman Bahrain from 1556; "French Indochina" at Chandernagore (1956); "Grand Duchy of Berg" labels near Erfurt, Eisenach and in the Rhön; "Kuomintang" at Tianjin in 1917 and 1922; "Germiyanids" at Derbent (1385); Xu gaining or losing land at Zoucheng in 450 and 284 BC, long after Wu ended it; Ifni drawn near Agadir (1861, 1969); Calais passing to France in 1579 (it was 1558). Places were found with reverse_geocoder as before; the islands (Man, Menorca, Bahrain, Lemnos, Samos, Andros, Guam, Crete) were checked by hand.
- data/states40.js and states41.js (44 each): 1,376 of 1,551 states written; 142 of the states with border changes still without one. County of Nevers and Duchy of Sandomierz are still left unwritten for tests/t9.js. Present states written this round: El Salvador, Slovenia, the Bahamas, Lebanon, East Timor, Eswatini, Vanuatu, the Republic of Cyprus, Montenegro, Qatar, Jamaica, Luxembourg, the Gambia and Kosovo; each points to its country page, and Lebanon's names the 2026 fighting as being there. "British Overseas Territories" points to the territories' pages. "Palestinians" (1948 only) points to the Palestine country page.
- Labels and dates that do not fit are said so in the text: the Cispadane Republic drawn from 1800 to 1802 (it lasted from 1796 to 1797); Saxe-Altenburg drawn from 1806 (the duchy of that name dates from 1826); the "Principality of Regensberg" outline lies around Aschaffenburg; Xu drawn to 285 BC (it ended in 512 BC); Eswatini and the Gambia taken from the "East Africa Protectorate"; Kelantan from Johor; Negeri Sembilan from the Dutch East India Company; the Free City of Danzig's change with Lithuania in 1924; Ryukyu's changes with "Maynila"; the Phoenician colonies passing to Assyria; the Mecklenburg label naming Strelitz around Bützow.
- All from model knowledge, not checked against sources. The present-day sentences stop at what was known by mid-2026 and were not looked up.
- Tests run: t2, t4, t9, t11, t21, t22, t23, no errors from the page (t11 logs Wikipedia refusing the sandbox). The rest were not run this round.
- This was the ninth of the ten agreed rounds of 300 notes and 88 histories. One more round at that pace would finish the border notes and leave 54 states.

## Round seventy-four
- data/moves47.js: the last 214 border notes. Every one of the 6,350 border changes now has a written how-or-why line. All of these are small (about 700 km² and less). More than half say the border data's label, date or direction is doubtful or wrong, or that the record is thin: for example Tenochtitlan taking Amecameca in 1326 (the Chalca fell in 1465); Mrauk U taking the Irrawaddy delta in 1429; "Halych-Volhynia" in Crimea; a Theban hold in Ionia; New Netherland and "French Louisiana" on Tobago; "French Indochina" at the French concession in Tianjin; Finland gaining the Rybachy peninsula in 1944 (it lost it); Saint Kitts drawn at Saint Croix; Byzantines at Nice in 644; the Umayyads holding land at Poitiers after 732. Relabellings (Great Britain to United Kingdom, English to British, member states of the German Confederation and Empire) are called that. Places were found with reverse_geocoder as before; the islands (Malta, Elba, Kythira, Kos, Ikaria, Imbros, Thasos, Zakynthos, Skyros, Bute, Wight, Gorée, Tobago, Saint Martin, Okinawa) were named from the coordinates by hand.
- data/states42.js to states45.js (142 states): every state of the border data that has border changes now has a written history (1,518). The 33 states with no border changes (among them the Indus Valley, the Olmec, Teotihuacan, Kongo, Amalfi, Kanem and some present states such as Andorra, Monaco, Aruba and "Gaza/Hamas") still show the Wikipedia opening. tests/t9.js now uses Indus Valley Civilization and Teotihuacan as its unwritten examples in place of County of Nevers and Duchy of Sandomierz.
- Present states written this round point to their country pages and stop at mid-2026, not looked up: Cabo Verde, Trinidad and Tobago, Mauritius, São Tomé and Príncipe, Curaçao, Dominica, Bahrain, Barbados, Saint Lucia, Palau, Antigua and Barbuda, Saint Vincent, Singapore, Saint Kitts, Grenada, Malta; Northern Cyprus and "Russian-occupied territories" (which the border data draws over Transnistria) point to the Cyprus and Moldova pages.
- Labels and dates that do not fit are said so in the text: Maynila's outline near Okinawa; Kamerun drawn from 1868 (the German colony began in 1884); Chimor ending in 1187 (it fell to the Inca in about 1470); Dunoting drawn in the Pennines; Béarn called a county; Sobrarbe drawn as a kingdom, following a late legend; the Shunten dynasty following the old Ryukyu histories; Danish India's outline on the Nicobars; the Chaco and Aztec "regional systems" drawn as states.
- All from model knowledge, not checked against sources.
- Tests run: t1, t2, t4, t6, t7, t8, t9, t10 to t23; no errors from the page (t11, t12, t14, t15 and t17 log Wikipedia and Wikimedia refusing the sandbox, or a missing file on localhost).
- This was the last of the ten agreed rounds. Outstanding 0a (border notes) and 0 (state histories of states with border changes) are finished.

## Round seventy-five
- data/states46.js: histories for the last 33 states, the ones with no border changes (Indus Valley, Phrygia, Olmec, eight Janapadas, Zapotec, Teotihuacan, Classic Veracruz, Toltec, Amalfi, Cumans, Kanem, Orange, Nanzan, Andorra, Kongo, Monaco and the border data's "Kingdom of Monaco", Liechtenstein, San Marino, Frankfurt, Lichtenberg, Tangier, Seychelles, Micronesia, Aruba, Gaza/Hamas, Sint Maarten). Every one of the 1,551 states now has a written history; the Wikipedia fallback no longer shows for any state. From model knowledge, not checked; present states stop at mid-2026 and point to their country pages; Gaza's 2026 figures follow the Palestine country page (news of 30 November 2026). tests/t9.js still names Indus Valley Civilization and Teotihuacan; they now show as written.
- The guided tour no longer has the heading "No number and no ring…"; the unnumbered steps sit below a thin line (.tgplain).
- The Chart of states opens at zoom 3.375 (three presses of +), centred on the map's year.
- Hovering "Share of land held by states" or "Share of all land" shows a box explaining it (HMINFO in app.js); their plain title tooltips were removed.
- growSpan: a state with no outline the year before (a new name in the border data, such as Muscovy becoming the Tsardom of Russia in 1547) no longer grows in circles from its middle; it appears in one step, unless a watched account's route passes its land. Land gained by a state that already had an outline still fills in from its old frontier.
- Tests run: t2, t9, t13, t14, t16, t22, t23, and a check of the four changes; no errors from the page.

## Round seventy-six: false border changes (started)
Why there are false changes: Cliopatria gives names, outlines and dates. Who lost land to whom is worked out by build_borders.py, which counts land in a state's new outline that another state's outline covered the year before as passing from that state. It does not check whether the loser still holds the land afterwards, and it treats a new name for the same state as a new state taking all the old one's land.
- mvaudit/audit_moves.py measures, for every change, `kept` (share of the moved land the loser still holds in the year of the change) and `iou` (overlap between a new state's outline and its predecessor's outline the year before); output mvaudit/audit.json. Only 33 changes have kept >= 0.5 (overlapping outlines); 307 have iou >= 0.7.
- mvaudit/S.txt (the 307) and mvaudit/X.txt (288 changes whose note calls the border data wrong or unmatched) were read by hand; the decisions are in mvaudit/decisions.py by line number. 48 of the 307 are real takeovers or independence and keep their meaning (the British taking the Cape and Ceylon, the Normans taking England, the Catalan Company taking Athens, decolonisation).
- mvaudit/build_mvkind.py writes data/mvkind.js (WI.mvkind, key "year|gainer|loser" as in moves*.js): s same land under a new name or ruling house (435), o outlines overlap and nothing passed (30), x no such change happened (151), l a real change with a wrong name on one side (113), d doubtful (600, mostly notes that say the record is thin or the change doubtful). Notes that say "relabelling" become s. 5,021 changes are not classified (ordinary).
- app.js: m[7] holds the kind. mvReal() is true for ordinary, l and d. s, o and x get their own words (mvShort, moveText, KINDLAB in hover and box), are greyed (.mvodd) in every list, and are left out of the map's marks (unless the new switch "Also mark renamings and probable errors in the border data" under On the map is on), of the spreading conquests (growSpan), of the even pace (EVEN), of state summaries (stArc), of the land changes listed in a state's popup and of the state-to-state links (big1). l and d say "(a name here is wrong)" or "(doubtful)". The state box's source line explains this.
- Not changed: borders.json itself (rebuilding it would change keys that the 6,350 notes use).
- Tests: t2, t4, t6, t8, t9, t10, t11, t13, t16 and a check of Tsardom of Russia 1547 (now s, no mark, greyed in its list) and an x popup; no errors from the page.

## Round seventy-seven: false border changes (continued)
- Steps a and b of the plan, and a reading of every remaining note that itself remarks on the border data. 719 more changes classified; data/mvkind.js now marks 2,048 of 6,350 (s 695, o 30, x 219, l 336, d 768).
- mvaudit/list_a.py writes A.txt (205 changes into a state new in the border data, iou 0.4 to 0.7). 71 are s (dynasty changes and renamings such as Sui to Tang, Roman Republic to Empire, Sardinia to Italy, North German Confederation to German Empire), 1 x, 8 l, 11 d; the other 114 stay ordinary (conquests from outside, civil-war victories, splits such as the Roman Empire in 395, independence).
- B.txt: 86 unclassified changes between two labels of one empire, family or country; 31 s, 2 x, 7 l, 2 d.
- C.txt: the 1,267 remaining notes that mention the border data, a label, a renaming or an approximation. 474 only remark on a date and stay ordinary. Of the 793 read (C2.txt): 158 s, 65 x, 208 l, 155 d; the other 207 stay ordinary.
- Rules: a raid, claim or march drawn as held land and its "return" is x (the Huns in Anatolia 396 to 402, the Mongols in Poland 1241 to 1250, the Roman expedition into Arabia). An occupation drawn as the occupier's land is d, not x, so its mark stays (Soviet troops in eastern Europe and Afghanistan, American forces in South Vietnam).
- build_mvkind.py reads the three lists; the automatic wording pass no longer overrides a decision made by hand.
- No change to app.js. Tests: t2, t4, t6, t8, t9, t10, t11, t13, t16, and a check that the new kinds reach the page; no page errors.
- All of it rests on notes written from model knowledge; nothing was checked against sources.

## Round seventy-eight: false border changes (step c) and a look for the same kind of mistake elsewhere
- Step c of the plan. mvaudit/list_d.py writes D.txt: the unclassified back-and-forth pairs (a change and its return between the same two states within 40 years, centres within 400 km, areas within a factor of two): 440 pairs, 880 changes. All 880 notes were read. 141 are marked (decisions.py, D_X, D_L, D_D): 67 x (a raid, march, siege or camp drawn as held land, and its return), 2 l, 72 d (overlordship, tribute or a protectorate drawn as held land; an occupation under which the country's own government went on; a rebellion drawn with wide borders; a drawing the note calls approximate). The other 739 are real conquests, wartime occupations and revolts with their ends, and stay ordinary.
- data/mvkind.js now marks 2,189 of 6,350 (s 695, o 30, x 286, l 338, d 840). No change to app.js.
- Left ordinary on purpose: wartime occupations that lasted months or years and ended at a peace (Trajan in Mesopotamia, the Swedes in Germany, Napoleon in Russia and Portugal, Germany's occupations of 1940 to 1945).
- Other mistakes of the same kind found this round, none fixed yet:
  1. Dates. 528 notes say the border data's year for a change is early or late (450 of them otherwise ordinary). The change still plays in the border data's year. A fix would be a hand list of the right year per key, shown in the words and used for the mark.
  2. Cities. Twelve population figures in the Chandler and Modelski tables are almost certainly misprints or mixed-up places, and each draws a false collapse or boom: Palermo 1150 (125 people), Delhi 1375 (1,250,000), Philadelphia 1914 (17,600,000), Baghdad 1150 (10,000), Lahore 1600 (34,000), Delhi 1596 (8,000), Córdoba 900 (20,000), Nîmes 1399 and Narbonne 1378 (1,000 each), Inwa 1770 and 1800, St. Louis 1000 (this is Cahokia's figure under the modern city's name). 27 city names are used for more than one place.
  3. Hand links. 71 of the hand links in data/evmv.js point at changes now marked s, o or x. They are kept out of the spreading already; the lists inside account boxes still show them, greyed.
  4. Generic labels in the border data that are not states ("Greek City-States", "Holy Roman Empire Minor States", "Viking settlements", "Brythons", "Poles", "Sikhs", "Italian Nationalists" and others, 20 in all) each have a state box and a written history as if they were one state.
- Tests: t2, t4, t6, t9, t11, t13, t16; no page errors (t11 prints the sandbox's blocked Wikipedia fetch, as before).
- As before, all of it rests on notes written from model knowledge; nothing was checked against sources.

## Round seventy-nine: clean-up of what is already on the map (years, city figures, labels)
The user asked to put errors in existing material first, before any new coverage.
- **Right years for border changes.** mvaudit/list_y.py writes Y.txt: the 528 changes whose note says the border data's year is early or late. All were read; mvaudit/years.py gives the year for 394 of them where the note names one clearly (the other 134 say "the 1050s", "approximate", or name several years). data/mvyear.js (WI.mvyear) carries them; m[8] in app.js. The change still plays in the border data's year, because the outlines change then. Lists, the hover box and the popup now say "(happened in 1180; the border data shows it in 1188)" (mvHap). 63 are one year out, 252 are three years or more out, 16 are thirty years or more out.
- **City figures.** data/fixes.js, WI.ctdoubt: seven figures that look like misprints (Palermo 1150, Delhi 1375 and 1596, Philadelphia 1914, Baghdad 1150, Lahore 1600, Córdoba in Spain 900). The map no longer draws a collapse or boom to them (c[7] is the drawn series); the list of every figure in the popup keeps them, starred, with the reason. The St. Louis figure for the year 1000 is Cahokia's and has a note. Left as they are: Nîmes 1399 and Narbonne 1378 (real declines, figures too low to be sure) and Inwa (the capital did move away and back).
- **Labels that are not states.** WI.stlabel: 20 names of the border data that stand for many separate states or for a rising. Each state box says so under its title. Their written histories already said it.
- **Hand links to marked changes** (71): left as they are. The account does tell that raid or renaming; the change shows greyed with its label and is kept out of the spreading.
- tests/t24.js checks all three. Also run: t2, t4, t6, t9, t11, t13, t16, t21; no page errors.
- Not checked against sources: the years and the city notes come from model knowledge.

## Round eighty: the 840 doubtful border changes read again (step d), and a sample source check
- **Step d.** mvaudit/list_e.py writes E.txt: the 840 changes marked d. All were read a second time. 109 were moved: 38 to x (the note says plainly the change did not happen: the land stayed with the loser, the gainer never ruled there, the direction is the reverse of the treaty, or the writer knows of no event for it), 71 to l (a real change or real control with the wrong state named, or drawn in the wrong place). The other 731 stay d, which is what their notes say: the record is thin.
- data/mvkind.js now marks 2,189 of 6,350: s 695, o 30, x 324, l 411, d 729. Stage A's step e (the 4,161 never examined) and step f (showing the right name for the 411 l changes) are next.
- Tests: t24, t2, t4, t11 (t11's only error is the sandbox's blocked Wikipedia fetch, as before).
- **Sample source check** (the user asked for one before deciding whether the full check is worth about 40 rounds). 20 claims with a date or figure were drawn at random (seed 80) from the accounts, state histories, country histories and progressions: 8 account, 7 state, 5 country (mvaudit/ has no list; the script is in the round's reply). Eight were checked against the web:
  - Wrong: "Opium imports peaked about 1880, after which China grew its own" (revise8.js, opium_wars). The 1906 United States consular report gives 1888, at 82,613 piculs, as the high-water mark. Eight years out.
  - Imprecise: "five months of Dutch occupation in 1673" for Saint Helena (hand19.js, SHN). The Dutch took it on 1 January 1673 and the English retook it on 4 to 5 May: four months. The sources also differ by ten days because the two sides used different calendars.
  - Imprecise: "The Nigerian workers left in 1976" (hand14.js, GNQ). The withdrawal began in 1975 and ran into 1976; sources differ on whether they left or were expelled.
  - Right: the 1434 Swedish revolt, the VOC of 1602, 213 BCE for the burning of the books, Ngolo Diarra taking Segu in 1766, the Duan family in Yunnan to the Ming conquest of 1382, Faustin Soulouque's exile in Jamaica and death in Haiti in 1867, the First French Empire's 130 departments and 44 million people (Wikipedia dates the height 1812, the department list "circa 1811"), William's fleet of about 700 ships and 7,000 men (English Heritage: 700 to 800 ships; historians: 7,000 to 12,000 men, so the map takes the low end of a range).
  - One substantive error in eight checks. The sample is far too small to set a rate: one error in eight is consistent with anything from about 1 in 300 to 1 in 2. A usable figure needs about 100 claims, which is a round of its own.

## Round eighty-one: step e, first batch, and the right names shown (step f begun)
- **A screen before the reading.** Two scripts look for the marks of a false record instead of reading 4,161 notes blind.
  - mvaudit/overlap_test.py rebuilds every outline from borders.json's rings and makes the check build_borders.py never made: does the loser's own outline in the year of the change still cover the spot said to have passed? Only 38 of 4,102 do, so literal overlap is not where the false changes are.
  - mvaudit/list_h.py writes H.txt from two tests that do find them: **grew** (the loser's outline that year is no smaller than the year before, so the gainer takes land and the loser loses none, 303 cases) and **swap** (gainer new, loser gone, the land most of the loser: the shape of a renaming, 127). mvaudit/screen_e.py writes F.txt from weaker signals (far from the gainer's own outlines, a label with three or fewer records, a pair with eight or more changes); its first 150 lines were read and almost all were real, so F.txt is kept but set aside.
- **All 430 of H.txt read.** 90 marked: 29 s (a renaming, a union or a dissolution: Norway out of Denmark-Norway, Bavaria into the German Empire, South Yemen into Yemen, East Germany into the Federal Republic, Curaçao out of the Netherlands Antilles), 12 x (Cornwallis's camp at Yorktown as a British gain, the failed British attack on Buenos Aires, the Versilia that stayed Tuscan, a Japanese landing on the Fujian coast that withdrew within five months), 14 l, 34 d (tribute, protectorates, the Alaska panhandle lease, Oregon held jointly, Britain in Egypt), 1 o (the Hyksos and the Fifteenth Dynasty are one state drawn twice, so the second change is a double count). The other 340 are real and stay ordinary.
- data/mvkind.js now marks 2,279 of 6,350: s 724, o 31, x 336, l 425, d 763.
- **Step f begun: the right name is now shown.** data/mvname.js gives the right gainer or loser for 63 of the 425 l changes, taken from each note by hand. The label keeps the border data's name and adds the right one after it: "it was in fact taken from the Republic of Venice" for Thessaloniki in 1431, "it was in fact taken from the Picts" for Orkney, "the land in fact went to the Grand Duchy of Berg" for the Bergisches Land. MVNAME and mvRight in app.js; the hover box says only that the data names the wrong state and points to the note, to keep the map's text short.
- Tests: t24 (extended for the right names), t2, t4, t9, t11, t21; no page errors.
- Not checked against sources: the readings and the names come from the notes, written from model knowledge.

## Round eighty-two: borders.json rebuilt with the missing check, and the right state named for 329 changes
The user asked for fixes rather than marks, and agreed to the rebuild.
- **rebuild_moves.py** reads borders.json back, rebuilds every outline from its rings, and recomputes the list of border changes with the check build_borders.py never made: it subtracts the loser's own outline in the year of the change from the land said to have passed. Names, outlines, dates and the keys of the changes are untouched, so every note, hand link and mark carries over, and nothing is deleted.
  - 28 changes where the loser's outline that year still covers the land: the two outlines overlap and nothing passed. Marked 'o' at index 7 of the change, by the build itself.
  - 3 more where two changes of the same year to the same gainer claim the same ground: one piece of land cannot be lost by two states at once, so the smaller is the double count.
  - 18 changes where part of the land stayed with the loser: the area and the point now describe only what really passed, so the mark sits on the right ground.
  - app.js takes index 7 as the kind unless data/mvkind.js has a hand mark for that change, so the correction is in the build from now on and does not have to be rewritten by hand after any future rebuild.
  - The geometric faults are few. That is the round's other finding: the border data's outlines rarely contradict each other, so the false changes come from reading a renaming as a conquest or a raid as a conquest, which no script can tell apart. mvaudit/overlap_test.py's point test found 38, the area test 28, the double-count test 3.
- **The right state is now named for 329 of the 425 l changes** (data/mvname.js, up from 63): 102 where the gainer is wrong, 231 where the loser is wrong. All 362 remaining notes were read; the 96 left are ones whose note does not say which state is the right one. Examples: Alexander's Macedonian Empire for land the data gives to the Ptolemies in 331 BCE; the Britons for what Kent and Sussex are shown taking from "Anglo-Saxon England"; the Kingdom of Prussia for the four changes the data credits to the German Confederation in 1866 and 1870; Czechoslovakia for the two the data draws as the Soviet Union in 1992; the United States for western New Guinea in 1945. Where no state held the land, the line says so ("no state held it: the plain of Vic was empty and resettled from about 880").
- Tests: t24, t2, t4, t6, t9, t10, t21; no page errors.
- Not checked against sources: the names come from the notes, written from model knowledge.

## Round eighty-three: mechanical checks over the rest of the map, and the faults they found fixed
mvaudit/checks.py runs eight checks over the datasets the border work has not touched. Each fault it found is fixed at its source, so a rebuild keeps the fix; nothing is dropped from any dataset.
- **Eight battles dated far from the year in their own title.** Five were centuries or millennia out: the Pig War of 1859 was dated 2016, the siege of Chittorgarh of 1303 was dated 2018, the Grozny raid of 2004 was dated 2023, the battle of Kyiv of 1918 was dated 1923, and the actions at the Bluff of 1916 were dated to the year 2. Two sieges carried only their last year, and one battle of Thessalonica was five years out. The years now follow the title, which is the more reliable of the two (mvaudit/source_fixes.py, called from build_extra.py).
- **Seventeen records that ended before they began**, so no year satisfied both and they could not be drawn at all: three forts and fourteen units, among them the XVIII Airborne Corps raised in 1951 carrying the 1945 disbanding of the corps of the Second World War. The end year is dropped, the record runs from its start, and its line says so. They now show on the map for the first time (source_fixes.py, called from build_places.py).
- **Cities.** Ur stood twice at the same coordinates because names of two letters were left out of the matching; they now match. Chandler's St. Louis row carried a figure of 15,000 for AD 1000, which is Cahokia across the river; Chandler has a Cahokia row of its own, so the figure moved there and St. Louis now begins in 1800. The tables' second column (other names, and the American state) is carried through to the data and used in the label where a name is shared, so Springfield (Illinois), Springfield (Massachusetts) and Springfield (Ohio) are no longer three places reading as one, nor Brasov and Kronstadt, nor Gwalior and Lashkar. 1,725 cities, 10,252 figures.
- **Two more doubted city figures:** Nîmes in 1399 and Narbonne in 1378, each given as 1,000 between figures of 16,000 and 10,000, and 30,000 and 8,000. Both cities did decline badly; neither fell to a thousand. Left alone: Inwa's swings between 8,000 in 1755, 170,000 in 1770, 4,000 in 1800 and 125,665 in 1832 look like misprints but follow the court moving to Ava, away to Amarapura, and back.
- **Clean:** city series with years out of order, battles ending before they start, battles outside 3000 BCE to 2026, records or battles at zero coordinates, and route stops dated outside their account.
- Note on app.js: a city's c[7] is now the tables' second column and c[8] the series the map draws (c[7] held the drawn series in round seventy-nine). CTNAME, CTSHARE and REC are exported on window.wi for the tests.
- Tests: t24 (extended for the cities and the records), t2, t1, t4, t9, t21; no page errors.

## Round 84

Icon buttons explain themselves. Hovering any icon button in a box, on the timeline or on the chart now shows the map's own
small box with a line of plain text, instead of the browser's slow grey tooltip. It is one handler: the first time the pointer
reaches an element with a `title`, the text is moved to `data-tip` and the native tooltip is turned off, so nothing had to be
rewritten wherever these buttons are built, and buttons added later are covered too.

Nineteen battles moved before the Common Era. Some were stored with positive years, which put Second Punic War battles in the
200s CE and Alexander's sieges in the 300s. Two signs catch them and nothing else is touched: the battle's own title gives its
year as BC, as in "Siege of Rhodes (305–304 BC)", or every war it is listed under ended before year 1 and negating its year puts
it inside that war. Two Somme actions dated 13 and 27, the day of the month, were set to 1916 by hand. The rule lives in
`mvaudit/source_fixes.py`, so a rebuild keeps it.

Links that opened the wrong page. A single capitalised word that happened to match a name in the border data was linking to that
state however far away in time it sat: "Africa" in an account of the ice age opened a state of the 1150s, and "Song", "Arab",
"Latin", "Greek", "Spanish", "Jin", "Tibetan" and "Russian" opened states of their own. A single-word match more than 400 years
from the account being read now goes to Wikipedia instead. A few shortened state names that are also the name of a sea or a
region ("North Sea" for the North Sea Empire) no longer resolve at all. Across 3,175 links in 402 accounts, 166 wrong links
became 3, and all three are right: an account of Assyria that mentions what is now the United States, one of the Ottomans that
mentions the Roman Empire, and one of the Athabaskan peoples.

Two checks added to `mvaudit/checks.py`: battles dated outside the span of a war they are listed under (33 left, all cases where
the war list's years are narrower than the label's use, as with the Crusades past 1291 and the two Nine Years' Wars), and
battles far from the middle of the war they are listed under (86, every one checked so far a real distant theatre, such as the
Falklands and Cocos actions of the First World War). `mvaudit/lxcheck.js` holds the link check.

## Round 85

F.txt read to line 429. The list holds the 1,045 changes the weak-signal screen flagged on their geometry alone: the only
change of its year for that pair, land far from the gainer's other ground, or the same pair over and over. The flag is not a
doubt about the history, so each note has to be read. Lines 0 to 149 were read in round 78. Lines 150 to 429 were read here,
with two rules written down. A change is marked `x` where the note itself says no transfer took place, that the record does not
support one, or that an army raided and left: the Türk raid into Armenia in 629, the Arab force that beat the Byzantine governor
of Africa in 647 and went home on a tribute, the Mongol wings that crossed Silesia and Opole in 1241 and rode on to Hungary
within weeks, and three notes that say outright the record shows no change. A change is marked `d` where overlordship changed
but the land stayed under its own ruler: Tamna's submission to Silla, Smolensk's tribute to the Mongols after they passed it by,
Cilician Armenia's vassalage, the Georgian princes who accepted Arab overlordship and ruled themselves, the Eshrefids under
Mongol oversight, the Chandela kings who survived Khalji's raids in their hill forts, and the Portuguese trade agreement with
Kotte, which the data draws as 12,290 km² held. Splits of one state into parts stay ordinary, as in rounds 77 and 81.

Three marked `s`, the same land under a new name: the Buyids taking over the Abbasid caliphate's government in 945, the Pueblo
centre moving from Chaco to Aztec, and the Yuan dynasty's 14.5 million km² "gain" from the Mongol Empire in 1294, which was the
empire's division and the largest false change left on the map.

Two more right names: the Tang took Gilgit in 747 from the kingdom of Lesser Bolü, Tibet's ally, not from Tibet; and the land
held in England in 1216 went to Prince Louis of France as claimant to the English throne, not to the kingdom of France.

Marked so far: 2,297 of 6,350 (d 769, s 727, l 427, x 343, o 31).

## Round 86

F.txt finished. Lines 430 to 1,044 of the weak-signal list were read, by the rules written down in round 85. Eleven more
marked `x`, where the note says no transfer took place: Cortés landing on Cozumel for a few days in 1519, the French invasion
of Navarre beaten within months, Sheremetev's raids into Livonia in 1701 and 1702, the allied army that entered Madrid in 1706
and left within weeks, French troops that marched through Liège in 1757 with the note's own words "no annexation", the Qing
army that took Hanoi in December 1788 and was destroyed weeks later, the four-month French occupation of Tuscany in 1799,
Spain's promised but never occupied Santa Cruz de Mar Pequeña, the British columns that left northern Mozambique after the
armistice, and Lori, which the British made a neutral zone in 1919.

Twenty-four more marked `d`, where overlordship changed but the land stayed under its own ruler: Kakheti's and Imereti's
submissions, Macau's ground rent with Chinese sovereignty kept, the Russian-American Company's lease of the Alaska strip,
Fort Ross sold to a private buyer, the Miskito protectorate, the British residents and advisers in Negeri Sembilan, Perak,
Selangor, Pahang and Johor, the Sulu lease of North Borneo, Khiva's khan who kept his throne as a vassal, Nepal's tribute
after 1792, the Kazakh khan's acceptance of Russian protection in 1731, and the 1941 agreement under which the United States
defended Greenland while Denmark kept sovereignty, which the border data draws as 2.2 million km² of American land.

Seven more marked `s`: the Iberian Union of 1580, Tyrol passing to the emperor within the Habsburg family, the Swedish-
Norwegian union of 1814, the Iraq-Jordan federation of 1958, the merger of the two Yemens, German reunification, and the
dissolution of the Netherlands Antilles.

Seventeen more right names, among them Dutch Brazil for three changes the data calls New Netherland, the kingdom of Fetu for
the land under Fort Carlsborg, the Khorezm and Bukharan People's Soviet Republics for the Red Army's two client states of
1920, Prussia for Białystok, Sweden for Swedish Pomerania, and Republika Srpska for the land Dayton gave Bosnia.

Thirteen more collective labels explained in `WI.stlabel`, where one name in the border data stands for many separate
holdings: New France, the Portuguese Empire and Colonies, the Spanish Empire, the first French colonial empire, the Dutch and
British East India Companies, French and Danish India, the Jesuit missions, the khanates of the Caucasus, the Ceylon
kingdoms, the Albanian principalities, and the East Africa Protectorate, which the data uses for Nyasaland, both Rhodesias
and Bechuanaland as well as for Kenya. Seven more were added for collective labels met in the second half of the list.

Right names for the `l` changes (step f). Of the 96 that had none, 41 are now named, taken from what each change's own note
already said: the Pallavas for the Kadamba gain of 353, Ferghana's peoples for the Greco-Bactrian gain of 203 BCE, the
Seleucids for Tigranes in Cilicia, Southern Tang for two changes the data still calls Wu, the nawab of Bengal for the 24
Parganas, the East India Company for Delhi in 1805, the British army for three changes the data files under "British Africa",
the Arab forces of the revolt for the Wadi Araba in 1918, Soviet Russia for the Polish gains of 1920, and Tito's Yugoslavia
for the defeat of the Croatian fascist state. The 55 left say only that a label is doubtful or muddled without naming what is
right; those need outside sources and wait for the source check.

The changes nobody had looked at (step e). With F.txt done, the remaining 4,005 were screened on the words of their own
notes, for the five shapes the hand reading had shown produce false changes: a note that says no transfer took place, a raid,
a change of overlordship only, a lease, and a note that calls the border data's own moves or labels approximate or doubtful.
211 matched and all 211 were read: 6 marked `x`, 78 `d`, 1 `s` (the Meiji restoration) and 4 given right names, among them
the Shan hill states for Bayinnaung's gain from the Ming and the Bashkir clans for Russia's gain from the Nogai. The screen
is `mvaudit/screen_notes.py` and reruns in seconds.

One rule added: a note that calls the moves, the line, the drawing or the labels approximate or doubtful goes to `d`, while a
note that says only that the date is approximate stays ordinary, since a wrong date is handled by `data/mvyear.js`.

Marked so far: 2,434 of 6,350 (d 867, s 730, l 446, x 360, o 31). The 3,916 left have notes that read as ordinary conquests
and betray nothing mechanical; they can only be checked against sources.

## Round 87

Border changes play in the year they happened. The user agreed in round 86 to change the outline dates for this. Of the 394
changes whose note gives the right year (data/mvyear.js), 335 now play in that year. `retime.py` does it in borders.json.
Moving a state's whole outline from one year to another would drag along every other change that state makes that year, so only
the land of the one change is moved: if it happened earlier than the border data says, the part of that land the loser holds in
each stretch of years in between passes to the gainer; if later, the part the gainer holds passes back to the loser. The two
states' outlines are cut at each other's dates, so only land one state really holds in the border data is handed over and the
move never draws two states on the same ground. `mvaudit/retime_check.py` confirms it: in all 438 years touched, the ground drawn
under two states at once is no larger than before. Each moved change keeps its key (the border data's year at index 8 of the
change), so every note, link and mark still finds it, and the page says both years: "played in 1180, the year it happened; the
border data has it in 1188".

The 59 not moved, and why: 32 are marked as no real change (x, o, s), so no land passed; 17 would have left a state with no land
at all (the Republic of the Rio Grande, for one, existed only in the two years the data gives it, so moving its end to the year it
was crushed would erase it); 9 failed the check that the land was where the move assumes in the years between; 1 would have put
the land under a third state. These still say both years, as before.

What a reader sees: the Kingdom of Hungary now takes the Dalmatian coast from Byzantium in 1180 rather than 1188, the Mamluks take
the Ayyubid land in 1260 rather than 1241, Antioch in 1268 rather than 1272 and Acre in 1291 rather than 1294, Malta, Singapore and Grenada become independent in the year they did, and so on. 16 of
the 335 moves show less land changing hands at the new year than the change's own area, because only the part the holder had in
the border data in those years could pass.

Kept: borders.before_retime.json is not in the repo (it is the old borders.json, in git history at the previous commit).
rebuild_moves.py now refuses to run on a retimed file; run it on the old file, then retime.py again.

### Round 87, part two: a 100-claim source check

Before committing to some forty rounds of checking every sentence against sources, a random sample of 100 sentences was checked
to see how often the text is wrong. `mvaudit/sample_claims.py` (seed 87) drew 25 sentences each from the notes on border changes
(moves*.js), the state histories (states*.js), the country histories (hand*.js) and the long accounts (events*.js, revise*.js),
skipping sentences about the border data itself. Each was checked by web search; the verdict and the source for each are in
`mvaudit/sample100_verdicts.txt`, and the sentences in `mvaudit/sample100.txt`.

Result: 99 checkable (one sentence only says the record is thin). 87 right, 12 off, none wrong. "Off" means the main point
holds but a detail slipped: a year, a month, a figure, or two events run together. By group: border notes 5 off of 24, country
histories 4 of 25, accounts 2 of 25, state histories 1 of 25. All 12 are fixed in the text:

- 10 Eshrefid lands: went to the Karamanids and Hamidids (moves39.js)
- 17 Tavoy: taken December 1759 (moves27.js)
- 18 Byzantine Italy: late 960s (moves31.js)
- 22 Mansfeld died in August, before Esztergom fell (moves38.js)
- 24 the war began 1701; the Dutch held Saint Martin 1703-1706 (moves47.js)
- 30 the Cossacks came under Moscow in 1654 (states2.js)
- 52 Qatar 1907: nearly half of the 27,000 people, almost every man, worked the pearl banks (hand12.js)
- 56 Plain of Jars: set in place as early as 1240-660 BCE by a 2021 dating study, not 500 BCE-500 CE (hand9.js)
- 57 Delcy Rodriguez was sworn in as acting president (hand3.js)
- 58 Damascus taken in 634 or 635; accounts differ (hand3.js)
- 87 Stalingrad: encircled November 1942, surrender February 1943 (events4.js)
- 92 Mongolia: occupied by China 1919-1921 before the Soviet-backed revolution (events7.js)

What it means for the full check: about one sentence in eight has a slipped detail and none in this sample had the main point
wrong. The text has roughly 40,000 sentences (a rough count of sentence ends, including some about the border data itself), so
at that rate there are a few thousand small errors. The rate was highest in the border notes (about one in five) and the country
histories (about one in six), lowest in the state histories (one in 25). The full check is worth doing if exact dates and figures
matter; it will mostly correct details, not overturn stories. Starting with the border notes and country histories finds the
most errors per round. A sample of 100 is small: the true rate could be anywhere from about 7 to 20 per cent.

## Round 88

The user dropped the full source check ("skip the 40 rounds") and asked to go on with what is left. Next in their order is the depth
work: peoples without states (Outstanding 0b).

- **Peoples without states, third batch.** data/events12.js adds six accounts, 169 in all:
  - the Numic-speaking ancestors of the Paiute, Shoshone and Ute spreading across the Great Basin (about 1000 to 1500, migration);
  - Swedish and Danish-Norwegian settlers and officials moving into Sápmi, the Sámi land, up to the border treaty of 1751 and the closed
    border of 1852 (colonisation);
  - the Roma travelling from northern India to Europe (about 1000 to 1500, migration), with their slavery in Wallachia and Moldavia and the
    Nazi genocide in the aftermath;
  - the Mapuche holding the Biobío frontier against Spain and spreading over the Pampas, until Chile and Argentina took their land in
    1861 to 1885 (war);
  - the Japanese taking Ezo, the Ainu land, from Koshamain's rising in 1457 to the Hokkaido Former Aborigines Protection Act of 1899
    (colonisation);
  - the Makassan fleets sailing to Arnhem Land for trepang, about 1720 to 1907. These were trading voyages, not an invasion, so they get a
    new kind, "Seasonal voyages" (data/kinds.js `voyages`; KW, KCOL #5d7f84 and KLAB in app.js).
- Each has its line in data/scenes.js (marks only where a stop's own note says what happened), its figure in EFIG, and an entry in
  data/evmv.js. All six are empty: the border data has no change near Hokkaido, the Mapuche lands or Arnhem Land in these years, and the
  changes in the Sámi north are dynastic (Kalmar Union, Denmark-Norway, Sweden-Norway), not the settlement told here.
- The story text is from model knowledge, not checked sentence by sentence. The dates, figures and present-day facts were looked up on
  4 December 2026 (sources listed at the top of data/events12.js). Candidates left from the old list: the Turkic and Mongolic herders
  before their empires, the Yolngu as their own account. The Germanic peoples and the Nguni were dropped from the list because
  huns_goths and mfecane_zulu already tell them.
- Tests t2 (all 169 accounts open, no errors), t20 and t24 pass. t14 logs two 404s for resources not served by the test server
  (outside fetches); its checks pass.

## Round 89: the last peoples without states, and the corrected border build

The user reminded that this is a history map (they keep another map for events after 2020), and set the order: finish the peoples without
states and the border-data fix, then widen the map with more entries before the depth work.

**Peoples without states, last batch** (data/events13.js; 173 accounts in all):
- kipchak_steppe: the Oghuz, Pechenegs and Kipchaks (Cumans) moving west across the steppe, 750 to 1241 (migration). Tied by hand
  (data/evmv.js) to five border changes of the Kimek-Kipchak confederation and the Oghuz Turks; brings down the Magyars (895) and the
  Oghuz Turks (1055) in data/evfall.js.
- baltic_finnic: German crusaders, Denmark and Sweden conquering the Livs, Estonians, Finns and Karelians, 1198 to 1346 (conquest). Tied
  to three changes (the Sword Brothers at Lihula in 1227, Sweden's gains in Karelia in 1294 and 1326).
- banu_hilal: the Banu Hilal and Banu Sulaym sent into North Africa by the Fatimids, 1050 to 1200 (migration). No border change is
  theirs: the tribes held no land as a state.
- aotearoa_settlement: Polynesians settling Aotearoa around 1250 to 1300 and the Chatham Islands around 1500, to the Māori landing on
  the Chathams in 1835 (migration). No border data there.
- Each has its figure (EFIG), its line in data/scenes.js and its entry in data/evmv.js. Story text from model knowledge, not checked
  sentence by sentence; dates and figures looked up 4 December 2026 (sources at the top of data/events13.js).
- This finishes the candidate list. The Germanic peoples and the Nguni were dropped earlier because huns_goths, anglo_saxons and
  mfecane_zulu tell them.

**The border-data fix** (build_borders.py rewritten):
- The Cliopatria source (github.com/Seshat-Global-History-Databank/cliopatria, version of 24 November 2026) was downloaded and run through
  the same mapshaper line. The old build_borders.py reproduced the map's round-81 borders.json exactly (names, rings and changes) apart
  from the Qajar/Dutch East Indies swap, so the source has not changed under the map.
- The new build_borders.py makes the corrections while it works out the changes, instead of after:
  1. the loser's outline in the year of the change is taken off the land said to have passed (under 400 km2 left: kind 'o'; otherwise
     area and point from what really passed), and one piece of land lost by two states at once is counted once (what rebuild_moves.py
     did in round eighty-two);
  2. a state new in the border data taking land from a state that ends that year, with outlines overlapping 0.7 or more of their union,
     is marked 's' (a new name on the same land). In the hand review this rule was right for 245 of the 273 changes it catches today;
     the other 28 are real takeovers (Maurya over Nanda, the Normans in England). So with --old the mark is given only to changes the old
     file did not have, and data/mvkind.js still overrides it;
  3. the Qajar and Dutch East Indies records of 1895 to 1897 are swapped back, and a piece of Iran of about 13,000 km2 near Qom that the
     source also drew inside the Indonesian outline goes back to Iran;
  4. with --old, a change whose year or names moved in a newer source is matched to its old key (same two states, within 10 years and
     about 500 km) and written to data/mvalias.js, which app.js and mvaudit/build_mvkind.py read, so notes follow the change; what cannot
     be matched is listed in mvaudit/rebuild_report.txt.
- Checked end to end: new build_borders.py --old, then retime.py, gives the same 6,350 changes as the current borders.json field for
  field, and the same outlines except the two Qajar and Dutch East Indies records of 1895 to 1897. That file is now borders.json, so the
  piece of Iran is no longer drawn as Dutch land.
- rebuild_moves.py and fix_qajar_dei.py are kept for the record and marked as no longer needed. Order after any future rebuild:
  mapshaper, build_borders.py --old, retime.py, build_places.py, mvaudit/build_mvkind.py, build.py.
- Tests: t2 (all 173 accounts open), t6, t20, t24; no errors from the page.

## Round 90: widening the map, first batch

Per the user's order (round eighty-nine), the map is widened with new entries before the depth work. data/events14.js adds six accounts,
179 in all, chosen to spread across periods and continents:
- justinian_reconquest: Belisarius and Narses retake Vandal Africa, Ostrogothic Italy and south-east Spain, 533 to 555 (conquest).
  Tied to seven border changes of the Eastern Roman Empire against the Vandals, Ostrogoths and Visigoths; brings down the Vandal Kingdom
  (534) and the Ostrogothic Kingdom (553).
- ghaznavid_india: Mahmud of Ghazni's raids into northern India, 1001 to 1027 (raid). The border data shows no Ghaznavid gain in India
  in these years, so no change is tied.
- mali_empire: Sundiata defeats Sumanguru at Kirina and founds the Mali Empire, to Mansa Musa (conquest). Tied to the two 1236 changes
  from Sosso and Takrur; brings down Sosso (1235).
- crimean_war: 1853 to 1856 (war). Tied to Austria's occupation of the principalities and southern Bessarabia going to Moldavia.
- boer_wars: Majuba 1881 to Vereeniging 1902 (war). Tied to the two 1900 changes, which scramble_africa also holds; brings down both
  republics.
- bangladesh_1971: the war of independence (revolt). Tied to the border data's change of 1973.
- Candidate border changes were read with a short script over borders.json (gainer's name by regular expression, the account's years,
  with the hand mark from data/mvkind.js and any account already holding the change); the ones kept are listed above.
- Story text from model knowledge, not checked sentence by sentence; key dates and figures looked up 4 December 2026 for four of the six
  (sources at the top of data/events14.js); the Justinian and Bangladesh dates were not looked up this round.
- Tests: t2 (all 179 accounts open, no errors), t20, t14 (its one 404 is an outside resource the test server does not serve, as before).
- HANDOFF.md now lists the candidates for further widening under Outstanding W.

## Round 91: widening the map, second batch

data/events15.js adds six accounts, 185 in all, spread across periods and continents:
- kush_egypt: Piye's conquest of Egypt from Napata (about 728 BCE), the Kushite Twenty-fifth Dynasty, and its expulsion by Assyria to 656
  BCE (conquest). Tied (data/evmv.js) to the border data's two changes of -700, Kush taking the Twenty-second and Twenty-third Dynasties'
  land; brings both down (data/evfall.js, -715, Shabaka's direct rule). The Assyrian change of -675 stays with assyria.
- peloponnesian_war: 431 to 404 BCE (war). No change tied: the border data draws the Greek cities as one "Greek City-States" record in
  these years, and its two changes of -404 (Carthage in Sicily, the Bosporus) are other wars.
- magyar_conquest: the Magyars cross the Carpathians in 895, take the basin and raid Europe until the Lechfeld in 955 (conquest). Tied to
  six changes: Hungary's gains from Great Moravia (896), the East Franks (900, 911), Bulgaria (900) and Nitra (911), and Germany's gain
  from Hungary in 960 after the Lechfeld. Left out: 896 and 898 Hungary/Bulgaria at 29.6 E 46.3 N, which is Etelköz, the land the
  Magyars lost, drawn the wrong way round; 896 Magyars to Principality of Hungary (a renaming, s); the 926 and 947 d changes. Brings down
  Great Moravia (906).
- khmer_champa: Suryavarman II's capture of Vijaya (1145), the Cham sack of Angkor (1177), Jayavarman VII's conquest of Champa (1190 to
  1203) and the Khmer withdrawal (1220) (war). Tied to 1206 Khmer Empire from Chámpa and 1220 Chámpa from the Khmer Empire.
- portugal_ndongo: Luanda founded (1575), the wars on Ndongo, Queen Njinga in Ndongo and Matamba, Mbwila (1665) and the fall of Pungo
  Andongo (1671) (colony). No change tied: the border data has no Ndongo or Matamba, and its only change in the area (1582, Spain and
  Portuguese Africa) is the union of the crowns, marked s.
- chaco_war: 1932 to 1935 (war). Tied to the border data's 1936 change, Paraguay from Bolivia.
- Each has its kind (data/kinds.js), figure (EFIG: bowman, spartan, cavalry, elephant, conqueror, walking-scout), line in data/scenes.js
  (marks only where a stop's own note says what happened) and entry in data/evmv.js. Candidates were read with a short script over
  borders.json (gainer or loser by regular expression, the account's years, an optional bounding box, with the hand mark from
  data/mvkind.js and any account already holding the change); it is not kept in the repo.
- Story text from model knowledge, not checked sentence by sentence. Key dates and figures were looked up on 4 December 2026 (sources at
  the top of data/events15.js). Present-day sentences not looked up are listed there too: the Khartoum museum looting, Cham numbers in
  Vietnam, the Khmer Rouge tribunal's verdict on the Cham, Kimbundu words in Brazil, the Ayoreo.
- tests/t25.js (new): the six accounts open with all sections, play with a route, pins and a figure group, and carry their ties; pictures
  in tests/r91_*.png. Tests t2 (all 185 accounts open, no errors), t20, t24 and t25 pass.

## Round 92: widening the map, third batch

data/events16.js adds six accounts, 191 in all, chosen for the thin regions (Central Asia, Africa and Arabia, pre-Columbian America,
South Asia, East Asia) and spread across periods:
- kushan_empire: the Yuezhi driven west by the Xiongnu (170s or 160s BCE), their taking of Bactria, Kujula Kadphises uniting the clans
  (about 30 CE), Kanishka (from about 127 CE), and the Sasanian conquest of Bactria (230s to 240s) (conquest). Tied to nine changes: the
  Xiongnu and Wusun gains from the Yuezhi (-170), the Yuezhi gains from the Greco-Bactrian Kingdom (-144, -126), the Kushan gains from the
  Indo-Parthians and Indo-Scythians (51, 91), and Kashgar from the Han (117). Left out: 51 Kushan from Dayuan (Fergana; the account does
  not cover it), 30 Kushan from Yuezhi (a renaming, s), 215 Satavahana (d), the 238 split and the 260 Sasanian changes.
- aksum_himyar: Najran (523), Kaleb's invasion (about 525; the dates are argued over), Abraha, the Year of the Elephant, and the Persian
  conquest of Yemen (about 570) (conquest). Tied to 534 Axum from Himyar (the border data's date for the 525 conquest) and 577 Sasanian
  from Axum. Brings down the Himyarite Kingdom (525).
- teutonic_prussia: the Prussian crusade from 1230, the great uprising (1260 to 1274), Danzig (1308), Grunwald (1410), the Thirteen
  Years' War and the Second Peace of Thorn (1466), and the duchy of 1525 (conquest). Tied to twelve changes from 1236 to 1468. Left out
  to baltic_finnic's ground: 1241 Livonian Brothers and Novgorod, 1352 Denmark; Gotland (1402 Denmark, 1415 Kalmar Union); 1333 Masovia
  (d); 1422 Livonian Conference (s). No state falls: the border data has no record of the Old Prussians.
- maya_conquest: Alvarado in highland Guatemala (1524 to 1525), the Montejos in Yucatán (Mérida 1542, the revolt of 1546 to 1547),
  Landa at Maní (1562) and Nojpetén (1697) (conquest). Tied to 1526, 1529 and 1547 Spanish Empire from the Later Mayan City-States and
  1700 (key year; it plays in 1697) Spanish Empire from the Itza. Left out: 1519 (x), 1547 Itza (d), 1670 English (l). Brings down the
  Itza (1697).
- maratha_mughal: Shivaji (1646 to 1680), Aurangzeb in the Deccan (1681 to 1707), Bijapur (1686), Golconda (1687), Sambhaji (1689),
  Jinji (1698), and the Maratha rise to 1737 (war). Tied to 1687 Mughal from Bijapur and Golconda, 1691 Mughal from Maratha, 1718
  Maratha from Mughal. Left out: 1662 Mughal from Bijapur near Pune (Shaista Khan's occupation, but drawn under Bijapur's name), 1687
  Mughal from Maratha (d), 1706 Portuguese from Mughal (48,280 km² inland; not a real change). Brings down Bijapur (1686) and Golconda
  (1687).
- taiping_rebellion: Jintian (1851) to the fall of Nanjing (1864) (civil). Tied to all seven Taiping and Qing changes from 1853 to 1865.
  Brings down the Taiping Heavenly Kingdom (1864).
- Each has its kind (data/kinds.js), figure (EFIG: cloaked-figure-on-horseback, galley, mounted-knight, conqueror, cavalry, pikeman),
  line in data/scenes.js and entries in data/evmv.js and data/evfall.js. Candidates were read with the same short script as round
  ninety-one (not kept in the repo); every tied key was checked against borders.json.
- Story text from model knowledge, not checked sentence by sentence. Key dates and figures were looked up on 4 December 2026; sources and
  the sentences not looked up are listed at the top of data/events16.js.
- tests/t26.js (new, a copy of t25 for the new ids): the six open with all sections, play with a route, pins and a figure group, and
  carry their ties; pictures in tests/r92_*.png. Tests t2 (all 191 accounts open, no errors), t20, t24, t25 and t26 pass.

## Round 93: widening the map, fourth batch

data/events17.js adds six accounts, 197 in all:
- lombards_italy: the Gepids destroyed (567), the crossing into Italy (568), Pavia (572), Rothari (643), Ravenna (751), Pippin (754,
  756) and Charlemagne at Pavia (774) (conquest). Tied to thirteen changes: Gepids (567), the Avars taking Pannonia (569), the Lombard
  gains from the Eastern Romans (569 to 751) and the Papal States' gains (757, 763). Left out: the 587 and 741 to 755 duchy records (s
  or d; 750 Byzantine from Lombards is a back-and-forth of the border data), 775 Franks (held by charlemagne). Brings down the Gepids
  (567).
- teotihuacan_maya: Siyaj K'ahk' at Tikal (378), Tikal's defeat (562), Dos Pilas, and Tikal's victory over Calakmul (695) (war). No
  change tied: the border data draws the Maya lowlands as one "Mayan City-States" record.
- ming_vietnam: the Ming conquest (1406 to 1407), Jiaozhi, the Lam Sơn rising (1418), Chi Lăng (1427), Lê Lợi crowned (1428)
  (conquest). Tied to 1407 Ming from Đại Việt and 1429 Lê from Ming. No state falls: the border data's Đại Việt record runs on to 1833.
- war_of_pacific: Antofagasta (1879) to the truce with Bolivia (1884) (war). Tied to 1880 Chile from Peru, 1885 Peru from Chile (the end
  of the occupation) and 1905 Chile from Bolivia (the treaty of 1904). The 1904 and 1929 treaties are told in the text, not drawn as
  stops, since they fall after the account's years.
- adwa_1896: Massawa (1885), Wuchale (1889), Amba Alagi, Mekele and Adwa (1896), the Treaty of Addis Ababa (war). No change tied: the
  only candidate, 1890 Italian Africa from Ethiopia, belongs to scramble_africa.
- balkan_wars: the First and Second Balkan Wars, 1912 to 1913 (war). Tied to eleven changes: the five Ottoman losses of 1912 and the six
  changes of 1913. Left out: 1912 Bulgaria from Serbia (l), 1911 Montenegro (s).
- Kinds, figures (EFIG: swordman, pikeman, guards, iron-hulled-warship, walking-scout, cannon), scenes, evmv and evfall as before; every
  tied key checked against borders.json; every from/to link checked against the account ids.
- Story text from model knowledge, not checked sentence by sentence; key facts looked up 4 December 2026; sources and unchecked
  sentences listed at the top of data/events17.js.
- tests/t27.js (new, a copy of t26 for the new ids); pictures in tests/r93_*.png. Tests t2 (197 accounts, no errors), t20, t24, t26 and
  t27 pass.

## Round 94: widening the map, fifth batch

data/events18.js adds six accounts, 203 in all:
- gupta_empire: Samudragupta's conquests in the north, his southern march to Kanchi with its kings captured and released, Chandragupta
  II's Vakataka marriage and his war on the Western Satraps, ending about 409 (conquest). Tied to 378 Gupta from the Yaudheyas and 410
  Gupta from the Western Satraps. Left out: the 347 and 353 changes, which the border notes themselves say were tribute or a march, not
  land held; 490 Hephthalites (held by hephthalites). Brings down the Yaudheyas (378) and the Western Satraps (409).
- bulgar_balkans: the Khazar break-up of Old Great Bulgaria, Ongal (680), the recognition of 681, Tervel, Krum and Nikephoros (811),
  Boris's baptism, Simeon, Achelous (917) and Serbia (924), to the peace of 927 (conquest). Tied to twelve changes from 674 to 926.
  Left out: 633 and 656 (before the account's years), the d and x changes with the Franks, Byzantines and Magyars, 900 (held by
  magyar_conquest), and everything after 927. Brings down Serbia (924).
- mutapa_state: Great Zimbabwe's decline, Mutota and Matope, the Portuguese at Sofala, Sena and Tete, Silveira's death, Barreto's failed
  expedition, and the vassal treaty of 1629 (conquest). No change tied: the border data draws no state on the Zimbabwe plateau before British rule in the 1890s.
- dutch_revolt: the image-breaking of 1566 to the Peace of Münster, 1648 (revolt). Tied to 1579 Union of Utrecht from Spain, 1582 Spain
  from the Union (Groningen), 1588 Spain from the Republic (Deventer), 1595 and 1600 (Maurice's campaigns) and 1632 (the Meuse
  campaign). Left out: the 1582 relabel (s), 1595 Bentheim and 1648 Upper Guelders (d), 1609 near Bruges, the Swedish and French changes.
- mexican_revolution: Madero's call of 1910 to Carranza's death in 1920 (civil). No change tied: the border data has none in Mexico.
- chechen_wars: Dudayev's declaration of 1991 to the end of the operation in 2009 (war). Tied to 1992 Chechnya from the Soviet Union
  (also held by soviet_breakup), 1996 Russia from Chechnya, 2000 Chechnya from Russia (the border data's late drawing of Khasavyurt) and
  2006 Russia from Chechnya. Brings down the Chechen Republic (2000). Its Around You Today was looked up for late 2026 (Kadyrov still in
  post on 24 November 2026, reported ill; sources in the file's header).
- Kinds, figures (EFIG: elephant, cavalry, guards, galleon, cloaked-figure-on-horseback, tank), scenes, evmv and evfall as before; every
  tied key checked against borders.json; every from/to link checked against the account ids.
- Story text from model knowledge, not checked sentence by sentence; key facts looked up 4 December 2026; sources and unchecked
  sentences listed at the top of data/events18.js.
- tests/t28.js (new, a copy of t27 for the new ids); pictures in tests/r94_*.png. Tests t2 (203 accounts, 1,079 entries opened, no
  errors), t20, t24 and t28 pass. t20 crashed the headless browser once when run straight after t2 and passed when run alone.

## Round 95: widening the map, sixth batch

data/events19.js adds six accounts, 209 in all:
- scythians: the Scythians take the steppe north of the Black Sea, ride into the Near East in the 600s BCE (Herodotus's 28 years, ended
  by Cyaxares's feast), turn back Darius in 513 BCE, lose King Ateas to Philip II in 339 and destroy Zopyrion's army at Olbia in 331, and
  are pushed into Crimea by the Sarmatians; ends with Diophantus of Pontus about 107 BCE (conquest). No change tied: the border data's
  Scythia changes are Greek colonies (l or d) and the Indo-Scythian changes belong to the Saka in the east. Brings down Scythia (-250, date
  approximate; the border data ends it at -224).
- hussite_wars: Hus burned (1415), the defenestration (1419), Žižka's wagon forts, five crusades, the raids under Prokop, Domažlice
  (1431), Lipany (1434) and the Compacts of 1436 (war). No change tied: the border data has none for Bohemia in these years except
  Lower Lusatia (s or d).
- spanish_succession: 1700 to 1714 (war). Tied to 25 changes from 1702 to 1713 (campaigns and the Utrecht transfers). Left out: the 1700
  changes (Ryswick returns), 1702 Prussia (s), Detroit, the x changes, 1702 Savoy (d), 1706 England near Barcelona (l), the 1709 renamings
  (s), 1713 Spanish Netherlands (l), 1713 Spain near Barcelona (d), 1713 Prussia from Sweden (Great Northern War). No state falls: the
  border data's Pro-Habsburg Spain ends in 1708, so its fall in 1714 would draw the wrong outline.
- italy_libya: the Italo-Turkish war (1911 to 1912), the Sanusi rising, the reconquest, the camps of 1930 to 1933, Kufra and the hanging of
  Omar al-Mukhtar (colony). Tied to 1912 Italian Africa from Ottoman Tripolitania (also held by scramble_africa), 1912 Rhodes, 1926 Jaghbub
  and 1930 the inland desert (l; the note tells the Kufra conquest). Left out: 1920 Fezzan border (treaty), 1936 Sarra triangle. Brings
  down Ottoman Tripolitania (1912).
- biafra_war: the coups and pogrom of 1966 to the surrender of 15 January 1970 (civil). No change tied: the border data has no Biafra.
- sino_indian_1962: the Aksai Chin road (1957) to the ceasefire and withdrawal (1962) (war). No change tied: the border data has none.
- Kinds, figures (EFIG: archer, old-wagon, cannon, plane-pilot, rifleman, rifleman), scenes (marks only where a stop's own note says
  what happened), evmv and evfall as before; every tied key checked against borders.json; every from/to link checked against the ids.
- Story text from model knowledge, not checked sentence by sentence; key facts looked up 4 December 2026; sources and unchecked sentences
  listed at the top of data/events19.js. The present-day sentences on Gibraltar, Libya, Nnamdi Kanu, the India-China border and the
  Scythian gold were looked up for 2026.
- A fault found on the way: the figure "walking-scout", used as the foot soldier of every movement from 1900 to 1940 (FOOT in app.js) and
  as the icon of adwa_1896, chaco_war and bangladesh_1971, is a walking robot from game-icons, not a person. Game-icons has no rifleman
  (its "rifle" is a bullet), so a composite figure FIG.rifleman (app.js, beside FIG.herders) puts skoll's musket (added to data/figures.js)
  across delapouite's walking man. It replaces walking-scout everywhere. Not seen on a real screen.
- tests/t29.js (new, a copy of t28 for the new ids); pictures in tests/r95_*.png. Tests t2 (209 accounts, 1,085 entries opened, no
  errors), t20 (run alone), t21, t24, t25, t28 and t29 pass.

## Round 96: widening the map, seventh batch, and a new Occupation figure

data/events20.js adds six accounts, 215 in all:
- celtic_invasions: Gauls cross the Alps (about 400 BCE), the Allia and the sack of Rome (390 by the Roman count, probably 387), Sentinum
  (295), the Senones driven out (283), Bolgios and Brennus in Macedon and Greece (279), Tylis, the crossing into Asia (278), the battle of
  the elephants, Galatia, Attalus I, Telamon (225), Clastidium (222), Manlius Vulso and Bononia (189) (conquest). Four tracks: Italy,
  the Balkans, Anatolia, Italy again. Tied to -279 Galatia from the Seleucids, the border data's only Celtic change.
- heraclius_khosrow: the Roman-Persian war of 602 to 628 and the Cross's return in 630 (war). Tied to 11 changes from 612 to 629 (the
  Persian conquests, Heraclius's reconquest, the Türks in the Caucasus, the Ghassanids). Left out: 602 the Lakhmids (abolished by Khosrow,
  not this war), the Avar and Lombard changes, 623 Visigoths, the d and x marks of 623, 626, 627 and 629, 630 the Türks (after the peace).
  No state falls.
- sengoku_unification: the Ōnin War (1467) to the fall of Osaka (1615) (civil). Tied to 1572 Lake Biwa from the Ashikaga and 1602 the
  Tokugawa redistribution. Left out: 1468 and 1600 (s), Korea (japan_korea_1592), Ryukyu (x and d). Brings down the Ashikaga Shogunate
  (1573; the border data ends it in 1571, so its last outline is drawn).
- american_civil_war: Lincoln's election (1860) to Juneteenth (1865) (civil). Tied to all six Confederate changes, 1861 to 1866. Brings
  down the Confederate States of America (1865).
- uganda_tanzania: Amin's coup (1971) to the end of the war at the Sudan border (June 1979) (war). No change tied: the border data has none.
- rwanda_1990: the RPF invasion (1 October 1990), Arusha (1993), the genocide (April to July 1994), Kigali (4 July) and the flight to
  Goma (civil). No change tied: the border data's only change here (1996 Zaire to DRC, s) belongs to congo_wars.
- Kinds, figures (EFIG: swordman, cavalry, pikeman, rifleman, tank, rifleman), scenes (marks only where a stop's own note says what
  happened), evmv and evfall as before; every tied key checked against borders.json; every from/to link checked against the ids in the
  page (all present).
- Story text from model knowledge, not checked sentence by sentence; key facts looked up 5 December 2026; sources and unchecked sentences
  listed at the top of data/events20.js. Present-day sentences looked up for 2025 and 2026: the Supreme Court's birthright citizenship
  ruling (30 June 2026), the Army base names (2025), Juneteenth, Uganda's election (January 2026), Tanzania's election and killings
  (October 2025, anniversary October 2026), Kagame's 2024 election, the Washington agreement (June and December 2025) and the Congo-M23
  roadmap (August 2026), Welsh speakers (2021 census).
- Occupation figure (the user said yes in round ninety-six): static-guard, an abstract hooded shape, is replaced by FIG.sentry, a
  composite in app.js of delapouite's standing person and skoll's musket held upright. Composite parts may now carry a fifth number, a
  turn in degrees about the part's middle (figPaths composites: translate, scale, then rotate about 256,256); existing composites are
  unchanged. Used in KFIG.occupation and the icon list. Seen only in test pictures.
- tests/t30.js (new, a copy of t29 for the new ids); pictures in tests/r96_*.png. Tests t2 (215 accounts, 1,091 entries opened, no
  errors), t20 (run alone), t21, t24 and t30 pass.

## Round 97: widening the map, eighth batch

data/events21.js adds six accounts, 221 in all:
- mamluk_ilkhanate: Ain Jalut (3 September 1260) to the peace with Abu Said (about 1323): Baybars, the sack of Sis (1266), Antioch (1268),
  Elbistan and Kayseri (1277), the second battle of Homs (1281), Ghazan's invasion, Wadi al-Khazandar (1299) and Damascus (1300), Marj
  al-Saffar (1303), al-Rahba (1312) (war). Two tracks. Tied to 1260 Syria from the Ayyubids (key 1241) and 1268 Antioch (key 1272). Left
  out: 1260 Mongol Empire from the Mamluks (x, held by mongol_baghdad), 1260 Cilician districts (the Mongol conquest), 1272 Mamluks from the
  Mongol Empire (x), Tripoli, Jerusalem and Acre (the Crusades), Makuria (d), the Delhi "Mamluk Dynasty" changes, the 1305 Anatolian
  beyliks. Brings down the Principality of Antioch (1268).
- italian_wars: Charles VIII's crossing (September 1494) to Cateau-Cambrésis (April 1559) (war). Three tracks. Tied to 16 changes from
  1497 to 1564 (Ticino, Milan, Naples, Genoa, Piedmont and Savoy, Siena, Corsica, the 1559 returns). Left out: the Del Carretto lands near
  Cosseria and Finale (d and x), Bazzano (l), the Natisone valleys (l), Neuchâtel (outside Italy), Vaud (Bern's war), Elba, the x changes of
  1529, 1540 and 1564, the Ottoman change in Slavonia. Brings down the Duchy of Milan (1535; the border data ends it in 1539).
- greek_independence: Ypsilantis (March 1821) to Otto's landing (February 1833) (revolt). Three tracks. Tied to eight changes from 1822 to
  1834 (the Peloponnese, Ibrahim, Navarino, Attica, the 1830 and 1832 borders, Crete). Left out: 1824 and 1825 (d), 1834 the renaming to a
  kingdom (s). No state falls.
- spanish_civil_war: the coup of 17 July 1936 to 1 April 1939 (civil). Three tracks. Tied to the two Nationalist changes of 1936 (keys 1936
  and 1938). Left out: 1939 Francoist Spain (s). Brings down the Second Spanish Republic (1939; the border data ends it in 1938).
- western_sahara: Morocco's crossing (31 October 1975) and the Green March to the ceasefire (6 September 1991) (war). Three tracks. No
  change tied: the border data has none for Western Sahara in these years.
- syrian_civil_war: Daraa (March 2011) to Turkey's invasion of the border strip (October 2019) (civil); the years after are told in words.
  Three tracks. Tied to 2014 Syrian Mujahideen from the Syrian Arab Republic, the border data's only change. No state falls.
- Kinds, figures (EFIG: cavalry, pikeman, rifleman, rifleman, walk, tank), scenes (marks only where a stop's own note says what happened),
  evmv and evfall as before; every tied key checked against borders.json; every from/to link and every scene mark checked against the ids
  and stops. western_sahara and syrian_civil_war have no outgoing links (to: []).
- Story text from model knowledge, not checked sentence by sentence; key facts looked up 5 December 2026; sources and unchecked sentences
  listed at the top of data/events21.js. Present-day sentences looked up for 2025 and 2026: Spain's election of 29 November 2026 (PP 132,
  Vox 52) and the parties' pledge to repeal the Democratic Memory Law, exhumations and Cuelgamuros (November 2025), resolution 2797 (31
  October 2025), the Western Sahara talks of 2026 and the Secretary-General's report of 1 October 2026, Syria's transitional government,
  the SDF fighting and ceasefire of January 2026, refugee returns to February 2026, al-Hol in late 2025.
- tests/t31.js (new, a copy of t30 for the new ids); pictures in tests/r97_*.png. Tests t2 (221 accounts, 1,097 entries opened, no
  errors), t20 (run alone), t21, t24 and t31 pass.

## Round 98: widening the map, ninth batch

data/events22.js adds six accounts, 227 in all, finishing the candidate list of round ninety (the First Sino-Japanese and Russo-Japanese
wars were left out: japan_empire already tells both, Tsushima included):
- wars_of_roses: St Albans (22 May 1455) to Stoke Field (16 June 1487) (civil). Two tracks. No change tied: the border data has none in
  England in these years. No state falls.
- great_turkish_war: Kara Mustafa's march (1683) to Karlowitz (26 January 1699): Vienna, the Kahlenberg, Buda, Mohács, Belgrade, the Serb
  migration of 1690, Slankamen, Zenta; Venice in the Peloponnese and the Parthenon; Golitsyn's Crimean campaigns and Azov (war). Three tracks.
  Tied to 12 changes from 1683 to 1700 (Thököly's principality, Hungary, Transylvania, Slavonia, the Peloponnese, Athens, Podolia, Azov,
  Lika). Left out: 1683 Ottoman Empire from the Habsburgs (x, held by ottoman_peak), 1683 Savran, 1691 Habsburg Monarchy from the Ottomans
  (d), 1696 Ottoman Empire from Transylvania (l). Brings down the Principality of Upper Hungary (1685; the border data ends it in 1686).
- russo_turkish_1768: Balta (1768) to Odesa (1794): the war of 1768 to 1774, the annexation of Crimea (1783), the war of 1787 to 1792
  (war). Three tracks. Tied to 17 changes from 1769 to 1792 (the steppe, Moldavia and Wallachia taken and returned twice, Bukovina, Crimea,
  the Bug-Dniester coast). Left out: 1769 Sloboda Ukraine, 1772 the Kalmyks, 1772 the Crimean south coast, 1775 the Zaporozhian Cossacks,
  1788 Abkhazia (d), the Polish partitions. Brings down the Crimean Khanate (1783).
- italian_unification: Palermo (12 January 1848) to Rome the capital (1871) (war). Three tracks. Tied to 21 changes from 1848 to 1871. Left
  out: 1848 Tuscany (d), 1861 Kingdom of Italy from Sardinia (s), 1868 Austria-Hungary (s). Brings down Parma and Modena (1860), the Two
  Sicilies (1861) and the Papal States (1870).
- indo_pak_1965: the Rann of Kutch (April 1965) to Tashkent (10 January 1966) (war). No change tied: the border data has none.
- russia_georgia_2008: Tskhinvali (January 1991), Sochi (1992), Sukhumi (1993), and the war of August 2008 to the withdrawal of October
  (war). Two tracks. No change tied: the border data's only change here (1992 Georgia from the Soviet Union) belongs to soviet_breakup.
- Kinds, figures (EFIG: mounted-knight, cavalry, rifleman, rifleman, tank, tank), scenes (marks only where a stop's own note says what
  happened), evmv and evfall as before; every tied key checked against borders.json; every from/to link and every scene mark checked
  against the ids and stops.
- Story text from model knowledge, not checked sentence by sentence; key facts looked up 5 December 2026; sources and unchecked sentences
  listed at the top of data/events22.js. Present-day sentences looked up for 2025 and 2026: the Indus Waters Treaty held in abeyance since
  April 2025 and the court of arbitration's ruling of 31 August 2026, the fighting of May 2025 and the shut border, Georgia's State
  Security Service report of 2026 on Russia's share of the two regions' budgets, the Russia-South Ossetia agreement of 2026, the abolition
  of Georgia's South Ossetia administration (December 2025), Georgian Dream's hearings on 2008; also Richard III's reburial (2015) and the
  Odesa monument (December 2022).
- tests/t32.js (new, a copy of t31 for the new ids); pictures in tests/r98_*.png. Tests t2 (227 accounts, 1,103 entries opened, no
  errors), t20 (run alone), t21, t24 and t32 pass.

## Round 99: the region-by-region sweep, and widening the map, tenth batch

The sweep that round ninety-eight's handoff asked for was made first: every account's title and years were listed, and about 90 candidate
events were searched by name in data/events*.js and data/revise*.js. Goguryeo turned out to be told already in sui_tang. The list of 63 that
remain, by region, with the accounts that already mention some of them, is in HANDOFF.md under Outstanding W; the estimate is now about 13
rounds (10 to 16), more than the 9 given before the sweep.

data/events23.js adds six accounts from the sweep's thinnest regions and periods, 233 in all:
- zhou_shang: King Wu's march from Feng, Muye (c. 1046 BCE, with the 1045 dating noted), the Three Guards' rebellion and the Duke of Zhou's
  eastern campaign, the fiefs and Chengzhou (conquest). Two tracks. Tied to the one change, -1000 Zhou Dynasty from Shang Dynasty (it plays
  in -1046). Brings down the Shang (-1046).
- majapahit_java: the Yuan fleet from Quanzhou (1292), Tuban, the Kali Mas, Daha (26 April 1293), the Mongols driven out (by 31 May);
  Gajah Mada's oath, Bali (1343), Bubat (1357), Dompu, the Nagarakretagama (1365), Palembang (1377), Hayam Wuruk's death (1389)
  (conquest). Two tracks. Tied to 1294 Majapahit from Singhasari and 1344 Majapahit from the Early Balinese Kingdoms. Left out: 1294
  Srivijaya (d), 1352 Malaya (x), 1352 Samudera Pasai (d). Brings down Singhasari (1292).
- beaver_wars: the Haudenosaunee against the Wendat (1649), Tionontati, Neutral (1651) and Erie (1656); the Susquehannock, the Illinois,
  La Barre, Denonville and Fort Niagara (1687), Lachine (5 August 1689), the Great Peace of Montreal (4 August 1701) (war). Two tracks.
  Tied to 1687 New France from the Haudenosaunee (Niagara). Left out: 1677 (d), 1683 (l), 1702 Detroit (after the account's years).
- asante_wars: Feyiase (1701), Opoku Ware's conquests, Dagomba; Anomabu (1807), Nsamankow (January 1824), Katamanso (1826), Amoaful
  (31 January 1874), the burning of Kumasi and Fomena; Prempeh I deposed (1896), the War of the Golden Stool (1900), annexation (1902)
  (war). Three tracks. Tied to 1898 British Gold Coast from the Ashanti Empire. Left out: 1744 (d), 1769 (x), 1885, 1890 and 1895 (l; the
  last two are held by scramble_africa). Brings down the Ashanti Empire (1896).
- durrani_empire: Kandahar (1747), Lahore (12 January 1748), Manupur, Herat, Mashhad and the Koh-i-Noor, Kashmir, Delhi and Mathura
  (1757); Panipat (14 January 1761); the Vadda Ghallughara (5 February 1762), the Harmandir Sahib, Amritsar, Lahore lost (1765), death
  (1772) (conquest). Three tracks. Tied to 7 changes from 1748 to 1763 (Afsharid Iran three times, Bukhara, the Mughals twice, the Sikh
  Confederacy). Left out: 1757 from the Dzungars (d) and every Durrani loss.
- lebanon_civil_war: Ain el-Rummaneh (13 April 1975), Karantina, Damour, Syria's entry (June 1976), Tel al-Zaatar (12 August 1976);
  Operation Litani (1978), the invasion of 6 June 1982, the siege of West Beirut, the PLO's departure, Bashir Gemayel's killing, Sabra and
  Shatila, the barracks bombings (23 October 1983), the pull-back of 1985; the Mountain War, the War of the Camps, Baabda (13 October
  1990) (civil). Three tracks. Tied to 1983 Israel from Lebanon. Left out: 1987 (x), 2006 (x). No state falls.
- Kinds, figures (EFIG: chariot, galley, canoe, rifleman, cavalry, rifleman), scenes (marks only where a stop's own note says what
  happened), evmv and evfall as before; every tied key checked against borders.json, every fall against the border data's names, every
  from/to link and scene mark against the ids and stops.
- Story text from model knowledge, not checked sentence by sentence; key facts looked up 5 December 2026; sources, disagreements between
  sources and unchecked sentences are listed at the top of data/events23.js. Present-day sentences looked up: the He zun, the Bandung and
  Surabaya street names of 2017 to 2018, the Haudenosaunee and the 2028 Olympics (still undecided in November 2026), the Asante regalia
  loans of 2024 and their extension to 2030 (November 2026), the Koh-i-Noor's claimants, the 2026 Lebanon war, the June 2026 agreement,
  the strikes of November 2026 and UNIFIL's end on 31 December 2026.
- mvaudit/cand.js: the candidate-change reader, kept in the repo from now on.
- tests/t33.js (new, a copy of t32 for the new ids); pictures in tests/r99_*.png. Tests t2 (233 accounts, 1,109 entries opened, no
  errors), t20 (run alone; every account has its scene line), t21, t24 and t33 pass.

## Round 100: widening the map, eleventh batch

data/events24.js adds six accounts, one from each of six regions of the list in HANDOFF.md, 239 in all:
- maccabees: Modi'in (167 BCE), the hill war, Jerusalem retaken and the altar rededicated (164), Beth Zechariah, Elasa (160); Jonathan,
  Simon, the Akra (141), Simon's murder (134); John Hyrcanus's conquests (Madaba, Idumea, Gerizim), Aristobulus I, Alexander Jannaeus
  (Gadara, Gaza, the 800 crucified), Salome Alexandra, Pompey's siege (63 BCE) (revolt). Three tracks. Tied to -126 Judea from the Seleucid
  Empire, -126 Judea from the Nabataeans, -110 and -91 Judea from the Seleucid Empire. Left out: -144 and -91 from the Nabataeans (d), -66
  (a Seleucid gain from Judea that the note says never happened). No state falls (Judea runs on in the border data to 5 CE).
- clovis_franks: Tournai (481), Soissons (486), Paris; Tolbiac and the baptism at Reims (496, with the later dating of about 508 noted),
  Dijon (500); Vouillé (507), Toulouse, Arles, the consulship at Tours (508), Cologne (509), Orléans and his death (511) (conquest). Three
  tracks. Tied to 490 Soissons, 500 Alamannia, 510 the Ripuarian Franks and 510 the Visigothic Kingdom. Left out: 510 the Kingdom of the
  Franks from the Salian Franks (his own kingdom under a new name). Brings down the Kingdom of Soissons (486) and the Ripuarian Franks (509).
- mongol_korea: the Yalu (26 August 1231), Kuju, Kaegyong; Ganghwa (1232), Buinsa burned, Saritai killed at Cheoin (16 December 1232); the
  Tripitaka carved, Hwangnyongsa burned, Chungju, Jalairtai's 206,800 captives (1254), Ssangseong, Choe Ui killed (1258); the return to the
  mainland, Jindo, Hangpaduri and Jeju (1273) (conquest). Three tracks. Tied to 1260 the Mongol Empire from Goryeo (also held by
  mongol_song). No state falls (Goryeo became a vassal).
- pueblo_revolt: Treviño's arrests (1675), Popé, the knotted cords, the rising of 10 August 1680, the siege of Santa Fe, Otermín's
  retreat to El Paso; Isleta burned (1681), Zia, Vargas in 1692 and 1693, the rising of 1696 (revolt). Two tracks. No border changes
  (the border data has none in New Mexico in these years); evmv entry empty. No state falls.
- mahdist_sudan: Aba (1881), Jebel Qadir, El Obeid (January 1883), Shaykan, El Teb, the siege and fall of Khartoum (26 January 1885), the
  Mahdi's death; Gallabat and Yohannes IV (March 1889), Toski, the famine; Wadi Halfa, Dongola (1896), Abu Hamed, the Atbara, Kerreri
  (2 September 1898), Fashoda, Umm Diwaykarat (November 1899) (revolt). Three tracks. Tells what egypt_sudan does not (it ends with
  Khartoum in 1885). Tied to 1890 the Mahdist State from British Africa (l; the right loser is Egypt) and 1898 and 1900 British Africa from
  the Mahdist State (both also held by scramble_africa). Left out: 1895 (d), 1900 the Lado Enclave (l, a lease). Brings down the Mahdist
  State (1898).
- sri_lanka_war: Thirunelveli and Black July (1983), the Indo-Sri Lanka accord (29 July 1987), the Indian army in Jaffna, its withdrawal
  (March 1990); Rajiv Gandhi (21 May 1991), Premadasa (1993), Jaffna retaken (December 1995), the Central Bank bomb (1996), Elephant
  Pass (2000), the ceasefire (22 February 2002); Kilinochchi and Mullaitivu (January 2009), the no fire zone, Nandikadal (18 May 2009),
  the camps (civil). Three tracks. No border changes (the border data has none in Sri Lanka in these years); evmv entry empty.
- Kinds, figures (EFIG: swordman, swordman, cavalry, bowman, camel, rifleman), scenes (marks only where a stop's own note says what
  happened), evmv and evfall as before; every tied key checked against borders.json, every fall against the border data's names, every
  from/to link and scene mark against the ids and stops.
- Story text from model knowledge, not checked sentence by sentence; key facts looked up 5 December 2026; sources, disagreements between
  sources and unchecked sentences are listed at the top of data/events24.js. Present-day sentences looked up: the 22nd Maccabiah (opened
  1 July 2026, a year late), the 1996 papal mass at Reims, the Hangpaduri site and Jeju's horses, the Po'pay statue (2005), the Vargas
  and Oñate statues (2020, 2023, the Oñate statue in storage), the Khalifa House Museum looted, the Sudan war in November 2026, Sadiq
  al-Mahdi (died 2020), Chemmani (574 remains by the interim report of October 2026), the provincial council elections not held in 2026,
  the main Tamil party's statement of 2026.
- tests/t34.js (new, a copy of t33 for the new ids); pictures in tests/r100_*.png. Tests t2 (239 accounts, 1,115 entries opened, no
  errors), t20 (crashed the headless browser on its first run, passed on the second, run alone), t21, t24 and t34 pass.

## Round 101: widening the map, twelfth batch

data/events25.js adds six accounts, one from each of six regions of the list in HANDOFF.md, 245 in all:
- rome_macedon: Philip V's treaty with Hannibal, Apollonia and Lissus, the Aetolian alliance (211), Phoenice (205); the Aous (198),
  Cynoscephalae (197), the freedom of the Greeks at the Isthmian Games (196); Thermopylae (191), Magnesia, Apamea (188); Pydna (22 June
  168), the four republics, Epirus (150,000 sold), Perseus and the Achaean hostages in Rome; Andriscus, the second Pydna (148), the province,
  Corinth destroyed (146) (conquest). Three tracks. Tied to -210 Zakynthos, -197 and -164 Greek City-States from Antigonid Macedonia (the
  second is l), -188 from the Aetolian League and the Seleucids (l), -164 Molossians and Rhodes, -144 the Achaean League and Macedonia.
  Left out: -202 Zakynthos back to Macedon, -170 and -164 Epirus near Preveza (x pair), -164 Thrace (d). Brings down Antigonid Macedonia
  (-168) and the Achaean League (-146).
- an_lushan: Fanyang (16 December 755), Luoyang, Great Yan (5 February 756), Yan Gaoqing, Yongqiu, the Tong Pass, Mawei, Chengdu, Lingwu;
  An Lushan murdered (January 757), Suiyang, the Uyghurs, Chang'an and Luoyang retaken, Tibet in the north-west; Yecheng (759), Shi Siming,
  Shi Chaoyi (761), Luoyang again (762), the end (February 763), the Tibetans in Chang'an (November 763) (civil). Three tracks. Tied to
  757 Tibetan Empire and Uyghur Khaganate from the Tang (the first also held by tibetan_empire). The border data has no Yan state, so no
  state falls.
- almohads: Ibn Tumart in Marrakesh and Tinmel, the failed attack (1130), Tashfin's death (1145), Fez, Marrakesh (1147); Seville, Córdoba,
  Bejaia (1152), Sétif (1153), Mahdia (1160), Ibn Mardanish's death (1172), Santarém (1184), Alarcos (18 July 1195), Rabat (1199); Majorca
  (1203), Las Navas de Tolosa (16 July 1212), the succession war, Ibn Hud (1228), the Hafsids (1229), Tlemcen (1236), the Marinids in Fez
  (1248) and Marrakesh (1269) (conquest). Three tracks. Tied to 20 changes: the Almohad gains from the Almoravids, the taifas, the
  Hammadids, the Kingdom of Africa, Murcia, Portugal and León, the losses of 1216 to Castile and León (Castile's also held by reconquista),
  and the break-up to the Hafsids, Zayyanids and Marinids. Left out: 1169 from the Fatimids (x), 1202 from Castile (d), 1152 Murcia's gain,
  and the Christian conquests after 1220, which reconquista holds. Brings down the Almoravid Dynasty (1147), the Hammadids (1152), the
  Kingdom of Africa (1160) and the Almohad Caliphate (1269).
- safavid_rise: Ardabil and Lahijan, Erzincan (1500), Shirvan, Sharur, Tabriz (1501); Hamadan (1503), Fars, Diyarbakır, Baghdad, Najaf
  (1508); Merv (2 December 1510), Herat, Babur in Samarkand, Ghijduvan (12 November 1512), Chaldiran (23 August 1514), Ismail's death (23
  May 1524) (conquest). Three tracks. Tied to 1502, 1507 and 1512 Safavid from the Aq Qoyunlu, 1512 Safavid and Timurid from the
  Shaybanids, 1516 Ottoman from Safavid (also held by ottoman_peak). Left out: 1507 Samtskhe (d), 1516 Bukhara from the Timurids
  (uzbek_timurid's story). Brings down the Aq Qoyunlu (1508) and the Shaybanids (1510).
- anglo_burmese: Manipur (1819), Assam (1821), Ramu, Rangoon (11 May 1824), Danubyu (Bandula killed, 1 April 1825), Prome, Yandabo (24
  February 1826); Martaban, Rangoon and Pegu (1852), the proclamation, Mindon, Mandalay (1857); the teak fine, Minhla, Ava, Mandalay (28 and
  29 November 1885), Thibaw to Ratnagiri, annexation (1 January 1886) (conquest). Three tracks. Tied to 1825 British Colonial Empire and
  British East India Company from Burma (the second also held by british_india), 1853 and 1885. Brings down Burma (1885; the border data
  has no Burma from 1885 to 1947).
- war_of_1812: the declaration (18 June 1812), Mackinac, Fort Dearborn, Detroit, Queenston Heights, the River Raisin, York, Lake Erie,
  the Thames, Newark and Buffalo; Fort Mims, Mobile, Horseshoe Bend, Fort Jackson (23 million acres), Pensacola, New Orleans (8 January
  1815); Lundy's Lane, Bladensburg, Washington burned (24 August 1814), Plattsburgh, Fort McHenry, the treaty and its ratification
  (war). Three tracks. Tied to 1814 and 1815 Sault Ste. Marie both ways, 1815 the south-west of Upper Canada returned, and 1814 Mobile and
  1815 Pensacola (both also held by us_westward). Left out: 1814 near Brampton (x). No state falls.
- Stops that would have sent a route across a sea and back were folded into nearby stops: Ghent (the treaty is told at the Washington stop
  of 1815) and Delos (told in the account's text).
- Kinds, figures (EFIG: swordman, cavalry, cloaked-figure-on-horseback, cavalry, rifleman, rifleman), scenes (marks only where a stop's
  own note says what happened), evmv and evfall as before; every tied key checked against borders.json, every fall against the border
  data's names, every from/to link and scene mark against the ids and stops (a short node check over the data files, not kept).
- Story text from model knowledge, not checked sentence by sentence; key facts looked up 5 December 2026; sources, disagreements between
  sources and unchecked sentences are listed at the top of data/events25.js. Present-day sentences looked up: the Aigai museum (December
  2022) and palace (January 2024), the Song of Everlasting Sorrow dance drama (5,300 shows by late 2024; new version 1 February 2026), the
  end of China's salt controls (1 January 2017), the Tinmel mosque after the 2023 earthquake, the Bombay Burmah Trading Corporation and
  Britannia, Mandalay Palace in the 2025 earthquake, the Arakan Army in Rakhine in late 2026, the World Court's Rohingya genocide judgment
  (19 November 2026), USS Constitution in July and October 2026.
- tests/t35.js (new, a copy of t34 for the new ids); pictures in tests/r101_*.png. Tests t2 (245 accounts, 1,121 entries opened, no
  errors), t20 (run alone; clean on three of four runs, the fourth printed an error that was not captured), t21, t24 and t35 pass.

## Round 102: the wars button in Major mode, a drag edge for the timeline, and widening the map, thirteenth batch

The timeline:
- "Expand the deadliest wars on this timeline" did nothing in "Major events, one by one": tlFit used the major strip's height whatever the
  wars button said, and the CSS hid the war lanes in that mode. Now the wars sit under the major strip (#tl.maj.wars rules in style.css),
  the box grows to hold them (tlNeed in app.js), and pressing the button again folds them away. In "All of history" it worked before and
  still does.
- The top edge of the timeline box (#tlGrip, a small bar in the middle of the edge) can be dragged up or down to any height between 40 px
  and the window height less 150 px. The height is kept in S.tlH and in localStorage (wiTlH) so it stays between visits; a double-click on
  the edge, or the wars button, clears it and fits the box to its rows again. When the box is shorter than its rows it scrolls up and down
  (class tlv), and dragging the timeline now pans up and down as well as sideways. The guided tour still squeezes the timeline to 58 px.
- tests/t37.js checks all of this; picture tests/r102_major_wars.png.

data/events26.js adds six accounts, one from each of six regions of the list in HANDOFF.md, 251 in all:
- normans_italy: Aversa (1030), Melfi (1042), Civitate (18 June 1053), Melfi (23 August 1059), Reggio (1060), Bari (16 April 1071);
  Messina (1061), Cerami (1063), Palermo (January 1072), Syracuse, Enna, Noto (February 1091), Malta; Salerno (1077), the sack of Rome
  (1084), Roger II crowned (Christmas 1130) (conquest). Three tracks. Tied to 11 changes: Norman Italy's gains from the Byzantines (1046,
  1056, 1066, 1072), Benevento (1046, 1085), Salerno (1085) and the Emirate of Sicily (1066, 1072, 1085, 1094). Left out: 1040 and 1056
  Capua (d), 1056 Benevento's return (d), 1028 Capua from Naples (before the Normans held land of their own). Brings down the
  Principality of Salerno and the Duchy of Benevento (1077) and the Emirate of Sicily (1091).
- oman_swahili: Nizwa (1649), Muscat (January 1650), Zanzibar and Pate (1652), Mombasa sacked (1661); the fleet (1696), the siege of Fort
  Jesus (13 March 1696 to 13 December 1698), Zanzibar, Pemba, Kilwa; Pate's revolt (1727), Mombasa retaken by Portugal (12 March 1728) and
  lost for good (26 November 1729) (conquest). Three tracks. Tied to 1653 and 1700 Yarubid gains from Portugal. Left out: Bahrain (1718,
  1738) and the Persian invasion of 1741, which are other stories. No state falls.
- boshin_war: Toba-Fushimi (27 January 1868), Osaka, Edo handed over (May), Ueno (4 July), Edo renamed Tokyo (3 September); Shirakawa,
  Nagaoka (8 July), Bonari Pass (6 October), Aizu (siege and surrender, 6 November); Sendai, Hakodate, Otobe (April 1869), the surrender
  (27 June 1869) (civil). Three tracks. Tied to 1868 (s) and 1870 Empire of Japan from the Tokugawa Shogunate. Brings down the Tokugawa
  Shogunate (1868).
- java_war: Tegalrejo (20 July 1825), Selarong, Yogyakarta besieged, Demak, Madiun; Plered (1826), Salatiga (26 September 1827), de Kock's
  forts, Kyai Maja (12 November 1828), Sentot (1829); Magelang (28 March 1830), Batavia, Manado, Makassar (1833; died 8 January 1855)
  (revolt). Three tracks. Tied to 1830 Dutch East Indies from Surakarta and from the 'Sultanate of Johor' (l; the south coast of central
  Java). Left out: 1830 the core of Yogyakarta (x). No state falls.
- kamehameha_hawaii: Mokuʻōhai (1782), the Fair American (1790), Keōua and Kīlauea (1790), Puʻukoholā (1791); Kepaniwai (1790), the sea
  battle off Waipiʻo (1791); Maui, Molokaʻi, Waikīkī and Nuʻuanu (1795), the storm of 1796, Kauaʻi's submission in Honolulu (1810)
  (conquest). Three tracks; the Hawaiian Islands' stops are split so no track crosses a channel and back. The border data has no
  Hawaiian state before 1894, so no changes are tied and no state falls.
- cuban_revolution: Moncada (26 July 1953), the trial speech, the amnesty (1955), Mexico, Tuxpan (25 November 1956); the Granma landing (2
  December 1956), Alegría de Pío, El Uvero (28 May 1957), the summer offensive and La Plata (1958), Santa Clara (28 to 31 December 1958),
  Havana (1 January 1959); Santiago, the march, Havana (8 January), the agrarian reform (17 May 1959) (civil). Three tracks. Tied to 1960
  Communist Cuba from the Republic of Cuba (s). Brings down the Republic of Cuba (1959).
- Kinds, figures (EFIG: mounted-knight, galleon, rifleman, cloaked-figure-on-horseback, canoe, rifleman), scenes (marks only where a stop's
  own note says what happened), evmv and evfall as before; every tied key checked against borders.json, every fall against the border
  data's names, every place, link and scene mark against the ids and stops (a short node check, not kept).
- Story text from model knowledge, not checked sentence by sentence; key facts looked up 5 December 2026; sources, disagreements between
  sources and unchecked sentences are listed at the top of data/events26.js. Present-day sentences looked up: Arab-Norman Palermo (UNESCO
  2015), Stone Town (2000) and Fort Jesus (2011), Yasukuni's founding and its 2.5 million names, Diponegoro's kris returned in March 2020
  and the culture minister's request of January 2025, Kamehameha Schools' land and endowment, the Splintered Paddle in Hawaii's
  constitution, Cuba's oil blockade, blackouts and talks with the United States in 2026 (reports up to August 2026), Cuba's emigration
  figures and Pew's count of Cubans in the United States (May 2026).
- tests/t36.js (a copy of t35 for the new ids); pictures in tests/r102_*.png. Tests t2 (251 accounts, 1,127 entries opened, no errors),
  t4, t8, t16, t20 (run alone), t21, t23, t24, t36 and t37 pass.

## Round 103: widening the map, fourteenth batch

data/events27.js adds six accounts, one from each of six regions of the list in HANDOFF.md, 257 in all:
- livonian_war: Ivan IV's invasion (January 1558), Narva, Dorpat (18 July 1558), Ermes (2 August 1560), Fellin, Polotsk (February 1563),
  the Ula (January 1564); Ösel sold to Denmark, Reval to Sweden (June 1561), the Treaty of Vilnius (28 November 1561), Kettler duke of Courland
  (1562); Wenden (21 October 1578), Polotsk retaken (29 August 1579), Velikiye Luki, Pskov (from 18 August 1581; truce of Yam-Zapolsky 15
  January 1582), Narva stormed by the Swedes (September 1581), the truce of Plussa (10 August 1583) (war). Three tracks. Tied to the five 1564
  changes out of the Livonian Conference (to Russia, the Jagiellons, Sweden, Denmark-Norway and the 'Holy Roman Empire Minor States', l), 1572
  Russia from the Jagiellons and from the 'Minor States' (l), 1579 and 1588 Poland-Lithuania from Russia, 1588 Sweden from Russia. Brings down
  the Livonian Conference (1561).
- saudi_states: the pact at Diriyah (1744), Riyadh (1773), al-Hasa (1790s), Karbala (1802), Mecca (1803), Medina (1805); Tusun at Yanbu and
  the Wadi Safra (1811), Medina (1812), Mecca (1813), Bisil (1815), Ibrahim Pasha in Najd, the siege of Diriyah (22 April to 9 September 1818),
  Turki in Riyadh (1824), al-Mulayda (1891); Ibn Saud from Kuwait, Riyadh (15 January 1902), al-Hasa (1913), Ha'il (2 November 1921), Taif,
  Mecca (1924), Medina and Jeddah (December 1925), Sabilla (1929), the kingdom proclaimed (23 September 1932) (conquest). Three tracks. Tied to
  20 changes of the Emirate of Diriyah, the Emirate of Nejd, the Third Saudi State, the Ottomans, Muhammad Ali and the Rashidis between 1791 and
  1924. Left out: the d changes with Bahrain, Qatar, the Qasimids and Oman's coast, 1820 Bahrain and the Trucial States, 1842 and 1866 to 1877
  Shammar, 1916 to 1922 d and l changes with the Hejaz, 1924 Asir, 1926 (s) and 1932 Yemen. Brings down the Emirate of Diriyah (1818), the
  Emirate of Nejd (1891), the Emirate of Jabal Shammar (1921) and the Kingdom of Hejaz (1925).
- aceh_war: the declaration (26 March 1873), the landing (6 April), Köhler killed at the Great Mosque (14 April); the palace taken (January
  1874), Teungku Chik di Tiro (1881), Teuku Umar killed (11 February 1899); the sultan's surrender (early 1903), van Daalen in the Gayo
  highlands and Kuta Reh (14 June 1904), Cut Nyak Dhien captured (1905), Cut Nyak Meutia killed (1910) (conquest). Three tracks. Tied to 1914
  Dutch East Indies from the Sultanate of Aceh. Brings down the Sultanate of Aceh (1903; the border data keeps its outline to 1913).
- koxinga_taiwan: Nanjing (1659), Kinmen, Penghu, the Luermen landing (30 April 1661), Fort Provintia, Fort Zeelandia (1 February 1662),
  Koxinga's death (23 June 1662); Zheng Jing at Xiamen (1674), Zhangzhou (1678), the retreat (1680); Shi Lang from Tongshan, Penghu (16 and 17
  July 1683), the surrender (3 October 1683) (conquest). Three tracks. Tied to 1662 Southern Ming from the Dutch East India Company. Left
  out: 1683 Qing from the Southern Ming, whose land is southern China (held by manchu_conquest). No state falls: the border data's Southern
  Ming of 1677 to 1682 is southern China, so its outline would be the wrong land.
- dutch_brazil: Salvador (1624), Olinda (16 February 1630), Recife (3 March 1630); Natal (1633), Paraíba (1634), Bom Jesus (1635), Johan
  Maurits (23 January 1637), São Luís (1641); Tabocas (3 August 1645), Guararapes (19 April 1648 and 19 February 1649), the surrender at
  Recife (26 January 1654) (conquest). Three tracks. Tied to 1632, 1636 and 1642 'New Netherland' gains (l; the border data's name for Dutch
  Brazil) and 1645, 1648 and 1659 Portuguese gains back. No state falls: the border data's 'New Netherland' is also the colony in North
  America.
- dahomey_wars: Allada (30 March 1724), Whydah (26 February 1727); Oyo's invasions (1726 to 1730) and the tribute, Abeokuta (1851; again
  1864), the British blockade (1852); Cotonou and Porto-Novo (1890), Dogba (19 September 1892), Adégon, Cana, Abomey burned (16 and 17 November
  1892) (conquest). Three tracks. The border data has no Dahomey and no change in its land, so nothing is tied and no state falls.
- Kinds, figures (EFIG: cavalry, camel, rifleman, swordman, galleon, rifleman), scenes (marks only where a stop's own note says what
  happened), evmv and evfall as before; every tied key checked against borders.json, every fall against the border data's names and record
  years, every place, link and scene mark against the ids and stops (a short node check, not kept).
- Story text from model knowledge, not checked sentence by sentence; key facts looked up 6 December 2026; sources, disagreements between
  sources and unchecked sentences are listed at the top of data/events27.js. Present-day sentences looked up: Estonia's closing of the Narva
  crossing (30 November 2026) and the bridge closed to cars since February 2024; King Salman and the crown prince (November 2026), Founding
  Day (decree of 2022, 1727), at-Turaif and the Diriyah project (about 63 billion dollars); the Helsinki agreement of 15 August 2005 and sharia
  in Aceh since about 2003; the Koxinga Shrine's ceremony of 29 April 2026, Tainan 400 (2024), the 400th birthday (2024); Army Day (decree of
  24 March 1994; 378th year marked in April 2026), Kahal Zur Israel (museum since 2001) and the 23 Jews of 1654, Eckhout's paintings in
  Copenhagen; the 26 Abomey treasures (9 and 10 November 2021), Benin's law 2024-31 and the first certificates (26 July 2025), Vodun Days
  2026, the museum of memory in Ouidah (due 2027).
- tests/t38.js (a copy of t36 for the new ids); pictures in tests/r103_*.png. Tests t2 (257 accounts, 1,133 entries opened, no errors), t4,
  t20 (run alone), t21, t24, t37 and t38 pass.

## Round 104: widening the map, fifteenth batch

data/events28.js adds six accounts, one from each of six regions of the list in HANDOFF.md, 263 in all:
- texas_revolution: Gonzales (2 October 1835), Goliad (10 October), the siege of Béxar (12 October to 11 December); Santa Anna from Saltillo,
  the Rio Grande, the Alamo (23 February to 6 March 1836), San Felipe, Harrisburg; Urrea from Matamoros, San Patricio (27 February), Coleto
  (19 and 20 March), the Goliad massacre (27 March); the declaration at Washington-on-the-Brazos (2 March), Gonzales burned, San Jacinto (21
  April), the Treaties of Velasco (14 May) (revolt). Four tracks. Tied to 1836 Republic of Texas from the Federated Republic of Mexico. Left
  out: 1836 Centralist from Federated Republic (s), 1840 and 1842 Republic of the Rio Grande, 1846 United States from Texas (held by
  us_westward and mexican_american_war). No state falls.
- anglo_sikh_wars: Lahore, the crossing at Ferozepur (11 December 1845), Mudki (18 December), Ferozeshah (21 and 22 December), Aliwal (28
  January 1846), Sobraon (10 February), Lahore (20 February; treaty 9 March); Amritsar (16 March), Jammu, Srinagar, Bhyrowal (December
  1846); Multan (April 1848 to 22 January 1849), Ramnagar (22 November), Chillianwala (13 January 1849), Gujrat (21 February), Rawalpindi,
  the annexation (29 March 1849) (conquest). Three tracks. Tied to the 1846 changes of the British Colonial Empire, the East India Company and
  Kashmir and Jammu from the Sikh Empire, 1848 and 1849 East India Company from the Sikh Empire, and 1849 from the 'Talpur Dynasty' (l; the
  right loser in data/mvname.js is the Sikh Empire). Left out: 1849 Company from the British Colonial Empire (s). Brings down the Sikh Empire
  (1849).
- qing_xinjiang: Kucha (1864), Kashgar (1865), Yarkand, Khotan, Aksu, Ürümqi (1870); Russia from Vernyi into the Ili valley (July 1871), the
  Treaty of Saint Petersburg (24 February 1881); Zuo Zongtang from Suzhou (1873), Hami, Ürümqi (August 1876), Dabancheng and Turpan (April
  1877), Yakub Beg's death near Korla (May 1877), Aksu, Kashgar (17 or 18 December 1877), Khotan (January 1878) (conquest). Three tracks.
  The border data has no Yettishar and no change for it; tied to 1885 Qing from Russia (the Ili valley handed back, played in the border
  data's year). No state falls.
- egypt_ottoman_wars: Alexandria (October 1831), Acre (stormed 27 May 1832), Damascus, Homs (8 July), the Belen pass (29 July), Konya (21
  December), Kütahya (2 February 1833; the convention of May); the Russian squadron and Hünkâr İskelesi (8 July 1833); Nezib (24 June 1839),
  the fleet at Alexandria, Beirut (11 September 1840), Acre (3 November), Alexandria (27 November; the decree of 13 February 1841) (war).
  Three tracks. Tied to 1834 Muhammad Ali from the Ottomans, 1842 Ottomans from Muhammad Ali and 1842 Jabal Shammar from Muhammad Ali (his
  troops leaving Arabia under the settlement). Left out: 1840 Muhammad Ali from Nejd (held by saudi_states). No state falls.
- basil_bulgaria: Tzimiskes from Constantinople, Preslav (April 971), Dorostolon; the Cometopuli at Prespa (976), Serdica and the Gates of
  Trajan (17 August 986), Larissa, the Spercheios (997); Pliska (1000), Vidin (1003), Skopje (1004), Kleidion (29 July 1014), Samuel's death
  (6 October 1014), Dyrrachium (February 1018), Ohrid, Athens (conquest). Three tracks. Tied to 980 Byzantium from Kievan Rus' (plays 971),
  990 Bulgaria from Byzantium, and 1003, 1010, 1015 and 1018 Byzantium from Bulgaria. Left out: 970 Kievan Rus' gains (for a future account
  of Sviatoslav), 980 and 1000 Hungary (d and not Basil's war), 1010 Hungary from Bulgaria. Brings down the First Bulgarian Empire (1018).
- maji_maji: Ngarambe, Nandete (late July 1905), Samanga (31 July), Liwale, Ifakara (16 August), Mahenge (30 August); the troops from
  Germany at Dar es Salaam, the burning columns from Kilwa, the attack on the Ngoni camp (21 October), the hangings at Songea (February 1906)
  (revolt). Two tracks. Three places (Ngarambe, Nandete, Samanga) are placed approximately and say so. The border data has no change in German
  East Africa in these years, so nothing is tied and no state falls.
- Kinds, figures (EFIG: rifleman, rifleman, cavalry, rifleman, mounted-knight, bowman), scenes (marks only where a stop's own note says what
  happened), evmv and evfall as before; every tied key checked against borders.json, every fall against the border data's names and record
  years, every place, link and scene mark against the ids and stops (a short node check, not kept).
- Story text from model knowledge, not checked sentence by sentence; key facts looked up 6 December 2026; sources, disagreements between
  sources and unchecked sentences are listed at the top of data/events28.js. Present-day sentences looked up: the Alamo Plan (550 to 700
  million dollars), the visitor centre's frame completed 25 March 2026 and opening due spring 2028; Mamdani on the Koh-i-Noor (30 April
  2026) and Reform UK's reply; Khorgos (4,000 trains in the first five months of 2026, 372,000 containers on the Kazakh side in 2025), the
  Dungan census figures, Masanchi and the Karakol mosque; North Macedonia's president on 3 November 2026 and Bulgaria's block since 2020;
  Steinmeier at Songea (1 November 2023), the search for Songea Mbano's skull, the 1,100 skulls studied in Berlin, The Empty Grave (2025).
  Not looked up: Juneteenth, the San Jacinto Monument and the Come and Take It flag today, the India-Pakistan fighting of May 2025, the Sikh
  Regiment, Elveden and Thetford, the Xinjiang camps and the UN report of 2022, General Tso's chicken, the Montreux Convention and Turkey's
  closing of the straits in 2022, the Citadel mosque, Ibrahim's statue, Lebanon's shares of seats, Acre's listing, Samuel's Fortress and
  Ohrid's listing, the church's recognition in 2022, Klyuch, Saint Achillius, Ebrahim Hussein's play and Majimaji FC.
- tests/t39.js (a copy of t38 for the new ids); pictures in tests/r104_*.png. Tests t2 (263 accounts, 1,139 entries opened, no errors), t4,
  t20 (run alone), t21, t24, t37, t38 and t39 pass.

## Round 105: widening the map, sixteenth batch

data/events29.js adds six accounts, one from each of six regions of the list in HANDOFF.md, 269 in all:
- chola_conquests: Thanjavur (985), Kandalur Salai (about 988), Madurai, Mantota and Anuradhapura (993), Polonnaruwa; Rajendra's army in
  Ruhuna (1017, Mahinda V captured), Vijayabahu at Kataragama (from 1055), Polonnaruwa taken back (1070); Maski (1019 or 1020), Koppam (1054
  or 1052); the march north from Vengi through Kalinga and Dandabhukti to the Ganges (1019 to 1021) (conquest). Four tracks. Tied to 1010,
  1034 and 1040 between the Cholas and the Western Chalukyas, 1018 Cholas from Anurādhapura and 1072 Polonnaruwa from the Cholas. Left
  out: 1056 Eastern Ganga from the Cholas (d). Brings down Anurādhapura (1017). The Srivijaya raid of 1025 stays in chola_srivijaya.
- swiss_confederacy: Morgarten (15 November 1315), Lucerne (1332), Laupen (1339), Sempach (9 July 1386), Näfels (9 April 1388); the Aargau
  (1415), Zurich and the Toggenburg quarrel (1440), St. Jakob an der Birs (26 August 1444), the Thurgau (1460); Bern, Grandson (2 March
  1476), Murten (22 June 1476), Nancy (5 January 1477); Calven (22 May 1499), Dornach (22 July), the peace of Basel (22 September) (war).
  Four tracks. Tied to 1333 and 1363 Swiss Confederation from the House of Habsburg, 1415 (the Aargau; the note says the loser was
  Habsburg) and 1459 (the Toggenburg) from the minor states. Left out: 1333, 1352 and 1363 changes marked o, 1440 Urseren (an alliance),
  1482 Sion, 1497 Biasca (held by italian_wars), 1502 the Grisons. Brings down the Duchy of Burgundy (1477).
- chichimeca_war: Mexico City, Querétaro, Zacatecas (1550); San Miguel el Grande (1555), San Felipe (1562), Lagos (1563), León (1576);
  Villamanrique's peace (1585), Caldera at San Luis (1590), the Tlaxcalan settlers at Saltillo (1591) (colony). Three tracks. The border
  data has no state for New Spain or the Chichimec lands, so nothing is tied and no state falls.
- ryukyu_japan: Yamakawa, Amami, Tokunoshima, northern Okinawa, Shuri (1609); Kagoshima, Sunpu (1610), Shuri (1611); southern Taiwan
  (1871), Tokyo (October 1872), Naha (25 March 1879), Shuri (27 March 1879) (conquest). Three tracks. Tied to 1600 Tokugawa Shogunate from
  Ryukyu Kingdom (d; plays 1609). Brings down the Ryukyu Kingdom in 1879; the border data ends the kingdom in 1608, so the fall is drawn
  with its last outline, and the fall's line says so.
- kanem_bornu: Ngazargamu (1564), Amsaka in the Sao country (mid-1570s); the Kanem wars (about 1573 to 1578); the embassy by Bilma and
  Tripoli to Istanbul (1574) (conquest). Three tracks. Three places (Ngazargamu, the Sao country, Kanem) are placed approximately and say
  so. Bornu's outline changes in 1579 with no change named, so nothing is tied and no state falls.
- yom_kippur: Cairo, the crossing at Ismailia (6 October 1973), the passes (14 October); Deversoir (15 to 17 October), Suez (22 to 24
  October), Kilometre 101 (27 and 28 October); Damascus, Quneitra (6 October), the Valley of Tears (6 to 9 October), Saasa (11 to 14
  October), Mount Hermon (22 October) (war). Three tracks. Tied to 1973 Egypt from Israel, 1976 Israel from Egypt and 1976 Syria from
  Israel (the Golan disengagement, played 1974). No state falls.
- The border data draws all of Sinai as Egyptian from 1973 to 1976. That is far too much (Egypt held strips by the canal), so the 1973
  change is now marked d in mvaudit/decisions.py (G_D; data/mvkind.js rebuilt, one line added) and its note in data/moves19.js says so.
- Kinds, figures (EFIG: elephant, pikeman, conqueror, swordman, cavalry, tank), scenes (marks only where a stop's own note says what
  happened), evmv and evfall as before; every tied key checked against borders.json, every fall against the border data's names and
  record years, every place, link, scene mark, kind and figure (a short node check, not kept).
- Story text from model knowledge, not checked sentence by sentence; key facts looked up 6 December 2026; sources, disagreements between
  sources and unchecked sentences are listed at the top of data/events29.js. Present-day sentences looked up: Modi at Gangaikonda
  Cholapuram (27 July 2025); the Swiss neutrality vote (27 September 2026, 70.15 per cent against) and the battle commemorations; Zacatecas's
  share of Mexican silver (February 2026) and the Camino Real's listings; Okinawa's share of US bases (March 2026), Governor Koja's election
  (13 September 2026) and his closing of the Henoko office, Chinese state media on the Ryukyus' status since November 2025, Shuri Castle's
  main hall reopened (23 November 2026); the insurgency in Borno in 2026 and the SOAS manuscript of Ibn Furtu; Israel in the Golan buffer
  zone and the failed talks of September 2026. Not looked up: Ponniyin Selvan, Uthiramerur, the UNESCO listings of the Chola temples,
  Polonnaruwa and San Miguel, the Federal Charter museum and the national day, the Burgundian booty, the Swiss call-up, the Chichimeca
  Jonaz and Pame today, the Amami islands, the Ryukyuan languages, the Shehu of Borno, Kanuri, Ngazargamu's ruins, the Golan law of 1981
  and its recognition, the observers in Sinai, Armed Forces Day and the 6th of October city, the IEA and the US oil reserve.
- tests/t40.js (a copy of t39 for the new ids); pictures in tests/r105_*.png. Tests t2 (269 accounts, 1,145 entries opened, no errors), t4,
  t20 (run alone), t21, t24, t37, t39 and t40 pass.

## Round 106: widening the map, seventeenth batch

data/events30.js adds six accounts, one from each of six regions of the list in HANDOFF.md, 275 in all:
- ogaden_war: Mogadishu, Dolo, Gode, Degehabur, Jijiga (late August or September 1977), the Marda Pass, Harar (November); the attack on Dire
  Dawa (August); the Soviet airlift and Cuban troops from Addis Ababa, the counter-attack from Harar (22 and 23 January 1978), Jijiga retaken
  (5 March), the withdrawal (9 March), the last border post (23 March) (war). Three tracks. The border data draws no change for Somalia's
  occupation, so nothing is tied and no state falls.
- caste_war_yucatan: Chichimilá, Valladolid, Tepich (30 July 1847), Tihosuco, Valladolid abandoned, Mérida and Campeche threatened (1848);
  the Yucatecan counter-attack and the sale of captives to Cuba (1849 to 1861); Chi and Pat killed, the Speaking Cross at Chan Santa Cruz
  (1850), Bacalar (1858), the trade with Belize; Payo Obispo (1898), Bravo from Peto, Chan Santa Cruz occupied (3 or 4 May 1901) (revolt).
  Four tracks. The border data has no state for Chan Santa Cruz, so nothing is tied and no state falls.
- boxer_rising: Shandong (1899), Baoding, the siege of the legations (20 June 1900), Taiyuan, the court's flight to Xi'an; Dagu (17 June),
  Tianjin (13 and 14 July), Beijing relieved (14 August); Seymour's expedition turned back at Langfang; Blagoveshchensk, Harbin and Mukden
  (war). Four tracks. Tied to 1900 Russian Empire from Qing Dynasty (Manchuria, d) and 1900 German Empire from Qing Dynasty (Tianjin). Left
  out: the leases of 1898. No state falls.
- vijayanagara_deccan: Anegondi (1336), Vijayanagara, Madurai (about 1371); Gulbarga (1347), Raichur (1367), Goa (1472), the break-up of the
  Bahmani sultanate (Bidar, 1492); Krishnadevaraya at Raichur (1520) and his raids north; the alliance at Bijapur (1564), Talikota (23
  January 1565), the sack of the capital, Penukonda (war). Four tracks. Tied to 1344, 1352 (Hoysala), 1375, 1450, 1492 and the Golconda,
  Bijapur and Bidar changes of 1519 to 1547 between Vijayanagara and its northern neighbours, 1475 Bahmani from Vijayanagara, 1352 Bahmani
  from Tughlaq and the four 1492 changes of the Bahmani break-up (sixteen in all). Left out: the Portuguese changes (held by portugal_route),
  the Nayaks, 1519 Golconda from Bidar. Brings down the Vijayanagara Empire (1565); the border data ends it in 1571, and the fall's line says
  its kings ruled on until 1646.
- kazakh_dzungar: the Ili valley, the Talas and Chu (spring 1723), Tashkent, Turkistan (spring 1725); the flight toward Samarkand; Ordabasy
  (1726), Bulanty (1727 or 1728), Añyraqai (1729 or 1730); Abulkhair's oath to Russia (1731), Orenburg, Ablai back in the eastern pastures
  (1758) (war). Four tracks. Tied to 1738 Russian Empire from Kazakh Khanate (the Ural forts after the oath, d). The Dzungar Khanate's fall
  stays with qing_dzungar. Three places (Ordabasy, Bulanty, Añyraqai) are placed approximately and say so.
- albigensian_crusade: Lyon, Béziers (22 July 1209), Carcassonne (15 August), Minerve (1210), Lavaur (1211); Toulouse, Muret (12 September
  1213), Montfort's death at Toulouse (25 June 1218); Louis VIII and Avignon (1226); Meaux (12 April 1229), Montségur (1244) (conquest). Four
  tracks. Tied to 1210, 1216 and 1227 Kingdom of France from County of Toulouse and 1220 County of Toulouse from Kingdom of France. Left out:
  1236 County of Foix from Kingdom of France (the data's drawing of Foix as its own state, played 1229). No state falls (the county passed to
  the crown only in 1271).
- Kinds, figures (EFIG: tank, rifleman, rifleman, elephant, cavalry, mounted-knight), scenes (marks only where a stop's own note says what
  happened), evmv and evfall as before; every tied key checked against borders.json, the fall against the border data's names and record
  years, every place, link, scene mark, kind and figure (a short node check, not kept).
- Story text from model knowledge, not checked sentence by sentence; key facts looked up 6 December 2026; sources, disagreements between
  sources and unchecked sentences are listed at the top of data/events30.js. Present-day sentences looked up: the ONLF alliance in Jijiga
  (18 January 2026), the Somalia–Ethiopia rapprochement (June 2026) and the Ethiopian warning on Somaliland (October 2026), the Tiglachin
  monument; Mexico's apology to the Maya (3 May 2021), the Maya Train at Felipe Carrillo Puerto (2024 to 2026), Maya speakers in Yucatán
  (2010 and 2020 censuses); Tsinghua and the Boxer indemnity, the canonisations of 2000 and 2016; Hampi's UNESCO review (October 2026), the
  ASI digs (May 2026), the Hampi Utsava (February 2026); Turkistan as regional capital (2018) and the Yasawi mausoleum (2003), Kazakhstan's
  constitutional referendum (15 March 2026); the Royal Fortresses of Languedoc inscribed by UNESCO (26 July 2026), the GR 367. Not looked up:
  the Somali flag's star, China's protest in 2000, the Legation Quarter and Tianjin's concessions today, Chinese schoolbooks, Krishnadevaraya
  in Karnataka and Andhra Pradesh, the sultans' monuments, the khans' graves at Turkistan, Kazakh historians' view, the Ablai statue, the
  Kazakhs of Xinjiang, Occitan today.
- tests/t41.js (a copy of t40 for the new ids); pictures in tests/r106_*.png. Tests t2 (275 accounts, 1,151 entries opened, no errors), t4,
  t20 (run alone, second run; the first crashed the headless browser as in earlier rounds), t21, t24, t37, t40 and t41 pass.

## Round 107: widening the map, eighteenth batch

data/events31.js adds six accounts, 281 in all: Africa, the Americas, South-East Asia, the Middle East, and two from Europe.
- eritrea_independence: Mount Adal (1 September 1961), Asmara (14 November 1962, the federation ended), Kassala (refugees from 1967), Keren
  (1977); the Derg's counter-offensive of 1978, Nakfa, the Red Star campaign (1982); Afabet (17 to 19 March 1988), She'eb (12 May 1988),
  Massawa (10 February 1990), Dekemhare, Asmara (24 May 1991), Assab (25 May), the referendum and independence (1993) (revolt). Three
  tracks. Tied to 1992 State of Eritrea from Ethiopia. No state falls (the border data has no state for the Derg apart from Ethiopia).
- muisca_conquest: Santa Marta (6 April 1536), La Tora and the Opón, Chipatá (March 1537), Bacatá (20 April), Hunza (20 August), the Sun
  Temple at Sugamuxi (September); Tisquesusa killed near Facatativá, Bogotá founded (6 August 1538, or April 1539), Sagipa dead at Bosa
  (early 1539), the three captains down the Magdalena (1539); Federmann from Coro across the Meta plains; Belalcázar from Quito and Popayán
  (conquest). Four tracks. The border data draws no Muisca state, so nothing is tied and no state falls.
- nam_tien: Thăng Long (1470), northern Champa, Vijaya (March 1471), the Cù Mông pass; Huế (1558), Phú Yên (1611), Nha Trang (1653), Po Saut
  taken (1692 and 1693), Thuận Thành (1695), its end (1832); Oudong (about 1620), Prey Nokor (1623), the Ming refugees at Biên Hòa and Mỹ Tho
  (1679), Gia Định (1698), Hà Tiên (1708), the cession of 1757, Cambodia ruled as a province (1834 to 1841) (conquest). Three tracks. Tied to
  1475 Lê Dynasty from Chámpa, 1653 Nguyễn lords from Chámpa, 1691, 1700 and 1757 Nguyễn lords from Cambodia, 1803 Nguyễn Dynasty from
  Cambodia and 1834 Nguyễn Dynasty from Đại Việt (Panduranga). Left out: 1475 Cambodia from Chámpa (l; the land is in the highlands, which
  Đại Việt did not take in 1471), 1540 Lê Dynasty from Cambodia (x), the Phan Rang changes of 1653 and 1677 labelled Mạc (l; the record does
  not match), and the Trịnh, Mạc and Tây Sơn changes. Brings down Chámpa in 1832; the border data's last outline of it is of 1540 to 1652,
  and the fall's line says so.
- yemen_1962: Sana'a (26 September 1962), Cairo, Hodeidah, Saada, the bombing of Najran and Jizan (1967); al-Badr in the north, Najran,
  Kitaf (5 January 1967); Jeddah (24 August 1965), Khartoum (August 1967), the Egyptian withdrawal (December 1967), the siege of Sana'a (28
  November 1967 to 8 February 1968), Saudi recognition (July 1970) (civil). Three tracks. Nothing tied: the border data draws the Yemen Arab
  Republic only from 1973, as a change of name (s). Brings down the Kingdom of Yemen in 1962; the border data keeps it until 1972, and the
  fall's line says so.
- khmelnytsky_rising: the Sich (January 1648), Zhovti Vody, Korsun (26 May), Pyliavtsi (21 to 23 September), Lviv, Zamość, Kyiv (January
  1649); Zboriv (1649), Berestechko (1651), Batih (1652); Pereiaslav (18 January 1654), Smolensk (23 September 1654), Vilnius (9 August 1655),
  Khmelnytsky's death at Chyhyryn (6 August 1657), Konotop (1659), Andrusovo (30 January 1667); Poznań (July 1655), Warsaw and Kraków,
  Jasna Góra, the battle of Warsaw (1656) (revolt). Four tracks. Tied to 1659 Tsardom of Russia from the Polish-Lithuanian Commonwealth, 1662
  the Commonwealth from Russia, and 1659 Brandenburg-Prussia from the Commonwealth (the Lębork land, the price of Brandenburg's change of side
  in 1657). The border data draws no Cossack Hetmanate and no change on the Dnieper in these years. No state falls.
- sviatoslav_khazars: Kyiv (964), the Vyatichi on the Oka, the Volga Bulgars, Atil, Samandar, Sarkel (965, or 968 to 969); Kyiv (968),
  the Danube, Preslav and Philippopolis (969), Arcadiopolis (970), Preslav (Easter 971), Dorostolon (July 971), the Dnieper rapids (972); the
  Pecheneg siege of Kyiv (968) (conquest). Three tracks. Tied to 970 Kievan Rus' from the First Bulgarian Empire (left for it by
  basil_bulgaria), 980 Byzantine Empire from Kievan Rus' (also held by basil_bulgaria), and 970 Oghuz Turks from Khazaria (the Oghuz were
  Sviatoslav's allies; also held by kipchak_steppe). Left out: 970 Kievan Rus' from the Byzantine Empire (x), 970 Kimek-Kipchak from
  Khazaria (d). Brings down Khazaria in 965; the border data keeps a Khazar outline until 979, and the fall's line says so.
- Kinds, figures (EFIG: rifleman, conqueror, swordman, rifleman, cavalry, drakkar), scenes (marks only where a stop's own note says what
  happened), evmv and evfall as before; every tied key checked against borders.json, the falls against the border data's names and record
  years, every place, link, scene mark, kind and figure (a short node check, not kept). Place suffixes: _er, _mu, _nt, _ye, _bk, _vs (_kh
  and _sv were taken).
- Story text from model knowledge, not checked sentence by sentence; key facts looked up 6 December 2026; sources, disagreements between
  sources and unchecked sentences are listed at the top of data/events31.js. Present-day sentences looked up: Ethiopia's claim to Assab and
  its letter of February 2026, Crisis Group's warning (18 February 2026), the border build-up (October 2026), the 35th anniversary of 1991
  (24 May 2026), national service; the Muisca councils of Suba and Bosa and the land agreements (September 2026), the language books
  (February 2026), the Muisca raft; the Khmer Krom in the 2019 census, the Cham of Khánh Hòa (March 2026), the Katê festival (10 October 2026),
  the Cham festival (June 2026); the Houthi and Saudi fighting of October and November 2026, al-Mashat's terms (30 November 2026), the arrests
  over 26 September and Abdul Majid Sabra (September 2026); Pereiaslav's renaming (2019), the five-hryvnia note withdrawn (2 March 2026), the
  Kyiv monument, the Pereiaslav sculpture taken down (2024); Sarkel drowned (1952) and found by sonar (2019), Khortytsia after the Kakhovka
  dam, the Belgorod statue. Not looked up: the 99.8 per cent referendum figure (the text says more than 99 per cent), Bogotá's population,
  the salt cathedral, Vietnamese schoolbooks, Sienkiewicz in schools, Jasna Góra's pilgrims.
- tests/t42.js (a copy of t41 for the new ids); pictures in tests/r107_*.png. Tests t2 (281 accounts, 1,157 entries opened, no errors), t4,
  t20 (run alone, first run), t21, t24, t37, t41 and t42 pass.

## Round 108: widening the map, nineteenth batch (sixteen accounts; the region-by-region list is finished)

The user asked to keep adding the last accounts and to get as much as possible out of each round without giving up quality. This round wrote
sixteen accounts in place of six, 297 in all, in four files of four, pushed in two parts of eight. HANDOFF.md, under W, says how it was done.

data/events32.js (Europe):
- time_of_troubles (civil): the first pretender from Sambir to Moscow (1604 to 1606), Bolotnikov (Putivl, Moscow, Tula, 10 October 1607),
  Tushino and the Trinity siege (1608); Sigismund III at Smolensk (September 1609 to June 1611), Klushino (summer 1610), the Poles in
  Moscow (21 September 1610), the burning (19 to 21 March 1611), Władysław's march of 1618 and Deulino (11 December 1618); the Swedes from
  Vyborg (February 1609) to Novgorod (17 July 1611) and Stolbovo (1617); the militia from Nizhny Novgorod and Yaroslavl to Moscow (1612),
  Michael's election (21 February 1613) and Kostroma. Four tracks. Tied to 1612 Polish-Lithuanian Commonwealth from the Tsardom (Smolensk),
  1619 Swedish Empire from the Tsardom (Stolbovo) and 1619 Tsardom from the Commonwealth (the Poles leave the Moscow road). No state falls.
- british_civil_wars (civil; the Wars of the Three Kingdoms; the id three_kingdoms is China's): the Scots (Covenant 1638, Berwick, Newburn
  28 August 1640, Marston Moor 2 July 1644, Newark 5 May 1646, Preston 1648); England (4 January 1642, Nottingham, Edgehill, Naseby 14
  June 1645, Oxford, the execution of 30 January 1649); Ireland (Ulster 1641, Kilkenny, Benburb, Dublin, Drogheda, Galway May 1652);
  Dunbar, Scone and Worcester. Four tracks. Tied to 1642 and 1648 Irish Catholic Confederation from the Kingdom of England and 1653
  Commonwealth of England from the Confederation. Left out: the changes between 'Kingdom of England' and 'Commonwealth of England' (s),
  1645 Kingdom of England from the Confederation (d; held by english_ireland), 1653 Commonwealth from Kingdom (l). Brings down the Irish
  Catholic Confederation in 1653.
- hungary_1848 (revolt): Pest (15 March 1848), Pozsony (the April Laws), Debrecen, Isaszeg (6 April 1849), Komárom, Buda (21 May),
  Világos (13 August), Arad (6 October); Jelačić from the Drava to Pákozd (29 September 1848) and Schwechat, Windisch-Grätz at Pest (5
  January 1849) and Kápolna, Haynau at Temesvár (9 August); Bem at Nagyszeben, Segesvár (31 July) and Temesvár; Paskevich over the Dukla
  pass to Debrecen and Világos. Four tracks. Tied to 1849 Hungarian Nationalists from the Austrian Empire and its reversal (key 1853, plays
  1849). No fall: the border data has no outline for the Hungarian state of 1849.
- russo_turkish_1877 (war): Chișinău (24 April 1877), Bucharest, Svishtov (27 June), Tarnovo, Shipka, Plevna (19 July to 10 December),
  Sofia (4 January 1878), Plovdiv, Adrianople, San Stefano (3 March 1878); Nevesinje (1875) and Batak (1876), one stop each; Serbia
  (Belgrade, Đunis, Niš); the Caucasus (Alexandropol, Ardahan, Kars 18 November 1877, Erzurum); Austria-Hungary in Bosnia (Brod, Sarajevo).
  Six tracks. Tied to eleven changes: 1877 Russian Empire from the Ottomans (Bulgaria), 1880 Principality of Bulgaria from Russia and
  Ottoman Empire from Russia (the occupation ends), 1885 Montenegro, 1880 Serbia, 1880 Austria-Hungary (Bosnia), 1880 British Empire
  (Cyprus), 1885 Greece (Thessaly, promised at Berlin) and 1880 Russia (Kars; also held by russia_caucasus), all from the Ottomans, and the
  Bessarabia and Dobruja exchange (1880 Romania from Russia, 1880 Russia from the United Principalities). Left out: 1885 Bulgaria from the
  Ottomans (Eastern Rumelia; after the account's years), the renamings of Serbia and Romania (s), 1877 Khedivate of Egypt (l).

data/events33.js:
- indonesia_independence (revolt): Jakarta (17 August 1945), Yogyakarta, Linggadjati, Madiun, Yogyakarta (1 March 1949), Jakarta (27
  December 1949); the British at Jakarta, Surabaya (November 1945), Ambarawa and Bandung; Makassar (Westerling); the Dutch offensives
  (21 July 1947, Rawagede 9 December 1947, Yogyakarta 19 December 1948); Bukittinggi. Five tracks. Tied to 1946 Republic of Indonesia from
  Japan, 1946 Dutch East Indies from Japan, 1947 and 1949 Dutch East Indies from the Republic, 1950 Republic from the Dutch East Indies.
  Left out: 1946 Dutch East Indies from Australia (d). Brings down the Dutch East Indies in 1949.
- angola_civil_war (civil): the South African column of 1975 (Ondjiva 14 October, Lubango, Lobito, Ebo 23 November, out in early 1976);
  Ambriz, Quifangondo (10 November 1975), Luanda (11 November 1975; 27 May 1977); Cassinga (4 May 1978), Jamba, Mavinga (1987), Cuito
  Cuanavale (1988); Luanda (October 1992), Huambo (1993), Kuito, Bailundo (1999), Lucusse (22 February 2002), Luena. Four tracks. Tied to
  1976 People's Republic of Angola from the Estado Novo. No state falls.
- south_sudan_wars (revolt): Torit (18 August 1955), Juba (1965), Addis Ababa (1972); Bor (16 May 1983), Itang, Kapoeta, Nasir (1991), Bor
  (15 November 1991), Rumbek, Naivasha (9 January 2005), Juba (9 July 2011); Khartoum (1983, 1989), Aweil (1988), Bentiu (1999); the boys'
  walk from Bor to Pinyudo, Pochalla and Kakuma. Four tracks. Tied to 2014 South Sudan from the Republic of Sudan (the border data draws
  South Sudan from 2014). No state falls.
- menelik_conquests (conquest): Entoto, Embabo (June 1882), Naqamte, Jimma, Kaffa (1897), Lake Turkana (29 March 1898); Azule (September
  1886), Chelenqo and Harar (January 1887), Jijiga; Addis Ababa (1889), Wolaita (1894), Borana (1897); Beni Shangul (1898). Four tracks.
  Nothing tied and no state falls: the border data's Ethiopian Empire has one outline through these years and it has no Kaffa, Wolaita or
  Harar.

data/events34.js:
- serbian_revolution (revolt): Orašac (14 February 1804), Ivankovac, Mišar, Deligrad, Belgrade (8 January 1807), Čegar (31 May 1809), Niš,
  Belgrade (October 1813); Takovo (23 April 1815), Ljubić, Dublje, Belgrade, Radovanje (1817), Kragujevac (15 February 1835). Two tracks.
  Tied to 1805 Principality of Serbia from the Ottomans, 1814 Ottomans from Serbia, 1815 Serbia from the Ottomans. No state falls.
- irish_independence (revolt): Dublin (the GPO 1916, the Mansion House 21 January 1919, Croke Park 21 November 1920, the Custom House 25
  May 1921, the truce of 11 July 1921, the Four Courts 28 June 1922), each at its own building so the track has length; Soloheadbeg, Cork,
  Kilmichael (28 November 1920), Cork (11 December 1920), Béal na Bláth (22 August 1922), Ballyseedy; Belfast (1920, 1921, 1922). Three
  tracks. Tied to 1922 Irish Free State from the United Kingdom. No state falls.
- ghana_empire (conquest): Dhar Tichitt, Koumbi Saleh, Awdaghust (about 990), al-Bakri (1068); the gold road from Bambuk to Sijilmasa;
  the Almoravids at Awdaghust (1054) and the doubted conquest of 1076; the Sosso (1203) and Walata (1224). Four tracks. Tied to 1202 Sosso
  Empire from the Ghana Empire. Brings down the Ghana Empire in 1203 (the border data ends it in 1201).
- wari_tiwanaku (colony): Huari, Huarmey, Viracochapampa; Pikillacta, Cerro Baúl (to about 1050), Huari's end; Tiwanaku to Omo, to
  Cochabamba and to the Atacama; Tiwanaku's end. Six tracks. Nothing tied: the border data draws neither state.

data/events35.js:
- palmares (war): the Dutch expeditions (1644, 1645), the peace of 1678 and Cucaú; Jorge Velho from the interior (1687) to Porto Calvo
  (1692), Macaco (early 1694) and Zumbi's death (20 November 1695); Raposo Tavares from São Paulo to Guairá (1628 to 1632) and Mbororé
  (1641); the gold of Minas Gerais. Four tracks. Nothing tied: the border data draws no Palmares.
- west_papua (occupation): the Arafura Sea (15 January 1962), Kaimana, Fakfak, Sorong; Hollandia (1961), the United Nations (1 October
  1962), the handover (1 May 1963); Manokwari (1965), the Paniai lakes (1969), the Act of Free Choice from Merauke (14 July) to Jayapura
  (2 August 1969); Freeport (1967). Four tracks. Nothing tied: the border data shows western New Guinea as Indonesian from 1950 (inside
  the change 1950 Republic of Indonesia from the Dutch East Indies, which indonesia_independence holds).
- herero_nama (war): Okahandja (12 January 1904), the Waterberg (11 August), the Omaheke, the order of 2 October 1904, Bechuanaland;
  Gibeon, Witbooi's death (29 October 1905), the Karas mountains; Swakopmund, Shark Island, the closing of the camps (27 January 1908).
  Three tracks. Nothing tied. south_africa_namibia tells the rising, the Waterberg and the order in its Before section; this account adds
  the Nama war, the camps, the numbers and what Germany and Namibia have done about it since.
- sino_french_war (war): Paper Bridge (19 May 1883), Sơn Tây, Bắc Ninh, Bắc Lệ (23 June 1884), Lạng Sơn, Bang Bo (24 March 1885), the
  retreat; Huế (August 1883); Fuzhou (23 August 1884), Keelung, Tamsui (8 October 1884), the Pescadores; Tuyên Quang; Tianjin (9 June
  1885). Five tracks. Tied to 1885 French Indochina from the Nguyễn Dynasty (d; also held by french_indochina). No state falls.
  The other East Asian candidate, Japan's seizure of Korea, is already told in japan_empire and was not written.

- Kinds as given above; figures (EFIG): cavalry for the Troubles, pikeman for the Three Kingdoms, tank for Angola, camel for Ghana, walk
  for Wari and Tiwanaku, conqueror for Palmares, rifleman for the rest. Scenes: marks only where a stop's own note says what happened.
- Tracks: app.js reads r to r6. While an account is watched its tracks play one after another in that order, so three accounts were
  reordered after the first build to run in order of time (the risings of 1875 and 1876 before the Serbian war and the Caucasus in
  russo_turkish_1877; the Hungarian side first in hungary_1848; Makassar before the Dutch offensives in indonesia_independence), with
  their scene marks renumbered.
- mvaudit/check_new.js (new, kept): `node mvaudit/check_new.js . <ids>` checks each account's places, track years, links, kind, figure,
  scene marks, tied keys (against borders.json, key year from index 8) and falls (a record within five years). All sixteen are clear.
- Story text from model knowledge, not checked sentence by sentence. Key facts were looked up on 6 December 2026, most of them by reading
  the Wikipedia page for each subject against a numbered list of claims; the sources, the points where sources disagree and the long
  lists of sentences that were not looked up are at the top of each of the four files. Points the pages corrected and the text follows:
  the April Laws' assent (April, the day left out), Tula's surrender (10 October 1607), the Poles' entry into Moscow (21 September 1610),
  Deulino (11 December 1618), the debt Indonesia took over (4.5 billion guilders), Rawagede (9 December 1947, about 431 men), the Lusaka
  agreement (1994), the peace of 2005 signed in Nairobi, Wolaita tradition's dead, the camps' closing (27 January 1908), the Germans
  killed in January 1904 (123), the Kaiser's withdrawal of the order (December 1904), Soumaoro Kanté's name, Awdaghust's fall (1054).
  Points where the page read and the text differ, on purpose: the Akkerman Convention (1826 in the text; the page says 1828), Macaco's
  fall (early 1694 in the text; January in the page, 6 February in most histories), the start of the fight for Surabaya.
  Present-day sentences looked up: Unity Day; the State Opening of 13 May 2026; Hungary's election of 12 April 2026 and the rallies of
  15 March; Bulgaria's Liberation Day; the Dutch apologies and Rawagede; Angola's president, census and OPEC exit; South Sudan in 2025 and
  2026 and the election date of 22 December 2026; Ethiopia's election of 1 June 2026; Serbia's Statehood Day and the Kragujevac rally of
  15 February 2025; Northern Ireland's first minister and the survey of October 2024; Koumbi Saleh and the Soninke; Tiwanaku on 21 June
  2026 (year 5534, 800 visitors, the blockades); the quilombola census; the Papua conflict's dead in 2025; the joint declaration of 2021
  and Namibia's remembrance days of 2025 and 2026; the border treaty of 1999. Not looked up: listed in each file.
- tests/t43.js and tests/t44.js (copies of t42 for the sixteen ids); tests/shot_acc.js takes a picture of one account's route in the
  clear part of the screen. Tests t2 (297 accounts, 1,173 entries opened, no errors), t4, t20 (run alone), t21, t24, t37, t43 and t44 pass.

## Round 109: twenty-seven more Progressions and discoveries (91 in all)
- The user asked for the remaining Progressions and discoveries ("about 15 candidates"). data/progress3.js holds 27, in the form of
  data/progress2.js (history, Around You Today with five or six present-day ties, links to accounts and to other entries). The fifteen
  that were listed: the heavy plough and the three-field rotation, the stirrup, paper money, the telescope, the metric system, canned
  food, dynamite, the periodic table, insulin, radar, the jet engine, the laser, navigation by satellite, electricity from sunlight,
  electricity from the wind. Twelve more that were not on the list, added because the user asks for as much as a round can carry: the
  calendar, water wheels and windmills, spectacles, Mercator's map, cement and concrete, the battery, the bicycle, the sewing machine and
  ready-made clothes, blood groups and transfusion, air conditioning, oral rehydration, the Geneva Conventions. The user has not yet
  said whether they want the twelve; each is one object in the file and can be taken out without touching anything else.
- None repeats a Thing or an existing entry. Where an older entry already mentions a subject in a clause (the metric system under the
  Enlightenment, radar and satellite navigation under radio, the laser under quantum physics, bacterial insulin under DNA, air
  conditioning under refrigeration), the new entry tells what the clause does not. The alias "air conditioning" moved from
  g_refrigeration to g_aircon, so a search for it opens the new entry.
- Text from model knowledge, not checked sentence by sentence. Key dates and present-day figures were looked up on 6 December 2026 on 41
  Wikipedia pages (stored copies of September to November 2026), one page per call against a numbered list of claims; two facts that
  rested on one page were checked again by web search (the United Nations resolution "Correct the map" of 4 September 2026, 164 to 1
  with 6 abstaining; the International Criminal Court's 125 members and the five notices of leaving given in June and July 2026). The
  pages read, the points where sources differ and the long list of sentences that were not looked up are at the top of
  data/progress3.js.
- mvaudit/check_pg.js (new, kept): `node mvaudit/check_pg.js .` checks every Progression's fields, id, place, year, links and aliases
  and prints the text lengths of the newest file. It reports two shared aliases from earlier rounds ("transistor", "genetics"), left
  as they were. tests/shot_pg.js (new): `node tests/shot_pg.js <id> <out.png> [more ids]` opens entries in the built page and takes a
  picture of the first.
- Tests: t2 (1,200 entries opened, 297 accounts, no errors), t4, t8 (the Progressions rows on the timeline: nine rows, no overlaps),
  t21 and t23 pass. No change to app.js, page.html or style.css.

## Round 110: Yemen's war from 2014, a timeline in three parts, wars and battles on the map, and a view that follows what is watched

The user's requests of 6 December 2026, each with what was done.

**Yemen's war from 2014 (data/events36.js, `yemen_2014`, 298 accounts).** The last account on the widening list, held back in round 109 and
asked for by the user. Six tracks, 29 stops: the Houthi advance from Saada to Aden (2014 to 2015), the coalition's counter-advance from
Aden to Hodeidah (2015 to 2018), the Marib front (2015 to 2022), the Red Sea (2023 to 2025), the southern council's offensive and its
defeat (December 2025 to January 2026), and the Houthi offensive of 2026 to the approaches of Aden. Kind civil, figure rifleman, a line
in data/scenes.js, an empty list in data/evmv.js (the border data draws one Yemen and no change this account covers), no fall. Tied from
yemen_1962, gaza_2023 and iran_war_2026, and to the war 'Yemeni civil war' in the list by death toll. The top of the file lists what was
looked up on 6 December 2026 (Wikipedia's pages on the takeover, the war, the intervention, the southern campaign and the 2026
offensives; The National of 2 December, Reuters of 5 December, Daily Sabah and Siasat of 30 November) and what is from model knowledge.
The present is as of 5 December 2026: the coalition's 'decisive military response', the Houthi ceasefire terms sent through Oman on 29
and 30 November, the UN envoy's statement of 2 December.

**The timeline is three parts, each with its own height (buildTL, tlParts, tlFit, SEC in app.js).** Below the periods and the year marks
(now one row directly under the periods) sit the accounts, the Progressions and discoveries, and the wars by death toll. Each part is a
box (`.sec[data-s]`) with a label above it and a line under it (`.sgrip`). Dragging the line sets that part's height (S.secH, kept in
localStorage as wiSecH; the key "mj" is the accounts part while "Major events, one by one" is on); a double-click sets it back. Each
part has a short form (thin bars, as before) and a named form (one bar to a free row, with its name, as the major strip and the expanded
wars already had; new for the Progressions). A part shows its named form when it is dragged at least 16 px taller than its short form,
when the wars button is pressed (the wars) or in Major mode (the accounts). A part lower than its rows scrolls inside itself by dragging,
and its label then says rows are out of sight. The wars button still expands the wars and clears any height set for that part.
- The complaint that the major strip stayed five rows high when the timeline was dragged taller: when the whole box (S.tlH, the top
  grip) is taller than the parts need, the spare height goes to the parts that have rows out of sight and no height of their own set, so
  the major strip opens to as many rows as fit.
- Old classes `.mlanes`, `.wlanes`, `.mjl` are gone; tests t8, t16 and t37 were changed to read the new parts.

**The clock is left alone.**
- The two mode buttons keep the year (runMode in buildTL). 'All of history' carries on playing from that year if the map was playing;
  'Major events, one by one' waits at that year and Play starts the first major event beginning in or after it. This reverses the rule of
  round thirteen at the user's request. The opening box's two Play buttons still start from the beginning.
- The stop button (and Escape) hold the year showing when pressed (closeDet restores S.year after clearing). In the tests of this round
  the button never moved the year; what did 'snap' was the drawing: in 'All of history' any jump into the middle of an account (the stop
  button, a click on the timeline) drew that account complete, as if it had jumped to its end, or from nothing if the year was its first.
  seekAll now draws an account under way as far as the share of its years gone by.

**Battles and wars.**
- Opening a battle or a war takes the map to its place and its first year at once (focusOn), with a white ring on the spot (source
  wi-sel, cleared with everything else a box put on the map). A battle is shown at zoom 5.5; a war is framed on its recorded battles when
  they fit one view, otherwise on its mark at zoom 3.2.
- On the map: battles were dots only and wars were not on the map at all. Battles are now small crossed swords from zoom 4.5 (layer
  wi-bt-ic; the dots stay below that zoom, so there is one mark per battle at any zoom). Wars are a square badge with crossed swords
  (layer wi-war) through the years each lasted, larger for a higher toll, with the name; a switch and a key line in the Key box; hover
  card and click.
- War positions (data/warnow.js, WI.warat): the list gives no place, and the old build put each war at the middle of a country or of
  several (the Second World War in Iran, the American Civil War in Kansas, the First Indochina War in France). All 133 now have a place
  chosen by hand, with its name, from model knowledge; the box and the hover card name it and say it stands for the whole war. The Cold
  War has none and is not drawn.
- Around You Today: every war box has one (warNow, nowBlock). 56 wars were already tied to an account by name; 43 more are tied by hand
  (WI.waracc), 28 of them marked as 'part' (WI.warpart: the account covers part of the war or tells it within a longer story, and the box
  says so); 34 wars with no account have a text of their own (WI.warnow), written from model knowledge, with the present state of the nine
  still being fought or just ended looked up on 6 December 2026 (sources at the top of the file). A battle box shows the text of the
  account or war it was part of, under a line saying whose text it is; the 11,614 battles have none of their own.

**'Watch it unfold on the map' zooms as well as centres (fitOf, camPad, camLeg).** At each stop reached, the view moves to hold the stop
just left, the stop reached and the next one, never showing less than about 8 degrees across, up to zoom 6.6 (5.5 in the test browser,
which runs out of memory past 6); a view already close to the right one is left alone; when the account ends the view draws back to the
whole of it. Nothing moves after the reader drags or zooms by hand (S.free). The fit uses the real height of the timeline and of the note
at the top (camPad), not the fixed 176 px of pad(); pad() is unchanged for everything else. On a small window the note at the top and the
timeline leave a thin strip of map, and the zoom is limited by that strip.

**Asked and answered in the reply, nothing built:** what else could show an account like the Beaver Wars spatially (the homelands of each
people as tinted areas, each side's strand in its own colour at the same time, where the defeated went, the rivers and trade routes fought
over, a zone of control growing and shrinking, villages destroyed and founded, numbered steps left on the map). The list is in HANDOFF.md.

**Tests.** tests/t45.js covers all of the above (parts and their lines, the major strip growing, the year kept by the mode buttons and
the stop button, an account drawn part-way after a jump, the following view, battle and war focus and ring, icons, 133 wars with text and
place, the Yemen account). `node mvaudit/check_new.js . yemen_2014` is clear. Not seen on a real screen: the drag lines, the named
Progressions bars, the war badges among everything else on a crowded map, and the following view at full speed.

## Round 111: every row of the key a switch, pictures shown whole, the wheel on the timeline, About and Method brought up to date

Asked for by the user on 8 December 2026. No new accounts or data; app.js and style.css only.

**Removed from About.** The end of the first paragraph ("and for each invasion it says three things in order…") and the whole second
paragraph ("Invasions are the thread because…"), as quoted by the user. The lede under the title in the left box still says much the
same in one sentence and was not named; ask before touching it.

**Every row of the key is a switch.** The user listed rows of "What the icons mean" and asked that each can be switched on and off.
- S.lg holds the rows switched off, by key: `k:` a kind of movement (the colour rows; kLeg maps an account's kind to the row that
  shares its colour, so war goes with conquest, partition with collapse, show of force with revolt), `f:` the figure of an account
  (Where an account took place), `m:` a kind of border change (mvCat), `p:` a kind of pin along a route, `c:` a kind of city figure,
  `cs:` a state of a city (growing, shrinking, losing half, fading). S.lgV counts changes and is part of the signatures that guard
  the map updates. lgRow and lgHead build the rows; each group has "all on" and "all off".
- What a row does: evOff(e) leaves an account out of drawAll (band, line, figures, title, pins), of the dots and of the earlier
  routes (filters). An account being watched is always drawn. A figure row also takes the group of figures off a stretch whose
  figure it is (the ship rows on stretches at sea). moves() skips changes of a kind switched off (ring, icon and label; the dark
  trace of the new border and the filling-in of a conquest are separate switches further down and are not touched). markFeats skips
  pins of a kind switched off. cities() skips city figures and states switched off. applyLg redraws at once.
- The first part of the key (the marks) is rows of `label.lgr` whose `data-l` lists the existing switches each stands for (S.bt,
  S.mv, S.rc0 and so on; the first row is tBand, tLine, tFig and tTag together; "Castle or fort" is rc4 and fortu). lgSync keeps
  them and the boxes under "On the map" and "Toggle any part playing" in step. The records row was three to a line and is now one
  row each, with the dissolved organisations (rc6) added. New: S.hgt, the height tint and relief of the Atlas (layers atlas-tint,
  atlas-depth, atlas-relief; applied again after a change of basemap).
- The row "A link found by the search box" was removed: the search has not offered connections since round eleven (pairOf returns
  null), so nothing draws that line.
- One listener on #tr2Body handles all rows, because the icon list is drawn again on every change of basemap.

**Pictures are shown whole.** `.hp figure img` was `width:100%; max-height:260px; object-fit:cover`, which cut every picture to one
window. Now the picture keeps its proportions, as wide as the box allows and no taller than the box (`100vh - --tlh - 110px`, at
least 240 px). When the box is widened (⇄) a 960 px copy is asked for where the original is that large (data-big; the 500 px copy
is data-mid), and swapped back when narrowed. A tall picture is therefore narrower than the box and centred.

**The timeline can be scrolled up and down.** The wheel handler turned every up-or-down wheel into a sideways slide, so rows out of
sight (always the case in "Major events, one by one") could only be reached by dragging, and a drag moved both ways at once. Now an
up-or-down wheel over a part with rows out of sight scrolls that part; over a timeline lower than its parts it scrolls the parts;
with nothing out of sight, or with Shift held, it slides through time as before. A drag is locked to the direction it starts in.

**About and Method rewritten to match the map** (buildInfo, and three passages in buildMore). Gone: "Everything this led to", the
search for connections, "two entries are consequences", country pages "not written by hand", records "start switched off", undated
forts "remain only on that map", "each war's dot is a handle". Added: the two modes as they now behave, the three parts of the
timeline and how to scroll and size them, Why, the buttons of the box, the key's switches, state and country histories and their
playback, the chart, the tour; in Method the kinds of account, how border changes were noted and marked (counts read from
data/mvkind.js at run time), the hundred-claim sample of round eighty-seven, cities, band widths, and that this is a history map
whose 2026 passages are not kept current. **Entries With a Recording**: a list in About of the 14 entries in data/sounds.js, in order
of time, each name opening its entry (one listener on #about, since buildMore adds to its innerHTML afterwards).

**Tests.** tests/t46.js covers all of it (a stand-in tall and wide picture is served in place of Wikipedia's). t2, t4, t8, t12, t16,
t19, t20, t21, t22, t23, t37 and t45 pass. Not seen on a real screen: the wheel on a real trackpad (the test sends plain wheel
events), and real pictures at both widths.
