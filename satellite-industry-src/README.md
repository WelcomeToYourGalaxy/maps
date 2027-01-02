# satellite_industry.html — Who Owns Orbit

Source for `satellite_industry.html`: a map of every organisation on record as the owner or builder of a satellite since 1957, with the satellites each has launched, what is still in orbit, what each has left there, three scores, and a reference library of eight write-ups on the main criticisms of the industry. It is the companion to `space_industry.html` (Who Runs Space), which leaves satellites out. It has no story map.

The page shell, the five basemaps, the place names and the box handling are shared with `prison_industry_world.html`: `build.py` reads `../prison-industry-src/shell_head.html`, `../prison-industry-world-src/basemaps.html`, `boxes.css` and five blocks of `app_c.js` (the palette, the arc, the tooltip, the boxes, the facts grid) by line number, and stops if a block has moved.

Run from this folder: `python3 build_data.py` (writes `data.json`), then `python3 build.py` (writes `../satellite_industry.html` and `plate.webp`).

## Files

- `app.js` — the map: filters, the Colour the dots by and Size the dots by buttons, the legend, the entry and country boxes, the library. Places marked `/*@@NAME@@*/` are filled in by `build.py`
- `essays.js` — the eight write-ups. `{n:key}` is a live count (`LIVE` in `app.js`), `{f}` the number of organisations the write-up's button shows (`ESSAY_F`), `{top:field:n}` a linked list of the largest (`topList`), `[[text|name]]` a link to the organisation whose name starts with that. **Every figure that is not a live count has a source in the write-up's `src` list.** Re-check before reuse: the Starlink manoeuvre and disposal counts (new report every six months), the debris estimates (yearly ESA report)
- `pages.js` — the About and Method pages, with their counts worked out from the data
- `build.py` — assembles the page and letters the Atlas plate cartouche (WHO OWNS / ORBIT) on `../space-src/plate.webp`, with Cinzel from `../stock-market-src/`
- `build_data.py` — merges everything below into `data.json` and works out the scores
- `companies.py` — the 49 company groups (those with an entry in the catalogue are used): the name pattern that gathers a company's catalogue entries, the pattern for its USAspending recipient names, and the names searched in the lobbying filings. Revenue, staff, contracts and lobbying are company-wide and are repeated on each dot of a group

## Data steps

1. **Catalogue.** Download into `gcat/` from https://planet4589.org/space/gcat/tsv/ : `cat/satcat.tsv`, `cat/satcat100k.tsv`, `cat/tmpcat.tsv`, `cat/auxcat.tsv`, `cat/psatcat.tsv`, `cat/psatcat100k.tsv`, `cat/ptmpcat.tsv`, `cat/pauxcat.tsv`, `tables/orgs.tsv`, `derived/currentcat.tsv`, `derived/active.tsv`. Only `orgs.tsv` is kept here (the rest are about 45 MB). Jonathan McDowell, General Catalog of Artificial Space Objects, CC BY 4.0; data update of 1 January 2027. `python3 g2.py` counts payloads per owner and builder and writes `gcat_orgs.json`. Spaceships, deep-space probes and return capsules are skipped (`SKIP`). Organisation phases are merged by the catalogue's unified code, so a firm's count includes its earlier names
2. **Wikidata.** `python3 wd.py` looks up every catalogue name as an exact English label or alias and fetches country, type, website, revenue, staff, stock listing, parents and owners (`wd_cand.json`, `wd_props.json`). `python3 m1.py` accepts a match only where the country agrees and the entry is not a person, place or thing (`wd_match.json`). `wd_ex.json` holds stock listings with their end dates; ended listings are dropped. `co_q.json` holds the Wikidata entry of each company group, found by label; groups with no certain entry are left without one
3. **Contracts.** `python3 usa.py` asks USAspending.gov for contract obligations by recipient, 1 October 2007 to 31 December 2026, for product codes 1810, 1820, 1830, 1850, 1860 and for industry code 517410 (`usa_raw.json`)
4. **Lobbying.** `python3 lda.py` reads the 2025 Lobbying Disclosure Act filings for each group from lda.gov, keeps the latest version of each quarterly report, and uses the company's own declared spending where it files, otherwise the sum of its hired firms' fees (`lda.json`)
5. **Operators with no satellite in the catalogue** come from `../space-src/data/entities.json` (Wikidata satellite operators) and the `SATS` list in `../space-src/audit.py`; they are drawn as rings

## Scores (each part 1 to 5, totals 3 to 15; bands in `build_data.py` and on the Method page)

- **Harm**: dead satellites and pieces left in orbit; satellites in orbit now; military and spy satellites. Counted over satellites owned or built, and over the bodies under a parent
- **Size**: satellites launched, revenue, staff; the average of the parts known, times three
- **Influence**: U.S. lobbying in 2025; ownership ties on the map; government business (U.S. contracts, or satellites flown for governments, whichever band is higher)

These are counts worked out for this map, not anyone's rating. Say so wherever they are shown.

## Placement

Dots sit at the catalogue's coordinates for each organisation, which are town-level. Organisations sharing a town are fanned out in a golden-angle spiral, largest in the middle (`build_data.py`). Nothing is geocoded.
