# Why search (working name)

A map-based tool for teen readers on welcometoyourgalaxy.com. A reader describes something they see a company, government, official, criminal group, nonprofit or wealthy person doing. The tool matches it to a situation type and shows the documented reasons, from everyday to criminal, each backed by a real past case with a source link.

## Files

- `library/_meta.json`: bands, domains, levels, branches, allowed source types, the draft-to-number map, `progress` (one entry per round) and `unverified` (cases left out, with the reason).
- `library/<letter>_<domain>.json`: the library, one file per domain, the source of truth. Situations start as stubs (`status: "stub"`) and become `"built"` when researched.
- `records/<ISO3>.json`: public records a reader can check, per country.
- `build.py`: validates everything and writes `../why_search.html`.
- `notes.md`: decisions, checked facts and rule notes.

## Build

    python3 why-search-src/build.py

It stops with a list of problems if any rule fails:
every built reason has a case with a `source_url`; every case has country (ISO3), level, branch, place precision, source type and coordinates;
every flow has a `source_url` and coordinates for both ends; band 5 reasons have `rules_out`; situation and reason ids are unique; `related` and record `situations` point to real ids.
It prints a note (not a failure) when a case country has no records file yet.

## Numbering

Round 1 merged 21 draft items and added 5 (344 -> 328). `id` is the domain letter plus the new number (`B019`). `draft_number` keeps the number from the handoff's Draft situation list, and `merged_from_draft` lists draft items folded in. `_meta.json` has the full `draft_to_number` map.

## Round table (new numbers)

| Round | Situations | Domain |
|---|---|---|
| 3 | 1-18 | A Everyday |
| 4 | 20-36 | B Housing and land |
| 5 | 37-53 | C Prices, bills and shopping |
| 6 | 54-69 | D Jobs and workplaces |
| 7 | 71-88 | E Companies (70 is a sample) |
| 8 | 89-103 | F Banking, money and debt |
| 9 | 104-117 | G Technology, data and media |
| 10 | 118-131 | H Health, food and drug industries |
| 11 | 132-149 | I Energy, environment and resources |
| 12 | 150-165, 167-168 | J Political money and influence (166 is a sample) |
| 13 | 169-182 | K Elections and parties |
| 14 | 183-196 | L Legislatures |
| 15 | 197-215 | M Executive branch and agencies |
| 16 | 216-226 | N Courts, prosecutors and police (first half) |
| 17 | 227-236 | N Courts, prosecutors and police (second half) |
| 18 | 237-252 | O Local government |
| 19 | 253-264 | P Military, intelligence and security |
| 20 | 265-280 | Q Criminal organizations and illegal markets |
| 21 | 281-294 | R Fraud, scams and white-collar crime |
| 22 | 295-312 | S International |
| 23 | 313-328 | T Nonprofits, religion, universities and philanthropy |

## Page

`build.py` fills `page.html` with four parts and writes `../why_search.html`:

- the shared basemap module (CulpritsBasemaps), copied at build time from `../finance.html`, so this tool always uses the same basemaps (Jurassic, Atlas, Bioluminescent, Hell, Standard) and zoom control as the other maps. It runs on maplibre-gl 5.24.0, the way `finance.html` does today;
- `search.js`: matching and reading country, level and branch from typed text. It runs in the browser, with no network;
- the library, records and `countries.json` (country names for the picker and for reading typed text);
- the title, from `public_name` in `_meta.json` (falls back to "Why search").

Only outside requests: maplibre-gl from unpkg and the basemap tiles. No fonts, no tracking.

Layout follows `how_to_reach_them.html`: the map fills the window, the search box sits in the middle to start, and the answer opens as a box over the middle of the map (no sidebar). "Show map" shrinks the box to a title bar; a case opens as its own box under its marker. Back and forward step through the boxes already opened; "Whole world" and "Cases" reset the camera.

The Atlas plate with this tool's cartouche is `../atlas-plate-why-search.webp`, made by `make_plate.py` (see its first lines for the command).

A result opens as one slide. `why_search.html#s=B019` links straight to a situation.

## Reasons are whys

Every reason answers "why would they do this?". Each has a `short` label (under 80 characters) that feeds the "All the possibilities" list on top of the answer.
A documented effect that is not a motive (for example, more eviction filings) does not go in `reasons`. Where research found one, it is kept under the situation's `effects` list, which the page does not show.

## Tests

    node why-search-src/tests/run.js

Runs the questions in `tests/questions.json` against the library the same way the page does. Add questions there when a search misses.
