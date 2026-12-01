# Who Invaded Whom: handoff for a new chat

Written 30 November 2026, after round twenty-nine. Read this first, then `who-invaded-whom-src/README.md` in the repo for the round-by-round notes (rounds five to twenty-nine).

## What it is
`who_invaded_whom.html` in github.com/WelcomeToYourGalaxy/maps: a single-file world-history map (MapLibre 5.24 + the shared CulpritsBasemaps engine). It is the history counterpart of `wars_militaries_weapons.html`, which covers the present only. Live at https://welcometoyourgalaxy.github.io/maps/who_invaded_whom.html

## How to work on it
1. Add the repo with push access (the user has approved pushes from chat; say so if the tool asks). Clone shallow. Other sessions push to the same repo (for example a daily "slaughter map" build), so `git pull` before starting and, if a push is rejected, `git fetch --depth=20 origin main`, rebase your one commit onto it, and push again.
2. Source is `who-invaded-whom-src/`: page.html, style.css, app.js, engine.html, build*.py, the big *.json data, `data/*.js`, plate.webp.
3. Build: `python3 build.py OUT.html`, then copy the html to the repo root as `who_invaded_whom.html`. `forts_undated.json` stays in the source folder and is read by the live page from GitHub Pages, so it must be in the repo.
4. Test before every push (headless Chrome through playwright at /opt/npm-tools, software rendering; serve the built page on localhost:8765):
   - `tests/t2.js` opens about 1,000 entries of every kind and every country's playback list and must print no errors.
   - `tests/t4.js` (mode buttons, timeline and map in step, drop-downs, state playback), `tests/t6.js` (border updates correct, worker threads, resolution), `tests/t1.js` (nothing drawn on early slides, forts timing), `tests/t7.js` (the Iran account), `tests/t8.js` (round twenty-four: speed, timeline rows, major-only strip, even pace, border-change words), `tests/t9.js` (round twenty-nine: every state box and state playback; written state histories; no lists of km² figures), `tests/perf.js` and `tests/wprof.js` (counts of map updates and CPU profiles).
5. Commit to main with the session's attribution trailers, push, then check the live URL for a string from the new work. Pages takes one to three minutes.
6. Update this file and the README, and write this file to the project doc `claude/who-invaded-whom-handoff.md`.

