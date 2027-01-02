# satellite_industry.html — Who Owns Orbit

Source for `satellite_industry.html`: a map of the satellite industry. It holds every organisation on record as the owner or builder of a satellite since 1957, and the trades around them: makers of parts and software, ground stations, makers of dishes and terminals, sellers of satellite service, insurers, investors, firms paid on U.S. satellite contracts and organisations with a planned fleet. It has two scores and a reference library of seven write-ups. It is the companion to `space_industry.html` (Who Runs Space), which leaves satellites out. It has no story map.

The page shell, the five basemaps, the place names and the box handling are shared with `prison_industry_world.html`: `build.py` reads `../prison-industry-src/shell_head.html`, `../prison-industry-world-src/basemaps.html`, `boxes.css` and five blocks of `app_c.js` (the palette, the arc, the tooltip, the boxes, the facts grid) by line number, and stops if a block has moved.

Run from this folder: `python3 build_data.py` (writes `full/base.json`, the catalogue part), then from `full/`: `python3 ents.py`, `geo1.py web1.json web2.json web3.json`, `adv.py`, `extra.py`, `extra2.py`, `res2.py`, the address round below, `dedupe.py`, `build2.py` (writes `data_stage2.json`) and `round5/round5.py` (writes `data.json`), then `python3 build.py` from this folder (writes `../satellite_industry.html` and `plate.webp`).

## Files

- `app.js` — the map: filters, the Colour the dots by and Size the dots by buttons, the legend, the entry and country boxes, the library. Places marked `/*@@NAME@@*/` are filled in by `build.py`
- `essays.js` — the seven write-ups. `{n:key}` is a live count (`LIVE` in `app.js`), `{f}` the number of organisations the write-up's button shows (`ESSAY_F`), `{top:field:n}` a linked list of the largest (`topList`), `[[text|name]]` a link to the organisation whose name starts with that. **Every figure that is not a live count has a source in the write-up's `src` list.** Re-check before reuse: the Starlink manoeuvre and disposal counts (new report every six months), the debris estimates (yearly ESA report)
- `pages.js` — the About and Method pages, with their counts worked out from the data
- `build.py` — assembles the page and letters the Atlas plate cartouche (WHO OWNS / ORBIT) on `../space-src/plate.webp`, with Cinzel from `../stock-market-src/`
- `build_data.py` — merges the catalogue, Wikidata, contracts and company lobbying into `full/base.json`. `full/build2.py` adds the rest of the industry, places every organisation and works out the scores
- `companies.py` — the 49 company groups (those with an entry in the catalogue are used): the name pattern that gathers a company's catalogue entries, the pattern for its USAspending recipient names, and the names searched in the lobbying filings. Revenue, staff, contracts and lobbying are company-wide and are repeated on each dot of a group

## Data steps

1. **Catalogue.** Download into `gcat/` from https://planet4589.org/space/gcat/tsv/ : `cat/satcat.tsv`, `cat/satcat100k.tsv`, `cat/tmpcat.tsv`, `cat/auxcat.tsv`, `cat/psatcat.tsv`, `cat/psatcat100k.tsv`, `cat/ptmpcat.tsv`, `cat/pauxcat.tsv`, `tables/orgs.tsv`, `derived/currentcat.tsv`, `derived/active.tsv`. Only `orgs.tsv` is kept here (the rest are about 45 MB). Jonathan McDowell, General Catalog of Artificial Space Objects, CC BY 4.0; data update of 1 January 2027. `python3 g2.py` counts payloads per owner and builder and writes `gcat_orgs.json`. Spaceships, deep-space probes and return capsules are skipped (`SKIP`). Organisation phases are merged by the catalogue's unified code, so a firm's count includes its earlier names
2. **Wikidata.** `python3 wd.py` looks up every catalogue name as an exact English label or alias and fetches country, type, website, revenue, staff, stock listing, parents and owners (`wd_cand.json`, `wd_props.json`). `python3 m1.py` accepts a match only where the country agrees and the entry is not a person, place or thing (`wd_match.json`). `wd_ex.json` holds stock listings with their end dates; ended listings are dropped. `co_q.json` holds the Wikidata entry of each company group, found by label; groups with no certain entry are left without one
3. **Contracts.** `python3 usa.py` asks USAspending.gov for contract obligations by recipient, 1 October 2007 to 31 December 2026, for product codes 1810, 1820, 1830, 1850, 1860 and for industry code 517410 (`usa_raw.json`)
4. **Lobbying.** `python3 lda.py` reads the 2025 Lobbying Disclosure Act filings for each group from lda.gov, keeps the latest version of each quarterly report, and uses the company's own declared spending where it files, otherwise the sum of its hired firms' fees (`lda.json`)
5. **Operators with no satellite in the catalogue** come from `../space-src/data/entities.json` (Wikidata satellite operators) and the `SATS` list in `../space-src/audit.py`; they are drawn as rings

