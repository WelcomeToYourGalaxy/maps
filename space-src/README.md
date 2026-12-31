# space_industry.html — Free for All

Source for `space_industry.html`, a story map of the space industry built on the shared story-map engine (taken from `offshore.html`, so it carries the read-aloud control, the reference library box, the place-names switch in the basemap box, the starfield and the switch between slide text and the "On the map" note).

- `story_a.py`, `story_b.py` — parts, chapters and slides (parts 1–3 and 4–7); every slide that states a fact carries its source link in `src`
- `common.py` — the slide and chapter helpers, the places used for the camera, pins and lines, and the shared source links
- `essays.py` — the reference library: eight essays, each with its sources and the chapters it draws on
- `orgs.py` — the directory of bodies, each at its head-office city
- `records.py` — the documented records and the hover glossary
- `prep.py` — turns the downloaded files into `data/series.json` (the raw files are not kept here; pass the folder holding them as the first argument, or put them in `raw/`)
- `prep2.py` — queries Wikidata for every space organisation and spaceport it holds a position for, and writes `data/entities.json`
- `build.py` — assembles everything into `../space_industry.html`, writes the About and Method text from the counts, letters the Atlas plate and checks every figure quoted from the catalogue against the data
- `data/series.json` — counts made from the CelesTrak satellite catalogue (https://celestrak.org/pub/satcat.csv, file of 28 December 2026): working satellites and tracked debris by country of owner, launches by year and by launch site; and the lists of parties to the Outer Space Treaty and the Moon Agreement, signatories of the Artemis Accords and members of the International Lunar Research Station, read from the Wikipedia tables on 30 December 2026
- `data/entities.json` — 753 space organisations and spaceports from Wikidata (CC0), collected on 30 December 2026 by `prep2.py`; the rules that decide what is included are at the top of that file
- `plate.webp` — the Atlas basemap plate with this map's cartouche (Cinzel, SIL Open Font License; the font file is read from `../stock-market-src/`)

Run `python3 build.py` from this folder. It reads `../offshore.html` as the engine template and writes `../space_industry.html`.

The story runs top-down: the working parts, the treaties, the radio registry, national rules, public money, the military, the regulators, the owning companies, the launch sites, the waste, and the Moon. The rings (launch sites, sized by launches since 1957) are off when the map opens and are drawn on the slides that discuss launch sites. The entity layer (every space organisation Wikidata holds a position for) is on from the start, coloured for companies, launch sites and government bodies, and labelled from zoom 5.4.

Engine changes made in `build.py`: a slide may carry `cam`, the point the globe should face, so that places on several continents are all in view (the flat map shows the whole world for such a slide); a slide whose place is "The whole world" gets no place label; the legend of a counted series uses the series' own wording for countries with no figure; the template's point layer, which was tied to a tile source this map does not use, is rebuilt for the entity layer with its own colours, labels and hover card; all template wording is replaced.
