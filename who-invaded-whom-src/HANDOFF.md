# Who Invaded Whom: handoff for a new chat

Read this first, then `who-invaded-whom-src/README.md` in the repo for the round-by-round notes.

## What it is
`who_invaded_whom.html` in github.com/WelcomeToYourGalaxy/maps: a single-file world-history map (MapLibre + the shared CulpritsBasemaps engine). It is the history counterpart of `wars_militaries_weapons.html`, which now covers the present only. Live at https://welcometoyourgalaxy.github.io/maps/who_invaded_whom.html

## Where everything is
- Source: `who-invaded-whom-src/` in the repo (page.html, style.css, app.js, engine.html, build*.py, *.json, data/*.js, plate.webp, plate_orig.webp). Build: `python3 build.py who_invaded_whom.html`, then copy the html to the repo root.
- Data files, in build order: events1–9 (151 accounts), now2, eras (25), entities, people, extra_ents, progress (41 turning points), now4 (their Around You Today), notes (one-line notes for route places), now3, links, inv, hand and hand2 to hand9 (hand-drawn routes for 5 events; hand-written histories for 114 countries; hand5, hand7 and parts of hand8 and hand9 replace twenty of the short ones in hand), sounds (hand-picked recordings), kinds.
- `forts_undated.json` is read by the live page from `who-invaded-whom-src/` on GitHub Pages, so it must be pushed with the page. It is made by `build_forts.py` from the Wars map's forts.geojson.
- `tests/`: perf.js (counts map updates while playing), wprof.js (profiles page and worker), t1–t3.js (forts timing, boxes, country playback, every entry opens). They expect the built page at localhost:8765 and headless Chrome via playwright.
- Other folders: `wars-today-src/` (patcher for the today map), `infiltration-capture-src/`.
- Push: commit to main with the session's attribution trailers; the user wants pushes made directly, never files to upload.

## Standing rules from the user
- Goes by Commander (they/them), works alone: never "our". Map text must not mention them.
- No fabrication. Say plainly what is untested or unsourced. All hand-written text so far is from model knowledge and has not been source-checked.
- Plain prose for a novice. No purple prose, aphorisms or sentences built to land on a punch. Show the case or figure.
- No orange, yellow or neon. Earthy, muted colours. Sleek markers matched to the basemap.
- Do not filter datasets on their behalf.
- "Around You Today" is the strongest part: every entry needs 5–6 concrete present-day ties, the weightiest first. Word origins are the weakest kind of tie and go last, if at all.
- Things that were not invasions must not be labelled invasions (data/kinds.js). The non-invasion category is named "Progressions and discoveries" (the user chose this wording in round thirteen, after trying "Turning points other than invasions").
- Recordings: one picked by hand per entry, belonging to that event, with its reason printed. No stand-ins by region or period, nothing that could offend, and none at all where nothing fits (data/sounds.js).
- Points on the map must only show in the years they existed. Nothing may show on the pre-civilisation slides.
- Feedback on one story map applies to the others.

## State after round seventeen
- Speed: per-frame map updates removed (see README, round twelve). Measured only as counts of work and CPU profiles in a sandbox with no graphics card; how it runs on the user's Mac is still their call to report.
- Undated forts are shown by type span. Dated records were already timed.
- 14 entries have a recording. Most have none, by rule.
- Turning-point boxes: no connected-entries block. Timeline rows are titled.
- Country pages: 114 of 239 have a written history; 102 are full-length.
- The war on Iran from 28 February 2026 has an account (events9.js), written from its Wikipedia article and news reports, not from model knowledge. Events after mid-2026 are beyond what the model knows: look them up before writing about them.
- The map is always drawn at full resolution. Do not lower resolution or detail to gain speed; the user noticed and rejected it. Speed comes from doing less work: more worker threads, borders sent as differences, deduplicated updates (README, rounds twelve and fifteen). Playback covers accounts, wars and battles and leaves the country's page open. Every state page has its own playthrough too.
- While playing, the timeline year only moves when the map has drawn it (README, round thirteen). The mode buttons restart from the beginning on the flat map. The lists inside an account are closed drop-downs.

## Outstanding, in the user's order of weight
1. Country histories: 125 still to write, and 12 of the first 32 (UKR IRQ ISR AFG PAK ETH SAU NGA ZAF CAN AUS ARG, in data/hand.js) are short and mostly about wars and territory; they need rewriting at the length and breadth of data/hand2.js, as hand5.js did for six.
2. More material and more detail per event: more accounts (the today-map has not been updated for the 2026 war on Iran and Lebanon; the Iran and Gaza accounts were current to 30 November 2026 and need refreshing as events move), more dated steps, hand-drawn routes (5 of about 150 done; WI.hand), step-by-step frontiers (22 events lack an invading state in data/inv.js).
3. A pass over all accounts for passages too terse to follow (only the Ukraine account done).
4. Source-checked fact pass (only start years were compared with DBpedia). This now includes the 41 Around You Today texts in now4.js, the fort spans in build_forts.py and the country histories.
5. More recordings, one entry at a time, each verified to exist on Wikimedia Commons. Wikipedia's API rate-limits the sandbox heavily; query a few titles at a time.
6. Borders are the largest remaining cost while playing (the whole world is re-sent to the map about once a second in modern centuries).
7. Atlas plate: north-east Siberia and anything above about 72°N were left as painted.

## Testing
Headless Chrome via playwright (software rendering). tests/t2.js opens about 1,000 entries of every kind and every country's playback list and must report no errors. Wikipedia and Wikimedia are reachable from the sandbox but rate-limited; pictures and recordings were not played end to end.
