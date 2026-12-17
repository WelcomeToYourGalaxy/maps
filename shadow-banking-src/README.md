# shadow_banking.html — Too Big to See

Source for `shadow_banking.html`, a story map of shadow banking written from scratch to run from the top of the system down. It replaces nothing: `shadow_banks.html` and `shadow-banks-src/` are an earlier, separate attempt.

- `story.py` — the 6 parts, 12 chapters and 36 slides, and the two charts of the system (`DG`): *The Levels* and *The Money's Path*. Every chapter introduction ends with who gains and who carries the risk at that level. Every slide lists the chart boxes it lights (`dg`).
- `pages.py` — title, lede, About and Method text; counts are filled in by the build
- `orgs.py` — the directory of bodies, each at its head-office city, and the coordinates of every place the story names (carried over from the earlier map)
- `records.py` — the documented records, each with its one-line summary, detail and source (carried over)
- `essays.py` — the reference library of 13 long essays (carried over; linked to the new chapters in `build.py`)
- `gloss.py` — the hover glossary (its old `DG` list is unused)
- `notes.md` — checked facts and their source links
- `data/`, `tools/` — the country series and Wikidata dots and the scripts that made them
- `make_plate.py`, `plate.webp`, `cinzel.ttf` — the Atlas basemap plate with this map's cartouche (Cinzel, SIL Open Font License)
- `build.py` — assembles everything: `python3 build.py <shadow_banks.html> <output> <intellectual_property.html>`. The engine (basemaps, starfield, place-names switch, read aloud, slide panel, library box) is the one in `shadow_banks.html`. The chart of the system is taken from `intellectual_property.html` and put in place of the older folded column: it sits at the lower left above the library box while the story plays, follows each slide, and opens from the key outside the story.

Facts added for this version and not in the earlier map: the Financial Stability Board's replacement of the term 'shadow banking' in October 2018 (its press release of 22 October 2018, and the Reuters report of 23 October 2018), and the request from the Seoul summit of 2010 (the Board's press release of 4 February 2019).
