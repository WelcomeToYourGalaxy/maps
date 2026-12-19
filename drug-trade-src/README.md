# drug_trade.html — The Protected Trade

Source for `drug_trade.html`, a story map built on the shared story-map engine (taken from `shadow_banks.html`, so it carries the read-aloud control, the reference library box, the place-names switch, the starfield and the hover glossary). It is the story companion to the Drug Underworld Map (`/capture/`).

- `story_a.py`, `story_b.py`, `story_c.py` — parts, chapters and slides (parts 1–3, 4–5 and 6–7); every slide that states a measured fact carries its source link in `src`
- `common.py` — slide and chapter helpers, the places used for the camera, pins and lines, and the shared source links
- `essays.py` — the reference library: 13 long essays, each with its sources and the chapters it draws on
- `orgs.py` — the directory of bodies, each at its head-office city (criminal organisations at their home ground)
- `records.py` — the 38 documented records written for the story, and the hover glossary
- `build.py` — assembles everything into `drug_trade.html`, writes the About and Method text from the counts, letters the Atlas plate and checks quoted figures against the data (paths inside are those of the build machine and need adjusting)
- `../data/capture.json` — the dataset of the Drug Underworld Map as extracted from `capture/index.html` on 18 December 2026: 193 country rows (Global Organized Crime Index 2025), 182 cases against officials, 240 against companies, 1,179 groups and 183 routes

Engine changes made in `build.py`: the ring layer becomes the small dots (groups) with a new thin-line layer (routes), shown on narrative slides and hidden on data and worked-example slides; class maps can have four classes; the key, tooltip and country card are reworded; five record-status labels are added.

Four records in the source dataset had lost a dollar figure (García Luna, Yarrington, MSC Gayane, Kaloti). `build.py` restores the first from the court judgment and rewords the other three without the figure; see `FIX`.
