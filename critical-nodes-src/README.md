# critical_nodes.html — Signed Off

Source for `critical_nodes.html`, a story map of critical nodes: the single points of failure a killing passes through (death certifier, laboratory, detective, prosecutor, judge, registrar) and the same design under other records.

Built on the shared story-map engine, taken from `religion.html`.

- `story_a.py` — parts 1 to 3: the blueprint, the body, the evidence
- `story_b.py` — parts 4 to 6: the case, the same weak point elsewhere, the look-back
- the closing chapter's three slides name the bodies that set the rules; `build.py` marks every body on them for the map's toggle
- `orgs.py` — the directory of organisations, placed at their headquarters city by `build.py`
- `records.py` — documented records and the hover glossary
- `pages.py` — title, About and Method text
- `build.py` — assembles everything into `out/critical_nodes.html` and counts every figure quoted from the country data (paths inside are those of the build machine; needs `pip install geonamescache`)
- `data/wb.json`, `data/who.json` — World Bank and WHO Global Health Observatory series downloaded 30 November 2026
- `data/wd/` — eleven classes of office from Wikidata, downloaded 30 November 2026 with `data/wdq.py`
- `data/base.json` — country names, regions and centroids used by the engine
- `make_plate.py`, `plate0.webp`, `plate.webp`, `cinzel.ttf` — the Atlas basemap plate with this map's cartouche
