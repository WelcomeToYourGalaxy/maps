# pa-laws — the "Legal threats inside and near protected areas" rows of invasion-of-nonhumans.html

- `rundowns.py` — the hand-written rundowns (law, rating, threats so far, undoings and re-enactments, what is coming, people, bodies, sources). Each sentence carries the number of a source in its entry. Writes `pa-laws/rundowns.json`:
  `python3 pa-laws-src/rundowns.py pa-laws/rundowns.json`
- `build_lists.py` — per-jurisdiction lists of protected-area and public-land laws, picked by title from the law atlas (enviro-atlas: FAOLEX and Climate Change Laws of the World). Writes `pa-laws/index.json` and one file per country:
  `python3 pa-laws-src/build_lists.py /path/to/enviro-atlas pa-laws`

Read live by the map itself, nothing stored here: US Federal Register API, Câmara dos Deputados Dados Abertos, GDELT DOC API, UNESCO World Heritage List dataset (data.unesco.org), and PADDDtracker's copy in culprits-tiles-more.
