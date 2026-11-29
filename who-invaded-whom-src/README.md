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
