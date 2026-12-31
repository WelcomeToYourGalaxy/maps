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
- `data/entities.json` — 753 space organisations and spaceports from Wikidata (659 organisations are drawn as dots; the spaceports go to the spaceport layer) (CC0), collected on 30 December 2026 by `prep2.py`; the rules that decide what is included are at the top of that file
- `prep3.py`, `wpsites.py` — merge five public lists of launch sites (Wikipedia, Launch Library 2, Wikidata, CelesTrak, the Federal Aviation Administration) into `data/spaceports.json`; the rules for joining and classing sites are at the top and in the tables of `prep3.py`. `wpsites.py` reads the Wikipedia article's wikitext
- `prep4.py`, `headliners.py` — download every upcoming launch from Launch Library 2 into `data/launches.json`; `headliners.py` holds the patterns that mark a launch as a headliner, the line shown for each, and the six missions on When Rockets Fly that Launch Library 2 does not list yet
- `add.js`, `add.css` — the spaceport layer and the launch box, put into the page by `build.py`
- `data/spaceports.json` — 229 launch sites, 30 December 2026
- `data/launches.json` — 495 upcoming launches from Launch Library 2 and 6 added by hand, 30 December 2026. This is the stored copy; the page asks Launch Library 2 for the current list when it is opened and keeps the answer for six hours
- `plate.webp` — the Atlas basemap plate with this map's cartouche (Cinzel, SIL Open Font License; the font file is read from `../stock-market-src/`)

Run `python3 build.py` from this folder. It reads `../offshore.html` as the engine template and writes `../space_industry.html`.

The story runs top-down: the working parts, the treaties, the radio registry, national rules, public money, the military, the regulators, the owning companies, the launch sites, the waste, and the Moon. The rings (launch sites, sized by launches since 1957) are off when the map opens and are drawn on the slides that discuss launch sites. The entity layer (every space organisation Wikidata holds a position for) is on from the start, coloured for companies and government bodies, and labelled from zoom 5.4.

Engine changes made in `build.py`: a slide may carry `cam`, the point the globe should face, so that places on several continents are all in view (the flat map shows the whole world for such a slide); a slide whose place is "The whole world" gets no place label; the legend of a counted series uses the series' own wording for countries with no figure; the template's point layer, which was tied to a tile source this map does not use, is rebuilt for the entity layer with its own colours, labels and hover card; all template wording is replaced.

The two slides that quote the launch calendar and the spaceport counts are checked against the data files on every build, so after a new `prep3.py` or `prep4.py` run the figures in `story_b.py` and `checks2` in `build.py` have to be updated together. Next Spaceflight does not offer its list for reuse and is linked, not copied.
