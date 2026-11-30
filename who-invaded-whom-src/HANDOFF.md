# Who Invaded Whom: handoff for a new chat

Read this first, then `who-invaded-whom-src/README.md` in the repo for the round-by-round notes.

## What it is
`who_invaded_whom.html` in github.com/WelcomeToYourGalaxy/maps: a single-file world-history map (MapLibre + the shared CulpritsBasemaps engine). It is the history counterpart of `wars_militaries_weapons.html`, which now covers the present only. Live at https://welcometoyourgalaxy.github.io/maps/who_invaded_whom.html

## Where everything is
- Source: `who-invaded-whom-src/` in the repo (page.html, style.css, app.js, engine.html, build*.py, *.json, data/*.js, plate.webp, plate_orig.webp). Build: `python3 build.py who_invaded_whom.html`, then copy the html to the repo root.
- Data files, in build order: events1–8 (150 accounts), now2, eras (25), entities, people, extra_ents, progress (41 progress and science entries), notes (one-line notes for route places; hand-picked recordings), now3, links, inv, hand (hand-drawn routes for 5 events; hand-written histories for 32 countries), kinds.
- Other folders: `wars-today-src/` (patcher for the today map), `infiltration-capture-src/`.
- Push: commit to main with the session's attribution trailers; the user wants pushes made directly, never files to upload.

## Standing rules from the user
- Goes by Commander (they/them), works alone: never "our". Map text must not mention them.
- No fabrication. Say plainly what is untested or unsourced. All hand-written text so far is from model knowledge and has not been source-checked.
- Plain prose for a novice. No purple prose, aphorisms or sentences built to land on a punch. Show the case or figure.
- No orange, yellow or neon. Earthy, muted colours. Sleek markers matched to the basemap.
- Do not filter datasets on their behalf.
- "Around You Today" is the strongest part: every new entry needs 5–6 concrete present-day ties. (The 41 progress entries are still short on this.)
- Things that were not invasions must not be labelled invasions (see data/kinds.js).
- Recordings must belong to the event; no generic stand-ins, nothing that could offend. Each stand-in carries a written reason (WI.sndPick in data/notes.js). Accounts with no fitting pick get none.
- Feedback on one story map applies to the others.

## State after round eleven
- Default basemap is Atlas. Its painted plate was bent onto the true coastlines (warp + narrow repaint; scripts in `plate-tools/`; the unbent original is plate_orig.webp). Closer but not exact: north-east Siberia and anything above about 72°N were left as painted. If the user still sees misalignment, either improve the warp or go back to `initial: "satellite"` (Jurassic).
- Points and time: battles show for a few years after their date; dated records (attacks, nuclear explosions, units, dated bases and forts, test sites, dissolved organisations) show from start to end year; pirate attacks and armed clashes by year; progress entries from their year for a while. The 73,000 forts with no date show in every year (nothing to time them by).
- Each country page has "Play its history on the map", which plays the accounts linked to that country in order. The list is only the accounts linked to the country (Vietnam has 3), so it is thin for most countries.
- 370 route places gained a one-line note (data/notes.js); 19 still have none.

## Outstanding, in the user's order of weight
1. Country histories: 32 of 239 hand-written (WI.coText in data/hand.js, fields b/x/n). The user wants every country written as a full history (culture, politics, major events, not only territory and wars), and then the country playback to draw on it. Widen the playback list to every account whose route crosses the country, plus wars and battles on its soil.
2. More material and more detail per event: more accounts, more dated steps, hand-drawn routes (5 of about 150 done; WI.hand), step-by-step frontiers (38 events lack an invading state in data/inv.js).
3. A pass over all accounts for passages too terse to follow (only the Ukraine account done).
4. Source-checked fact pass (only start years were compared with DBpedia).
5. Expand "Around You Today" for the 41 progress entries.
6. Speed: unmeasurable in the build sandbox (no graphics card). Ask the user how it runs on their Mac before doing more.
7. Recordings and pictures load from Wikipedia in the reader's browser and cannot be tested in the sandbox. Whether each picked article really carries a recording is unverified.

## Testing
Headless Chrome via playwright-core (software rendering). `test10.js` opens 893 entries and must report no errors; `test12.js`, `test16.js` cover progress, recordings (stubbed), forts (stubbed), atlas and country playback. Wikipedia, Wikimedia and the forts file are unreachable from the sandbox.
