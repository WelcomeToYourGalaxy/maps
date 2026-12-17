# stock_market.html — The Going Price

Source for `stock_market.html`, built on the shared story-map engine (taken from `religion.html`), with the design of `environmental_law.html`.

- `story_a.py`, `story_b.py`, `story_c.py` — parts, chapters and slides (parts 1–3, 4–7 and 8); every figure is tied to the link in `src`; the chapter order is set at the end of `story_c.py` (the `dg` values are left over from the removed diagram and are unused)
- `essays.py` — the reference library: 13 long essays, each with its sources, chapters, bodies and records
- `thread.py` — "How the Parts Connect": the line of stops at the bottom left, the chapters that light each stop and the bodies it rings on the map
- `engine.py` — the round 2 and 3 changes to the shared engine, run by `build.py` (read aloud, the connecting line, no ring in open water, starfield, record subtitles)
- `exchanges.py` — the stock exchanges layer: 138 exchanges joined from the two lists in `data/`, each placed in its headquarters city
- `orgs.py` — the directory of bodies, each at its head office (exchange entries are written from the exchange data)
- `records.py` — documented records and the hover glossary
- `pages.py` — title, About and Method text
- `build.py` — assembles everything into `stock_market.html` and checks every quoted figure against the data (paths inside are those of the build machine and need adjusting)
- `data/wfe.json`, `data/wfe_by.json` — World Federation of Exchanges, Market Statistics, November 2026 issue (figures for September 2026)
- `data/sse.json` — UN Sustainable Stock Exchanges initiative, Stock Exchange Database, downloaded 27 November 2026
- `data/wb.json` — World Bank indicators CM.MKT.LDOM.NO, CM.MKT.LCAP.GD.ZS, CM.MKT.LCAP.CD, CM.MKT.TRAD.GD.ZS, CM.MKT.TRNR, downloaded 27 November 2026
- `data/ritter_intl.json` — average first-day returns for 55 countries, from Loughran, Ritter and Rydqvist, Initial Public Offerings: International Insights (updated 30 March 2026)
- `make_plate.py`, `plate.webp`, `cinzel.ttf` — the Atlas basemap plate with this map's cartouche (Cinzel, SIL Open Font License)
- `notes.md` — checked facts and their source links

Engine changes made in `build.py`: Atlas is the default basemap; lines between places do not wrap across the Pacific edge; the points layer is the exchanges, sized by listed value, with a card on hover or click; unused layer code from the template is removed; bodies stay at their exact head-office position at every zoom; a slide's bodies get a glow, a white ring and a dark outer ring on every basemap; place names can be switched off; the region finder is replaced by the reference library; country series can carry named classes; the diagram panel sits under the title box and follows the story.
