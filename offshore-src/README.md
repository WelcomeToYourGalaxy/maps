# offshore.html — Legally Elsewhere

Source for `offshore.html`, built on the shared story-map engine (taken from `real_estate.html`, so it carries the read-aloud control, the reference library box and the place-names switch).

- `story_a.py`, `story_b.py`, `story_c.py` — parts, chapters and slides (parts 1–2, 3–4, and 5–6 with the closing chapter); every slide that states a fact carries its source link in `src`
- `common.py` — the slide and chapter helpers, the places used for the camera, pins and lines, and the shared source links
- `essays.py` — the reference library: 13 long essays, each with its sources and the chapters it draws on
- `orgs.py` — the directory of bodies, each at its head-office city
- `records.py` — the documented records and the hover glossary
- `build.py` — assembles everything into `offshore.html`, writes the About and Method text from the counts, letters the Atlas plate, and checks every quoted figure against the data (paths inside are those of the build machine and need adjusting)
- `prep.py`, `prep2.py` — turn the downloaded files into `data/series_raw.json`
- `data/series_raw.json` — the country figures: Tax Justice Network, State of Tax Justice 2026 (results workbook of 24 November 2026); Financial Secrecy Index, update of 23 June 2026 (read from the public table); EU Tax Observatory, Atlas of the Offshore World (offshore financial wealth and global profit shifting, 2023); UNCTAD, merchant fleet by flag of registration, 2026
- `data/icij_agg.json` — counts made from the ICIJ Offshore Leaks Database (data file of 7 December 2026): entities by jurisdiction, officers and intermediaries by country
- `data/haven_ll.json` — capital-city coordinates for the jurisdictions of the Financial Secrecy Index
- `plate.webp` — the Atlas basemap plate with this map's cartouche (Cinzel, SIL Open Font License)

Round-two changes (16 December 2026): the ring layer is on when the map opens; the place-names switch moved from the key into the basemap box; an expanding ring is drawn only where the camera sits on a named place, so no ring blinks in open water on slides that span two continents; a starfield sits behind the globe and the flat map; the closing chapter's worked "One Dollar, Followed" slide was removed; read aloud follows an open reference-library essay and returns to the story when it is closed; the slide panel has an "On the map" button that leaves only the note on what is drawn, and "Show the slide text" brings the text back; generic actors in the prose are no longer "he".

Engine changes made in `build.py`: the dots layer of the template is not used; the rings show where the entities in the leaked files were registered, sized by their number, with a white edge so that they read on every basemap, and are raised above the country shading on the slide that uses them; category legends skip an empty class; all template wording is replaced.
