# shadow_bank_system.html — Banks in All but Name

Source for `shadow_bank_system.html`, a story map of shadow banking told from the top of the system down, like a ladder: world bodies, national governments, the havens, the firms, the street, then what the gap in the rules is used for. It is a separate file from `shadow_banking.html` and replaces nothing.

- `story_a.py`, `story_b.py` — the 8 parts, 17 chapters and 56 slides, written new for this map. `st.py` holds the shared helpers; `story.py` joins the two files and holds the two charts that follow the slides (`DG`): *The Ladder* and *The Money's Path*. Each chapter on a rung ends its introduction with *What this rung hands down*.
- `pages.py` — title, lede, About and Method text; counts are filled in by the build
- `orgs.py` — the directory of bodies, each at its head-office city, and the coordinates of every place the story names (carried over from `shadow-banking-src`, plus the Department of Labor)
- `records.py` — the documented records, each with its one-line summary, detail and source (carried over, plus the 2025 executive order on retirement accounts)
- `essays.py` — the reference library of 13 long essays (carried over with wording edits and one added paragraph; linked to the new chapters in `build.py`)
- `gloss.py` — the hover glossary
- `notes.md` — checked facts and their source links
- `data/`, `tools/` — the country series and Wikidata dots and the scripts that made them
- `make_plate.py`, `plate.webp`, `cinzel.ttf` — the Atlas basemap plate with this map's cartouche (Cinzel, SIL Open Font License)
- `build.py` — assembles everything: `python3 build.py ../shadow_banking.html ../shadow_bank_system.html`. The engine (basemaps, starfield, place-names switch, read aloud, slide panel, chart of the system, library box) is the one in `shadow_banking.html`, with one fix: a slide's places are now framed in the free part of the screen (the padding had been applied twice, which pushed them to one side).