6. **Everyone else** (folder `full/`, files the scripts download go in `full/downloads/`, which is not kept here):
   - `nano.json`, `nsi.json`, `funds.json` (not kept here): the company list of the Nanosats Database, and the constellation and funding lists of the NewSpace Index, both by Erik Kulu, saved from their public pages. `nsi.py`, `nsi2.py` read each constellation's page
   - McDowell's list of large constellations, https://planet4589.org/space/con/conlist.html, typed into `ents.py`
   - `curated.json`: dish makers, resellers, ground-station firms and insurers added by hand. `verify.py` checked each one's own website for the satellite work; firms it could not confirm were dropped or given a cited source (`ev`)
   - `wd4.py`, `wd5.py`, `wd6.py`: satellite firms, ground stations, investors and owners on Wikidata. Ground stations also come from an OpenStreetMap extract (`downloads/osm_gs.json`)
   - `hid.py`: who built for whom, how many were military or spy, and where the catalogue marks an owner or builder with a question mark
   - `ldasat.py`: every 2025 lobbying filing that names satellites, Starlink, Kuiper or low Earth orbit (`ldasat.json`)
   - `ents.py` merges these into `ents.json`. One organisation found in several lists becomes one entry with several parts (`rl`)

## Scores (each part 1 to 5, totals 3 to 15; bands in `full/build2.py` and on the Method page)

- **Size**: satellites launched, revenue, staff; the average of the parts known, times three
- **Influence**: U.S. lobbying in 2025; ownership and investment ties on the map; government business (U.S. contracts, or satellites flown for governments, whichever band is higher)

These are counts worked out for this map, not anyone's rating. Say so wherever they are shown. The harm score was removed in January 2027; do not bring it back.

## Satellite lobbying

A report gives one sum for all its subjects. `ls` in the data holds the full sum of the reports that name satellites and an estimate that divides each report's sum evenly among its subjects. Always show the estimate as an estimate.

## Placement

Every dot sits at the most exact point found: building or site (`pc` b), street (s), postcode (p), town (t, drawn as a ring). `ps` says where the point came from and `pu` links to it. Organisations with no place have no dot and stay in the list. **Dots are never fanned out or moved.** Hovering over a line says what it stands for (`linkText` in `app.js`). Organisations at one exact point share it, with a count beside the dot that opens a list. `res2.py` picks the best point for each and `build2.py` checks it against the country and the catalogue's town. `adv.py` uses the SEC's public register of investment advisers (`adv/`, not kept here). `extra.py` and `extra2.py` hold addresses confirmed one at a time.

**The address round of January 2027** (`full/`) went back over everyone with only a town or no place at all. It cut the number with no place from 786 to 507 and the rings from 1,155 to 827.

- `ov1.py` searches the Overture Maps places layer (open data, read straight from its public storage; `ovl.xml` and `ova.xml` are the file lists of the release used) by website and by name. `ov3.py` looks within 20 km of each known town, with the catalogue's native-language names. `ov2.py` and `ov4.py` score the results, `acc.py` and the `SHOP` list in `ov5.py` hold what was accepted or thrown out on reading the list through. **Large brands match their shops, and short names match namesakes, so read the list before accepting it**
- `regs.py` checks public registers: U.S. small-business awards, Companies House, the French, Norwegian, Finnish, Czech, German and Singapore registers, Texas, Colorado and the IRS non-profit list
- `web4.py` reads each website again, with map embeds; `man.txt` and `pin.txt` are the addresses and map pins taken from those pages and registers
- `geo2.py`, `geo3.py`, `geo4.py` turn addresses into points with the Overture address layer, the Census geocoder, Postcodes.io and national services. GeoNames postcode points are used only if they lie near the town in the address, because some are far off, above all in India
- `round3.py` puts it together as `round3_pos.json`, and corrects 20 catalogue coordinates that were plainly wrong (a missing minus sign, a wrong digit, or the two figures swapped). Its keys are the record numbers in `data_v2.json`, the data before this round
- `dedupe.py` joins 82 organisations that had been listed twice under slightly different names

Volunteers' home ground stations (SatNOGS) are left out on purpose: they are at private addresses.

## The coverage round of January 2027 (`full/round5/`)

The map went from 4,167 to 5,019 organisations, and the left box gained a note saying what share of the industry is mapped (`COV` in the data, `cover5.json`).

- `lists/lists.py` and `lists/match.py` compare nine outside lists (EARSC, IGS receivers, LyngSat, SME4SPACE, UKspace, Space Bandits, GSOA, SIAA, WTA) with the map as it was; `cover5.py` counts the share of each already there (52% in all)
- `*.txt` are the organisations written down by hand, one per line: name, country, town, parts (`p g t r i v f l u L`), website, what it does, list. `cand.py` removes those already on the map, `web5.py` and `retry.py` open each website, and `mk5.py` keeps a firm only if its own site speaks of satellites or the list is itself about satellites, and writes `new5.json` with the evidence link for each
- `reg5.py` reads the British, French and Mexican registers and the U.S. contract recipients under code 517410; `launchers.json` holds the launch totals per organisation from GCAT's launch list
- `ov.py`, `place5.py` place the new ones; `alov.py`, `old5.py` look up 98 older rings under other names in `alias.txt` and `alcn.txt`
- Then three lists not used before (NASA's small-satellite survey, the SATELLITE show's exhibitor notices, a sample of the Craft directory) were checked: 86%, 48% and 79%. Hence "an estimated 75%". It is a rough estimate: always call it one, and never write 100%

Web page snapshots and register downloads are not kept here. Sole traders and very small dish fitters are left out on purpose.
