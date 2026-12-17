# shadow_banks.html — The Shadow Half

Source for `shadow_banks.html`, built on the shared story-map engine (taken from `offshore.html`, so it carries the read-aloud control, the reference library box, the place-names switch in the basemap box, the starfield and the switch between slide text and the "On the map" note).

- `story_a.py`, `story_b.py` — parts, chapters and slides (parts 1–4 and 5–8); every slide that states a fact carries its source link in `src`
- `common.py` — the slide and chapter helpers, the places used for the camera, pins and lines, and the shared source links
- `essays.py` — the reference library: ten essays, each with its sources and the chapters it draws on
- `orgs.py` — the directory of bodies, each at its head-office city
- `records.py` — the documented records and the hover glossary
- `build.py` — assembles everything into `shadow_banks.html`, writes the About and Method text from the counts, letters the Atlas plate, checks the Board's member list against its own page and checks every quoted figure against the data (paths inside are those of the build machine and need adjusting)
- `data/fsb2025.json` — Financial Stability Board, Global Monitoring Dashboard on Nonbank Financial Intermediation 2026, underlying data file of 15 December 2026 (sheet 1.2, values for 2025 and 2008)
- `data/wb.json` — World Bank, Global Financial Development Database, series GFDD.DI.03 and GFDD.DI.13 (latest year for each country, 2015 to 2021), from the World Bank API
- `data/fsb_members.html` — the Board's members page as fetched on 17 December 2026, used by the build's check
- `plate.webp` — the Atlas basemap plate with this map's cartouche (Cinzel, SIL Open Font License)

The story runs top-down: the international bodies, national regulators, the owning firms, the places of registration, the banks that fund the sector, the household, failures, crime and why it persists. The rings (nonbank assets by jurisdiction) are off when the map opens and are drawn on the two slides that discuss them.
