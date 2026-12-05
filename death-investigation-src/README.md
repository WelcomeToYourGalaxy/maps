# death_investigation.html — Natural Causes

Source for `death_investigation.html`, built on the shared story-map engine (taken from `religion.html`).

- `story.py` — parts, chapters and slides; every figure is tied to the link in `src`
- `orgs.py` — the directory of bodies
- `records.py` — documented records and the hover glossary
- `pages.py` — title, About and Method text
- `build.py` — assembles everything into `../death_investigation.html` and checks the quoted country figures against the data
- `prep.py` — turns the downloaded source files into `data/series.json` and `data/mm.json`
- `data/series.json` — World Bank SP.REG.DTHS.ZS, SP.REG.BRTH.ZS, SP.DYN.CDRT.IN, SP.POP.TOTL and WHO Global Health Observatory SDGCODCOMPLETENESS, WHS10_9, downloaded 4 December 2026
- `prep2.py` — turns the round-4 downloads into `data/extra.json`: Cremation Society international statistics 2022, the Fatal Encounters spreadsheet, the ANAB directory of forensic accreditations, and the CDC state list of death investigation systems (all downloaded 4 December 2026; raw files not kept here)
- `prep3.py`, `prep3_hom.py` — round-5 downloads into `data/extra2.json` (OpenStreetMap funeral trade and mortuaries via QLever, Wikidata offices and laboratories, ENFSI members, WJP Rule of Law Index 2025, Wikipedia's police killings list) and `../death_investigation_areas.json` (homicide by area, from `homicide_maps_upload/`, simplified with mapshaper; fetched by the page only when its layer is on)
- `data/mm.json` — IOM Missing Migrants Project incident file, downloaded 4 December 2026 (the raw CSV is not kept here; it is at https://missingmigrants.iom.int/downloads)
- `make_plate.py`, `plate.webp`, `plate0.webp`, `cinzel.ttf` — the Atlas basemap plate with this map's cartouche

Run `python3 build.py` from this folder. It reads `../religion.html` as the engine template and writes `../death_investigation.html`.
