# Who Invaded Whom — source

`python3 build.py ../who_invaded_whom.html` joins these parts into the single page.

- `data/events1-4.js` — the invasions: dates, route, the one-line why, before / invasion / after, links to what each led to, and what it has to do with today.
- `data/eras.js` — the world at one moment, one writeup per period.
- `data/entities.js` — goods, diseases, faiths, languages, organisations, holidays, countries and places that the search can connect.
- `snaps.json` — borders at 54 dates, packed from github.com/aourednik/historical-basemaps (GPL-3.0) with `pack_borders.py` after simplifying with mapshaper.
- `engine.html` — the basemap code shared with the other maps (copied from medical_industry.html).
- `app.js`, `style.css`, `page.html` — the map itself.
