# police_corruption.html — Standard Procedure

Story map of police corruption worldwide. Built from `../religion.html` (the shared story-map engine) with its data replaced.

Rebuild: `python3 prep.py` and `python3 prep2.py` (only if the data changes; they need the working files named at their tops), then `python3 build.py`, which writes `../police_corruption.html`. `python3 export_text.py` then writes the whole story text to `Standard Procedure - story text.md`.

- `s1.py`, `s2.py`, `s3.py` — the story (parts, chapters, slides)
- `records.py` — the documented records and the hover glossary
- `orgs.py` — the organisations on the map
- `pages.py` — title, About and Method text
- `common.py` — places and source links
- `data/` — country figures and point layers
- `make_plate.py`, `plate.webp` — title plate for the Atlas basemap
- `prep2.py`, `data/series2.json` — the three country maps added on 25 December 2026 (public view of police corruption, court rulings on a duty to protect, homicide convictions by region)
- `export_text.py`, `Standard Procedure - story text.md` — the story text in one file
- `prep3.py`, `data/series3.json`, `data/vdem_police_2025.csv` — World Justice Project and V-Dem country maps added on 27 December 2026
- `prep4.py`, `data/cases.json` — the layer of police misconduct cases with a Wikipedia article (built from a category crawl through the Wikidata query service; the crawl scripts are described in prep4.py)
- `prep6.py`, `data/case_places2.json` — run once on 1 January 2027: puts every dot in `data/cases.json` at a real place (the city, court, prison or street of the case), corrects country labels, and drops cases and duplicates that have no single place. No dot may sit on a country or state centre
- `data/fines_by_state.json`, `data/us_states.json` — the American map on the speed-trap slide: Governing's 2019 count, by state, of places that take more than a tenth of their budget from fines, and simplified state outlines (from the us-atlas package)

How the map behaves (set in `build.py`): an icon always opens its own write-up, with anything else at the same spot listed below it; a click on empty land opens the country. The Place names button beside Flat map hides or shows place names on every basemap.
