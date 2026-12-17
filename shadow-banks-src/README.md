# shadow_banks.html — The Banks That Aren't

Source for `shadow_banks.html`, a story map of shadow banking (non-bank financial intermediation), built on the shared story-map engine as it stands in `real_estate.html`.

- `story_a.py`, `story_b.py`, `story_c.py` — parts, chapters and slides (chapters 1–7, 8–15 and 16–23); every figure is tied to the link in `src`
- `essays.py` — the reference library: 13 long essays, each with its sources and the chapters it draws on
- `orgs.py` — the directory of bodies, each at its head-office city, and the coordinates of every place the story names
- `records.py` — the documented records, each with its one-line summary, detail and source
- `gloss.py` — the hover glossary and the chain diagram's groups (the diagram box is hidden in this engine version)
- `pages.py` — title, About and Method text; counts are filled in by the build
- `lib.py` — helpers for writing chapters and slides
- `build.py` — assembles everything into `shadow_banks.html` (paths inside are those of the build machine and need adjusting): `python3 build.py <template real_estate.html> <output>`
- `make_plate.py`, `plate.webp`, `cinzel.ttf` — the Atlas basemap plate with this map's cartouche (Cinzel, SIL Open Font License)
- `notes.md` — checked facts and their source links
- `data/series.json` — the country series, made by `tools/make_series.py` from: the Financial Stability Board's `2026-Underlying-data-for-dashboard.xlsx` (15 December 2026); Bank for International Settlements total credit (`bis_tc_all.csv`, `bis_tc_bank.csv`); World Bank Data360 (`wb_raw.json`, `wb_findex.json`)
- `data/wd_dots.json`, `data/wd_extra.json` — Wikidata query results for the dots, 15 and 16 December 2026
- `tools/` — the download and processing scripts

Engine changes made in `build.py`: the data block and its name; title, lede, About and Method; the wording of the key, the chapter list, the library box and the map credits for this subject; the land-deals layer of the template is emptied and its key row removed; the Atlas plate carries this map's cartouche.

Round-two changes (16 December 2026): the title is now "Banking in the Dark" and the Atlas cartouche is relettered to match (the file name is unchanged); every chapter and slide was rewritten in plainer language, with trade terms given only after the thing is described, fewer figures per slide and no change to the figures or sources that remain; the closing chapter's worked "One Hundred Dollars, Followed" slide was removed; the place-names switch moved from the key into the basemap box; a starfield sits behind the globe and the flat map; the library box no longer opens with "Not part of the story, and not needed to follow it."; an expanding ring is drawn only where the camera sits on a named place; read aloud follows an open reference-library essay; the slide panel has an "On the map" button and "Show the slide text" brings the text back.

Round-three changes (16 December 2026): the story was rearranged to run top-down in four levels, as the medicine map does: a first chapter that lays out the whole system (world bodies, national rule-makers and rescuers, firms, the islands where they are registered, and the people), then the world level, the national level, the firm level and the ground level, each chapter opening by saying where it sits, and a closing slide that reads the levels as one chain of cause. It was also cut from 23 chapters and 64 slides to 14 chapters and 44 slides, with shorter slides. No figure or source changed. Thirteen documented records are no longer tied to a slide and remain in the Index. `lib.s` has a new flag `ov` for an overview slide that shades nothing and is not a worked example.
