# uap.html — Nothing to See Here

Story map of the offices, laws, contractors and stories built around unidentified objects (UAP/UFO/USO) worldwide. Built from `../intellectual_property.html` (the shared story-map engine) with its data replaced.

Rebuild: `python3 build.py`, which writes `../uap.html`.

- `story_a.py`, `story_b.py` — the story (parts, chapters, slides)
- `records.py` — documented records and the hover glossary
- `orgs.py` — the bodies on the map
- `pages.py` — title, About and Method text
- `common.py` — places and source links
- `build.py` — country series, diagram, and the page build
- `prep.py`, `data/ufosint_counts.json` — counts by country and year for the sightings layer; the circles are the UFOSINT tiles in the culprits-tiles-more repo
- `data/pre1900.json` — the pre-1900 accounts, from `../site/site_ufo_pre1900.html`
- `make_plate.py`, `plate.webp` — title plate for the Atlas basemap
