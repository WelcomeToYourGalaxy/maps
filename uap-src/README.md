# uap.html — Nothing to See Here

Story map of the offices, laws, contractors and stories built around unidentified objects (UAP/UFO/USO) worldwide. Built from `../intellectual_property.html` (the shared story-map engine) with its data replaced.

Rebuild: `python3 prep.py` (only if `data/nuforc_raw.csv` changes), then `python3 build.py`, which writes `../uap.html`.

- `story_a.py`, `story_b.py` — the story (parts, chapters, slides)
- `records.py` — documented records and the hover glossary
- `orgs.py` — the bodies on the map
- `pages.py` — title, About and Method text
- `common.py` — places and source links
- `build.py` — country series, diagram, and the page build
- `prep.py`, `data/reports.json` — public sighting reports grouped by place (source: github.com/planetsig/ufo-reports)
- `make_plate.py`, `plate.webp` — title plate for the Atlas basemap
