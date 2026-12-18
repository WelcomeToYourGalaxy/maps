# financial_system.html — Other People's Money

Source for `financial_system.html`, a story map of how the financial system is built, from the committees that write its rules down to the households whose money it runs on. It is a separate map from `finance.html`.

Built on the shared story-map engine, taken from `religion.html` (the same design as `environmental_law.html`).

- `nodes.py` — the hierarchy diagram: ten layers, each kind of body in them with a one-line description, and the arrows between layers. Boxes with `ext` belong to other maps (stock market, money creation) and are drawn shaded with a link.
- `story.py` — the story. It walks the diagram from the top down; each slide's `dg` lists the boxes it lights up, the first being the one it is about. `build.py` refuses a slide that goes back up the diagram (the last chapter is exempt).
- `essays.py` — the reference library: thirteen long essays on the main criticisms of the system, each tied to its documented records.
- `orgs.py` — the directory of organisations and their types.
- `addr.py` — street addresses of headquarters; `geo2.py` geocodes them with OpenStreetMap's Nominatim into `data/geo2.json` (kept only if within 45 km of the stated city; a few set by hand). `geo.py` tried Wikidata first and wrote `data/geo.json`; only its Wikidata headquarters coordinates are used.
- `records.py` — documented records (each with a one-line lead, shown first) and the hover glossary.
- `pages.py` — title, About and Method text.
- `engine_patch.py` — changes to the engine, run by `build.py`: organisations stay at their own coordinates at every zoom; the bodies a slide names are ringed, glowing and labelled while the rest are dimmed (hidden on country-data slides); no automatic pin at the camera centre; the camera frames the named bodies; the Mermaid hierarchy diagram under the main box (falls back to a list); the reference library replaces the region list; country boxes no longer list chapters; a place-name switch in the basemap box; back and forward include essays.
- `read_aloud.js` — the Read aloud control (the browser's own voices, Female or Male), inserted by `engine_patch.py`.
- `patch_round3.py` — run at the end of `engine_patch.py`: stars behind the globe and the flat map, a list when several markers overlap at a click, and the essays' counter-argument folded away until opened; a definition pop-up closes when the text under it changes.
- `build.py` — assembles everything into `out/financial_system.html`; counts every figure quoted from the country data and adds the 141 jurisdictions of the Financial Secrecy Index 2025 to the directory (paths inside are those of the build machine; needs `pip install geonamescache`).
- `data/wb2.json` — World Bank indicators downloaded from api.worldbank.org on 27 November 2026 (latest year per country, 2010 onward).
- `data/wd/` — eleven more classes of financial institution from Wikidata, downloaded 27 November 2026 with `data/wdq.py`; the other fifteen classes are read from `../finance-src/data/wd/`.
- `data/base.json` — country names, regions and centroids used by the engine. Banking crises and secrecy scores are read from `../central-bank-src/out/extra.json`.
- `make_plate.py`, `plate0.webp`, `plate.webp`, `cinzel.ttf` — the Atlas basemap plate with this map's cartouche (Cinzel, SIL Open Font License).
