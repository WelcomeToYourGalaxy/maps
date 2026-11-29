# Who Invaded Whom — source

`python3 build.py ../who_invaded_whom.html` joins these parts into the single page.

- `data/events1-4.js` — the invasions: dates, route, the one-line why, before / invasion / after, links to what each led to, and what it has to do with today.
- `data/eras.js` — the world at one moment, one writeup per period.
- `data/entities.js`, `data/people.js` — goods, diseases, faiths, languages, organisations, holidays, countries, places and people that the search can connect.
- `borders.json` — every state's outline for every stretch of years from 3400 BCE to 2024, plus the worked-out changes of land between states. Made by `build_borders.py` from Cliopatria (Seshat Global History Databank, github.com/Seshat-Global-History-Databank/cliopatria, CC BY 4.0) after `mapshaper cliopatria.geojson -filter 'Type=="POLITY"' -simplify visvalingam weighted interval=1500 keep-shapes -filter-islands min-area=120km2 -o clio_1500.geojson precision=0.01`.
- `snaps_early.json` — five pictures of the world's peoples before 3400 BCE, packed from github.com/aourednik/historical-basemaps (GPL-3.0) with `pack_borders.py`.
- `engine.html` — the basemap code shared with the other maps (copied from medical_industry.html).
- `app.js`, `style.css`, `page.html` — the map itself.
