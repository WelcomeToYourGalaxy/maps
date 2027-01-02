# Built to Convict (courts_corrections.html)

Global map for the Courts and Corrections section of the Suppression page. Same shell, basemaps and
panel layout as `inequality.html`.

## Rebuild

    python3 verify.py     # fetches every cited source, confirms each entry's check strings are on the page
    python3 build.py      # writes ../courts_corrections.html; entries that failed verify.py are left out

Needs `pycountry` and `country_converter`. `verify.py` needs network access and `pdftotext`.

## Files

- `shell_head.html`  styles, page shell and the basemap module, taken from `inequality.html`
- `app.js`           the map application
- `content.py`       the practices, the researched write-ups with their sources and check strings, the two essays, the list of gaps, glossary
- `datatext.py`      turns prison, death penalty and court survey figures into running text
- `worldtext.py`     one function per practice, turning worldwide data into write-ups. Each returns nothing (no data), `ok` (not a problem there) or `bad` (the paragraphs and their sources)
- `constread.py`     constitutions replaced or rewritten since the 2023 dataset, read by hand from the text in force
- `inside.py`        prisons and police stations from the inside, trials without the accused, vagrancy laws, death row: one line per country, typed by hand
- `inside21.py`     the same for subjects the 2023 reports skip, from the 2021 edition: bail, visits, seeing a lawyer, being at your own trial, strip searches
- `round7.py`       later additions: trafficking minimums, forfeiture, psychiatric detention, laboratories, pay-to-stay, voting, begging, prison discipline. Each wraps the function of the same name in `worldtext.py`
- `round8.py`       six worldwide subjects: killings by the state, laws nobody can rely on, debt, suicide attempts, selling sex, rape in marriage
- `round9.py`       strikes and unions, campaign groups, military service, HIV, laws on dress; then unpaid fines, detention after the sentence and strip searches in more countries
- `genuine.py`      decides which texts from worldwide data are strong enough to count as a criticism; the rest are dropped
- `own.py`          criticisms of one country, written from reports about that country; add to this file first
- `guide.py`       the "How to change it" page (changing the system, not helping one prisoner); links with `data-gt` open a topic on the map
- `glossary.py`     plain definitions of the underlined words; `build.py` keeps only the ones the texts use
- `standards.py`     the international standard each practice is measured against, with its link
- `arrests.py`       what can happen after an arrest, hand-written for 197 countries from Freedom House
- `build.py`         joins the data and emits the page
- `make_plate.py`    letters the Atlas cartouche (`plate.webp`); the plate is square, so its bottom edge is -85.05
- `verify.py`        the no-fabrication check
- `data/wpb.json`    World Prison Brief, one page per prison system (tools/parse_wpb.py), read December 2026
- `data/geo_wpb.json` prison administration addresses placed with Nominatim (tools/geocode.py)
- `data/wjp.json`    World Justice Project Rule of Law Index, factors 7 and 8, from World Bank Data360
- `data/amnesty_*`   Amnesty International, Death Sentences and Executions 2025: status lists
- `data/world.json`  the worldwide data behind `worldtext.py`, made by `tools/world/`
- `data/treaties.json` year each country joined the human rights treaties (tools/world/treaties.py)
- `data/usf.json`    University of San Francisco 2012 sentencing survey (tools/world/usfparse.py)
- `data/usdos.json`  ecoi.net document number of each State Department report for 2023, and `data/usdos21.json` for 2021
- `data/wgeid.json`  UN Working Group on Enforced Disappearances, cases per country (tools/world/wgeid.py)
- `data/fh_edition.json` which Freedom House edition each arrest text comes from
- `data/geo2.json`   offices placed on the second and third passes (tools/geocode2.py)
- `tools/world/`     scripts that download and trim the worldwide data; `world.py` first, then `extra.py`
- `tools/hrw.py`     pulls justice-system sentences from Human Rights Watch World Report chapters, for research

Companies are left out on purpose: they are on `prison_industry_world.html`.

## What gets in

Only what is genuinely wrong in that country. Never add a subject to a country because other countries have it. There is no coverage percentage any more.

## Adding a country entry

Add an `e(practice, ISO3, [paragraphs], [source keys], [(source key, "string on the page"), ...])` line to
`content.py`, add the source to `SRC` if it is new, then run `verify.py` and `build.py`.
