# police_corruption.html — Standard Procedure

Story map of police corruption worldwide. Built from `../religion.html` (the shared story-map engine) with its data replaced.

Rebuild: `python3 prep.py` (only if the data changes; needs the working files named at its top), then `python3 build.py`, which writes `../police_corruption.html`.

- `s1.py`, `s2.py`, `s3.py` — the story (parts, chapters, slides)
- `records.py` — the documented records and the hover glossary
- `orgs.py` — the organisations on the map
- `pages.py` — title, About and Method text
- `common.py` — places and source links
- `data/` — country figures and point layers
- `make_plate.py`, `plate.webp` — title plate for the Atlas basemap