## Data files, in build order
events1–9 (151 accounts; events9 is the 2026 war on Iran), revise1 to revise5 (fuller b, x and n for the 68 shortest accounts; they override the event files), now2, eras (25 periods), entities, people, extra_ents, progress and progress2 (64 "Progressions and discoveries"; progress2 carries its Around You Today inside each entry), now4 (Around You Today for the first 41), notes (one-line notes for route places), now3, links, inv (invading states for 128 accounts), hand (hand-drawn routes for 5 events, and the first 32 short country histories, all now replaced), hand2 to hand19 (country histories; later files override earlier ones by country code), sounds (hand-picked recordings), kinds, states1 (written histories of states, WI.sthist, keyed by the state's exact name in the border set).

An account can carry `air: true` (its lines join places struck and are not ground routes) and `co: [codes]` (countries to tie it to).

## Standing rules from the user
- Goes by Commander (they/them), works alone: never "our". Map text must not mention them.
- No fabrication. Say plainly what is untested or unsourced. Text written from model knowledge must be labelled as unchecked in the notes and in the reply.
- The model's own knowledge stops in mid-2026. Anything later (the Iran war, Gaza's present state, the Israeli election, Ukraine talks, Iraq's government) was looked up and is marked in the data as taken from news reports of 30 November 2026. Look things up before writing about the present.
- Plain prose for a novice. No purple prose, aphorisms or sentences built to land on a punch. Show the case or figure.
- No orange, yellow or neon. Earthy, muted colours. Sleek markers matched to the basemap.
- Do not filter datasets on their behalf.
- "Around You Today" is the strongest part: every entry needs 5–6 concrete present-day ties, the weightiest first. Word origins are the weakest kind of tie and go last, if at all.
- Things that were not invasions must not be labelled invasions (data/kinds.js). The non-invasion category is named "Progressions and discoveries" (the user's wording; they rejected "Turning points other than invasions").
- Recordings: one picked by hand per entry, belonging to that event, named by exact file, with its reason printed. No stand-ins by region or period, nothing that could offend, none where nothing fits. Never take whatever audio an article happens to carry: it is usually someone reading the article aloud.
- Points on the map must only show in the years they existed. Nothing may show on the pre-civilisation slides.
- Never lower the map's resolution or detail to gain speed. The user noticed and rejected it. Speed must come from doing less work.
- While playing, the timeline must never run ahead of what the map shows.
- "All of history" and "Major events, one by one" both start on the flat map, from the beginning, playing.
- The three lists inside an account are drop-downs, closed by default.
- Asked for in round twenty-four and done: every border change has its own short words; progressions on the timeline must not overlap; the timeline shows only the major events while that mode is on; "Show it on the map" sits under the title in war and battle boxes; normal speed is the old 4×; an "Even pace" option slows the years where much changes and speeds them where little does.
- The user wants pushes made directly, never files to upload, and replies kept short and plain.
- Feedback on one story map applies to the others.
- History sections must never be a dry list of events or of figures taken from the data (round twenty-nine). Write the history; keep the figures in the lists below it.

## State after round twenty-nine
- **Countries:** all 239 have a written history at full length (first peoples, belief, language, government, main events, the present). The last 29 (data/hand18.js, data/hand19.js) include places with no settled people (Antarctica, the French Southern Lands, South Georgia, Heard Island, the British Indian Ocean Territory); their pages say so and tell what happened there. Each country page has "Play its history on the map": accounts tied to it, wars on its soil, its other battles by period, with the page left open beside the map.
- **States:** every state from the border set has its own playthrough (accounts that name it, plus one stop per period saying whom it grew against and lost land to). 38 of the 1,551 have a written history (data/states1.js, about 290 words each, from model knowledge). The rest show the opening of their Wikipedia article, fetched live and credited, and a short summary of their border changes. The user rejected the earlier text, which listed km² gains and losses year by year: "that's not history, it's data".
- **Progressions and discoveries:** 64. Things already entered under Things (gunpowder, paper and printing, the alphabet, the horse, the stock market, smallpox in the Americas) are not repeated. The 23 added in round twenty-one have unconfirmed reference titles.
- **Accounts:** 151. 69 have had the pass for terse passages (Ukraine, twelve in data/revise1.js, fourteen each in data/revise2.js to revise5.js). Gaza and Iran were current to 30 November 2026.
- **Border-change words** are generated from the border set (mvShort and moveText in app.js) and repeat its mistakes; none is hand-written. **Even pace** speeds up early history and slows 1000 to 1950, but runs the years after 1950 faster than the set rate because the border set has few changes there; if the user wants recent decades slower, raise the weight of battles and accounts in EVEN (app.js).
- **Speed:** routes redraw about 15 times a second; every map update is skipped when nothing changed; borders are sent as differences; two to four worker threads; the clock waits for the map. None of this has been measured on a real graphics card. The user has been asked several times how it runs on their Mac and has not yet said.
- **Recordings:** 14 entries, each file confirmed to exist on Wikimedia Commons, none played end to end.
- **Undated forts:** 72,661, each shown only in the span of years set for its type (40 spans in build_forts.py, written from general knowledge).

## Outstanding, in the user's order of weight
0. Written histories for more states (asked for in round twenty-nine; 38 of 1,551 done). Rank the states by size, years and number of border changes, skip names already in WI.sthist, and write the next batch in data/states2.js as `Object.assign(WI.sthist, {...})`, added to build.py after states1.js. Each text: what came before, the state's history with causes and consequences tied together, how it ended and what it left. Not a list of events.
1. Country histories: all written; what remains is keeping their last sentences current. Still to replace when the event has happened: The Gambia and Guinea-Bissau (data/hand13.js; elections of 5 and 6 December 2026), Fiji (data/hand14.js; referendum announced for 9 December 2026, election due by 6 February 2027), Guyana (data/hand14.js; no World Court ruling by 30 November 2026), Belize (data/hand15.js; World Court hearings February and March 2027), Palestine (data/hand15.js; elections now set for 11 September 2027), the Northern Marianas (data/hand17.js; the run-off count gave Ralph Torres 53 per cent but was not certified in the pages read), the British Indian Ocean Territory (data/hand19.js; the treaty with Mauritius was stalled in October 2026), San Marino and Andorra (data/hand18.js, data/hand17.js; the European Union agreement signed 19 October 2026 awaits the European Parliament and, in Andorra, a referendum). Replaced in round twenty-six from reports read on 30 November 2026: São Tomé, Western Sahara, New Caledonia, Palestine. Not looked up for 2026: Brunei, Bhutan, Saint Lucia, Curaçao, Kiribati, Micronesia, Grenada, Jersey, Aruba, Antigua and Barbuda, Dominica, Cayman Islands, Bermuda, Guernsey, American Samoa, Saint Kitts and Nevis, Sint Maarten, Monaco, Turks and Caicos, Liechtenstein, Saint-Martin, British Virgin Islands, Åland, Palau, Anguilla, Nauru, Wallis and Futuna, Saint-Barthélemy, Saint Pierre and Miquelon, Montserrat, Saint Helena, Antarctica, Falklands, Norfolk Island, Vatican, French Southern Lands, Pitcairn, South Georgia, Heard Island. Also re-read the histories written before round nineteen for sentences about the present that have dated (Hungary's was found and fixed in round twenty; the rest were not looked up). Population figures in hand18 and hand19 follow the figure in each page's heading where one is given; the heading figures for the Faeroes, the Turks and Caicos and Saint-Martin look out of date and their texts give no number.
2. More material and detail per event: more accounts, more dated steps, hand-drawn routes (5 of 151; WI.hand in data/hand.js). The 23 accounts with no invading state were reviewed in round twenty-two and rightly have none (no outline advances), so frontiers are closed. The today-map `wars_militaries_weapons.html` has not been updated for the 2026 fighting in Iran and Lebanon.
3. A pass over all accounts for passages too terse to follow: 69 of 151 done. Work up from the shortest; put rewrites in a new data/revise6.js in the same form as revise5.js (its own variable name, WI.revise6) and add it to build.py after revise5. To find the next ones, list the accounts by the combined length of b, x and n, leaving out the ids already in revise1 to revise5. The rewrites point to other accounts in words ("as the account of the Mauryas tells"), not by position, because the order on the map can change.
4. Source check. Nearly all text is from model knowledge: the accounts, the 64 Progressions and discoveries with their Around You Today texts (progress.js, now4.js, progress2.js), the fort spans, and the country histories. Only start years were compared with DBpedia.
5. More recordings, one at a time. Wikipedia's API rate-limits the sandbox hard: ask for a few titles at a time with pauses, and confirm each file on Commons (see README round twelve).
6. If the user reports lag: borders are still the largest cost while playing. Do not touch resolution.
7. More Progressions and discoveries if the user asks again. Not yet covered: farming tools such as the heavy plough and crop rotation, the stirrup, paper money, the telescope, the metric system, canning, dynamite, the periodic table, insulin, the jet engine, radar, the laser, satellites for navigation, solar and wind power. Check the Things list first so nothing is entered twice.
8. Atlas plate: north-east Siberia and anything above about 72°N were left as painted.

## Sandbox notes
- The tests name the folder `/home/claude/welcometoyourgalaxy/maps`; clone there, or link that path to the clone.
- Wikipedia and Wikimedia are reachable but rate-limited. GitHub Pages is reachable.
- WebFetch reads only the first part of very long pages (the 2026 Iran war article was read to about a fifth).
- In round twenty-six the tool that adds the repo with push access refused at the start of the session and accepted when asked again after the work was done. A plain clone of the public repo works for reading in the meantime; it cannot push until the repo is added.
- The built page is about 16 MB; the repo clone is about 1.7 GB.
