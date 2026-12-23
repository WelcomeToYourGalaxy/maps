# Illegal Drugs Worldwide: the story on the Drug Underworld Map

Source of the story played on the Drug Underworld Map (WelcomeToYourGalaxy/capture). The build still writes a stand-alone `drug_trade.html`, which is no longer published, and `capture_story.json`, which the map uses. It is a story of the illegal drug trade worldwide, told from the top down: the market as a whole, the world level, the national level, the business that crosses every level, the local level, and why the system lasts. It is built on the shared story-map engine (taken from `shadow_banks.html`, so it carries the read-aloud control, the reference library box, the place-names switch, the starfield and the hover glossary).

- `story.py` — the six parts, 11 chapters and 39 slides; every slide that states a measured fact carries its source link in `src`. Figures about the case records and groups are written in from the data at build time.
- `common.py` — slide and chapter helpers, the places used for the camera, pins and lines, and the shared source links
- `essays.py` — the reference library: 12 long essays, each with its sources and the chapters it draws on
- `orgs.py` — the directory of bodies, each at its head-office city (criminal organisations at their home ground)
- `records.py` — the 38 documented records written for the story, and the hover glossary
- `build.py` — assembles everything into `drug_trade.html`, writes the About and Method text from the counts, letters the Atlas plate and checks the text for banned words (paths inside are those of the build machine and need adjusting)
- `data/capture.json` — the compiled dataset extracted from `capture/index.html` on 18 December 2026: 193 country rows (Global Organized Crime Index 2025, including the cocaine, heroin, synthetic drug and cannabis market scores), 182 cases against officials, 240 against companies, 1,179 groups and 183 routes

Engine changes made in `build.py`: the ring layer becomes the small dots (groups) with a new thin-line layer (routes), shown on narrative slides and hidden on data slides; class maps can have four classes; world-scale slides without pins are framed like the data slides and carry no stray place label; the key, tooltip and country card are reworded; five record-status labels are added.

Four records in the source dataset had lost a dollar figure (García Luna, Yarrington, MSC Gayane, Kaloti). `build.py` restores the first from the court judgment and rewords the other three without the figure; see `FIX`.

Later additions: `engine_extra.py` (run by `build.py`) makes the dots and routes larger and outlined, and opens a card with the dataset's note when a dot or route is clicked; `engine_cards.js` holds those two card functions; country cards carry the dataset's country account. The national chapter maps each kind of law with its own dataset (death penalty, compulsory centres, decriminalisation from Release 2016, legal cannabis). The capture map (`/capture/`) has a Play the story button that opens this map over it.

## The same story inside the Drug Underworld Map

The build also writes `capture_story.json` next to the output page. The Drug Underworld Map
(WelcomeToYourGalaxy/capture) plays the story on its own map from that file; to update it,
run `python3 story-src/refresh_story.py capture_story.json index.html` in the capture repo.
